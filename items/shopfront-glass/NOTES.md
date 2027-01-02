# Shop window

A tall window for the ground floor: blue glass in a silver frame on a dark granite foot. It repeats side by side.

- **Size:** 2.40 m wide, 0.20 m deep, 3.40 m high.
- **Origin:** on the floor, middle; the outer face is on y = 0.
- **Files:** `shopfront-glass.glb`, `shopfront-glass.html` (viewer), `shopfront-glass.blend`, `scripts/build.py`, `renders/`.

**Parts:** `bar_middle`, `bar_top`, `foot`, `frame`, `pane_*_*` (4).

**To recolor:** glass is `glass_blue`. frame is `metal_silver`. All materials: `metal_silver`, `granite_dark`, `glass_blue`.

**Guessed:** frame layout.

**Checks:** `check_item.py` passes (8 parts, 596 triangles, 0.30 MB) and the viewer test passes. Reviews are in `reviews/`.
