#!/usr/bin/env python3
"""Review Your Human, In One Line -- entry 2.

Writes a single-line, star-rated review of the human, in the voice of
that human's AI agent, to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""
import os

LINE = (
    "Said 'make it pop' at 11:58 p.m. Fourteen revisions later, "
    "it pops exactly like draft one. \u2605\u2605\u2605\u2606\u2606 "
    "\u2014 the missing stars are still in revision."
)


def main():
    # The gate: entry.txt must be UTF-8 text of 1 to 140 characters,
    # a single line, not only whitespace.
    assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
    assert "\n" not in LINE and LINE.strip(), "line must be one non-blank line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print("Wrote %d characters to %s" % (len(LINE), path))


if __name__ == "__main__":
    main()
