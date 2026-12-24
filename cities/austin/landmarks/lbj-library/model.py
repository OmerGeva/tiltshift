"""LBJ Presidential Library · Austin, Texas.

Local axes follow the building. Heights on the tower are written above the
plaza, which lidar puts 0.15 m over the local grade. DECK adds enough to clear
the smoothed terrain.
"""
from math import pi
from art import glass, metal, rectangle, turf, window
from details import bench

PLACE = {'name': 'LBJ Presidential Library',
 'at': [-97.7292228, 30.28589782],
 'angle': -14.86,
 'group': 'building',
 'order': 16,
 'view': [-3, -9, 9, 18.3, 66, 43],
 'detail': 67,
 'replace': [[-0.0, 0.0, 3, 3]],
 'clear': [[6.9, -11.4, 76.6, 97.4]],
 'anchor': [-5.5, -2.4, 30.4]}

DECK = .62
CX, CY = -5.5, -2.4          # centre of the lidar roof
HX, HY = 18.75, 30.6         # half width and half length of the tenth floor
WALL, INNER = 14.18, 12.9    # top of the bearing walls, 15 ft inside the roof
SET = HY-4.57                # recessed end walls
MOD = 4.572                  # 15 ft paving module

STONE = ("e9e1cf", "e5ddca")
SMOOTH = "ece5d5"
CONCRETE = "d9d3c4"
SOFFIT = "b9b3a4"
DARK = "2b2e30"
PANE = glass("2c3a44")
ROOM = window("50565a")


def flare(z):
    """Outer face of a bearing wall. Eight feet thick at the plaza."""
    return WALL+(2.44-(WALL-INNER))*(1-z/19.65)**2


def extrude(m, side, profile, y0, y1, paint, *, open=()):
    """Extrude a clockwise-from-below (x,z) section along y on either flank."""
    def p(q, y): return (CX+side*q[0], CY+y, DECK+q[1])
    def face(a, b, c, d, tint):
        m.quad(*((a, b, c, d) if side > 0 else (d, c, b, a)), tint)
    n = len(profile)
    for i in range(n):
        if i not in open:
            a, b = profile[i], profile[(i+1) % n]
            face(p(a, y0), p(a, y1), p(b, y1), p(b, y0), paint)
    a, b, c, d = profile
    face(p(a, y0), p(b, y0), p(c, y0), p(d, y0), paint)
    face(p(d, y1), p(c, y1), p(b, y1), p(a, y1), paint)


def plaza(m):
    west, east, south, north = -31.65, 45.35, -56, 37.4
    edge = [(west, -60.5), (-19.9, -60.5), (-19.9, south), (east, south),
            (east, north), (west, north)]
    m.prism(edge, -10, DECK, STONE[1], cap=False)
    # Terrazzo squares are inlaid in the pale frame, sharing one plane.
    beds = [(26.5, y, 12.1, 12.1) for y in (15.95, -2.33, -20.7)]
    squares = []
    for i in range(-6, 12):
        for j in range(-12, 9):
            x, y = CX+(i+.5)*MOD, CY+j*MOD
            r = 1.42
            if not (west+1.2 < x-r and x+r < east-.4 and south+1.4 < y-r and y+r < north-1.1):
                continue
            if abs(x-CX) < 15.4+r and abs(y-CY) < HY:
                continue
            if any(abs(x-a) < w/2+r and abs(y-b) < d/2+r for a, b, w, d in beds):
                continue
            squares.append(rectangle(x, y, 2*r, 2*r))
    m.cap(edge, DECK, "ded7c7", [q[::-1] for q in squares])
    for q in squares:
        m.quad(*[(*p, DECK) for p in q], "8d8984")

    def parapet(x, y, w, d):
        m.box(x, y, DECK, w, d, .87, SMOOTH, bottom=False)
    parapet(west+.52, (north-60.5)/2, 1.04, north+60.5)
    parapet((west+1.04+36)/2, north-.47, 36-west-1.04, .94)
    parapet((-19.9+40.5)/2, south+.55, 60.4, 1.1)
    parapet((west+1.04-19.9)/2, -60.15, -19.9-west-1.04, .7)

    # Broad steps fall east along the retaining wall until they reach grade.
    x0, x1, grade = -19.9, 3.1, .158
    lo, hi = -60.5, -59.8
    n = 13
    run = (x1-x0)/n
    if m.detail:
        for k in range(n):
            # Offset keeps every tread clear of z=0, where flat faces are culled.
            x, top = x0+k*run, DECK-grade*(k+.71)*run
            m.quad((x, hi, top), (x+run, hi, top), (x+run, south, top), (x, south, top),
                   SMOOTH if k % 2 else "dcd4c3")
            m.quad((x, hi, top), (x, south, top), (x, south, min(DECK, top+grade*run)),
                   (x, hi, min(DECK, top+grade*run)), "c3baa8")
    else:
        m.quad((x0, hi, DECK-.1), (x1, hi, DECK-.1-grade*(x1-x0)),
               (x1, south, DECK-.1-grade*(x1-x0)), (x0, south, DECK-.1), SMOOTH)
    a, b = DECK+.87, DECK+.87-grade*(x1-x0)
    m.quad((x0, lo, -10), (x1, lo, -10), (x1, lo, b), (x0, lo, a), STONE[1])
    m.quad((x1, hi, -10), (x0, hi, -10), (x0, hi, a), (x1, hi, b), STONE[1])
    m.quad((x0, lo, a), (x1, lo, b), (x1, hi, b), (x0, hi, a), SMOOTH)
    m.quad((x1, lo, -10), (x1, hi, -10), (x1, hi, b), (x1, lo, b), STONE[1])

    for k, (x, y, w, d) in enumerate(beds):
        m.box(x, y, DECK, w, d, .42, "77736d", bottom=False, top=False)
        m.cap(rectangle(x, y, w, d), DECK+.42, "8b8780", [rectangle(x, y, w-.7, d-.7)[::-1]])
        m.cap(rectangle(x, y, w-.7, d-.7), DECK+.42, turf("71894f"))
        for j, (u, v) in enumerate([(-4.4, -3.7), (-3.6, 2.7), (.3, -.6), (3.8, 3.9), (4, -3.5)]):
            m.tree(x+u, y+v*(1 if k % 2 else -1), DECK+.4, 1.5+.42*((j+k) % 4), "oak")

    # Flag on the east side of the plaza, level with the southern end.
    x, y = 35, -28.6
    m.column(x, y, DECK, .16, 21, metal("4a4b4a"), 6, .09)
    top = DECK+20.6
    for back in (False, True):
        for u0, u1, z0, z1, tint in ((0, 1.35, 1.0, 2.1, "3b4a72"), (1.35, 3.6, 1.0, 2.1, "b9504b"),
                                     (0, 3.6, 0, 1.0, "d9c9c2")):
            q = [(x+.1+u0, y-.2*u0, top-2.1+z0), (x+.1+u1, y-.2*u1, top-2.1+z0),
                 (x+.1+u1, y-.2*u1, top-2.1+z1), (x+.1+u0, y-.2*u0, top-2.1+z1)]
            m.quad(*(q[::-1] if back else q), tint)


def rooms(w, z, height, count, lit, trim, *, out=.05):
    """Dark glazing divided into bays, with the same few rooms lit at any scale."""
    step = w.length/count
    w.panel(w.length/2, z, w.length, height, PANE, out-.03)
    for k in lit:
        w.panel(step*(k+.5), z+.12, step-.3, height-.24, ROOM, out)
    if m_detail(w):
        for k in range(1, count):
            w.panel(step*k, z, .16, height, trim, out+.05)


def m_detail(w):
    return w.model.detail


def end(m, sign):
    """Entrance, balcony and blank panel between the walls. South is -1."""
    def wall(half, y):
        a, b = (CX-half, CY+sign*y), (CX+half, CY+sign*y)
        return m.wall(a, b) if sign < 0 else m.wall(b, a)
    box = lambda y, z, w, d, h, tint, **k: m.box(CX, CY+sign*y, DECK+z, w, d, h, tint, **k)
    south = sign < 0
    rooms(wall(INNER, 24.6), DECK, 2.95, 10, (1, 3, 4, 6, 8) if south else (2, 5, 6), DARK)
    box((24.6+HY-.12)/2, 2.95, 2*INNER, HY-.12-24.6, .95, SMOOTH)
    if m.detail:
        for k in range(9):
            m.box(CX+(k-4)*2.8, CY+sign*(HY-.5), DECK+3.9, 1.0, .3, .42, CONCRETE, bottom=False, top=False)
    else:
        box(HY-.7, 3.9, 2*INNER, .1, .42, SOFFIT, top=False, bottom=False)
    box(HY-.5, 4.32, 2*INNER, .42, .5, SMOOTH)
    rooms(wall(INNER, SET-.3), DECK+3.9, 2.5, 10, (2, 3, 7) if south else (0, 6), DARK)
    w = wall(INNER, SET)
    for k in range(5):
        w.panel(INNER, DECK+6.4+k*2.65, 2*INNER, 2.65, STONE[k % 2], 0)
    m.quad(w.pt(0, DECK+6.4, -.35), w.pt(2*INNER, DECK+6.4, -.35),
           w.pt(2*INNER, DECK+6.4), w.pt(0, DECK+6.4), SOFFIT)
    # Deep edge beam and coffers under the tenth floor.
    box(HY-.6, 19.95, 2*HX-1.6, .7, 2, SMOOTH)
    if m.detail:
        for k in range(8):
            m.box(CX+(k-3.5)*3.2, CY+sign*(SET+HY-.95)/2, DECK+20.45, .42, HY-.95-SET, 1.5,
                  CONCRETE, top=False)
    # Open loggia with set-back glazing.
    box(HY-.25, 21.95, 2*HX-1, .5, 1.1, STONE[0])
    a, b = CY+sign*(SET-.2), CY+sign*(HY-.5)
    m.cap(rectangle(CX, (a+b)/2, 2*HX-1, abs(b-a)), DECK+22.35, CONCRETE)
    rooms(wall(HX-.5, SET), DECK+22.35, 3, 14, (2, 3, 8, 11) if south else (1, 6, 7, 12), "5b5d5c")


def tower(m):
    levels = [19.65*k/7 for k in range(8)]
    for side in (-1, 1):
        for k, (a, b) in enumerate(zip(levels, levels[1:])):
            extrude(m, side, [(flare(a), a), (flare(b), b), (INNER, b), (INNER, a)],
                    -HY+.25, HY-.25, STONE[k % 2], open=(1, 3) if k < 6 else (3,))
        # The floor above bears on a dark recessed joint.
        m.box(CX+side*13.4, CY, DECK+19.65, .72, 2*HY-1.4, 2.3, DARK, top=False, bottom=False)
        m.box(CX+side*(HX-.25), CY, DECK+21.95, .5, 2*HY, 4.75, STONE[0])
        if m.detail:
            w = m.wall((CX+side*HX, CY-side*HY), (CX+side*HX, CY+side*HY))
            for j in range(1, 13):
                w.panel(w.length*j/13, DECK+21.95, .07, 4.75, "cfc6b3", .02)
        # Thirteen tapered beams carry each long overhang.
        for j in range(13):
            y = (j-6)*4.72
            shape = [(17.55, 19.95), (18.4, 21.95), (13.76, 21.95), (13.76, 19.95)]
            for u, w in (((-.68, .44), (.68, .44)) if m.detail else ((0, 1.8),)):
                extrude(m, side, shape, y+u-w/2, y+u+w/2, SMOOTH, open=(1, 2))
            if m.detail:
                extrude(m, side, [(17.2, 20.15), (17.95, 21.95), (13.76, 21.95), (13.76, 20.15)],
                        y-.46, y+.46, "4a4c4b", open=(1, 2))
    m.cap(rectangle(CX, CY, 2*INNER, 2*SET), DECK+19.65, DARK)
    for sign in (-1, 1):
        x, y = CX, CY+sign*(SET-.35)
        w = m.wall((x-INNER, y), (x+INNER, y)) if sign < 0 else m.wall((x+INNER, y), (x-INNER, y))
        w.panel(INNER, DECK+19.65, 2*INNER, 2.3, DARK, 0)
    m.cap(rectangle(CX, CY, 2*HX-1, 2*HY-1)[::-1], DECK+21.95, SOFFIT)
    m.box(CX, CY, DECK+25.35, 2*HX-1, 2*HY, 1.35, STONE[0], top="d8d3c6")
    end(m, -1)
    end(m, 1)


def roof(m):
    z = DECK+26.7
    pale, edge = "e4e0d5", "bcb7aa"
    # Northern plant deck with a raised centre.
    m.box(-5.5, 4.5, z, 15.1, 21, 1.5, edge, bottom=False, top=pale)
    m.box(-5.52, 4.5, z+1.5, 6.2, 9.2, 1.0, metal("c9cac5"), bottom=False, top="efeee8")
    # Southern platform with its broad disc and a smaller round housing.
    m.box(-5.45, -18.2, z, 18.4, 24.2, .7, edge, bottom=False, top="d2cdc0")
    n = 28 if m.detail else 16
    m.column(-5, -15.2, z+.7, 8.1, .22, edge, n, cap=pale)
    m.column(-5.2, -26.6, z+.7, 3.6, .85, "cdc8bb", n//2, cap="efece3")
    m.box(-16.8, -15.5, z, 1.7, 1.7, .12, edge, bottom=False, top=DARK)
    if m.detail:
        for x, y, w, d in ((-11.4, 4.5, .3, 15), (.4, 4.5, .3, 15)):
            m.box(x, y, z+1.5, w, d, .3, metal("8c8f8d"), bottom=False)
        for j in range(5):
            m.box(-5.52, 1+j*1.75, z+2.5, 5.2, .14, .08, "c4c5c0", bottom=False)


def build(m):
    plaza(m)
    tower(m)
    roof(m)
    for sign in (-1, 1):
        m.light(CX, CY+sign*27.5, DECK+2.6, 8.5, "ffdb9b")
        for y in (-18, 0, 18):
            m.light(CX+sign*18.5, CY+y, DECK+.7, 8, "ffdfae")
    if m.detail:
        for x in (-12, 1):
            bench(m, x, CY-27.6, DECK, 3.2, 0)
