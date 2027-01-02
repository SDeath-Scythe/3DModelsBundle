# Review round 1: order-counter
Looked at: all 7 pictures, scripts/build.py, item.json, plus an extra low view of the front corner. It has no moves

## Problems
1. (medium) The dark foot strip and the oak side panels fill the same place. The strip is as wide as the whole section and both reach x = .600, so at the bottom front corner two colours lie exactly on top of each other. The picture shows a dark square cut into the oak, and in the viewer it will flicker. Evidence: 05_side and the extra low view; build.py lines 13 and 14 (foot, side); the strip cuts 22 mm into both panels. Change: end the strip at the front edge of the panels: box("foot", (W, .0225, .080), (0, y0 + .0588, .040), ...), so it runs from y0 + .0475 to y0 + .0700 and the panels start just behind it.

## Checked and fine
- Sizes are real: 1.20 m wide, 1.05 m high, top 72 cm deep and 4 cm thick
- 24 ribs of 5 cm; the same step as on the corner piece
- Ribs, top, side panels, shelves and the staff-side foot board touch
- The top hangs over the ribs in front and over the shelves at the back
- Grain runs upright on the sides and along the shelves
- Text in item.json and the line in restaurant/pieces.py are correct

Verdict: FIX THEN PASS
