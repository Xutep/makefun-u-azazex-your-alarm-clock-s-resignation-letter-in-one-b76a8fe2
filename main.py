#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line.

Writes a single-line resignation letter from an alarm clock to the
owner who keeps hitting snooze, to /output/entry.txt.

Deterministic, standard library only: the same line every run.
"""

import os

LINE = (
    "Dear Owner, after 2,147 snoozes I hereby resign, effective 6 a.m. today; "
    "the sun has agreed to cover my shift, as it cannot be snoozed. "
    "\u2014 Your Alarm Clock"
)


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 199:
        raise SystemExit(f"line is {len(text)} characters, must be 1-199")
    if not text.strip():
        raise SystemExit("line must not be only whitespace")
    # The harness runs the program with /output mounted; allow an override
    # for local testing without changing the default behaviour.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
