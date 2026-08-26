import math
from .. import util, dims_lse as D

C = "SU_Suspension"


def _damper(name, p1, p2):
    util.tube(f"{name}_Body", 27, 20, 260, C, "steel_dark", loc=(
        p1[0] + (p2[0] - p1[0]) * 0.3, p1[1] + (p2[1] - p1[1]) * 0.3,
        p1[2] + (p2[2] - p1[2]) * 0.3))
    util.rod(f"{name}_Shaft", (
        p1[0] + (p2[0] - p1[0]) * 0.42, p1[1] + (p2[1] - p1[1]) * 0.42,
        p1[2] + (p2[2] - p1[2]) * 0.42), p2, 11, C, "steel_bright")
    for t, pt in ((0, p1), (1, p2)):
        mid = tuple(p1[i] + (p2[i] - p1[i]) * t for i in range(3))
        util.torus(f"{name}_Eye{'A' if t == 0 else 'B'}", 24, 9, C, "steel_dark",
                   loc=mid, rot=(1.5708, 0, 0), nu=20, nv=10)


def build_suspension():
    for s, sd in ((1, "L"), (-1, "R")):
        util.coil(f"SU_CoilF_{sd}", D.SPRING_R, 360, D.SPRING_WIRE, 6.2, C, "steel_dark",
                  loc=(D.FX - 40, s * 585, 618))
        util.box(f"SU_TowerF_{sd}", (150, 170, 50), (D.FX - 40, s * 585, 755), C, "steel_dark")
        util.cyl(f"SU_SeatF_{sd}", 100, 12, C, "steel_dark",
                 loc=(D.FX - 40, s * 585, 447), n=28)
        _damper(f"SU_DamperF_{sd}", (D.FX + 95, s * 470, 350), (D.FX + 40, s * 520, 720))

        util.coil(f"SU_CoilR_{sd}", 100, 370, D.SPRING_WIRE, 6.4, C, "steel_dark",
                  loc=(D.RX - 40, s * 600, 630))
        util.box(f"SU_TowerR_{sd}", (160, 175, 50), (D.RX - 40, s * 600, 762), C, "steel_dark")
        util.cyl(f"SU_SeatR_{sd}", 105, 12, C, "steel_dark",
                 loc=(D.RX - 40, s * 600, 454), n=28)
        _damper(f"SU_DamperR_{sd}", (D.RX - 95, s * 480, 340), (D.RX - 30, s * 540, 700))

        p_a = (D.FX - 20, s * 560, 350)
        p_c = (D.FX - 720, s * 480, 400)
        yaw = math.atan2(p_c[1] - p_a[1], p_c[0] - p_a[0])
        util.box(f"SU_RadiusArmF_{sd}", (700, 72, 62),
                 ((p_a[0] + p_c[0]) / 2, (p_a[1] + p_c[1]) / 2, (p_a[2] + p_c[2]) / 2),
                 C, "steel_dark", rot=(0, 0, yaw))
        util.cyl(f"SU_RadiusArmBushF_{sd}", 46, 85, C, "rubber",
                 loc=p_c, rot=(0, math.pi / 2 * 0 + math.radians(90) if False else 0, yaw + math.pi / 2), n=20)
        util.sphere(f"SU_RadiusArmBossF_{sd}", 52, C, "cast_alu", loc=p_a)

        p_t1 = (D.RX + 30, s * 560, 340)
        p_t2 = (D.RX + 590, s * 500, 380)
        yaw_t = math.atan2(p_t2[1] - p_t1[1], p_t2[0] - p_t1[0])
        util.box(f"SU_TrailingArmR_{sd}", (565, 70, 56),
                 ((p_t1[0] + p_t2[0]) / 2, (p_t1[1] + p_t2[1]) / 2, (p_t1[2] + p_t2[2]) / 2),
                 C, "steel_dark", rot=(0, 0, yaw_t))

        util.rod(f"SU_PanhardF_{sd}", (D.FX - 60, s * 560, 500), (D.FX, -s * 520, 470), 16, C, "steel_dark")
        util.rod(f"SU_PanhardR_{sd}", (D.RX + 60, s * 560, 505), (D.RX, -s * 540, 470), 16, C, "steel_dark")

        util.rod(f"SU_ARBFrontLink_{sd}", (D.FX + 180, s * 520, 380), (D.FX + 140, s * 560, 330), 8, C, "zinc")

    util.cyl("SU_ARBFront_Bar", 13, 1040, C, "steel_dark", loc=(D.FX + 180, 0, 380), rot=(math.pi / 2, 0, 0), n=18)

    util.cyl("SU_ABktPivot", 55, 130, C, "cast_alu", loc=(D.RX - 560, 0, 330), rot=(math.pi / 2, 0, 0), n=22)
    for s in (1, -1):
        util.rod(f"SU_ABracketArm_{s}", (D.RX - 160, s * 120, 360), (D.RX - 560, 0, 330), 21, C, "steel_dark")

    util.rod("SU_TrackRod", (D.FX + 90, -640, 320), (D.FX + 90, 640, 320), 16, C, "steel_dark")
    for s in (1, -1):
        util.sphere(f"SU_TrackRodBall_{s}", 26, C, "cast_alu", loc=(D.FX + 90, s * 640, 320))
    util.box("SU_DropArm", (150, 52, 44), (1565, -558, 388), C, "steel_dark", rot=(0, 0, math.radians(28)))
    util.rod("SU_DragLink", (1520, -565, 362), (D.FX + 90, -640, 320), 16, C, "steel_dark")
    util.sphere("SU_DragLinkBall_Box", 26, C, "cast_alu", loc=(1520, -565, 362))
