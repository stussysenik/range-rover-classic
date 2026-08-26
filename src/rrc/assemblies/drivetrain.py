import math
from mathutils import Vector
from .. import util

C = "DT_Drivetrain"
PI2 = math.pi / 2


def _dir_cyl(name, p1, p2, r, mat):
    d = Vector((p2[0] - p1[0], p2[1] - p1[1], p2[2] - p1[2]))
    ln = d.length
    q = d.to_track_quat("Z", "Y").to_euler()
    util.cyl(name, r, ln, C, mat,
             loc=((p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2, (p1[2] + p2[2]) / 2),
             rot=(q.x, q.y, q.z), n=18)


def build_engine():
    util.box("DT_V8_Block", (620, 560, 290), (1780, 0, 560), C, "alu")
    util.box("DT_V8_Sump", (500, 430, 170), (1830, 0, 330), C, "cast_alu")
    for s, sd in ((1, "L"), (-1, "R")):
        rx = math.radians(-45 * s)
        util.box(f"DT_V8_Bank_{sd}", (560, 230, 170), (1780, s * 175, 760), C, "alu", rot=(rx, 0, 0))
        util.box(f"DT_V8_ValveCover_{sd}", (500, 210, 36), (1780, s * 218, 846), C, "steel_bright", rot=(rx, 0, 0))
        for k in range(2):
            util.box(f"DT_V8_CoverRib_{sd}_{k}", (430, 16, 10),
                     (1780, s * (188 + 56 * k), 866), C, "steel_bright", rot=(rx, 0, 0))
        util.box(f"DT_V8_ExhLog_{sd}", (430, 82, 72), (1810, s * 332, 700), C, "cast_alu", rot=(rx, 0, 0))
        for k in range(4):
            util.cyl(f"DT_V8_ExhStub_{sd}_{k}", 20, 74, C, "cast_alu",
                     loc=(1655 + 100 * k, s * 372, 690), rot=(math.radians(-45 * s), 0, 0), n=14)
    util.box("DT_Plenum", (400, 300, 110), (1770, 0, 905), C, "cast_alu")
    util.box("DT_PlenumLid", (410, 310, 16), (1770, 0, 966), C, "alu")
    for i, x in enumerate((1620, 1710, 1800, 1890)):
        for s in (1, -1):
            util.box(f"DT_Runner_{i}_{s}", (70, 44, 48), (x, s * 118, 938), C, "alu")
            util.cyl(f"DT_Injector_{i}_{s}", 8, 42, C, "copper_fuel",
                     loc=(x, s * 118, 974), n=10)
    for s in (1, -1):
        util.rod(f"DT_FuelRail_{'L' if s > 0 else 'R'}", (1600, s * 152, 955), (1910, s * 152, 955), 7, C, "zinc")
    util.cyl("DT_ThrottleBody", 52, 70, C, "alu", loc=(2005, 0, 905), rot=(0, PI2, 0))
    util.cyl("DT_Distributor", 44, 64, C, "black_trim", loc=(1502, 0, 874), rot=(0, math.radians(-15), 0))
    util.sphere("DT_DistCap", 40, C, "black_trim", loc=(1490, 0, 905))
    util.rod("DT_Dipstick", (1560, 120, 520), (1610, 195, 715), 4, C, "zinc")
    util.cyl("DT_OilFiller", 32, 18, C, "black_trim", loc=(1700, -230, 900), rot=(math.radians(-45), 0, 0), n=18)
    util.cyl("DT_Alternator", 68, 95, C, "alu", loc=(2062, -245, 640), rot=(0, PI2, 0))
    util.cyl("DT_AltPulley", 48, 20, C, "steel_dark", loc=(2122, -245, 640), rot=(0, PI2, 0))
    util.cyl("DT_PSPump", 55, 70, C, "alu", loc=(2062, 245, 660), rot=(0, PI2, 0))
    util.cyl("DT_CrankDamper", 88, 42, C, "steel_bright", loc=(2111, 0, 560), rot=(0, PI2, 0))
    util.cyl("DT_WaterPumpSnout", 45, 62, C, "cast_alu", loc=(2120, 0, 660), rot=(0, PI2, 0))
    util.cyl("DT_Fan", 225, 22, C, "steel_dark", loc=(2148, 0, 560), rot=(0, PI2, 0), n=40)
    for k in range(6):
        th = 1.047 * k
        util.box(f"DT_FanBlade_{k}", (13, 132, 62), (2148, 148 * math.cos(th), 560 + 148 * math.sin(th)),
                 C, "steel_dark", rot=(th, 0, 0))
    for s in (1, -1):
        util.box(f"DT_EngineMount_{s}", (70, 92, 82), (1490, s * 262, 548), C, "rubber")


def build_gearbox():
    util.cyl("DT_Bellhousing", 225, 190, C, "cast_alu", loc=(1375, 0, 560), rot=(0, PI2, 0), r2=280, n=36)
    util.cyl("DT_Starter", 46, 230, C, "steel_dark", loc=(1378, -208, 468), rot=(0, PI2, 0))
    util.box("DT_R380", (560, 235, 255), (1000, 0, 565), C, "cast_alu")
    util.box("DT_R380_Turret", (135, 155, 85), (790, 0, 728), C, "cast_alu")
    util.rod("DT_GearLever", (790, 0, 762), (762, 62, 902), 9, C, "steel_bright")
    util.sphere("DT_GearKnob", 28, C, "black_trim", loc=(758, 70, 912))
    util.box("DT_LT230", (310, 330, 315), (565, 45, 560), C, "cast_alu")
    util.cyl("DT_LT230_InputFlange", 62, 16, C, "steel_bright", loc=(726, 45, 560), rot=(0, PI2, 0), n=24)
    util.cyl("DT_LT230_FrontOutputFlange", 58, 16, C, "steel_bright", loc=(400, 152, 545), rot=(0, PI2, 0), n=24)
    util.cyl("DT_LT230_RearOutputFlange", 58, 16, C, "steel_bright", loc=(400, 62, 552), rot=(0, PI2, 0), n=24)
    util.cyl("DT_HandbrakeDrum", 105, 78, C, "steel_dark", loc=(412, -98, 552), rot=(0, PI2, 0), n=28)
    util.box("DT_GB_Xmember", (120, 1000, 80), (560, 0, 428), C, "steel_dark")
    for s in (1, -1):
        util.box(f"DT_GB_Mount_{s}", (62, 84, 52), (560, s * 62, 506), C, "rubber")


def build_props():
    for tag, p1, p2 in (
        ("Rear", (400, 62, 552), (-1197, -60, 390)),
        ("Front", (400, 152, 545), (1512, -160, 390)),
    ):
        util.sphere(f"DT_PropUJ_{tag}_T", 44, C, "cast_alu", loc=p1)
        util.sphere(f"DT_PropUJ_{tag}_D", 44, C, "cast_alu", loc=p2)
        _dir_cyl(f"DT_PropTube_{tag}", p1, p2, 36, "steel_dark")
        mid1 = tuple(p1[i] + (p2[i] - p1[i]) * 0.18 for i in range(3))
        mid2 = tuple(p1[i] + (p2[i] - p1[i]) * 0.52 for i in range(3))
        _dir_cyl(f"DT_PropSlip_{tag}", mid1, mid2, 47, "cast_alu")


def build_exhaust():
    _dir_cyl("DT_DownpipeL", (1465, 338, 618), (1408, 330, 428), 38, "cast_alu")
    _dir_cyl("DT_PipeToCat", (1408, 330, 428), (1168, 330, 392), 40, "steel_dark")
    util.box("DT_Catalyst", (430, 242, 152), (950, 330, 382), C, "alu")
    _dir_cyl("DT_PipeMid", (732, 330, 378), (-388, 325, 336), 42, "steel_dark")
    util.box("DT_Muffler", (520, 256, 176), (-650, 322, 332), C, "steel_dark")
    util.box("DT_Resonator", (365, 202, 146), (-1250, 322, 330), C, "steel_dark")
    _dir_cyl("DT_TailPipe", (-1432, 322, 328), (-2260, 592, 272), 42, "steel_dark")
    _dir_cyl("DT_ExhaustTip", (-2260, 592, 272), (-2350, 618, 262), 25, "steel_bright")
    _dir_cyl("DT_DownpipeR", (1465, -338, 618), (1420, -330, 418), 36, "cast_alu")
    _dir_cyl("DT_CrossoverStub", (1420, -330, 418), (1332, -262, 376), 34, "steel_dark")


def build_drivetrain():
    build_engine()
    build_gearbox()
    build_props()
    build_exhaust()
