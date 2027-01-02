# Review round 1: bill-tray
Looked at: all 7 pictures, scripts/build.py, item.json, the folder move tested at many angles, plus two extra views with the folder open

## Problems
1. (medium) The open cover cuts into the rim of the tray. It touches the rim at 155 degrees and the move goes on to 158. Evidence: item.json; measured at 154 (free), 155, 156, 157 and 158 degrees (inside the rim). Change: turn 154 in place of 158; the cover then seems to rest on the rim.
2. (medium) No picture shows the folder open, so the printed receipt, which the text is about, is never seen. Evidence: renders/. Change: add one picture from the front and above with the cover open at 154 degrees.
3. (low) The dark green cover looks like slate or wet rubber, not like leather: it has a few large soft dents instead of a fine grain. Evidence: 01, 02_closeup_folder; build.py line 9 (the plaster bump at full size). Change: use a much finer bump, uv=.15 on the three folder parts, and roughness .65.

## Checked and fine
- Size is real: tray 24 x 16 cm, folder 15.6 x 10.4 cm
- The receipt adds up: 44 + 58 + 26 = 128; its words are correct and read from the front
- Folder, receipt and mints lie on the tray and do not run into each other
- The cover turns on its spine and stays joined to it
- The gold words "The bill" are clear
- The mints read at once as wrapped sweets
- Text in item.json and the line in restaurant/pieces.py are correct

Verdict: FIX THEN PASS
