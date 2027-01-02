# Review round 1: open-shelf
Looked at: all 7 pictures, scripts/build.py, item.json, and the slide move tested at 5 steps

## Problems
1. (medium) One of the pictures is from an older version. 03_from_below.jpg was not made by this build, shows a large grey disc behind the shelf, and is also in the 00 sheet. Evidence: renders/ (07:57, all others 08:03 or later); build.py has no such view. Change: delete 03_from_below.jpg and make the 00 sheet again.
2. (medium) The board does not look like one piece of wood, though the text says "One board". Two thin lines run across the end, and the front edge has patches where the grain jumps, at 40 cm left and right of the middle. Its edges are also razor-sharp. Evidence: 01, 02_closeup_end, 04_front, 05_side; build.py lines 10 to 13 (seven blocks with no rounding). Change: make one box (W, D - .0062, T) with bevel .002, and cut the two pin holes into it from the back with facade.cut(board, two squares of 15 mm, -.190, .010).
3. (low) Nothing shows how the board comes off, though that is the one move. Evidence: renders/. Change: add a picture with the board slid 20 cm forward, with the plate and pins in view.

## Checked and fine
- Size is real: 1.20 m wide, 25 cm deep, 4 cm thick
- The board slides 20 cm off and touches neither plate nor pins on the way
- The plate lies flat on the wall and the pins are fixed to it
- Plate and pins cannot be seen from the front
- The line in restaurant/pieces.py is correct

Verdict: FIX THEN PASS
