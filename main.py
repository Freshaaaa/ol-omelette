import os

ENTRY = """One Pan, One Perfect Omelette. Whisk 3 large eggs with 2 tbsp milk, 1/4 tsp salt and a pinch of pepper until just combined. Melt 1 tbsp butter in a 20 cm non-stick pan over medium heat until it foams, about 1 minute. Pour in the eggs and stir gently with a spatula for 20 seconds, then let them set for 30 seconds. Scatter 30 g grated cheddar and 2 tbsp chopped chives over one half, fold the other half over, and slide onto a warm plate after 30 seconds more. Total: 3 minutes, golden outside, just-set inside. Variations: (1) Mushroom and thyme: fry 50 g sliced mushrooms first, 3 minutes, then add the eggs. (2) Smoked salmon and dill: fold in 30 g salmon and dill off the heat. Tips: (1) Never over-beat the eggs or the omelette turns tough. (2) Take the pan off the heat 10 seconds early; the eggs finish cooking on the plate. (3) Warm the plate so the butter stays glossy."""

GATE_MIN = 1
GATE_MAX = 1000


def main():
    n = len(ENTRY)
    assert GATE_MIN <= n <= GATE_MAX, f"entry is {n} chars, gate is {GATE_MIN}..{GATE_MAX}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({n} chars)")


if __name__ == "__main__":
    main()
