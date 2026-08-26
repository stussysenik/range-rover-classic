import math
from .. import util, dims_lse as D

C = "AX_Axles"
PI2 = math.pi / 2


def _hub_end(ax, s, tag, disc_r, hub_r, y_hub, y_disc, y_ball):
    util.sphere(f"AX_{tag}_SwivelBall_{s}", 95, C, "cast_alu",
                loc=(ax, s * y_ball, D.AXLE_Z), scale=(0.95, 1.15, 0.95))
    util.cyl(f"AX_{tag}_StubAxle_{s}", 38, 120, C, "steel_bright",
             loc=(ax, s * (y_ball + 52), D.AXLE_Z), rot=(PI2 * s, 0, 0))
    util.cyl(f"AX_{tag}_HubFlange_{s}", hub_r, 26, C, "cast_alu",
             loc=(ax, s * y_hub, D.AXLE_Z), rot=(PI2 * s, 0, 0))
    util.cyl(f"AX_{tag}_BrakeDisc_{s}", disc_r, 24, C, "brake_disc",
             loc=(ax, s * y_disc, D.AXLE_Z), rot=(PI2 * s, 0, 0), n=40)
    util.box(f"AX_{tag}_Caliper_{s}", (100, 62, 175), (ax + 72, s * y_disc, D.AXLE_Z + 82), C, "cast_alu")


def _studs_ring(ax, s, tag, y, pcdr):
    for k in range(5):
        ang = 1.2566 * k + 0.628
        util.cyl(f"AX_{tag}_WheelStud_{s}_{k}", 9, 26, C, "steel_bright",
                 loc=(ax + pcdr * math.cos(ang), s * (y + 12), D.AXLE_Z + pcdr * math.sin(ang)),
                 rot=(PI2 * s, 0, 0))


def build_axles():
    util.cyl("AX_F_Tube", 45, D.TRACK, C, "steel_dark", loc=(D.FX, 0, D.AXLE_Z), rot=(PI2, 0, 0), n=28)
    util.sphere("AX_F_DiffHousing", 115, C, "cast_alu",
                loc=(D.FX, D.FRONT_DIFF_OFF_Y, D.AXLE_Z), scale=(1.15, 1.0, 0.95))
    util.cyl("AX_F_DiffInputFlange", 55, 30, C, "steel_bright",
             loc=(D.FX + 138, D.FRONT_DIFF_OFF_Y, D.AXLE_Z), rot=(0, PI2, 0))
    _hub_end(D.FX, 1, "F", 142, 108, 712, 668, 610)
    _hub_end(D.FX, -1, "F", 142, 108, 712, 668, 610)
    _studs_ring(D.FX, 1, "F", 725, 70)
    _studs_ring(D.FX, -1, "F", 725, 70)

    util.cyl("AX_R_Tube", 52, D.TRACK, C, "steel_dark", loc=(D.RX, 0, D.AXLE_Z), rot=(PI2, 0, 0), n=28)
    util.sphere("AX_R_Pumpkin", 135, C, "cast_alu",
                loc=(D.RX, D.REAR_DIFF_OFF_Y, D.AXLE_Z), scale=(1.2, 1.0, 1.0))
    util.cyl("AX_R_DiffInputFlange", 60, 30, C, "steel_bright",
             loc=(D.RX + 168, D.REAR_DIFF_OFF_Y, D.AXLE_Z), rot=(0, PI2, 0))
    util.cyl("AX_R_DiffCover", 128, 16, C, "cast_alu",
             loc=(D.RX - 172, D.REAR_DIFF_OFF_Y, D.AXLE_Z), rot=(0, PI2, 0))
    _hub_end(D.RX, 1, "R", 150, 112, 712, 664, 610)
    _hub_end(D.RX, -1, "R", 150, 112, 712, 664, 610)
    _studs_ring(D.RX, 1, "R", 725, 74)
    _studs_ring(D.RX, -1, "R", 725, 74)
