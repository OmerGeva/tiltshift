"""One Beacon Street. Deep brown precast grid, two louvred plant floors, radio mast.

Local +X faces Tremont Street and +Y faces Pemberton Square. The plan, roof
levels and cooling yard come from the city survey. Storey heights, reveals and
fittings are estimates set by the counted floors.
"""
from math import pi
from art import glass, lit, metal, rectangle, warm, window

PLACE = dict(name="One Beacon Street", at=[-71.0608387, 42.3584463], angle=-12.9,
             group="tower", order=18, view=[0, 0, 80, 17.2, 62, -38], detail=58,
             anchor=[0, 0, 156], replace=[[0, 0, 60, 39]])

L, D, TOP = 65.25, 43.9, 154.76
STONE = "9c7d73"
SILL = "b09388"
CAP = "a38379"
JOINT = "6d5048"
SOFFIT = "5f4943"
PANE = glass("3d4a55")
MULLION = metal("2b3035")
LOUVRE = metal("353434")
BLADE = metal("4b4846")
ROOF = "d5d3cb"
STEEL = metal("8b929a")
RUST = "8a5648"
RED, WHITE = "c9503f", "e8e4dc"

REVEAL = .95            # window plane behind the face of the frame
BAND = 1.5              # spandrel depth
RISE = 3.85
LOBBY = 9.6
MID = LOBBY + 10*RISE   # plant floor, twelfth level
UPPER = MID + 6.3
PLANT = UPPER + 22*RISE
CROWN = PLANT + 7.8

LONG = [L/7]*7
SHORT = [12.5, 9.45, 9.45, 12.5]


def stations(widths):
    out = [0]
    for w in widths:
        out.append(out[-1]+w)
    return out


def chance(*key):
    n = 2166136261
    for k in key:
        n = ((n ^ (k+17))*16777619) & 0xffffffff
        n ^= n >> 13
    return (n*2654435761 & 0xffffffff) >> 16


def band(m, w, z):
    """One precast spandrel with a sloping sill and a shadowed underside."""
    a, b = 0, w.length
    k = REVEAL
    m.quad(w.pt(a, z), w.pt(b, z), w.pt(b, z+BAND-.28), w.pt(a, z+BAND-.28), STONE)
    m.quad(w.pt(a, z+BAND-.28), w.pt(b, z+BAND-.28),
           w.pt(b-k, z+BAND, -k), w.pt(a+k, z+BAND, -k), SILL)
    if m.detail:
        m.quad(w.pt(a+k, z, -k), w.pt(b-k, z, -k), w.pt(b, z), w.pt(a, z), SOFFIT)


def shaft(m):
    m.prism(rectangle(0, 0, L-2*REVEAL, D-2*REVEAL), LOBBY, CROWN, PANE, cap=False)
    floors = [LOBBY+i*RISE for i in range(10)] + [UPPER+i*RISE for i in range(22)]
    for side, w in enumerate(m.walls(rectangle(0, 0, L, D))):
        bays = LONG if side % 2 == 0 else SHORT
        marks = stations(bays)
        for z in [*floors, MID, PLANT]:
            band(m, w, z)
        # Piers stand a little proud, so each spandrel ends against one.
        for i, s in enumerate(marks):
            corner = i in (0, len(bays))
            wide = 1.25 if corner else 1.0
            at = wide/2 if i == 0 else w.length-wide/2 if corner else s
            deep = REVEAL+.1
            w.box(at, 0, wide, deep, CROWN, STONE, out=.1-deep/2, top=False)
            if m.detail and not corner:
                w.panel(at, LOBBY, .15, TOP-LOBBY, JOINT, .135)
        for i, span in enumerate(bays):
            left, clear = marks[i]+.7, span-1.4
            mid = marks[i]+span/2
            for z, h in ((MID, UPPER-MID), (PLANT, CROWN-PLANT)):
                w.panel(mid, z+BAND, span-.8, h-BAND, LOUVRE, .06-REVEAL)
                if m.detail:
                    for j in range(9):
                        w.panel(left+clear*(j+.5)/9, z+BAND, .16, h-BAND, BLADE, .1-REVEAL)
            panes = 8 if span > 11 else 6
            step = clear/panes
            if m.detail:
                for j in range(1, panes):
                    for z, h in ((LOBBY, MID-LOBBY), (UPPER, PLANT-UPPER)):
                        w.panel(left+j*step, z, .11, h, MULLION, .09-REVEAL)
            for f, z in enumerate(floors):
                k = chance(side, i, f)
                if k % 100 < 17:
                    n = 1 + (k >> 7) % 3
                    j = (k >> 9) % (panes-n+1)
                    tint = ("f3cf98", "e8c79b", "d9d8c8")[(k >> 5) % 3]
                    w.panel(left+(j+n/2)*step, z+BAND+.12, n*step-.16, RISE-BAND-.3,
                            window(tint), .045-REVEAL)
                elif m.detail and k % 100 < 44:
                    # Drawn blinds are pale by day and stay dark at night.
                    n = 1 + (k >> 8) % 3
                    j = (k >> 9) % (panes-n+1)
                    drop = .8 + (k >> 6) % 3*.55
                    w.panel(left+(j+n/2)*step, z+RISE-.06-drop, n*step-.12, drop,
                            glass("8f8b82" if k & 16 else "71736f"), .045-REVEAL)


def ground(m):
    """Freestanding piers around a glazed two-storey lobby set under the tower."""
    m.cap(rectangle(0, 0, L-2*REVEAL, D-2*REVEAL)[::-1], LOBBY, SOFFIT)
    # The west half backs onto rising ground and holds the service rooms.
    m.prism(rectangle(-17.5, 0, 26, 35.5), 0, LOBBY, "8f6e62", cap=False)
    hall = rectangle(12, 0, 33, 35.5)
    m.prism(hall, 0, LOBBY, glass("5b7079"), cap=False)
    for side, w in enumerate(m.walls(hall)):
        if side == 3:
            continue
        n = 7 if side % 2 == 0 else 8
        step = w.length/n
        for i in range(n):
            if chance(side, i, 91) % 5 < 2:
                sill = -1.6 if side == 1 else .3
                w.panel((i+.5)*step, sill, step-.3, 5.1-sill, warm("c9ac84"), .05)
            if m.detail:
                w.panel(i*step+.09, 0, .18, LOBBY, MULLION, .1)
        w.panel(w.length/2, 5.2, w.length, .4, MULLION, .13)
    # The rebuilt entrance comes forward to the Beacon Street piers.
    m.box(9.32, -19.5, 0, 17.4, 3.9, 5.1, glass("7d949c"), top="8d8a84", bottom=False)
    m.box(9.32, -20, 5.1, 18.4, 5, .45, metal("55504d"))
    if m.detail:
        for i in range(9):
            m.box(1+i*2.08, -21.48, 0, .12, .12, 5.1, MULLION, top=False, bottom=False)
        for x in (4.7, 9.32, 14):
            m.box(x, -21.5, 0, 2.6, .1, 3, warm("e2c496"), top=False, bottom=False)
        for x in (4.7, 14):
            m.light(x, -22.5, 1, 6, "ffcf96")
        for y in (-12, 0, 12):
            m.light(30.2, y, .4, 6, "ffcf96")


def roof(m):
    west, inner, half = -29.5, -14.2, 19.1
    outer = rectangle(0, 0, L, D)
    m.sides(outer, CROWN, outer, TOP, CAP)
    yard = [(west, -half), (inner, -half), (inner, half), (west, half)]
    m.cap(outer, TOP, ROOF, holes=[yard[::-1]])
    m.sides(yard[::-1], 149, yard[::-1], TOP, "77615a")
    m.cap(yard, 149, "555250")
    for w in m.walls(outer):
        w.panel(w.length/2, CROWN-.02, w.length, .22, JOINT, .03)
    lip = rectangle(0, 0, L-.5, D-.5)
    for w in m.walls(lip):
        w.box(w.length/2, TOP, w.length, .5, .42, "c2a497")
    # Cooling towers fill the sunken yard to just below the roof.
    m.box(-23.8, -2.9, 149, 10.5, 29.4, 5.2, "a08478", bottom=False)
    m.box(-23.7, 16.1, 149, 7.95, 3.55, 5.2, "b9bcb8", bottom=False)
    n = 16 if m.detail else 8
    for i in range(4):
        y = -13.9+i*7.33
        m.column(-23.8, y, 154.2, 2.55, .75, STEEL, n, cap="2f3335")
        if m.detail:
            m.column(-23.8, y, 154.95, .5, .22, STEEL, 8)
            for a in range(3):
                m.box(-23.8, y, 154.98, 4.7, .3, .07, STEEL, a*pi/3, bottom=False)
            m.box(-17.4, y, 152.6, 2.4, .5, .5, STEEL)
            m.box(-23.8, y+3.66, 154.2, 10.5, .14, .12, RUST, bottom=False)
    if m.detail:
        for x in (-26.6, -24.7, -22.7, -20.8):
            m.column(x, 16.1, 154.2, .8, .3, STEEL, 10, cap="34393b")
        # Track for the window-washing rig, with short ties across it.
        x, y, c = 29.8, 19.1, 2.2
        track = [(-x+c, -y), (x-c, -y), (x, -y+c), (x, y-c), (x-c, y),
                 (-x+c, y), (-x, y-c), (-x, -y+c)]
        for inset in (0, 1.35):
            path = [(px*(1-inset/x), py*(1-inset/y)) for px, py in track]
            for w in m.walls(path):
                w.box(w.length/2, TOP+.12, w.length, .16, .2, RUST)
        for i in range(17):
            for s in (-1, 1):
                m.box(-26.4+i*3.3, s*18.45, TOP, .16, 1.6, .16, RUST, bottom=False)
        for i in range(11):
            m.box(29.1, -16.5+i*3.3, TOP, 1.6, .16, .16, RUST, bottom=False)
    # The rig rests in the north-east part of the roof.
    m.box(11, 9, TOP+.5, 2.6, 6.5, 1.5, RUST)
    m.beam((11, 11, TOP+2), (11, 18.5, TOP+3.6), .28, RUST, 4)
    if m.detail:
        for dx in (-1, 1):
            m.beam((11+dx, 6.4, TOP+2), (11, 11.5, TOP+3.4), .14, RUST, 4)
            m.box(11+dx, 9, TOP, .3, 6, .5, STEEL)
        m.box(2.5, 15.5, TOP, 2.2, 1.9, 1.1, "8b6b52")
        m.box(-4.5, 10, TOP, 2, 3, .35, STEEL)
        m.box(-6.5, 16, TOP, 1, 1.2, .5, STEEL)


def mast(m):
    """Red and white lattice over a splayed base, ending in a slender pole."""
    x, y = -2, -5.5
    levels = [(0, 3.7), (4.4, 1.25), (9, 1.1), (13.6, .95), (18.2, .75), (22.6, .5)]
    corners = [(-1, -1), (1, -1), (1, 1), (-1, 1)]
    for k, ((z1, r1), (z2, r2)) in enumerate(zip(levels, levels[1:])):
        tint = RED if k % 2 == 0 else WHITE
        for i, (u, v) in enumerate(corners):
            p, q = corners[(i+1) % 4]
            m.beam((x+u*r1, y+v*r1, TOP+z1), (x+u*r2, y+v*r2, TOP+z2),
                   .2 if k == 0 else .13, tint, 4 if m.detail else 3)
            if m.detail:
                m.beam((x+u*r1, y+v*r1, TOP+z1), (x+p*r2, y+q*r2, TOP+z2), .07, tint, 3)
                m.beam((x+u*r2, y+v*r2, TOP+z2), (x+p*r2, y+q*r2, TOP+z2), .08, tint, 3)
    m.column(x, y, TOP+22.4, .3, 12.4, RED, 6, .16)
    m.column(x, y, TOP+34.8, .2, .4, lit("ff5a4c"), 6)
    if m.detail:
        m.column(x, y, TOP+6.6, 1.95, .16, STEEL, 10)
        for i, (u, v) in enumerate(corners):
            m.box(x+u*1.75, y+v*1.75, TOP+6.8, .45, .45, 2.5, WHITE)
            m.column(x+u*1.5, y+v*.4, TOP+12+i*.9, .5, .4, WHITE, 8)
        m.light(x, y, TOP+22.8, 5, "ff5a4c", True)
        m.light(x, y, TOP+35, 5, "ff5a4c", True)


def build(m):
    ground(m)
    shaft(m)
    roof(m)
    mast(m)
