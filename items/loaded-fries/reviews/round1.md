# Review round 1: loaded-fries
Looked at: all 7 pictures, scripts/build.py, item.json, sizes and contacts measured on the saved model, plus one extra view into the bowl

## Problems
1. (medium) The fries seem to swim in soup. Under them is one smooth brown-orange surface that shows all round the edge and between the fries. Evidence: 02_closeup_top, 06_top_down, extra view from the right; build.py, fries_below (one colour, 21 mm under the dome, out to radius .080). Change: add a ring of about 25 more fries low against the wall (radius .055 to .075, z .030 to .045) so that the surface is hidden, lower it by about 10 mm and make it much darker (#5d3d14, roughness .95).
2. (low) The text says that the sauce and the bowl "come straight from the pictures". Someone who opens the viewer does not know which pictures. Evidence: item.json, text. Change: for example "Fries under orange sauce, white sauce, herbs and crisp onions."

## Checked and fine
- Bowl 17.6 cm wide and 6.4 cm high, fries 8 mm thick and 5 to 8 cm long: real sizes
- No fry goes through the wall of the bowl
- Sauces follow the fries and run down between them
- Herbs and onions lie on top; three herbs and one onion fell into the foot of the bowl, where nobody sees them
- pieces.py line is correct; no moves

Verdict: FIX THEN PASS
