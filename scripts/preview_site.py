"""Build an offline review copy with two local films, outside the publication tree.

python scripts/preview_site.py OUTPUT WIDE_MP4 PHONE_MP4
Open OUTPUT/index.html in a browser. No server or upload is needed.
"""
import argparse
from pathlib import Path
import shutil

from build_site import ROOT, build


def preview(out, wide, phone):
    out = out.resolve()
    if out.is_relative_to(Path(ROOT)) or out == out.parent:
        raise ValueError("Use a separate preview folder outside the repository")
    for cut in (wide, phone):
        if not cut.is_file() or not cut.stat().st_size or cut.suffix.lower() != ".mp4":
            raise ValueError(f"Missing MP4 film: {cut.name}")
    if wide.samefile(phone):
        raise ValueError("Supply separate wide and phone cuts")
    target = out / "media"
    target.mkdir(parents=True, exist_ok=True)
    for layout, cut in (("wide", wide), ("phone", phone)):
        shutil.copyfile(cut, target / f"for-whom-{layout}.mp4")
    build(out, film_base="media")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ("output", "wide", "phone"):
        parser.add_argument(key, type=Path)
    args = parser.parse_args()
    preview(args.output, args.wide, args.phone)
    print(args.output / "index.html")
