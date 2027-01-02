# Granite beam

A band of polished dark granite for the top of a row of columns, or for the foot of a wall. It repeats side by side.

- **Size:** 2.40 m wide, 1.00 m deep, 0.80 m high.
- **Origin:** middle of the lower edge; the outer face is on y = 0.
- **Files:** `granite-beam.glb`, `granite-beam.html` (viewer), `granite-beam.blend`, `scripts/build.py`, `renders/`.

**Parts:** `core`, `slab_back_*` (2), `slab_front_*` (2), `slab_top_*` (2), `slab_under_*` (2).

**To recolor:** stone is `granite_dark`. All materials: `granite_dark`.

**Guessed:** slab joints.

**Checks:** `check_item.py` passes (9 parts, 876 triangles, 0.30 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The ends are granite now, not metal.
