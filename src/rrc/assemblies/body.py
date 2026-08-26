import math
from .. import util, dims_lse as D

C_SHELL = "BD_Shell"
C_GLASS = "BD_Glass"
C_TRIM = "BD_Trim"


def build_tub():
    P = D.PROFILE
    verts = []
    for (x, z) in P:
        hw = D.hw_at(x)
        verts.append((x, hw, z))
        verts.append((x, -hw, z))
    faces = []
    n = len(P)
    for i in range(n):
        j = (i + 1) % n
        faces.append((2 * i, 2 * j, 2 * j + 1, 2 * i + 1))
    for i in range(1, n - 1):
        faces.append((0, 2 * i, 2 * (i + 1)))
        faces.append((1, 2 * i + 1, 2 * (i + 1) + 1))
    tub = util.mesh_obj("BD_Tub", verts, faces, C_SHELL, "paint_white")
    util.bevel_mod(tub, 20, 3, 30)
    util.apply_mods(tub)
    for ax in (D.FX, D.RX):
        cutter = util.cyl(f"_cut_{ax}", D.ARCH_R, 2600, C_TRIM, loc=(ax, 0, D.WC_Z),
                          rot=(math.pi / 2, 0, 0), n=48)
        util.bool_cut(tub, cutter)


def build_opening_skin():
    hood = util.box("BD_Bonnet", (1585, 1660, 50), (1360, 0, 957), C_SHELL, "paint_white",
                    rot=(0, math.radians(5.4), 0))
    util.bevel_mod(hood, 14, 3, 30)
    util.apply_mods(hood)
    util.box("BD_CowlVent", (95, 1310, 18), (548, 0, 1024), C_TRIM, "black_trim")
    roof = util.box("BD_Roof", (1615, 1465, 42), (-628, 0, 1668), C_SHELL, "paint_white")
    util.bevel_mod(roof, 16, 3, 30)
    util.apply_mods(roof)
    util.box("BD_CabinCore", (1590, 1400, 560), (-500, 0, 1358), C_TRIM, "black_trim")
    util.box("BD_RoofSpoiler", (165, 1460, 55), (-1505, 0, 1612), C_SHELL, "paint_white",
             rot=(0, math.radians(-10), 0))


def build_glazing():
    util.box("BD_Windshield", (24, 1440, 680), (340, 0, 1365), C_GLASS, "glass",
             rot=(0, math.radians(-29.3), 0))
    for s, sd in ((1, "L"), (-1, "R")):
        util.box(f"BD_APillar_{sd}", (30, 64, 700), (340, s * 738, 1365), C_SHELL, "paint_white",
                 rot=(0, math.radians(-29.3), 0))
    util.box("BD_RearGlass", (24, 1680, 880), (-1780, 0, 1405), C_GLASS, "glass",
             rot=(0, math.radians(55), 0))
    for s, sd in ((1, "L"), (-1, "R")):
        util.box(f"BD_DPillar_{sd}", (30, 70, 900), (-1780, s * 842, 1405), C_SHELL, "paint_white",
                 rot=(0, math.radians(55), 0))
    for s, sd in ((1, "L"), (-1, "R")):
        util.box(f"BD_SideGlass_{sd}", (1690, 16, 430), (-490, s * 884, 1355), C_GLASS, "glass")
        for px, tag in ((320, "A"), (-95, "B"), (-1195, "C")):
            util.box(f"BD_Pillar_{tag}_{sd}", (64, 22, 445), (px, s * 892, 1352), C_SHELL, "paint_white")


def build_front_details():
    util.box("BD_GrilleRecess", (26, 930, 192), (2256, 0, 560), C_TRIM, "grille_dark")
    for zi, z in enumerate((505, 560, 615)):
        util.box(f"BD_GrilleSlat_{zi}", (14, 880, 26), (2266, 0, z), C_TRIM, "alu")
    util.sphere("BD_Badge", 55, C_TRIM, "alu", loc=(2274, 0, 668), scale=(0.22, 1.35, 0.85))
    for s, sd in ((1, "L"), (-1, "R")):
        util.box(f"BD_LampPanel_{sd}", (30, 370, 172), (2258, s * 565, 642), C_TRIM, "black_trim")
        util.box(f"BD_Headlamp_{sd}", (16, 305, 122), (2270, s * 565, 658), C_GLASS, "lamp_optic")
        util.box(f"BD_Indicator_{sd}", (16, 305, 42), (2270, s * 565, 562), C_GLASS, "amber_lens")
        util.box(f"BD_Wiper_{sd}", (520, 24, 18), (525, s * 300, 1044), C_TRIM, "black_trim",
                 rot=(0, 0, math.radians(20 * s)))
    bp = util.box("BD_BumperF", (120, 1840, 130), (2330, 0, 545), C_SHELL, "paint_white")
    util.bevel_mod(bp, 18, 3, 30)
    util.apply_mods(bp)
    for s in (1, -1):
        util.box(f"BD_BumperF_Cap_{s}", (46, 110, 122), (2330, s * 880, 545), C_TRIM, "black_trim")
    util.box("BD_PlateF", (16, 520, 130), (2386, 0, 545), C_TRIM, "plate_front")


def build_rear_details():
    br = util.box("BD_BumperR", (120, 1840, 130), (-2334, 0, 545), C_SHELL, "paint_white")
    util.bevel_mod(br, 18, 3, 30)
    util.apply_mods(br)
    for s in (1, -1):
        util.box(f"BD_BumperR_Cap_{s}", (46, 110, 122), (-2334, s * 880, 545), C_TRIM, "black_trim")
        util.box(f"BD_TailLamp_{sd_s(s)}", (42, 245, 152), (-2178, s * 700, 902), C_GLASS, "red_lens")
        util.box(f"BD_ReverseLens_{sd_s(s)}", (20, 120, 60), (-2180, s * 480, 882), C_GLASS, "amber_lens")
    util.box("BD_TailgateHandle", (205, 62, 52), (-2176, 0, 1012), C_TRIM, "black_trim")
    util.box("BD_PlateR", (20, 520, 130), (-2184, 0, 880), C_TRIM, "plate_rear")


def sd_s(s):
    return "L" if s > 0 else "R"


def build_side_details():
    segs = ((1985, 310), (0, 1830), (-1985, 310))
    for s, sd in ((1, "L"), (-1, "R")):
        for i, (cx, ln) in enumerate(segs):
            util.box(f"BD_RubStrip_{sd}_{i}", (ln, 26, 62), (cx, s * 892, 622), C_TRIM, "black_trim")
        for hx in ("F", "R"):
            hx_x = 350 if hx == "F" else -150
            util.box(f"BD_DoorHandle_{hx}_{sd}", (152, 34, 42), (hx_x, s * 892, 1032), C_TRIM, "black_trim")
        util.rod(f"BD_MirrorArm_{sd}", (430, s * 812, 1160), (430, s * 905, 1172), 9, C_TRIM, "black_trim")
        util.box(f"BD_MirrorBody_{sd}", (192, 62, 116), (430, s * 936, 1172), C_TRIM, "black_trim")
        util.box(f"BD_MirrorGlass_{sd}", (6, 52, 94), (332, s * 936, 1172), C_GLASS, "glass")
        util.tube_arc(f"BD_ArchTrim_F_{sd}", D.ARCH_R + 14, D.ARCH_R - 28, 26, C_TRIM, "black_trim",
                      loc=(D.FX, s * 886, D.WC_Z), rot=(math.pi / 2, 0, 0), a0=-15, a1=195)
        util.tube_arc(f"BD_ArchTrim_R_{sd}", D.ARCH_R + 14, D.ARCH_R - 28, 26, C_TRIM, "black_trim",
                      loc=(D.RX, s * 886, D.WC_Z), rot=(math.pi / 2, 0, 0), a0=-15, a1=195)
    util.cyl("BD_FuelFiller", 58, 16, C_TRIM, "alu", loc=(-1980, -888, 962), rot=(0, math.pi / 2, 0), n=26)
    util.cyl("BD_Antenna", 5, 430, C_TRIM, "black_trim", loc=(2050, -800, 1245), n=10)


def build_shutlines():
    for s, sd in ((1, "L"), (-1, "R")):
        for i, dx in enumerate((-60, -1160)):
            util.box(f"BD_DoorShut_{i}_{sd}", (16, 10, 600), (dx, s * 884, 780), C_TRIM, "black_trim")
        util.box(f"BD_BonnetShutSide_{sd}", (1560, 12, 10), (1360, s * 822, 949), C_TRIM,
                 "black_trim", rot=(0, math.radians(5.4), 0))
    util.box("BD_TailgateShutTop", (14, 1660, 18), (-2158, 0, 1132), C_TRIM, "black_trim")
    for s in (1, -1):
        util.box(f"BD_TailgateShutSide_{s}", (16, 14, 430), (-2158, s * 862, 905), C_TRIM, "black_trim")


def build_body():
    build_tub()
    build_opening_skin()
    build_glazing()
    build_front_details()
    build_rear_details()
    build_side_details()
    build_shutlines()
