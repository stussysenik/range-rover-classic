import math
import bmesh
import bpy
from mathutils import Vector

TAU = math.tau


def m(v):
    return v * 0.001


_coll_cache = {}


def coll(name, parent=None):
    if name in _coll_cache:
        return _coll_cache[name]
    c = bpy.data.collections.new(name)
    (parent or bpy.context.scene.collection).children.link(c)
    _coll_cache[name] = c
    return c


def finish_mesh(me):
    bm = bmesh.new()
    bm.from_mesh(me)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me)
    bm.free()


def mesh_obj(name, verts, faces, cname, mat=None, loc=(0, 0, 0), rot=(0, 0, 0)):
    me = bpy.data.meshes.new(name)
    me.from_pydata([tuple(m(c) for c in v) for v in verts], [], faces)
    me.validate()
    finish_mesh(me)
    ob = bpy.data.objects.new(name, me)
    ob.location = tuple(m(c) for c in loc)
    ob.rotation_euler = rot
    coll(cname).objects.link(ob)
    if mat:
        from . import materials

        materials.assign(ob, mat)
    return ob


_BOXV = [
    (-1, -1, -1), (1, -1, -1), (1, 1, -1), (-1, 1, -1),
    (-1, -1, 1), (1, -1, 1), (1, 1, 1), (-1, 1, 1),
]
_BOXF = [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)]


def box(name, dims, loc, cname, mat=None, rot=(0, 0, 0)):
    dx, dy, dz = dims
    verts = [(x * dx / 2, y * dy / 2, z * dz / 2) for x, y, z in _BOXV]
    return mesh_obj(name, verts, _BOXF, cname, mat, loc, rot)


def cyl(name, r, h, cname, mat=None, loc=(0, 0, 0), rot=(0, 0, 0), n=32, r2=None, caps=True):
    r2 = r if r2 is None else r2
    verts, faces = [], []
    for i in range(n):
        a = TAU * i / n
        verts.append((r * math.cos(a), r * math.sin(a), -h / 2))
    for i in range(n):
        a = TAU * i / n
        verts.append((r2 * math.cos(a), r2 * math.sin(a), h / 2))
    for i in range(n):
        j = (i + 1) % n
        faces.append((i, j, n + j, n + i))
    if caps:
        faces.append(tuple(range(n - 1, -1, -1)))
        faces.append(tuple(range(n, 2 * n)))
    return mesh_obj(name, verts, faces, cname, mat, loc, rot)


def tube(name, ro, ri, h, cname, mat=None, loc=(0, 0, 0), rot=(0, 0, 0), n=32):
    verts, faces = [], []

    def ring(rr, zz):
        return [(rr * math.cos(TAU * i / n), rr * math.sin(TAU * i / n), zz) for i in range(n)]

    o_lo, i_lo, i_hi, o_hi = ring(ro, -h / 2), ring(ri, -h / 2), ring(ri, h / 2), ring(ro, h / 2)
    verts = o_lo + i_lo + i_hi + o_hi
    k = lambda g, i: g * n + i
    for i in range(n):
        j = (i + 1) % n
        faces.append((k(0, i), k(0, j), k(3, j), k(3, i)))
        faces.append((k(1, j), k(1, i), k(2, i), k(2, j)))
        faces.append((k(0, i), k(1, i), k(1, j), k(0, j)))
        faces.append((k(3, j), k(2, j), k(2, i), k(3, i)))
    return mesh_obj(name, verts, faces, cname, mat, loc, rot)


def sphere(name, r, cname, mat=None, loc=(0, 0, 0), seg=24, rings=12, scale=(1, 1, 1)):
    verts, faces = [], []
    for j in range(1, rings):
        phi = math.pi * j / rings
        for i in range(seg):
            th = TAU * i / seg
            verts.append((
                r * math.sin(phi) * math.cos(th) * scale[0],
                r * math.sin(phi) * math.sin(th) * scale[1],
                r * math.cos(phi) * scale[2],
            ))
    top = len(verts)
    verts.append((0, 0, r * scale[2]))
    bot = len(verts)
    verts.append((0, 0, -r * scale[2]))
    for j in range(rings - 2):
        for i in range(seg):
            i2 = (i + 1) % seg
            faces.append((j * seg + i, j * seg + i2, (j + 1) * seg + i2, (j + 1) * seg + i))
    for i in range(seg):
        i2 = (i + 1) % seg
        faces.append((top, (rings - 2) * seg + i2, (rings - 2) * seg + i))
        faces.append((bot, i, i2))
    return mesh_obj(name, verts, faces, cname, mat, loc)


def torus(name, R, r, cname, mat=None, loc=(0, 0, 0), rot=(0, 0, 0), nu=48, nv=14):
    verts, faces = [], []
    for i in range(nu):
        u = TAU * i / nu
        cu, su = math.cos(u), math.sin(u)
        for j in range(nv):
            v = TAU * j / nv
            rr = R + r * math.cos(v)
            verts.append((rr * cu, rr * su, r * math.sin(v)))
    for i in range(nu):
        i2 = (i + 1) % nu
        for j in range(nv):
            j2 = (j + 1) % nv
            a, b, c, d = i * nv + j, i2 * nv + j, i2 * nv + j2, i * nv + j2
            faces.append((a, b, c, d))
    return mesh_obj(name, verts, faces, cname, mat, loc, rot)


def rod(name, p1, p2, r, cname, mat=None, n=16):
    p1v = Vector(tuple(m(c) for c in p1))
    p2v = Vector(tuple(m(c) for c in p2))
    d = p2v - p1v
    length_mm = d.length * 1000
    mid = ((p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2, (p1[2] + p2[2]) / 2)
    rot = d.to_track_quat("Z", "Y").to_euler()
    return cyl(name, r, length_mm, cname, mat, mid, (rot.x, rot.y, rot.z), n=n)


def tube_arc(name, ro, ri, h, cname, mat=None, loc=(0, 0, 0), rot=(0, 0, 0),
             a0=0.0, a1=360.0):
    steps = max(8, int((a1 - a0) / 5))
    angs = [math.radians(a0 + (a1 - a0) * i / steps) for i in range(steps + 1)]
    ring = lambda rr, zz: [(rr * math.cos(a), rr * math.sin(a), zz) for a in angs]
    o_lo, i_lo, i_hi, o_hi = ring(ro, -h / 2), ring(ri, -h / 2), ring(ri, h / 2), ring(ro, h / 2)
    verts = o_lo + i_lo + i_hi + o_hi
    k = lambda g, i: g * (steps + 1) + i
    faces = []
    for i in range(steps):
        j = i + 1
        faces.append((k(0, i), k(0, j), k(3, j), k(3, i)))
        faces.append((k(1, j), k(1, i), k(2, i), k(2, j)))
        faces.append((k(0, i), k(1, i), k(1, j), k(0, j)))
        faces.append((k(3, j), k(2, j), k(2, i), k(3, i)))
    return mesh_obj(name, verts, faces, cname, mat, loc, rot)


def coil(name, rc, h, wire_r, turns, cname, mat=None, loc=(0, 0, 0)):
    pts = []
    N = max(48, int(turns * 40))
    for i in range(N + 1):
        t = i / N
        a = t * turns * TAU
        pts.append((rc * math.cos(a), rc * math.sin(a), -h / 2 + t * h))
    cu = bpy.data.curves.new(name, "CURVE")
    cu.dimensions = "3D"
    sp = cu.splines.new("POLY")
    sp.points.add(len(pts) - 1)
    for i, p in enumerate(pts):
        sp.points[i].co = (m(p[0]), m(p[1]), m(p[2]), 1.0)
    cu.bevel_depth = m(wire_r)
    cu.bevel_resolution = 3
    cu.use_fill_caps = True
    tmp = bpy.data.objects.new(name + "_tmp", cu)
    tmpme = tmp.to_mesh()
    me = bpy.data.meshes.new(name)
    me.from_pydata(
        [tuple(v.co) for v in tmpme.vertices],
        [],
        [list(p.vertices) for p in tmpme.polygons],
    )
    tmp.to_mesh_clear()
    bpy.data.objects.remove(tmp)
    bpy.data.curves.remove(cu)
    me.validate()
    finish_mesh(me)
    ob = bpy.data.objects.new(name, me)
    ob.location = tuple(m(c) for c in loc)
    coll(cname).objects.link(ob)
    if mat:
        from . import materials

        materials.assign(ob, mat)
    return ob


def select_only(*obs):
    bpy.ops.object.select_all(action="DESELECT")
    for o in obs:
        o.select_set(True)
    if obs:
        bpy.context.view_layer.objects.active = obs[0]


def apply_mods(ob):
    select_only(ob)
    for md in list(ob.modifiers):
        try:
            bpy.ops.object.modifier_apply(modifier=md.name)
        except Exception as e:
            print(f"[modfail] {ob.name}:{md.name}: {e}")


def bevel_mod(ob, width_mm, segments=3, angle=35):
    md = ob.modifiers.new("bev", "BEVEL")
    md.width = m(width_mm)
    md.segments = segments
    md.angle_limit = math.radians(angle)
    md.harden_normals = False
    return md


def bool_cut(target, cutter):
    md = target.modifiers.new("cut", "BOOLEAN")
    md.operation = "DIFFERENCE"
    md.object = cutter
    md.solver = "EXACT"
    apply_mods(target)
    bpy.data.objects.remove(cutter, do_unlink=True)


def look_at(cam_ob, point_m):
    d = Vector(point_m) - cam_ob.location
    cam_ob.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()


def add_cam(name, loc_mm, look_mm, lens=50, ortho_scale_m=None):
    cd = bpy.data.cameras.new(name)
    if ortho_scale_m:
        cd.type = "ORTHO"
        cd.ortho_scale = ortho_scale_m
    else:
        cd.lens = lens
    ob = bpy.data.objects.new(name, cd)
    ob.location = tuple(m(c) for c in loc_mm)
    bpy.context.scene.collection.objects.link(ob)
    look_at(ob, tuple(m(c) for c in look_mm))
    return ob
