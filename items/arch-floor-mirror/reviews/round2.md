# Review round 2: arch-floor-mirror

Looked at: all pictures in renders/ (newer than the build script), scripts/build.py, item.json and the sizes of every part in the saved model

## Earlier problems
1. Mirror floats above the floor: fixed. The lowest point of the frame is now 0.6 mm above the floor at the back edge of the foot. The front edge is about 4 mm higher, as it must be when a flat foot leans. The top still touches the wall (y = 0).

## Problems
None.

Verdict: PASS
