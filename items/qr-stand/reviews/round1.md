# Review round 1: qr-stand
Looked at: all 7 pictures, scripts/build.py, item.json, plus an extra low view of the foot. It has no moves

## Problems
1. (medium) The upright part floats. The front plate ends 3.6 mm and the back plate 2.6 mm above the foot, and nothing joins them. Evidence: measured on the saved model; the extra low view shows the open gap; build.py lines 9 to 12. Change: let both plates stand in the foot: start them at z -.0030 in place of .0030 and make them 6 mm higher (H + .006).
2. (medium) The code and the words hang in front of the card. They are stuck on the outside of the front plate, 4 mm away from the paper, and throw a shadow on it, so they look like loose letters and not like print. Evidence: 02_closeup_code, 05_side, 06_top_down; build.py lines 22 to 30 (y near -.0058, the card at -.0016). Change: put the print on the card, behind the plate: y -.00185 for the code, -.00205 to -.00165 for the corners and dots, and -.00165 for the words.
3. (medium) The acrylic is milky and dull, like frosted plastic or soap, though the text calls it clear. Evidence: 01, 03_closeup_foot, 07_back; build.py line 8 (alpha .16, nearly white). Change: alpha about .06 with a slightly darker colour such as #c9d6d6, and roughness .03.

## Checked and fine
- Size is real: card 8 x 12 cm, 14 cm high, leaning back 9 degrees
- Foot is flat on the table and the stand does not look as if it would fall
- The pattern reads at once as a QR code, with three correct corner squares
- The words "MENU" and "Point your camera here" are spelled correctly and can be read close up
- The line in restaurant/pieces.py is correct

Verdict: FIX THEN PASS
