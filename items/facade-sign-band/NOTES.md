# Entrance wall with an empty sign

The wall over an entrance with white boards and an empty sign panel. Put any name on the panel.

- **Size:** 6.41 m wide, 1.01 m deep, 3.20 m high.
- **Origin:** on the floor line z = 0, middle; the outer face of the wall is on y = 0 and looks to the front. The wall goes back from it.
- **Files:** `facade-sign-band.glb`, `facade-sign-band.html` (viewer), `facade-sign-band.blend`, `scripts/build.py`, `renders/`.

**Parts:** `board_*` (10), `sign_edge`, `sign_fixing_*_*` (6), `sign_panel`, `wall`.

**To recolor:** boards is `render_white`. sign is `sign_grey`. All materials: `render_white`, `metal_silver`, `sign_grey`, `render_grey`.

**Guessed:** fixings of the panel.

**Checks:** `check_item.py` passes (19 parts, 1,904 triangles, 0.13 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The wall ends behind the boards, so the ends no longer flicker.
