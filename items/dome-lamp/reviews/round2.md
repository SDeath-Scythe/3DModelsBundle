# Review round 2: dome-lamp

Looked at: all pictures in renders/ (newer than the build script), scripts/build.py, item.json and the sizes of every part in the saved model; two extra pictures, from the side and from below

## Earlier problems
1. "Light" buttons for a missing material: fixed, the swatch is gone.
2. Dome made of straight pieces: fixed. 28 steps, and the outline is smooth in 02_closeup_top.
3. Bulb with corners: fixed.
4. Long black tube: fixed. The holder is now short (about 7 cm to see) and the bulb sits right on it.
5. "A little lower": fixed. The text says that the rim dips on one side.

## Problems
1. (low) The bumps do not run on round the dome. Seen from the side, the face is lumpy while the front is smooth, and a faint upright line shows where the two meet. Evidence: 05_side, and the extra side picture; build.py puts paint_n.jpg on from separate sides at strength .25. Change: lower nstr to about .08, which also fits "smooth" in the text. This can wait for the next time the lamp is built.

Verdict: PASS
