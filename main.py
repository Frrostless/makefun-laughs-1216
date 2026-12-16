"""One-Liner Laughs: a single funny sentence.

Version 3, literal instruction: a serving size obeyed in
four sittings instead of four people, four against four.
"""

import os

ENTRY = (
    'The recipe said "serves four," so I ate it in four '
    "sittings and called that following instructions."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
