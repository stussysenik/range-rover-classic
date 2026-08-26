from .. import util

C = "IN_Interior"


def build_interior():
    util.box("IN_Dash", (230, 1520, 230), (330, 0, 1150), C, "black_trim")
    util.box("IN_DashTop", (260, 1540, 40), (345, 0, 1272), C, "black_trim")
    util.cyl("IN_SteeringColumn", 30, 260, C, "black_trim", loc=(430, -370, 1130),
             rot=(0, 1.1345, 0), n=14)
    util.torus("IN_SteeringWheel", 190, 22, C, "black_trim",
               loc=(540, -370, 1215), rot=(0, 1.1345, 0), nu=36, nv=12)
    util.sphere("IN_WheelHubCap", 40, C, "black_trim", loc=(556, -370, 1228))
    util.box("IN_CenterConsole", (420, 260, 180), (60, 0, 830), C, "black_trim")
    util.cyl("IN_GearLeverInt", 12, 220, C, "steel_bright", loc=(40, -60, 940),
             rot=(0, 0.25, 0), n=10)
    util.sphere("IN_GearKnobInt", 30, C, "black_trim", loc=(66, -30, 1055))
    util.box("IN_HandbrakeInt", (60, 40, 160), (30, 120, 900), C, "black_trim", rot=(0.3, 0, 0))
    for row, (sx, bx) in enumerate(((60, 60), (-640, -640))):
        for s, sd in ((1, "L"), (-1, "R")):
            util.box(f"IN_SeatBase_R{row}_{sd}", (520, 520, 130), (sx, s * 380, 745), C, "black_trim")
            util.box(f"IN_SeatBack_R{row}_{sd}", (140, 520, 560), (bx - 190, s * 380, 1055), C,
                     "black_trim", rot=(0, 0.21, 0))
            util.box(f"IN_HeadRest_R{row}_{sd}", (110, 260, 150), (bx - 248, s * 380, 1385), C,
                     "black_trim", rot=(0, 0.21, 0))
    util.box("IN_LoadFloor", (900, 1500, 40), (-1700, 0, 640), C, "black_trim")
    util.box("IN_RearBulkTrim", (60, 1500, 380), (-2120, 0, 850), C, "black_trim")
