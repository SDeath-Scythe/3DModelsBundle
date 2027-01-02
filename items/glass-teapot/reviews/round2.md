# Review round 2: glass-teapot

Looked at: all pictures in renders/ (newer than the build script), the closeups enlarged, scripts/build.py, item.json and the sizes of every part in the saved model; the shown colour of the tea measured in 01_hero and 04_front

## Earlier problems
1. Spout and handle not the same glass: fixed. Both are clear now, and the lip of the pot can be seen with the lid up.
2. Spout goes into the tea and is empty: fixed. It ends at the wall, bends smoothly and holds tea up to the same height as the pot.
3. Cloudy peach tea, mint only a shadow: partly fixed. The mint can be read as leaves on stems now. The tea is still the wrong colour, see Problems.
4. Picture of the lifted lid cuts off the lid: fixed. The whole lid is in view.

## Problems
1. (medium) The tea is not amber. It reads as salmon or brick, like tomato soup or wet clay. Evidence: every picture; measured in 04_front (158, 121, 98) and (149, 107, 83), hue 21 to 24 degrees and pale, where amber is about 33 to 40 degrees and much stronger. build.py, tea_amber "#b0620a", alpha .58: the grey behind shows through and the picture settings pull orange towards pink. Change: a yellower and denser tea, "#d08a00" with alpha .66, in both places (tea and spout_tea), and the same first colour in item.json. By calculation this gives a hue of about 34. Measure again in 04_front: hue 32 to 40, and the mint must still be easy to see.
2. (low) The tea has a fine grain like sandpaper, so it looks like a solid thing and not a liquid. Evidence: 02_closeup_mint, lower half and right side; also in 04_front. It is probably noise from the shadow of the glass and the tea on the tea itself, which lie only .5 mm apart. Change: let the pot and the tea cast no shadow on themselves in the pictures (visible_shadow off for pot, tea and spout_tea), or use more light samples, and look at 02_closeup_mint again.

## Checked and fine
- Title and text describe the right object; "amber" in the swatch name is true only after problem 1 is fixed.

Verdict of this look: FIX THEN PASS

## Second look, after the fixes
The tea is amber and the mint is easy to see. The fine grain in the closeup is light noise of the picture and not part of the model. Seen in the new final pictures.

Verdict: PASS
