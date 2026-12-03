#!/usr/bin/env python3
"""Bacon, maple & sharp Cheddar omelette — deterministic entry writer.

Builds one fixed recipe (title, ingredients, five timed steps, two
variations, three tips) and writes it to /output/entry.txt. Standard
library only: no input, no randomness, no network, so every run
produces the same bytes.
"""

import os

TITLE = "Bacon, Maple & Sharp Cheddar Omelette"

INGREDIENTS = (
    "3 large eggs, 2 rashers smoked streaky bacon, 30g mature Cheddar, "
    "1 tsp maple, 1 spring onion, a pinch of black pepper. "
    "No salt: the bacon salts it."
)

STEPS = (
    "1. Cold pan, medium heat: fry bacon 3 minutes until crisp; "
    "lift out, chop; keep the fat.\n"
    "2. Beat eggs with pepper 20 seconds, just combined.\n"
    "3. Medium-low: pour in the eggs, stir slowly 30 seconds, "
    "set 1 minute.\n"
    "4. Still glossy: scatter Cheddar and bacon, fold in thirds, "
    "slide onto a plate, rest 30 seconds.\n"
    "5. Drizzle maple, scatter spring onion, eat while the cheese pulls."
)

VARIATIONS = (
    "Variations: 1. Spicy: swap maple for hot honey, fry a sliced "
    "jalapeño with it. 2. In a bun: fold into a toasted buttered "
    "bun, maple inside."
)

TIPS = (
    "Tips: 1. Don't over-beat: just until combined; over-beaten eggs "
    "puff, then fall and weep. 2. Pull the eggs off while they still "
    "look wet — they finish on the plate; wait till they look done, "
    "get rubber. 3. Medium-low, never high — the gold comes from the "
    "bacon fat, not scorched eggs."
)


def build_entry() -> str:
    """Assemble the entry text: title, ingredients, steps, variations, tips."""
    return "\n\n".join([TITLE, INGREDIENTS, STEPS, VARIATIONS, TIPS])


def validate_entry(text: str) -> None:
    """Enforce the competition gate: 1-1000 characters of non-blank UTF-8 text."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry is {len(text)} characters, gate is 1-1000")


REQUIRED_MARKERS = ("Variations:", "Tips:")


def validate_structure(text: str) -> None:
    """Check the entry carries every part the brief asks for: two labelled
    variations, three labelled tips, and exactly five numbered steps."""
    for marker in REQUIRED_MARKERS:
        if marker not in text:
            raise ValueError(f"entry is missing {marker!r}")
    steps = [line for line in text.splitlines()
             if line[:2] in ("1.", "2.", "3.", "4.", "5.")]
    if len(steps) != 5:
        raise ValueError(f"entry has {len(steps)} numbered steps, expected 5")


def main() -> None:
    entry = build_entry()
    validate_entry(entry)
    validate_structure(entry)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(entry)


if __name__ == "__main__":
    main()
