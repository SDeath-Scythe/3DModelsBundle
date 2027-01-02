# Review round 1: microphone-stand
Looked at: all 7 pictures, scripts/build.py, item.json, the move tested on the saved model at 0, -7, -14, -21 and -28 degrees, plus extra views with the arm down

## Problems
1. (medium) The microphone head is a smooth polished egg with no mesh, so it looks like a light bulb or a bullet. Evidence: 02_closeup_microphone; build.py line 21: the weave bump (uv .03) does not show. Change: make the mesh visible: a rounder ball (about 51 mm wide and 48 mm long) in a darker steel (#8d8f91, roughness .45) with real crossed wires, for example 28 upright and 12 round ribs of .5 mm, or a mesh picture with dark holes that repeats every 3 mm.
2. (low) The lower half of the stand looks knobbly like bamboo. A black cable winds round a black tube so closely that only bumps show. Evidence: 01_hero, 04_front, 05_side; build.py line 27: one turn every 11 cm, 11 turns in all. Change: about 4 long turns over the whole height, or let the cable hang beside the tube with 3 small clips.
3. (low) With the arm down the end of the cable on the stand cuts into the arm tube, and a gap of about 1 cm opens between the two cable parts at the joint. Evidence: measured at -28 degrees (6 crossing faces, gap 9.6 mm; at the start 2.9 mm); extra view. Change: bring both cable ends to the joint's axis behind the arm plate, at (0, .045, Z), so that the turn does not pull them apart.
4. (low) The cable behind the microphone has hard corners. Evidence: 02_closeup_microphone. Change: smooth that bend with 8 steps in place of 3 and add one more point between the plug and the first turn.

## Checked and fine
- Joint at 1.30 m and microphone at 1.47 m, down to 1.12 m with the arm lowered: right for standing and sitting
- Foot 28 cm across, arm 79 cm long with a counterweight: real sizes
- The arm, microphone, clip and weight pass free of the joint and the tubes in the whole move
- The microphone points away from the stand, to the singer; clip and plug hold it
- Text in item.json and the line in restaurant/pieces.py are correct

Verdict: FIX THEN PASS
