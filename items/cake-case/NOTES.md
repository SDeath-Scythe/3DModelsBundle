# Cake display case

Glass display case on a white base, with two lit glass shelves of cakes, tarts and croissants and sliding doors at the back.

- **Size:** 1.20 m wide, 0.65 m deep, 1.25 m high.
- **Origin:** floor, middle of the case; guests stand in front (the minus y side).
- **Files:** `cake-case.glb`, `cake-case.html` (viewer), `cake-case.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** Slide a door open.

**Parts:** `back_post_left`, `back_post_right`, `base`, `berry_cake_berries`, `berry_cake_layer_*` (3), `chocolate_cake_berries`, `chocolate_cake_layer_*` (4), `cream_cake_berries`, `cream_cake_layer_*` (6), `croissant_*` (6), `dessert_*_*` (9), `dessert_cream_*_*` (9), `door_glass_left`, `door_glass_right`, `door_grip_left`, `door_grip_right`, `door_left`, `door_rail_high`, `door_rail_low`, `door_right`, `floor_plate`, `foot`, `glass_cup_*_*` (9), `glass_front`, `glass_left`, `glass_right`, `lid`, `light`, `plate_berry_cake`, `plate_chocolate_cake`, `plate_cream_cake`, `shelf_*` (2), `shelf_light_*` (2), `shelf_rest_*_left` (2), `shelf_rest_*_right` (2), `tart_*_filling` (8), `tart_*_fruit` (8), `tart_*_shell` (8), `tray_croissants`, `tray_tarts`.

**To recolor:** base is `paint_white`, berries is `cake_berry`. All materials: `steel_brushed`, `paint_white`, `cake_berry`, `cake_sponge`, `cake_cream`, `cake_chocolate`, `cake_crust`, `glass_thin`, `stone_grey`, `foot_dark`, `glass_cup`, `light_warm`, `render_white`, `wood_oak`.

**Guessed:** the cakes and the doors.

**Checks:** `check_item.py` passes (102 parts, 36,972 triangles, 1.62 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** clearer glass, croissants with long bent ends, and a picture with a door open.
