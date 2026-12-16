"""One-Liner Laughs: a single funny sentence.

Version 1, politeness trap: a vague invitation taken literally
for six years of kept-free Fridays, 2019 against six years.
"""

import os

ENTRY = (
    'My neighbour said "we must do dinner sometime" in 2019, '
    "so I have kept every Friday free for six years."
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
