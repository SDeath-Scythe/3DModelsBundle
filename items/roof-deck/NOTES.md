# Deck boards

Section of brown roof deck, 2.4 by 1.8 m, in twelve rows of boards with dark gaps. It repeats in both directions.

- **Size:** 240.0 cm wide, 180.0 cm deep, 4.6 cm high.
- **Origin:** top of the boards on the floor line, middle of the section.
- **Files:** `roof-deck.glb`, `roof-deck.html` (viewer), `roof-deck.blend`, `scripts/build.py`, `renders/`.

**Parts:** `boards`, `screws`, `under`.

**To recolor:** boards is `wood_deck`. All materials: `wood_deck`, `steel_dull`, `deck_gap`.

**Guessed:** the width of the boards.

**Checks:** `check_item.py` passes (3 parts, 4,008 triangles, 0.41 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** the board joints are staggered.
