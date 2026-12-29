# Hotel building, review round 2

**Looked at:** the new `hotel-building.glb` read back into Blender, the 9 pictures, 12 small pictures of my own at the places from round 1, `build.py` and `NOTES.md`.
**Measured:** 2.5 million rays for gaps, 4.1 million rays for faces that lie on each other, lines of rays down and up over the walk, the lobby and the roof edge, and 1.4 million rays at the two sides of the ground floor for bare metal. All 36 kinds of item in the building have the same size as the current item files, to 0.6 mm.

| Round 1 point | State | Measured now |
|---|---|---|
| 1. Building floats 6 cm | Fixed | Foot goes down to z -.063. Rays at z -.03 from the back, both sides and the end of the walk all hit granite. |
| 2. Plain metal and flicker at the front corners | Fixed | Front rows end at x 13.181, inside the side stone at 13.19. Seen from the sides, the only bare metal is the normal joints between wall slabs. Nearest face behind the front stone is 28 mm away. |
| 3. Last shop window sticks out | Fixed | Ends at x 13.181, was 13.2005. |
| 4. Slits along the shop windows | Fixed | Windows start at y -4.830, floor and ceiling end at -4.80. No opening in any of the measured lines below or above the windows, and no ray got through from the walk apart from the hairline named below. |
| 5. Hole behind the entrance doors | Fixed | Threshold and lobby floor meet at y -4.64. |
| 6. Slit and flicker behind the crown | Fixed | A low wall runs behind the whole crown, and the roof is closed in all lines down. The dark core ends 4 cm in front of the white bands' back. |
| 7. Flicker at the ends of the ledges | Fixed | Ends at x 13.231, 3 cm past the front wall. No shared face found. |
| 8. Plants narrow the walk | Fixed | 70 cm from column to leaves, 83 cm to the pot. No leaf goes into the wall. |
| 9. Glass strip and sign band | Fixed | The strip is blue glass. The boards end at x 3.2035, 3 mm past the grey wall. |
| 10. No second door | Covered | `NOTES.md` says there is no staff door or fire door. |
| 11. No notes | Covered | `NOTES.md` gives the sizes, what is guessed, and that the inside is empty apart from the lobby. |

## Still open

One small thing comes from an item: `facade-window` still shows 2 cm of cream wall between its grey frame and the glass, on the four square windows over the entrance. Its own round 2 review has the one number to change. Build the item and the building again after that.

Two more things are too small to see, so leave them:

- The underside of the crown's lowest band and the new low wall share a plane over a strip less than 2 cm deep, 30 m up. 6 of 4.1 million rays met it.
- 15 of 2.5 million rays, all almost level with the floor or ceiling, slip through the hairline where the floor or ceiling of the walk ends at the wall.

The viewer test passes from outside, from both spots, walking and at both doors.

Verdict: PASS
