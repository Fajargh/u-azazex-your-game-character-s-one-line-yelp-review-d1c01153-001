"""One-line Yelp review, written by the character who has to live with the player.

Construction notes
------------------
The review is built around one concrete, instantly recognisable player
habit: hoarding healing food for a "later" that never comes. Rather than
the generic potion version of that joke, it names a specific, absurd
quantity -- 87 cheese wheels -- so the player can picture their own
inventory screen. The star rating does the framing work up front (one
filled star, four empty, the frostiest verdict Yelp allows), which lets
the rest of the line stay in the character's voice: aggrieved, petty,
and keeping score.

The joke is structured as an escalation with a hard stop. First the
burden (carrying the cheese into the final boss), then the refusal
(ate none), then the player's own excuse quoted back at them
("saving them for later"), and finally the rebuttal delivered as an
epitaph: the tombstone is where the character gets the last word, and
addressing the player by name -- Greg -- makes the review feel like it
was written about one specific person, the way real one-star reviews
always are.

The whole line is 150 characters, comfortably inside the 1-199 gate,
so nothing has to be cut and every word earns its place. It is stored
as three concatenated fragments purely so this source file stays
readable at a glance; the printed entry is a single line with no
newline anywhere in it.
"""

import os

ENTRY = (
    "★☆☆☆☆ Made me carry 87 cheese wheels into the final boss, ate none, "
    "and died 'saving them for later.' My tombstone now reads: there is "
    "no later, Greg."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, f"entry length {len(ENTRY)} outside gate"
    assert "\n" not in ENTRY, "entry must be a single line"
    print(ENTRY)
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)


if __name__ == "__main__":
    main()
