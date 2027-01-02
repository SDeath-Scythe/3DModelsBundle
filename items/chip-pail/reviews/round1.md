# Review round 1: chip-pail
Looked at: all 7 pictures, scripts/build.py, item.json, sizes measured on the saved model, the move tested from 0 to 140 degrees, plus an extra view of the ear

## Problems
1. (medium) The two ears do not touch the pail. They stand upright while the wall slopes, so there is half a millimetre of air at the top and about 2 mm at the bottom, with a black slit beside each ear. Nothing holds them on: the line for the rivets is switched off. Evidence: 03_closeup_ear, 01_hero, extra view; build.py line 13 (`if False`), measured gap .47 mm at the closest point. Change: lean each ear with the wall (6.5 degrees about y, top outwards) and put its middle at x = s * (R(.074) + .0012), so its back sits in the wall. Add one rivet head 5 mm wide and 1.5 mm high on the lower half of each ear, and delete the switched-off code.
2. (low) The folded handle stops in the air. At 78 degrees the wire sticks out almost level, with the grip 8 mm in front of the pail and nothing under it. A free wire handle falls until it lies against the pail. Evidence: 03_handle_down; item.json, turn 78. Change: turn 130 in place of 78. The grip is then 2.7 mm from the wall. At 135 it goes into the wall, so do not go further.
3. (low) The wooden grip looks like orange plastic. Evidence: 01_hero, 02_closeup_rim; build.py line 16, oak("#c79f6c") puts a brown tint over a texture that is brown already. Change: use a light tint such as oak("#f0e4ca"), as on the serving board, with the grain along the grip.

## Checked and fine
- 9.9 cm wide and 8.9 cm high without the handle: right for one portion of chips
- The handle and grip pass the rim and the paper with no contact at any step up to 130 degrees
- The paper stays inside the pail, .8 mm from the wall, and stands 2 cm above the rim
- Rolled rim and pressed rings are clean
- Text in item.json and restaurant/pieces.py is correct

Verdict: FIX THEN PASS
