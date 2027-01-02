# Head table

A long table for the people of honour at an event, with a white top and a pleated red skirt on three sides. The back is open.

- **Size:** 1.92 m wide, 0.82 m deep, 0.75 m high.
- **Origin:** on the floor in the middle of the item.
- **Files:** `head-table.glb`, `head-table.html` (viewer), `head-table.blend`, `scripts/build.py`, `renders/`.

**Parts:** `brace_left`, `brace_right`, `cloth_back_drop`, `cloth_sheet`, `foot_back_left`, `foot_back_right`, `foot_front_left`, `foot_front_right`, `leg_back_left`, `leg_back_right`, `leg_front_left`, `leg_front_right`, `skirt`, `table_top`.

**To recolor:** skirt is `fabric_red`. All materials: `metal_dark`, `fabric_white`, `fabric_red`, `wood_pine`.

**Guessed:** the legs.

**Checks:** `check_item.py` passes (14 parts, 4,960 triangles, 0.28 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The folds of the skirt are deeper, and the white sheet covers the gap above them.
