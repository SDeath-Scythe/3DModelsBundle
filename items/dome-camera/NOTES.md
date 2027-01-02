# Ceiling security camera

A small white security camera behind a dark glass dome, for the ceilings of the lobby, the corridors and the lifts.

- **Size:** 0.13 m wide, 0.13 m deep, 0.07 m high.
- **Origin:** on the ceiling: it hangs down from z = 0.
- **Files:** `dome-camera.glb`, `dome-camera.html` (viewer), `dome-camera.blend`, `scripts/build.py`, `renders/`.

**Parts:** `base`, `dome`, `lens`, `lens_body`, `eye`, `status_lamp`.

**To recolor:** shell is `shell_white`. All materials: `shell_white`, `dome_smoke`, `lens_blue`, `rubber_black`, `glow_green`.

**Guessed:** the shape and the size.

**Checks:** `check_item.py` passes (5 parts, 2,432 triangles, 0.08 MB) and the viewer test passes. Reviews are in `reviews/`.
