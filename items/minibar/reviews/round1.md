# Review round 1: minibar

Looked at: all 7 pictures of the fast draft; `scripts/build.py`; `item.json`; `minibar.glb` measured on its own (parts that touch nothing, faces closer than 0.7 mm, sizes); the door turned in 12 steps and tested against the fixed parts; the turn worked out with the same three.js code as the viewer. No photo of this one was available, so it is judged against ordinary real ones. The changes below were tried on a copy outside the repo. Heights are z above the floor and front is -y, in metres.

## Problems

- **HIGH: the door opens the wrong way, through the fridge.**
  - Evidence: `math.radians(-100)` turns the door backwards. Its free end is at y 0.23, behind the case, and the door panel cuts through the right side, top, bottom and a foot (pictures 01, 04 and 06).
  - Change: `P.rotation_euler.z = math.radians(88)`. The door then stands open to the front and shows its racks.
- **HIGH: the close button would not close it.**
  - Evidence: the viewer adds the turn to the y angle of the node. Past 90 degrees three.js stores that angle another way round, so from 100 degrees open a turn of 100 ends about 160 degrees away from shut.
  - Change: keep the open angle under 90 (88 above) and set `turn` in item.json to `[0, -88, 0]`. Worked out this way it ends exactly shut.
- **HIGH: when shut, the door bottles and cans go through the shelves.**
  - Evidence: shelf fronts are at y -0.123. The door racks reach back to -0.090, and the bottles stand up to z 0.271, past the shelf at 0.211.
  - Change: start the shelves further back: `ys0, ys1 = yF + .045` to `yF + .090`. Then nothing meets in any of the 12 steps except the rubber seal on the case when shut.
- **MED: nothing holds the door.**
  - Evidence: once it opens the right way, its nearest part is 9.9 mm from the case.
  - Change: add a hinge at the top and the bottom on the turning line: plate and pin on the case, knuckle and arm on the door (loop `hinge_*` in the patch).
- **LOW: picture 03 is aimed at the old door place.**
  - Evidence: its box runs from x .14 to .25 and y -.65 to -.18.
  - Change: `box=((.10, -.57, .02), (.27, -.15, .56))`.

## Checked and fine

- Case 0.40 x 0.42 x 0.55: right for a small hotel fridge. Handle on the free side of the door, light and cooler at the back.
- Bottles and cans stand on their shelves and racks. The `door` node exists. No swatches.
- 0.43 MB and 12,444 triangles after the change.

Verdict: FIX THEN PASS
