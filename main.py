"""One-Liner Laughs: a single funny sentence.

Version 2, family witness: a restaurant rating system with
exactly one scale, quoted verbatim at its highest score.
"""

import os

ENTRY = (
    "My mum rates every restaurant by whether the waiter reminds "
    'her of someone, and the best one scored "your cousin, but taller."'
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
