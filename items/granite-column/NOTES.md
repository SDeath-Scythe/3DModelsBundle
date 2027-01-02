# Granite column

A square column clad in polished dark granite, 1 m wide and 3.4 m high, for the front of the ground floor.

- **Size:** 1.00 m wide, 1.00 m deep, 3.40 m high.
- **Origin:** on the floor in the middle of the item.
- **Files:** `granite-column.glb`, `granite-column.html` (viewer), `granite-column.blend`, `scripts/build.py`, `renders/`.

**Parts:** `core`, `slab_*_back` (3), `slab_*_front` (3), `slab_*_left` (3), `slab_*_right` (3).

**To recolor:** stone is `granite_dark`. All materials: `metal_dark`, `granite_dark`.

**Guessed:** slab joints.

**Checks:** `check_item.py` passes (13 parts, 1,308 triangles, 0.32 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** It stands on the floor now. Before, it stopped 2 mm above it.
