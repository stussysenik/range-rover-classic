WB = 2745
TRACK = 1490
TIRE_DIA = 735
TIRE_W = 235
RIM_DIA = 406
RIM_W = 180
OVERALL_L = 4720
OVERALL_H = 1720
AXLE_Z = 390
WC_Z = TIRE_DIA / 2
FX = WB / 2
RX = -WB / 2

RAIL_Y = 480
RAIL_Z = 430
RAIL_SEC = (130, 70)
CHASSIS_FRONT = 2180
CHASSIS_REAR = -2150

FRONT_DIFF_OFF_Y = -160
REAR_DIFF_OFF_Y = -60

SPRING_R = 95
SPRING_WIRE = 17

SILL_Z = 470
BELT_Z = 1080
ROOF_Z = 1680
NOSE_X = 2260
TAIL_X = -2170
BODY_HW_MAX = 890

PROFILE = [
    (2260, 470),
    (2260, 700),
    (2140, 860),
    (560, 1010),
    (500, 1080),
    (-1380, 1080),
    (-2160, 1080),
    (-2170, 760),
    (-2170, 470),
]
HW_STATIONS = [2260, 1500, 0, -1500, -2170]
HW_VALUES = [845, 880, 890, 885, 875]

ARCH_R = 435


def hw_at(x):
    xs = HW_STATIONS
    vals = HW_VALUES
    if x >= xs[0]:
        return vals[0]
    if x <= xs[-1]:
        return vals[-1]
    for i in range(len(xs) - 1):
        if xs[i] >= x >= xs[i + 1]:
            t = (xs[i] - x) / (xs[i] - xs[i + 1])
            return vals[i] + t * (vals[i + 1] - vals[i])
    return vals[1]
