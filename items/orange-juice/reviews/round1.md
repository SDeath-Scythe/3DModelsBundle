# Review round 1: orange-juice
Looked at: all 7 pictures, scripts/build.py, item.json, sizes and contacts measured on the saved model, the straw move tested at five steps, plus one extra view of the foot

## Problems
1. (medium) The lower third of the juice has another colour: a brighter orange band with a soft edge at about 45 mm. There the juice comes out through the inside of the glass, so it is no longer seen through it. Evidence: 01, 04_front, 07_back, extra view of the foot; the juice is up to .16 mm wider than the inside of the glass below z .044; _shared/dishes.py, juice() and glass() use a different slope. Change: in juice() use the slope of the inside wall: R(q) = r0 - t - .0004 + (r1 - r0) * (q - floor - .004) / (h - floor - .005). Every drink made with these two helpers needs it.
2. (low) The juice looks as if it floats. The thick foot of the glass is nearly invisible, so there is an empty gap with a shadow under the juice. Evidence: 04_front, 05_side. Change: make the foot thinner (floor .006 in place of .010) and give the solid foot the glass_edge look, so that it reads as glass.
3. (low) "Lift the straw" does not lift it out. At the end of the move 36 mm of the straw is still in the juice, and it also slides sideways. Evidence: item.json, text and slide; lowest point at z .088, juice at .124. Change: slide along the straw itself: [0.0313, 0.140, 0.0075] brings its end just over the rim.
4. (low) The slice has no cut. The rim of the glass goes through solid orange, and a grey smear of it shows in the flesh. Evidence: 03_closeup_juice. Change: cut a slot 3 mm wide from the bottom edge up to the rim.

## Checked and fine
- Glass 6.8 cm wide and 14.8 cm high, straw 7 mm thick and 19 cm long: real sizes
- Straw does not touch the glass or the slice at any step of the move
- Stripes lie on the straw and move with it
- Segments of the orange read well
- pieces.py line is correct

Verdict: FIX THEN PASS
