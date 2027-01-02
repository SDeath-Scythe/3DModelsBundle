"""Gets the building and the street ready for the walkthrough page: every piece with its floor, and where you can walk outside.
Run from the repo root: python3 walkthrough/tools/export_building.py OUT_FOLDER [--no-street]    (makes OUT_FOLDER for the building and OUT_FOLDER_street for the street)"""
import sys, os, json, math, base64
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.join(HERE, "..", "..")
sys.path.insert(0, os.path.join(REPO, "_shared"))
ALONE = "--no-street" in sys.argv; out = os.path.abspath(sys.argv[1]); os.makedirs(out, exist_ok=True)
sys.argv = ["build.py", out, "--no-render"]
import numpy as np
from assemble import *


def save(room, folder):
    os.makedirs(folder, exist_ok=True); bpy.context.view_layer.active_layer_collection = bpy.context.view_layer.layer_collection.children[room.key]
    bpy.ops.export_scene.gltf(filepath=os.path.join(folder, "floor.glb"), export_format="GLB", use_active_collection=True, export_apply=False, export_yup=True, export_image_format="JPEG", export_image_quality=92,
                              export_cameras=False, export_lights=False, export_extras=False, export_animations=False)


def solid(names, y_most):                                   # the triangles of these pieces, for the rays that look for the ground
    vs, ts, base = [], [], 0
    for name in names:
        for o in (bpy.data.objects[name], *bpy.data.objects[name].children_recursive):
            if o.type != "MESH": continue
            m = o.data; m.calc_loop_triangles(); v = np.empty(len(m.vertices) * 3); m.vertices.foreach_get("co", v); t = np.empty(len(m.loop_triangles) * 3, int); m.loop_triangles.foreach_get("vertices", t)
            w = np.array(o.matrix_world); v = v.reshape(-1, 3) @ w[:3, :3].T + w[:3, 3]
            if v[:, 1].min() > y_most: continue
            vs.append(v); ts.append(t.reshape(-1, 3) + base); base += len(v)
    return np.concatenate(vs), np.concatenate(ts)


THIN = {"granite-column": .4, "flagpole": .3, "taxi-sign": .15, "crossing-sign": .15, "street-bollard": .15, "street-lamp": .15, "litter-bin": .35}      # taller than the rays, or thin enough to slip between them
posts = lambda things: [(*bpy.data.objects[i["node"]].matrix_world.translation.xy, THIN[i["key"]]) for i in things if i["key"] in THIN]


# ---- the street, from its own script
street, FAR, road, thin = [], 0, (np.zeros((0, 3)), np.zeros((0, 3), int)), []
if not ALONE:
    path = os.path.join(REPO, "rooms", "street", "scripts", "build.py"); src = open(path).read(); st = {"__name__": "street", "__file__": path}
    exec(compile(src[:src.index("finish_room(")], "build.py", "exec"), st); R2 = st["R"]; bpy.context.view_layer.update()
    street = []                                                 # 0 = right in front of the hotel, 5 = the town
    blocks, tops = [], {}                                       # the houses, so that the page can lower one that stands in the way: middle, half size, height
    def size(o):
        c = [q.matrix_world @ Vector(v) for q in (o, *o.children_recursive) if q.type == "MESH" for v in q.bound_box]; lo, hi = [[f(p[k] for p in c) for k in range(3)] for f in (min, max)]
        return [round(v, 2) for v in ((lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2, (hi[0] - lo[0]) / 2, (hi[1] - lo[1]) / 2, hi[2])]
    pieces2 = [q for q in R2.root.children_recursive if q.get("item")]
    for o in pieces2:
        if o.parent.name.partition("/")[0] in ("neighbours", "town") and o["item"] not in ("street-lamp", "water-tank"): tops[o.name] = len(blocks); blocks.append(size(o))
    for o in pieces2:                                           # a tank goes with the house it stands on
        if o["item"] == "water-tank": x, y = o.matrix_world.translation.xy; tops[o.name] = min(range(len(blocks)), key=lambda i: math.hypot(blocks[i][0] - x, blocks[i][1] - y))
    for o in pieces2:
        group = o.parent.name.partition("/")[0]; street.append(dict(node=o.name, key=o["item"], group=group, zone=0, fixed=0, size=9, lvl=0 if group in ("road", "pavement", "things") and abs(o.matrix_world.translation.x) < 27.5 else 5, **({"block": tops[o.name]} if o.name in tops else {})))
    save(R2, out + "_street"); FAR = st["FAR"]; road, thin = solid([i["node"] for i in street if abs(bpy.data.objects[i["node"]].matrix_world.translation.x) < 45 and bpy.data.objects[i["node"]].matrix_world.translation.y > -50], 0), posts(street)
    json.dump(dict(floor="street", rise=3.2, zones=[dict(cell="outside", x0=-60, x1=60, y0=-60, y1=20, h=40)], doors=[], items=street, see=[], blocks=blocks), open(os.path.join(out + "_street", "floor.json"), "w"))

# ---- the building
path = os.path.join(REPO, "rooms", "hotel-building", "scripts", "build.py")
src = open(path).read(); src = src[:src.index("# a small lobby, so there is something")] + src[src.index("# ---- roof"):src.index("finish_room(")]      # the real floor takes the place of the small lobby
ns = {"__name__": "building", "__file__": path}; exec(compile(src, "build.py", "exec"), ns)
R, P, BACK, Y = ns["R"], ns["P"], ns["BACK"], ns["Y"]
items = []
for o in [q for q in R.root.children_recursive if q.get("item")]:
    z, y = o.matrix_world.translation.z, o.matrix_world.translation.y; group = o.parent.name.partition("/")[0]; key = o["item"]
    if group == "entrance" and key in ("sliding-entrance", "shopfront-glass", "granite-wall", "planter"):      # these belong to the ground floor
        for q in (*o.children_recursive, o): bpy.data.objects.remove(q)
        continue
    # which floor it is part of: -1 the land and the platform, 0 the ground floor, then 1 to 8, 9 the roof, 10 the shell of the rooms on it and 11 their windows
    lvl = {"roof": 9, "pavilion": 10, "pavilion_top": 10, "pavilion_glass": 11}.get(group) if group in ("roof", "pavilion", "pavilion_top", "pavilion_glass") else -1 if group in ("ground", "car_park") or z < .7 or key == "terrace-railing" else 0 if z < 4.6 else int((z - 5 + .4) // 3.2) + 1
    if group == "courtyard": lvl = -1 if z < .7 else .2          # the outside of the courtyard also shows from the floors above it
    items.append(dict(node=o.name, key=key, group=group, zone=0, fixed=0, size=9, lvl=lvl))
print(len(items), "pieces", {n: sum(i["lvl"] == n for i in items) for n in range(-1, 12)})
save(R, out)
# ---- where you can walk outside: 10 cm steps, and how high the ground is
from mathutils.bvhtree import BVHTree
STEP = .1; v, t = solid([i["node"] for i in items if i["lvl"] < 1], BACK + 1)      # one tree of every low piece in front, so the rays are quick
tree = BVHTree.FromPolygons(np.concatenate([road[0], v]).tolist(), np.concatenate([road[1], t + len(road[0])]).tolist(), all_triangles=True)
x0, y0, x1, y1 = (-15.5, -Y - 14.0, 15.5, BACK - .12) if ALONE else (-22.0, FAR - 2.60, 22.0, BACK - .12); nx, ny = round((x1 - x0) / STEP), round((y1 - y0) / STEP)
h = np.full((ny, nx), -9.0); down = Vector((0, 0, -1))
for j in range(ny):
    for i in range(nx):
        at = tree.ray_cast(Vector((x0 + (i + .5) * STEP, y0 + (j + .5) * STEP, 2.75)), down, 4)[0]
        if at and at.z < P + .05: h[j, i] = max(0, at.z)
bad = h < -1
for a, b in ((0, 1), (1, 0)):                               # a step higher than 25 cm is a wall
    d = np.abs(h - np.roll(h, (a, b), (0, 1))) > .25; bad |= d | np.roll(d, (-a, -b), (0, 1))
for x, y, r in thin + posts(items): bad |= np.hypot(x0 + (np.arange(nx) + .5) * STEP - x, (y0 + (np.arange(ny) + .5) * STEP - y)[:, None]) < r
pad = np.pad(bad, 3, mode="edge"); wide = pad.copy()
for a in range(-2, 3):
    for b in range(-2, 3):
        if a * a + b * b < 6: wide |= np.roll(pad, (a, b), (0, 1))
wide = wide[3:-3, 3:-3]; wide[0], wide[:, 0], wide[:, -1] = True, True, True
free = ~wide; seen = np.zeros_like(free); todo = [(int((-Y - 8 - y0) / STEP), nx // 2)]; seen[todo[0]] = True
while todo:
    j, i = todo.pop()
    for b, a in ((j + 1, i), (j - 1, i), (j, i + 1), (j, i - 1)):
        if 0 <= b < ny and 0 <= a < nx and free[b, a] and not seen[b, a]: seen[b, a] = True; todo.append((b, a))
print("outside", seen.sum() * STEP * STEP, "m2, up to the doors:", bool(seen[-4, nx // 2]))
from PIL import Image
Image.fromarray((seen * 150 + np.clip(h, 0, 1) * 100).astype(np.uint8)[::-1]).save(os.path.join(out, "walk.png"))
json.dump(dict(floor="building", rise=3.2, zones=[dict(cell="outside", x0=-20, x1=20, y0=-20, y1=20, h=40)], doors=[], items=items, see=[],
               grid=dict(street=not ALONE, x=x0, y=y0, step=STEP, nx=nx, ny=ny, free=base64.b64encode(np.packbits(seen, bitorder="little").tobytes()).decode(),
                         steps=dict(y0=round(float(y0 + STEP * min(j for j in range(ny) if y0 + STEP * j > -Y - 3 and h[j, nx // 2] > .05)), 2), y1=round(float(y0 + STEP * min(j for j in range(ny) if h[j, nx // 2] > P - .05)), 2)),
                         ramps=[[-15.9, -14.4, -Y - 2.64, -Y, .4, .4], [-14.4, -9.6, -Y - 1.32, -Y, .4, P], [-14.4, -9.6, -Y - 2.64, -Y - 1.32, .4, 0], [-9.6, -8.1, -Y - 1.32, -Y, P, P]])), open(os.path.join(out, "floor.json"), "w"))
print("BUILDING_DONE")
