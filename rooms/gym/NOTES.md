# Hotel gym

A gym with two treadmills, a cross trainer, a bike, a bench, dumbbells and a mirror along the whole back wall, put together only from the pieces in `items/`.

- **Size inside:** 7.20 x 4.80 m, 2.70 m high.
- **Files:** `gym.glb`, `gym.html` (viewer), `scripts/build.py`, `renders/`, `gym.json` (every piece used and how many times).
- **Origin:** on the floor in the middle.
- **Groups:** `floor`, `furniture`, `wall_back`, `wall_front`, `wall_left`, `wall_right`, `ceiling`. A viewer can hide a group to look in.
- **Doors:** `room-door_1/door_leaf` opens on a tap in the viewer.
- **Mirror:** The mirror is a real reflection in the viewer (`"mirror": true` in `item.json`). In another program, give the `mirror` material a reflection of its own.

**Guessed:** the size of the room and the places of the machines. The photos show the machines, the wood and mirror wall and the wood floor.

**Left as it is:** the skirting is white under the mirror and red marble on the other walls. Both treadmills are the same kind; the photos show two kinds.

**Changed after review:** the mirror now reflects the room from every side and is as bright as the room, and only two sockets are left on the wood.

**Checks:** the viewer passes outside, from every inside spot, walking and at the doors. Reviews are in `reviews/`.
