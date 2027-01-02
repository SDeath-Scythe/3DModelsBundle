# Luggage rack

A folding stand in brown wood with four dark straps across the top, to hold an open suitcase.

- **Size:** 0.62 m wide, 0.43 m deep, 0.48 m high.
- **Origin:** on the floor in the middle of the item.
- **Files:** `luggage-rack.glb`, `luggage-rack.html` (viewer), `luggage-rack.blend`, `scripts/build.py`, `renders/`.

**Parts:** `foot_inner_left`, `foot_inner_right`, `foot_outer_left`, `foot_outer_right`, `leg_inner_left`, `leg_inner_right`, `leg_outer_left`, `leg_outer_right`, `low_rail_inner`, `low_rail_outer`, `pivot_cap_left`, `pivot_cap_right`, `pivot_left`, `pivot_right`, `strap_*` (4), `top_rail_inner`, `top_rail_outer`.

**To recolor:** straps is `fabric_strap`. All materials: `rubber_black`, `wood_walnut`, `metal_silver`, `fabric_strap`.

**Guessed:** the whole piece.

**Checks:** `check_item.py` passes (20 parts, 6,320 triangles, 0.54 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The legs stand on their rubber feet. They used to go 2 mm into the floor.
