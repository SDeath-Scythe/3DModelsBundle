# Twin room

A bedroom with two single beds, each with its own headboard, and a bathroom with a glass shower, put together only from the pieces in `items/`. It shares its plan with `guest-room`.

- **Color set:** `terracotta` in `_shared/looks.py`. The wall art is the framed arches, `art-arches`.
- **Size inside:** bedroom 4.80 x 4.80 m, bathroom 2.40 x 2.40 m, 2.70 m high.
- **Files:** `twin-room.glb`, `twin-room.html` (viewer), `scripts/build.py`, `renders/`, `twin-room.json` (every piece used and how many times).
- **Origin:** on the floor in the middle of the bedroom. The bathroom is on the right.
- **Groups:** `floor`, `furniture`, `wall_back`, `wall_front`, `wall_left`, `wall_right`, `ceiling`. A viewer can hide a group to look in.
- **Doors:** `bathroom-door_1/door_leaf` stands open at 80 degrees, `room-door_1/door_leaf` is closed. Both open on a tap in the viewer.

**Small things in it:** the minibar and the kettle tray are at the desk. The wardrobe's open shelves hold towels, the safe and the toiletries. Slippers are between the beds. The bathroom has a hairdryer, a robe on a wall hook, bath towels on a rail, a roll holder, a brush, a bath mat and a pedal bin. A bin and a chair stand at the desk, switches are beside the doors, and a smoke detector and sprinklers are on the ceiling. `minibar_1/door` opens on a tap.

**Guessed:** where the small things go, the floor plan, both room sizes, and the place of the toilet and the wardrobe.

**Left as it is:** seen from outside, the corners between the walls are open.

**Changed after review:** the beds moved to the left, so there is 64 cm to walk to the bathroom, and the armchairs no longer touch the bed.

**Checks:** the viewer passes outside, from every inside spot, walking and at the doors. Reviews are in `reviews/`.
