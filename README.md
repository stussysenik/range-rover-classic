# Range Rover Classic LSE — Parametric Build

A true-millimetre 1995 LSE exists as 461 named Blender parts generated from Python.

**Reviewed 2026-11-27** · 2026-08-26 → 2026-11-16 · 6 commits

- **What it is** — A headless Blender 4.2 build of a 4-door Range Rover Classic LSE with Rover 4.2 V8, R380 and LT230.
- **Focus** — Getting period-correct chassis, drivetrain and body geometry out of numbers instead of hand-modelling.
- **Learning outcome** — Drive a procedural CAD pipeline from one dimension table and verify it with a numeric QC audit.
- **Innovation** — Every mesh comes from a reusable kernel and each build prints bounding-box checks against target millimetres before it renders.
- **Build** — 82 days, 6 commits

## Screenshots / evidence

![Hero three-quarter front render](renders/hero_34_front.png)
Capstone render from the headless build: Chawton White body over black trim.

## Run

```bash
/Applications/Blender.app/Contents/MacOS/Blender -b -P src/build.py          # build + QC + 9 renders
/Applications/Blender.app/Contents/MacOS/Blender -b -P src/probe.py          # extreme-part probe
```

## Details

- QC reports wheelbase 2745.0 mm against a 2745 target, width 1934 with mirrors and length 4788.
- `src/rrc/dims_lse.py` is the master millimetre table; assemblies cover chassis, axles, suspension, wheels, drivetrain, body, interior and bay.
