# SESSION

## Decisions
- Spec: 1995-96 LSE body, 4.2 V8 + R380 manual (factory LSE was auto-only; owner spec overrides)
- Pipeline: parametric bpy generators, headless Blender, render-inspect-fix loop, git per green cycle
- Axis: +X front, +Y left, Z up; origin mid-wheelbase at ground plane; all authoring in mm
- Aesthetic: flat-shaded solids (CAD/machined look) — intentional, matches CNC-inspection use

## Iteration log
- v1: kernel + 6 assemblies, 351 parts. Defects found by render inspection: tub loft missing side
  walls (open ribbon), tires solid (buried rims), bonnet floating.
- v2: tub walls closed via triangulated side polygons, tire->annulus, arch cladding arcs replace
  full tori (were piercing ground plane), bumper caps inboard, tailpipe shortened, arch radius
  460->435, rub strip segmented around arches, windshield narrowed + A-pillars, bonnet rot SIGN
  fixed (Ry sign error: -5.4 raised the nose; +5.4 correct), D-pillars added.
- v3: interior (dash, wheel, 4 seats, console, load floor), engine bay dress-up (radiator,
  header tank, hoses, airbox + intake, battery, servo + master, washer/overflow bottles, bulkhead
  insulation, fuse box), underbody (fuel tank + straps + filler neck, transfer/steer guards),
  in-cabin spare wheel, panel shutlines (doors, bonnet sides, tailgate). 461 parts.

## Bugs worth remembering
- matrix_world is stale until depsgraph update — QC must call view_layer.update() before measuring
  (antenna/tail-lamps measured at local origin, phantom -215mm zmin)
- _dir_cyl receives mm points like every builder; do NOT multiply length by 1000
- Ry(+theta) sends +Z toward +X: bonnet/windshield rake signs all derive from this
