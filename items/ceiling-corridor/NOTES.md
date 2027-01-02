# Corridor ceiling

A corridor ceiling, 1.8 m wide and 2.4 m long, with a raised middle between two lower sides. It repeats along the corridor.

- **Size:** 1.80 m wide, 2.40 m deep, 0.08 m high.
- **Origin:** middle; the lowest face is z = 0 and it goes up from there.
- **Files:** `ceiling-corridor.glb`, `ceiling-corridor.html` (viewer), `ceiling-corridor.blend`, `scripts/build.py`, `renders/`.

**Parts:** `band_left`, `band_right`, `middle`, `side_left`, `side_right`, `trim_left`, `trim_right`.

**To recolor:** paint is `paint_ceiling`. All materials: `paint_ceiling`, `plaster_trim`.

**Guessed:** the raised middle and its depth.

**Checks:** `check_item.py` passes (7 parts, 108 triangles, 0.07 MB) and the viewer test passes. Reviews are in `reviews/`.
