import os

ENTRY = """Velvet Espresso Vanilla — room simmer, 2–3 hours
Need: 750 ml water; 18 g (2 tbsp) coffee beans, lightly cracked; 1 vanilla pod, split, seeds scraped, pod in; 5 g cocoa nibs; 5 cm orange peel, no pith; 2 cardamom pods, bruised; 1 tsp brown sugar.
1. Add all to a small pan; warm on low 8 min until tiny bubbles edge it. Never boil: boiling bitters coffee, fades vanilla.
2. Simmer uncovered, lowest heat, 20 min (12 softer; +6 g beans stronger). Below half? Add 100 ml hot water.
3. Rest off heat 10 min; leave pan in room.
Scent: warm espresso wrapped in creamy vanilla and cocoa, lifted by orange-cardamom — a hotel lounge, never sweet or sharp.
Room only: do not drink or apply to skin; never leave unattended; ventilate if strong. Reheat once next day with 250 ml water, then discard.
"""


def main():
    # Gate: /output/entry.txt must be 1-800 characters of UTF-8 text.
    assert 1 <= len(ENTRY) <= 800, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
