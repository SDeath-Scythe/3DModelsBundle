# Long grass planter

Long low stone planter with white pebbles and a row of tall grasses, for the edge of a terrace.

- **Size:** 2.89 m wide, 0.93 m deep, 1.45 m high.
- **Origin:** on the street, middle; it is 0.65 m high, so its top is about level with a terrace floor that lies 0.60 m up.
- **Files:** `grass-trough.glb`, `grass-trough.html` (viewer), `grass-trough.blend`, `scripts/build.py`, `renders/`.

**Parts:** `capping`, `grass`, `grass_dry`, `pebbles`, `soil`, `stone_joint_*` (2), `wall`.

**To recolor:** grass is `leaf_green`, stone is `stone_grey`, pebbles is `pebble_white`. All materials: `stone_grey`, `leaf_green`, `straw_gold`, `pebble_white`, `soil`, `grout_grey`.

**Guessed:** the height and the kind of grass.

**Checks:** `check_item.py` passes (8 parts, 48,548 triangles, 2.06 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** lower (0.65 m), the capping lies on the wall, and the pebbles are round and larger.
