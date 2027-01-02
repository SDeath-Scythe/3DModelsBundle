# Tea and coffee tray

A wood tray with a steel kettle, two cups with saucers and spoons, and a box of tea, coffee and sugar.

- **Size:** 0.48 m wide, 0.30 m deep, 0.22 m high.
- **Origin:** on the floor in the middle of the item.
- **Files:** `kettle-tray.glb`, `kettle-tray.html` (viewer), `kettle-tray.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** the kettle and both cups are groups of their own.

**Parts:** `box_floor`, `box_side_back`, `box_side_front`, `box_side_left`, `box_side_middle_*` (2), `box_side_right`, `cup_body_*` (2), `cup_handle_*` (2), `saucer_*` (2), `spoon_bowl_*` (2), `spoon_handle_*` (2), `cup_*` (2), `kettle_body`, `kettle_foot`, `kettle_handle`, `kettle_knob`, `kettle_lid`, `kettle_spout`, `kettle_switch`, `kettle`, `kettle_base`, `sachet_*` (16), `sachet_edge_*` (16), `tray_floor`, `tray_handle_left`, `tray_handle_right`, `tray_side_back`, `tray_side_front`, `tray_side_left`, `tray_side_right`.

**To recolor:** tray is `wood_walnut`. All materials: `wood_walnut`, `china_white`, `metal_silver`, `plastic_black`, `light_blue`, `paper_green`, `paper_red`, `paper_brown`, `paper_white`.

**Guessed:** the sachets, which are plain colours.

**Checks:** `check_item.py` passes (64 parts, 16,196 triangles, 0.76 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The switch sits in the handle, and the sachets no longer flicker.
