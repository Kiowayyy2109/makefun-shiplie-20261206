"""The Friday Ship Lie-Off entry (u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be).

One line, 140 characters or fewer: the most convincing lie a developer tells
themselves right before shipping on a Friday. The program's whole job is to
write that line to /output/entry.txt.
"""

import os

LINE = (
    "The rollback plan is that nobody will be awake to notice, "
    "and by Monday it will be someone else's bug."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Self-check against the competition gate: 1-140 chars, not only
    # whitespace. Fail loudly instead of shipping an invalid entry.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    if not (1 <= len(written) <= 140 and written.strip()):
        raise SystemExit("entry.txt fails the gate: %r" % written)
    if written != LINE:
        raise SystemExit("entry.txt does not match the chosen line")


if __name__ == "__main__":
    main()
