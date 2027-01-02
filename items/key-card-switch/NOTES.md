# Key card switch

The switch by a room's door that turns the lights on while a key card stands in its slot, in a brass plate with a small green light. The card comes out.

- **Size:** 0.09 m wide, 0.02 m deep, 0.10 m high.
- **Origin:** in the middle of the plate; the back is on y = 0.
- **Files:** `key-card-switch.glb`, `key-card-switch.html` (viewer), `key-card-switch.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** `card` lifts out.

**Parts:** `card_band`, `card_body`, `card`, `card_mark`, `light`, `plate`, `pocket_back`, `pocket_floor`, `pocket_front`, `pocket_side_l`, `pocket_side_r`.

**To recolor:** plate is `metal_brass_brushed`. All materials: `card_teal`, `card_cream`, `ink`, `light_on`, `metal_brass_brushed`, `switch_white`.

**Guessed:** the design. It is our own, not from a photo.

**Checks:** `check_item.py` passes (10 parts, 1,932 triangles, 0.07 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The sides of the pocket stand back from its front, which had shown black lines.
