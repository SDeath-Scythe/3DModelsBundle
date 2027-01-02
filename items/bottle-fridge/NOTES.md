# Bottle fridge

A low black fridge with a lit glass door that opens, for under the bar counter, with three rows of small blue, green and brown bottles.

- **Size:** 0.60 m wide, 0.55 m deep, 0.84 m high.
- **Origin:** on the floor, middle; the back is on y = 0 and it comes forward into the room.
- **Files:** `bottle-fridge.glb`, `bottle-fridge.html` (viewer), `bottle-fridge.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** The door opens.

**Parts:** `back`, `bottles_*` (3), `caps_*` (3), `door_glass`, `door_handle`, `door_handle_foot_*` (2), `door_rail_*` (2), `door_stile_*` (2), `door`, `floor`, `foot`, `labels_*` (3), `lamp`, `lining_back`, `lining_left`, `lining_right`, `roof`, `shelf_*` (2), `side_left`, `side_right`.

**To recolor:** fridge is `fridge_black`. All materials: `fridge_black`, `glass_brown`, `glass_green_small`, `glass_water`, `cap_1`, `cap_2`, `cap_3`, `glass_door`, `steel_polished`, `rubber_black`, `label_1`, `label_2`, `label_3`, `light_cool`, `fridge_inside`.

**Guessed:** size and the bottles.

**Checks:** `check_item.py` passes (29 parts, 55,908 triangles, 1.71 MB) and the viewer test passes. Reviews are in `reviews/`.
