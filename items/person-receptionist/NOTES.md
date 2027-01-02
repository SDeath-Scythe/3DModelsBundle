# Receptionist

A standing receptionist in a navy trouser suit, with a cream scarf and a blank badge.

- **Size:** 0.53 m wide, 0.36 m deep, 1.67 m high.
- **Origin:** on the floor, in the middle; faces the front. Stands behind a desk.
- **Files:** `person-receptionist.glb`, `person-receptionist.html` (viewer), `person-receptionist.blend`, `scripts/build.py`, `renders/`.

**Parts:** `badge`, `blouse`, `button_1`, `button_2`, `cuff_left`, `cuff_right`, `eye_left`, `eye_right`, `hand_left`, `hand_right`, `head`, `jacket`, `lapels`, `scarf`, `shoe_left`, `shoe_right`, `sole_left`, `sole_right`, `trousers`.

**To recolor:** suit is `suit_blue`, scarf is `scarf_cream`. All materials: `badge_brass`, `shirt_white`, `button_dark`, `eye`, `skin`, `face`, `suit_blue`, `scarf_cream`, `shoe_black`, `sole_dark`. Skin is in the painted picture of `face` and in `skin`; change both in `build.py`.

**Guessed:** everything; this is an invented figure, not a real person, made from our own shapes in `_shared/people.py`. The pattern and clothes are our own too.

**Checks:** `check_item.py` passes (19 parts, 24,476 triangles, 1.08 MB) and the viewer test passes. Reviews are in `reviews/`.
