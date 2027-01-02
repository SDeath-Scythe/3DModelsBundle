# Review round 2: grass-trough

Looked at: 01 to 07, all views.

## Earlier problems
- floating capping: fixed. It lies on the wall all round (02, 04, 05).
- too high: fixed. The wall is now 0.65 m high (04).
- hard many-sided pebbles: not fixed. The shading is softer, but the outlines are still cut corners with flat-looking faces (03).

## Problems
1. (low) The pebbles still have corners (03). They are built from 20-sided balls, so smooth shading alone cannot round them. Change: for this item build them with `subdivisions=2` in `pebbles()` (make it an option, so other items stay as they are) and lower the count from 900 to about 500 with radius .024. Render 03 again.
2. (low) NOTES.md, line Origin, still says the planter is 1.05 m high and closes the front of the terrace. Change: say 0.65 m, its top about level with the terrace floor.

Verdict of this look: FIX THEN PASS

## Second look, after the fixes
The pebbles are round and larger, and the notes give the right height. Seen in the new final pictures.

Verdict: PASS
