# Review round 1: wall-grille

Looked at: 00_all_views, 01, 02 and 03 at full size, scripts/build.py, item.json, and the sizes of every part in the finished file

## Problems
1. (medium) The sloping strips are too deep for the frame. They stick out 2 mm in front of it, and at the back they go through the dark back sheet and 3 mm into the wall. Evidence: 05_side in 00_all_views shows their edges on both sides of the frame, and 07_back shows three white lines through the dark sheet; strips run from y = -.0220 to +.0030, the frame from -.0200 to -.0004. Change: make the frame 27 mm deep (D = .027) and move the middle of the strips from -.0095 to -.0140, so they run from -.0265 to -.0015. Make the two ribs reach the strips again, and change "2 cm" to "2.7 cm" in meta.tmp.

## Checked and fine
- 1.20 m long and 15 cm high, normal for this kind of grille
- The strips slope down to the front, so the air goes down into the room
- Strip ends go into the frame, with no gap (02)
- Dark sheet closes the back, seen from below (03)
- Grilles in a row meet with a 1 mm gap
- Name, text and swatch are right

Verdict: FIX THEN PASS
