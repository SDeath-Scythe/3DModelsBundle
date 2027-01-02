# Review round 1: arched-window-wall

Looked at: 00_all_views, 01, 02 and 03 at full size, scripts/build.py, item.json, and the sizes of every part in the finished file

## Problems
1. (medium) The "Frame" color buttons change the wrong part. They color plaster_white, which is the wide surround and its foot, while the real window frame and the bars (frame_white) stay white. Evidence: item.json swatch "Frame" has material plaster_white; build.py gives frame, frame_foot and all bars frame_white. Change: set the material of this swatch to "frame_white" and its first color to "#f4f2ec", as in the door wall. If the surround should have its own buttons, add a second swatch called "Surround" with plaster_white.
2. (medium) The cross bar is at 1.70 m, right at the eyes of a standing person, and it does not line up with the cross bar of the arched door wall (2.16 m) when the two stand side by side. Evidence: 04_front here and in arched-door-wall; build.py puts bar_cross at S = 1.70, door H = 2.16. Change: put the cross bar at 2.16 as in the door wall, make it as wide as the arch is at that height, and run the two upright bars up to it. Then change the text to "Three tall panes and an arched pane above, in a deep white surround."

## Checked and fine
- Frame, bars, glass, surround and sill all touch or sit inside one another as they should
- Sill sticks out 28 mm and lies under the surround with no gap
- Sill is 10 cm above the floor, as the first line says
- The uneven panes are on purpose and look right
- Nothing crude in the arch

Verdict: FIX THEN PASS
