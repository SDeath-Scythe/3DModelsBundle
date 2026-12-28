# Review round 1: room-door

Looked at: Pictures 01, 02, 03, 07; GLB measured; leaf swung in steps.

## Problems

- **MEDIUM: the model is an older build.** Built at 12:51, the shared wood texture and kit changed after that. The wood inside this GLB differs from the one in bathroom-door (average colour 170/93/39 against 160/96/51), so the two doors do not match side by side, and flat faces still have bent shading (up to 14.7 degrees off flat on `leaf_panel`; bathroom-door large leaf faces are 2.6 or less). Change: run the build again with the current kit and textures, no code change.
- **LOW: hinge line is not on the hinge pins.** The pivot is at y -.0487 but the pins are 6.5 mm in front of it, so the pins circle the pivot and travel sideways 6 mm into the jamb when the door opens. The leaf also hits the jamb at 96 degrees. Change: `HY = YF + .012 - .0065`, move every leaf part by +.0065 in y (in `L()`), and set the hinge `loc` y to 0. Tested: the leaf is then free to about 130 degrees.
- **LOW: only the latch plate exists, no latch bolt.** Seen only with the door open. Change: a small steel bolt about .012 x .018 x .020 standing out of the plate no more than the 3 mm gap, or drop the word bolt from the comment.

## Checked and fine

Frame .970 x 2.0912 in the .976 x 2.094 opening: 3 mm play each side and on top. Trim reaches .529 from the middle, 41 mm past the opening edge, and 41 mm above it. Trims sit 1 mm off each wall face when the frame is centred in the wall (y = .06). Leaf swings from 0 to 95 degrees without touching frame or trim (only the soft seals touch when closed). Handle, reader, thumb turn and peephole sizes and heights are right.

## Verdict

**FIX THEN PASS**
