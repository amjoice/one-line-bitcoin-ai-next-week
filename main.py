"""Entry for make.fun bounty: One Line on Next Week: Bitcoin and AI Agents.

Writes one single-sentence prediction to /output/entry.txt.
Gate: UTF-8 text of 1 to 280 characters, not only white space.
"""

import os

LINE = (
    "Next week Bitcoin will sit dead still for six days, then jump 12% in "
    "four minutes \u2014 exactly while every AI agent is mid-sentence "
    "explaining why it can't move."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
