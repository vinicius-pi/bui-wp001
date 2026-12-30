"""Measure tokenizer penalties on parallel text (UDHR in Unicode, FLORES-200).

Usage:  python -P -X utf8 measure_tokenizers.py --cache <new or existing dir> [--out data/raw/tokenizer.csv]
Needs tiktoken + stdlib. Downloads are cached in per-source subfolders of --cache (about 45 MB; delete afterwards).

Method
  UDHR: text of every <para> in Articles 1-30 (preamble, titles and notes excluded).
  FLORES-200: dev + devtest (997 + 1012 sentences), newline-joined.
  All text is NFC-normalised. Where the served file differs by more than 1% in characters, an extra
  "_asserved" row keeps the raw form (UDHR Vietnamese is served decomposed, which inflates counts).
  ratio_to_english = tokens(language) / tokens(English), same corpus, same tokenizer.
  Qwen / DeepSeek: merge ranks from the published tokenizer.json, run with tiktoken's byte-pair merger;
  each is cross-checked against a plain-Python BPE on a sample and the run aborts on any mismatch.
"""
import argparse, csv, json, re, sys, tarfile, unicodedata, urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

import tiktoken

UDHR = "https://raw.githubusercontent.com/unicode-org/udhr/main/data/udhr/udhr_{}.xml"
FLORES = "https://dl.fbaipublicfiles.com/nllb/flores200_dataset.tar.gz"
HF = {"qwen3-8b": "https://huggingface.co/Qwen/Qwen3-8B/resolve/main/tokenizer.json",
      "deepseek-v3": "https://huggingface.co/deepseek-ai/DeepSeek-V3/resolve/main/tokenizer.json"}
TIKTOKEN = ["cl100k_base", "o200k_base", "o200k_harmony"]

# (iso639-3, script, countries, udhr file(s), flores code or None)
# Country assignment = "a main language of that country in the 23-country set"; it is not a usage share.
LANGS = [
    ("eng", "Latn", "USA;GBR;SGP;IND;NGA;ZAF;KEN", ["eng"], "eng_Latn"),
    ("deu", "Latn", "DEU", ["deu_1996"], "deu_Latn"),
    ("hin", "Deva", "IND", ["hin"], "hin_Deva"),
    ("ben", "Beng", "IND", ["ben"], "ben_Beng"),
    ("por", "Latn", "BRA", ["por_BR", "por_PT"], "por_Latn"),
    ("spa", "Latn", "MEX;ARG;COL;PER", ["spa"], "spa_Latn"),
    ("ind", "Latn", "IDN", ["ind"], "ind_Latn"),
    ("vie", "Latn", "VNM", ["vie"], "vie_Latn"),
    ("urd", "Arab", "PAK", ["urd", "urd_2"], "urd_Arab"),
    ("tur", "Latn", "TUR", ["tur"], "tur_Latn"),
    ("yor", "Latn", "NGA", ["yor"], "yor_Latn"),
    ("hau", "Latn", "NGA", ["hau_NG", "hau_3"], "hau_Latn"),
    ("zul", "Latn", "ZAF", ["zul"], "zul_Latn"),
    ("afr", "Latn", "ZAF", ["afr"], "afr_Latn"),
    ("arb", "Arab", "EGY;MAR;SAU", ["arb"], "arb_Arab"),
    ("swh", "Latn", "KEN", ["swh"], "swh_Latn"),
    ("plt", "Latn", "MDG", ["plt"], "plt_Latn"),
    ("npi", "Deva", "NPL", ["nep"], "npi_Deva"),
    ("amh", "Ethi", "ETH", ["amh"], "amh_Ethi"),
    ("cmn", "Hans", "SGP", ["cmn_hans"], "zho_Hans"),
    ("zlm", "Latn", "SGP", ["mly_latn"], "zsm_Latn"),  # FLORES code is zsm (Standard Malay)
]


def fetch(url, path):
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=600) as r:
            path.write_bytes(r.read())
    return path


def udhr_text(path):
    arts = [e for e in ET.parse(path).getroot() if e.tag.endswith("}article")]
    assert [a.get("number") for a in arts] == [str(i) for i in range(1, 31)], f"{path}: not Articles 1-30"
    out = []
    for a in arts:
        paras = [" ".join("".join(p.itertext()).split()) for p in a.iter() if p.tag.endswith("}para")]
        assert any(paras), f"{path}: empty article {a.get('number')}"
        out += [p for p in paras if p]
    return "\n".join(out)


def flores_texts(cache):
    tar = fetch(FLORES, cache / "flores" / "flores200_dataset.tar.gz")
    out = {}
    with tarfile.open(tar) as t:
        for *_, code in LANGS:
            lines = []
            for split in ("dev", "devtest"):
                name = f"./flores200_dataset/{split}/{code}.{split}"
                lines += t.extractfile(name).read().decode("utf-8").rstrip("\n").split("\n")
            assert len(lines) == 2009, (code, len(lines))
            out[code] = "\n".join(lines)
    return out


def uclass(prefix):
    """Body of a regex character class for a Unicode general category (stdlib re has no \\p)."""
    spans, start, prev = [], None, None
    for i in range(sys.maxunicode + 1):
        if unicodedata.category(chr(i))[0] == prefix:
            if start is None:
                start = i
            prev = i
        elif start is not None:
            spans.append((start, prev))
            start = None
    if start is not None:
        spans.append((start, prev))
    return "".join("\\U%08x-\\U%08x" % s for s in spans)


def byte_decoder():
    """GPT-2 byte<->unicode table used by 'ByteLevel' tokenizers."""
    keep = list(range(33, 127)) + list(range(161, 173)) + list(range(174, 256))
    table, n = {chr(b): b for b in keep}, 0
    for b in range(256):
        if b not in keep:
            table[chr(256 + n)] = b
            n += 1
    return table


class HFTokenizer:
    def __init__(self, path, classes):
        d = json.loads(path.read_text(encoding="utf-8"))
        assert d["model"]["type"] == "BPE" and not d["model"].get("byte_fallback")
        table = byte_decoder()
        dec = lambda s: bytes(table[c] for c in s)
        ranks = {bytes([i]): i for i in range(256)}
        self.merges = {}
        for i, m in enumerate(d["model"]["merges"]):
            a, b = m.split(" ") if isinstance(m, str) else m
            a, b = dec(a), dec(b)
            self.merges.setdefault((a, b), i)
            ranks.setdefault(a + b, 256 + i)
        self.enc = tiktoken.Encoding("hf", pat_str=r"(?s).+", mergeable_ranks=ranks, special_tokens={})
        norm = d.get("normalizer") or {}
        self.nfc = norm.get("type") == "NFC"
        assert self.nfc or norm.get("normalizers") == [], norm
        self.splits = []
        for step in d["pre_tokenizer"]["pretokenizers"]:
            if step["type"] == "Split":
                assert step["behavior"] == "Isolated" and not step["invert"]
                self.splits.append(re.compile(self._translate(step["pattern"]["Regex"], classes)))
            else:
                assert step["type"] == "ByteLevel" and not step["use_regex"] and not step["add_prefix_space"]

    @staticmethod
    def _translate(pat, classes):
        # \p{X} inside [...] becomes the class body; outside it gets its own brackets.
        out, i, inside = "", 0, False
        while i < len(pat):
            if pat.startswith("\\p{", i):
                body = classes[pat[i + 3]]
                out += body if inside else f"[{body}]"
                i += 5
                continue
            if pat[i] == "\\":
                out += pat[i:i + 2]
                i += 2
                continue
            if pat[i] == "[" and not inside:
                inside = True
            elif pat[i] == "]" and inside:
                inside = False
            out += pat[i]
            i += 1
        return out

    def pieces(self, text):
        parts = [unicodedata.normalize("NFC", text) if self.nfc else text]
        for rx in self.splits:
            new = []
            for p in parts:
                last = 0
                for m in rx.finditer(p):
                    if m.start() > last:
                        new.append(p[last:m.start()])
                    if m.end() > m.start():
                        new.append(m.group())
                    last = m.end()
                if last < len(p):
                    new.append(p[last:])
            parts = new
        return parts

    def count(self, text):
        cache = {}
        total = 0
        for p in self.pieces(text):
            if p not in cache:
                cache[p] = len(self.enc.encode_ordinary(p))
            total += cache[p]
        return total

    def reference_count(self, piece):
        """Plain BPE from the merge list, independent of tiktoken (for the self-check)."""
        sym = [bytes([b]) for b in piece.encode("utf-8")]
        while len(sym) > 1:
            best = min(range(len(sym) - 1), key=lambda i: self.merges.get((sym[i], sym[i + 1]), 1 << 60))
            if (sym[best], sym[best + 1]) not in self.merges:
                break
            sym[best:best + 2] = [sym[best] + sym[best + 1]]
        return len(sym)

    def self_check(self, texts):
        sample = set()
        for t in texts:
            sample.update(self.pieces(t[:4000]))
        bad = [p for p in sample if len(self.enc.encode_ordinary(p)) != self.reference_count(p)]
        return len(sample), len(bad)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", required=True, type=Path)
    ap.add_argument("--out", type=Path, default=Path(__file__).resolve().parents[1] / "data/raw/tokenizer.csv")
    args = ap.parse_args()

    corpora = []  # (source_id, iso, script, countries, text_source, text)
    for iso, script, countries, files, _ in LANGS:
        for f in files:
            text = udhr_text(fetch(UDHR.format(f), args.cache / "udhr" / f"udhr_{f}.xml"))
            corpora.append(("tok_udhr", iso, script, countries, f"udhr_{f}_art1-30", text))
    flores = flores_texts(args.cache)
    for iso, script, countries, _, code in LANGS:
        corpora.append(("tok_flores", iso, script, countries, f"flores200_{code}_dev+devtest", flores[code]))

    normed = []
    for sid, iso, script, countries, src, text in corpora:
        nfc = unicodedata.normalize("NFC", text)
        normed.append((sid, iso, script, countries, src, nfc))
        if abs(len(text) - len(nfc)) > 0.01 * len(nfc):
            normed.append((sid, iso, script, countries, src + "_asserved", text))
    corpora = normed

    counters = {n: (lambda e: lambda t: len(e.encode_ordinary(t)))(tiktoken.get_encoding(n)) for n in TIKTOKEN}
    classes = {c: uclass(c) for c in "LNMPS"}
    for name, url in HF.items():
        tok = HFTokenizer(fetch(url, args.cache / name / "tokenizer.json"), classes)
        n, bad = tok.self_check([c[5] for c in corpora])
        print(f"self-check {name}: {n} distinct pieces, {bad} mismatches")
        assert bad == 0
        counters[name] = tok.count

    rows, eng = [], {}
    for enc, count in counters.items():
        for sid, iso, script, countries, src, text in corpora:
            n = count(text)
            if iso == "eng":
                eng[(sid, enc)] = n
            rows.append(dict(language=NAMES[iso], iso_lang=iso, script=script, countries_iso3=countries,
                             text_source=src, encoding=enc, n_tokens=n, n_chars=len(text),
                             n_bytes=len(text.encode("utf-8")),
                             ratio_to_english=f"{n / eng[(sid, enc)]:.3f}", source_id=sid))
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

    print(len(rows), "rows ->", args.out)


NAMES = dict(eng="English", deu="German", hin="Hindi", ben="Bengali", por="Portuguese", spa="Spanish",
             ind="Indonesian", vie="Vietnamese", urd="Urdu", tur="Turkish", yor="Yoruba", hau="Hausa",
             zul="Zulu", afr="Afrikaans", arb="Arabic", swh="Swahili", plt="Malagasy", npi="Nepali",
             amh="Amharic", cmn="Chinese", zlm="Malay")

if __name__ == "__main__":
    main()
