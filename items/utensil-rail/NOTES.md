# Kitchen tool rail

A steel rail for a kitchen wall with six tools on hooks: two ladles, a skimmer, a spatula, a whisk and tongs.

- **Size:** 0.90 m wide, 0.15 m deep, 0.42 m high.
- **Origin:** at the back, in the middle of the rail; the back is on y = 0.
- **Files:** `utensil-rail.glb`, `utensil-rail.html` (viewer), `utensil-rail.blend`, `scripts/build.py`, `renders/`.

**Parts:** `bracket_*_plate` (2), `hook_*` (6), `ladle_*_cup` (2), `ladle_*_grip` (2), `ladle_*_shaft` (2), `rail`, `skimmer_grip`, `skimmer_net`, `skimmer_shaft`, `spatula_blade`, `spatula_grip`, `spatula_shaft`, `tongs_l`, `tongs_pin`, `tongs_r`, `whisk_handle`, `whisk_loop`, `whisk_wires`.

**To recolor:** All materials: `metal_steel`, `plastic_black`.

**Guessed:** the design. It is our own, not from a photo.

**Checks:** `check_item.py` passes (27 parts, 16,876 triangles, 0.54 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The skimmer's wires stuck out past its rim. They now end at it.
