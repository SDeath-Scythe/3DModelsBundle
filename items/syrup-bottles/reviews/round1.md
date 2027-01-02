# Review round 1: syrup-bottles
Looked at: all 7 pictures, scripts/build.py, item.json, and the pump move tested at 5 steps

## Problems
1. (medium) The glass is milky and washes out the syrups: hazelnut is grey, caramel is a greyish pink, and the necks look like white plastic. Evidence: 01_hero_three_quarter, 03_closeup_labels, 04_front; build.py line 8 (alpha .18 with a nearly white colour, both walls add up). Change: alpha about .06 with a colour such as #c9d6d6; keep the syrup colours, or make the syrup alpha .92.
2. (medium) The names cannot be read unless you stand right at the bottle. The letters are 7 mm high on a label of 8 cm and are only dark smudges in the main picture. Evidence: 01_hero_three_quarter, 04_front; build.py line 14 (size .0098). Change: size .0170; HAZELNUT then still fits on the front of the label.
3. (low) Caramel and hazelnut look empty. Their syrup ends at 8.8 cm and 11.2 cm, behind the label, which ends at 12.5 cm. Evidence: 01, 04_front; build.py line 12. Change: fill levels above the label, such as .165, .140, .152 and .145.
4. (low) With the dark label colour (third dot in the viewer) the dark brown names and lines disappear. Evidence: item.json (#2a2a2b) against the ink #3a2a22. Change: replace that dot with a light or middle colour, such as #d9c3a0.

## Checked and fine
- Size is real: 7.6 cm wide and 35 cm high with the pump
- The pumps press down 2 cm: the rod goes into the collar, and head and spout stay clear of collar and bottle
- Labels, lines, collars and pumps touch what they sit on
- The names are spelled correctly and bend with the label
- The line in restaurant/pieces.py is correct

Verdict: FIX THEN PASS
