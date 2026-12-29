FIX

Overall: reads at once as a car park barrier, good proportions (cabinet 0.36 x 0.30 x 1.05 m, arm at 0.88 m, 3.1 m clear between cabinet and post). The arm was turned through 86 degrees in 7 steps: it leaves the fork cleanly and clears the lid by 20 mm; only the shaft stays in its own ring, as it should.

## Must
1. Arm lights sit at random on the stripes: light 2 (x -1.65) lies right on a red and white border, light 1 on red, light 3 on white. It looks like a mistake from both sides.
   Fix: centre them on white stripes with equal spacing: x -0.3325, -1.5125, -2.6925 (stripes 1, 5, 9). Add a black ring of radius 0.025 behind each lens (1.5 mm lower than the lens) so they read as lamps and not red dots.

## Should
1. The arm does not rest on its rest: the rubber edge is at z 0.8136 over the fork, the fork floor at 0.806, a gap of 8 mm.
   Fix: fork floor at z 0.813 (both `.806` points of `prof`).
2. Clamp bolts are unevenly spaced (x -0.155, -0.010, 0.035: gaps of 145 and 45 mm).
   Fix: x -0.155, -0.060, 0.035, centred on the clamp.
3. The repo's check prints FAIL: 10 neighbouring stripes share their end faces. Hidden inside the arm, no flicker seen.
   Fix: build the arm as one mesh with a ring at each stripe border, two materials and only the two outer ends closed.

## Could
1. `name_plate` is an empty black patch: put a short white word on it, such as PARKING, 0.030 high.
2. The tip of the rubber edge is cut square and stops 33 mm short of the arm's end: run it to the end cap (x L1 + 0.012).
