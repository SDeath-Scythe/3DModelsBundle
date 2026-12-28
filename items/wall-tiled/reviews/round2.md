# Tiled wall: review round 2

Looked at: no pictures yet, so judged from the numbers only; `scripts/build.py`; `wall-tiled.glb` measured on its own. Sizes are in metres unless marked mm.

`check_item.py`: PASS (20 parts, 52,908 triangles, 0.27 MB).

## Round 1 points

| Point | Fixed? | Evidence |
|---|---|---|
| HIGH 15 of 18 tiles missing | Yes | The GLB now holds all 18 tiles, each in its own place, plus grout and wall: 20 parts. |
| LOW waves are faint | Yes | The waves are now 2.4 mm high. The grout stays 0.6 mm behind the lowest point. |
| LOW 2.5 mm slot at the end of the section | No | The grout still ends at y .007 and the wall starts at .0095. |

## Findings

No HIGH or MEDIUM left.

- **LOW: the slot at the end.** It shows only at a free end. Change: `box("grout_bed", (W, .0064, H), (0, .0062, H / 2), ...)`, so the grout reaches y .0094.

## Checked and fine

- Tile face on y 0, outer tiles 1 mm inside each end, so the joint carries on to the next section.

Verdict: PASS
