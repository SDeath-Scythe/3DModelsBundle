# Review round 2: doughnut-chair

Looked at: all seven pictures (01 to 07); joints also measured in the model.

## Earlier problems
- legs not joined to the ring: partly fixed. The front legs now run into the ring and end under the seat. The back legs still miss it by 2.7 mm (03, 05, 07).
- grey flecks in the wool: fixed. Even off-white, only the loops make shade.

## Problems
1. (medium) The back legs pass the wooden ring with a slit of 2.7 mm, so they hold only the cushion. Change: line `leg(f"leg_{n}", ...)`: for the back legs use floor point (x * .180, .172, 0) and top (x * .140, .185, .640); they then cut about 1 cm into the ring.
2. (low) The grain of the ring jumps at a hard line beside the front left leg, from upright stripes to long grain (03). Change: line `lathe("seat_ring", ...)`: wrap it as grain_round(lathe("seat_ring", ...)), as on the round stool.

Verdict of this look: FIX THEN PASS

## Second look, after the fixes
The back legs touch the ring, and its grain runs round without a jump. Seen in the new final pictures.

Verdict: PASS
