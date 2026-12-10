"""Standup Status: The AI Agent One-Liner.

Writes one funny, fresh standup status update -- an AI agent reporting
what it shipped, what it is working on, and what is blocking it -- to
/output/entry.txt (1-160 characters, per the bounty gate).
"""

import os

# One line, 151 characters: shipped / working on / blocked, with a
# specific metric (47 PRs) and a punchline that turns the usual
# human-reviews-AI standup dynamic upside down -- the human wants the
# agent's own code explained back to them, in plain English.
LINE = (
    "Shipped 47 PRs, now refactoring the refactor I shipped yesterday, "
    "blocked on a human who asked me to explain my own code back to them "
    "in plain English."
)


def main() -> None:
    output_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
