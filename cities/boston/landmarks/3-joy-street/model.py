"""3 Joy Street, the middle of five bow-fronted brick rowhouses.

Local +X is the Joy Street front, +Y runs uphill along the row. Heights
are above grade at the site origin (26.55 m), from USGS lidar elevations.
"""
from math import asin, cos, sin, tau
from art import (brick, ashlar, shingle, metal, glass, window, warm, washed,
                 pavers, rectangle)
from details import shrub

PLACE = dict(
    name="3 Joy Street", at=[-71.0654198, 42.3577936], angle=.85,
    group="building", order=60, detail=62,
    view=[8, -.4, 9.2, 19.55, 54, -68], anchor=[10, -.4, 21.8],
    # The low block at the origin is a second, simplified survey of this
    # house. The detailed one spans the entire row and is clipped instead.
    replace=[[0, 0, .7, .7]],
    buildingCut=[
        [(2.38, -4.32), (18.6, -4.32), (18.6, 3.47), (3.2, 3.47), (2.38, 3.2)],
        [(-18.8, -3.85), (2.4, -3.85), (2.4, 3.2), (-18.8, 3.2)],
    ],
)

RED = brick("a95a45")
REAR = brick("9c5746")
BROWN = ashlar("8d6c5f")
SLATE = shingle("626a70")
COPPER = metal("83ab98")
LEAD = metal("8a9092")
WHITE = washed("eeeae0")
IRON = "2b3032"
FLAT = "8b8d8c"
PANE = glass("46565e")
ROOM = window("67594a")
GLOW = warm("6f5c47")

S, N = -4.29, 3.45                       # party walls
BACK, FRONT, RIDGE = 2.5, 16.84, 10.0
EAVE, PEAK = 15.5, 19.7
BX, BY, BR = 13.565, -1.4, 4.235         # circle through the bow's survey points
BOW = asin(2.685/BR)
DOOR = 2.36                              # centre of the entrance bay


def grade(y):
    return .25+.073*y


def roof(x):
    a = BACK if x < RIDGE else FRONT
    return EAVE+(PEAK-EAVE)*(x-a)/(RIDGE-a)


def arc(r, n, lo=-1, hi=1):
    return [(BX+r*cos(BOW*(lo+(hi-lo)*i/n)), BY+r*sin(BOW*(lo+(hi-lo)*i/n)))
            for i in range(n+1)]


def tangent(m, t):
    """Two-metre wall touching the bow at angle t."""
    x, y = BX+BR*cos(t), BY+BR*sin(t)
    return m.wall((x+sin(t), y-cos(t)), (x-sin(t), y+cos(t)))


def opening(m, w, s, z, wide, high, fill=PANE, out=.06, grid=(3, 4), stone=True):
    """White sash window. The lit pane is identical at both levels."""
    w.panel(s, z, wide, high, WHITE, out)
    w.panel(s, z+.08, wide-.17, high-.16, fill, out+.03)
    if not m.detail:
        return
    if stone:
        w.box(s, z-.15, wide+.26, .2, .15, BROWN, out+.03)
        w.box(s, z+high, wide+.26, .12, .2, BROWN, out)
    cols, rows = grid
    for i in range(1, cols):
        w.panel(s+(wide-.17)*(i/cols-.5), z+.08, .035, high-.16, WHITE, out+.05)
    for i in range(1, rows):
        w.panel(s, z+high*i/rows-.02, wide-.17, .075 if 2*i == rows else .035,
                WHITE, out+.055)


def railing(m, path, z, h=1.0, gap=.24):
    top = [(*p, z+h) for p in path]
    m.rail(top, .035, IRON, 4)
    if not m.detail:
        return
    m.rail([(*p, z+.12) for p in path], .022, IRON, 4)
    for (ax, ay), (bx, by) in zip(path, path[1:]):
        n = max(1, round(((bx-ax)**2+(by-ay)**2)**.5/gap))
        for i in range(n):
            x, y = ax+(bx-ax)*i/n, ay+(by-ay)*i/n
            m.wire((x, y, z), (x, y, z+h), .015, IRON)


def dormer(m, face, y, wide, eave, peak, fill, panes=1):
    """Gabled dormer. Its roof and cheeks die into the main slope."""
    d = 1 if face > RIDGE else -1
    a = BACK if d < 0 else FRONT
    meet = lambda z: a+(RIDGE-a)*(z-EAVE)/(PEAK-EAVE)
    lo, hi = y-d*wide/2, y+d*wide/2
    foot = roof(face)-.05
    m.quad((face, lo, foot), (face, hi, foot), (face, hi, eave), (face, lo, eave), WHITE)
    m.tri((face, lo, eave), (face, hi, eave), (face, y, peak), WHITE)
    back = meet(eave)
    m.tri((back, lo, eave), (face, lo, foot), (face, lo, eave), SLATE)
    m.tri((face, hi, foot), (back, hi, eave), (face, hi, eave), SLATE)
    tip, rim, e = meet(peak), face+d*.14, .12
    drop = e*(peak-eave)/(wide/2)
    lo2, hi2 = lo-d*e, hi+d*e
    m.quad((rim, lo2, eave-drop), (rim, y, peak), (tip, y, peak),
           (meet(eave-drop), lo2, eave-drop), LEAD)
    m.quad((rim, y, peak), (rim, hi2, eave-drop),
           (meet(eave-drop), hi2, eave-drop), (tip, y, peak), LEAD)
    w = m.wall((face, lo), (face, hi))
    for i in range(panes):
        opening(m, w, wide*(i+.5)/panes, foot+.24, min(.92, wide/panes-.22),
                eave-foot-.3, fill if i == 0 else PANE, .04, (2, 2), False)


def stack(m, x, y0, y1, wide, top, pots):
    y, d = (y0+y1)/2, y1-y0
    m.box(x, y, 15.4, wide, d, top-.45-15.4, REAR, bottom=False)
    m.box(x, y, top-.45, wide+.16, d+.1, .2, BROWN)
    for i in range(pots):
        px = x+wide*((i+.5)/pots-.5)
        m.column(px, y, top-.25, .15, .25, "9f5a42", 6 if m.detail else 4)


def mass(m):
    n = 12 if m.detail else 6
    bow = arc(BR, n)
    ring = [(BACK, S), (FRONT, S), *bow, (FRONT, N), (BACK, N)]
    m.prism(ring, -.9, EAVE, RED, cap=False)
    # End gables, which stay visible wherever an adjoining roof is lower.
    m.tri((BACK, S, EAVE), (FRONT, S, EAVE), (RIDGE, S, PEAK), REAR)
    m.tri((FRONT, N, EAVE), (BACK, N, EAVE), (RIDGE, N, PEAK), REAR)
    m.quad((FRONT, S, EAVE), (FRONT, N, EAVE), (RIDGE, N, PEAK), (RIDGE, S, PEAK), SLATE)
    m.quad((BACK, N, EAVE), (BACK, S, EAVE), (RIDGE, S, PEAK), (RIDGE, N, PEAK), SLATE)
    m.box(RIDGE, (S+N)/2, PEAK-.05, .24, N-S, .12, LEAD)
    # Verdigris roof over the bow, with the cornice and gutter following it.
    rim = arc(BR+.3, n)
    for (ax, ay), (bx, by) in zip(rim, rim[1:]):
        m.tri((FRONT-.35, BY, EAVE+.3), (ax, ay, EAVE-.06), (bx, by, EAVE-.06), COPPER)
    line = [(FRONT, S), *bow, (FRONT, N)]
    edge = [(FRONT+.28, S), *rim, (FRONT+.28, N)]
    for (a, b), (c, d) in zip(zip(line, line[1:]), zip(edge, edge[1:])):
        m.quad((*c, EAVE-.3), (*d, EAVE-.3), (*d, EAVE-.05), (*c, EAVE-.05), COPPER)
        m.quad((*b, EAVE-.3), (*d, EAVE-.3), (*c, EAVE-.3), (*a, EAVE-.3), RED)
        m.quad((*c, EAVE-.05), (*d, EAVE-.05), (*b, EAVE+.02), (*a, EAVE+.02), COPPER)
    if m.detail:
        # Brick dentils under the gutter.
        for i in range(24):
            tangent(m, BOW*(2*(i+.5)/24-1)).box(1, EAVE-.55, .12, .18, .25, RED, .07)
        flat = m.wall((FRONT, 1.29), (FRONT, N))
        for i in range(8):
            flat.box(flat.length*(i+.5)/8, EAVE-.55, .12, .18, .25, RED, .07)


def front(m):
    n = 12 if m.detail else 6
    # Brownstone belt between the entrance floor and the parlour.
    for a, b in zip(arc(BR+.07, n), arc(BR+.07, n)[1:]):
        m.quad((*a, 4.0), (*b, 4.0), (*b, 4.36), (*a, 4.36), BROWN)
    for i, t in enumerate((-.43, 0, .43)):
        opening(m, tangent(m, t), 1, 2.05, 1.12, 1.72, ROOM if i == 2 else PANE)
    for floor, (z, high, rows) in enumerate(((4.95, 2.7, 6), (9.3, 2.0, 4), (12.6, 1.75, 4))):
        for i, t in enumerate((-.36, .36)):
            on = (floor, i) in ((0, 0), (2, 1))
            opening(m, tangent(m, t), 1, z, 1.14, high,
                    GLOW if on else PANE, grid=(3, rows))
    w = m.wall((FRONT, 1.29), (FRONT, N))
    s = DOOR-1.29
    for i, (z, high) in enumerate(((5.35, 2.15), (9.3, 2.0), (12.6, 1.75))):
        opening(m, w, s, z, 1.08, high, ROOM if i == 1 else PANE)

    # Entrance: paired black doors beneath a bracketed brownstone hood.
    sill = 1.35
    w.box(s, sill, 1.96, .22, 2.92, BROWN, .11)
    w.box(s, sill+2.92, 2.14, .62, .24, BROWN, .3)
    w.panel(s, sill, 1.3, 2.15, "24282b", .25)
    w.panel(s, sill+2.2, 1.3, .42, GLOW, .25)
    if m.detail:
        for side in (-1, 1):
            w.box(s+side*.8, sill+2.24, .25, .4, .68, BROWN, .32)
            w.box(s+side*.8, sill+2.05, .2, .22, .22, BROWN, .28)
            for z, h in ((.3, .5), (.95, .3), (1.4, .6)):
                w.panel(s+side*.32, sill+z, .42, h, "383d40", .265)
            w.panel(s+side*.32, sill+.04, .5, .16, metal("b69a5b"), .265)
            a, b = w.pt(s+side*.86, sill+.95, .35), w.pt(s+side*.86, grade(DOOR)+.95, 1.75)
            m.beam(a, b, .03, IRON, 4)
            m.beam(b, (b[0], b[1], grade(DOOR)), .03, IRON, 4)
        w.box(1.98, .3, .11, .11, EAVE-.6, metal("7b6659"), .1)
    count = 5 if m.detail else 3
    drop = sill-grade(DOOR)
    for j in range(count):
        w.box(s, -.4, 1.72, 1.6/count, sill-drop*j/count+.4, BROWN,
              .25+1.6*(j+.5)/count)
    m.light(FRONT+.6, DOOR, sill+2.5, 3.6, "ffc27d")

    # Iron balcony at the parlour windows.
    outer, inner = arc(BR+.85, n, -.98, .98), arc(BR, n, -.98, .98)
    z = 4.72
    for a, b, c, d in zip(inner, inner[1:], outer, outer[1:]):
        m.quad((*c, z), (*d, z), (*b, z), (*a, z), IRON)
        m.quad((*b, z-.13), (*d, z-.13), (*c, z-.13), (*a, z-.13), IRON)
        m.quad((*c, z-.13), (*d, z-.13), (*d, z), (*c, z), IRON)
    railing(m, [inner[0], *outer, inner[-1]], z, .98, .2)
    if m.detail:
        for t in (-.55, -.18, .18, .55):
            q = lambda r, h: (BX+r*cos(t), BY+r*sin(t), h)
            m.beam(q(BR, z-.7), q(BR+.7, z-.13), .045, IRON, 4)


def dormers(m):
    dormer(m, 15.45, -.96, 1.55, 17.55, 18.25, PANE)
    dormer(m, 15.45, 2.55, 1.45, 17.5, 18.2, ROOM)
    dormer(m, 4.0, -.6, 2.7, 17.75, 18.42, GLOW, 2)
    for x, wide in ((6.9, 2.7), (14.25, 2.5)):
        stack(m, x, S, -3.3, wide, 20.85, 4)
        stack(m, x, 3.12, 4.0, wide, 21.55, 4)


def back(m):
    s, north = -3.82, .85
    rear = m.wall((BACK, N), (BACK, S))
    for z, high, fill in ((5.75, 2.1, PANE), (9.3, 2.0, PANE), (12.75, 1.75, ROOM)):
        opening(m, rear, 1.25, z, 1.05, high, fill)
    for u in (4.05, 5.75):
        opening(m, rear, u, 12.75, 1.05, 1.75, PANE, stone=False)

    # Three-storey ell. The step in the roof makes two private terraces.
    m.prism(rectangle((BACK-2)/2, (s+north)/2, BACK+2, north-s), -.9, 12.1, REAR, FLAT)
    m.prism(rectangle(-3.8, (s+north)/2, 3.6, north-s), -.9, 8.8, REAR, "a29a8c")
    for x0, x1, z in ((-2, BACK, 12.1), (-5.6, -2, 8.8)):
        m.box((x0+x1)/2, north-.09, z, x1-x0, .18, .15, BROWN, bottom=False)
        m.box(x0+.09, (s+north)/2, z, .18, north-s, .15, BROWN, bottom=False)
        railing(m, [(x1, north-.09), (x0+.09, north-.09), (x0+.09, s+.05)], z+.15, .95, .3)
    m.box(.45, -3.6, 12.1, 1.5, .28, 2.6, metal("77706a"))
    w = m.wall((-2, north), (-2, s))
    for i in range(4):
        opening(m, w, .72+i*1.06, 8.98, .98, 2.35, GLOW if i == 1 else PANE,
                grid=(2, 4), stone=False)
    w = m.wall((-5.6, north), (-5.6, s))
    for floor, (z, high) in enumerate(((.55, 2.2), (3.5, 1.85), (6.4, 1.75))):
        for i in range(3):
            opening(m, w, .85+i*1.46, z, 1.06, high,
                    ROOM if (floor, i) in ((0, 1), (2, 0)) else PANE)
    w = m.wall((BACK, north), (-5.6, north))
    for x, z in ((3.7, 5.8), (6.2, 5.8), (3.7, 9.3), (6.2, 2.6)):
        opening(m, w, x, z, .95, 1.8, ROOM if (x, z) == (3.7, 9.3) else PANE)

    # Infill in the light well, below the rear windows.
    m.prism([(.3, north), (BACK, north), (BACK, N), (.3, N)], -.9, 5.05, REAR, FLAT)
    m.prism([(-1.5, north), (.3, north), (.3, N), (-1.5, N)], -.9, 1.6, REAR, FLAT)

    # Raised garden behind the house, with its planted edge and end wall.
    m.prism([(-17.4, s), (-8.4, s), (-8.4, 1.75), (-17.4, 1.75)], -1.2, .55,
            BROWN, pavers("a69c90"))
    m.prism([(-17.4, 1.75), (-11.4, 1.75), (-11.4, 3.2), (-17.4, 3.2)], -1.2, 2.3,
            REAR, "66774f")
    m.box(-17.6, (s+3.2)/2, -1.2, .36, 3.2-s, 4.6, REAR)
    if m.detail:
        for x in (-16.4, -14.8, -13.2):
            shrub(m, x, 2.5, 2.3, .5, "587a49", 7)
        for x in (-15.6, -12.4, -9.6):
            shrub(m, x, -3.0, .55, .48, "668450", 7)


def garden(m):
    """Joy Street climbs past the yard, so its curb and fence do too."""
    out, side = 21.1, 1.36
    with m.drape():
        m.cap([(16.9, side), (out, side), (out, N), (16.9, N)], .24, pavers("a2614c"))
        m.cap([(17.9, S), (out-.1, S), (out-.1, side), (17.9, side)], .2, "5f7747")

    def curb(a, b):
        (ax, ay), (bx, by) = a, b
        n = 3
        for i in range(n):
            p = (ax+(bx-ax)*i/n, ay+(by-ay)*i/n)
            q = (ax+(bx-ax)*(i+1)/n, ay+(by-ay)*(i+1)/n)
            w = m.wall(p, q)
            z = grade((p[1]+q[1])/2)
            w.box(w.length/2, -.5, w.length, .22, z+.92, BROWN)
            railing(m, [p, q], z+.42, .82, .2)

    curb((out, S), (out, side))
    curb((out, side), (18.7, side))
    m.box(out, side, -.4, .34, .34, grade(side)+1.75, IRON)
    if m.detail:
        for x, y, r in ((18.8, -3.4, .5), (20.1, -2.8, .42), (19.2, -1.6, .55),
                        (20.3, -.8, .45), (19.0, .1, .48), (20.2, .7, .4)):
            shrub(m, x, y, grade(y), r, "547447" if r > .46 else "6d8a50", 7)
        shrub(m, out, side, grade(side)+1.3, .22, "7b9a5b", 6)


def build(m):
    mass(m)
    front(m)
    dormers(m)
    back(m)
    garden(m)
