# Drinks menu

A cream drinks card that stands in a walnut block, for the bar counter and the tables. The lines of text are only drawn.

- **Size:** 0.14 m wide, 0.05 m deep, 0.24 m high.
- **Origin:** on its foot, in the middle; it reads from both sides.
- **Files:** `drink-menu.glb`, `drink-menu.html` (viewer), `drink-menu.blend`, `scripts/build.py`, `renders/`.

**Parts:** `block`, `card`, `edge_left_back`, `edge_left_front`, `edge_right_back`, `edge_right_front`, `glass_back`, `glass_front`, `head_*_back` (3), `head_*_front` (3), `line_*_*_back` (12), `line_*_*_front` (12), `price_*_*_back` (12), `price_*_*_front` (12), `rule_*_back` (2), `rule_*_front` (2), `title_back`, `title_front`.

**To recolor:** card is `card_cream`. All materials: `wood_walnut`, `card_cream`, `label_gold`, `ink_red`, `label_ink`.

**Guessed:** the card.

**Checks:** `check_item.py` passes (68 parts, 1,040 triangles, 0.36 MB) and the viewer test passes. Reviews are in `reviews/`.
