# Road drain

A cast iron grate with eleven bars over a dark pit, for the gutter at the side of a road.

- **Size:** 0.60 m wide, 0.30 m deep, 0.04 m high.
- **Origin:** middle; the top of the frame is a little above the road surface at z = 0.
- **Files:** `drain-grate.glb`, `drain-grate.html` (viewer), `drain-grate.blend`, `scripts/build.py`, `renders/`.

**Parts:** `bar_*` (11), `frame`, `pit`.

**To recolor:** iron is `cast_iron`. All materials: `cast_iron`, `drain_dark`.

**Guessed:** size and number of bars.

**Checks:** `check_item.py` passes (13 parts, 656 triangles, 0.05 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The pit is shallower, so it no longer comes out under the road.
