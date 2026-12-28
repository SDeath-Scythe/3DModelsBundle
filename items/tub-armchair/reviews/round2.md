# Tub armchair: review round 2

Reviewed: the new pictures 00 to 07, `scripts/build.py`, `item.json`, `check_item.py`, and `tub-armchair.glb` measured on its own. Judged without the reference photos.

`check_item.py`: PASS (10 parts, 8,836 triangles, 0.35 MB).

## Round 1 points

| Point | Fixed? | Evidence |
|---|---|---|
| M1 piping stops as a cut stub | Yes | Built again. Both cords now sink into the arm at y = -0.315, and their cut ends are 16 mm inside it. In 02 the cord fades into the velvet with no open end. |
| L1 seat cushion hangs above the base | No | Still 3.0 mm (base top 0.292, cushion underside 0.295), and 7.6 mm to the arms. |
| L2 first swatch is another green | Yes | The first swatch is #4d5a2c, the same as the velvet. |

## Findings

No new HIGH or MEDIUM.

- **LOW: the seat cushion still hangs 3 mm above its base.** 02 and 04 show it as a dark line, which reads as a shadow. Change: `pad("seat_cushion", .290, ...)`.
- **LOW: the gap behind the cushion is wide.** 06: a black band round the back. Measured 21 mm at z = 0.35 and 25 mm at z = 0.40, because the back leans out and the cushion does not follow. Change: in `dplan`, add `+ .014 * math.sin(math.pi * i / n)` to the y of the round back, for the cushion and its piping only (the base has no room for it).

## Checked and fine

- The four feet stand on z = 0 and go 4 mm into the shell. Nothing floats apart from the cushion above, and nothing pokes through.
- 0.743 x 0.758 x 0.780 m, arms at 0.62.
- The viewer file holds this same GLB.

Verdict: PASS
