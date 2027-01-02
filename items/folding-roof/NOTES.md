# Folding fabric roof

Courtyard roof of cream fabric that hangs in pleats over cross bars between two white tracks and folds together at the back.

- **Size:** 6.20 m wide, 4.84 m deep, 0.36 m high.
- **Origin:** middle of the roof; z = 0 is the underside of the tracks, which lie along the side walls 6.2 m apart.
- **Files:** `folding-roof.glb`, `folding-roof.html` (viewer), `folding-roof.blend`, `scripts/build.py`, `renders/`.

**Parts:** `bar_*` (13), `cloth`, `front_beam`, `light_line_left`, `light_line_right`, `motor_box`, `motor_rod`, `runner_*_left` (13), `runner_*_right` (13), `track_left`, `track_right`.

**To recolor:** fabric is `canvas_cream`, tracks is `paint_white`. All materials: `paint_white`, `canvas_cream`, `light_warm`, `steel_brushed`.

**Guessed:** the small runners and the motor box.

**Checks:** `check_item.py` passes (47 parts, 4,092 triangles, 0.29 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** the cloth lies over every bar, it is a lighter cream, and the motor rod reaches both tracks.
