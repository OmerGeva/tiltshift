"""A folded glass vault over two halls, on the west side of South Broad Street.

The survey was read along the building: u runs east to Broad Street and v runs
north to Spruce Street. `local` turns that into the lot frame, where the street
front faces negative Y.
"""
from math import cos, pi, sin
from art import (brick, clear_glass, glass, metal, pavers, warm, washed)


PLACE = dict(name="Kimmel Center for the Performing Arts", at=[-75.165748, 39.946701],
             group="attraction", angle=80.75, view=[0, -8, 16, 18.05, 57, 300], detail=60,
             replace=[[(-32.7, -59.3), (-20.3, -59.3), (-20.3, -61.5), (23.7, -61.5), (23.7, -59.3),
                       (35.85, -59.3), (35.85, 62.2), (16.9, 62.2), (16.9, 64.4), (-13.8, 64.4),
                       (-13.8, 62.2), (-32.7, 62.2), (-32.7, 53.2), (-41, 53.2), (-41, 25.7),
                       (-32.7, 25.7), (-32.7, 23), (-37.3, 23), (-37.3, -53.2), (-32.7, -53.2)]],
             lot=dict(ground=[(-38.3, -60.3), (-21.3, -60.3), (-21.3, -62.5), (36.9, -62.5), (36.9, 65.4),
                              (-33.7, 65.4), (-33.7, 54.2), (-41.05, 54.2), (-41.05, 24.7), (-38.3, 24.7)], surface="plaza"))

BRICK = brick("ad6550")
BAND = "82483b"
COPING = "bd7a68"
ROOF = "62666b"
PALE_ROOF = "a9a9a4"
PANEL = metal("b9b5aa")
LOUVRE = metal("8f938f")
SLOT = metal("6b706e")
EDGE = metal("d7d4ca")
DARK = glass("33424b")
GREEN = glass("6d9393")
GRANITE = glass("2d3338")
RIB = washed("dde3e4")
CANOPY = metal("8b8d8a")
MULLION = metal("8599a5")
SHEET = clear_glass("3d6076")
END = clear_glass("9cc4d6")
WARM = warm("b89468")
CREAM = washed("f0d199")
WOOD = washed("966245")

# Vault: a circle through the surveyed ridges. Valleys sit 1.35 m further in.
AXIS, SPRING, RADIUS, FOLD = 1.5, 16.9, 27.6, 1.35
WEST, EAST, BAYS = -54.45, 51.6, 35


def local(u, v):
    return v, -u


def block(m, u, v, z, tint, top=None, bottom=False):
    x, y = local((u[0]+u[1])/2, (v[0]+v[1])/2)
    m.box(x, y, z[0], v[1]-v[0], u[1]-u[0], z[1]-z[0], tint, top=top, bottom=bottom)


def face(m, side, at, a, b):
    """A wall seen from the named side. Distance runs left to right."""
    p, q = dict(n=((b, at), (a, at)), s=((a, at), (b, at)),
                e=((at, a), (at, b)), w=((at, b), (at, a)))[side]
    return m.wall(local(*p), local(*q))


def panel(m, side, at, a, b, z0, z1, tint, out=.05):
    w = face(m, side, at, a, b)
    w.panel(w.length/2, z0, w.length, z1-z0, tint, out)


def bands(m, side, at, a, b, z0, z1):
    """Shadow joints between the broad brick courses."""
    if m.detail:
        z = z0
        while z < z1-.3:
            panel(m, side, at, a, b, z, z+.11, BAND, .035)
            z += 1.36


def louvres(m, side, at, a, b, z0, z1):
    if m.detail:
        n = max(2, round((z1-z0)/.62))
        for i in range(n):
            z = z0+(i+.3)*(z1-z0)/n
            panel(m, side, at, a, b, z, z+.2, SLOT, .04)


def arc(u, radius, n):
    return [(*local(u, AXIS-radius*cos(pi*i/n)), SPRING+radius*sin(pi*i/n)) for i in range(n+1)]


def inward(p, d=.6):
    k = 1-d/RADIUS
    return AXIS+(p[0]-AXIS)*k, p[1], SPRING+(p[2]-SPRING)*k


def rib(m, line, half, deep, tint):
    """A solid steel fin. Glass and wires write no depth, so on the live map
    these ribs carry the crown of the vault against the sky and the city."""
    foot = [inward(p, deep) for p in line]
    for side in (-1, 1):
        base = [(x, y+side*half, z) for x, y, z in foot]
        for j in range(len(line)-1):
            m.quad(line[j], line[j+1], base[j+1], base[j], tint)


def vault(m):
    n = 20 if m.detail else 10
    pitch = (EAST-WEST)/BAYS
    ridge = [arc(WEST+pitch*i, RADIUS, n) for i in range(BAYS+1)]
    valley = [arc(WEST+pitch*(i+.5), RADIUS-FOLD, n) for i in range(BAYS)]
    for i in range(BAYS):
        for a, b in ((ridge[i], valley[i]), (valley[i], ridge[i+1])):
            for j in range(n):
                m.quad(a[j], a[j+1], b[j+1], b[j], SHEET)
                if m.detail:  # the inner chord of the folded truss, .6 m below
                    m.quad(*(inward(p) for p in (a[j], a[j+1], b[j+1], b[j])), SHEET)
                if m.detail and j:
                    m.wire(a[j], b[j], .05, MULLION)
    for i, line in enumerate(ridge):
        outer = i in (0, BAYS)
        half = .4 if outer else .16 if m.detail else .22
        # A cap just proud of the folded panes, which fall away at .89 per metre.
        rib(m, [inward(p, -.08) for p in line], half, .08+.86*half, RIB)
    # The end walls hang inside the last fold.
    for u, z0 in ((EAST-1.52, 17.35), (WEST+1.52, 17.35)):
        r = RADIUS-FOLD
        w = arc(u, r, n)
        rib(m, arc(u, r+.3, n), .34, .7, EDGE)
        for a, b in zip(w, w[1:]):
            m.quad((a[0], a[1], z0), (b[0], b[1], z0), (b[0], b[1], max(z0, b[2])),
                   (a[0], a[1], max(z0, a[2])), END)
        if m.detail:
            for k in range(-8, 9):
                h = SPRING+(r*r-(k*3)**2)**.5
                x, y = local(u, AXIS+k*3)
                m.wire((x, y, z0), (x, y, h), .045, RIB)
            for z in range(20, 43, 3):
                h = (r*r-(z-SPRING)**2)**.5
                m.wire((*local(u, AXIS-h), z), (*local(u, AXIS+h), z), .045, RIB)


def halls(m):
    """The two auditoriums stand free on an indoor plaza."""
    block(m, (-54, 50), (-25.8, 28.6), (0, .3), "a59c8f")
    for v in ((-25.8, -21.2), (23.8, 28.6)):
        for z in (6.9, 11.9):
            block(m, (-53, 50), v, (z, z+.5), EDGE, top="b59a7c", bottom=True)
    # Lounges and lobbies along both flanks. Only some rooms are in use.
    for k, (side, v) in enumerate((("s", 28.6), ("n", -25.8))):
        for i in range(18):
            for f, z in enumerate((7.6, 12.6)):
                if (i*5+k*3+f*7+i*f) % 9 < 5:
                    panel(m, side, v, -51+i*5.5, -47.4+i*5.5, z, z+3.3, WARM, .06)
    # Marian Anderson Hall, wood-clad with a waist and a broad curved east end.
    half = [(-53, 11), (-44, 15.5), (-34, 17), (-24, 15.5), (-15, 14.6), (-5, 16.4),
            (4, 16), (10, 12.5), (13.4, 6.4), (14.2, 0)]
    ring = [local(u, .4-v) for u, v in half] + [local(u, .4+v) for u, v in half[-2::-1]]
    m.prism(ring, .3, 26.2, WOOD, cap="80776b")
    inner = [(x*.72, y*.8+4) for x, y in ring]
    m.prism(inner, 26.2, 29.5, WOOD, cap="8d8477")
    # Perelman Theater, with its drum, pale cube and glass garden room.
    x, y = local(32, -1.4)
    m.column(x, y, .3, 16.6, 7.1, GRANITE, 24 if m.detail else 14, cap="6d655c")
    block(m, (22.9, 49.8), (-23.2, 7.7), (7.4, 27.25), CREAM, top="d6d0c0")
    block(m, (25.3, 47), (-18.4, 4.9), (27.25, 32.5), clear_glass("86b6c4"), top=False)
    block(m, (25.3, 47), (-18.4, 4.9), (32.1, 32.55), EDGE, top="d0cdc3", bottom=True)
    block(m, (30, 43), (-12, 1), (32.55, 32.7), glass("4d6370"))
    if m.detail:
        for z in (11.4, 15.3, 19.2, 23.1):
            panel(m, "e", 49.8, -23.2, 7.7, z, z+.09, "a99b7e", .04)
            panel(m, "n", 7.7, 22.9, 49.8, z, z+.09, "a99b7e", .04)
        for i in range(1, 8):
            a = -23.2+i*30.9/8
            panel(m, "e", 49.8, a, a+.09, 7.4, 27.25, "a99b7e", .05)


def wing(m, side):
    """Brick wing and rooftop plant beside one flank of the vault."""
    s = 1 if side == "n" else -1
    inner, outer = (28.6, 35.85) if s > 0 else (-25.8, -32.7)

    def span(a, b):
        return tuple(sorted((a, b)))
    block(m, (-62.2, 59.3 if s < 0 else 52), span(inner, outer), (0, 17.35), BRICK, top=ROOF)
    a, b = (inner+.4, 34.7) if s > 0 else (inner-.3, -32.2)
    block(m, (-41, 7.4), span(a, b), (17.35, 21.12), LOUVRE, top=PALE_ROOF)
    for u in ((-57.4, -41), (7.4, 53.1)):
        block(m, u, span(a+s*.7, b), (17.35, 19.2), LOUVRE, top=PALE_ROOF)
        louvres(m, side, b, *u, 17.5, 19.1)
    louvres(m, side, b, -41, 7.4, 17.5, 21)


def spruce(m):
    """North side: brick piers, a glazed corner and five canopied openings."""
    v = 35.85
    wing(m, "n")
    for u, z in (((-37.7, -25.8), 25.16), ((22.6, 34.8), 25.0)):
        block(m, u, (29.6, 35.5), (19.2, z), PANEL, top=PALE_ROOF)
        if m.detail:
            for i in range(1, 9):
                a = u[0]+(u[1]-u[0])*i/9
                panel(m, "n", 35.5, a-.05, a+.05, 19.3, z, SLOT, .04)
    m.column(*local(29.2, 32.2), 25, .8, 1.2, LOUVRE, 10, 1.15)
    # Corner: an upper brick room hangs over a dark granite block.
    block(m, (52, 59.3), (24, 32.3), (0, 17.35), BRICK, top=ROOF)
    block(m, (52, 59.3), (32.3, v), (9.5, 17.35), BRICK, top=ROOF, bottom=True)
    block(m, (53.4, 59), (32.3, v-.1), (0, 4.4), GRANITE, top="777a78")
    panel(m, "n", v, 53, 59.3, 12.1, 14.9, DARK, .07)
    panel(m, "e", 59.3, 31.6, v, 12.1, 14.9, DARK, .07)
    panel(m, "n", v, 55.2, 57.1, 12.2, 14.8, WARM, .1)
    if m.detail:
        for z in (1.1, 2.2, 3.3):
            panel(m, "n", v-.1, 53.4, 59, z, z+.06, "59636a", .03)
            panel(m, "e", 59, 32.3, v-.1, z, z+.06, "59636a", .03)
    # Corner glazing in two storeys.
    panel(m, "n", v, 35, 46.6, .5, 8.7, GREEN, .06)
    panel(m, "n", v, 35, 46.6, 4.7, 5.4, EDGE, .11)
    panel(m, "n", v, 35, 46.6, 8.4, 9, EDGE, .11)
    for a, z in ((35.3, 5.6), (41, 5.6), (43.9, .8)):
        panel(m, "n", v, a, a+2.6, z, z+2.6, WARM, .1)
    # A tall portal, then four lower canopies towards 15th Street.
    openings = [(7.5, 19.7, 12.4)] + [(a, a+12.1, 7.41) for a in (-7.7, -22.8, -37.9, -53)]
    for k, (a, b, z) in enumerate(openings):
        block(m, (a, b), (v, 40.3), (z-.55, z), metal("77797a"), top="85888a", bottom=True)
        panel(m, "n", v, a+.8, b-.8, .25, z-.6, DARK if k else GREEN, .06)
        for i in range(4):
            if (i*3+k*5) % 7 < 3:
                c = a+.8+(b-a-1.6)*i/4
                panel(m, "n", v, c+.15, c+2.45, .5, min(z-1, 4.6), WARM, .1)
        if m.detail:
            for i in range(5):
                c = a+.8+(b-a-1.6)*i/4
                panel(m, "n", v, c-.07, c+.07, .25, z-.6, EDGE, .13)
            panel(m, "n", v, a+.8, b-.8, 4.75, 4.95, EDGE, .13)
    for a, b, z in ((-62.2, 7, 7.9), (7, 20.2, 12.9), (20.2, 34.6, .9), (34.6, 47, 9.5),
                    (47, 52, .9), (52, 59.3, 15.6)):
        bands(m, "n", v, a, b, z, 17.3)
    if m.detail:
        for a in (52, 47, 34.6, 20.2, 7, -9.2, -24.3, -39.4, -55):
            panel(m, "n", v, a-.12, a+.12, 0, 17.35, BAND, .055)
    for a in (13.6, -1.6, -16.7, -31.8, -47):
        m.light(*local(a, 38.4), 3, 6.5, "ffc27e")


def service(m):
    """South side, above a service drive: overhanging rooms and lift shafts."""
    v = -32.7
    wing(m, "s")
    block(m, (-53.2, -37.8), (-41, v), (0, 16.55), BRICK, top=ROOF)
    block(m, (-37.8, -25.7), (-36.2, v), (0, 21.1), PANEL, top=ROOF)
    block(m, (-37.8, -25.7), (-40.5, -36.2), (0, 25.15), PANEL, top=PALE_ROOF)
    block(m, (-31.8, -25.4), (-32.1, -26.6), (21.12, 25.15), PANEL, top=ROOF)
    block(m, (-23, 34.9), (-37.3, v), (5.4, 17.33), BRICK, top=ROOF, bottom=True)
    block(m, (34.9, 53.2), (-37.3, v), (5.4, 12.43), BRICK, top=ROOF, bottom=True)
    panel(m, "s", -37.3, 2, 52.4, 8.2, 10.7, GREEN, .06)
    panel(m, "s", -37.3, -22, 34, 14, 15.1, PANEL, .06)
    for i, a in enumerate((5, 12.2, 26.6, 41)):
        panel(m, "s", -37.3, a, a+3.2, 8.4, 10.5, WARM, .1)
    if m.detail:
        for i in range(15):
            panel(m, "s", -37.3, 2+i*3.6-.06, 2+i*3.6+.06, 8.2, 10.7, EDGE, .13)
    # Four wedge-shaped canopies step along the drive.
    for a, b, d in ((-27, -17.5, 2.2), (-12.6, -1.6, 2.3), (4, 18.6, 3.1), (21.2, 35.4, 3.2)):
        ring = [local(a, -37.3), local(b, -37.3-d), local(b, -37.3)]
        if a < -23:
            ring = [local(-23, -37.3), local(-18, -39.6), local(-17.5, -37.3)]
        m.prism(ring, 4.9, 5.35, CANOPY, bottom=True)
    bands(m, "s", -41, -53.2, -37.8, .9, 16.5)
    bands(m, "s", -37.3, -23, 34.9, 11.3, 13.6)
    bands(m, "s", -37.3, 34.9, 53.2, 11.2, 12.4)
    bands(m, "s", v, 53.2, 59.3, .9, 17.3)
    bands(m, "s", v, -62.2, -53.2, .9, 17.3)


def fifteenth(m):
    """West side: a projecting stage block with tall ventilation housings."""
    block(m, (-62.2, -54.5), (-25.8, 28.6), (0, 17.35), BRICK, top=ROOF)
    block(m, (-64.4, -62.2), (-13.8, 16.9), (0, 17.35), BRICK, top=ROOF)
    block(m, (-64.4, -63.3), (-13.8, 16.9), (17.35, 24.06), LOUVRE)
    block(m, (-62.8, -55.6), (-11.8, 4.5), (17.35, 23.95), PANEL, top=PALE_ROOF)
    for v in ((15.8, 22.4), (-19.4, -12.8)):
        block(m, (-61.7, -55.6), v, (17.35, 25.15), PANEL, top=ROOF)
    for v in ((22.4, 27.2), (-24.9, -19.4)):
        block(m, (-62, -55.6), v, (17.35, 21), LOUVRE, top=ROOF)
    louvres(m, "w", -64.4, -13.8, 16.9, 17.6, 23.9)
    panel(m, "w", -64.4, -11.4, 14.5, 11.2, 13.8, DARK, .06)
    for a in (-8, 1.2, 10.4):
        panel(m, "w", -64.4, a, a+2.3, 11.4, 13.6, WARM, .1)
    for a in (-11, -1.8, 7.4):
        panel(m, "w", -64.4, a, a+6.4, .1, 4.6, SLOT, .06)
    bands(m, "w", -64.4, -13.8, 16.9, 5.6, 11)
    bands(m, "w", -64.4, -13.8, 16.9, 14.4, 17.3)
    for a, b in ((-32.7, -13.8), (16.9, 35.85)):
        bands(m, "w", -62.2, a, b, .9, 17.3)
        panel(m, "w", -62.2, (a+b)/2-3.1, (a+b)/2+3.1, .2, 3.4, DARK, .07)


def broad(m):
    """East front: a long glazed room and balcony float above the entrance."""
    block(m, (50, 59.3), (-32.7, -20.3), (0, 17.35), BRICK, top=ROOF)
    # Recessed lobby wall and mezzanine.
    s, n = -20.3, 24
    panel(m, "e", 53, s, n, .1, 9.4, GREEN, 0)
    panel(m, "e", 53, s, n, 4.9, 5.7, EDGE, .1)
    for i, a in enumerate((-12.8, -2.2, 6.4, 13, 19.3)):
        panel(m, "e", 53, a, a+3, 6 if i % 2 else 1, 8.7 if i % 2 else 4.4, WARM, .07)
    if m.detail:
        for i in range(1, 14):
            a = s+(n-s)*i/14
            panel(m, "e", 53, a-.06, a+.06, .1, 9.4, EDGE, .13)
    # Low brick base to the south and the curved granite screen beside the doors.
    block(m, (53, 59.3), (s, -8), (0, 5.1), BRICK, top=ROOF)
    curve = [local(53.1, -7.4)] + [local(52+6.2*cos(t), 1.6+9*sin(t))
                                    for t in [(-1.12+2.24*i/10) for i in range(11)]] + [local(53.1, 10.2)]
    m.prism(curve, 0, 5.9, GRANITE, cap="5b5f60")
    panel(m, "e", 58.22, -1.4, 4.6, 2.2, 3.7, metal("596168"), .06)
    block(m, (54.4, 58.6), (11.4, 22), (0, 3.4), clear_glass("a4cbc8"), top=CANOPY)
    # Cantilevered tray with a sloping underside.
    lip, low = 65.15, 9.4
    profile = [(50, 12.4), (50, low), (57.5, low), (lip, 11.5), (lip, 12.44)]
    pts = [[(*local(u, v), z) for u, z in profile] for v in (-20, 23.4)]
    for k, tint in ((1, metal("8a8880")), (2, PANEL), (3, EDGE), (4, "9a958b")):
        j = (k+1) % 5
        m.quad(pts[0][k], pts[0][j], pts[1][j], pts[1][k], tint)
    for p in pts:
        for i in range(1, 4):
            m.tri(p[0], p[i], p[i+1], PANEL)
    panel(m, "e", lip, -20, 23.4, 12.44, 13.5, clear_glass("b2d2d4"), -.08)
    # Dining room, lit unevenly along its length.
    block(m, (50, 60.2), (-20, 23.4), (12.44, 17.2), DARK, top=False)
    for i in range(12):
        a = -20+43.4*i/12
        if i in (1, 2, 4, 7, 8, 10):
            panel(m, "e", 60.2, a+.2, a+3.4, 12.7, 16.1, WARM, .06)
        if m.detail:
            panel(m, "e", 60.2, a-.07, a+.07, 12.44, 17.2, EDGE, .1)
    block(m, (50, 62.1), (-20.3, 23.8), (17.05, 17.85), EDGE, top="77797a", bottom=True)
    # Glass-fronted lift tower and its bridge to the roof garden.
    block(m, (54.2, 58.6), (-12.7, -5.5), (17.85, 35.25), PANEL, top=PALE_ROOF)
    panel(m, "e", 58.6, -12.4, -5.8, 18, 34.9, DARK, .05)
    for z in (22.4, 30.6):
        panel(m, "e", 58.6, -10.2, -7.9, z, z+2.2, WARM, .09)
    if m.detail:
        for z in range(21, 35, 3):
            panel(m, "e", 58.6, -12.4, -5.8, z, z+.12, EDGE, .12)
        for a in (-10.2, -8):
            panel(m, "e", 58.6, a-.05, a+.05, 18, 34.9, EDGE, .12)
        for z in range(21, 35, 3):
            panel(m, "n", -5.5, 54.2, 58.6, z, z+.08, SLOT, .04)
    block(m, (49.8, 54.2), (-11.8, -6.7), (26.7, 29.45), GREEN, top=PANEL, bottom=True)
    for a, b, lo in ((-32.7, -20.3, .9), (24, 32.3, .9)):
        bands(m, "e", 59.3, a, b, lo, 17.3)
    bands(m, "e", 59.3, 32.3, 35.85, 9.9, 11.8)
    bands(m, "e", 59.3, 32.3, 35.85, 15.6, 17.3)
    bands(m, "e", 59.3, -20.3, -8, .9, 5)
    for v in (-14, 1, 16):
        m.light(*local(61, v), 5, 9, "ffcb8a")


def build(m):
    # A narrow paved apron within the lot line.
    m.prism([(-38, -60), (-21, -60), (-21, -62.2), (36.6, -62.2), (36.6, 65.1), (-33.4, 65.1),
             (-33.4, 53.9), (-41, 53.9), (-41, 25), (-38, 25)], 0, .06, pavers("bcb4a8"))
    halls(m)
    spruce(m)
    service(m)
    fifteenth(m)
    broad(m)
    vault(m)
    # Soft interior light on the plaza floor and the underside of the glass.
    for u in (-46, -30, -14, 17):
        m.light(*local(u, 20), 12, 13, "ffc98c")
        m.light(*local(u, -20), 12, 13, "ffc98c")
