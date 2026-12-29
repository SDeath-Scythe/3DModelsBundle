# Corridor, review round 1

**Looked at:** the 5 new pictures, one viewer picture, `build.py`, `assemble.py`, `item.json`, and `corridor.glb` read back into Blender. Measured: every part's size and place, triangle hits between items, door swings, about 38,000 rays at the edges and corners, 44,000 rays in all directions, and rays around two of the four doors (all four are placed the same way).
**Not covered:** no usable reference photo (the only file in the reference folder is a black picture), so sizes are judged against the item notes and normal building sizes. No moving viewer. The fixes below are worked out from the measurements, not built.

## Findings

**1. HIGH: open slit in the floor at all four room doors.** The floor ends 12 mm past the wall face (x 0.912), but the door threshold only starts at 0.936. That leaves a hole 24 mm wide and 90 cm long. Rays from eye height go straight through it, and it is the bright white line under the doors in pictures 02, 03 and 04.
*Change:* add floor in the doorways, as the guest room does. Start it at .912, not .900, so it does not lie on the floor section at the same height:

    for y in (-3.0, 1.8): R.patch("floor-corridor", (1.8, 2.4), -1.02, -.912, y - .47, y + .47, f"floor_door_left_{y}")
    for y in (-1.8, 3.0): R.patch("floor-corridor", (1.8, 2.4), .912, 1.02, y - .47, y + .47, f"floor_door_right_{y}")

Look at the squeezed pattern in picture 03 afterwards. If it shows, use `floor-room` as in the guest room.

**2. MEDIUM: skirting stops short of every door.** It ends at the edge of the door section, 7.1 cm before the frame on both sides (8 bare pieces). Picture 03 shows the cut end and the bare notch left of the frame.
*Change:*

    for side, ys in (("left", (-3.0, 1.8)), ("right", (-1.8, 3.0))):
        for y in ys:
            R.strip(side, "skirting", y - .6, y - .529); R.strip(side, "skirting", y + .529, y + .6)

**3. LOW: the cornice stops dead against the end walls.** The side cornices run into the end wall and nothing crosses it (pictures 02 to 04). There is no gap. It only looks unfinished.
*Change:* leave it and say so in NOTES.md. The middle of the ceiling is 7 cm higher, so a straight cornice across the end would hang below it.

**4. LOW: open notches at the four outside corners** (about 11 x 11 cm), and the end walls are 2.78 m high against 2.70 m for the side walls. Only seen from outside.
*Change:* leave as is and note it, same as in the guest room.

**5. LOW: the doors cannot be opened, and there is nothing behind them.** `moves` is empty in `item.json`, which is right for now.
*Change:* keep it empty, and write in NOTES.md that the rooms behind are not built.

**6. LOW: the mirror is a plain grey gradient in the viewer** (viewer picture "Walk in"). The rendered pictures are correct.
*Change:* nothing in `build.py`. Mention it in NOTES.md, which does not exist yet.

## Checked and fine

- Walls, corners and ceiling: no ray escapes at any inside corner, ceiling edge or end wall floor edge, or through the frames of the two doors tested. Point 1 explains the escaping rays at the floor edges.
- Wall sections: they lap 1 mm and no joint shows in the pictures.
- Nothing cuts into anything else apart from the planned laps in walls, skirting and corners. Bins stand at z 0.
- Pictures sit 1 mm off the wall, 1.05 to 1.95 m high (centre 1.50). Lights touch the raised ceiling at 2.772.
- Doors swing away from the corridor and hit no other item from 0 to 80 degrees. No door faces another one.
- Walking space: 1.80 m between walls, 1.77 m between door frames, 1.49 m beside a bin. The bin at y 3.0 stands across from a door, but that door opens the other way.
- Bins are 44 cm or more from the nearest door frame. Skirting is not doubled except inside the four corners, same marble.
- Sizes: door frame 2.13 m, handle 1.00 m, bin 0.60 m, mirror 0.25 to 2.15 m, ceiling 2.70 and 2.77 m. All plausible for a hotel corridor.

Verdict: FIX THEN PASS
