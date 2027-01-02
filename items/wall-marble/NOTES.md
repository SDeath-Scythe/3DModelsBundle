# Marble feature wall

A feature wall, 2.4 m wide, of three tall marble slabs with grey veins, for behind a reception desk or in a lobby.

- **Size:** 2.40 m wide, 0.12 m deep, 2.70 m high.
- **Origin:** on the floor, middle; the stone face is on y = 0.
- **Files:** `wall-marble.glb`, `wall-marble.html` (viewer), `wall-marble.blend`, `scripts/build.py`, `renders/`.

**Parts:** `joint_*` (2), `slab_*` (3), `wall`.

**To recolor:** stone is `marble_grey`. All materials: `metal_joint`, `marble_grey`, `paint_wall`.

**Guessed:** joint width.

**Checks:** `check_item.py` passes (6 parts, 360 triangles, 0.16 MB) and the viewer test passes. Reviews are in `reviews/`.
