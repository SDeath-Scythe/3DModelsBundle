# Laundry cart

A cream canvas bag on a steel frame with four wheels, full of white sheets for the wash.

- **Size:** 0.85 m wide, 0.61 m deep, 0.86 m high.
- **Origin:** on the floor in the middle of the item.
- **Files:** `laundry-cart.glb`, `laundry-cart.html` (viewer), `laundry-cart.blend`, `scripts/build.py`, `renders/`.

**Parts:** `bag`, `caster_*_axle` (4), `caster_*_fork_left` (4), `caster_*_fork_right` (4), `caster_*_hub` (4), `caster_*_stem` (4), `caster_*_top` (4), `caster_*_tyre` (4), `floor_bar_*` (3), `frame_low`, `frame_top`, `post_*` (4), `sheets`.

**To recolor:** bag is `fabric_canvas`. All materials: `fabric_canvas`, `metal_silver`, `plastic_grey`, `rubber_grey`, `fabric_sheet`.

**Guessed:** the whole piece. No photo shows the laundry.

**Checks:** `check_item.py` passes (39 parts, 43,170 triangles, 1.25 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** What the review found is fixed; the points are in `reviews/`.

**Changed later:** some faces pointed inwards or were one-sided, so a web page left them out, though the pictures showed them. Every face can now be seen from its front.
