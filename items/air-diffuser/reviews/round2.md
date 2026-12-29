# Air diffuser: review round 2

Looked at: the low quality test pictures 00 to 07; `scripts/build.py`; `air-diffuser.glb` measured on its own. Sizes are in metres unless marked mm.

`check_item.py`: PASS (17 parts, 6,972 triangles, 0.26 MB).

## Round 1 points

| Point | Fixed? | Evidence |
|---|---|---|
| MEDIUM dark slots disappear on a real ceiling | Yes | Everything is now below z 0: highest point -.0002, lowest -.070. The dark duct starts at -.0005, so a solid ceiling no longer covers it (01, 02, 03). |
| LOW middle cone floats | Yes | The last posts go 1.1 mm into the cone. |
| LOW posts come out under the rings | Yes | Every post ends inside its ring, none shows from below. |

## Findings

No HIGH or MEDIUM left.

## Checked and fine

- Posts reach the spokes, and rings, rim and cone do not touch where they should not.

Verdict: PASS
