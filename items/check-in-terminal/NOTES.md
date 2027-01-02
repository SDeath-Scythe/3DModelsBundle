# Front desk computer

The computer on a reception desk: a touch screen on a slanted metal foot that shows the hotel's rooms, free and taken. The screen turns.

- **Size:** 0.50 m wide, 0.23 m deep, 0.43 m high.
- **Origin:** on the floor or table in the middle of the item.
- **Files:** `check-in-terminal.glb`, `check-in-terminal.html` (viewer), `check-in-terminal.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** `screen_head` turns and tilts.

**Parts:** `cable`, `foot`, `neck`, `bezel`, `camera`, `housing`, `light_on`, `screen`, `shell`, `vents`, `screen_head`.

**To recolor:** All materials: `plastic_dark`, `metal_light`, `plastic_black`, `plastic_white`, `light_on`, `screen_rooms`.

**Guessed:** the design. It is our own, not from a photo.

**Checks:** `check_item.py` passes (10 parts, 3,196 triangles, 0.25 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The neck came out through the screen when it turned, so it is narrower at the top and the screen turns 20 degrees. The cable no longer dips below the desk.
