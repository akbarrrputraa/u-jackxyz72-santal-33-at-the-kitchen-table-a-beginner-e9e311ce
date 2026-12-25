"""Write a beginner Santal 33-inspired perfume recipe to /output/entry.txt."""

import os

RECIPE = """Santal 33-Inspired Kitchen Perfume (100 g)
Weigh into a clean glass beaker:
Perfumer's alcohol 77.5 g; sandalwood oil 7.0 g; cedarwood oil 4.0 g; ambroxan (ambrox) 4.0 g; iris accord 2.5 g; violet (alpha-ionone) 2.0 g; papyrus (cypriol oil) 1.5 g; cardamom oil 0.8 g; leather accord 0.7 g. Total: 100.0 g.
1. Stir ambroxan into the alcohol until dissolved (warm-water bath; never a flame).
2. Add sandalwood, cedar, papyrus, leather; stir 1 minute. Add iris, violet, then cardamom last; stir again.
3. Bottle in dark glass, cap tightly. Macerate cool and dark for 4 weeks: shake daily in week 1, then weekly. Woods and iris soften as leather settles.
4. Cure 1 more week, filter if cloudy, then bottle. Best after 5 weeks total.
Patch-test warning: dab a little on your inner elbow, wait 24 hours, and do not wear it if redness, itching or burning occurs. Avoid eyes/broken skin. Flammable: keep from heat/flame. Personal use; follow suppliers' skin-safe limits.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
