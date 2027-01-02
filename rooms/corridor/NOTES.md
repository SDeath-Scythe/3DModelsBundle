# Bedroom corridor

A straight corridor with four room doors, a stone floor with a dark border and a ceiling with a raised middle, put together only from the pieces in `items/`.

- **Size inside:** 1.80 m wide, 9.60 m long, 2.70 m high.
- **Files:** `corridor.glb`, `corridor.html` (viewer), `scripts/build.py`, `renders/`, `corridor.json` (every piece used and how many times).
- **Origin:** on the floor in the middle.
- **Groups:** `floor`, `furniture`, `wall_back`, `wall_front`, `wall_left`, `wall_right`, `ceiling`. A viewer can hide a group to look in.
- **To make it longer:** add 2.4 m floor and ceiling sections and the matching wall sections.

**Guessed:** the length, the number of doors, the mirror at each end, and the lift area, which is not modelled.

**Left as it is:** the doors stay closed because there are no rooms behind them. The cornice stops at the end walls. Seen from outside, the corners between the walls are open. The web viewer shows the mirrors as plain grey, and the renders show real reflections. A thin light strip shows under the doors, where the room's own floor begins.

**Changed after review:** there is floor under all four doors now, and the skirting reaches every door frame.

**Checks:** the viewer passes outside, from both inside spots and walking. Reviews are in `reviews/`.
