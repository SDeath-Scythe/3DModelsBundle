# Narrow plain outside wall section

A narrow plain cream stone wall, 0.8 m wide and one floor high, for gaps where a full section is too wide.

- **Size:** 0.80 m wide, 0.25 m deep, 3.20 m high.
- **Origin:** on the floor line z = 0, middle; the outer face of the wall is on y = 0 and looks to the front. The wall goes back from it.
- **Files:** `facade-plain-narrow.glb`, `facade-plain-narrow.html` (viewer), `facade-plain-narrow.blend`, `scripts/build.py`, `renders/`.

**Parts:** `wall`.

**To recolor:** stone is `stone_cream`. All materials: `stone_cream`.

**Guessed:** wall thickness of 0.25 m.

**Checks:** `check_item.py` passes (1 parts, 12 triangles, 0.25 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** Made after the review of the walls, so that no wide section has to be squeezed and all stones keep the same size.
