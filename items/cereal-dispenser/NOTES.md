# Cereal dispenser

Three clear jars of cereal with brass lids on a walnut and brass stand. A knob under each one lets the cereal out.

- **Size:** 0.56 m wide, 0.24 m deep, 0.50 m high.
- **Origin:** on the floor or table in the middle of the item.
- **Files:** `cereal-dispenser.glb`, `cereal-dispenser.html` (viewer), `cereal-dispenser.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** `knob_1` to `knob_3` turn.

**Parts:** `base`, `cereal_*` (3), `jar_*` (3), `knob_*_wing` (3), `knob_*` (3), `knob_*_axle` (3), `lid_*` (3), `post_left`, `post_right`, `rail`, `spout_*` (3), `valve_*` (3).

**To recolor:** All materials: `wood_walnut`, `flakes`, `muesli`, `raisin`, `oat`, `choco`, `acrylic`, `brass_brushed`, `plastic_black`.

**Guessed:** the design. It is our own, not from a photo.

**Checks:** `check_item.py` passes (25 parts, 30,392 triangles, 1.71 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The rail ran through the clear jars. It is lower now, under them, and the jars are clearer.
