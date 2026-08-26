# Range Rover Classic LSE — Parametric Build

Procedurally generated 1:1 (true mm scale) Range Rover Classic LSE, 1995-96 spec,
built entirely from Python generators driven headless through Blender 4.2's bpy API.

## Build sheet
- Body: 4-door LSE, 108in wheelbase (2745 mm), Chawton White over black trim
- Engine: Rover 4.2L V8, Lucas 14CUX EFI plenum
- Gearbox: R380 5-speed manual (period LSE was auto-only; this is our spec) + LT230 transfer box
- Axles: Rover front (diff offset), Salisbury rear
- Suspension: coil springs all round, radius arms + Panhard front, trailing arms + A-bracket rear
- Brakes: discs all round, calipers straddling rotors visible through wheel spokes
- Wheels: 16in five-spoke alloys, 235/70HR16, 5x165.1 PCD

## Run
```bash
/Applications/Blender.app/Contents/MacOS/Blender -b -P src/build.py          # build + QC + 9 renders
/Applications/Blender.app/Contents/MacOS/Blender -b -P src/probe.py          # extreme-part probe
```
Output: `models/LSE_v1.blend`, `renders/*.png`, QC audit on stdout.

## Structure
```
src/rrc/dims_lse.py          master dimension table (mm)
src/rrc/util.py              mesh kernel: box/cyl/tube/tube_arc/sphere/torus/rod/coil/boolean
src/rrc/materials.py         material library (workbench + principled)
src/rrc/assemblies/          chassis, axles, suspension, wheels, drivetrain, body,
                             interior, bay (engine bay + underbody)
src/build.py                 orchestrator: build -> QC audit -> 9 inspection renders -> save .blend
src/probe.py                 bbox extremes probe on saved model
```

## QC (latest)
- Wheelbase 2745.0 (target 2745) — exact
- Width 1934 incl mirrors (target ~1930)
- Height 1689 (target ~1720 incl trim)
- Length 4788 (target ~4720)
- Parts: 461 individually named components across 11 assemblies

## Roadmap
- [ ] EEVEE/Cycles beauty passes with transmissive glass
- [ ] Door/bonnet/tailgate as separate openable panels (hinged)
- [ ] Full fastener pass (hex heads on visible bolts)
- [ ] STEP export bridge for CNC-destined mechanical parts
- [ ] LSE two-tone + wood dash + leather interior detail
