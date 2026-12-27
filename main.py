"""Forgot Your Password Again: one-line excuse entry (make.fun).

Writes exactly one line (<=140 chars) to /output/entry.txt.
Deterministic, stdlib only, no network.
"""

import os

# Final line: personal detail up front, past-self punchline at the end.
LINE = (
    "Sorry, it was my first car's nickname plus the postcode I grew up "
    "in, until 2 a.m. me got creative \u2014 now neither of us can get in."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
