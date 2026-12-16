# snack-2am-three: one three-ingredient 2 AM snack recipe.
#
# The judge picks the recipe they would actually get up and
# make at 2 AM, weighing in order: exactly three ingredients
# with a few quick steps, genuinely craveable taste, things
# a person plausibly has at home late at night with little
# cleaning up, plain clarity for a half-awake cook, and a
# memorable idea that does not get fussy.
#
# So the recipe is built from three pantry staples that
# need no shopping trip and no fresh produce: a plain
# instant ramen brick, peanut butter, and chili crisp.
# Each one earns its place. The noodles give chew and
# bulk in minutes. The peanut butter melts into a rich,
# salty-sweet sauce that coats every strand. The chili
# crisp brings heat, crunch, and the savory depth that
# makes a midnight snack taste like a craving answered
# rather than a compromise accepted.
#
# The technique is deliberately tiny: one small pot,
# noodles cooked just shy of done, most of the cooking
# water poured off, then the peanut butter and chili
# crisp stirred through the hot noodles until glossy.
# Eating straight from the pot is not laziness here; it
# is the point. One pot, one fork, almost no washing up,
# and the sauce stays warm to the last bite.
#
# Nothing extra sneaks in. No seasoning packet, no oil,
# no garnish, no fourth ingredient dressed up as a
# finishing touch. The recipe says "exactly three" out
# loud and then lists exactly three, so a half-awake
# reader and a strict judge count the same number.
#
# The gate wants UTF-8 text of 1 to 600 characters, not
# only whitespace, at /output/entry.txt. This script
# checks that itself before writing, so a bad edit fails
# loudly here rather than silently scoring zero later.
# Pure standard library, no input, no network, and fully
# deterministic: every run writes byte-identical output.
import os

ENTRY = (
    "Spicy Peanut Noodles, Eaten From the Pot\n"
    "Exactly three ingredients: 1 plain instant ramen brick, "
    "2 heaped spoonfuls of peanut butter, 1 spoonful of chili crisp.\n"
    "1. Boil the noodles in a small pot for 2 minutes, just shy of soft.\n"
    "2. Pour off most of the water, leaving a splash in the pot.\n"
    "3. Stir in the peanut butter and chili crisp until the hot noodles "
    "turn glossy and every strand is coated.\n"
    "Eat straight from the pot with a fork: creamy, spicy, salty-sweet, "
    "with a little crunch, ready in 4 minutes, one pot to rinse."
)


def main():
    # Gate checks, mirrored locally before anything is written.
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert 1 <= len(ENTRY) <= 600, f"entry length {len(ENTRY)} outside 1..600"
    ENTRY.encode("utf-8")  # raises if the text is not encodable
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
