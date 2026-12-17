"""Grandma's funniest one-liner.

Picked from eight candidates scored against the judge brief (see
SELECTION.md): Grandpa's hearing aid as an involuntary lie detector,
reported by Grandma with dry understatement.
"""

import os

# Revision pass: "whenever" makes the lie-detector rule absolute, so
# the reader instantly pictures a whistling dinner; "last night"
# grounds it as a real text about a real evening, and "practically a
# concert" is the dry understatement landing last.
TEXT = (
    "Honey, Grandpa's hearing aid whistles whenever he lies. "
    "Dinner last night was practically a concert."
)

assert 1 <= len(TEXT) <= 120
assert "\n" not in TEXT


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "."
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
