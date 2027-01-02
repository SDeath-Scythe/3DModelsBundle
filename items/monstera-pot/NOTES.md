# Large leafy pot plant

Large indoor plant, 1.5 m high, with big split leaves on long stems, in a round pale pot.

- **Size:** 1.33 m wide, 1.25 m deep, 1.45 m high.
- **Origin:** middle of the foot of the pot.
- **Files:** `monstera-pot.glb`, `monstera-pot.html` (viewer), `monstera-pot.blend`, `scripts/build.py`, `renders/`.

**Parts:** `leaves`, `pot`, `soil`, `stems`, `veins`.

**To recolor:** leaves is `leaf_green`, pot is `plaster_white`. All materials: `leaf_green`, `plaster_white`, `soil_dark`, `stem_green`, `vein_green`.

**Guessed:** the number of leaves.

**Checks:** `check_item.py` passes (5 parts, 23,996 triangles, 0.91 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** new leaves with holes and veins, and no stem passes through a leaf.
