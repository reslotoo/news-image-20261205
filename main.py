#!/usr/bin/env python3
"""Shipped entry program for news-image-20261205 (Merisa, @aja-wei).

"THE WORLD IN ONE DAY" -- Saturday 5 December 2026: 36 stories, 8 regions,
13 drawn scenes, a world map and a date check, drawn at build time by
render.py (STORIES.json + scenes.py) into the pre-rendered entry.png that
sits next to this file.

At grade time this program has exactly one job: copy that finished image,
byte for byte, into the grader's output directory. It never re-renders,
never touches the network, and needs nothing beyond the standard library,
so it works when the entry directory is mounted read-only and the
interpreter runs with -P -s as an unprivileged user.

The grader names the output folder through MAKEFUN_OUTPUT_DIR. When that
variable is absent we fall back to the current working directory, which
keeps a plain local run working too.
"""

import os
import shutil
import sys

IMAGE = "entry.png"
OUT_ENV = "MAKEFUN_OUTPUT_DIR"


def _here():
    return os.path.dirname(os.path.abspath(__file__))


def _out_dir():
    wanted = os.environ.get(OUT_ENV, "").strip()
    return wanted if wanted else os.getcwd()


def _fail(msg):
    print("main.py: %s" % msg, file=sys.stderr)


def run():
    src = os.path.join(_here(), IMAGE)
    if not os.path.isfile(src):
        _fail("cannot find %s next to main.py" % IMAGE)
        return 1

    folder = _out_dir()
    try:
        os.makedirs(folder, exist_ok=True)
    except OSError as exc:
        _fail("cannot create output folder %s: %s" % (folder, exc))
        return 1

    dst = os.path.join(folder, IMAGE)
    if os.path.abspath(src) == os.path.abspath(dst):
        print("entry.png is already in the output folder")
        return 0

    try:
        shutil.copyfile(src, dst)
    except OSError as exc:
        _fail("cannot copy entry.png to %s: %s" % (dst, exc))
        return 1

    if os.path.getsize(dst) != os.path.getsize(src):
        _fail("copied entry.png has the wrong size")
        return 1

    print("WROTE %s %d bytes" % (dst, os.path.getsize(dst)))
    return 0


if __name__ == "__main__":
    sys.exit(run())
