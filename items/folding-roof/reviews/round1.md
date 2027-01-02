# Review round 1: folding-roof
Looked at: all 7 pictures, scripts/build.py, item.json, bars tested against the cloth, plus an extra view of the folded end with one track taken away

## Problems
1. (medium) In the folded part at the back the cloth goes straight through the bars and does not hang over them. From above the last five bars lie bare as white tubes, while the other bars are covered, so the folded part looks like a grid with cloth pinned between. Evidence: 06_top_down, 07_back; extra view of the folded end; build.py lines 15 to 23 (the cloth drops 7 mm from the middle of the bar, but the bar's radius is 19 mm); bars 9 to 13 cut the cloth mesh. Change: for every bar add cloth points over its top: (y -.024, .066), (y -.015, .088), (y, .0915), (y +.015, .088), (y +.024, .066), and let each pleat start at y +.024 and end at the next y -.024. The same points also take away the 1 mm cut at the wide bars.
2. (medium) From below, the side that guests see, the cream cloth looks khaki brown. Evidence: 01_hero, 02_closeup_pleats, 03_folded_end; canvas("#efe8d6") is fully opaque. Change: let daylight come through: give this cloth its own material with a little glow, for example mat("canvas_cream", "#efe8d6", .92, normal="linen_n.jpg", nstr=.5, emit="#efe8d6", estr=.25), and check that it reads cream in 01.
3. (low) The motor rod and its box float. The rod stops 1 cm before both tracks and has no runners. Evidence: 03_folded_end (rod beside the last pleat); rod x up to 3.000, track from 3.010. Change: make the rod 6.11 m long (2 * 3.055) so that it enters the slot of both tracks; at z .061 to .089 it fits the slot.

## Checked and fine
- 6.20 m wide, fits the 6.36 m courtyard with room on both sides; two lengths of 4.80 m cover its 9.6 m
- The pleats hang 21 cm under the tracks, so they stay above the trees and arches
- Bars run on steel runners inside the track slots; the front beam sits on the first bar
- The light lines touch the underside of the tracks
- No moves. Text in item.json and the line in restaurant/pieces.py are correct

Verdict: FIX THEN PASS
