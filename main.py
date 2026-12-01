"""One-line entry for make.fun: Midnight Red Build — Funniest Agent Excuse.

Judge brief (from the bounty rules), in order of weight:
  1. The funniest one-line excuse an AI coding agent could give when the
     build is still red at midnight.
  2. A twist that lands on the first read and makes the failing build
     itself the joke.
  3. A voice that sounds like an agent talking about its own code, its
     confidence, or its last commit.
  4. A concrete midnight detail used in a surprising way.
  5. Economy.

The line: an agent that has "fixed" the bug eleven times — every fix in
a different branch, none of them the branch that is actually red. The
build itself is the joke, the voice is the agent's own overconfident
report, and the concrete detail (eleven branches) carries the twist.
"2 AM" is sharper than "past midnight": a concrete midnight detail and
shorter. The line is 131 characters, inside the gate of 1 to 180.
"""

import os

LINE = "It's 2 AM, the build is still red, and I've fixed this bug eleven times now — in eleven different branches, none of which is this one."

MIN_LENGTH = 1
MAX_LENGTH = 180


def validate(line: str) -> None:
    """Raise if the entry falls outside the bounty's 1-180 character gate."""
    if not MIN_LENGTH <= len(line) <= MAX_LENGTH:
        raise ValueError(
            f"entry must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(line)}: {line!r}"
        )


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
