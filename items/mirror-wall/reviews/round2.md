# Review round 2: mirror-wall

The rebuilt `mirror-wall.glb` was measured on its own (which parts touch, faces closer than 0.7 mm in one plane, sizes) and the new pictures were looked at. Heights are z above the floor and front is -y, in metres.

`check_item.py`: PASS (24 parts, 1,344 triangles, 0.36 MB).

## Round 1 problems

- Wood too high, mirror too short: **fixed**. The wood ends at 0.750 and the mirror goes from 0.7825 to 2.1495, so with its trims it is 1.9 times as high as the wood, as in the photo.
- Dark lines between the boards: **fixed**. The material is now the light `groove_light`. In the close-ups the shadow in the groove still darkens it, but in the room pictures the lines read as light.
- Wood too red and dark: **fixed**. Both wood materials use "#ffffff". It is still a little redder than in the photos, which is the wood picture itself.
- Every repeat brings a socket: **fixed here**. All socket parts sit under one empty called `socket`. The gym does not take the extra ones out yet: see `rooms/gym/reviews/round1.md`.

## New

- Nothing. All 24 parts are one group, with no faces of two parts in one plane.

Verdict: PASS
