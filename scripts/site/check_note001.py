"""BUI Note 001. Save with note001.json and run python check_note001.py.
Python 3.11+, standard library. --details lists all 78 one-column changes.
Optional: --replay PATH_TO_GGUF uses llama-cpp-python 0.3.19 and the published
Qwen2.5-1.5B-Instruct Q4_K_M weights. It prints new replies and compares them
with the recorded text. Hardware-dependent differences are possible. No downloads.
"""
import argparse
import collections
import hashlib
import itertools
import json
from pathlib import Path
import re

DATA = '9422e2542d70da79d0f9cadf52d449c585250ff0b613c0097e15240a0b28e396'
MODEL = '6a1a2eb6d15622bf3c96857206351ba97e1af16c30d7a74ee38970e434e9407e'


def require(test, reason):
    if not test:
        raise ValueError(reason)


def normalize(s):
    return re.sub('[^a-z0-9]', '', s.lower())


def table(doc):
    rows = {}
    for t in doc['tables']:
        for r in t['rows']:
            require(len(r['values']) == len(t['dates']) == 4, 'Unexpected columns')
            for col, window, date, value in zip('ABCD', (12, 12, 1, 1), t['dates'], r['values'], strict=True):
                addr = r['code'] + col
                require(addr not in rows and type(value) is int, 'Duplicate or invalid cell')
                rows[addr] = ((t['index'], normalize(r['name']), str(window)+'-month', date), value)
    return rows


def lookup(rows, requests):
    result = []
    for question in requests:
        index, name, window, date = question.split(' | ')
        keys = [k for k, (info, _) in rows.items()
                if info == (index, normalize(name), window, date)]
        require(len(keys) <= 1, 'Ambiguous reference')
        if not keys:
            return 'MISSING'
        result.append(keys[0])
    return ' '.join(result)


def decode(reply, rows):
    if reply.strip() == 'MISSING':
        return 'MISSING'
    parts = reply.split()
    return ' '.join(parts) if len(parts) == 2 and all(x in rows for x in parts) else ''


def verdict(pair, rows, claim):
    if not pair:
        return 'invalid'
    if pair == 'MISSING':
        return 'missing'
    first, second = pair.split()
    return 'true' if rows[first][1] - rows[second][1] == claim else 'false'


def variants(gold, rows):
    """Change exactly one column in its original row. No reuse of the other cell."""
    a, b = gold.split()
    for k in rows:
        if k not in (a, b):
            if k[:-1] == a[:-1]:
                yield k+' '+b
            if k[:-1] == b[:-1]:
                yield a+' '+k


def load():
    raw = Path(__file__).with_name('note001.json').read_bytes()
    require(hashlib.sha256(raw).hexdigest() == DATA, 'Dataset checksum mismatch')
    return json.loads(raw)


def audit(data, details=False):
    docs, cases = data['docs'], data['cases']
    require(len(docs) == 6 and len(cases) == len({c['id'] for c in cases}) == 18, 'Incomplete cases')
    require(sum(len(table(d)) for d in docs.values()) == 792, 'Source count')
    metrics = {k: collections.Counter() for k in ('output', 'copy_output', 'lookup', 'reject')}
    mutations = collections.Counter()
    kinds = collections.Counter()
    for c in cases:
        full = table(docs[c['doc']])
        rows = {k: v for k, v in full.items() if k[:-1] in c['short']}
        gold, truth, claim = c['gold'], c['truth'], c['claim']
        require(lookup(full, c['requests']) == gold, 'Source mismatch '+c['id'])
        require(verdict(gold, rows, claim) == truth, 'Wrong truth label')
        kinds[truth] += 1
        for mode in metrics:
            if mode == 'reject':
                metrics[mode]['verdict'] += int(truth == 'false')
                continue
            reply = lookup(rows, c['requests']) if mode == 'lookup' else c[mode]
            pair = decode(reply, rows)
            decision = verdict(pair, rows, claim)
            m = metrics[mode]
            if mode in ('output', 'copy_output'):
                prefix = mode.removesuffix('output')
                capped = c[prefix+'finish'] == 'length'
                require(c[prefix+'finish'] in ('stop', 'length') and
                        0 <= c[prefix+'completion_tokens'] <= 24, 'Generation settings')
                if capped:
                    require(c[prefix+'completion_tokens'] == 24 and not pair, 'Unexpected truncated answer')
                    m['capped'] += 1
            m['verdict'] += int(decision == truth)
            m['evidence'] += int(pair == gold)
            m['invalid'] += int(not pair)
            m['right_rejection'] += int(decision == truth == 'false')
        if gold == 'MISSING':
            continue
        changes = list(variants(gold, rows))
        first, second = gold.split()
        require(len(changes) == len(set(changes)) == (4 if first[:-1] == second[:-1] else 6), 'Column count')
        for pair in changes:
            result = verdict(pair, rows, claim)
            mutations[truth] += 1
            mutations[truth+'_kept'] += int(result == truth)
            if details:
                print(c['id'], gold, '->', pair, truth, '->', result)
        if c['id'] == '4-2':
            wrong = [' '.join(p) for p in itertools.permutations(rows, 2) if ' '.join(p) != gold]
            require(len(wrong) == 551 and sum(verdict(p, rows, claim) == truth for p in wrong) == 545,
                    'February enumeration')
            require([rows[k][1] for k in ['310B', '310A', '211B']] == [54, 57, 56]
                    and claim == 46 and c['output'] == '310B 211B', 'February example')
    require(kinds == {'true': 6, 'false': 9, 'missing': 3}, 'Case mix')
    require(mutations == {'false': 48, 'false_kept': 45, 'true': 30, 'true_kept': 1}, 'Column test')
    for mode, targets in [('output', (7, 0, 1)), ('copy_output', (8, 0, 7)),
                          ('lookup', (18, 18, 0)), ('reject', (9, 0, 0))]:
        m = metrics[mode]
        require((m['verdict'], m['evidence'], m['invalid']) == targets, 'Scores '+mode)
    require(metrics['output']['right_rejection'] == 7, 'Rejection count')
    require(metrics['output']['capped'] == 0 and metrics['copy_output']['capped'] == 7, 'Token limit count')
    require(all(verdict(decode(c['output'], table(docs[c['doc']])), table(docs[c['doc']]), c['claim']) != 'true'
                for c in cases if c['truth'] == 'true'), 'Unexpected true approval')
    return metrics, mutations


def replay(model, cases):
    with model.open('rb') as f:
        require(hashlib.file_digest(f, 'sha256').hexdigest() == MODEL, 'Wrong model')
    import llama_cpp
    require(llama_cpp.__version__ == '0.3.19', 'Use llama-cpp-python 0.3.19')
    count = 0
    for name in ('', 'copy_'):
        llm = llama_cpp.Llama(model_path=str(model), n_ctx=1024, n_batch=256, n_threads=3,
                             n_threads_batch=3, n_gpu_layers=0, seed=83237, use_mmap=True, verbose=False)
        for c in cases:
            llm.reset()
            prompt = ('<|im_start|>system\nYou are Qwen, created by Alibaba Cloud. You are a helpful assistant.'
                      '<|im_end|>\n<|im_start|>user\n'+c[name+'prompt']+'<|im_end|>\n<|im_start|>assistant\n')
            tokens = llm.tokenize(prompt.encode(), add_bos=False, special=True)
            require(len(tokens)+24 <= 1024, 'Context')
            res = llm(tokens, max_tokens=24, temperature=0, repeat_penalty=1.0,
                      stop=['<|im_end|>', '<|endoftext|>'])
            answer = res['choices'][0]['text']
            same = answer == c[name+'output']
            print(c['id'], name+'output', repr(answer), 'match' if same else 'DIFF', flush=True)
            count += int(same)
        llm.close()
    print('Exact reply matches:', count, '/ 36')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--details', action='store_true')
    parser.add_argument('--replay', type=Path)
    args = parser.parse_args()
    packet = load()
    scores, changes = audit(packet, args.details)
    for method, m in scores.items():
        print(method, 'correct verdicts', m['verdict'], 'supported', m['evidence'], 'invalid', m['invalid'], 'capped', m['capped'])
    print('One-column changes preserving verdict:', dict(changes))
    if args.replay:
        replay(args.replay, packet['cases'])
