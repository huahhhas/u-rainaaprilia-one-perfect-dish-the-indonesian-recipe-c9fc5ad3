#!/usr/bin/env python3
"""Write one Indonesian recipe — Rendang Daging Sapi — to /output/entry.txt."""
import os
import sys

RECIPE = """Rendang Daging Sapi — Padang, West Sumatra

Ingredients: 1 kg beef chuck, cubed; 1 litre thick coconut milk; 10 shallots; 6 garlic cloves; 8 dried red chillies; 3 cm ginger; 3 cm galangal; 2 cm turmeric; 2 lemongrass stalks; 4 kaffir lime leaves; 2 bay leaves; 1 cinnamon stick; 2 star anise; 1 tbsp tamarind paste; 2 tsp salt.

Blend shallots, garlic, chillies, ginger, galangal and turmeric to a smooth paste. Simmer the coconut milk, stirring, until the oil splits and it smells nutty, about 15 minutes. Stir in the paste, lemongrass, lime leaves, bay leaves, cinnamon and star anise; cook 5 minutes. Add beef and tamarind, season with salt, then cook low and slow, uncovered, 2.5-3 hours, stirring often, until the sauce is a dark mahogany paste clinging to the meat and oil glistens at the edges. Rest 15 minutes; serve with steamed rice.

The kitchen fills with lemongrass, cinnamon and toasted coconut; the beef turns meltingly tender, each cube lacquered in rich, spicy, deep savoury sauce."""


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    text = RECIPE.strip() + "\n"
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {out}")


if __name__ == "__main__":
    main()

