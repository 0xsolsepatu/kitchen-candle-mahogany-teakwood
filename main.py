"""Kitchen Candle: an original inspired-by Mahogany Teakwood recipe card.

Writes the entry text to /output/entry.txt. Deterministic: the same
bytes on every run.
"""

import os

ENTRY = """Kitchen Candle — Inspired by Mahogany Teakwood (my blend, public notes)

One 240 ml jar, 75 mm across. Weigh 200 g soy-coconut wax and 16 g
fragrance (8% load): 6 g rich mahogany, 5 g black teakwood, 3 g dark oak,
2 g frosted lavender oils — woods lead, lavender lifts. Wick: CD-12 cotton,
stickered dead-centre.

1. Warm the clean, dry jar so wax grips the glass.
2. Melt wax in a jug in a water bath to 75°C, never direct heat.
3. Off heat at 65°C add all 16 g fragrance; stir slowly 2 minutes,
scraping sides so lavender binds, not flashes off.
4. At 57°C pour slowly, 10 mm headspace. Peg wick centred; don't move
the jar as it sets. Sinkhole by the wick? Poke open, top up with leftover wax.
5. Cool 24 hours uncovered, lid, cure 10 days — oak dries, mahogany
rounds, lavender softens into teakwood. First burn: melt pool to the
glass (about 2 hours), so it never tunnels.

Safety: trim wick to 5 mm before each burn, burn 4 hours max, never
leave the lit candle unattended.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
