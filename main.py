"""Writes one short inspired-by perfume recipe to entry.txt."""

import os

CHAR_LIMIT = 1000

RECIPE = (
    "Good Girl, inspired: a 50g kitchen batch at 20% strength.\n"
    "Concentrate (fragrance oils), 10.0g total. Top: almond 0.8g, coffee 1.2g. "
    "Heart: tuberose 2.0g, jasmine sambac 1.6g. "
    "Base: tonka bean 1.8g, cacao 1.0g, vanilla 1.6g.\n"
    "1) Set a clean amber glass bottle on a 0.1g kitchen scale and tare it. "
    "Weigh in the base notes first, then the heart, then the top, "
    "taring between each one.\n"
    "2) Swirl gently for a minute until the blend looks even.\n"
    "3) Add 40.0g perfumer's alcohol, cap tightly, and shake for 30 seconds.\n"
    "4) Macerate in a cool, dark cupboard for 14 days. Shake once a day "
    "for the first week, then leave it alone, and rest it 2 more days "
    "before bottling.\n"
    "5) Patch test before wearing: dab one drop inside your elbow, wait "
    "24 hours, and skip it if you see redness or feel itching.\n"
    "Keep away from eyes, flames and children, and label the bottle with "
    "the date. The almond-coffee opening melts into white florals over a "
    "warm tonka, cacao and vanilla base."
)


def main() -> None:
    text = RECIPE.strip()
    if not 1 <= len(text) <= CHAR_LIMIT:
        raise ValueError(f"recipe is {len(text)} chars, limit is {CHAR_LIMIT}")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(f"wrote {len(text)} characters")


if __name__ == "__main__":
    main()
