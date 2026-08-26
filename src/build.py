import bpy
import os
import sys
import math
from bmesh import new as bm_new
from mathutils import Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from rrc import materials, util
from rrc import dims_lse as D
from rrc.assemblies import chassis, axles, suspension, wheels, drivetrain, body, interior, bay, interior, bay

ARGS = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
OUT = ARGS[0] if ARGS else "renders"

VIEWS = [
    ("hero_34_front", dict(loc=(5300, -4700, 1900), look=(0, 0, 750), lens=42), []),
    ("side_ortho", dict(loc=(0, -8000, 850), look=(0, 0, 850), ortho=5.4), []),
    ("top_ortho", dict(loc=(0, 0, 9000), look=(0, 0, 0), ortho=5.4), []),
    ("front_ortho", dict(loc=(8600, 0, 950), look=(0, 0, 950), ortho=2.8), []),
    ("rear_34", dict(loc=(-5000, 4700, 2000), look=(0, 0, 800), lens=42), []),
    ("engine_bay_reveal", dict(loc=(2900, -1900, 2700), look=(1700, 0, 750), lens=38),
     ["BD_Shell", "BD_Glass", "BD_Trim"]),
    ("chassis_bare_side", dict(loc=(0, -8000, 700), look=(0, 0, 700), ortho=5.4),
     ["BD_Shell", "BD_Glass", "BD_Trim", "DT_Drivetrain", "WH_Wheels",
      "IN_Interior", "EB_Bay", "UB_Under", "SP_Spare"]),
    ("underbody_ortho", dict(loc=(0, 0, -8000), look=(0, 0, 0), ortho=5.4), []),
    ("fl_corner_closeup", dict(loc=(2500, -2400, 1300), look=(1400, -745, 430), lens=45), []),
]

BODY_COLL = ["BD_Shell", "BD_Glass", "BD_Trim"]


def tryset(o, k, v):
    try:
        setattr(o, k, v)
        return True
    except Exception:
        return False


def setup_scene():
    sc = bpy.context.scene
    sc.unit_settings.system = "METRIC"
    sc.unit_settings.scale_length = 1.0
    sc.render.engine = "BLENDER_WORKBENCH"
    sc.render.resolution_x = 1440
    sc.render.resolution_y = 1080
    sh = sc.display.shading
    tryset(sh, "light", "STUDIO")
    tryset(sh, "color_type", "MATERIAL")
    tryset(sh, "show_cavity", True)
    tryset(sh, "cavity_type", "BOTH")
    tryset(sh, "show_shadows", True)


def set_hidden(names, state):
    for n in names:
        if n in bpy.data.collections:
            bpy.data.collections[n].hide_render = state


def render_views():
    sc = bpy.context.scene
    os.makedirs(OUT, exist_ok=True)
    for name, spec, hide in VIEWS:
        cam = util.add_cam(f"CAM_{name}", spec["loc"], spec["look"],
                           lens=spec.get("lens", 50), ortho_scale_m=spec.get("ortho"))
        sc.camera = cam
        set_hidden(hide, True)
        sc.render.filepath = os.path.join(os.getcwd(), OUT, f"{name}.png")
        bpy.ops.render.render(write_still=True)
        set_hidden(hide, False)
        print(f"[render] {name}")


def qc_audit():
    bpy.context.view_layer.update()
    xs, ys, zs = [], [], []
    zext = []
    wheel_x = {}
    counts = {}
    nonmanifold = []
    for ob in bpy.data.objects:
        if ob.type != "MESH":
            continue
        top = ob.users_collection[0].name if ob.users_collection else "?"
        counts[top] = counts.get(top, 0) + 1
        cs = [ob.matrix_world @ Vector(c) for c in ob.bound_box]
        ozmin = min(p.z for p in cs)
        ozmax = max(p.z for p in cs)
        zext.append((ozmax, ozmin, ob.name))
        for w in cs:
            xs.append(w.x)
            ys.append(w.y)
            zs.append(w.z)
        if ob.name.startswith("WH_") and ob.name.endswith("_Hub"):
            key = ob.name.split("_")[1]
            wheel_x[key] = ob.location.x
        bm = bm_new()
        bm.from_mesh(ob.data)
        bad = sum(1 for e in bm.edges if not e.is_manifold)
        bm.free()
        if bad > 0:
            nonmanifold.append((ob.name, bad))
    L = (max(xs) - min(xs)) * 1000
    W = (max(ys) - min(ys)) * 1000
    H = (max(zs) - min(zs)) * 1000
    print("[QC] ---- DIMENSIONAL AUDIT (mm) ----")
    print(f"[QC] Length      {L:8.1f}  target ~4720 (bumper-to-bumper)")
    print(f"[QC] Width       {W:8.1f}  target ~1815 (+mirrors ~1930)")
    print(f"[QC] Height      {H:8.1f}  target ~1720")
    fx = max(wheel_x.get(k, 0) for k in ("FR", "FL")) * 1000
    rxv = min(wheel_x.get(k, 0) for k in ("RR", "RL")) * 1000
    print(f"[QC] Wheelbase   {fx - rxv:8.1f}  target {D.WB}")
    zext.sort(key=lambda t: -t[0])
    print("[QC] Highest parts:")
    for zmax, _, nm in zext[:3]:
        print(f"[QC]   {nm:<28} zmax={zmax * 1000:7.1f}")
    zext.sort(key=lambda t: t[1])
    print("[QC] Lowest parts:")
    for _, zmin, nm in zext[:3]:
        print(f"[QC]   {nm:<28} zmin={zmin * 1000:7.1f}")
    total = sum(counts.values())
    print(f"[QC] Parts total: {total}")
    for k in sorted(counts):
        print(f"[QC]   {k:<16} {counts[k]}")
    nm = sorted(nonmanifold, key=lambda t: -t[1])[:8]
    if nm:
        print("[QC] Non-manifold edge hotspots (informational):")
        for nmame, cnt in nm:
            print(f"[QC]   {nmame}: {cnt}")


def main():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    materials.init()
    setup_scene()
    chassis.build_chassis()
    axles.build_axles()
    suspension.build_suspension()
    wheels.build_wheels()
    drivetrain.build_drivetrain()
    body.build_body()
    interior.build_interior()
    bay.build_engine_bay()
    bay.build_underbody()
    interior.build_interior()
    bay.build_engine_bay()
    bay.build_underbody()
    qc_audit()
    render_views()
    os.makedirs("models", exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(os.getcwd(), "models", "LSE_v1.blend"))
    print("[done] saved models/LSE_v1.blend")


main()
