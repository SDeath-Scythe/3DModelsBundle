"""Hotel meeting room, 4.8 x 7.2 m inside, put together only from the items in this repo.
Run from the repo root: python3 rooms/meeting-room/scripts/build.py rooms/meeting-room"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from assemble import *

a = args()
R = Room("meeting-room", -2.4, 2.4, -3.6, 3.6)
P, W, D = ("wall-plain", 1.2), ("wall-window", 2.4), ("wall-door", 1.2)
R.wall("back", [P] * 4, skirting=range(4))
R.wall("left", [P, W, W, P], skirting=range(4), cornice=False)
R.wall("right", [P] * 6, skirting=range(6))
R.wall("front", [P, P, P, D], skirting=range(3))
R.tiles("floor-room", 0, (2.4, 2.4), "floor")
R.tiles("ceiling-room", R.h, (2.4, 2.4), "ceiling")
for y in (-1.2, 1.2): R.on("left", "window", y, .6205, out=-.066); R.on("left", "curtains", y)
R.door("front", "room-door", 1.8, inside=True)
for lo, hi in ((1.2, 1.271), (2.329, 2.4)): R.strip("front", "skirting", lo, hi)       # beside the door
R.patch("floor-room", (2.4, 2.4), 1.33, 2.27, -3.72, -3.6 - UNDER, "floor_entrance")    # floor under it
R.on("back", "tv", 0, 1.10)
R.on("right", "split-ac", 0, 2.18)
R.on("right", "canvas-art", 2.4, 1.50)
R.put("planter", -1.95, 3.15)
# U shape, open to the screen; people sit on the outside and the skirts face in
def cut_skirt(o, *ends):                                           # take the cloth off an end that meets another table; ends are -1 or 1 along the table
    for c in o.children:
        if "skirt" not in c.name: continue
        c.data = c.data.copy(); bm = bmesh.new(); bm.from_mesh(c.data)
        for e in ends: bmesh.ops.bisect_plane(bm, geom=[*bm.verts, *bm.edges, *bm.faces], plane_co=(e * .8995, 0, 0), plane_no=(e, 0, 0), clear_outer=True)
        bm.to_mesh(c.data); bm.free()
U0 = .12
for sx, t in ((-1, 90), (1, -90)):
    cut_skirt(R.put("meeting-table", U0 + .78 * sx, -.55, 0, t), -sx)
    cut_skirt(R.put("meeting-table", U0 + .78 * sx, 1.25, 0, t), sx)
R.put("meeting-table", U0, -1.85, 0, 180)
for y in (-1.0, -.10, .80, 1.70): R.put("office-chair", U0 - 1.35, y, 0, 90, pose={"swivel": (0, 0, 7 if y > 0 else -5)}); R.put("office-chair", U0 + 1.35, y, 0, -90, pose={"swivel": (0, 0, -6 if y > 0 else 8)})
for x in (-.45, .45): R.put("office-chair", U0 + x, -2.42, 0, 180)
CUT = ("ceiling", "wall_front", "wall_left")
finish_room(a, R, {
    "01_overview": dict(eye=(-7.4, -9.6, 8.0), look=(0, .1, .6), lens=38, hide=CUT),
    "02_from_the_door": dict(eye=(1.85, -3.3, 1.65), look=(-.5, 1.6, .85), lens=19),
    "03_from_the_screen": dict(eye=(1.3, 3.25, 1.60), look=(-.35, -1.7, .75), lens=20),
    "04_seats": dict(eye=(.2, 2.6, 1.45), look=(-1.7, -.2, .65), lens=24),
    "05_top_down": dict(eye=(0, -.01, 13), look=(0, 0, 0), lens=45, hide=("ceiling",)),
}, lamps=[dict(loc=(0, y, 2.62), size=(3.6, 2.8), power=85) for y in (-1.8, 1.8)], exposure=.1, sky=1.2)
