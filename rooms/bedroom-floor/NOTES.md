# Hotel bedroom floor

Five rooms and an apartment on one corridor, numbered 201 to 206, each with its own bathroom. The lift lobby, the stairs and a small lounge are in the middle. At the left end stand the staff stairs, the service lift and a linen room, so carts and laundry never wait at the guests' lifts. It is put together only from the pieces in `items/`, and it can be used again for every floor above.

- **Size inside:** 25.1 x 16.7 m, 2.70 m high. A room is 4.80 x 7.32 m with its hall and bathroom, and the apartment takes two of these.
- **Rooms:** 201, 205 and 206 have a double bed, and 205 has a wider bathroom for a wheelchair. 202 and 204 have two single beds, and 203 is the apartment with a living room, a kitchen, a bedroom and a bathroom. The numbers go round the corridor: 201 to 203 at the front, 204 to 206 at the back.
- **Files:** `bedroom-floor.glb`, `bedroom-floor.html` (viewer), `scripts/build.py`, `renders/`, `bedroom-floor.json` (every piece used and how many times).
- **Origin:** on the floor in the middle of the corridor. Every floor of the hotel uses the same origin, so the floors stack 3.20 m apart.
- **Floors:** `_shared/hotel.py` holds the plan that all floors share, and `_shared/layouts.py` holds the rooms. For another floor, change the first digit of the numbers.
- **Groups:** `floor`, `furniture`, `wall_back`, `wall_front`, `wall_left`, `wall_right`, `ceiling`, each with a node for every room, such as `furniture/room_01`. A viewer can hide a group to look in.
- **Doors:** the six room doors, the bathroom doors, the linen room and staff stairs (`fire-door_2` to `_4`), the lift doors and `fire_door` open on a tap in the viewer.
- **Plan:** the rooms follow the [blueprint](../../walkthrough/blueprint/README.md).

**Guessed:** how the rooms lie on the floor, their numbers, and the size of the apartment. The bathrooms have no paper holder yet.

**Changed after review:** the apartment's door moved so that it no longer opens into the sofa, every desk has a chair, the twin rooms have space between the beds and the desk, the wall corners beside the bathrooms are closed, and the corridor floor reaches the walls. Later one bedroom made way for the staff stairs, the service lift and the linen room of the blueprint.

**Checks:** the viewer passes outside, from every inside spot, walking and at the doors. Reviews are in `reviews/`.
