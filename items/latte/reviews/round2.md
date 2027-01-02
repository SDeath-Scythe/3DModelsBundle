# Review round 2: latte

Looked at: all pictures in renders/ (newer than the build script), scripts/build.py, item.json, and the gaps between spoon, saucer and cup measured on the saved model

## Earlier problems
1. The saucer goes through the spoon: fixed. Spoon, saucer and cup do not cross, and the bowl of the spoon is inside the saucer. But see Problems.
2. The leaf looks printed: fixed. Wide curved bands, close together, with a heart at the top and soft edges; it reads as poured milk.

## Problems
1. (low) The spoon floats over the saucer. Its handle passes 3.3 mm over the rim and its bowl hangs .8 mm over the saucer, so it touches nothing. Evidence: 05_side and 04_front (the handle stands free of the rim); measured. Change: lower the spoon and tip the handle down: Matrix.Translation((.0520, -.067, .0166)) in place of z .0200, and Matrix.Rotation(-.030, 4, "Y") in place of .0. Tested: the gaps are then .2 mm at the bowl and .35 mm at the rim, and nothing crosses.

Verdict of this look: FIX THEN PASS

## Second look, after the fixes
The spoon lies on the saucer and crosses nothing. Seen in the new final pictures.

Verdict: PASS
