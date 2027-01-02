# Review round 2: bubble-chair

Looked at: all seven pictures (01 to 07); joints also measured in the model.

## Earlier problems
- front legs and band are separate lumps: partly fixed. The leg tops are hidden inside the band now, but the arm ends overhang the thinner legs by 2 to 4 cm with a deep crease, so the arm looks laid on top of the leg (01, 02, 05).
- grey flecks in the wool: fixed. Even off-white.

## Problems
1. (low) Deep crease and overhang where the arms meet the front legs. Change: line `loft(f"leg_{n}", ...)`: take out the lean and the taper (x centre s * (W / 2 - .065), width .126, corner .058 at every height) and replace the last four sections with (.42, -.188, .215, 1), (.54, -.188, .210, 1), (.61, -.186, .205, .98), (.645, -.180, .190, .80). Leg and arm end are then almost flush and the crease fills up.
2. (low) The back leg stops 5 mm below the band (05, 07). Change: line `loft("leg_back", ...)`: last section (.420, .96) becomes (.450, .90).

Verdict of this look: FIX THEN PASS

## Second look, after the fixes
The arms run down into legs of the same width, and the back leg reaches the band. Seen in the new final pictures.

Verdict: PASS
