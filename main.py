"""One Packet, One Genius Upgrade entry.

The upgrade is a single technique: smoking oil poured over the
seasoning packet and fresh aromatics so they hiss and bloom, turning
a dry powder into a fragrant, glossy coating for the drained noodles.
Running this program writes that one sentence to /output/entry.txt.
"""

import os

ENTRY = (
    "Pour a spoonful of smoking oil over the seasoning, minced garlic, "
    "ginger and scallion greens so they hiss and bloom, then toss in "
    "drained noodles until silky, glossy and fragrant."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, f"entry is {len(ENTRY)} characters"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
