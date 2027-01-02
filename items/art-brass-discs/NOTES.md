# Brass disc wall sculpture

A wall sculpture of eleven hammered discs in brass, bronze and cream, some in front of the others.

- **Size:** 1.31 m wide, 0.09 m deep, 0.60 m high.
- **Origin:** middle of the lower edge; the back is on y = 0.
- **Files:** `art-brass-discs.glb`, `art-brass-discs.html` (viewer), `art-brass-discs.blend`, `scripts/build.py`, `renders/`.

**Parts:** `arm_*` (9), `disc_*` (11), `rail_high`, `rail_low`, `rod_*` (11), `wall_plate_*` (4).

**To recolor:** cream discs is `paint_cream`. All materials: `metal_black`, `metal_bronze_dark`, `metal_brass`, `paint_cream`.

**Guessed:** the design. It is our own, not from a photo.

**Checks:** `check_item.py` passes (37 parts, 51,948 triangles, 1.19 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed later:** some faces pointed inwards or were one-sided, so a web page left them out, though the pictures showed them. Every face can now be seen from its front.
