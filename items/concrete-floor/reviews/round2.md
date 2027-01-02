# Review round 2: concrete-floor

Looked at: all pictures in renders/ (newer than the build script), scripts/build.py, item.json and the sizes of every part in the saved model; an extra test picture of nine sections together

## Earlier problems
1. Too regular cracks: fixed. There is one long crack per section, now every 4.2 m, and the second one is a short branch that dies out inside. In the test floor the cracks are so faint that the repeat does not disturb (accepted).
2. Smooth squiggle: fixed. The crack is made of short straight runs with sharp kinks, a changing width and thin side cracks (02_closeup_crack).
3. Crack too wide and blurred: fixed. The picture is 2048 pixels and the crack is a hairline.
4. No specks: fixed. Fine specks show in the darker parts of 02_closeup_crack.

## Problems
None.

Verdict: PASS
