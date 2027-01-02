# Salad bowls

Three white bowls on a walnut board: a green salad, hummus with oil, and cut raw vegetables.

- **Size:** 0.64 m wide, 0.22 m deep, 0.14 m high.
- **Origin:** on the floor or table in the middle of the item.
- **Files:** `salad-bowls.glb`, `salad-bowls.html` (viewer), `salad-bowls.blend`, `scripts/build.py`, `renders/`.

**Parts:** `board`, `bowl_*` (3), `salads`.

**To recolor:** All materials: `wood_walnut`, `ceramic_white`, `leaf_green`, `leaf_dark`, `tomato`, `cucumber_skin`, `cucumber_in`, `hummus`, `oil`, `chickpea`, `carrot`, `pepper_red`, `paprika`.

**Guessed:** the design. It is our own, not from a photo.

**Checks:** `check_item.py` passes (5 parts, 19,832 triangles, 0.98 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** Leaves and vegetables came through the outside of two bowls. They now stay inside.

**Changed later:** some faces pointed inwards or were one-sided, so a web page left them out, though the pictures showed them. Every face can now be seen from its front.
