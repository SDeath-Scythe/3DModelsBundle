# Review round 1: banquet-chair

Looked at: all 7 draft pictures; `scripts/build.py`; `item.json`; `banquet-chair.glb` measured on its own (which parts touch, faces closer than 0.7 mm, size, lowest point); the reference photos. The changes below were tried on a copy outside the repo and measured again. Heights are z above the floor and front is -y, in metres.

Measured: 21 parts, 10,336 triangles, 0.41 MB.

## Problems

- **MED: the top of the back has the wrong shape.**
  - Evidence: the frame dips in at the shoulders and swells into a hump. On the chairs in the photos the sides run up slightly outwards, turn a rounded corner and go straight up to a blunt point in the middle.
  - Change: in `half`, the points after `at(.195, .06)` become `at(.201, Lb - .22), at(.202, Lb - .15), at(.186, Lb - .100), at(.110, Lb - .046), at(.040, Lb - .008), at(0, Lb)]`.
- **MED: daylight shows between the back pad and the frame.**
  - Evidence: about 7 mm open at the crown and about 10 mm at the shoulders (picture 02). In the photos the frame hugs the pad.
  - Change: take the pad outline from the frame line, 14.8 mm in from its centre. Replace the whole `def outline(d)` with:

```python
fr = [(p.x, (p - B0).dot(bk)) for p in pts]                 # the frame line as (x, height up the back)
o0 = []
for i in range(1, len(fr) - 1):
    tx, th = fr[i + 1][0] - fr[i - 1][0], fr[i + 1][1] - fr[i - 1][1]; n_ = math.hypot(tx, th)
    if fr[i][1] > .13 and i <= len(fr) // 2: o0.append((fr[i][0] - .0148 * th / n_, fr[i][1] + .0148 * tx / n_))
o0 = [(o0[0][0], .115)] + o0; o0 += [(-x, h) for x, h in o0[-2::-1]]
def outline(d): return [(x * (1 - d / .18), .300 + (h - .300) * (1 - d / .185)) for x, h in o0]
```

  - And in the back pins, `at(sx * .178, h)` to `at(sx * .186, h)`.
- **LOW: the bars between the legs are in the wrong place.**
  - Evidence: they form an H at z 0.20. In the photos there is only a short bar on each side, close under the seat.
  - Change: `stretcher_*` ends `(sx * .2032, -.2025, .20), (sx * .1968, .198, .20)` to `(sx * .2017, -.1975, .33), (sx * .1965, .178, .33)`, and delete the `stretcher_cross` line.

## Checked and fine

- 0.44 x 0.51 x 0.94, seat top 0.4935. Lowest point 0.0004. All four feet stand on the floor.
- All parts touch and no faces of two parts lie in one plane. After the change one pin runs within 0.7 mm of the piping over 0.02 cm2, which cannot be seen.
- It faces -y and the back leans the right way.
- It fits at both tables: see their reviews.
- Swatch material `fabric_brown` exists. `moves` is empty.

Verdict: FIX THEN PASS
