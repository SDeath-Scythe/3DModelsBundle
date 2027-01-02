"""Small flat lettering for labels and signs."""
from hotelkit import *


def letters(name, text, size, root, m, loc=(0, 0, 0), wrap=None, rot=(90, 0, 0), spacing=1.1, flat=False, res=3, **k):
    """A line of text as a thin sheet, centred on loc and facing -Y. wrap = radius of an upright bottle that it bends around (loc is the bottle's axis).
    flat = lying down, facing up. res = smoothness of the curves, 12 for big letters."""
    cu = bpy.data.curves.new(name, "FONT"); cu.body = text
    if k.get("font"): cu.font = bpy.data.fonts.load(k["font"], check_existing=True)
    cu.size = size; cu.align_x = "CENTER"; cu.align_y = "CENTER"; cu.space_character = spacing; cu.resolution_u = res
    tmp = bpy.data.objects.new("tmp", cu); bpy.context.scene.collection.objects.link(tmp)
    me = bpy.data.meshes.new_from_object(tmp.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    bm = bmesh.new(); bm.from_mesh(me); bpy.data.objects.remove(tmp); bpy.data.meshes.remove(me)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-6); bmesh.ops.dissolve_degenerate(bm, edges=bm.edges, dist=1e-6)
    bmesh.ops.triangulate(bm, faces=bm.faces)
    bad = [f for f in bm.faces if f.calc_area() < 1e-10]
    if bad: bmesh.ops.delete(bm, geom=bad, context="FACES")
    if wrap:
        for v in bm.verts: t = v.co.x / wrap; v.co = Vector((wrap * math.sin(t), -wrap * math.cos(t), v.co.y))
    elif not flat:
        for v in bm.verts: v.co = Vector((v.co.x, 0, v.co.y))
    f = max(bm.faces, key=lambda f: f.calc_area()); f.normal_update()
    want = Vector((0, 0, 1)) if flat else Vector((0, -1, 0))
    if f.normal.dot(want) < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces)
    box_uv(bm)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(m)
    return link(bpy.data.objects.new(name, me), root, loc, None, k.get("parent"))


def one(o):
    """Give a digit 1 its flag: the font draws it as a bare stroke, which reads as a capital I."""
    z = [v.co.z for v in o.data.vertices]; z0, h = min(z), max(z) - min(z); bm = bmesh.new()
    bm.faces.new([bm.verts.new((x * h, 0, z0 + t * h)) for x, t in ((-.048, 0), (.096, 0), (.096, 1), (-.008, 1), (-.200, .87), (-.200, .73), (-.048, .83))])
    bm.normal_update(); bmesh.ops.triangulate(bm, faces=bm.faces); box_uv(bm); bm.to_mesh(o.data); bm.free()
