# Notes — Fridge Raid Breakfast: The $5 Student Recipe (B34 batch 2, wave 1)

## The line

"THE 2 AM FRIDGE RAID OMELETTE — $4.80, 24g protein. You need: 2
eggs, 1 slice bread, 30g cheese, 1 tomato (or any leftover), 1 tsp
butter, salt. 1. Beat the eggs with a pinch of salt. 2. Melt butter
in a pan on medium heat. 3. Pour in the eggs, tilt until set. 4. Add
cheese and diced tomato on one half. 5. Fold, slide onto the bread,
eat over the sink. Protein: 24g per serving. Total time: 6 minutes.
No skill required, no dishes beyond one pan — the student breakfast
that uses whatever the fridge is hiding." (512 characters, gate
1..1000)

## Why this one

The brief requires a full recipe: name, amounts, numbered steps,
protein per serving — all inside 1000 characters. The judge reads
entries two at a time and picks the stronger one.

The line does the requirements and the voice:

- Complete: name, every amount, five numbered steps, protein per
  serving (24g), total time (6 minutes), cost ($4.80, under the $5
  cap).
- Voice: "2 AM", "eat over the sink", "whatever the fridge is
  hiding" — this is a student recipe, not a cookbook entry. The
  "or any leftover" in the ingredients is the fridge-raid idea
  itself: the recipe adapts to what is actually in the fridge.
- Tight: 512 characters, about half the gate — every word earns its
  place, and nothing a student would skip is in it.

Alternatives considered and dropped:

- A rice-and-egg bowl: the steps are longer to write and the protein
  per serving is harder to state honestly in one line.
- A smoothie: no pan, no cooking, and "raid the fridge" deserves
  heat and a fold.

## Gate

`/output/entry.txt` must be UTF-8 text of 1 to 1000 characters, not
only whitespace. The line is 512 characters. Verified locally:
`python3 main.py` writes the line and it reads back at 512
characters, inside the gate.

## Build

Built in-session, tested in-session: `python3 main.py` exits 0 and
writes the exact line above to `/output/entry.txt` (512 chars).
Re-check after final edit (4 Des 13:57 WIB): re-ran, exit 0, length
confirmed 512.
