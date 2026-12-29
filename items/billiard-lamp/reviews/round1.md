# Review round 1: billiard lamp

Looked at: all 7 draft pictures; `scripts/build.py`; `item.json`; the GLB measured on its own (parts that touch, faces closer than 0.7 mm, sizes). It is not in the photos, so its shape was judged from general knowledge of such lamps. Heights are z above the ceiling (minus is down) and front is -y, in metres.

Measured: 24 parts, 32,976 triangles, 0.91 MB.

## Problems

None found.

## Checked and fine

- 1.18 x 0.34 x 1.05. It hangs from z -0.0003 down to -1.05, so under a 2.8 m ceiling it ends 0.95 m above the pool table. Right size for a 2.3 m table.
- The chain links hook into each other, and the chains meet the ceiling cups and the bar rings.
- The shades have an outside and a white inside, no faces of two parts in one plane.
- No loose parts. `glass_green` exists. `moves` is empty.

Verdict: PASS
