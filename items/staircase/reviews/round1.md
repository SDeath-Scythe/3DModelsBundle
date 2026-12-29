# Review round 1: staircase

Looked at: all 7 pictures of the fast draft; `scripts/build.py`; `item.json`; `staircase.glb` measured on its own (parts that touch nothing, faces closer than 0.7 mm, sizes); two extra close pictures of the landing. No photo of this one was available, so it is judged against ordinary real ones. The changes below were tried on a copy outside the repo. Heights are z above the floor and front is -y, in metres.

## Problems

- **LOW: stone and plaster flicker at the outer corner of the landing.**
  - Evidence: the side of `upper_body` and the side of `landing_stone` are both at x 1.200 and overlap by 22 x 23 mm. A black patch shows there in a close picture.
  - Change: make the landing stone stick out 5 mm each side, as the treads do: `(2 * XO, LAND + OV,` to `(2 * XO + .010, LAND + OV,`, and the same for `top_stone` (`2 * XO` to `2 * XO + .010`).

## Checked and fine

- 18 rises of 0.1667 make 3.0. Going 0.280, and twice the rise plus the going is 0.613: comfortable. Flights 1.15 wide, landing 1.20 deep.
- All rails end inside their posts, and all posts stand in stone. Hand rail 0.89 above the step noses and 0.94 on the flat. Gaps between bars are about 0.10.
- The two flights and the upper floor edge join without gaps. The landing has no support of its own, as in a stairwell where the walls carry it.
- Swatch material `wood_walnut` exists. 116 parts, 10,480 triangles, 0.84 MB.

Verdict: FIX THEN PASS
