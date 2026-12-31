# Corner block of flats

A block of flats on a street corner: shops below, five floors of flats, balconies and a glazed corner. It is for the background, so it is empty inside.

- **Size:** 18.20 m wide, 18.20 m deep, 22.95 m high.
- **Origin:** on the ground in the middle of the item. The front and the left side face the two streets.
- **Files:** `corner-flats.glb`, `corner-flats.html` (viewer), `corner-flats.blend`, `scripts/build.py`, `renders/`.

**Parts:** `awning_a`, `awning_b`, `glass_blue`, `glass_shop`, `metal_dark`, `render_clay`, `render_sand`, `trim_white`, `wood_door`.

**To recolor:** walls is `render_sand`. base is `render_clay`. All materials: `awning_a`, `awning_b`, `glass_blue`, `glass_shop`, `metal_dark`, `render_clay`, `render_sand`, `trim_white`, `wood_door`.

**Guessed:** all of it.

**Checks:** `check_item.py` passes (9 parts, 6,312 triangles, 0.50 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The shop windows lay level with the wall and would have flickered, and the flats had no way in. Both are fixed.
