# water-goblet: review round 1

Verdict: **FIX**. The shape and size are right, but a dark disc shows under the water and the glass has no clear edge.

Looked at: all draft renders, `item.json`, `scripts/build.py`, `check_item.py` (PASS), the Blender file measured, and close looks at the GLB in the real viewer. There is no photo, so it is judged against ordinary hotel pieces. Sizes are metres, Z up, as in `build.py`.

## Findings

1. **should: A dark disc at the bottom of the bowl.** Pictures 01, 02, 03, 06 and 07. It is not in the GLB (the viewer does not show it). Too many clear layers lie behind each other there and the renderer gives up.
   - Fix: `bpy.context.scene.cycles.transparent_max_bounces = 24` before `finish`. Tested in a copy: the disc is gone. Any room picture with the goblet in it needs the same setting.
2. **should: The glass is hard to see.** In the viewer the rim and the stem almost vanish, and the bowl looks milky.
   - Fix: add a rim, a closed tube at radius .0341, z .1679, thickness .0006, in a new material `glass_rim` (#eef6f5, rough .03, alpha .45, coat .6). Raise `glass_solid` from alpha .16 to .30. Tested in a copy: the outline reads at a glance.
3. **could: The words do not agree.** `item.json` says half full, the script says two thirds, and the water is at 63% of the bowl. Fix: write "two thirds full".

## Checked and fine

- 168 mm high, 76 mm wide, foot 70 mm: a normal water goblet.
- Bowl and stem are 0.1 mm apart, the water stays inside the glass, and no faces share a plane.
