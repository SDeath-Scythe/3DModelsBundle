# Review round 2: stacked-fountain

Looked at: all pictures in renders/, scripts/build.py, item.json, the line in restaurant/pieces.py; every stream of the saved model tested against the slabs, the pebbles measured

## Earlier problems
1. Water like strips of plastic film: partly fixed, see Problems. There are now eleven narrow streams that follow the stones, with small foam where they land.
2. Stones like brown wood or cake: fixed enough. They are now a grey sand colour and read as stone.
3. Pebbles melted together, floor bare: fixed enough. They are flat stones now, and the white floor under the water does not stand out. They would gain from the change to stones() named in the review of lit-tree.

## Problems
1. (medium) The streams are broken into pieces because they go inside the stones. On the second slab from the top only separate square patches show, and on the big slabs a stream stops and starts again lower. Evidence: 02_closeup_water, 04_front; measured: 5 to 18 % of each stream lies inside a slab, and every stream cuts 3 to 8 slabs. The reason: the stream takes its distance from the formula of the slab at five heights, but the slab's real surface is flat between its 64 points and 7 rings. Change: read the distance from the slab mesh itself (a ray from outside towards the middle with BVHTree, for each of the five points across), go down in steps of about 8 mm, and lay the water 4 mm outside the hit.
2. (low) The water still looks like pale adhesive tape: even bands of the same grey-blue with straight sharp sides, and the free-falling parts at the left almost disappear. No ripple shows. Evidence: 02_closeup_water, 04_front, 05_side. Change: make each stream from 2 or 3 threads of 6 to 14 mm that part and meet again, each slightly round in the middle (the middle point 2 to 3 mm further out than the sides), and put a few foam drops on each edge where the water lands on a slab, as already done in the basin.

Verdict of this look: FIX THEN PASS

## Second look, after the fixes
The water now runs in thin threads that were laid on the stone surface itself, and it lands with small drops. The pebbles lie side by side. Seen in the new final pictures.

Verdict: PASS
