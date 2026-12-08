#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — make.fun entry.

Writes one vivid sentence (<=180 characters) naming the single best
real-world upgrade that turns a packet of instant noodles into a
restaurant-grade bowl, to /output/entry.txt.

The upgrade: bloom the flavour sachet in hot oil before building the
broth. A real, kitchen-tested chef trick — fat-soluble aromatics in the
seasoning release into the oil, so the whole bowl arrives glossy,
smoky and twice as deep, instead of tasting like powder stirred into
hot water.
"""

import os

SENTENCE = (
    "Bloom the seasoning sachet in a spoonful of hot oil until it hisses "
    "and turns fragrant, then pour in the water \u2014 the broth arrives "
    "glossy, smoky and twice as deep."
)


def main() -> None:
    assert 1 <= len(SENTENCE) <= 180, f"sentence is {len(SENTENCE)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
