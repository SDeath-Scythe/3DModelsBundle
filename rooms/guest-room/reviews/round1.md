# Guest room, review round 1

**Looked at:** all 8 pictures and the sheet, `build.py`, `assemble.py`, `item.json`, and `guest-room.glb` read back into Blender (there is no `.blend` in the folder). Measured: size and place of every part, triangle hits between items, faces lying on each other, gaps in plan, both door swings, and rays from inside each room at every corner, floor and ceiling edge to find holes. Nothing was rendered.

## Findings

**1. HIGH: the bathroom shell is open along its edges.** The white and brown lines in picture 07 are real slits, not reflections. Rays from inside leave the room along all four floor edges, all four ceiling edges and three of the four corners. In the fourth (left-front, by the basin) they reach the bare paint of the bedroom wall, which is the brown line. The tile sections end on the corner line, but the grout bed lies 2 to 3 mm behind the tile face, so there is nothing in the corner. The bedroom corners are closed.
*Change:* in `Room.wall`, make the outer end of the first and last section run 12 mm past the corner (wall sections only, not skirting or cornice): `o.scale.x = 1 + .0125 / w`, and move the section 6 mm outwards along the wall. Scale the bathroom floor and ceiling by `1 + .024 / 2.4` in x and y, so they go 12 mm under and over the walls. Tested on the measured geometry: 0 rays escape at all 12 edges. Then let the doorway strip only fill what is left: centre x 2.454, `scale.x = .108 / 2.4`.

**2. HIGH: only 29 cm between the left side of the bed and the back armchair** (chair to x -1.23, duvet from x -0.98, at y 0.75). The guide asks for 60 cm. The right side has 84 cm.
*Change, both parts:*
- Move everything on the bed wall 15 cm to the right: headboard, bed, bedside tables, telephone, lamps, canvas, and the rug. The bed then has 71 cm to the wardrobe.
- `tub-armchair` at (-1.72, -.10) turn 30, `tub-armchair` at (-1.72, -1.75) turn 150, `round-table` at (-1.84, -.925).
- Measured result: 64 cm beside the bed, 28 cm from the front chair to the desk, 25 cm to the front wall. The group is then left of the window centre. Moving the bed alone does not reach 60 cm.

**3. HIGH: the bed stands inside the headboard.** Panel face y 2.353. Bed bases and mattress reach 2.375 (22 mm in), pillows 2.385 (32 mm in, through the panel and the backing).
*Change:* `BED = R.y1 - HB - 1.033`. Then the pillows stop at 2.352. The duvet foot moves to y 0.284, so put the rug at y -.62 (it ends at 0.231). Correct the "1.00 m" in the headboard's NOTES.md too.

**4. MEDIUM: the glass shelf sits 8 mm above the tap lever** (lever top 0.982, glass 0.990, lever straight under it), so the tap cannot be lifted. The mirror is also low, centre 1.47.
*Change:* `mirror-shelf` height 1.12 to 1.22. Shelf at 1.09, mirror centre 1.57, top 1.92.

**5. MEDIUM: skirting stops short of both doors.** Bathroom door: bare wall y 1.20 to 1.346 and 2.254 to 2.40 (picture 03, both sides of the frame). Room door: x 1.20 to 1.271 and 2.329 to 2.40.
*Change:* add short skirting pieces of 14.6, 14.6, 7.1 and 7.1 cm there. Cut the piece to length instead of scaling it, or the marble gets squashed.

**6. MEDIUM: no cornice on the window wall beside the curtain** (y -2.4 to -1.2 and 1.2 to 2.4). The back and front cornices end in the corner against bare wall, visible in pictures 02, 04 and 05.
*Change:* let `cornice` take piece numbers like `skirting` does, and use `cornice=(0, 2)` on the left wall. The curtain is 1.19 to 1.20 wide each way, so the ends meet its edge.

**7. MEDIUM: the toilet belongs to `wall_right`,** so it disappears with the wall when the viewer looks from the right, although it stands on the floor.
*Change:* `R.put("toilet", R.x1, R.y0 + .58, 0, -90)`.

**8. MEDIUM: no picture shows the front wall** (TV, split AC, desk front, room door), and picture 01 hides the whole bathroom behind the right wall.
*Change:* add `09_desk_wall`, for example eye (1.35, 1.3, 1.6), look (-.7, -2.4, 1.2), lens 19. Take 01 from the front right, high enough to see into both rooms.

**9. LOW: the right reading lamp points away from the bed.** Both heads turn 14 degrees to +x (picture 04).
*Change:* right lamp `pose={"lamp_head": (0, 0, -28)}`.

**10. LOW: towel ring is 2.3 m from the basin,** on the opposite wall, and the towel hangs to 0.61 m.
*Change:* `R.on("front", "towel-ring", BX + .30, 1.30)`, between the basin and the left wall. It is clear of the door swing.

**11. LOW: no floor under the outer part of the room door.** The floor ends at y -2.40 and the threshold at -2.484, the wall goes on to -2.52. It shows when the door is opened.
*Change:* a strip like `floor_doorway`: centre (1.8, -2.46), 0.94 x 0.12 m.

**12. LOW: doorway strip overlaps the bedroom floor by 2.5 mm at the same height,** which can flicker as a hairline. Fixed by the strip size in point 1.

**13. LOW: "From the door" starts at x 1.30, 5 cm from the open room door** (leaf from x 1.35).
*Change:* eye x 1.3 to 1.05.

**14. LOW: open notches of 12 x 12 cm at the outside wall corners,** and a 12 cm slot in the back between bedroom and bathroom (x 2.40 to 2.52). Only seen from outside.
*Change:* fill each with a `wall-plain` scaled to 12 cm wide, or note it as left as it is.

**15. LOW: the desk has no chair.** A `dining-chair` (0.55 x 0.59 m) fits the 0.78 m knee space, centre x -.26. Leave it out if the reference has none, and say so in NOTES.md. The room has no NOTES.md yet.

## Checked and fine

- No furniture cuts into other furniture except the bed. Only contact touches elsewhere: tray and screen, screen post and tiles, thresholds and floor.
- Everything on the floor stands at z 0 (rug 0.2 mm, telephone 0.5 mm above the table). Everything on a wall touches its wall.
- Bathroom door: open or swinging shut, 57 cm or more from the towel ring, 87 cm from the shower, 1.1 m from the basin. Handle height 1.03.
- Room door: swings from x 1.28, 36 cm clear of the coat stand. About 75 cm between the open leaf and the wardrobe corner.
- Path to the bathroom door is over 80 cm. Toilet has 39 cm to the side wall, 42 cm to the shower, and the space in front is clear (nearest is the basin corner, 67 cm away). Basin has 97 cm to the shower and about 1 m in front.
- Shower: the door slides behind the fixed glass and leaves about 50 cm to walk in. Handle clear, head at 1.9 m, drain and mixer in place.
- Heights: TV centre 1.38, AC 2.18 to 2.48 (8 cm under the cornice), lamps 1.32, canvas 1.45 to 2.25, sockets 0.60.
- Shared wall: 30 + 90 mm with no gap, and the door frame covers both faces.
- Bedroom corners and ceiling edges are closed. Skirtings and cornices overlap only inside their corners, same material.
- Colours and materials match the described reference.

Not covered: the moving viewer itself (no browser in this review).

Verdict: not ready yet. Fix 1 to 3 first, then 4 to 8, and render all views again.
