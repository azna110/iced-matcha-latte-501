import os

ENTRY = """Iced Matcha Latte (1 glass)
4 g ceremonial matcha, sifted
60 g water, 75°C
150 g cold whole milk
10 g honey
90 g ice

1. Whisk matcha with the 75°C water in a fast W for 20 seconds, till frothy, no lumps. Stir in honey while warm.
2. Fill a tall glass with ice, add milk, then pour matcha slowly over an ice cube so it layers green on top.
3. Stir once, drink cold.

Tip: 75°C, never boiling — hotter scorches matcha bitter, colder leaves it clumpy.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
