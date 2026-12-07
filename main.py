"""Entry for make.fun: The GPS Has No Idea Where You Are.

The joke is a single line spoken by a GPS unit to a driver who is lost.
It keeps the calm, helpful navigation register ("Please drive straight
ahead for 200 miles") and then the machine cheerfully admits it has no
plan at all ("I will think of something by then"). The laugh comes from
the situation itself plus the machine's breezy confidence, and the
punchline lands on the first read. No recalculating gag.
"""

import os

ENTRY = "Please drive straight ahead for 200 miles. I will think of something by then."


def main():
    # Gate self-check: entry.txt must be UTF-8 text of 1-200 characters.
    encoded = ENTRY.encode("utf-8")
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert len(encoded) == len(ENTRY), "entry must be plain ASCII/UTF-8"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
