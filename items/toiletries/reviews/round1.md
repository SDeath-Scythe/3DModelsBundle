# toiletries: review round 1

Verdict: **FIX**. One box is far too small for what it says. The rest is good.

Looked at: all seven renders, `item.json`, `scripts/build.py`, `check_item.py`, and `toiletries.glb` measured in Blender, with extra close-ups rendered from it. There is no photo, so it is judged against ordinary hotel sets. Sizes are metres with Z up, as in `build.py`.

`check_item.py`: PASS, 39 parts, 12,720 triangles, 0.79 MB. The open edges are the flat letters and lines, which is fine.

## Findings

1. **must: A toothbrush does not fit in the dental kit.**
   - Where: `dental_kit_box` is 56 x 20 x 36 mm. A hotel dental kit holds a toothbrush and is about 150 to 190 mm long, which is over half of this tray.
   - Fix: Keep the box and change what it is, because this is the right size for a sewing kit: words ("SEWING", "KIT"), name `sewing_kit`, and "a sewing kit" in the text of `item.json`. Change "two cartons" in the docstring only if you like.
2. **should: The glass jar looks milky and the cotton looks green.**
   - Where: Pictures 03, 04 and 05. `glass_clear` has alpha .30, a green colour and both sides on, so the pads are seen through several green layers.
   - Fix: Colour `#dfeeea` becomes `#f3f8f6` and alpha .30 becomes .14.
3. **nice: The grain stands upright on the short ends of the tray.**
   - Where: Picture 05, dark vertical bars on the end. The long sides have the grain lying down.
   - Fix: On faces that look along x, swap u and v of the tray's UVs, so the bars lie along the rim.
4. **nice: The words on the three bottles have two sizes.**
   - Where: SHAMPOO is .0052 high, the other two are .0044.
   - Fix: Use .0044 for all three.
5. **nice: The jar lid has no edge that holds it.**
   - Where: `jar_lid` lies on the jar with 0.2 mm of air and nothing goes inside.
   - Fix: Add a rim under the lid: radius `jr - .0036`, 4 mm down.

## Checked and fine

- The tray stands on z = 0. Bottles, soap, boxes and jar all stand on its floor at z .0082 and stay inside the rim.
- Tray 300 x 140 mm, bottles 37 x 95 mm (about 60 ml), soap 53 mm, cotton pads 58 mm, jar 72 mm wide: all right. The shower cap box, 49 x 62 mm, is right too.
- The bottles are about 10 mm apart and nothing touches its neighbour. The pads lie 0.5 mm apart in the jar and stay clear of the glass.
- Words are spelled right, curve with the bottles, and are no brand. Names match apart from finding 1.
