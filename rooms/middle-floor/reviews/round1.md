# Middle floor, review round 1

**Verdict: FIX** (one HIGH, a one-line fix; the plan is good)

**Looked at:** the draft GLB and its ten pictures, and four extra pictures. Measured: every item against every other (mesh against mesh), all six room doors and the fire door swung from 0 to 95 degrees, free width on foot from the corridor with the doors open at 80, faces within 0.5 mm of each other, and rays for gaps from 20 standing points.
Coordinates are the cell's own, in metres, as in `_shared/layouts.py`. Cells `corridor`, `lobby` and `lounge` use the floor's own coordinates.

## Findings

**1. HIGH: open slits in the floor, 1 cm wide.** The corridor floor stops at y -0.900 and 0.900, the next floor starts later. You look through to the outside:
- at all six room doors: 11.5 mm, y 0.900 to 0.912 on both sides of the corridor, as wide as the door
- between corridor and lift lobby (y 0.900 to 0.911) and between corridor and lounge (y -0.911 to -0.900): 10.5 mm, over the full 5.40.

The ceiling is made wider for this, the floor is not.
*Change in `corridor()`:* give `floor-corridor` the same width as the ceiling: `o.scale.x = 1 + 2 * UNDER / 1.8 + .001`. Tested on the bedroom floor, which uses the same function: all closed.

**2. MEDIUM: a bin stands in the laundry's doorway.** `corridor`, `floor-bin_1` (x -3.11 to -2.85, y 0.59 to 0.85) stands in front of door 105 (frame x -3.95 to -2.89), on the handle side.
*Change:* put this bin on the front side, at (-2.98, -0.72). It is free there on both floors.

**3. MEDIUM: two wall faces at the same place in the laundry.** `laundry_room`, right wall, x 2.40, y 1.16 to 3.66, full height (16.7 m2 in all). The left wall of the stairs is 12 cm thick and comes out exactly in the laundry's own wall face. It may flicker beside the folding table. At the outside end (y 8.35 of the floor) the same.
*Change in `stairs_room()`:* `half=True` on `R.fit("left", ...)`, as on the right wall.

**4. MEDIUM: the steel sills of the lift doors lie 0.2 mm above the floor.** `lobby`, y 3.24 to 3.31, both lifts. Steel over marble, so flicker will show.
*Change in `lobby()`:* put `lift-doors` 1 mm higher (z .001).

**5. LOW: the ball blocks the dumbbells.** `gym`, `exercise-ball_1` (x -3.47 to -2.83, y 0.63 to 1.27) lies right in front of the rack (y 1.73), 0.46 away.
*Change:* ball to (-0.50, -2.05), under the picture.

**6. LOW: little room for the two chairs at the window end.** `meeting_room`, `office-chair_9` and `_10`: backs at y 3.08, curtain at y 3.41, so 0.33 to pull a chair out.
*Change:* `Y` from .35 to .20. That gives 0.48 there, and still leaves 0.62 between the first chairs and the flip chart (worked out, not built).

**7. LOW: not much room for the cues.** `billiard_room`: 1.03 from table 1 to the left wall (0.89 to the cue rack), 1.35 between the tables. A cue needs about 1.40.
*Change:* tables and lamps to x -2.35 and 1.55. That gives 1.28, 1.45 and 1.28 to the round table (worked out, not built).

**8. LOW: the lower part of the screen is hidden.** `event_hall`: the picture starts at z 0.98, the head table is 1.15 high, its chairs 1.34, the lectern 1.85 and in front of the right edge (x 0.88 to 1.62).
*Change:* lectern to x 1.75, where it stands clear of the screen (x -1.30 to 1.30), and the head table to x -1.35.

**9. LOW: the floor board promises a room that is not there.** `lobby`, left wall: "Rooms 201 to 808". Each bedroom floor has seven numbers, so the last one is 807.
*Change in the item `lift-directory`:* "Rooms 201 to 807".

**10. LOW: two wall faces 0.5 mm apart.** `lobby`, right wall, x 2.70, y 0.90 to 0.96, full height: the lobby wall and the end of the corridor wall. Same paint, so little shows.
*Change:* start the lobby's side walls 6 cm later (`y0=.96`), but keep skirting and cornice from 0.90.

## Good as it is

- All doors stand in their wall openings, open to 95 degrees without touching anything, and have the right number beside them. Plates and pictures are clear of frames and of each other.
- No furniture stands in other furniture or in a wall, and nothing floats or is sunk. Meeting tables, folding tables and tucked-in chairs are as meant.
- Every room can be walked with at least 0.55 clear: to the window, all machines, the bar stools and behind the bar, the bookcases, the stage steps. The lounge and corridor have over 0.80.
- Lifts and lounge line up with the corridor. The stairs are open at the top, as planned.
- No mirrored lettering. Only the book rows of every second bookcase are mirrored, and they carry no text.
