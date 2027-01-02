# Review round 1: hanging-ivy
Looked at: all 7 pictures, scripts/build.py, item.json, the hooks tested against the wire

## Problems
1. (medium) It looks like a bead curtain more than ivy: eleven single strands at exactly the same distance (14 cm), all in one flat plane, with the background open between them. Evidence: 04_front, 01_hero, 05_side; build.py line 26. Change: move each strand up to 5 cm to the left or right and up to 4 cm to the front or back, and add 7 to 9 short strands (25 to 60 cm) close beside the long ones, so that the top half is full and only the lower ends are single.
2. (low) The wire is not fixed to its hooks. It goes through the open tip of the hook and stops there with a cut end. Evidence: 03_closeup_wire; wire and hook cut each other on both sides. The hook is open to the middle, which is the side the wire pulls to. Change: turn the hooks round so that they are open to the outside (-s in place of s in the curve) and end the wire in a small closed loop of about 8 mm radius round the hook.
3. (low) The line in restaurant/pieces.py says "trailing greens for high on a wall", but the model has two plates for a ceiling and hangs free below it. Evidence: build.py lines 11 to 13; item.json says "above the tables". Change: "ivy strands that hang from a wire between two ceiling hooks".

## Checked and fine
- 1.64 m wide and 1.45 m long: a good size high in the courtyard
- The leaves have the lobed shape of ivy, in two greens, each on a short stalk that touches the stem
- The strands start at the wire and get thinner to the end
- The wire sags in the middle as it should
- No moves. Text in item.json is correct

Verdict: FIX THEN PASS
