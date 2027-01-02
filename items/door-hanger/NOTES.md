# Do not disturb card

A teal card with a moon and the words DO NOT DISTURB in cream. A slit lets it slip over the door handle.

- **Size:** 0.08 m wide, 0.00 m deep, 0.21 m high.
- **Origin:** at the middle of the round hole; the back is on y = 0.
- **Files:** `door-hanger.glb`, `door-hanger.html` (viewer), `door-hanger.blend`, `scripts/build.py`, `renders/`.

**Parts:** `card`, `line_*` (2), `moon`, `words_*` (3).

**To recolor:** card is `card_teal`. All materials: `card_teal`, `card_cream`.

**Guessed:** the design. It is our own, not from a photo.

**Checks:** `check_item.py` passes (7 parts, 908 triangles, 0.04 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** Two pieces of the card overlapped, which showed as a dark line. The words are now clear of the card as well.
