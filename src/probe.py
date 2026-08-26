import bpy
import os
import sys
from mathutils import Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
bpy.ops.wm.open_mainfile(filepath=os.path.join(os.getcwd(), "models", "LSE_v1.blend"))

rows = []
for ob in bpy.data.objects:
    if ob.type != "MESH":
        continue
    cs = [ob.matrix_world @ Vector(c) for c in ob.bound_box]
    rows.append((max(p.z for p in cs), min(p.z for p in cs),
                 max(p.y for p in cs), max(p.x for p in cs), ob.name))

rows.sort(reverse=True)
print("[probe] TOP max-Z:")
for r in rows[:6]:
    print(f"  {r[4]:<28} zmax={r[0]*1000:7.1f}")
print("[probe] TOP max-Y:")
rows.sort(key=lambda t: -t[2])
for r in rows[:6]:
    print(f"  {r[4]:<28} ymax={r[2]*1000:7.1f}")
print("[probe] TOP max-X:")
rows.sort(key=lambda t: -t[3])
for r in rows[:6]:
    print(f"  {r[4]:<28} xmax={r[3]*1000:7.1f}")

rows.sort(key=lambda t: t[1])
print("[probe] LOW min-Z:")
for r in rows[:6]:
    print(f"  {r[4]:<28} zmin={r[1]*1000:8.1f}")
