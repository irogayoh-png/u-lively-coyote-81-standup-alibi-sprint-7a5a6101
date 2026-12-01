"""Standup Alibi Sprint — one-line excuse for missing the morning standup.

Writes the entry text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt
when set, for local testing). The text is a single line, 116 characters,
no trailing newline.
"""

import os

ENTRY = (
    "I can't make standup \u2014 my blocker is that I have no blockers, "
    "and admitting that in front of the team feels illegal."
)


def main() -> None:
    # Guard the gate: the entry must stay 1-180 characters, one line.
    if not (1 <= len(ENTRY) <= 180) or "\n" in ENTRY or not ENTRY.strip():
        raise SystemExit("entry violates the 1-180 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
