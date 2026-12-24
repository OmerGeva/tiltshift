"""Denny Chimes, the 1929 campanile on the Quad, University of Alabama.

Plan axes are the tower's own: local +y is the Quad side, -y the door side.
Zero is the median lidar ground around the plinth.
"""
from math import atan2, cos, pi, sin
from art import ashlar, brick, glass, metal, pavers, rectangle, washed

PLACE = dict(name="Denny Chimes", at=[-87.546311808, 33.20989368], angle=-8,
             group="attraction", view=[0, 0, 16.5, 19.75, 62, -32], detail=60,
             anchor=[0, 0, 37], replace=[])

STONE = washed("e9e3d6")
SHADE = washed("d3cbbb")
COPING = ashlar("ded7c8")
BRICK = brick("ac5e44")
VOID = glass("1d2731")
IRON = metal("33404a")
DOOR = metal("40342c")
SLATE = pavers("7f939b")
WALK = "cdc1ac"
HEDGE = "4d7a3a"

# Lidar levels, metres above grade.
TERRACE = .71
CORNICE = 6.10
SHAFT = 7.00
CROWN = 27.00
EAVES = 32.55
# Half width and top of every course of the stepped roof.
ROOF = [(1.88, 33.10), (1.52, 33.70), (1.20, 34.30), (.87, 34.92), (.66, 35.58)]
PEAK = 35.87


def square(r):
    return rectangle(0, 0, 2*r, 2*r)


def block(m, r, z, top, paint, cap=None):
    m.prism(square(r), z, top, paint, cap)


def notched(r, k):
    """A square with a small re-entrant step at each corner."""
    a = r-k
    return [(-a, -r), (a, -r), (a, -a), (r, -a), (r, a), (a, a),
            (a, r), (-a, r), (-a, a), (-r, a), (-r, -a), (-a, -a)]


def sides(m, r):
    """South, east, north, west walls, each walking left to right as seen."""
    return m.walls(square(r))


def terrace(m):
    n = 5.2
    treads = [(5.32, TERRACE), (5.74, .53), (6.16, .35), (6.58, .18)]
    m.prism(square(n), -.35, TERRACE, COPING)
    m.cap(square(4.72), TERRACE+.025, SLATE)
    # Four straight flights. The corners stay open for the planting beds.
    for wall in sides(m, n):
        inner = 0
        for reach, top in treads:
            out = reach-n
            a, b = wall.xy(0, inner), wall.xy(wall.length, inner)
            c, d = wall.xy(wall.length, out), wall.xy(0, out)
            m.prism([d, c, b, a], -.35, top, COPING)
            inner = out


def hedge_ring(m, x, y, w, d, t, h):
    for sx, sy, a, b in ((0, -1, w, t), (0, 1, w, t), (-1, 0, t, d-2*t), (1, 0, t, d-2*t)):
        m.box(x+sx*(w-t)/2, y+sy*(d-t)/2, -.3, a, b, h+.3, HEDGE, bottom=False)


def setting(m):
    with m.drape():
        for x0, y0, x1, y1 in ((-5.2, 6.58, 5.2, 24.5), (-9.4, -4.3, -6.58, 4.3),
                               (6.58, -4.3, 9.4, 4.3), (-1.6, -19, 1.6, -6.58)):
            m.quad((x0, y0, .16), (x1, y0, .16), (x1, y1, .16), (x0, y1, .16), WALK)
        if m.detail:
            for i in range(1, 12):
                y = 6.58+i*17.92/12
                m.quad((-5.2, y-.035, .19), (5.2, y-.035, .19),
                       (5.2, y+.035, .19), (-5.2, y+.035, .19), "b3a894")
            for x in (-2.6, 0, 2.6):
                m.quad((x-.035, 6.58, .19), (x+.035, 6.58, .19),
                       (x+.035, 24.5, .19), (x-.035, 24.5, .19), "b3a894")
    for x in (-7.65, 7.65):
        for y in (-7.85, 7.95):
            hedge_ring(m, x, y, 4.1, 4.1, 1.1, .92)
            # Ground floodlight aimed at the shaft from each bed.
            m.box(x, y, -.2, .5, .5, .62, IRON, bottom=False)
            m.light(x, y, .6, 5.5, "ffe2b4", True)


def eagle(m, sx, sy):
    """Corner figure reduced to a plinth-height body, two wings and a head."""
    a = atan2(sy, sx)
    ca, sa = cos(a), sin(a)
    x, y, z = 2.36*sx, 2.36*sy, 6.5
    if not m.detail:
        m.box(x, y, z, .55, .55, 1.0, STONE, a, bottom=False)
        m.box(x, y, z+1.0, .27, .27, .32, STONE, a, bottom=False)
        return
    m.ellipsoid(x, y, z+.55, .29, .26, .55, STONE, 8, 5, a)
    m.box(x+.06*ca, y+.06*sa, z, .46, .36, .22, STONE, a, bottom=False)
    m.ellipsoid(x+.05*ca, y+.05*sa, z+1.16, .18, .14, .17, STONE, 7, 4, a)
    m.beam((x+.17*ca, y+.17*sa, z+1.17), (x+.29*ca, y+.29*sa, z+1.05), .08, STONE, 4, .03)
    # Each folded wing lies back along one face of the plinth.
    for dx, dy in ((-sx, 0), (0, -sy)):
        ox, oy = (0, .12*sy) if dx else (.12*sx, 0)
        px, py = x+ox, y+oy
        def at(s, h, t):
            return (px+dx*s+(0 if dx else sx*t), py+dy*s+(sy*t if dx else 0), z+h)
        shape = [(0, .1), (.72, 0), (.66, .62), (.45, .95), (.16, .9)]
        flip = (dx*sy if dx else -dy*sx) > 0
        front = [at(s, h, .07) for s, h in shape]
        back = [at(s, h, -.07) for s, h in shape]
        n = len(shape)
        for i in range(1, n-1):
            f = (front[0], front[i], front[i+1])
            g = (back[0], back[i+1], back[i])
            m.tri(*(f if not flip else f[::-1]), STONE)
            m.tri(*(g if not flip else g[::-1]), STONE)
        for i in range(n):
            j = (i+1) % n
            q = (front[i], back[i], back[j], front[j])
            m.quad(*(q if not flip else q[::-1]), STONE)


def base(m):
    r, core, pier = 2.80, 2.66, 1.74
    block(m, core, TERRACE, 5.0, STONE, False)
    for sx in (-1, 1):
        for sy in (-1, 1):
            c = r-pier/2
            m.box(sx*c, sy*c, TERRACE, pier, pier, 5.0-TERRACE, STONE, top=False, bottom=False)
            if m.detail:
                m.box(sx*c, sy*c, TERRACE, pier+.1, pier+.1, .42, STONE, bottom=False)
                m.box(sx*c, sy*c, 4.68, pier+.14, pier+.14, .13, STONE)
                m.box(sx*c, sy*c, 4.81, pier+.24, pier+.24, .1, STONE)
    # Architrave, blank frieze and projecting cornice.
    block(m, 2.82, 5.0, 5.22, STONE)
    block(m, 2.76, 5.22, 5.72, STONE, False)
    m.prism(square(2.80), 5.70, 5.86, SHADE, False, square(3.06), bottom=True)
    m.prism(square(3.17), 5.86, CORNICE, STONE, bottom=True)
    # Second moulded course, then the plain plinth under the brick.
    block(m, 2.86, CORNICE, 6.32, STONE)
    m.prism(square(2.78), 6.32, 6.50, STONE, None, square(2.66))
    block(m, 2.42, 6.50, SHAFT, STONE)
    for sx in (-1, 1):
        for sy in (-1, 1):
            eagle(m, sx, sy)
    south, *others = sides(m, core)
    mid = south.length/2
    south.panel(mid, TERRACE+.03, 1.16, 3.0, DOOR, .05)
    if m.detail:
        for s in (-.72, .72):
            south.box(mid+s, TERRACE, .27, .16, 3.2, STONE, .08)
            south.box(mid+s*1.3, 3.35, .17, .24, .55, STONE, .12)
        south.box(mid, 3.71, 1.71, .16, .24, STONE, .08)
        south.box(mid, 3.95, 2.1, .36, .16, STONE, .18)
        # Transom grille and a six-panel door.
        south.panel(mid, 3.08, 1.06, .56, VOID, .07)
        south.box(mid, 3.0, 1.16, .08, .07, IRON, .08)
        for a, b in ((-.5, .5), (.5, -.5)):
            m.beam(south.pt(mid+a, 3.1, .1), south.pt(mid+b, 3.62, .1), .02, IRON, 4)
        m.beam(south.pt(mid, 3.1, .1), south.pt(mid, 3.62, .1), .02, IRON, 4)
        for s in (-.26, .26):
            for z, h in ((.95, .85), (1.9, .55), (2.55, .33)):
                south.panel(mid+s, z, .36, h, metal("57483c"), .075)
        for wall in others:
            s = wall.length/2
            for dx in (-.66, .66):
                wall.box(s+dx, 1.75, .07, .08, 2.45, SHADE, .03)
            for z in (1.75, 4.13):
                wall.box(s, z, 1.25, .08, .07, SHADE, .03)


def shaft(m):
    low, high = 2.29, 2.11
    m.prism(notched(low, .17), SHAFT, CROWN, BRICK, False, notched(high, .16))
    lean = atan2(low-high, CROWN-SHAFT)
    # One narrow slot at each of three landings on every face.
    for z in (9.6, 17.0, 24.7):
        r = low-(low-high)*(z-SHAFT)/(CROWN-SHAFT)
        drop = 1.25*sin(lean)
        for wall in sides(m, r):
            s = wall.length/2
            def strip(w, a, b, out, paint):
                k = drop/1.25
                m.quad(wall.pt(s-w/2, z+a, out-a*k), wall.pt(s+w/2, z+a, out-a*k),
                       wall.pt(s+w/2, z+b, out-b*k), wall.pt(s-w/2, z+b, out-b*k), paint)
            strip(.42, 0, 1.25, .035, VOID)
            if m.detail:
                strip(.07, .0, 1.0, .06, SHADE)
                wall.box(s, z-.1, .54, .1, .1, STONE, .03)


def floodlight(m):
    """Spill from the four ground fixtures, fading up the brick."""
    for sx, sy in ((0, -1), (1, 0), (0, 1), (-1, 0)):
        for i, tint in enumerate(("a48b70", "9a8269", "907a62", "86715b", "7c6954")):
            m.light(4.6*sx, 4.6*sy, 9+3.6*i, 6.6, tint)


def crown(m):
    m.prism(square(2.16), CROWN-.14, CROWN, SHADE, False, square(2.30), bottom=True)
    block(m, 2.34, CROWN, 27.50, STONE)
    foot, head, r = 27.50, 31.15, 2.03
    # Corner piers and two square pillars frame three tall openings a side.
    block(m, 1.70, foot, head, VOID, False)
    for sx in (-1, 1):
        for sy in (-1, 1):
            c = r-.36
            m.box(sx*c, sy*c, foot, .72, .72, head-foot, STONE, top=False, bottom=False)
    for wall in sides(m, r):
        for s in (-.498, .498):
            wall.box(wall.length/2+s, foot, .37, .36, head-foot, STONE, -.18, False)
        if m.detail:
            for s in (-.498, .498):
                wall.box(wall.length/2+s, 30.72, .41, .1, .09, STONE, .0)
            for s in (-.355, .355):
                wall.box(wall.length/2+s*(r-.355)/.355, 30.72, .74, .1, .09, STONE, .0)
            # Open iron grilles, set back between the pillars.
            for c in (-.997, 0, .997):
                w = .29
                for i in range(6):
                    z0 = foot+.06+i*.6
                    z1 = z0+.6
                    p = wall.length/2+c
                    m.beam(wall.pt(p-w, z0, -.27), wall.pt(p+w, z1, -.27), .018, IRON, 3)
                    m.beam(wall.pt(p+w, z0, -.27), wall.pt(p-w, z1, -.27), .018, IRON, 3)
                    m.beam(wall.pt(p-w, z1, -.27), wall.pt(p+w, z1, -.27), .02, IRON, 3)
    block(m, 2.05, head, 31.45, STONE, False)
    m.cap(square(2.05)[::-1], head, SHADE)
    block(m, 2.12, 31.45, 31.55, STONE)
    block(m, 2.06, 31.55, 32.02, STONE, False)
    if m.detail:
        # Plain discs along the upper frieze.
        for wall in sides(m, 2.06):
            for i in range(4):
                s = wall.length*(i+.5)/4
                rim = [wall.pt(s+.13*cos(pi*j/5), 31.79+.13*sin(pi*j/5), .03) for j in range(10)]
                for j in range(1, 9):
                    m.tri(rim[0], rim[j], rim[j+1], SHADE)
    m.prism(square(2.08), 32.02, 32.24, SHADE, False, square(2.30), bottom=True)
    block(m, 2.37, 32.24, EAVES, STONE)
    m.cap(square(2.37)[::-1], 32.24, SHADE)
    z = EAVES
    for half, top in ROOF:
        block(m, half, z, top, STONE)
        z = top
    ring = square(ROOF[-1][0])
    for a, b in zip(ring, ring[1:]+ring[:1]):
        m.tri((*a, z), (*b, z), (0, 0, PEAK), STONE)


def build(m):
    setting(m)
    terrace(m)
    base(m)
    shaft(m)
    floodlight(m)
    crown(m)
