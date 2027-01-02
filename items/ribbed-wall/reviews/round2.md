# Review round 2: ribbed-wall

Looked at: all pictures in renders/ (newer than the build script), scripts/build.py, item.json and the sizes of every part in the saved model; an extra test picture of the joint between two sections

## Earlier problems
1. Missing groove at the joint: fixed. Both edge points now use the full depth, and the test picture shows the same groove and the same board width across the joint.
2. Step above 2.7 m: fixed. The plain wall is on y=0 and the boards, skirting and top strip stand 22 to 30 mm in front of it. meta.tmp says so too.

## Problems
None.

Verdict: PASS
