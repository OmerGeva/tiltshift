"""579 Fifth Avenue. White glass bands, dark ribbon windows and stepped terraces."""
from math import pi

from art import brick, glass, metal, warm, window

W, E, S, N, X, NN = -27.27, 18.02, -11.06, 1.88, 3.30, 19.20

PLACE = dict(name="579 Fifth Avenue", at=[-73.97800987, 40.75663994], angle=-29,
             group="building", view=[-3, 0, 39, 18.6, 46, 81], detail=115,
             replace=[[-4.6, -4.5, 43, 11.4]])

WHITE = "e3e8e8"
SEAM = "d6dcdd"
BRICK = brick("b5a894")
COPING = "cdb9a6"
DECK = "8d9190"
FRAME = metal("2b3035")
STEEL = metal("a9b1b5")
PANE = glass("33424c")
BLIND = glass("68757b")
STOREY = 3.3
SILL, HEAD = .95, 2.52
PARAPET = .8


def stepped(west, y1, y2, y3, back=N):
    """One storey band. The 47th Street front has three stepped sections."""
    a, b = -9.3, 5.9
    ring = [(west, y1), (a, y1), (a, y2), (b, y2), (b, y3), (E, y3),
            (E, NN), (X, NN), (X, back), (west, back)]
    out = []
    for p in ring:  # equal fronts share an edge
        if len(out) > 1 and abs(out[-1][1]-p[1]) + abs(out[-2][1]-p[1]) < .01:
            out[-1] = p
        elif not out or out[-1] != p:
            out.append(p)
    return out


# Roof elevations and terrace depths come from the airborne survey.
TIERS = [
    (0, 31.4, stepped(W, S, S, S)),
    (31.4, 34.7, stepped(W, S, S, -8.0)),
    (34.7, 41.4, stepped(-24.6, -8.7, S, -8.0)),
    (41.4, 44.7, stepped(-24.6, -8.7, -7.7, -6.1)),
    (44.7, 48.0, stepped(-21.2, -5.2, -7.7, -6.1)),
    (48.0, 51.3, stepped(-19.8, -3.1, -5.1, -5.1)),
    (51.3, 54.5, [(-8.3, -4), (E, -4), (E, NN), (X, NN), (X, -2.9), (-8.3, -2.9)]),
]


def street(a, b):
    """South and Fifth Avenue faces. The remaining walls are party walls."""
    return (abs(a[1]-b[1]) < .01 and b[0] > a[0]) or (abs(a[0]-b[0]) < .01 and b[1] < a[1] and a[0] < X-.1)


def exposed(a, b, ring):
    """Parts of an edge that do not continue in the storey above."""
    axis = 0 if abs(a[1]-b[1]) < .01 else 1
    fixed = 1-axis
    lo, hi = sorted((a[axis], b[axis]))
    parts = [(lo, hi)]
    for c, d in zip(ring, ring[1:]+ring[:1]):
        if abs(c[fixed]-a[fixed]) > .02 or abs(d[fixed]-a[fixed]) > .02:
            continue
        u, v = sorted((c[axis], d[axis]))
        parts = [q for p, r in parts for q in ((p, min(r, u)), (max(p, v), r)) if q[1]-q[0] > .05]
    for u, v in parts:
        if b[axis] < a[axis]:
            u, v = v, u
        yield ((u, a[1]), (v, a[1])) if axis == 0 else ((a[0], u), (a[0], v))


def occupied(face, floor, bay):
    # Short runs of neighbouring rooms stay the same at both scales.
    return (face*53 + floor*37 + (bay//2)*71 + floor*(bay//2)*13) % 19 < 3


def ribbon(m, wall, z, face, floor):
    w = wall.length
    bays = max(1, round(w/1.62))
    pitch = (w-.5)/bays
    wall.panel(w/2, z+SILL, w-.1, HEAD-SILL, PANE, .035)
    for j in range(bays):
        s = .25+pitch*(j+.5)
        if occupied(face, floor, j):
            wall.panel(s, z+SILL+.1, pitch-.12, HEAD-SILL-.2,
                       (warm if (j//2+floor) % 3 else window)("aa9f85"), .06)
        elif (j*7+floor*11+face*5) % 9 < 3:
            wall.panel(s, z+SILL+.1, pitch-.12, HEAD-SILL-.2, BLIND, .06)
    if m.detail:
        for j in range(bays+1):
            wall.panel(.25+pitch*j, z+SILL, .09, HEAD-SILL, FRAME, .1)
        for h in (SILL-.05, HEAD-.03):
            wall.panel(w/2, z+h, w, .09, FRAME, .1)


def storefront(m, wall, bays, entry, face):
    w = wall.length
    pitch = w/bays
    wall.panel(w/2, 0, w, .72, "50585c", .05)
    wall.panel(w/2, .72, w, 6.63, glass("596b73"), .02)
    wall.panel(w/2, 4.12, w, .78, STEEL, .07)
    wall.panel(w/2, 7.27, w, .13, FRAME, .1)
    for i in range(bays+1):
        s = min(w-.4, max(.4, pitch*i))
        wall.box(s, .72, .8, .22, 6.55, WHITE, .1)
    for i in range(bays):
        mid = pitch*(i+.5)
        for upper, z, h in ((0, .92, 3.05), (1, 5.05, 2.05)):
            for j in (-1, 0, 1):
                if (i*5+j*3+upper*4+face*2) % 7 < 3:
                    wall.panel(mid+j*pitch*.28, z, pitch*.25, h, warm("b7ab94"), .05)
        if m.detail:
            for d in (-pitch*.14, pitch*.14):
                wall.panel(mid+d, .72, .09, 6.55, STEEL, .11)
    # The doors sit under a shallow metal canopy.
    mid = pitch*(entry+.5)
    span = pitch*.86
    wall.panel(mid, 0, span, 4.1, FRAME, .13)
    for d in (-span*.31, 0, span*.31):
        wall.panel(mid+d, .08, span*.27, 2.75, (warm("c4b89f") if d == 0 else glass("8399a1")), .17)
    wall.box(mid, 3.95, span+.8, 1.7, .62, "a3abae", .85)
    if m.detail:
        for d in (-span*.155, span*.155):
            wall.panel(mid+d, 0, .1, 3.9, STEEL, .2)
        for d in (-span*.3, span*.3):
            m.light(*wall.xy(mid+d, 1), 3.3, 2.2, "8f7350", True)


def flag(m, y):
    """Angled staff above the Fifth Avenue shopfront."""
    a, b = (W-.1, y, 7.75), (W-2.45, y, 10.0)
    m.beam(a, b, .055, FRAME, 5)
    m.box(W-.1, y, 7.55, .18, .35, .45, FRAME)

    def sheet(u0, u1, v0, v1, tint, gap=0):
        def at(u, v):
            return (W-.75-1.6*u, 8.37+1.532*u-1.45*v)
        for side in (-1, 1):
            q = [(x, y+side*(.02+gap), z) for x, z in (at(u0, v1), at(u1, v1), at(u1, v0), at(u0, v0))]
            m.quad(*(q if side > 0 else q[::-1]), tint)
    sheet(0, 1, 0, 1, "e9e4dc")
    for i in range(4):
        sheet(0, 1, i*2/7, (i*2+1)/7, "a33b42", .015)
    sheet(.58, 1, 0, 4/7, "34456f", .03)


def rooftop(m):
    # A recessed service yard divides the top floor from the west terrace.
    m.box(-2.5, 1.7, 51.3, 11.6, .32, 4.0, BRICK, top=COPING)
    m.box(-8.14, -.7, 51.3, .32, 4.4, 3.4, BRICK, top=COPING)
    for x, w, h in ((-5.5, 3.4, 5.2), (-.7, 3.7, 5.6)):
        m.box(x, -.75, 51.3, w, 2.5, h, metal("70818d"), top="8796a0", bottom=False)
        if m.detail:
            for d in (-w*.23, w*.23):
                m.column(x+d, -.75, 51.3+h, .62, .16, FRAME, 10, cap="46525a")

    # Tall equipment enclosure, open to the sky with diagonal steel ties.
    x0, x1, y0, y1, z, top = X, 11.85, 1.05, 14.4, 54.5, 68.1
    t = .34
    m.box((x0+x1)/2, y0+t/2, z, x1-x0, t, top-z, BRICK, top=COPING, bottom=False)
    m.box((x0+x1)/2, y1-t/2, z, x1-x0, t, top-z, BRICK, top=COPING, bottom=False)
    for x in (x0+t/2, x1-t/2):
        m.box(x, (y0+y1)/2, z, t, y1-y0-2*t, top-z, BRICK, top=COPING, bottom=False)
    m.cap([(x0+t, y0+t), (x1-t, y0+t), (x1-t, y1-t), (x0+t, y1-t)], 60.4, "6f7575")
    mid = 7.9
    for a, b in (((x0+t, mid), (x1-t, y1-t)), ((x0+t, y1-t), (x1-t, mid)),
                 ((x0+t, y0+t), (x1-t, mid)), ((x0+t, mid), (x1-t, y0+t))):
        m.beam((*a, 67.82), (*b, 67.82), .11, "d9dcda", 4)
    # Cooling tower and domestic water tank.
    m.box(6.96, 3.75, 60.4, 5.05, 2.75, 3.95, metal("a4adae"), angle=.05, bottom=False)
    for x in (5.7, 8.2):
        m.column(x, 3.75+(x-6.96)*.05, 64.35, .98, .35, FRAME, 12, cap="414c51")
    m.column(7.3, 11.05, 60.4, 2.3, 6.5, "bab6aa", 16, cap=False)
    m.column(7.3, 11.05, 66.9, 2.42, 1.9, "d5d2c8", 16, upper=0)

    # Lower bulkhead and the two units on the northeast roof.
    m.box(7.05, 16.72, 54.5, 4.3, 4.3, 3.1, BRICK, top="777d7c", bottom=False)
    for y in (14.72, 18.72):
        m.box(7.05, y, 57.6, 4.3, .28, .55, BRICK, top=COPING, bottom=False)
    for x in (5.04, 9.06):
        m.box(x, 16.72, 57.6, .28, 3.72, .55, BRICK, top=COPING, bottom=False)
    m.box(16.2, 16.74, 55.2, 2.6, 1.85, 3.5, "cfc3aa", angle=pi/4, top="ddd3bd")
    m.box(11.5, 17.2, 54.7, 2.5, 1.3, 3.7, metal("949da0"), angle=-.1, bottom=False)
    if m.detail:
        for d in (-.62, .62):
            m.column(16.2+d*.707, 16.74+d*.707, 58.7, .5, .12, FRAME, 10, cap="4b5558")
        for x, y in ((15.55, 16.1), (16.85, 17.4)):
            m.box(x, y, 54.5, .2, .2, .75, FRAME, bottom=False)
        m.beam((9.3, 15.5, 55), (14.9, 15.5, 55), .11, "d0d2cd", 6)
        m.beam((14.9, 15.5, 55), (15.6, 16.2, 55.5), .11, "d0d2cd", 6)
        m.box(14.6, 4.5, 54.5, 1, 1, .5, STEEL, bottom=False)
        m.box(12.05, 8.2, 54.5, .12, 1.05, 2.15, "596267", bottom=False)


def build(m):
    for level, (z0, z1, ring) in enumerate(TIERS):
        above = TIERS[level+1][2] if level+1 < len(TIERS) else []
        m.cap(ring, z1, DECK)
        for face, wall in enumerate(m.walls(ring)):
            w = wall.length
            front = street(wall.a, wall.b)
            foot = 7.35 if front and level == 0 else z0
            wall.panel(w/2, foot, w, z1-foot, WHITE if front else BRICK, 0)
            # Coping stops where the wall continues upward.
            for a, b in exposed(wall.a, wall.b, above):
                rim = m.wall(a, b)
                rim.box(rim.length/2, z1, rim.length, .3, PARAPET,
                        WHITE if front else BRICK, -.15, "eef0ee" if front else COPING)
            storeys = range(1 if level == 0 else 0, 99)
            for i in storeys:
                z = (8.3+(i-1)*STOREY) if level == 0 else z0+i*(z1-z0)/round((z1-z0)/STOREY)
                if z > z1-2:
                    break
                floor = round((z-8.3)/STOREY)
                if front and w > 2.6:
                    ribbon(m, wall, z, face, floor)
                elif not front and z > 28 and w > 5 and wall.a[0] < E-.1:
                    # Sparse punched windows overlook the low roofs behind.
                    count = int(w/3.4)
                    for j in range(count):
                        s = w*(j+.5)/count
                        lit = occupied(face+2, floor, j*2)
                        wall.panel(s, z+1, 1.35, 1.55, window("a69b83") if lit else PANE, .04)
                        if m.detail:
                            wall.panel(s, z+.88, 1.6, .12, COPING, .07)
            if m.detail and front and w > 2.6:
                # Restrained joints in the white glass, between ribbon lines.
                panels = max(1, round(w/3.24))
                for j in range(1, panels):
                    z = 8.3 if level == 0 else z0
                    while z < z1-2:
                        wall.panel(w*j/panels, z-(.7 if z > z0+1 else 0), .07,
                                   SILL+(.65 if z > z0+1 else -.05), SEAM, .025)
                        z += STOREY
    storefront(m, m.wall((W, S), (E, S)), 7, 6, 0)
    storefront(m, m.wall((W, N), (W, S)), 2, 1, 1)
    flag(m, -1.6)
    flag(m, -5.6)
    rooftop(m)
