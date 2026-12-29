# Hotel billiard room, review round 1

**Looked at:** a draft build, not the final one: its GLB read back into Blender and its five small, noisy renders. Also `build.py`, `item.json`, `_shared/assemble.py`, `_shared/viewer/main.js`, one reference photo, and two extra pictures from the "inside" spots. Measured: size and place of every item, which items cut into each other, plan gaps, walking routes, the door swing in steps of 5 degrees, faces in one plane, and 100,000 rays.
**Not covered:** the page itself. No browser was used, so walking and tapping were read from the code only.

## Findings

**1. LOW: the open door goes through the person at "From the door".** The spot is 70 cm from the hinge and the door leaf is 90 cm wide, so when the door is tapped there, the leaf passes through the eye.
*Change:* in `item.json`, first `inside` spot, `eye` from `[2.9, 1.6, 3.0]` to `[2.9, 1.6, 2.5]`. That is 1.16 m from the hinge and 45 cm from the curtain. The view stays the same.

**2. LOW: the coffee table stands in the rug, not on it.** All four legs are on the rug, but their feet are at z 0 and the rug is 13 mm thick, so the 4 mm glides and 9 mm of each leg are hidden in it.
*Change:* in `build.py`, `R.put("coffee-table", SX, 1.95)` to `R.put("coffee-table", SX, 1.95, .013)`.
The front legs of the sofa and one leg of each armchair sink in by the same 13 mm. Leave those: their other legs are on the marble.

**3. LOW: `NOTES.md` still has the fill-in words `BIL_LEFT` and `BIL_CH`.** Put the real text there.

## Checked and fine

- Nothing floats. The table, sofa, chairs, stools and planter stand at z 0 to 0.001. The lamp and both ACs touch the ceiling grid, and the picture, clock and cue rack touch their walls.
- Nothing cuts into a wall or into another item, apart from the legs in the rug (point 2).
- Room to play, from the cushion: 2.25 m on the left, 2.6 m to the curtain and 2.2 m to the stools on the right, 2.1 m at the front, 1.82 m to the armchairs at the back. A cue is about 1.45 m long.
- The lamp hangs over the middle of the table, 85 cm above the rails. Its lower edge is 1.65 m above the floor.
- Both ACs fill exactly one ceiling square and cover no light. The nearest light is 20 cm away.
- The door swings from 0 to 80 degrees and touches nothing. It stays at least 60 cm from the curtain.
- Walking: 1.1 m wide to the cue rack, the stools and the window, 95 cm to the left armchair, 80 cm to the sofa side of the rug.
- The curtain is 7 cm in front of the window and clear of the skirting.
- The "By the sofa" spot is 48 cm from the pool table, the "At the pool table" spot 88 cm from the nearest thing. Both look at what their name says.
- Faces in one plane: only hidden ones (behind the picture, behind and under the skirting, feet on the rug). Nothing that would flicker in view.
- Two rays in 100,000 left the room, one of them traced to a hairline beside a ceiling bar. No gaps between wall sections.
- The black seats with buttons, the rug, the picture, the grid ceiling with round lights and the table with metal corners fit the photo.

Verdict: FIX THEN PASS
