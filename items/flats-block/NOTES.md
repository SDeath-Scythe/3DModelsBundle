# Block of flats

A block with five floors of flats with balconies over a painted ground floor, in cream and terracotta, with water tanks and dishes on the roof. It is for the background, so it is empty inside.

- **Size:** 16.20 m wide, 13.57 m deep, 21.64 m high.
- **Origin:** on the ground in the middle of the item. The entrance faces the front.
- **Files:** `flats-block.glb`, `flats-block.html` (viewer), `flats-block.blend`, `scripts/build.py`, `renders/`.

**Parts:** `dish_*` (2), `dish_post_*` (2), `glass_blue`, `metal_dark`, `render_cream`, `render_terracotta`, `render_white`, `tank_*` (3), `wall_back_*` (2), `wall_front_*` (2), `wall_left_*` (2), `wall_right_*` (2).

**To recolor:** walls is `render_cream`. lower wall is `render_terracotta`. All materials: `render_white`, `metal_dark`, `glass_blue`, `render_cream`, `render_terracotta`.

**Guessed:** all of it.

**Checks:** `check_item.py` passes (20 parts, 14,648 triangles, 0.92 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The plain sides have windows and a painted band now, since you can see them from the street.
