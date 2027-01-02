# Review round 1: paper-lantern
Looked at: all 7 pictures, scripts/build.py, item.json, measured sizes and contacts

## Problems
1. (low) The bulb is drawn with few steps, so its outline has corners. It shows when you look straight up through the opening. Evidence: build.py line 27 (five points from tip to neck). Change: draw the bulb as a smooth curve with 12 or more steps.
2. (low) The paper looks evenly grey-white, not lit from inside as the text says. Evidence: 01, 02_closeup_ribs. Change: raise the paper's own light from .55 to about .8.

## Checked and fine
- Twelve ribs follow the paper from ring to ring and stay on its surface
- The paper bulges a little between the ribs, as described
- Cross wires reach the top ring and carry the cord and the bulb holder; nothing floats
- 62 cm wide and 42 cm high: right for a large lantern
- Paper shows from inside and outside
- Ceiling is z=0; text and colour swatches match the model

Verdict: PASS
