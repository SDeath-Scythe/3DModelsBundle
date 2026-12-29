# Hotel ground floor

The whole ground floor in one place: the sliding entrance, a reception with a lounge and a small bar, the restaurant, the men's and women's toilets, and the way to the lifts and the stairs. It is put together only from the pieces in `items/`.

- **Size inside:** 25.1 m wide. The front hall is 7.3 m deep, and the lifts, toilets and stairs stand behind it. The rooms are 2.70 m high, and the stairs climb 4.20 m to the first floor.
- **Files:** `ground-floor.glb`, `ground-floor.html` (viewer), `scripts/build.py`, `renders/`, `ground-floor.json` (every piece used and how many times).
- **Origin:** on the floor in the middle of the hall, on the line of the corridors above. Every floor of the hotel uses the same origin, so the floors stack.
- **Floors:** the first floor is 4.20 m up. `_shared/hotel.py` holds the plan that all floors share, and `_shared/layouts.py` holds the rooms.
- **Groups:** `floor`, `furniture`, `wall_back`, `wall_front`, `wall_left`, `wall_right`, `ceiling`. A viewer can hide a group to look in.
- **Doors:** the entrance, `lift_doors_2`, both toilet doors (`bathroom-door_1`, `bathroom-door_2`) and `fire_door` open on a tap in the viewer, and you can walk up the stairs.

**Guessed:** how the rooms lie beside each other, the toilets, the bar and the stairs. The photos show the reception, the lounge and the restaurant as separate rooms.

**Changed after review:** screens hide the urinals from the lobby, staff can get behind the desk, the sofa group and the restaurant tables moved so that every seat can be used, a rug and a table fill the middle, the bar and the desk are dressed, and the wall ends at the glass are closed.

**Checks:** the viewer passes outside, from every inside spot, walking and at the doors. Reviews are in `reviews/`.
