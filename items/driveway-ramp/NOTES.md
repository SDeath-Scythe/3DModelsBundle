# Driveway across the pavement

A lowered kerb of grooved concrete where cars cross the pavement, with a sloping brick side on both ends.

- **Size:** 7.20 m wide, 2.70 m deep, 0.22 m high.
- **Origin:** middle; the road surface is z = 0. The road side is the front.
- **Files:** `driveway-ramp.glb`, `driveway-ramp.html` (viewer), `driveway-ramp.blend`, `scripts/build.py`, `renders/`.

**Parts:** `drive`, `edge_left`, `edge_right`, `flare_left`, `flare_right`, `strip_*` (2).

**To recolor:** concrete is `concrete_light`. bricks is `paving_brick`. All materials: `concrete_drive`, `concrete_light`, `paving_brick`.

**Guessed:** width and slope.

**Checks:** `check_item.py` passes (7 parts, 332 triangles, 0.27 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The concrete is darker and has strips across it, so the slope can be read.
