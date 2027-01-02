# Covered party chair

A party chair under a gold satin cover down to the floor, with a black sash tied in a bow at the back.

- **Size:** 0.55 m wide, 0.62 m deep, 0.94 m high.
- **Origin:** on the floor in the middle of the item. The seat faces the front.
- **Files:** `covered-chair.glb`, `covered-chair.html` (viewer), `covered-chair.blend`, `scripts/build.py`, `renders/`.

**Parts:** `bow_knot`, `bow_loop_left`, `bow_loop_right`, `bow_tail_left`, `bow_tail_right`, `chair_cover`, `hem_stitch`, `sash_band`, `seam_back`, `seam_seat`.

**To recolor:** cover is `satin_gold`. sash is `satin_black`. All materials: `satin_black`, `satin_gold`.

**Guessed:** the chair under the cover is not modeled. The bow is only partly visible in the photos.

**Checks:** `check_item.py` passes (10 parts, 84,250 triangles, 2.24 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The cloth hangs straight at the back now, and it has seams and a hem.
