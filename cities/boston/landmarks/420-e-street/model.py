"""420 E Street, a low gabled logistics shed in the South Boston Seaport.

+X follows E Street to the northeast. The loading front faces -Y. The survey
gives the block and roof; panel, door and lamp details are our own design.
"""
from art import glass, metal, standing_seam, warm, lit, rectangle

PLACE = dict(name="420 E Street", at=[-71.045299, 42.341897], angle=49.06,
             group="detail", view=[4, -8, 3, 17.95, 54, -22],
             replace=[[0, 0, 145, 54]], detail=110)
L, W = 146.2, 54.9
EAVE, RIDGE = 9.25, 10.12
FLOOR = 1.15              # dock height, estimated
BAYS = 19                 # about 25 ft, the published column spacing
STEP = L/BAYS
SIDING = standing_seam("aab3b7")
ROOF = standing_seam("c3c9c7")
SEAM = "8d9696"
RED = "b2483f"
RIB = "8d989d"
DOOR = "dfe2de"
SEAL = "32383b"
CONCRETE = "b9b6ab"
CURB = "d9b44c"
DARK = glass("3d4a52")
# Order along E Street, in structural bays from the southwest corner.
DOCKS = (3, 4, 5, 6, 7, 10, 11.35, 12.05, 13.75, 14.6, 15.2, 15.8)
RAMPS = (8.05, 10.7, 12.9, 16.6)
ENTRIES = ((1.3, True), (.35, False), (4.5, False), (8.8, False),
           (17.35, False), (18.65, True))
TRAILERS = ((6, "e4e6e2"), (12.05, "e9e3d2"), (13.75, "dfe4e6"))


def slope(y):
    return RIDGE-(RIDGE-EAVE)*abs(y)/(W/2)


def shell(m):
    a, b = L/2, W/2
    m.quad((-a, -b, 0), (a, -b, 0), (a, -b, EAVE), (-a, -b, EAVE), SIDING)
    m.quad((a, b, 0), (-a, b, 0), (-a, b, EAVE), (a, b, EAVE), SIDING)
    for s in (-1, 1):
        y = b*s
        m.quad((s*a, -y, 0), (s*a, y, 0), (s*a, y, EAVE), (s*a, -y, EAVE), SIDING)
        m.tri((s*a, -y, EAVE), (s*a, y, EAVE), (s*a, 0, RIDGE), SIDING)
    e = .22
    m.quad((-a-e, -b-e, EAVE), (a+e, -b-e, EAVE), (a+e, 0, RIDGE), (-a-e, 0, RIDGE), ROOF)
    m.quad((a+e, b+e, EAVE), (-a-e, b+e, EAVE), (-a-e, 0, RIDGE), (a+e, 0, RIDGE), ROOF)


def trim(m, walls):
    # The 2023 orthophoto shows a reddish roof edge at the southwest gable only.
    for w, tint in ((walls[1], RIB), (walls[3], RED)):
        half = w.length/2
        for s in (0, 1):
            p, q = (0, half) if not s else (half, w.length)
            lo, hi = (EAVE, RIDGE) if not s else (RIDGE, EAVE)
            m.quad(w.pt(p, lo-.42, .24), w.pt(q, hi-.42, .24), w.pt(q, hi, .24), w.pt(p, lo, .24), tint)
        for s in (.16, w.length-.16):
            w.panel(s, 0, .32, EAVE-.3, RIB, .09)
    for w in (walls[0], walls[2]):
        w.panel(L/2, EAVE-.32, L+.4, .32, RIB, .24)


def roof(m):
    # Long lap seams and small stacks, placed by eye against the 2023 and 2025 orthophotos.
    for y in (-20.5, -13.7, -6.6, 6.9, 17.2):
        z = slope(y)+.035
        t = (RIDGE-EAVE)/(W/2)*.13*(1 if y < 0 else -1)
        m.quad((-L/2, y-.13, z-t), (L/2, y-.13, z-t), (L/2, y+.13, z+t), (-L/2, y+.13, z+t), SEAM)
    for i in range(9):
        x = -63+i*15.6
        for y, h in ((25.1, .8), (-17.6+(i % 3)*1.7, .55)):
            z = slope(y)-.05
            m.box(x+(0 if y > 0 else 5), y, z, .55, .55, h, metal("8b9698"), bottom=False)
            if m.detail:
                m.box(x+(0 if y > 0 else 5), y, z+h, .85, .85, .13, metal("737e81"))


def front(m, w):
    for d in DOCKS:
        s = d*STEP
        w.panel(s, FLOOR-.1, 3.5, 3.75, SEAL, .1)
        w.panel(s, FLOOR, 2.6, 3.0, DOOR, .16)
        if m.detail:
            for side in (-1, 1):
                w.box(s+side*1.55, FLOOR-.1, .38, .55, 3.6, SEAL, .3)
            w.box(s, FLOOR+3.25, 3.5, .65, .45, SEAL, .33)
            w.box(s, .55, 2.9, .3, .4, "24292b", .16)
            for k in (1, 2, 3):
                w.panel(s, FLOOR+k*.75, 2.6, .05, "aeb5b3", .18)
            w.panel(s, FLOOR+1.75, .75, .3, DARK, .19)
    for r in RAMPS:
        s, half, run = r*STEP, 2.0, 13.2
        w.panel(s, FLOOR, 3.7, 4.2, "c9cfcd", .12)
        lo = [w.pt(s-half, .06, run), w.pt(s+half, .06, run)]
        hi = [w.pt(s+half, FLOOR, .02), w.pt(s-half, FLOOR, .02)]
        m.quad(*lo, *hi, CONCRETE)
        for side in (-1, 1):
            p = s+side*half
            corners = [w.pt(p, .02, run), w.pt(p, .02, .02), w.pt(p, FLOOR+.3, .02), w.pt(p, .32, run)]
            m.quad(*corners, CONCRETE)
            m.quad(*corners[::-1], CONCRETE)
            m.quad(w.pt(p-.16, .33, run), w.pt(p+.16, .33, run),
                   w.pt(p+.16, FLOOR+.31, .02), w.pt(p-.16, FLOOR+.31, .02), CURB)
        if m.detail:
            for k in range(1, 6):
                w.panel(s, FLOOR+k*.7, 3.7, .055, "9fa9a9", .14)
    for d, main in ENTRIES:
        s = d*STEP
        w.box(s, 0, 4.2 if main else 2, 1.7, FLOOR, CONCRETE, .87)
        w.panel(s, FLOOR, 2.2 if main else 1.15, 2.4, warm("53585a") if main else "7b878b", .1)
        if m.detail:
            out = 2.7 if main else 2.15
            for k in range(5):
                h = FLOOR*(5-k)/6
                w.box(s, 0, 1.6, .3, h, CONCRETE, 1.87+k*.3)
            for side in (-1, 1):
                x = s+side*(1.95 if main else .92)
                m.rail([w.pt(x, FLOOR+1, .15), w.pt(x, FLOOR+1, 1.7), w.pt(x, 1, out+.6)], .04, "596467", 4)
                m.beam(w.pt(x, FLOOR, 1.7), w.pt(x, FLOOR+1, 1.7), .04, "596467", 4)
    for s, tint in TRAILERS:
        x = s*STEP
        w.box(x, 1.1, 2.55, 12.2, 2.75, tint, 6.95)
        if m.detail:
            for out in (9.7, 11):
                w.box(x, .04, 2.4, .95, .95, "292e30", out)
            w.box(x, .1, 1.6, .2, 1, "626b6e", 3.6)
    for i in range(2, BAYS, 4):
        s = i*STEP+.4
        w.box(s, 5.35, .65, .35, .28, lit("ffd7a0"), .24)
        m.light(*w.xy(s, 2.8), 2.2, 7, "ffc78e")


def build(m):
    shell(m)
    walls = m.walls(rectangle(0, 0, L, W))
    trim(m, walls)
    roof(m)
    front(m, walls[0])
    # Rear vent hoods, noted on the parking-permit site plan.
    for s in (18, 33, 48):
        walls[2].box(s, 4.3, 2.4, 1, 1.2, metal("929da1"), .52)
    # Panel joints over the frame, plus the gable posts.
    if m.detail:
        for w, n in ((walls[0], BAYS), (walls[2], BAYS), (walls[1], 7), (walls[3], 7)):
            for i in range(1, n):
                w.box(i*w.length/n, 0, .17, .14, EAVE-.35, RIB, .06, top=False)
        walls[2].panel(L/2, .05, L, .55, CONCRETE, .05)
    # Northeast gable: plain service doors toward the vehicle lot.
    for s in (9, 24, 39):
        walls[1].panel(s, .1, 1.15, 2.3, "7b878b", .09)
