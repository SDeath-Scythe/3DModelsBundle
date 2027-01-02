# Review round 2: curved-oak-chair

Looked at: all seven pictures (01 to 07); joints also measured in the model.

## Earlier problems
- grain across the arms and a hard line: fixed. One grain follows the band from end to end (02, 03).
- square leg tops show as a step below the band: not fixed, and worse. The back legs no longer reach the band.

## Problems
1. (high) Both back legs end free in the air: their tops stand 5 mm below and outside the band and their cut ends are in full view (02, 07; also 06 from above). Change: line `leg(f"leg_back_{n}", ...)`: floor (s * .275, .312, 0), top (s * .208, .108, .7400), top thickness .0160 instead of .0210; the tops then end inside the band and the legs still meet the rails.
2. (low) A dark slit of up to 8 mm shows between the front leg tops and the arms on the inner side (02, right). Change: same line, `leg_front`: top (s * .274, -.150, .7000).

Verdict of this look: FIX THEN PASS

## Second look, after the fixes
The back legs now end inside the band and the front legs meet the arms without a slit. Seen in the new final pictures.

Verdict: PASS
