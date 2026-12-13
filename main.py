import os

RECIPE = """Citrus Rose, an original inspired-by blend (makes 30 ml)

You need: a glass bottle, 25 ml perfumer's alcohol, essential oils.

1. Add to the bottle: 12 drops Sicilian orange, 8 drops bergamot.
2. Add the heart: 10 drops May rose (or rose geranium), 6 drops jasmine,
   4 drops lychee fragrance oil.
3. Add the base: 6 drops patchouli, 4 drops vetiver, 5 drops vanilla,
   4 drops white musk fragrance oil.
4. Pour in the alcohol, cap, and shake for 30 seconds.
5. Rest it in a dark cupboard for 10 days, shaking once a day. The citrus
   softens and the rose takes over, which is the point.
6. Spray once on skin; patch-test first and keep it off broken skin.

Bright orange first, rose and lychee in the middle, and a clean
patchouli-vanilla dry-down that lasts about four hours.
"""


def main():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
