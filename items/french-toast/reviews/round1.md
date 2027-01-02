# Review round 1: french-toast
Looked at: all 7 pictures, scripts/build.py, item.json, sizes and contacts measured on the saved model, plus one extra low view of the berries

## Problems
1. (low) The mint floats. Its leaves lie flat in the air above the gap between two raspberries and touch neither. Evidence: 2.0 mm of air at the closest point, measured; extra low view; build.py, the mint line (base at Z + .016, between the berries at x .022 and .043). Change: put the base on one berry, at (.043, -.046, Z + .0140), so the stem end sits in the top of that berry, and let the three leaves rise a little (.5 in place of .35).

## Checked and fine
- Plate 26 cm, toast 11 by 4.6 by 4.3 cm, scoop 4.5 cm, berries 1.5 to 2 cm: real sizes
- Toast, berries, cream and nuts all stand on the plate; the scoop sits in the cream
- Berries do not go into each other or into the toast
- Crumb texture is even and not stretched
- Text in item.json and the line in pieces.py are correct; no moves

Verdict: FIX THEN PASS
