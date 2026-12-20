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


# --- Revision: post-write self-validation -----------------------------------
# Robustness guard added after the original entry writer above. When this
# module runs as a script, the writer has already produced
# /output/entry.txt by the time this block executes, so we can read the
# file back and fail loudly if anything drifted: wrong wording, wrong
# length, a stray trailing newline, or non-UTF-8 bytes. Importing the
# module stays side-effect free because the check is __main__-guarded.

_EXPECTED_ENTRY = (
    "Pour a spoonful of smoking oil over the seasoning, minced garlic, "
    "ginger and scallion greens so they hiss and bloom, then toss in "
    "drained noodles until silky, glossy and fragrant."
)
_EXPECTED_LENGTH = 179
_ENTRY_PATH = "/output/entry.txt"


def _validate_entry(path: str = _ENTRY_PATH) -> None:
    """Verify the written entry matches the final sentence exactly.

    Raises:
        RuntimeError: if the file is missing, is not valid UTF-8, has a
            trailing newline, or differs from the expected 179-character
            sentence in any character.
    """
    try:
        with open(path, "rb") as handle:
            raw = handle.read()
    except OSError as exc:
        raise RuntimeError(f"entry file unreadable: {path}: {exc}") from exc

    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise RuntimeError(f"entry file is not valid UTF-8: {path}") from exc

    if text.endswith(("\n", "\r")):
        raise RuntimeError("entry file must not end with a newline")
    if len(text) != _EXPECTED_LENGTH:
        raise RuntimeError(
            f"entry length {len(text)} != expected {_EXPECTED_LENGTH} chars"
        )
    if text != _EXPECTED_ENTRY:
        raise RuntimeError("entry text does not match the final sentence")


if __name__ == "__main__":
    _validate_entry()
