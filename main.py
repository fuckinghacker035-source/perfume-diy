import os

RECIPE = """Mademoiselle at Home (10 ml roller)
Base: 8 ml jojoba oil + 1 ml perfumer's alcohol.
Top: 6 drops bergamot, 4 drops sweet orange.
Heart: 5 drops rose absolute (or geranium), 4 drops jasmine, 2 drops lychee fragrance oil.
Drydown: 4 drops patchouli, 2 drops vetiver, 3 drops vanilla, 2 drops white musk.
Add base first, then drydown, heart, top. Roll gently, rest 48 hours in the dark, shake once a day. Patch-test first; keep citrus low before sun."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(RECIPE)
