# Double room in terracotta

The double room of `guest-room` in terracotta: the bed base, cushions, runner, armchairs, curtains and rug change colour, and a painting of desert dunes hangs on the wall. The bathroom is the same, put together only from the pieces in `items/`.

- **Color set:** `terracotta` in `_shared/looks.py`. It changes the bed base, cushions, runner, armchairs, desk chair, curtains and rug, and nothing else. The wall art is the framed dunes, `art-dunes`.
- **Size inside:** bedroom 4.80 x 4.80 m, bathroom 2.40 x 2.40 m, 2.70 m high.
- **Files:** `guest-room-terracotta.glb`, `guest-room-terracotta.html` (viewer), `scripts/build.py`, `renders/`, `guest-room-terracotta.json` (every piece used and how many times).
- **Origin:** on the floor in the middle of the bedroom. The bathroom is on the right, behind the back half of the right wall.
- **Groups:** `floor`, `furniture`, `wall_back`, `wall_front`, `wall_left`, `wall_right`, `ceiling`. A viewer can hide a group to look in.
- **Doors:** `bathroom-door_1/door_leaf` stands open at 80 degrees, `room-door_1/door_leaf` is closed. Both open on a tap in the viewer.
- **Shared wall:** the bedroom side and the bathroom side are separate sections that together make one 12 cm wall.

**Small things in it:** the minibar and the kettle tray are at the desk. The wardrobe's open shelves hold towels, the safe and the toiletries. Slippers are beside the bed. The bathroom has a hairdryer, a robe on a wall hook, a roll holder, a brush, a bath mat and a pedal bin. A bin and a chair stand at the desk, switches are beside the doors, and a smoke detector and sprinklers are on the ceiling. `minibar_1/door` opens on a tap.

**Guessed:** where the small things go, the floor plan, the size of both rooms, where the bathroom door is, and the place of the toilet.

**Left as it is:** seen from outside, the 12 cm corners between the walls are open. They can't be seen from inside.

**Changed after review:** on the bedroom floor the desk chair stayed green in the first pictures. It now takes the room's color too.

**Checks:** the viewer passes outside, from every inside spot, walking and at both doors. Reviews are in `reviews/`.
