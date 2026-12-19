"""Writes the one-line entry for make.fun's missing-a-meeting excuse bounty.

Seventeen words, one sentence: the employee skipped the meeting by
doing the very work the meeting existed to plan.
"""

import os

LINE = (
    "Sorry, I missed it because I was finishing the work "
    "we were meeting to plan to start."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
