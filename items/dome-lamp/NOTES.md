# White dome lamp

Wide smooth white hanging lamp like an uneven pebble that is open at the bottom.

- **Size:** 0.54 m wide, 0.50 m deep, 1.13 m high.
- **Origin:** on the ceiling (z = 0); the lamp hangs 1.1 m down from it.
- **Files:** `dome-lamp.glb`, `dome-lamp.html` (viewer), `dome-lamp.blend`, `scripts/build.py`, `renders/`.

**Parts:** `bulb`, `bulb_holder`, `ceiling_cup`, `cord`, `neck`, `shade`.

**To recolor:** shade is `shade_plaster`, cord is `paint_black`. All materials: `globe_lit`, `metal_black`, `shade_plaster`.

**Guessed:** the length of the cord and the lamp inside.

**Checks:** `check_item.py` passes (6 parts, 10,020 triangles, 0.31 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** a smooth dome with a rounder bulb.
