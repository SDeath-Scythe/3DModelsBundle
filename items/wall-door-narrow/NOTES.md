# Inside wall with a bathroom door opening

A painted inside wall, 1.2 m wide, with a narrower opening that fits `bathroom-door` and its frame.

- **Size:** 1.20 m wide, 0.12 m deep, 2.70 m high.
- **Origin:** on the floor in the middle of the opening; the room face is on y = 0.
- **Files:** `wall-door-narrow.glb`, `wall-door-narrow.html` (viewer), `wall-door-narrow.blend`, `scripts/build.py`, `renders/`.

**Parts:** `wall`.

**To recolor:** paint is `paint_wall`. All materials: `paint_wall`.

**Guessed:** wall height and thickness.

**Checks:** `check_item.py` passes (1 parts, 44 triangles, 0.06 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** New piece: review found that the bathroom door is narrower than the opening in `wall-door`.
