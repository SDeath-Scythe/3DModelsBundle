# Review round 2: turkish-eggs

Looked at: all pictures in renders/ (newer than the build script), scripts/build.py, item.json, sizes and crossings measured on the saved model, and the height of the yolk traced along its run

## Earlier problems
1. Bread goes through the bowl: fixed. No point of either slice meets the bowl.
2. The two slices go through each other: fixed. They have the same turn, stand one in front of the other and do not touch.
3. The chilli butter does not read as butter: fixed enough, accepted. Four larger pools and seven round drops, thin and a little see-through. Two of the pools still have a corner, but they read as a spiced butter.
4. The cut yolk looks like a mushroom: partly fixed, see Problems. There is now a slit with yolk in it and a flat run that gets wider.

## Problems
1. (medium) The run of yolk is broken. Near the foot of the egg a white strip of egg goes right across it, so it looks like a strip of orange tape with a separate lump of yolk below. Evidence: 02_closeup_egg and 03_closeup_butter; measured: between 25 and 26 mm from the middle of the slit the run falls from z .0391 to .0341, almost straight down, and the side of the egg bulges out through it there. Change: do not let the run fall faster than about 1.5 mm per mm. In zy, for a distance l along D_ above .023, use the higher of the present height and .0427 - 1.45 * (l - .023), and let the run go on to l = .032 in place of .030, so that it ends in the pool. Then look at 02_closeup_egg: no white may show between the slit and the pool.

Verdict of this look: FIX THEN PASS

## Second look, after the fixes
The yolk runs from the cut to the pool without a break. Seen in the new final pictures.

Verdict: PASS
