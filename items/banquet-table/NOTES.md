# Round banquet table

A round table, 1.5 m across, with a white top and a pleated gold skirt down to the floor. Six chairs fit round it.

- **Size:** 1.61 m wide, 1.61 m deep, 0.75 m high.
- **Origin:** on the floor in the middle of the item.
- **Files:** `banquet-table.glb`, `banquet-table.html` (viewer), `banquet-table.blend`, `scripts/build.py`, `renders/`.

**Parts:** `brace_*` (4), `cloth_top`, `foot_*` (4), `leg_*` (4), `skirt`, `skirt_band`, `table_top`.

**To recolor:** skirt is `fabric_gold`. All materials: `metal_dark`, `fabric_white`, `fabric_gold`, `wood_pine`.

**Guessed:** the legs, which the skirt hides, so there are none.

**Checks:** `check_item.py` passes (16 parts, 8,976 triangles, 0.42 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The folds of the skirt are deeper, and the skirt sits against the table.
