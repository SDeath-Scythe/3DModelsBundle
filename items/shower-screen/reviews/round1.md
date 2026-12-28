# Review round 1: shower-screen

Looked at: Pictures 01, 02; GLB measured; door slid in steps.

## Problems

- **MEDIUM: the door hangs on nothing.** The rollers stand 7.5 mm in front of the rail and touch it nowhere; no door part is closer than that to the rail. Change: put the rollers on top of the rail: roller centre y on the rail (y 0, so local y +.0155), z = rail centre + .0125 + .022, tyre with a groove, a short axle to the plate, and plates about 45 mm longer. Posts must then be about 40 mm taller (`H + .050`). The rail and both panes can stay where they are.
- **MEDIUM: the glass looks frosted.** In picture 01 both panes read as pale milky panels, although the material is called `glass_clear`. Change: alpha .16 to about .07 and a darker tint such as `#9fb8b2`; keep the green edge for the outline, `glass_edge` is defined but never used.

## Checked and fine

1.20 wide, 1.91 high. Posts are 36 mm deep and the flat of the tray edge is 39 mm (y -.393 to -.354), so it stands on it fully with its centre line at y = -.3735. The door slides .59 to the left without touching anything and leaves .52 clear.

## Verdict

**FIX THEN PASS**
