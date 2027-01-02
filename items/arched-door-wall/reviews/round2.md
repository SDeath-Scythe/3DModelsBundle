# Review round 2: arched-door-wall

Looked at: all pictures in renders/ (newer than the build script), scripts/build.py, item.json and the sizes of every part in the saved model; both leaves turned to 0, 2, 5, 15, 30, 45, 60 and 80 degrees and tested for parts that cut into each other; an extra picture at 80 degrees

## Earlier problems
1. Leaves cut through the posts: fixed. The turns are now -80 and +80, so both leaves open to the front. At all eight angles, 45 and 80 included, no part of a leaf, glass or handle touches a post, the cross bar, the surround or the other leaf.
2. Floating hinge pins: fixed. The pins are at the turning point (x = 0.6995, y = .0445), grip the corner of the post and stand right at the edge of the leaf, with no gap to see in 02_closeup_handles and 03_closeup_arch.

## Problems
None.

Verdict: PASS
