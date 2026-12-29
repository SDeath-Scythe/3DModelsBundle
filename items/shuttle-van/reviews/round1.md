FIX

Overall: proportions, windows, seams, wheels and the sliding door are convincing. Size 5.34 x 2.35 (over mirrors) x 2.52 m (over aerial) is right for a high roof minibus. 1 driver and 13 other seats counted, as the text says. The door was moved in 8 steps (out 9 cm, back 1.05 m): it hits nothing, clears the rear tyre and stays over its rail.

## Must
1. Floor goes through all four wheels. `floor` is 1.74 wide (x to 0.87) at z 0.421 to 0.440 over the whole length, so it cuts through the arch liners, rims, spokes and tyres (tyres start at x 0.725). It shows as a dark bar behind the spokes and as a grey stub between tyre and arch.
   Fix: main floor 1.18 wide (x +-0.59) for the full length, plus side strips x 0.59 to 0.87 only where there is no wheel housing: y -1.27 to 0.99 and y 1.85 to 2.45. Nothing may lie beyond x 0.60 for y -2.12 to -1.28 and 1.00 to 1.84.
2. Steering wheel leans the wrong way. `steering_wheel` has rotation x +52 degrees: the edge next to the driver is the high one (y -1.61, z 1.29), the edge next to the windscreen is the low one (y -1.86, z 0.96), and the column runs back towards the driver's knees (ends at y -1.54, z 0.96) in open air.
   Fix: rotation x -52 degrees. The column then ends at about y -1.92, z 0.98, inside the dashboard.
3. Wiper 2 runs off the windscreen. Its tip is at x 0.851, the glass there ends at x 0.79, so it crosses the seal and hovers over the white pillar. Clear in the front close-up.
   Fix: start the two wipers at x -0.62 and 0.10 in place of -0.42 and 0.30 (tips at -0.07 and 0.65), and put the pivots at the same x.

## Should
1. Black stubs at the bottom of the wheel arches. The `arch_liner_*` parts reach x 0.915 down to z 0.315, but the body tucks in to x 0.898 there, so they poke out 17 mm. Seen in the wheel close-up at the rear lower corner of the arch.
   Fix: cut the liners off at z 0.36 (body is 0.928 wide there) in place of 0.315.
2. Cab door line around the front arch is a visible chain of straight pieces (12 degree steps).
   Fix: `range(12, 170, 3)` for `arch`; round the corner at (-2.00, 1.12) with a 0.05 radius.
3. Mirror arms come out through the glass of the cab windows (`mirror_*_arm` crosses `window_*_cab` at z 1.215; the glass starts at 1.18).
   Fix: put the first arm point on the door skin at z 1.135 (local z -0.065 in place of +0.015, local x -0.005) with a small black foot, about 0.03 x 0.09 x 0.05.
4. Headlamps and fog lamps read as flat stickers: one smooth pale area with nothing inside.
   Fix: in each headlamp add two round lamps following the skin: centres x 0.745, z 0.865 and x 0.850, z 0.873, black rings of radius 0.052 and 0.045, silver discs of radius 0.044 and 0.037 on top, each layer 1.5 mm further out. In each fog lamp add one silver disc of radius 0.035 with a black ring.
5. Rear plate is white on white and almost vanishes.
   Fix: a black holder behind it, 0.37 x 0.005 x 0.135 at z 0.800, with the plate on top of it.
6. All 14 headrests float: 5 mm gap over the seat back and no posts.
   Fix: two steel posts per seat, radius 0.006, at x +-0.06 from local z 0.56 to 0.67, headrest centre at z 0.710.
7. Last row is too tight: row pitches are 0.80, 0.74 and 0.66 m, which leaves about 0.12 m between the back of row 3 and the cushion of row 4.
   Fix: rows at y -0.20, 0.57, 1.33, 2.09 (0.77, 0.76, 0.76).
8. The repo's check prints FAIL: 14 pairs with faces in one plane (headlamp and frame, grille and bars, lamps and indicators, fog lamps, stripes and body). The shared faces are the hidden backs at offset -0.012 (stripes -0.002), no flicker was seen.
   Fix: give each layer its own back offset, for example frame -0.010, lamp -0.012, indicator and reverse -0.014, bars -0.014.

## Could
1. "AIRPORT SHUTTLE" is thin and hard to read from the hero view: height 0.15 in place of 0.12, or a bolder face.
2. Wipers are bare rods: add a flat blade 0.45 x 0.012 x 0.015 at the glass.
3. Driver and front guest cushions cut 6.5 cm into the front wheel housings: seat x +-0.36 in place of +-0.43 (move the steering wheel too).
4. No instruments on the dashboard: a small dark panel behind the wheel and a centre panel would do.
5. No bracket between the open door and its rail: a black block 0.06 x 0.10 x 0.03 at the rear edge of the door at z 1.045.
6. The speckle in the side windows of the current pictures comes from few samples, not from the mesh. Check it is gone in the final pictures.
7. The many open edges in the cut skins could not be seen from any angle tried.
