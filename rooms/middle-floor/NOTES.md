# Hotel middle floor

One floor for events and free time: a meeting room, a gym, an event hall, a library, a laundry room and a billiard room on one corridor, with the lift lobby, the stairs and a lounge in the middle. It is put together only from the pieces in `items/`.

- **Size inside:** 25.1 x 16.7 m, 2.70 m high. The corridor is 1.80 m wide.
- **Files:** `middle-floor.glb`, `middle-floor.html` (viewer), `scripts/build.py`, `renders/`, `middle-floor.json` (every piece used and how many times).
- **Origin:** on the floor in the middle of the corridor. Every floor of the hotel uses the same origin, so the floors stack.
- **Floors:** it stands 4.20 m above the ground floor, and the next floor is 3.20 m up. `_shared/hotel.py` holds the plan that all floors share, and `_shared/layouts.py` holds the rooms.
- **Groups:** `floor`, `furniture`, `wall_back`, `wall_front`, `wall_left`, `wall_right`, `ceiling`, each with a node for every room, such as `furniture/gym`. A viewer can hide a group to look in.
- **Doors:** the six room doors (101 to 106), `lift_doors_1`, `lift_doors_2` and `fire_door` open on a tap in the viewer.

**Guessed:** how the rooms lie beside each other, and the numbers on their doors. The photos show each room by itself.

**Changed after review:** the corridor floor now reaches the walls, the bins and tables moved out of the way, the billiard tables stand further from the walls so there is room to play, and the gym has its ball.

**Checks:** the viewer passes outside, from every inside spot, walking and at the doors. Reviews are in `reviews/`.
