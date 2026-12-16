"""One-Liner Laughs: a single funny sentence.

Version 5, money accounting: an $18 breakfast answered with
$19 of toast, the one-dollar difference doing all the work.
"""

import os

ENTRY = (
    "The hotel charged me $18 for breakfast, so I ate $19 "
    "worth of toast out of pure accounting."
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
