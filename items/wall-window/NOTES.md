# Wall with a window opening

A painted wall, seen from inside, with an opening of 1.80 x 1.70 m and a stone sill for `window`.

- **Size:** 2.40 m wide, 0.22 m deep, 2.70 m high.
- **Origin:** on the floor, middle; the room face is on y = 0. The sill is at 0.60 m.
- **Files:** `wall-window.glb`, `wall-window.html` (viewer), `wall-window.blend`, `scripts/build.py`, `renders/`.

**Parts:** `sill`, `wall`.

**To recolor:** paint is `paint_wall`. All materials: `stone_sill`, `paint_wall`.

**Guessed:** wall thickness of 0.20 m and the sill height.

**Checks:** `check_item.py` passes (2 parts, 252 triangles, 0.06 MB) and the viewer test passes. Reviews are in `reviews/`.
