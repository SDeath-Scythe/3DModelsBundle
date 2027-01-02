# Review round 1: stacked-fountain
Looked at: all 7 pictures, scripts/build.py, item.json, the water tested against the stones, plus an extra view from the right

## Problems
1. (high) The water looks like strips of clear plastic film, not like water. The sheets have straight sharp edges, hang in the air as flat panels with square corners beside the stones, and some are pinched to a point and get wide again like a bow tie. They have no ripples and no white where they land. Evidence: 01_hero, 02_closeup_water, 04_front, 05_side; extra view; build.py fall(), lines 22 to 34. Change: (a) replace the 3 wide sheets by 9 to 12 narrow streams, 2 to 5 cm wide at the top, each with its own slow sideways wave for both edges together, and never narrower than 1.2 cm; (b) keep the water on the stone: inside a slab's height follow the slab 3 to 4 mm off its face, and fall free only between an edge and the next stone that sticks out further; (c) give it a ripple normal picture that runs downwards and lower the alpha to about .10 at the sides; (d) put a small ring of white foam or ripples (alpha .4) on the basin water under each stream.
2. (low) The stones look like brown wood or cake: a warm caramel, much stronger than the grey-beige in the swatch (#b8a894). Evidence: 02_closeup_water, 04_front; concrete.jpg multiplies the colour and darkens it. Change: use greyer and lighter colours, for example #d2cabd and #a8a29a, and check them in the picture.
3. (low) The pebbles in the basin are balls melted together in clumps, with the white floor bare between them. Evidence: 03_closeup_basin. Change: a smallest distance between the stones, flatter shapes and about a third more of the floor covered; the same fix as for the tree bed.

## Checked and fine
- 1.05 m high and 1.20 m across: right for a courtyard
- Eleven slabs as the text says, each resting on the one below, with broken edges and different thickness
- The water does not cut through any slab, and lands inside the basin
- The basin is closed, the water stands 3.5 cm under its edge
- No moves. Text in item.json and the line in restaurant/pieces.py are correct

Verdict: FIX THEN PASS
