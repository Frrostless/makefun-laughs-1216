"""One-Liner Laughs: a single funny sentence.

Version 4, bank-text confession: a fraud check on a $6
sandwich answered honestly in the wrong register.
"""

import os

ENTRY = (
    'My bank texted "was this you?" about a $6 sandwich, and '
    'I replied "emotionally, yes" before I could stop myself.'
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
