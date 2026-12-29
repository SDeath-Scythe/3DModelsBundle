# window-blind: review round 1

Verdict: **FIX**. The tilt button pushes slats through the rails and through the ladder cords.

Looked at: all renders, `item.json`, `scripts/build.py`, `check_item.py`, and `window-blind.glb` measured in Blender. Compared with the reference. Sizes are metres with Z up, as in `build.py`, unless it says three.js.

`check_item.py`: PASS, 73 parts, 7,404 triangles, 0.23 MB. It only checks the open position.

## Findings

1. **must: The first and the last slat go through the rails when the blind shuts.**
   - Where: At 74 degrees `slat_01` reaches down to z .0088, and the bottom bar's top is at z .0182, so it is 9.4 mm inside. `slat_52` reaches up to z 2.2116, and the head rail starts at 2.208, so it is 3.6 mm inside. `slat_01` already cuts 0.9 mm into the bar when open.
   - Fix: Set `z0 = .046` and `zt = H - .068`. That leaves about 2 mm at each end when shut.
2. **must: The ladder rungs stay at the open angle while the slats turn, so all 52 slats are cut by them.**
   - Where: `ladder_steps_1` to `_3` hang on the root. When shut, each one crosses all 52 slats. They also graze the slats when open.
   - Fix: Build each rung under its own slat pivot instead: from y -.0272 to .0272 at z -.0053 in the pivot's own axes. They then turn with the slats.
3. **should: The upright ladder cords hang in the air when the blind is shut.**
   - Where: The slats' front edge moves back to y -.0454, but the front cords stay at -.0634: 18 mm of air. At the back it is 13 mm.
   - Fix: Slide the front cords 16 mm back and the rear cords 10 mm forward in the same move (three.js z -.016 and +.010). The viewer takes one slide for each move, so let a move hold a list of extra nodes with their own slide.
4. **should: From the front it is a plain grey blind, but the title and the text say grey and cream.**
   - Where: Pictures 01, 02 and 04 show only grey, because the cream is on the wall side of every slat. In the reference the front shows grey and cream stripes of about the same height, with a pair every 65 to 70 mm.
   - Fix: Alternate the slats, one grey and one cream on both faces, with `PITCH = .034`. That makes 63 slats, and the list in `moves` follows by itself. If you keep it as it is, change the text to "grey slats with a cream back" and `title_b` to "in dark grey".
5. **nice: The rear ladder cords cut into the slats' back edge.**
   - Where: The cords fill y -.0173 to -.0159 and the slats end at -.0166. At the front there is a 2.3 mm gap, so it is uneven.
   - Fix: Move the rear cords 1.5 mm towards the wall.
6. **nice: There are no lift cords through the slats.**
   - Where: The pull cord goes into the head rail, and nothing lifts the bottom bar.
   - Fix: Add one cord of radius .0008 at each ladder, through the middle of the slats, that ends in the bottom bar.

## Checked and fine

- The turn is right: +42 about three.js X, from 32 to 74 degrees, lowers the room edge. Each pivot is on its slat's middle line. No slat touches the next one, open or shut.
- The rod, pull cord, brackets and end caps are in place and clear of the slats. Size 0.60 x 0.09 x 2.25 m is right for a narrow window.
