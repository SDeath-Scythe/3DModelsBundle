# Review round 2: chip-pail

Looked at: all pictures in renders/ (newer than the build script), the closeups enlarged, scripts/build.py, item.json and the sizes of every part in the saved model; the handle at 11 positions from 0 to 130 degrees, tested for parts that cut into each other

## Earlier problems
1. Ears do not touch the pail: partly fixed. They lean with the wall, sit in it along the middle and have a rivet, but a black slit is left along both sides, see Problems.
2. Folded handle stops in the air: fixed. At 130 degrees the grip hangs 2.7 mm in front of the wall, and the handle and grip hit neither rim, rings nor paper on the way.
3. Grip like orange plastic: partly fixed, see Problems.

## Problems
1. (medium) The bottom inside the paper is a pure black disc, like a hole. Evidence: 06_top_down, the colour there is exactly 0, 0, 0. build.py lines 22 and 28: the two bottoms of the paper, A[0] and B[0], lie at the same height (7.0 mm) and face opposite ways, so they fight with each other. Change: raise the inner bottom by .5 mm, so the paper is as thick there as in its wall: add .0005 to the z of the first ring of B. Then look at 06_top_down again: the bottom must be cream.
2. (low) A black slit still runs down both sides of each ear. The ear is flat, the wall behind it is round, and the 1.2 mm rounded edge makes the gap wider. Evidence: 04_front on both sides, 03_closeup_ear, 03_handle_down; build.py line 14. Change: use R(.074) + .0005 in place of R(.074) + .0012, and bevel .0006 in place of .0012. The back of the ear then stays just inside the 1.2 mm wall and does not come through.
3. (low) The wooden grip has the right colour now, but no grain can be seen, so it still looks like smooth plastic. Evidence: 02_closeup_rim; build.py line 18 gives no uv size. Change: give the grip a finer grain that runs along it, for example uv=.10.

## Checked and fine
- Title and text describe what the pictures show.

Verdict of this look: FIX THEN PASS

## Second look, after the fixes
The bottom of the paper shows cream, the ears lie on the wall, and the grip has wood grain. Seen in the new final pictures.

Verdict: PASS
