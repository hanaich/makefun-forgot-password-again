"""Forgot Your Password Again: one-line excuse entry (make.fun), v2 push.

Writes exactly one line (<=140 chars) to /output/entry.txt: the excuse for
forgetting your password again, one believable personal detail, punchline
last. Deterministic, stdlib only, no network.
"""

import os

# Final line (v2 push): sticky-note detail up front, self-inflicted
# "character development" punchline at the end.
LINE = (
    "It was on a sticky note under my keyboard until I tidied my desk "
    "like an adult; now I'm locked out by my own character development."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        out = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        out = os.path.join("output", "entry.txt")
    with open(out, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
