# Review round 1: round-rug
Looked at: all 7 pictures, scripts/build.py, item.json, size compared with round-stage

## Problems
1. (medium) The text says the 2 m rug is for the curved stage, but it does not fit there. The stage is only 1.90 m deep at its deepest place, and three arches stand on it. Evidence: item.json text; round-stage is 3.20 by 1.90 m. Change: either change the text to "2 m across, for the floor in front of the stage or a corner of the lounge.", or make the rug 1.44 m across (18 ropes, the ring at ropes 14 to 16).
2. (low) Close up it looks like a grooved foam mat, not like rope: the ropes are flat and smooth with a spotty surface and have no twist. Evidence: 02_closeup_edge, 03_closeup_rope. Change: narrower and rounder ropes (2.5 cm wide, grooves down to 3 mm) and a normal picture with slanting strands that runs round the rug (turned() in _shared/eatery.py does this).
3. (low) The line in restaurant/pieces.py says "cream woven rug". The model is wound from rope and has a sand-colored ring. Change: "cream rope rug with a sand-colored ring".

## Checked and fine
- 2.00 m across and 1.4 cm thick, flat on the floor
- The ring and the two cream parts meet without a gap
- The cream is light and calm, and the ring is even all round
- No moves. Title and docstring are correct

Verdict: FIX THEN PASS
