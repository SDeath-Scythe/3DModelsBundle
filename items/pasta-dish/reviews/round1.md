# Review round 1: pasta-dish
Looked at: all 7 pictures, scripts/build.py, item.json, sizes and contacts measured on the saved model, plus one extra low view

## Problems
1. (low) The parmesan looks like squares cut from white paper: flat, straight-edged and all about the same size. The text calls it shaved. Evidence: 02_closeup_nest; build.py, scatter parmesan (flake, .0125). Change: make about 14 thin shavings of their own: long and narrow (18 by 8 mm, .6 mm thick), with a bent surface and an uneven edge, in a warmer yellow (#efdca6).

## Checked and fine
- Bowl 27 cm wide and 5.6 cm high, nest 13 cm, noodles 6 mm wide: real sizes
- Noodles lie on the sauce and do not go through the bowl
- Basil, parsley and pepper touch the pasta
- Sauce meets the wall of the bowl all round
- Text in item.json and the line in pieces.py are correct; no moves

Verdict: FIX THEN PASS
