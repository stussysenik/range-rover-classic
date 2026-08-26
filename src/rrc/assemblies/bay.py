from .. import util

C = "EB_Bay"


def build_engine_bay():
    util.box("EB_RadiatorCore", (55, 880, 390), (2212, 0, 608), C, "grille_dark")
    util.box("EB_HeaderTank", (80, 130, 150), (2212, 350, 838), C, "alu")
    util.rod("EB_TopHose", (2185, -300, 800), (2105, -180, 700), 32, C, "black_trim")
    util.rod("EB_BottomHose", (2185, 260, 440), (2110, 150, 400), 34, C, "black_trim")
    util.box("EB_Airbox", (270, 330, 230), (2120, -430, 770), C, "black_trim")
    util.rod("EB_IntakeTube", (2085, -350, 850), (2020, -90, 905), 58, C, "black_trim")
    util.box("EB_Battery", (330, 190, 210), (640, 430, 845), C, "black_trim")
    util.box("EB_BatteryClamp", (350, 40, 24), (640, 430, 958), C, "zinc")
    util.cyl("EB_BrakeServo", 92, 185, C, "black_trim", loc=(660, -420, 880), rot=(0, 1.5708, 0), n=24)
    util.cyl("EB_MasterCylinder", 32, 230, C, "zinc", loc=(660, -300, 935), rot=(0, 1.5708, 0), n=16)
    util.cyl("EB_WasherBottle", 72, 210, C, "alu", loc=(700, 470, 800), n=20)
    util.cyl("EB_CoolantOverflow", 45, 160, C, "alu", loc=(760, 350, 820), n=16)
    util.box("EB_BulkheadInsul", (40, 1500, 480), (520, 0, 880), C, "black_trim")
    util.box("EB_FuseBox", (160, 220, 120), (620, 180, 990), C, "black_trim")


def build_underbody():
    util.box("UB_FuelTank", (720, 780, 290), (-1760, -180, 335), "UB_Under", "black_trim")
    for s in (1, -1):
        util.box(f"UB_TankStrap_{s}", (60, 800, 20), (-1760, -180 + s * 0, 480), "UB_Under", "zinc")
    util.rod("UB_FillerNeck", (-1560, -700, 500), (-1900, -860, 900), 30, "UB_Under", "zinc")
    util.box("UB_TransferGuard", (420, 380, 24), (565, 45, 392), "UB_Under", "steel_dark")
    util.box("UB_SteerGuard", (300, 300, 20), (1500, -480, 300), "UB_Under", "steel_dark")
