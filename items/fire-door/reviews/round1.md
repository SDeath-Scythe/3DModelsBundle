# Review round 1: fire-door

Looked at: all 7 pictures of the fast draft; `scripts/build.py`; `item.json`; `fire-door.glb` measured on its own (parts that touch nothing, faces closer than 0.7 mm, sizes). No photo was available, so it is judged against ordinary real ones. The changes below were built and measured on a copy outside the repo. The door was also turned from 0 to 80 degrees in steps of 5. Metres, front is -y.

## Problems

- **MEDIUM: the closer has no arm.**
  - Evidence: the script's comment says the arm folds up to the frame, but there is only a box (`closer_box`, pictures 03 and 07). At 1 m it reads as a blank block.
  - Change: put these four lines before `prism("threshold"`. The arm moves with the leaf; the rail stays on the frame.
    ```
    cyl("closer_spindle", .0110, .034, L(.250, LT + .022, LH - .0325), root, steel, 24, bev=.0015, parent=pv)
    prism("closer_arm", [(.241, LT + .013), (.549, LT + .027), (.549, LT + .045), (.241, LT + .031)], LH - .012, LH - .006, root, steel, plane="xy", bevel=.0015, loc=L(0, 0, 0), parent=pv)
    cyl("closer_pin", .0060, .019, L(.540, LT + .036, LH - .007), root, steel, 20, parent=pv)
    box("closer_rail", (.420, .022, .024), (HX + X0 + .420, YB + .0230, OH + .0230), root, steel, bevel=.003)
    ```
    Tried: nothing hits the frame from 0 to 80 degrees. When the door is open the arm stays along the leaf and leaves the rail, which is acceptable for one pivot.
- **LOW: the seal runs up both sides but not along the top.**
  - Change: before `box("frame_stop_head"`, add `box("frame_seal_head", (OW - .022, .003, .007), (0, YL - .0012, OH - .0070), root, seal, bevel=0)`.

## Checked and fine

- The leaf swings free of the frame from 0 to 80 degrees, away from the push side. Only the hinge barrels sit half in the jamb, turning on the pivot line, as they should.
- Leaf 0.900 x 2.050, bar 1.0 up, lever 1.02 up and pointing to the hinges. Same frame size as the room door, so it fits the wall opening (0.970 wide in 0.976).
- All parts are joined. The only faces in one plane are under the threshold, on the floor, and a 0.3 cm2 spot in the lever's neck. Both swatch materials exist. The text matches.

Verdict: FIX THEN PASS
