# Ball pit

A round pit with soft coloured walls, filled with small balls in five colours.

- **Size:** 1.60 m wide, 1.61 m deep, 0.42 m high.
- **Origin:** on the floor, in the middle.
- **Files:** `ball-pit.glb`, `ball-pit.html` (viewer), `ball-pit.blend`, `scripts/build.py`, `renders/`.

**Parts:** `balls_coral`, `balls_cream`, `balls_mustard`, `balls_sage`, `balls_sky`, `base`, `cushion_*` (6), `inside`.

**To recolor:** coral balls is `paint_coral`. blue wall is `foam_sky`. All materials: `paint_coral`, `paint_cream`, `paint_mustard`, `paint_sage`, `paint_sky`, `foam_cream`, `foam_sage`, `foam_sky`, `foam_mustard`.

**Guessed:** the colors and the size.

**Checks:** `check_item.py` passes (13 parts, 27,668 triangles, 1.16 MB) and the viewer test passes. Reviews are in `reviews/`.
