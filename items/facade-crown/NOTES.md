# Curved crown for a building front

The curved top of a building front: five white bands with dark gaps.

- **Size:** 12.40 m wide, 1.74 m deep, 1.67 m high.
- **Origin:** the foot is z = 0, middle; the wall line is y = 0 and the bands bend forward.
- **Files:** `facade-crown.glb`, `facade-crown.html` (viewer), `facade-crown.blend`, `scripts/build.py`, `renders/`.

**Parts:** `band_*` (5), `core`.

**To recolor:** bands is `render_white`. All materials: `render_white`, `metal_dark`.

**Guessed:** the back and how far it bends out.

**Checks:** `check_item.py` passes (6 parts, 3,560 triangles, 0.15 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The dark core is shorter at the back, so it no longer flickers against the bands.
