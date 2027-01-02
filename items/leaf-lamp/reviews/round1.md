# Review round 1: leaf-lamp
Looked at: all 7 pictures, scripts/build.py, item.json, the GLB's materials, measured sizes, plus an extra view from below

## Problems
1. (medium) The fabric does not glow. It is a flat, even mustard colour from edge to edge, like painted card, with no brighter middle and hardly any fabric structure. Evidence: 01, 02_closeup_fabric; build.py line 8 (own light #ffb52e at .55). Change: use a lighter yellow (about #ffc95a) at about .9 for the light, run it through a texture that is bright in the middle and softer towards the rim, and make the creases of the fabric stronger.
2. (medium) The side ribs stop in the open fabric at uneven distances from the rim. Evidence: 02_closeup_fabric (upper row) and the extra view: the second and third rib from the point leave clear gaps, others nearly touch. Cause: build.py lines 38 to 41 stop at whole steps of about 2 cm. Change: find the exact point where each rib reaches the rim and end every rib there, just inside the white tube.
3. (low) The ribs are dark brown lines with even spacing and look drawn on. Evidence: 01. Change: make them thinner (about 1.2 mm) and closer to the fabric's colour, such as #d9a03c.
4. (low) The white, pink and green colour dots still give a yellow lamp, because the fabric's own light stays amber. Evidence: item.json, first swatch; fabric_glow in the GLB. Change: remove the "Fabric" swatch.

## Checked and fine
- Leaf outline, curved rim and raised point read well from every side
- The two cloths meet inside the rim; no open edge
- Both cords reach their feet on the cloth and the ceiling cup
- 1.3 m by 0.59 m suits a large lamp; lowest point is 89 cm below the ceiling
- Text in item.json is correct

Verdict: FIX THEN PASS
