# Prayer niche

The niche (mihrab) for the front wall of a prayer room, which shows the direction to face: pointed arches one inside the other round a field of blue, white and green star tiles.

- **Size:** 1.45 m wide, 0.23 m deep, 2.56 m high.
- **Origin:** on the wall at y = 0 and the floor at z = 0, in the middle.
- **Files:** `mihrab-panel.glb`, `mihrab-panel.html` (viewer), `mihrab-panel.blend`, `scripts/build.py`, `renders/`.

**Parts:** `base`, `cap`, `cap_line`, `front`, `line_*` (2), `niche_back`, `side_line_*` (2), `star`, `star_inner`, `step_*` (2).

**To recolor:** lines are `brass_brushed`, plaster is `plaster_cream`, tiles are `zellige_wall`. All materials: `marble_cream`, `plaster_cream`, `brass_brushed`, `plaster_carved`, `zellige_wall`.

**Guessed:** the whole drawing. It stands on the wall towards the qibla, so check the true direction at the hotel.

**Checks:** `check_item.py` passes (13 parts, 3,200 triangles, 0.97 MB) and the viewer test passes. Reviews are in `reviews/`.
