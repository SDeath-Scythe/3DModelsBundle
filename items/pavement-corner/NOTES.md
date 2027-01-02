# Rounded pavement corner

A rounded corner of brick pavement with its kerb, for the four corners of `road-junction`. The bricks match `pavement`.

- **Size:** 2.70 m wide, 2.70 m deep, 0.18 m high.
- **Origin:** on the ground in the middle; the top is z = 0. Turn it for the other corners.
- **Files:** `pavement-corner.glb`, `pavement-corner.html` (viewer), `pavement-corner.blend`, `scripts/build.py`, `renders/`.

**Parts:** `bricks`, `kerb`, `slab`.

**To recolor:** bricks is `paving_brick`. kerb is `concrete_light`. All materials: `paving_brick`, `concrete_light`.

**Guessed:** the size of the curve.

**Checks:** `check_item.py` passes (3 parts, 250 triangles, 0.26 MB) and the viewer test passes. Reviews are in `reviews/`.
