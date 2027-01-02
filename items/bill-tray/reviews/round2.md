# Review round 2: bill-tray

Looked at: all pictures in renders/ (newer than the build script), scripts/build.py, item.json, the folder move at 5 steps tested for parts that cut into each other, and an extra larger picture with the folder open

## Earlier problems
1. Open cover cuts into the rim: fixed. The move stops at 154 degrees and nothing touches the rim on the way.
2. No picture of the open folder: fixed. 03_folder_open shows the receipt. See the small problem below.
3. Cover looks like slate: fixed. The grain is finer and it reads as green leather.

## Problems
1. (low) In 03_folder_open the open cover is cut off at the left edge of the picture. Evidence: 03_folder_open and the 00 sheet; build.py line 37 (the box starts at x -.16, the open cover reaches about x -.235). Change, only if the pictures are made again anyway: start the box at x -.24. The model itself is right, so this does not hold it back.

## Checked and fine
- The receipt can be read in a larger picture: 44 + 58 + 26 = 128
- Folder, receipt and mints do not cut into each other

Verdict: PASS
