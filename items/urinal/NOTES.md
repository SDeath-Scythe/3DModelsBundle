# Urinal

A white ceramic urinal that hangs on the wall, with a steel sensor plate above it that flushes by itself.

- **Size:** 0.35 m wide, 0.35 m deep, 0.83 m high.
- **Origin:** on the wall, middle of the lowest point; the back is on y = 0 and it comes forward into the room.
- **Files:** `urinal.glb`, `urinal.html` (viewer), `urinal.blend`, `scripts/build.py`, `renders/`.

**Parts:** `back`, `bowl`, `drain`, `drain_hole_*` (6), `sensor_eye`, `sensor_plate`, `spreader`.

**To recolor:** ceramic is `ceramic_white`. All materials: `ceramic_white`, `metal_chrome`, `glass_black`.

**Guessed:** the whole piece. No photo shows one.

**Checks:** `check_item.py` passes (12 parts, 5,312 triangles, 0.16 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The back is flat against the wall, and the drain has its holes.
