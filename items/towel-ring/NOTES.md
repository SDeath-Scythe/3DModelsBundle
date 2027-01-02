# Towel ring

A chrome ring on a wall plate, with a folded white hand towel in it, for beside the basin.

- **Size:** 0.18 m wide, 0.08 m deep, 0.47 m high.
- **Origin:** middle of the wall plate; the back is on y = 0.
- **Files:** `towel-ring.glb`, `towel-ring.html` (viewer), `towel-ring.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** `ring` swings.

**Parts:** `ring_bar`, `towel`, `ring`, `wall_plate`.

**To recolor:** towel is `fabric_towel`. All materials: `metal_chrome`, `fabric_towel`.

**Guessed:** the towel.

**Checks:** `check_item.py` passes (3 parts, 8,236 triangles, 0.32 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed later:** some faces pointed inwards or were one-sided, so a web page left them out, though the pictures showed them. Every face can now be seen from its front.
