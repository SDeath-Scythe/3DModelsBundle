# Sofa: review round 2

Looked at: the low quality test pictures 00 to 07; `scripts/build.py`; `sofa.glb` measured on its own. Sizes are in metres unless marked mm.

`check_item.py`: PASS (12 parts, 27,698 triangles, 0.80 MB).

## Round 1 points

| Point | Fixed? | Evidence |
|---|---|---|
| HIGH back hangs in the air | Yes | The back now goes down to z .2955 and the base ends at .295, and the base is .82 deep, so the back stands on it. From behind every line ends on the back (07). Only a thin seam is left, as on a real sofa. |
| LOW see through beside the arms | Partly | The base now ends 0.5 mm inside both arms. Between back and arms there is still 4.5 mm, and a line at x .840, z .46 to .60 still goes through from back to front. |

## Findings

No HIGH or MEDIUM left.

- **LOW: the slit beside the back.** Hard to see in the pictures. Change, if taken: `BW = IW + .008`, so the back ends 2.5 mm inside both arms.

## Checked and fine

- Buttons still sit in their dents on an even pattern (02).
- Cushions, arms and feet are where they were; nothing new touches or floats.

Verdict: PASS
