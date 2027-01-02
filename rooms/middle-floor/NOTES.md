# Hotel middle floor

One floor for events on one side and free time on the other. On the right: an event hall with two double doors, set for a wedding with a stage, a dance floor and a DJ desk, a pantry behind it with a food lift from the kitchen, a prayer room beside the pantry, and a meeting room. On the left: a gym in the far corner, a billiard room, and toilets. The library is the lounge in the middle, across from the lifts. It is put together only from the pieces in `items/`.

- **Size inside:** 25.1 x 16.7 m, 2.70 m high. The corridor is 1.80 m wide.
- **Files:** `middle-floor.glb`, `middle-floor.html` (viewer), `scripts/build.py`, `renders/`, `middle-floor.json` (every piece used and how many times).
- **Origin:** on the floor in the middle of the corridor. Every floor of the hotel uses the same origin, so the floors stack.
- **Floors:** it stands 4.20 m above the ground floor, and the next floor is 3.20 m up. `_shared/hotel.py` holds the plan that all floors share, and `_shared/layouts.py` holds the rooms.
- **Groups:** `floor`, `furniture`, `wall_back`, `wall_front`, `wall_left`, `wall_right`, `ceiling`, each with a node for every room, such as `furniture/gym`. A viewer can hide a group to look in.
- **Doors:** the gym (101), the billiard room (102), the meeting room (103), both double doors of the event hall (`hall-door_1`, `_2`), the pantry (`swing-door_1`), the prayer room, the toilets (`bathroom-door_1` to `_3`), the staff room and staff stairs (`fire-door_2` to `_4`), the lift doors and `fire_door` open on a tap in the viewer.
- **Plan:** the rooms follow the [blueprint](../../walkthrough/blueprint/README.md). The gym is far from the meeting room, and food reaches the event hall without crossing the lobby.

**Guessed:** how the rooms lie beside each other, and the numbers on their doors. The photos show each room by itself.

**Changed after review:** the corridor floor reaches the walls, the bins and tables moved out of the way, there is room to play round the billiard table, and the gym has its ball. Later the floor was set out again after the blueprint: the laundry went down to the ground floor and the library became the lounge.

**Checks:** the viewer passes outside, from every inside spot, walking and at the doors. Reviews are in `reviews/`.
