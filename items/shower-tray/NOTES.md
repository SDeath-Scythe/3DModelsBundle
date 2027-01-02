# Shower tray

A low white shower tray with a raised edge and a gentle fall to its chrome drain. `shower-screen` and `shower-panel` stand on it.

- **Size:** 1.20 m wide, 0.80 m deep, 0.07 m high.
- **Origin:** on the floor in the middle.
- **Files:** `shower-tray.glb`, `shower-tray.html` (viewer), `shower-tray.blend`, `scripts/build.py`, `renders/`.

**Parts:** `drain_cap`, `drain_ring`, `drain_well`, `tray`.

**To recolor:** All materials: `metal_chrome`, `hole_dark`, `ceramic_white`.

**Guessed:** size and drain.

**Checks:** `check_item.py` passes (4 parts, 5,244 triangles, 0.15 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The area round the drain is flat now, so the cover sits level.
