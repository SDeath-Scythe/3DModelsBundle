"""Shared parts for the outside of a building: wall sections, windows and stone.

A facade section stands on z = 0. Its outer face is on y = 0 and looks towards -Y, and the wall goes back from it.
Ledges, frames and panels stand out in front of y = 0. One floor is FL high, so sections stack and sit side by side.
"""
from hotelkit import *

FL = 3.20                                # one floor
T = .25                                  # wall thickness

cream = lambda: mat("render_cream", "#e4d3b3", .88, normal="paint_n.jpg", nstr=.35)
white = lambda: mat("render_white", "#efede7", .80, normal="paint_n.jpg", nstr=.25)
grey = lambda: mat("render_grey", "#a2a1a1", .85, normal="paint_n.jpg", nstr=.35)
blue = lambda: mat("glass_blue", "#1f63b4", .07, metal=.65)
dark = lambda: mat("metal_dark", "#31363c", .40, metal=.6)
silver = lambda: mat("metal_silver", "#cfcfce", .24, metal=1)
granite = lambda: mat("granite_dark", "#ffffff", .16, tex="granite_dark.jpg", coat=.3)


def wall(name, w, h, root, m, holes=(), y0=0, y1=T, z0=0, x=0, uv=1.2):
    """Wall section with rectangular openings: holes = [(x0, x1, z0, z1), ...]. No rounding, so a row of sections shows no joints."""
    xs = sorted({x - w / 2, x + w / 2, *[round(v, 5) for q in holes for v in q[:2]]})
    zs = sorted({z0, z0 + h, *[round(v, 5) for q in holes for v in q[2:]]})
    out = [(i, k) for i in range(len(xs) - 1) for k in range(len(zs) - 1)
           if any(q[0] < (xs[i] + xs[i + 1]) / 2 < q[1] and q[2] < (zs[k] + zs[k + 1]) / 2 < q[3] for q in holes)]
    return slab(name, xs, zs, y0, y1, root, m, out, bevel=0, uv=uv, grain="z")


def frame(name, x0, x1, z0, z1, b, y0, y1, root, m, bevel=.004, **k):
    """Picture frame bar all round the inside of a rectangle."""
    return slab(name, [x0, x0 + b, x1 - b, x1], [z0, z0 + b, z1 - b, z1], y0, y1, root, m, [(1, 1)], bevel=bevel, uv=1.2, **k)


def window(prefix, x0, x1, z0, z1, root, nx=1, nz=1, y=.12, b=.045, parent=None, glass=None, metal=None):
    """Frame, dividing bars and one pane, set y back in an opening. The frame goes 2 mm into the wall, so no light shows round it."""
    g, m, e = glass or blue(), metal or dark(), -.002
    x0, x1, z0, z1 = x0 + e, x1 - e, z0 + e, z1 - e
    frame(f"{prefix}_frame", x0, x1, z0, z1, b, y, y + .07, root, m, parent=parent)
    for i in range(1, nx):
        c = x0 + (x1 - x0) * i / nx
        box(f"{prefix}_bar_v{i}", (.035, .05, z1 - z0 - 2 * b), (c, y + .034, (z0 + z1) / 2), root, m, bevel=.003, parent=parent)
    for k in range(1, nz):
        c = z0 + (z1 - z0) * k / nz
        box(f"{prefix}_bar_h{k}", (x1 - x0 - 2 * b, .044, .035), ((x0 + x1) / 2, y + .034, c), root, m, bevel=.003, parent=parent)
    box(f"{prefix}_glass", (x1 - x0 - 2 * b + .012, .012, z1 - z0 - 2 * b + .012), ((x0 + x1) / 2, y + .040, (z0 + z1) / 2), root, g, bevel=0, parent=parent)


def cut(ob, shapes, y0, y1):
    """Cut shapes ([(x, z), ...] outlines) right through a wall."""
    bm = bmesh.new()
    for s in shapes: bm_prism(bm, s, y0, y1)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); box_uv(bm, 1.2)
    me = bpy.data.meshes.new("cutter"); bm.to_mesh(me); bm.free()
    c = bpy.data.objects.new("cutter", me); bpy.context.scene.collection.objects.link(c)
    b = ob.modifiers.new("cut", "BOOLEAN"); b.object, b.operation, b.solver = c, "DIFFERENCE", "EXACT"
    mats = list(ob.data.materials)
    apply_mods(ob); bpy.data.objects.remove(c)
    ob.data.materials.clear()
    for m in mats: ob.data.materials.append(m)
    ob.data.polygons.foreach_set("material_index", [0] * len(ob.data.polygons))
    ob.data.shade_smooth(); ob.data.set_sharp_from_angle(angle=math.radians(35))
    return ob


def arch(x0, x1, z0, z1, n=10):
    """Outline of a slit with a flat foot and a round top."""
    r, c = (x1 - x0) / 2, (x0 + x1) / 2
    return [(x0, z0), (x1, z0)] + [(c + r * math.cos(math.pi * i / n), z1 - r + r * math.sin(math.pi * i / n)) for i in range(n + 1)]
