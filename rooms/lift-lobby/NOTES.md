# Lift lobby and stairs

Two lifts, a floor directory, a fire door and the stairs behind it, on a piece of corridor, put together only from the pieces in `items/`. This part repeats on every floor and joins the floors of the hotel.

- **Size inside:** 5.40 x 2.40 m for the lobby, open to a corridor 1.80 m wide, 2.70 m high. The stair room behind is 5.40 x 2.50 m.
- **Files:** `lift-lobby.glb`, `lift-lobby.html` (viewer), `scripts/build.py`, `renders/`, `lift-lobby.json` (every piece used and how many times).
- **Origin:** on the floor in the middle of the corridor. Every floor of the hotel uses the same origin, so the floors stack.
- **Floors:** one floor to the next is 3.20 m, and 4.20 m from the ground floor to the first. `_shared/hotel.py` holds both kinds.
- **Groups:** `floor`, `furniture`, `wall_back`, `wall_front`, `wall_left`, `wall_right`, `ceiling`. A viewer can hide a group to look in.
- **Doors:** `lift_doors_1`, `lift_doors_2` and `fire_door` open on a tap in the viewer, and you can walk up the stairs.

**Guessed:** the whole lobby. The photos only show the lift doors.

**Changed after review:** the stairs no longer leave a gap at the wall, a low wall closes the space where you could hit your head, the exit sign shows from the corridor, and the chair stands clear of the fire extinguisher.

**Checks:** the viewer passes outside, from every inside spot, walking and at the doors. Reviews are in `reviews/`.
