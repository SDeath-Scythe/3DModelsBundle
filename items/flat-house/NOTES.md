# White house with a roof terrace

A white two floor house with a covered door, a terrace over it, a room on the roof and a metal frame for shade. It is for the background, so it is empty inside.

- **Size:** 11.30 m wide, 11.95 m deep, 9.44 m high.
- **Origin:** on the ground in the middle of the item. The door faces the front.
- **Files:** `flat-house.glb`, `flat-house.html` (viewer), `flat-house.blend`, `scripts/build.py`, `renders/`.

**Parts:** `glass_blue`, `metal_dark`, `render_cream`, `render_white`, `shade_deep`, `wood_door`.

**To recolor:** walls is `render_white`. door is `wood_door`. All materials: `glass_blue`, `metal_dark`, `render_cream`, `render_white`, `shade_deep`, `wood_door`.

**Guessed:** all of it.

**Checks:** `check_item.py` passes (6 parts, 1,452 triangles, 0.16 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The terrace over the door was a solid block. It has a floor and low walls now.
