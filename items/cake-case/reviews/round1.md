# Review round 1: cake-case
Looked at: all 7 pictures, scripts/build.py, item.json, the door move tested at 5 steps, plus an extra view of the croissants from above

## Problems
1. (high) The glass is milky, like a fogged window, and takes the colour out of the cakes: the chocolate cake is plain grey, the berries are dull and the top row can hardly be seen. Evidence: 01_hero_three_quarter, 02_closeup_cakes, 04_front; build.py line 8 (alpha .12 with a nearly white colour; the front of each pane, its back, and the glass cups and shelves all add up). Change: use its own clear glass with alpha .04 and a slightly darker colour such as #c9d6d6 for the panes, shelves and doors, and about .08 for the small cups.
2. (low) From the guests' side the croissants look like bread rolls. All six lie with the round side to the front, so the bent ends are hidden behind them, and they are one flat orange. Evidence: 02_closeup_cakes, 04_front; build.py line 47 (turned by only -.25 to .25). Change: turn them by about .6 to 1.0, make the ends longer and thinner (bend 1.5 in place of 1.15), and make the crust a deeper brown such as #b8742f.
3. (low) No picture shows a door open, though the text is about it, and the button "Cakes" in the viewer only changes the berries. Evidence: renders/, item.json. Change: add one picture from the staff side with the left door open, and call the colour choice "Berries".

## Checked and fine
- Sizes are real: 1.20 m wide, 65 cm deep, 1.25 m high; cakes 20 cm, tarts 8 cm
- The left door slides 54.5 cm in front of the right one and touches nothing, also not its grip
- Cakes, plates, trays, tarts and cups all stand on their shelves and do not run into each other
- Shelves rest on their steel strips; light strips are under the front edges
- The cut cakes show clear layers
- The line in restaurant/pieces.py is correct

Verdict: FIX THEN PASS
