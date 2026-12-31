# Review round 1: driveway-ramp

Looked at: three rough pictures, `scripts/build.py`, the exported size, and the piece on the live page. Sizes in metres.

## Good

- 4.8 wide with a 1 in 10 slope to the pavement: a car fits and nobody trips.
- The brick flares are the best part.

## Must fix

- A row of black dots, one every .30, lies along the road edge on the live page (and one dark dash of about .45). The grooves run out through the front end, and through each opening you see the dark asphalt side of the road. Change: end the drive at -D + .15 and at -.15, and close both ends with a plain concrete strip .15 deep, top at z 0, like `edge_left` and `edge_right`.
- At eye height the drive is an empty pale field that looks like sand. The grooves (.024 wide, same colour) do not show. Change: a darker concrete (about #8f8d89) and a dark strip (`mortar_dark`) on the bottom of each groove, or grooves .04 wide.

## Nice to have

- On the hotel side the flare ends in a sawn face with large upright bricks. Give it the same concrete edge as on the road side.

Verdict: FIX THEN PASS
