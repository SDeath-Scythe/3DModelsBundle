# Review round 1: luggage-rack

Looked at: all 7 pictures of the fast draft; `scripts/build.py`; `item.json`; `luggage-rack.glb` measured on its own (parts that touch nothing, faces closer than 0.7 mm, sizes). No photo of this one was available, so it is judged against ordinary real ones. The changes below were tried on a copy outside the repo. Heights are z above the floor and front is -y, in metres.

## Problems

- **MED: the wooden legs go through the floor.**
  - Evidence: the lowest corner of each leg is at z -0.0018, so the rack stands on wood below the floor and not on its rubber feet.
  - Change: start the legs higher along the same line: `(sx * xo, -sy * DB / 2, .010)` to `(sx * xo, -sy * (DB / 2 - .0035), .0140)`. The feet are then the lowest parts, at z 0.
- **LOW: the ends of the inner top rail flicker in the legs.**
  - Evidence: the rail end and the outer side of the leg are 0.1 mm apart over 1.6 cm2 each side.
  - Change: let the rail stick out 1.2 mm: length `else -.0002` to `else .0024`, start `else -.0001` to `else .0012`.

## Checked and fine

- 0.60 x 0.40 x 0.48: a usual size. The legs cross at one pin each side, with a small gap between inner and outer frame, so it could fold.
- The four straps go round both rails with a little slack. All 20 parts are joined.
- Swatch material `fabric_strap` exists. 0.54 MB, 6,320 triangles, textures at most 1024.

Verdict: FIX THEN PASS
