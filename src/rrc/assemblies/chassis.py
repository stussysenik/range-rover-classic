import math
from .. import util, dims_lse as D

C = "CH_Chassis"


def build_chassis():
    util.box("CH_Rail_L", ((D.CHASSIS_FRONT - D.CHASSIS_REAR), D.RAIL_SEC[1], D.RAIL_SEC[0]),
             (15, D.RAIL_Y, D.RAIL_Z), C, "steel_dark")
    util.box("CH_Rail_R", ((D.CHASSIS_FRONT - D.CHASSIS_REAR), D.RAIL_SEC[1], D.RAIL_SEC[0]),
             (15, -D.RAIL_Y, D.RAIL_Z), C, "steel_dark")
    for s, nm in ((1, "L"), (-1, "R")):
        util.box(f"CH_RailHorn_F_{nm}", (790, D.RAIL_SEC[1], D.RAIL_SEC[0]),
                 (1795, s * (D.RAIL_Y + 22), D.RAIL_Z), C, "steel_dark",
                 rot=(0, 0, math.radians(-3 * s)))
    for i, x in enumerate((1950, 1050, 150, -1750, -2080)):
        util.box(f"CH_Xmember_{i}", (130, 2 * D.RAIL_Y + 70, 90), (x, 0, D.RAIL_Z), C, "steel_dark")
    for i, x in enumerate((1900, 900, 300, -700, -1500, -2030)):
        for s, nm in ((1, "L"), (-1, "R")):
            util.box(f"CH_BodyMount_{i}{nm}", (85, 95, 60), (x, s * (D.RAIL_Y + 45), D.RAIL_Z + 95), C, "black_trim")
    util.box("CH_SteeringBox", (185, 165, 175), (1650, -(D.RAIL_Y + 62), 448), C, "steel_dark")
    for ax, nm in ((D.FX, "F"), (D.RX, "R")):
        for s, sd in ((1, "L"), (-1, "R")):
            util.cyl(f"CH_BumpStop_{nm}{sd}", 68, 115, C, "rubber",
                     loc=(ax + 60 * (1 if nm == "F" else -1), s * 560, 512), r2=34, n=20)
    util.box("CH_TowHitch", (210, 130, 150), (-2210, 0, 375), C, "steel_dark")
    util.rod("CH_TowNeck", (-2160, 0, 390), (-2320, 0, 420), 30, C, "steel_dark")
