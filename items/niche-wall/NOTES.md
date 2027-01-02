# Arched niche wall

Thick wall section in rough sand-colored plaster with a tall, warmly lit arched niche.

- **Size:** 2.40 m wide, 0.34 m deep, 3.90 m high.
- **Origin:** foot of the wall, middle; the room face is y = 0 and the wall goes 0.34 m back from it. Sections stand side by side every 2.40 m.
- **Files:** `niche-wall.glb`, `niche-wall.html` (viewer), `niche-wall.blend`, `scripts/build.py`, `renders/`.

**Parts:** `ledge`, `light_line`, `light_line_foot`, `niche_back`, `wall`.

**To recolor:** plaster is `plaster_rough`, light is `light_warm`. All materials: `stone_grey`, `light_warm`, `plaster_lit`, `plaster_rough`.

**Guessed:** the depth of the niche and how rough the plaster is.

**Checks:** `check_item.py` passes (5 parts, 620 triangles, 0.17 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** the light fades from the edge of the niche to its middle, and the wall looks like plaster.
