# Review round 1: napkin-cutlery
Looked at: all 7 pictures, scripts/build.py, item.json, sizes measured on the saved model, plus a cut through the roll at x = 45 mm

## Problems
1. (medium) The loose end of the napkin stands away from the roll. A thin strip sticks out along the whole back, with about 6 mm of air under it, like card. The layers inside are as far apart, so the roll is mostly empty. Evidence: 06_top_down, 07_back, 02_closeup_knot, 05_side and the cut; build.py line 12, g grows from .30 to 1. Change: a tighter roll, g = (.62 + .38 * u). For the last third of a turn, keep g at the value it had one turn before plus .055, so the end lies on the cloth.
2. (medium) The knife goes through the cloth. It cuts the innermost layer over nearly all of its length inside the roll; the fork touches the cloth under the string. Evidence: the cut; measured x -73 to 69 mm, 128 crossing faces for the knife, 4 for the fork; build.py line 22. Change: with the wider inside from point 1, put the fork at y = -.002 and the knife at y = .002. Measure both again: there must be no crossing.
3. (low) The napkin has straight sides with sharp bends, as if folded from tin. Evidence: 02_closeup_knot, 06_top_down, at x = -30, 10 and 30 mm; build.py line 8, only 13 steps along the roll. Change: about 40 steps, closer together near the string, so that the waist is a smooth curve.
4. (low) The string is a fixed oval and stands up to 4 mm off the cloth on the near side. Evidence: 02_closeup_knot; build.py line 25. Change: let the string follow the outer line of the cloth at that place, plus its own radius.

## Checked and fine
- Fork 19.5 cm and knife 21.5 cm long: real table sizes
- The fork lies on the knife with no crossing
- The fork has four clear tines, and the knife reads as a knife
- Knot, bow and ends are joined
- Linen texture is fine and not stretched
- Text in item.json and restaurant/pieces.py is correct

Verdict: FIX THEN PASS
