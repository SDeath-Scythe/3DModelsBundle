FIX

Overall: size is good (plate 0.50 x 0.50 m, post 60 mm wide and 2.44 m high), the back with rails and clips is well made, all 21 parts touch.

## Must
1. GUESTS runs into the right edge: the S ends at x 0.229, the blue ends at 0.235, so 6 mm on the right against 23 mm on the left of the arrow. From the hero angle the S touches the white border.
   Fix: letter size 0.060 in place of 0.076 (word about 0.253 wide), centre at x 0.085. It then runs from -0.041 to 0.211, with 24 mm at the right and 79 mm to the arrow.
2. The big P has a visibly cornered bowl (about six straight pieces) although it is the main thing on the sign.
   Fix: curve resolution 12 or more for this letter (`cu.resolution_u` is 3 in `letters`; give it a parameter with 3 as the default), and 8 for GUESTS, whose G and S are cornered too.

## Should
1. The P is off centre: it spans x -0.085 to 0.113 and z 1.974 to 2.288 on a panel centred at 0 and 2.120.
   Fix: letter position x -0.014, z 2.101.
2. The repo's check prints FAIL: white border and blue face share a back plane at y -0.049 on both panels. Hidden in the plate, no flicker seen.
   Fix: back of the face at y + 0.002, back of the border at y + 0.001.

## Could
1. The lower panel hangs at 1.65 m, head height beside a walkway: a 2.90 m post with both panels 0.45 m higher is the usual height there. Fine as it is beside a planted kerb.
2. No bolts on the clips: one M8 bolt head per side of each clip.
