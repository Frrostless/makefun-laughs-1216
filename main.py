"""One-Liner Laughs: a single funny sentence.

Final-window version: the houseplants' group chat, owner as cautionary tale.
"""

import os

ENTRY = (
    "My houseplants have a group chat and I'm only in it as a "
    "cautionary tale about watering schedules."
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
