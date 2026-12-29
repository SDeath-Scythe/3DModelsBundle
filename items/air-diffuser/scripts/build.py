"""Large round ceiling air diffuser with concentric rings. Its rim sits on the ceiling at z = 0 and it hangs a little below."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

R = .36

a = args()
root = start("air-diffuser")
white = mat("metal_white", "#eceae6", .4)
dark = mat("duct_dark", "#2c2b2a", .8)
lathe("rim", [(R - .050, -.030), (R - .018, -.038), (R - .004, -.036), (R, -.032), (R, -.0002), (R - .050, -.0002), (R - .050, -.030)], root, white, 96)
lathe("duct", [(0, -.0005), (R - .0505, -.0005), (R - .0505, -.029), (R - .0535, -.029), (R - .0535, -.0035), (0, -.0035)], root, dark, 72)
for i in range(6):
    r = R - .095 - .044 * i; z = -.040 - .0045 * i
    if r < .05: break
    lathe(f"ring_{i+1}", [(r - .012, z + .020), (r + .022, z + .001), (r + .0225, z - .0008), (r + .0205, z - .0015), (r - .013, z + .0175), (r - .0135, z + .0190), (r - .012, z + .020)], root, white, 72)
lathe("cone", [(0, -.0700), (.030, -.0685), (.060, -.0630), (.062, -.0615), (.058, -.0605), (0, -.0645)], root, white, 48)
for k in range(3):
    t = math.radians(30 + 120 * k)
    o = box(f"spoke_{k+1}", (R - .058, .005, .010), ((R - .058) / 2 * math.cos(t), (R - .058) / 2 * math.sin(t), -.0095), root, white, bevel=.0005); o.rotation_euler = (0, 0, t)
for i in range(6):
    r = R - .095 - .044 * i; z = -.040 - .0045 * i
    bm = bmesh.new()
    for k in range(3):
        t = math.radians(30 + 120 * k); top, low = -.0140, (z + .010 if i < 5 else -.0620)
        bm_box(bm, (.004, .004, top - low), ((r + .004) * math.cos(t), (r + .004) * math.sin(t), (top + low) / 2))
    from_bm(f"hangers_{i+1}", bm, root, white)

finish(a, {
    "02_closeup_rings": dict(direction=(-.5, -1, -.6), box=((-.2, -.36, -.04), (.2, 0, -.03)), lens=65),
    "03_low": dict(direction=(-.2, -1, -.25), box=((-.36, -.36, -.045), (.36, .36, .04)), lens=60),
}, hero=(-.45, -1, -.75), lift=5)
