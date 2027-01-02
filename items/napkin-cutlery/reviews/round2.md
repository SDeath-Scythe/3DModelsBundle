# Review round 2: napkin-cutlery

Looked at: all pictures in renders/ (newer than the build script), the closeups enlarged, scripts/build.py, item.json and the sizes of every part in the saved model; napkin, fork, knife and string tested for parts that cut into each other

## Earlier problems
1. Loose end stands away from the roll: fixed. The end lies on the cloth, and the roll is tighter.
2. Knife goes through the cloth: fixed. No crossing between napkin, fork and knife.
3. Straight sides with sharp bends: fixed. The waist is one smooth curve.
4. String stands off the cloth: fixed. All three turns follow the cloth.

## Problems
1. (low) The tip of the knife is cut off straight, with a flat end 5 mm wide and corners, as if it had snapped. Evidence: 03_closeup_ends and 05_side, where it is the nearest thing to the eye; _shared/dishes.py, bm_knife, last point (.2148, -.0010, .0040). Change: round the tip with more points in place of the last two: (.2030, -.0074, .0057), (.2080, -.0058, .0052), (.2115, -.0038, .0044), (.2138, -.0014, .0032), (.2148, .0004, .0018).

## Checked and fine
- The four tines and the knot are clean. Title and text describe what the pictures show.

Verdict of this look: FIX THEN PASS

## Second look, after the fixes
The knife ends in a rounded point. Seen in the new final pictures.

Verdict: PASS
