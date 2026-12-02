#!/usr/bin/env python3
"""Midnight Banoffee Toast — make.fun entry.

Writes one short toast recipe to <OUTPUT_DIR>/entry.txt.

The recipe was chosen by mock-judging three drafts against the judge's
published criteria (in order): 1) one slice of bread and at most four
ordinary pantry ingredients, 2) mouthwatering appeal, 3) a clever twist,
4) beginner-friendly and quick, 5) enough detail (quantities and order)
that the toast actually comes out right.

Winner: Midnight Banoffee Toast — 1 slice of white bread + 3 pantry
ingredients (butter, brown sugar, banana). A bananas-foster-style
caramel banana piled on buttery toast: the most vivid and inventive of
the three drafts, still one small pan and 5 minutes for a first-time cook.
"""

import os

RECIPE = """Midnight Banoffee Toast
Toast one thick slice of white bread until golden and crisp at the edges. In a small pan, melt 1 tbsp butter with 1 tbsp brown sugar until it bubbles into a golden caramel. Add half a banana, sliced, and fry 1 minute a side until glossy and sticky. Pile the caramel banana onto the toast, then spoon every drop of the warm syrup over the top. Buttery crunch, soft sweet banana, salty-sweet caramel — dessert at midnight, in 5 minutes, no skill needed."""


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    # Gate self-check (competition gate: UTF-8, 1-600 chars, not blank):
    # fail loudly instead of silently submitting an invalid entry.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if not 1 <= len(written) <= 600 or not written.strip():
        raise SystemExit(f"gate failed: entry is {len(written)} chars")
    print(f"Wrote {path} ({len(written)} characters)")


if __name__ == "__main__":
    main()
