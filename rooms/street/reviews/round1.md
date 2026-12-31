# Review round 1: street (whole)

Looked at: three rough pictures of the street (from the hotel, shops, from above), three pictures of the live page, `rooms/street/scripts/build.py`, and the places of the hotel's own gate, van and parking. Sizes in metres.

## Good

- Reads as a real street at once: road, crossing, shops and signs are in the right order and at the right size.
- Road, gutter, kerb, pavement and drive meet without steps or gaps. The drive lines up with the hotel's gate.
- Lamps, bins, bollards and signs leave room to walk. No real names anywhere.

## Must fix

- The houses across the road stand in a trench. The pavement ends at y -36.3, the fronts are at -37.2, and between them is .9 of bare ground, .12 lower; the shop doors open onto it. The step of the arched house also lies exactly level with the back kerb and will flicker. Change: a second row of pavement at y FAR - 3.75, back kerb at FAR - 4.95 in place of FAR - 2.55, and the houses across the road at z P.
- The three neighbours on the hotel's side stand 5 to 6 m behind the pavement on bare sand. Change: for |x| above 18, a second row of pavement at A + 1.05 with the kerb behind it, and the fronts at about A + 1.6, z P.
- The far bus shelter (x 9.6) stands right in front of the door of the flats (x 9.8 to 13.2). Change: shelter at x 5.6, its bin at x 8.2.
- To the +x side the road runs straight into the middle of a hill about 129 m away. Change: hills round the middle of the road, not round 0,0, and turned half a step: `t = radians(45 * i + 22.5)`, place (132 sin t, ROAD + 132 cos t). Then both ends of the road meet a low joint between two hills.
- Put in the fixes of kerb (dark line), driveway-ramp (black dots), drain-grate, road-crossing (stop lines), shop-row, flats-block, bus-shelter, hotel-totem and hill-range, then build again.

## Nice to have

- The kerbs at the crossing are not lowered, on either side. Use a lowered kerb for the two pieces at x -7.2 and -4.8.
- The pavement stops at x 51.6 but you can walk to 60, so you reach its raw end. N = 26.
- The second shop row (x 44.5) has the same four words and colours. Give it others.
- The three flags wave exactly alike. Turn the second and third by 7 and -9 degrees and scale one by .95.
- The road is empty. Two or three parked cars and a few trees would do more than any other extra.
- The flagpoles stand right behind the bus shelter. Move the shelter to x -19.5 (bin -16.7) and they stand free.
- On the live page the shop and office glass mirrors pale studio lamps. Let it mirror the sky.

Verdict: FIX THEN PASS
