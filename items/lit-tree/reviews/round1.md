# Review round 1: lit-tree
Looked at: all 7 pictures, scripts/build.py, item.json, lights and wire measured, plus an extra view of the trunk

## Problems
1. (medium) The lights on the trunk stand in one straight row on one side. From the front they look like a dotted line, from the right and the back the trunk has none. Evidence: 01_hero, 04_front against 05_side, 07_back; all 8 trunk lights measured lie between -120 and -160 degrees; build.py string(): .9 rad per step and a light every 7 steps is one full turn. The same happens on every branch. Change: put a light at every 5th step (range(2, m_, 5)) or make the turn .9 * 1.17 per step, so that they go round.
2. (medium) The light wire on the trunk is inside the wood, so the lights sit on bare bark with no string. Evidence: 03_closeup_bed; extra view (only short dark dashes show); all 156 wire edges measured on the trunk have their middle inside the wood. The steps are too long for the thick trunk and the radius in line 37 is 4 to 5 mm too small. Change: for the trunk use the trunk's own radii (the same list as in bm_tube, from index 3) and 3 times as many steps with a third of the turn, and lift the wire 3.5 mm off the bark.
3. (medium) The leaves do not droop. They are very wide diamonds (three quarters as wide as long) that lie like flat plates in layers, so the crown looks like cut paper. Evidence: 02_closeup_leaves, 04_front; LONG with half width .36, and the leaf direction in line 18 (z from -1.1 to .25). Change: narrow the leaf to about half width .20 with one or two more outline points, and point it down more (z from -1.8 to -.4, bend .30); add about a quarter more leaves to keep the crown full.
4. (low) The pebbles look like popcorn: small balls melted together in clumps, with bare earth between them. Evidence: 03_closeup_bed. Change: place about 900 flat stones with a smallest distance of about 28 mm between their middles (throw a place away when it is too close), then a second thin layer over the gaps. This also makes the file smaller (the pebbles are 27,000 of 88,000 triangles).

## Checked and fine
- 3.53 m high with a crown 2.3 m wide: a real size for a young tree, and it stays under the roof
- The trunk is slim (11 cm below, 8 cm above) with a small flare at the foot, and stands in the earth
- Branches start inside the trunk; leaves start on their twigs
- The bed is 1.14 m across and the steel ring closes it; it is flat on the floor
- No moves. Text in item.json and the line in restaurant/pieces.py are correct

Verdict: FIX THEN PASS
