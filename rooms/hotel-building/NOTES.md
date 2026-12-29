# Hotel building

A nine floor hotel from the outside, put together only from the pieces in `items/`. It uses 41 kinds of piece, 602 in all.

- **Size of the building:** 26.40 m wide, 14.40 m deep, 30.60 m to the roof and 32.27 m to the top of the crown. A floor is 3.20 m high and the ground floor is 5.00 m.
- **Files:** `hotel-building.glb`, `hotel-building.html` (viewer), `scripts/build.py`, `renders/`, `hotel-building.json` (every piece used and how many times).
- **Origin:** on the ground, in the middle of the building. The front looks towards the viewer.
- **With its car park:** 33.60 m wide and 28.88 m deep.
- **Groups:** `car_park`, `ground`, `entrance`, `front`, `side_left`, `side_right`, `back`, `roof`.
- **Moving parts:** both entrance doors and the shuttle's side door slide open on a tap in the viewer.
- **To change the size:** the sections repeat. More floors is one number in `scripts/build.py`. More width needs more sections in each row.

**Guessed:** the back, the sides, the roof, the depth of the building, the lamps and the entrance doors. The reference shows the front well and the rest only partly.

The car park in front is a guess too: a shuttle van, two street lamps, a barrier, a parking sign and wheel stops on pavers.

**Left as it is:** only a small lobby behind the glass doors is modeled, and the rest of the inside is empty. There is no staff door or fire door. The sign panel is empty, so any hotel's name can go there.

**Changed after review:** the stone foot now goes down to the ground on all sides. The corners of the ground floor show granite and not bare metal. The open slits along the shop windows, behind the doors and behind the crown are closed, and the faces that flickered are moved apart. The plants stand closer to the wall, so there is 70 cm to walk past them.

**Checks:** the viewer passes outside, from all three spots, walking and at every door. Reviews are in `reviews/`.
