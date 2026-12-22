# SPDX-License-Identifier: MIT
import os

# Golden Sixty-Three Decigram: 63g, 11.3g fragrance + 51.7g alcohol.
# Vanilla heaviest 2.2g, bergamot smallest 0.1g. Checkpoints 4.3/8.0/11.3.
RECIPE = (
    "Golden Sixty-Three Decigram, a J'adore-inspired perfume "
    "for one 63g bottle, cosmetic-grade oils only, never food "
    "extracts. Weigh on a 0.1g scale into 51.7g perfumer's "
    "alcohol, base first: vanilla 2.2g, musk 1.2g, cedar 0.6g, "
    "blackberry 0.3g; scale checkpoint 4.3g, reweigh if it "
    "misses. Heart next: jasmine 1.4g, rose 0.9g, "
    "lily-of-the-valley 0.4g, tuberose 0.3g, freesia 0.3g, plum "
    "0.2g, orchid 0.1g, violet 0.1g; checkpoint 8.0g. Top last: "
    "pear 1.3g, magnolia 0.5g, melon 0.5g, peach 0.5g, mandarin "
    "0.4g, bergamot 0.1g, smallest because it shouts; checkpoint "
    "11.3g fragrance. If any supplier IFRA limit is lower, cut "
    "that note to the limit and top up with alcohol. Cap, shake "
    "daily the first week, cure cool and dark 28 days; paper-test "
    "day 7 and 21, pear first, jasmine-rose heart, vanilla-musk "
    "trail. Patch test one spray on your inner forearm, wait 24 "
    "hours, wash off if it itches."
)


def main():
    # Gate: UTF-8 text of 1 to 900 characters, not only white space.
    assert 1 <= len(RECIPE) <= 900
    assert RECIPE.strip() == RECIPE
    for note in ("pear", "melon", "magnolia", "peach", "mandarin",
                 "bergamot", "jasmine", "lily-of-the-valley", "tuberose",
                 "freesia", "rose", "orchid", "plum", "violet", "musk",
                 "vanilla", "cedar", "blackberry"):
        assert note in RECIPE, note
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
