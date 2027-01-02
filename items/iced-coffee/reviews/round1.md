# Review round 1: iced-coffee
Looked at: all 7 pictures, scripts/build.py, item.json, sizes and contacts measured on the saved model, the straw move tested at five steps, plus one extra view with the straw up

## Problems
1. (medium) The straw goes through an ice cube. It cuts into ice_2 when it stands still, and deeper on the way up. Evidence: 02_closeup_ice, 06_top_down; straw against ice_2 crossing at all five steps, worst at half way; extra view with the straw up. Change: stand the straw from (-.019, .012, .0150) to (0, .025, .2000), where it passes left of ice_2 and behind ice_1, and slide it along itself: [0.0144, 0.140, -0.0098] in item.json.
2. (low) "The straw lifts out", but at the end of the move 28 mm of it is still in the coffee. Evidence: item.json; lowest point at z .0895, coffee at .117. Change: the longer slide in problem 1 fixes this too.
3. (low) The ice looks like white sugar lumps or marshmallow, not ice. Evidence: 06_top_down, 02_closeup_ice; build.py, ice_clear (alpha .42, both sides add up, round corners). Change: alpha about .22, a cooler and darker colour (#c3d6da), and sharper corners (r .12 in place of .22).
4. (low) The drink looks as if it floats: the thick foot of the glass is nearly invisible. Below z .045 the coffee also comes out through the inside of the glass by a hair. Evidence: 04_front, 05_side; coffee against glass crossing from z .013 to .045. Change: the same two changes as for orange-juice: a thinner foot that reads as glass, and the coffee on the slope of the inside wall.

## Checked and fine
- Glass 7.2 cm wide and 14.2 cm high, ice 2 cm: real sizes
- Straw does not touch the glass at any step
- Streaks of milk and coffee read well from every side, with no seam
- Ice sits in the surface of the coffee
- pieces.py line is correct

Verdict: FIX THEN PASS
