"""python3 _shared/tools/check_item.py ITEM_DIR
Mesh, overlap and GLB checks for one finished item. Prints problems, then PASS or FAIL."""
import bpy, bmesh, sys, os, json, struct
from mathutils.bvhtree import BVHTree
d = os.path.abspath(sys.argv[1]); key = os.path.basename(d)
bpy.ops.wm.open_mainfile(filepath=os.path.join(d, key + ".blend"))
objs = [o for o in bpy.data.collections[key].all_objects if o.type == "MESH"]
bad, warn, tris, trees = [], [], 0, {}
for o in objs:
    me = o.data
    bm = bmesh.new(); bm.from_mesh(me)
    nm = sum(1 for e in bm.edges if len(e.link_faces) > 2)
    op = sum(1 for e in bm.edges if len(e.link_faces) == 1)
    zero = sum(1 for f in bm.faces if f.calc_area() < 1e-11)
    loose = sum(1 for v in bm.verts if not v.link_faces)
    vol = bm.calc_volume(signed=True)
    if nm or zero or loose: bad.append(f"{o.name}: non-manifold {nm}, zero-area {zero}, loose {loose}")
    if op: warn.append(f"{o.name}: {op} open edges (fine only for a flat sheet)")
    if not op and vol < -1e-9: bad.append(f"{o.name}: inside out (volume {vol:.6f})")
    if any(abs(s - 1) > 1e-5 for s in o.scale): bad.append(f"{o.name}: scale not applied")
    if not me.uv_layers or me.uv_layers[0].name != "UVMap": bad.append(f"{o.name}: no UVMap")
    if any(m is None for m in me.materials) or not me.materials: bad.append(f"{o.name}: missing material")
    bm.transform(o.matrix_world)
    trees[o.name] = (BVHTree.FromBMesh(bm, epsilon=-0.0002), bm)
    tris += sum(len(f.verts) - 2 for f in bm.faces)
# coplanar faces of two parts lying on each other flicker in a browser
names = list(trees)
co = []
for i, a in enumerate(names):
    for b in names[i + 1:]:
        A, B = trees[a], trees[b]
        n = 0; area = 0
        for x, y in A[0].overlap(B[0]):
            A[1].faces.ensure_lookup_table(); B[1].faces.ensure_lookup_table()
            f, g = A[1].faces[x], B[1].faces[y]
            if f.normal.dot(g.normal) > .9995 and abs((f.verts[0].co - g.verts[0].co).dot(f.normal)) < 2e-4:
                n += 1; area += min(f.calc_area(), g.calc_area())
        if area > 1e-4: co.append(f"{a} / {b}: {n} coplanar face pairs, {area*1e4:.1f} cm2")
bad += co
raw = open(os.path.join(d, key + ".glb"), "rb").read()
j = json.loads(raw[20:20 + struct.unpack("<I", raw[12:16])[0]])
mb = len(raw) / 1e6
if mb > 4: bad.append(f"GLB {mb:.1f} MB, over 4")
if tris > 300000: bad.append(f"{tris} triangles, over 300k")
nodes = [n["name"] for n in j["nodes"]]
if {"backdrop", "key", "fill"} & set(nodes) or "cameras" in j or "KHR_lights_punctual" in j.get("extensionsUsed", []): bad.append("studio objects in the GLB")
if len(j["scenes"][0]["nodes"]) != 1: bad.append("more than one root")
lo = min(v.co.z for t in trees.values() for v in t[1].verts)
if abs(lo) > .002: warn.append(f"lowest point is z={lo:.4f} (items stand on 0, wall and ceiling items may not)")
for w in warn: print("note:", w)
for b in bad: print("PROBLEM:", b)
print(f"{'FAIL' if bad else 'PASS'} {key}: {len(objs)} parts, {tris} triangles, {mb:.2f} MB, {len(j.get('materials', []))} materials, "
      f"{len(j.get('images', []))} textures")
sys.stdout.flush(); os._exit(1 if bad else 0)
