# Review round 1: chocolate-fondant
Looked at: all 7 pictures, scripts/build.py, item.json, sizes and contacts measured on the saved model, plus one extra view from behind

## Problems
1. (medium) The melted chocolate looks like a splat of hard plastic. The pool has sharp points like claws, and the run ends in a wide flap with a clear edge that lies on top of the pool instead of flowing into it. Evidence: 03_closeup_melt, 06_top_down; extra view from the right; build.py, puddle (melted, wob .35) and sweep (melted_run, 2.7 times wider at the end). Change: lower wob to about .12 so the edge is smooth and round, make the pool a little longer towards the front, and let the last two points of the run sink below the top of the pool (z from Z + .0012 to Z - .002) with a smaller widening (1.5 in place of 2.7).

## Checked and fine
- Cake 7.7 cm wide and 3.4 cm high, plate 25 cm, scoop 3.7 cm: real sizes
- Cake stands on the plate, ice cream sits on the cake
- Shard stands in the cake and leans on the scoop (goes 2 mm into the ice cream, as it would)
- Cake crust is rough and matt, chocolate glossy: good difference
- Text in item.json and the line in pieces.py are correct; no moves

Verdict: FIX THEN PASS
