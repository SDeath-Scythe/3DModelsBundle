# Library, review round 1

**Looked at:** the five draft renders (03 rendered for this review), two extra close views of the bookcases made outside the repo, `build.py`, `item.json`, `_shared/assemble.py`, the bookcase and ladder scripts, and `library.glb` read back into Blender. Measured: size and place of every item, which items cut into each other, plan gaps, the widest walking route to each place, the swing of the room door and all 14 cupboard doors in steps of 5 degrees, and 90,000 rays. The moves in points 1, 3 and 4 were tried on a copy outside the repo and measured again.
**Not covered:** `NOTES.md` and the HTML viewer (neither is there yet), final-quality renders.

## Findings

**1. HIGH: the armchairs stand too close to the low table.** Only 22 cm between each chair and the table: no room for knees, and nobody can get into the chair.
*Change (tested):* turn the table so that its short side lies between the chairs, and move the group a little to the right.

    SX, SY = .71, -.20
    R.put("coffee-table", SX, SY, .013, 90)
    R.put("leather-armchair", SX - 1.10, SY, 0, 84); R.put("leather-armchair", SX + 1.10, SY, 0, -84)
    R.put("book-stack", SX + .08, SY - .30, .4335, 12); R.put("open-book", SX - .10, SY + .15, .4335, 82)

The gap is then 36 to 38 cm, and the front feet of the chairs still stand on the rug.

**2. HIGH: the bookcases have open slots between them, and the ladder's rail is broken at every one.** The crowns touch, but the sides are 1.20 m apart on a pitch of 1.283 m. So there is an 8.3 cm wide slot down to the floor at each of the five joints (four on the back wall, one on the right wall), with the bare wall behind it. The brass rail stops at each slot too (rail x -0.600 to 0.600 on the middle case), so the ladder could not roll from one case to the next. It is plain to see in 03 and 02.
*Change:* a small filler item for each joint, in the same walnut and brass, with x = 0 in the middle of the joint and y = 0 at the wall:
- upper strip 0.082 wide, 0.020 deep, z 0.811 to 2.283, front at y -0.360
- lower strip 0.082 wide, 0.020 deep, z 0 to 0.779, front at y -0.420
- shelf piece 0.078 wide, 0.455 deep, z 0.780 to 0.810
- rail 0.0826 long, radius 0.011, at y -0.422, z 1.868

Place it on the back wall at x = (i - 1.5) * B for i = 0 to 3, and on the right wall at y = .62 - .5 * B. The strips end at the front of the case sides, behind the doors, so the doors stay free.

**3. MEDIUM: the way between the table chairs and the armchair is only 58 cm.** It is the way to the ladder side from the window, and it closes when somebody sits at the table.
*Change (tested):* point 1 opens it to 86 cm with the chairs pushed in. On the other side 85 cm stay free to the right-hand bookcases, also with their cupboard doors in mind (a door needs 60 cm).

**4. MEDIUM: the globe blocks a cupboard.** The left door of the first bookcase hits the globe at 55 degrees.
*Change (tested):* put the globe at the end of the reading table and move the table group 10 cm towards the door wall.

    for y in (-.55, .2502): R.put("dining-table", -2.62, y)
    for y in (-.55, .25): R.put("dining-chair", -2.02, y, 0, -90)
    R.put("open-book", -2.50, .30, .7503, 90); R.put("book-stack", -2.78, -.20, .7503, 40)
    R.put("globe", -2.95, 1.05, 0, 25)

The door then opens to 100 degrees without touching anything. The globe is 20 cm from the table and 66 cm from the bookcase.

**5. MEDIUM: all seven bookcases hold exactly the same books.** The same blocks of green, red and white, the same leaning book and the same lying pile come back in every case, which is the first thing you notice in 02.
*Change:* no new model needed. The rows are separate parts (`books_1` to `books_4`) and all of them are at most 25.5 cm high, with at least 30 cm of room on every shelf. Let each case have its own order. The shelves are at z 0.810, 1.170, 1.525 and 1.880, so move a row by the difference. `books_lying` always goes with `books_2`. Orders from the lowest shelf up: 1234, 3142, 2413, 4321, 1432, 3214, 4123. For cases 2, 4 and 6, also set `scale.x = -1` on the four rows and the pile. The books have no titles, so a mirrored row looks right.

**6. MEDIUM: the viewer spot "At the reading table" gets too close to the low table after point 1.** Only 28 cm are left.
*Change:* in `item.json`, eye `[0.6, 1.6, -0.6]` to `[0.6, 1.6, -0.95]` (60 cm free).

**7. LOW: 4 cm of wall without skirting at the outer ends of the bookcases.** The strips stop at the edge of the crown (3.2075), but the side of the case is at 3.166.
*Change:* on the back wall `(-3.6, -2 * B - .600), (2 * B + .600, 3.6)`, on the right wall `(-2.4, .62 - B - .600), (.62 + .600, 2.4)`.

**8. LOW: the newspaper rack is cut off in the lower left corner of 02.** You see two bits of a rail and cannot tell what it is.
*Change (not tested):* in 02, look at (-1.0, .4, .90) instead of (-1.2, 1.0, .95), or accept it and give the rack a view of its own.

**9. LOW: the reading table is the restaurant's marble table with its green chairs, and there is no lamp to read by.** It works, but walnut with a table lamp would suit this room better. Neither is in the repo as a loose item, so note it.

**10. LOW: no NOTES.md yet.**

## Checked and fine

- It reads as a small hotel library at once: bookcases, ladder, globe, rack, armchairs and table are all easy to recognise.
- Everything stands on the floor or on the rug and tables (z 0 to 0.001, books 0.3 to 0.5 mm above the tops). Nothing cuts into another item or through a wall.
- The door swings from 0 to 90 degrees and touches nothing. Its lower edge is 6 mm above the floor.
- From the door the way in is at least 80 cm wide to the rack, the armchairs and the right-hand bookcases. The rack is 92 cm from the door frame.
- The ladder hangs on the rail (y 1.978, z 1.868) with both wheels on the floor. It stands in front of the left door of the second case, which is right for a ladder that rolls.
- Thirteen of the 14 cupboard doors are free of furniture, apart from the ladder.
- Sizes: bookcase 2.36 m in a 2.70 m room, table 0.75 m, globe 1.12 m, rack 1.02 m.
- No ray leaves the room, so there are no gaps in the walls, floor and ceiling.

Verdict: FIX
