# Folding glass wall

Opening 3.2 m wide closed by four frameless glass leaves that fold in pairs to the sides, with a white wall band above.

- **Size:** 3.20 m wide, 0.25 m deep, 3.90 m high.
- **Origin:** on the ground, middle; the outside face is on y = 0 and the wall goes back from it.
- **Files:** `folding-glass.glb`, `folding-glass.html` (viewer), `folding-glass.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** Fold the left pair. Fold the right pair.

**Parts:** `glass_*` (4), `hinge_*_foot` (2), `hinge_*_top` (2), `jamb_hinge_*_foot` (2), `jamb_hinge_*_top` (2), `knob_*_inside` (2), `knob_*_outside` (2), `leaf_*` (4), `post_left`, `post_right`, `rail_foot_*` (4), `rail_top_*` (4), `track_floor`, `track_top`, `wall_band`.

**To recolor:** rails is `metal_black`, wall is `render_white`, glass is `glass_clear`. All materials: `glass_clear`, `steel_brushed`, `metal_black`, `render_white`.

**Guessed:** the number of leaves and that they fold in pairs; in the photos they stand stacked at one side.

**Checks:** `check_item.py` passes (29 parts, 3,020 triangles, 0.17 MB) and the viewer test passes. Reviews are in `reviews/`.
