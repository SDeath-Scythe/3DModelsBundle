# Review round 1: shop-row

Looked at: three rough pictures, `scripts/build.py`, the exported size, and the piece on the live page. Sizes in metres.

## Good

- 14.4 x 9 with 3.9 high shops: right. Awnings and signs make the street. Shop names are only words, no brands.

## Must fix

- The outer ends of CAFE and MARKET flicker (red scratches on the live page, a black square in 02_closeup_shops). The signs and the wall pillars have the same front at y -.10 and overlap by .22 at the ends and .05 between shops. Change: signs .14 deep, centre y -.07, white strip .18 deep, centre -.09, words at y -.144.
- The shop windows are blank pale panels, and this is what you see from the hotel door. Change: clear glass (alpha about .35), a dark back wall 1.0 behind it, and in each shop one joined shape per colour: cafe tables and a counter, pharmacy shelves with white and green boxes, bakery shelves with loaves, market crates with fruit. About 1,500 triangles in all.

## Nice to have

- The sides are bare up to the first floor. Carry the sand lower wall and the white band round the corner, and add an air conditioner and a drain pipe.
- A green cross on a bracket for the pharmacy, two tables outside the cafe.
- The box on the roof has no door.

Verdict: FIX THEN PASS
