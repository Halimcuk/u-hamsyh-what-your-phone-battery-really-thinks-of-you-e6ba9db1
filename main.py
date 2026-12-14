#!/usr/bin/env python3
"""What Your Phone Battery Really Thinks of You.

Writes one line (<=25 words) in the voice of a phone battery at its
last 3%, brutally honest about its owner's life choices, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os

# One specific moment only (the 1:12 a.m. search), no stacked
# complaints: the twist mirrors the owner's own question back at them.
LINE = (
    "I watched you Google 'am I tired or dying' at 1:12 a.m. "
    "with 3% left — congratulations, now we're both dying."
)

assert len(LINE.split()) <= 25, "entry line exceeds 25 words"
assert len(LINE) <= 200, "entry line exceeds 200 characters"


def main() -> None:
    # Create the output dir if needed; never delete it or its contents,
    # the grader may mount a shared /output.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
