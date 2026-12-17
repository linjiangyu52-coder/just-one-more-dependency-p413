"""Just One More Dependency — make.fun entry.

Writes the one-line excuse to /output/entry.txt, where the grader
reads it (UTF-8, 1-200 characters, a single line). The line is
checked against that gate before it is written, so a future edit
that breaks the format fails loudly here instead of silently
scoring zero.
"""

import os

LINE = (
    "Writing it myself means hallucinating it correctly forever; "
    "installing it means trusting a stranger who got it right once "
    "in 2016 and then vanished."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def check(line: str) -> str:
    """Return the line if it passes the entry gate, else raise."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be blank")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, gate allows {MAX_CHARS}")
    return line


def main() -> None:
    line = check(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
