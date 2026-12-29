# slippers: review round 1

Verdict: **FIX**. There is a small torn spot at each toe, and the left and right names are swapped.

Looked at: all seven renders, `item.json`, `scripts/build.py`, `check_item.py`, and `slippers.glb` measured in Blender, with extra close-ups rendered from it. There is no photo, so they are judged against ordinary closed hotel slippers. Sizes are metres with Z up, as in `build.py`.

`check_item.py`: PASS, 10 parts, 19,224 triangles, 0.69 MB.

## Findings

1. **must: Each upper is torn at the tip of the toe.**
   - Where: `slipper_left_upper` and `slipper_right_upper` at y -.139 to -.142, z .007 to .010. A dark notch of about 3 mm shows above the edge band in picture 04. The last rows shrink to almost nothing, but the thickness of 3.6 mm stays, so the sheet runs through itself (93 and 75 pairs of faces).
   - Fix: Fade the noise and the `s * .0035 * q` shift with `(1 - max(t, 0) ** 6)`. End the last row in one point at (cx(1), Y(1) + .0018, .0085). Set `md.offset = -1` and `md.thickness_clamp = .8`. Measure again: no face of the upper crosses another one, and no dark spot in picture 04.
2. **should: The names left and right are swapped.**
   - Where: The toes face -Y, so the wearer's left foot is at +x. The shape is right for that, with the big toe on the inside, but the slipper at x +.062 is called `slipper_right`.
   - Fix: `slipper("slipper_left", 1, .062, ...)` and `slipper("slipper_right", -1, -.062, ...)`.
3. **should: The pair stands with the toes together and the heels apart.**
   - Where: Picture 06. The toes nearly touch (1.7 mm between the edge bands) and the heels are far apart. A pair that is put out stands straight or slightly open.
   - Fix: Turn them the other way: -4 becomes 3 for the one at +x, and 3 becomes -3 for the one at -x.
4. **should: Texture steps on the uppers.**
   - Where: A stepped line runs along the outer side and across the toe, about half way up. The texture is put on from the top and from the sides, and it jumps where they meet on the round shape.
   - Fix: Give the upper its own UVs and pass `keep_uv=True`: u = distance across the foot from the middle / 3, v = distance along the foot / 3.
5. **nice: The uppers are very full for empty slippers.**
   - Where: The opening is 63 mm high, with 47 mm of room inside. Thin hotel slippers sink a little.
   - Fix: `H = .053` becomes `.046`.

## Checked and fine

- Both soles stand on z = 0, and nothing goes below it.
- 289 mm long with the edge band and about 100 mm wide: right for one hotel size.
- Sole, insole, edge band, upper and piping all touch. The inside of the opening is closed and has no holes.
- Title and text are true.
