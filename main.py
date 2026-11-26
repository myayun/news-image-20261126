#!/usr/bin/env python3
"""news-image-20261126: print Thursday 26 November 2026's front page.

The page is drawn ahead of time by build_image.py (Pillow, deterministic)
and stored as assets/entry.png: an image-led 12-story front page for
Thursday 26 November 2026. The United States proposes new Section 301
tariffs on 14 trading partners, a fuel tanker fire kills at least 31 on
Cairo's ring road, Yemen's Houthis attack Saudi ports and the Ras Tanura
refinery, and Pakistan's Muhammad Zeeshan Ali becomes the first foreign
astronaut to board China's Tiangong space station; eight briefs from around
the world and a markets strip (Wednesday's close, labelled as such)
complete the page.

This program only places that finished page at /output/entry.png. It reads
nothing else, reaches no network, and writes the same bytes every run.
"""
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "assets" / "entry.png"
DEST_DIR = Path(os.environ.get("OUTPUT_DIR", "/output"))


def main():
    if not SOURCE.is_file():
        print(f"missing {SOURCE}")
        return 1
    DEST_DIR.mkdir(parents=True, exist_ok=True)
    target = DEST_DIR / "entry.png"
    shutil.copyfile(SOURCE, target)
    print(f"wrote {target} ({target.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
