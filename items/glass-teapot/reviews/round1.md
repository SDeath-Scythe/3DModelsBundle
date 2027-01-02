# Review round 1: glass-teapot
Looked at: all 7 pictures, scripts/build.py, item.json, sizes measured on the saved model, the lid tested over its way up, plus an extra view of the spout

## Problems
1. (medium) Spout and handle do not look like the same glass as the pot. They are thick grey-green tubes, like frosted plastic, while the pot is so clear that its top part and its neck cannot be seen: with the lid up, the handle seems to hang in the air. Evidence: 01_hero, 03_closeup_spout, 03_lid_up; build.py lines 15 and 16 (glass_edge, alpha .34) against alpha .08 for the pot. Change: use a clear glass with alpha about .14 for spout and handle, and give the lip of the pot (z above .0905) the darker glass_edge.
2. (medium) The spout goes 8 mm into the tea and shows there as a grey disc, and it is empty although the tea in the pot stands at 64 mm, above most of the spout. Evidence: 03_closeup_spout, left side of 02_closeup_mint; build.py line 15, measured x to -49.9 mm against a wall at about -60 mm. Change: remove the part of the spout that lies inside the pot wall. Put tea in the spout, a little thinner than the tube, up to z .064. Use more points along it too, because the lower bend shows corners.
3. (low) The tea is a cloudy peach colour, and the mint is only a brown shadow in the main picture. Evidence: 01_hero, 02_closeup_mint; build.py line 14, alpha .62. Change: alpha about .42 with a deeper amber such as #a85608 (change the first colour in item.json too), and a fresher green for the leaves.
4. (low) The picture of the lifted lid cuts off the lid: only its rim is in view. Evidence: 03_lid_up. Change: move the camera back, or aim it about 3 cm higher.

## Checked and fine
- 12 cm wide and 12 cm high with the knob, about half a litre: right for a pot for one or two
- The lid rises straight up 5.5 cm with no contact; closed, its rim rests .8 mm over the lip
- Knob, lid glass and steel rim touch each other
- All leaves and stems stay inside the tea
- The tip of the spout is higher than the tea
- Text in item.json and restaurant/pieces.py is correct

Verdict: FIX THEN PASS
