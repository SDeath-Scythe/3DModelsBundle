# Review round 1: duct-outlet
Looked at: all 7 pictures, scripts/build.py, item.json, measured sizes, plus an extra view with the big duct placed behind it

## Problems
1. (high) The branch cannot join the round duct. Its collar is a flat disc, 41 cm across, but the duct it joins is a cylinder, 50 cm across. With the disc touching the duct, its top and bottom edges stand about 10 cm away from it, and the branch itself leaves an open gap of about 3.5 cm above and below. Pushing it in further only makes the flat disc cut through the duct. Evidence: 03_closeup_join, build.py lines 9 and 12, extra view with both parts. Change: take the big duct's middle line as x = 1.091 (.841 + .25), running along y at z = C. Lengthen the branch to x = .93, so its end is hidden inside the duct. Replace the flat collar with a narrow saddle ring that follows the duct: for each angle t and radius q from R + .0004 to R + .030, put the point at y = q cos t, z = C + q sin t, x = 1.091 - sqrt(.252^2 - (q sin t)^2), and make it about 4 mm thick.
2. (low) The rod ends on a small loose-looking button on top of the bend, with nothing that holds the duct, while the big duct has straps. Evidence: 03_closeup_join, 04_front. Change: put the same steel strap round the branch at x = .30, with the same tab and bolt as on the big duct.

## Checked and fine
- Four rings, middle cone and cross bars are all held; none floats
- The mouth flares evenly and the rings stay inside it
- The bend is round and smooth, with no pinching
- 31 cm branch and 46 cm mouth are right beside a 50 cm duct
- Same height below the ceiling as the big duct (45 cm)
- Text in item.json is correct

Verdict: FIX THEN PASS
