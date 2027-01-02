# Review round 2: limewash-wall

Looked at: all pictures in renders/ (newer than the build script), scripts/build.py, item.json and the sizes of every part in the saved model; the wall picture on its own; an extra test picture of four sections side by side

## Earlier problems
1. Dark patch that comes back: fixed. In the test row the patches are only faint shadows. Measured over large squares, the picture now stays between 175 and 187 of 255. The repeat can still be found if you look for it, which is normal for a picture of 2.4 m (accepted).
2. Brush marks like creases in cloth: fixed. 02_closeup_limewash and 03_closeup_foot show soft strokes with no light and dark edge.

## Problems
None.

Verdict: PASS
