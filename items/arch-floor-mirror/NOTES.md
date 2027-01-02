# Arched floor mirror

Tall floor mirror with an arched top and a thin brass frame, leaning on the wall.

- **Size:** 1.00 m wide, 0.27 m deep, 1.89 m high.
- **Origin:** on the wall at the floor, middle; the wall is y = 0 and the foot of the mirror stands 24 cm in front of it.
- **Files:** `arch-floor-mirror.glb`, `arch-floor-mirror.html` (viewer), `arch-floor-mirror.blend`, `scripts/build.py`, `renders/`.

**Parts:** `back_board`, `frame`, `glass`, `lean`.

**To recolor:** frame is `metal_brass`. All materials: `wood_oak`, `metal_brass`, `mirror`.

**Guessed:** the thickness of the frame and the wooden back.

**Checks:** `check_item.py` passes (3 parts, 840 triangles, 0.14 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** the foot reaches the floor.
