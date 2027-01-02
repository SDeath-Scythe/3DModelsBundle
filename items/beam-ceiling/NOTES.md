# Painted beam ceiling

Cedar beams with painted star boards between them, 1.80 x 1.80 m, for the covered walk round a courtyard. It repeats in both directions.

- **Size:** 1.80 m wide, 1.80 m deep, 0.20 m high.
- **Origin:** the middle of the lowest edge.
- **Files:** `beam-ceiling.glb`, `beam-ceiling.html` (viewer), `beam-ceiling.blend`, `scripts/build.py`, `renders/`.

**Parts:** `beam_*` (6), `beam_line_*` (6), `boards`, `painted_stars`, `roof`, `wall_plate`.

**To recolor:** stars is `paint_blue`. All materials: `wood_cedar`, `paint_brick`, `paint_blue`, `paint_cream`, `plaster_smooth`.

**Guessed:** the whole piece. No photo shows one.

**Checks:** `check_item.py` passes (16 parts, 1,594 triangles, 0.25 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** A plate now closes the gaps between the beams where the ceiling lies on the wall.
