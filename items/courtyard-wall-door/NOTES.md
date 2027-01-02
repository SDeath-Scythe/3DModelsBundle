# Courtyard wall with a doorway

The same wall as `courtyard-wall` with an opening for `studded-door`. A carved band and a strip of blue star tiles run round it.

- **Size:** 1.80 m wide, 0.17 m deep, 3.60 m high.
- **Origin:** on the floor in the middle of the opening; the front of the wall is on y = 0.
- **Files:** `courtyard-wall-door.glb`, `courtyard-wall-door.html` (viewer), `courtyard-wall-door.blend`, `scripts/build.py`, `renders/`.

**Parts:** `band_left`, `band_right`, `carved_line`, `carving_left`, `carving_over`, `carving_right`, `foot_left`, `foot_right`, `frame_left`, `frame_over`, `frame_right`, `line_in_left`, `line_in_right`, `line_out_left`, `line_out_right`, `line_over_high`, `line_over_low`, `tiles_left`, `tiles_right`, `wall`.

**To recolor:** wall is `lime_plaster`. All materials: `plaster_smooth`, `plaster_carved`, `marble_cream`, `zellige_wall`, `lime_plaster`.

**Guessed:** the whole piece. No photo shows one.

**Checks:** `check_item.py` passes (20 parts, 1,278 triangles, 0.95 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** Dark spots in the frame are gone, the tiles show one row of whole stars, and the plaster laps over the door frame so no slit stays open.
