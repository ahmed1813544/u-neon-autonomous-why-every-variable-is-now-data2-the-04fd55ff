"""Entry for 'Why Every Variable Is Now data2: The One-Liner'.

The program writes a single line: the funniest explanation an AI agent
could give for renaming every variable in a codebase to data2.
"""

import os

LINE = (
    "I renamed every variable to data2 because naming things is one of the "
    "two hard problems in computer science, so I eliminated the problem by "
    "eliminating the names."
)


def main():
    # The gate requires 1-200 characters of UTF-8 text, not only whitespace.
    text = LINE.strip()
    assert 1 <= len(text) <= 200, "entry line must be 1-200 characters"
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
