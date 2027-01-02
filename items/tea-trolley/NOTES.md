# Serving trolley

A white trolley with three shelves between steel posts, on four wheels, for serving tea and clearing tables.

- **Size:** 0.81 m wide, 0.46 m deep, 0.93 m high.
- **Origin:** on the floor in the middle of the item.
- **Files:** `tea-trolley.glb`, `tea-trolley.html` (viewer), `tea-trolley.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** `castor_1` to `castor_4` turn.

**Parts:** `castor_*_axle` (4), `castor_*_fork_a` (4), `castor_*_fork_b` (4), `castor_*_plate` (4), `castor_*_wheel` (4), `castor_*` (4), `handle_left`, `handle_right`, `post_*` (4), `rail_*_back` (2), `rail_*_front` (2), `tray_*` (3), `tray_*_end_a` (3), `tray_*_end_b` (3), `tray_*_rim_back`, `tray_*_rim_front`.

**To recolor:** trays is `laminate_white`. All materials: `metal_silver`, `plastic_grey`, `rubber_black`, `laminate_white`.

**Guessed:** castors and tray edges.

**Checks:** `check_item.py` passes (41 parts, 6,924 triangles, 0.25 MB) and the viewer test passes. Reviews are in `reviews/`.
