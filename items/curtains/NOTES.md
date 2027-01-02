# Curtains with sheers

Pleated grey curtains tied back with tassels, with light white sheers behind them, all on one ceiling rail.

- **Size:** 2.40 m wide, 0.25 m deep, 2.69 m high.
- **Origin:** on the floor, middle; the back is on y = 0 and it comes forward into the room.
- **Files:** `curtains.glb`, `curtains.html` (viewer), `curtains.blend`, `scripts/build.py`, `renders/`.

**Parts:** `drape_left`, `drape_right`, `gliders_left`, `gliders_right`, `rail_back`, `rail_bracket_back_*` (3), `rail_bracket_front_*` (3), `rail_front`, `sheer_gliders_left`, `sheer_gliders_right`, `sheer_left`, `sheer_right`, `tassel_head_left`, `tassel_head_right`, `tassel_skirt_left`, `tassel_skirt_right`, `tie_hook_left`, `tie_hook_plate_left`, `tie_hook_plate_right`, `tie_hook_right`, `tie_rope_left_*` (2), `tie_rope_right_*` (2).

**To recolor:** All materials: `fabric_drape`, `metal_white`, `fabric_sheer`, `fabric_tie`, `metal_silver`.

**Guessed:** rail, brackets and hem height.

**Checks:** `check_item.py` passes (28 parts, 58,624 triangles, 1.63 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The sheers now hang from gliders on their own rail and the brackets reach the ceiling. Leave the cornice off a wall that has these curtains.
