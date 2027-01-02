# Review round 2: pasta-dish

Looked at: all pictures in renders/ (newer than the build script), scripts/build.py, item.json, and crossings measured on the saved model

## Earlier problems
1. Parmesan looks like squares of white paper: fixed for the shape. 14 thin, bent shavings with an uneven edge, in a warmer yellow. But see Problems.

## Problems
1. (low) A shaving of parmesan comes up through a basil leaf, so the leaf looks as if it has a hole in it. Evidence: 02_closeup_nest, the front leaf; 06_top_down; measured: basil against parmesan crosses in 57 places. Change: keep the shavings out of the middle and let them lie round the basil: spread(14, .050, q, 4, r0=.034) in place of spread(14, .036, q, 4). Then test that basil and parmesan do not cross.
2. (low) The shavings are now almost the same colour as the noodles, so the shaved parmesan that the text names is hard to find. Evidence: 01_hero_three_quarter and 06_top_down; parmesan #efdca6, pasta #f0d9a0. The yellow asked for in round 1 was too close to the pasta. Change: a paler one, about #f8efcf, and keep the new shape.

Verdict of this look: FIX THEN PASS

## Second look, after the fixes
The shavings are paler and none of them meets the basil. Seen in the new final pictures.

Verdict: PASS
