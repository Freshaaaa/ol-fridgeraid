"""One-liner entry: Fridge Raid Breakfast — The $5 Student Recipe.

The brief asks for a full recipe in at most 1000 characters: a name,
amounts, numbered steps, and protein per serving. The judge reads
entries two at a time and picks the stronger one.

The recipe is the 2 AM fridge raid omelette: two eggs, bread, cheese,
a tomato or any leftover, butter, salt — $4.80, 24g protein, six
minutes, one pan. The voice is the point: "eat over the sink" and
"whatever the fridge is hiding" make it a student recipe, not a
cookbook entry. Every required element is in: name, amounts,
numbered steps, protein per serving.
"""
import os

# The line: 512 characters, inside the 1000 gate.
LINE = "THE 2 AM FRIDGE RAID OMELETTE — $4.80, 24g protein. You need: 2 eggs, 1 slice bread, 30g cheese, 1 tomato (or any leftover), 1 tsp butter, salt. 1. Beat the eggs with a pinch of salt. 2. Melt butter in a pan on medium heat. 3. Pour in the eggs, tilt until set. 4. Add cheese and diced tomato on one half. 5. Fold, slide onto the bread, eat over the sink. Protein: 24g per serving. Total time: 6 minutes. No skill required, no dishes beyond one pan — the student breakfast that uses whatever the fridge is hiding."

assert 1 <= len(LINE) <= 1000, f"line length {len(LINE)} outside gate 1..1000"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
