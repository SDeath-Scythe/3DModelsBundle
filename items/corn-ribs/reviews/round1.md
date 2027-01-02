# Review round 1: corn-ribs
Looked at: all 7 pictures, scripts/build.py, item.json, sizes and contacts measured on the saved model, the eight cobs split and tested against each other, two extra views

## Problems
1. (high) The ribs grow into each other. In each row every rib goes through the next one near both ends, so the front of the pile reads as one solid wall of corn with odd slices of cob in it. Evidence: 02_closeup_corn, 04_front, 06_top_down; measured: all six neighbour pairs cross, and 64 of the 672 kernels have their middle inside another cob. The rows are 19.5 to 20 mm apart along x, but a rib is 16.5 mm thick and turns 81 degrees each way, so near the ends only 3 mm is left. Change: use a wider and shorter curl (RA .070 in place of .047, A .70 in place of 1.42, which keeps the length near 10 cm) and a spacing of 21.5 mm in both rows; then test that no cob meets another.
2. (low) The cheese is missing. The part is in the file but is empty, and the chilli has 29 bits in place of 55. Evidence: 'cheese' has no points; only 124 of the 260 places land on corn, and the cheese takes places 150 to 215. Change: raise the 260 to about 560, or give each topping its own set of places.

## Checked and fine
- Plate 26 cm, ribs about 1.5 cm thick, dip cup 5.7 cm: real sizes
- Ribs of the lower row stand on the plate; the upper row lies about 1 mm over the lower one, which does not show
- Dip fills the cup to just under the lip, and the cup stands free of the rim
- Grilled and yellow kernels read well
- Text in item.json and the line in pieces.py are correct; no moves

Verdict: FIX THEN PASS
