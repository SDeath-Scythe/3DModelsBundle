# Minibar fridge

A small black fridge with a door that opens, two glass shelves, door racks, bottles, cans and snacks.

- **Size:** 0.45 m wide, 0.77 m deep, 0.57 m high.
- **Origin:** on the floor in the middle of the item.
- **Files:** `minibar.glb`, `minibar.html` (viewer), `minibar.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** `door` turns on its right edge. The model shows it open; turn it 88 degrees to close it.

**Parts:** `back`, `bottom`, `can_low_*` (4), `can_top_*` (3), `cooling_unit`, `door_bottle_*` (3), `door_bottle_*_cap` (3), `door_can_*` (4), `door_handle`, `door_liner`, `door_panel`, `door_seal_bottom`, `door_seal_left`, `door_seal_right`, `door_seal_top`, `hinge_arm_bottom`, `hinge_arm_top`, `hinge_knuckle_bottom`, `hinge_knuckle_top`, `rack_floor_*` (2), `rack_front_*` (2), `rack_side_left_*` (2), `rack_side_right_*` (2), `door`, `foot_*` (4), `hinge_pin_bottom`, `hinge_pin_top`, `hinge_plate_bottom`, `hinge_plate_top`, `light`, `liner_back`, `liner_bottom`, `liner_left`, `liner_right`, `liner_top`, `shelf_*` (2), `shelf_edge_*` (2), `shelf_rest_left_*` (2), `shelf_rest_right_*` (2), `side_left`, `side_right`, `snack_*` (2), `top`, `water_*` (4), `water_*_cap` (4).

**To recolor:** All materials: `paint_black`, `can_red`, `can_gold`, `plastic_white`, `bottle_green`, `bottle_clear`, `cap_blue`, `metal_chrome`, `glass_black`, `rubber_grey`, `glass_clear`, `light_cold`, `choc_brown`.

**Guessed:** the whole piece. No photo showed the inside. No brands.

**Checks:** `check_item.py` passes (74 parts, 12,444 triangles, 0.43 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The door had opened the wrong way, through the fridge. It opens to the front now, it has hinges, and the shelves leave room for the bottles in the door.
