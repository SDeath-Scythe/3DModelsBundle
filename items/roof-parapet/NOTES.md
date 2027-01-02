# Roof edge wall

A low wall in cream stone with a sloping white cap for the edge of a roof, 2.4 m long and 1 m high. It repeats side by side.

- **Size:** 2.40 m wide, 0.37 m deep, 1.10 m high.
- **Origin:** on the roof, middle; the outer face is on y = 0.
- **Files:** `roof-parapet.glb`, `roof-parapet.html` (viewer), `roof-parapet.blend`, `scripts/build.py`, `renders/`.

**Parts:** `cap`, `wall`.

**To recolor:** stone is `stone_cream`. trim is `render_white`. All materials: `render_white`, `stone_cream`.

**Guessed:** height and cap.

**Checks:** `check_item.py` passes (2 parts, 24 triangles, 0.30 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The cap rests on the wall now.
