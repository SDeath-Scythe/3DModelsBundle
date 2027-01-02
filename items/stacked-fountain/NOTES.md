# Stacked-stone fountain

Garden fountain of eleven rough stone slabs piled on each other, with water running over their edges into a round white basin of pebbles.

- **Size:** 1.20 m wide, 1.20 m deep, 1.06 m high.
- **Origin:** on the floor, middle of the basin.
- **Files:** `stacked-fountain.glb`, `stacked-fountain.html` (viewer), `stacked-fountain.blend`, `scripts/build.py`, `renders/`.

**Parts:** `basin`, `foam`, `foot_stone`, `pebbles`, `slab_*` (11), `water_*_*` (27), `water_basin`.

**To recolor:** stone is `stone_slab`, basin is `plaster_white`. All materials: `plaster_white`, `water_foam`, `stone_slab_dark`, `stone_pebble`, `stone_slab`, `water_stream`, `water_clear`.

**Guessed:** the basin, which the plants hide in the photos.

**Checks:** `check_item.py` passes (43 parts, 69,332 triangles, 2.42 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** the water runs in thin threads that lie on the stones, and the stones are greyer.
