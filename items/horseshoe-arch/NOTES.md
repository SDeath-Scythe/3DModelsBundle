# Horseshoe arch

One horseshoe arch in cream carved plaster, 1.80 m wide. Put them side by side, with `arch-column` between them, for an arcade.

- **Size:** 1.80 m wide, 0.30 m deep, 1.50 m high.
- **Origin:** middle of the lower edge. Put it 2.10 m up, on two `arch-column` pieces.
- **Files:** `horseshoe-arch.glb`, `horseshoe-arch.html` (viewer), `horseshoe-arch.blend`, `scripts/build.py`, `renders/`.

**Parts:** `arch_ring`, `arch_underside`, `carved_field`, `frame`, `top_and_ends`.

**To recolor:** All materials: `plaster_smooth`, `plaster_carved`.

**Guessed:** the whole piece. No photo shows one.

**Checks:** `check_item.py` passes (5 parts, 4,236 triangles, 0.75 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The carving now has a whole star over the crown and the same corners left and right, and its ground is cut in steps instead of waves.

**Changed later:** some faces pointed inwards or were one-sided, so a web page left them out, though the pictures showed them. Every face can now be seen from its front.
