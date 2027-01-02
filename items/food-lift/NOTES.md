# Food lift

A small lift for plates in a white casing, 90 x 90 cm, that stands in a corner from floor to ceiling. Use one on every floor it serves, one above the other.

- **Size:** 0.90 m wide, 1.03 m deep, 2.70 m high.
- **Origin:** on the floor in the middle of the casing. The hatch is the front.
- **Files:** `food-lift.glb`, `food-lift.html` (viewer), `food-lift.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** `door_top` slides up 0.36 m and `door_bottom` slides down 0.36 m.

**Parts:** `button_arrow_down`, `button_arrow_up`, `button_down`, `button_ring_down`, `button_ring_up`, `button_up`, `cabin_back`, `cabin_floor`, `cabin_left`, `cabin_right`, `cabin_top`, `casing_back`, `casing_front`, `casing_left`, `casing_right`, `display`, `display_arrow`, `lip_bottom`, `panel_bottom`, `door_bottom`, `lip_top`, `panel_top`, `door_top`, `hatch_frame`, `panel`, `plinth`, `shelf`, `shelf_rail_left`, `shelf_rail_right`, `sill`.

**To recolor:** casing is `laminate_white`. All materials: `light_amber`, `plastic_black`, `metal_satin`, `steel_inside`, `laminate_white`, `steel_brushed`.

**Guessed:** all of it.

**Checks:** `check_item.py` passes (28 parts, 4,540 triangles, 0.16 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The sill touches the casing, and the two hatch doors no longer rub on their frame.
