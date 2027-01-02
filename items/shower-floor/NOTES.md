# Shower floor without a step

The floor of a shower that a wheelchair can roll into: small rough grey tiles that fall gently to a long steel drain.

- **Size:** 1.20 m wide, 1.20 m deep, 0.01 m high.
- **Origin:** on the floor, in the middle of the back edge; the back is on y = 0.
- **Files:** `shower-floor.glb`, `shower-floor.html` (viewer), `shower-floor.blend`, `scripts/build.py`, `renders/`.

**Parts:** `bed`, `channel`, `grate`, `grate_edge_*` (2), `tiles`.

**To recolor:** tiles are `tile_rough`, joints are `grout_grey`, grate is `steel_satin`. All materials: `grout_grey`, `hole_dark`, `steel_satin`, `tile_rough`.

**Guessed:** the tile size; the slight fall to the drain is left out because it can't be seen.

**Checks:** `check_item.py` passes (6 parts, 7,296 triangles, 0.51 MB) and the viewer test passes. Reviews are in `reviews/`.
