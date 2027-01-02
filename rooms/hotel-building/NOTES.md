# Hotel building

The whole hotel from the outside: nine floors in cream stone with dark granite at street level, and a tenth floor on the roof, put together only from the pieces in `items/`. It uses 52 kinds of piece, 919 in all.

- **Size of the building:** 26.40 m wide, 17.80 m deep, 30.60 m to the roof terrace, and the roof floor stands on top of that. A floor is 3.20 m high and the ground floor is 5.00 m.
- **Files:** `hotel-building.glb`, `hotel-building.html` (viewer), `scripts/build.py`, `renders/`, `hotel-building.json` (every piece used and how many times).
- **Origin:** on the ground, in the middle of the building. The front looks towards the viewer.
- **With its car park:** 33.60 m wide and 32.72 m deep.
- **Groups:** `car_park`, `ground`, `entrance`, `front`, `side_left`, `side_right`, `back`, `roof`, `courtyard`, `pavilion` (the walls of the roof floor), `pavilion_glass` and `pavilion_top`.
- **Courtyard:** the Moroccan courtyard stands behind the hotel, with plain outer walls, a stone foot and lattice screens. You can look into it from above.
- **Roof floor:** a plain warm storey set back from the edge, with a terrace in front of it. It holds the spa and the playroom; the rooms themselves are in `rooms/roof-floor`.
- **Machines:** solar panels lie on top. Coolers, water tanks, satellite dishes and an antenna mast stand behind a staff door on the right, where guests do not see them. The generator and its fuel tank stand on the ground at the back left, and cameras watch the corners and doors.
- **Moving parts:** both entrance doors and the shuttle's side door slide open on a tap in the viewer, and the two service doors swing in.
- **Ramp:** beside the entrance steps on the left, two runs of 1 in 12 that are 1.32 m wide, with a landing to turn on, double handrails on both sides and the wheelchair sign. The parking sign and the wheel stops stand further out to leave it free.
- **Service doors:** `staff_entrance` on the left side and `supply_door` on the right side, each with its steps. They stand where the ground floor has its staff hall and its kitchen.
- **To change the size:** the sections repeat. More floors is one number in `scripts/build.py`. More width needs more sections in each row.

**Guessed:** the back, the sides, the roof, the depth of the building, the lamps and the entrance doors. The reference shows the front well and the rest only partly.

The car park in front is a guess too: a shuttle van, two street lamps, a barrier, a parking sign and wheel stops on pavers.

**Left as it is:** only a small lobby behind the glass doors is modeled, and the rest of the inside is empty. The sign panel says HOTEL, and any hotel's name can go there.

**The outer walls:** cream stone blocks on the plain walls, brown split stone round the narrow windows and the terracotta boards, and white stone on the piers and the middle. Every floor has a white band with a moulding, and the walls end in a white cornice. The outer corners have long and short white stones, the square windows stand in deep bronze frames, bronze fins rise beside the tall glass, and patterned bronze screens fill the narrow bays. All of it is made of separate pieces that can be left out or swapped.

**Changed after review:** the stone foot now goes down to the ground on all sides. The corners of the ground floor show granite and not bare metal. The open slits along the shop windows, behind the doors and behind the crown are closed, and the faces that flickered are moved apart. The plants stand closer to the wall, so there is 70 cm to walk past them.

The outer walls were flat and dull before. They now have stone, depth and bronze, the bands and cornices meet at every corner, and no window or slope cuts through another piece (`reviews/round-outside-walls.md`).

**Checks:** the viewer passes outside, from all three spots, walking and at every door. Reviews are in `reviews/`.
