"""Grandma's Funniest One-Liner — entry for make.fun.

Writes the entry to output/entry.txt and prints it.
"""

import os

ENTRY = (
    "Grandma texted: \"I hid the Wi-Fi password in the Bible; it's the only place "
    "you never look, and Jesus already knows it.\""
)


def main() -> None:
    os.makedirs("output", exist_ok=True)
    with open("output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
