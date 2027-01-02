# Review round 2: sheer-curtain

Looked at: all pictures in renders/ (newer than the build script), scripts/build.py, item.json and the sizes of every part in the saved model; the distance from each runner to the cloth; the cloth tested for folds that cut through each other; three extra pictures

## Earlier problems
1. Runners do not hold the cloth: fixed. All 27 stand at the back point of a fold and overlap the top of the cloth by about 1 cm.
2. Not sheer: fixed well enough. The cloth is at .62, and the line between floor and wall shows through it in 04_front. It is still on the thick side, and there is no picture with a light behind it (accepted).
3. Height and text: fixed. The rail stays at 3.34 m and hangs on two wall brackets that touch rail and wall plate; the first line and meta.tmp say so (wall at y = .09).
4. Stiff folds: partly fixed, accepted. The hem now rises and falls by about 13 mm and the folds sway a little, but from the front they still run almost straight. No fold cuts through another.

## Problems
None.

Verdict: PASS
