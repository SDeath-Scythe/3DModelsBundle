# Brick pavement

A square of small paving bricks in a warm grey with some red ones. It repeats in both directions.

- **Size:** 2.40 m wide, 2.40 m deep, 0.12 m high.
- **Origin:** middle; the walking surface is z = 0 and it goes down from there.
- **Files:** `pavement.glb`, `pavement.html` (viewer), `pavement.blend`, `scripts/build.py`, `renders/`.

**Parts:** `bricks`, `slab`.

**To recolor:** bricks is `paving_brick`. All materials: `paving_brick`, `concrete_light`.

**Guessed:** brick size and pattern.

**Checks:** `check_item.py` passes (2 parts, 24 triangles, 0.25 MB) and the viewer test passes. Reviews are in `reviews/`.
