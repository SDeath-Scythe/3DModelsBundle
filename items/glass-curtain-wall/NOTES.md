# Blue glass wall

A wall of blue glass, one floor high and three panes across, for the front of a modern building. Sections stack without a break.

- **Size:** 3.20 m wide, 0.15 m deep, 3.21 m high.
- **Origin:** on the floor line z = 0, middle; the outer face of the wall is on y = 0 and looks to the front. The wall goes back from it.
- **Files:** `glass-curtain-wall.glb`, `glass-curtain-wall.html` (viewer), `glass-curtain-wall.blend`, `scripts/build.py`, `renders/`.

**Parts:** `pane_*_*` (6), `post_*` (4), `rail_low`, `rail_middle`.

**To recolor:** glass is `glass_blue`. bars is `metal_dark`. All materials: `glass_blue`, `metal_dark`.

**Guessed:** pane layout.

**Checks:** `check_item.py` passes (12 parts, 144 triangles, 0.02 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The rails end inside the frame.
