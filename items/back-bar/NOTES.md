# Back bar shelves

The wall behind a bar counter: a low walnut cabinet with a marble top, two glass shelves with warm light for the bottles, and a dark mirror.

- **Size:** 2.42 m wide, 0.41 m deep, 2.25 m high.
- **Origin:** on the floor, middle; the back is on y = 0 and it comes forward into the room.
- **Files:** `back-bar.glb`, `back-bar.html` (viewer), `back-bar.blend`, `scripts/build.py`, `renders/`.

**Parts:** `backing`, `beam`, `beam_light`, `bracket_*_*` (4), `carcass`, `door_*` (4), `foot_light`, `mirror`, `plinth`, `post_left`, `post_right`, `pull_*` (4), `pull_foot_*_*` (8), `shelf_*` (2), `shelf_edge_*` (2), `shelf_light_*` (2), `top`.

**To recolor:** light is `light_warm`. All materials: `wood_walnut`, `light_warm`, `brass_polished`, `mirror_smoked`, `seam_dark`, `glass_shelf`, `marble_cream`.

**Guessed:** size, doors and the light.

**Checks:** `check_item.py` passes (36 parts, 3,024 triangles, 0.46 MB) and the viewer test passes. Reviews are in `reviews/`.
