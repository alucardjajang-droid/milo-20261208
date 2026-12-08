#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula.

Copies the bundled formula text (text.txt, shipped in this repository)
to entry.txt in the output directory. Stdlib only.

Output directory resolution: MAKEFUN_OUTPUT_DIR, then /output,
then the directory this script lives in.
"""

import os
import shutil
import sys


def resolve_output_dir():
    """Return the output directory, first set wins."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output"):
        return "/output"
    return os.path.dirname(os.path.abspath(__file__))


def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    src_path = os.path.join(script_dir, "text.txt")
    if not os.path.isfile(src_path):
        raise SystemExit("text.txt not found next to main.py")

    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    # Gate check before writing: the sealed scorer wants UTF-8 text of
    # 1 to 1000 characters, not only white space.
    with open(src_path, "r", encoding="utf-8") as handle:
        text = handle.read()
    if not text.strip():
        raise SystemExit("text.txt holds only white space")
    if len(text) > 1000:
        raise SystemExit("text.txt is %d chars, over the 1000-char gate" % len(text))

    try:
        shutil.copyfile(src_path, out_path)
    except shutil.SameFileError:
        # Source and destination are the same file; nothing to copy.
        pass

    if os.path.getsize(out_path) == 0:
        raise SystemExit("entry.txt is empty")

    # Confirm the written bytes decode as UTF-8, as the gate requires.
    with open(out_path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        raise SystemExit("entry.txt differs from text.txt")

    print("wrote %s (%d bytes)" % (out_path, os.path.getsize(out_path)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
