# Hotel event hall, review round 1

**Looked at:** a draft build, not the final one: its GLB read back into Blender and its five small, noisy renders. Also `build.py`, `item.json`, `_shared/assemble.py`, `_shared/viewer/main.js` and a reference photo. Measured: size and place of every item, which items cut into each other, plan gaps, walking routes, the door swing in steps of 5 degrees, faces in one plane, and 100,000 rays. The changes in points 1 and 2 were tried on a copy outside the repo, measured again and looked at in two pictures.
**Not covered:** the page itself. No browser was used, so walking and tapping were read from the code only.

## Findings

**1. HIGH: the door hits a chair, and the way in is blocked.** From 65 degrees on, the door leaf cuts into `banquet-chair_24` (the front chair of the right front table). The chair stands 65 cm in front of the door wall and covers half of the doorway. The widest way from the door into the hall is only 43 cm.
*Change (tested):* put the door in the middle, so that it opens onto the free aisle between the tables. In `build.py`:

    R.wall("front", [P] * 4 + [D] + [P] * 3, skirting=(0, 1, 2, 3, 5, 6, 7), cornice=False)
    R.door("front", "room-door", .6, inside=True)
    for lo, hi in ((0, .071), (1.129, 1.2)): R.strip("front", "skirting", lo, hi)       # beside the door
    R.patch("floor-lobby", (2.4, 2.4), .13, 1.07, -4.92, -4.8 - UNDER, "floor_entrance")   # floor under it

and in the picture `02_from_the_door`: `eye=(.6, -4.3, 1.65), look=(-.4, 1.9, .95)`.
In `item.json`, first `inside` spot: `eye` `[0.6, 1.6, 3.7]`, `look` `[-0.4, 0.9, -1.9]`.
The door then stays about 70 cm from every chair, and the way in is 1.1 m wide. The new spot is outside the reach of the door leaf.

**2. MEDIUM: the stage steps are squeezed in behind a chair.** Only 49 cm are free between the first step and `banquet-chair_9`, and at the top the speaker's stand is 42 cm from the steps and covers a third of their width.
*Change (tested):* in `build.py`, `R.put("stage-steps", 1.75, SY - 1.222)` to `R.put("stage-steps", .37, SY - 1.222)`. The steps then stand at the end of the middle aisle and lead up between the head table and the speaker's stand, where 1.0 m is free. The nearest chair is 74 cm away, to the side.

**3. MEDIUM: walking down from the stage leaves you 2.0 m high.** The third spot stands on the stage, with the eye at 2.0 m. Without a list of floors the viewer keeps the eye at the same height when you tap the hall floor, and from the hall you cannot tap your way onto the stage at all.
*Change (from the code, not tried in a browser):* in `item.json` add `"floors": [0, 0.4],`, as `rooms/hotel-building/item.json` does for its platform.

**4. LOW: `NOTES.md` still has the fill-in words `EV_LEFT` and `EV_CH`.** Put the real text there.

**5. LOW: for the notes.** The photo shows long tables with red skirts in a U, with cream chair covers. The round tables, the brown chairs, the stage and the screen are a choice of this room. No change needed.

## Checked and fine

- Nothing floats. Tables, chairs, flip chart, planter, stage and steps stand at z 0 to 0.001, and the head table, its two chairs and the speaker's stand on the stage at z 0.40.
- All 24 pads and 26 bottles touch the table tops (0.5 mm or less deep) and lie inside the edge.
- No chair cuts into a table: 25 to 37 mm are free at the cloths of the round tables, 8 to 9 mm at the head table.
- The chairs on the stage have 85 cm behind them to the screen. The 4.5 cm gap between stage and wall is fine.
- Both ACs fill one ceiling square each, beside a light panel, and cover none.
- The screen, picture and clock touch their walls. The bottom of the screen is 51 cm above the stage.
- The curtains are 7 cm in front of the windows, clear of the skirting, and 4 mm from each other.
- Walking, with points 1 and 2 changed: 1.0 m wide along the windows, the right wall, between the table rows and to the flip chart and the planter, 84 cm between the left table and the stage side.
- "In front of the stage" is 1.17 m from the nearest thing and looks at the screen. "From the speaker's stand" looks over the stand (16 percent of the view) at the tables.
- Faces in one plane: only hidden ones (behind and under the skirting, under the pads). Nothing that would flicker in view.
- Two rays in 100,000 left the room, none in a second run of 60,000, so there is no real gap between wall sections.

Verdict: FIX THEN PASS
