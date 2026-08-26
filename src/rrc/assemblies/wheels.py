import math
from .. import util, dims_lse as D

C = "WH_Wheels"
PI2 = math.pi / 2
PCD_R = 82.55


def build_wheel(tag, x, s):
    yc = D.TRACK / 2 * s
    wz = D.WC_Z
    face_y = yc + s * 83

    tire = util.tube(f"WH_{tag}_Tire", D.TIRE_DIA / 2, 205, D.TIRE_W, C, "rubber",
                     loc=(x, yc, wz), rot=(PI2 * s, 0, 0), n=56)
    md = tire.modifiers.new("bev", "BEVEL")
    md.width = util.m(38)
    md.segments = 5
    md.angle_limit = math.radians(16)
    util.apply_mods(tire)

    util.tube(f"WH_{tag}_Barrel", 196, 176, 178, C, "alu",
              loc=(x, yc, wz), rot=(PI2 * s, 0, 0), n=40)
    util.torus(f"WH_{tag}_LipOuter", 196, 9, C, "alu",
               loc=(x, face_y + s * 6, wz), rot=(PI2, 0, 0), nu=40, nv=10)
    util.torus(f"WH_{tag}_LipInner", 196, 9, C, "alu",
               loc=(x, yc - s * 89, wz), rot=(PI2, 0, 0), nu=40, nv=10)
    util.tube(f"WH_{tag}_FaceRing", 198, 92, 16, C, "alu",
              loc=(x, face_y, wz), rot=(PI2 * s, 0, 0), n=40)

    for k in range(5):
        phi = 1.2566 * k + 0.628
        cx, cz = x + 143 * math.cos(phi), wz + 143 * math.sin(phi)
        util.box(f"WH_{tag}_Spoke_{k}", (122, 26, 58), (cx, face_y + s * 2, cz),
                 C, "alu", rot=(0, -phi, 0))
    util.cyl(f"WH_{tag}_Hub", 88, 26, C, "alu",
             loc=(x, face_y + s * 8, wz), rot=(PI2 * s, 0, 0), n=32)
    util.sphere(f"WH_{tag}_Cap", 46, C, "alu",
                loc=(x, face_y + s * 20, wz), scale=(1, 0.45, 1))
    for k in range(5):
        ang = 1.2566 * k + 0.628
        util.cyl(f"WH_{tag}_Nut_{k}", 10, 24, C, "steel_bright",
                 loc=(x + PCD_R * math.cos(ang), face_y + s * 22, wz + PCD_R * math.sin(ang)),
                 rot=(PI2 * s, 0, 0), n=6)
    va = math.radians(205)
    util.cyl(f"WH_{tag}_Valve", 4, 26, C, "black_trim",
             loc=(x + 168 * math.cos(va), yc + s * 96, wz + 168 * math.sin(va)),
             rot=(PI2 * s, 0, 0), n=10)


def build_spare():
    S = "SP_Spare"
    util.tube("SP_Tire", D.TIRE_DIA / 2, 205, 200, S, "rubber",
              loc=(-1900, -430, 765), n=48)
    util.cyl("SP_RimDisc", 196, 40, S, "steel_dark", loc=(-1900, -430, 800), n=36)
    util.cyl("SP_HubFace", 90, 46, S, "alu", loc=(-1900, -430, 806), n=24)
    for k in range(5):
        ang = 1.2566 * k + 0.628
        util.cyl(f"SP_Nut_{k}", 11, 26, S, "steel_bright",
                 loc=(-1900 + 70 * math.cos(ang), -430 + 70 * math.sin(ang), 832), n=6)


def build_wheels():
    build_wheel("FR", D.FX, -1)
    build_wheel("FL", D.FX, 1)
    build_wheel("RR", D.RX, -1)
    build_wheel("RL", D.RX, 1)
    build_spare()
