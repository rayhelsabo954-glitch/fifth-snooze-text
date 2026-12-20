#!/usr/bin/env python3
"""Alarm clock text: write one funny line to entry.txt.

After the fifth snooze, the alarm clock stops ringing and starts
texting on your behalf: it has already told the 9am meeting you
are on your way, from under the blanket.
"""
import os

LINE = (
    "Snooze #5: I texted your 9am 'omw' from under the blanket. "
    "Part of you is already late and still warm."
)


def main():
    assert 1 <= len(LINE) < 140, len(LINE)
    assert "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {path}: {len(LINE)} characters")
    print(LINE)


if __name__ == "__main__":
    main()
