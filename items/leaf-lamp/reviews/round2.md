# Review round 2: leaf-lamp

Looked at: all pictures in renders/ (newer than the build script), scripts/build.py, item.json and the sizes of every part in the saved model; the distance from each rib to the rim; two extra pictures from below; the materials in the GLB

## Earlier problems
1. Fabric does not glow: not fixed, see Problems.
2. Side ribs stop at uneven distances: fixed. All twelve end 12 to 20 mm from the rim, which looks even.
3. Ribs dark and drawn on: not fixed, see Problems.
4. "Fabric" buttons still give a yellow lamp: fixed in the viewer, which now changes the light of a glowing part too.

## Problems
1. (medium) The fabric is still one flat orange from edge to edge, like painted card. There is no brighter middle and no fabric structure. Evidence: 01_hero_three_quarter, 02_closeup_fabric and both extra pictures; in the GLB the glow is one plain color (#ffb52e at .95) with no picture on it, and it covers up the picture on the surface. Change: put a picture on the glow as in the niche wall (link it to Emission Color): light yellow (#ffe08a) in the middle, #ffb84a towards the rim, with soft creases drawn in. Lay it once over the whole leaf, seen from above, and not repeated.
2. (low) The ribs are still dark brown lines, 5 mm thick, and the middle one 7 mm. Evidence: 02_closeup_fabric; build.py uses radius .0024 and .0034 and #c8862c, which turns brown beside the bright fabric because the ribs give no light. Change: radius .0012 and .0018, color #d9a03c, and a little glow of their own (about .35 in the same color).

Verdict of this look: FIX THEN PASS

## Second look, after the fixes
The glow is now a picture laid once over the whole leaf, light yellow in the middle and amber at the rim, and the ribs are finer and glow a little. Seen in the new final pictures.

Verdict: PASS
