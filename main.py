"""Wi-Fi Dies, One Sentence: The Funny Backup Plan — entry program.

Writes the one-sentence plan (1-240 characters) to /output/entry.txt,
where the bounty gate reads it. /output is created if needed.

Thirty seconds of counting, then civilization reverts to shampoo.
"""

import os

ENTRY = (
    "When the Wi-Fi dies I unplug the router, count to thirty like "
    "it's a bomb, then read the shampoo bottle in the shower like "
    "breaking news from a simpler civilization."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 240, "entry must fit the 240-char gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
