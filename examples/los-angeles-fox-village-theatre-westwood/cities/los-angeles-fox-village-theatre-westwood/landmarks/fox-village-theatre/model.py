"""The 1931 Fox theatre at Broxton and Weyburn in Westwood Village.

The origin is the centre of the six-sided tower, whose piers point north and
south. The auditorium lies to the west. Heights and outlines follow federal
lidar. Sign faces are blank and the ornament is an original simplification.
"""
from math import cos, pi, radians, sin

from art import (circle, glass, leaf, lit, metal,
                 pavers, rectangle, shingle, warm, washed)

def site(x, y):
    """Lidar survey offsets, east and north, in the tower's own frame."""
    x, y, c, s = x-12.72, y+11.75, cos(radians(.7)), sin(radians(.7))
    return x*c+y*s, y*c-x*s


CANOPY = [(-3, -8.4), (0, -8.6), (7.45, -4.3), (7.45, 4.3), (3.5, 6.55), (.3, 4.6), (-3, 4.6)]
FORECOURT = [(-2.9, -13), (6.8, -13), (13, -8), (13, 5.4), (9.4, 7.3), (3.6, 6.6), (.3, 4.7), (-2.9, 4.7)]

PLACE = dict(
    name="Fox Village Theatre", at=[-118.447312069, 34.062694448], angle=.7,
    group="attraction", view=[-8, 0, 19, 18.8, 61, -42], detail=62,
    replace=[
        [-38.5, -4.65, -8.95, 42.2],
        [-35.7, -12, -9.2, -4.65],
        [(-8.95, -4.5), (-3, -8.4), (0, -8.6), (7.45, -4.3), (7.45, 4.3), (3.5, 6.55), (.3, 4.6), (-8.95, 4.8)],
        [site(*p) for p in ((3.4, -16.4), (3.4, -24.8), (-13, -35.6), (-9.7, -42.5), (-6.8, -46.9), (13.7, -33.4), (9.7, -26.8), (9.7, -16.4))],
    ],
    lot=dict(surface="plaza", ground=[
        (-40.6, -5.8), (-36.8, -13.1), (-22, -13.1), (-27.1, -23.9), (-23.8, -31.4), (-20.3, -36.6), (2.4, -21.8), (1.2, -19), (7.2, -13.1), (13.1, -8.1), (13.1, 5.5),
        (9.4, 7.4), (3.4, 7.3), (.1, 5.7), (-7.8, 5.7), (-7.8, 43.3), (-39.6, 43.3)]),
)

WHITE = "f1ede2"
SHADE = "dcd7ca"
RELIEF = "e5e0d3"
FRIEZE = "cdc6b6"
PLANT = "b4b8b8"
GLOW = washed("ece6d9")
ROOF = "d9d9d5"
LOW_ROOF = "c9c8c2"
TILE = shingle("b9684b")
RIDGE = "9c553e"
SHADE_CLOTH = "3f7a6b"
GOLD = "d3a743"
BLUE = metal("4d78ad")
STEEL = metal("9fb3c6")
SILVER = metal("d8dee2")
TUBE = lit("b9ccff")
BOARD = lit("cdbd98")
DARK = glass("38424a")
WOOD = "7d4a31"
AWNING = "2f68a4"
HEDGE = leaf("56743d")
STONE = pavers("a98d7c")

W, S, E, N = -38.5, -4.65, -8.95, 38.6


# ---- tower ----------------------------------------------------------------

def star(r, apothem, w):
    """Hexagon with a square pier of width w standing out at every corner."""
    ring = []
    inner = (apothem-w/4)/cos(pi/6)
    for k in range(6):
        a = radians(30+60*k)
        c, s = cos(a), sin(a)
        for d, t in ((inner, -w/2), (r, -w/2), (r, w/2), (inner, w/2)):
            ring.append((d*c-t*s, d*s+t*c))
    return ring


def stack(m, levels, w, tint, cap=None):
    for (z0, r0, a0), (z1, r1, a1) in zip(levels, levels[1:]):
        m.prism(star(r0, a0, w), z0, z1, tint, cap=False, roof=star(r1, a1, w))
    z, r, a = levels[-1]
    m.cap(star(r, a, w), z, cap or tint)


def corner(k, r):
    a = radians(30+60*k)
    return r*cos(a), r*sin(a), a


def flats(m, apothem):
    """The six recessed faces, as walls that run counterclockwise."""
    half = apothem*.57735
    for k in range(6):
        a = radians(60*k)
        c, s = cos(a), sin(a)
        yield k, m.wall((apothem*c+half*s, apothem*s-half*c), (apothem*c-half*s, apothem*s+half*c)), half


def shield(m, wall, s, z):
    """A plain oval cartouche."""
    n = 14 if m.detail else 6
    for rx, rz, out, tint in ((1, 1.35, .1, SHADE), (.8, 1.1, .2, WHITE), (.52, .72, .27, RELIEF)):
        ring = [wall.pt(s+rx*cos(2*pi*i/n), z+rz*sin(2*pi*i/n), out) for i in range(n)]
        for i in range(1, n-1):
            m.tri(ring[0], ring[i], ring[i+1], tint)
        if not m.detail:
            break


def tower(m):
    m.cap(star(4.55, 3.42, 1.15)[::-1], 4.06, WHITE)
    stack(m, [(4.06, 4.62, 3.42), (6.6, 4.5, 3.4), (8.6, 4.27, 3.34), (23.15, 4.13, 3.28)], 1.12, WHITE, SHADE)
    for k, wall, half in flats(m, 3.38):
        shield(m, wall, half, 9.5)
    for k in range(6):
        x, y, a = corner(k, 3.62)
        m.box(x, y, 23.15, 1.02, 1.16, .62, WHITE, a, bottom=False)
        if m.detail:
            # Compact blocks where the carved figures crouch.
            x, y, a = corner(k, 4.08)
            m.box(x, y, 23.02, .3, .74, .46, RELIEF, a)
            x, y, a = corner(k, 3.86)
            m.box(x, y, 23.77, .42, .46, .24, RELIEF, a, bottom=False)

    # Open colonnade around a slender core.
    stack(m, [(23.15, 2.35, 1.93), (29.25, 2.3, 1.9)], .72, GLOW)
    for k in range(6):
        x, y, a = corner(k, 3.25)
        m.column(x, y, 23.77, .4, .24, WHITE, 12 if m.detail else 5)
        m.column(x, y, 24.01, .33, 4.6, WHITE, 12 if m.detail else 5, .29, cap=False)
        m.column(x, y, 28.6, .3, .65, RELIEF, 12 if m.detail else 5, .46, cap=False)
    m.cap(star(3.62, 2.1, .95)[::-1], 29.25, SHADE)
    stack(m, [(29.25, 3.62, 2.1), (30.05, 3.62, 2.1)], .95, WHITE)
    m.cap(star(3.86, 2.24, 1.2)[::-1], 30.05, SHADE)
    stack(m, [(30.05, 3.86, 2.24), (30.5, 3.9, 2.26)], 1.2, WHITE)
    if m.detail:
        stack(m, [(29.62, 3.7, 2.15), (29.74, 3.7, 2.15)], 1.03, RELIEF)

    # Swept buttresses rise to the sign.
    stack(m, [(30.5, 3.3, 1.92), (30.92, 3.12, 1.88), (31.3, 2.62, 1.82), (32.1, 2.24, 1.76),
              (33.6, 2.02, 1.66), (36.2, 1.82, 1.52)], .66, GLOW)
    stack(m, [(36.2, 1.94, 1.6), (36.5, 1.96, 1.62)], .76, WHITE, SHADE)
    if m.detail:
        for k in range(6):
            x, y, a = corner(k, 3.28)
            t = (-sin(a)*.38, cos(a)*.38)
            m.beam((x-t[0], y-t[1], 30.8), (x+t[0], y+t[1], 30.8), .3, WHITE, 9)

    # Blank sign with stepped tubes and scrolls.
    steps = [(36.5, 38.75, 1.52), (38.75, 40.75, 1.4), (40.75, 42.5, 1.28)]
    m.prism(circle(0, 0, 1.24, 6, pi/6), 36.5, 42.55, BLUE)
    for k in range(6):
        for z0, z1, r in steps:
            x, y, a = corner(k, r-.2)
            m.box(x, y, z0, .4, .5, z1-z0-.18, BLUE, a, top=SILVER, bottom=False)
            x, y, a = corner(k, r+.03)
            m.box(x, y, z0+.1, .09, .17, z1-z0-.5, TUBE, a, top=None if m.detail else False, bottom=False)
            if m.detail:
                x, y, a = corner(k, r+.02)
                t = (-sin(a)*.3, cos(a)*.3)
                m.beam((x-t[0], y-t[1], z1-.18), (x+t[0], y+t[1], z1-.18), .17, SILVER, 8)
    if m.detail:
        for k, wall, half in flats(m, 1.085):
            wall.panel(half, 36.75, .76, 5.5, metal("3f69a0"), .02)
            for t in (-.4, .4):
                wall.panel(half+t, 36.65, .06, 5.7, SILVER, .035)
            wall.panel(half, 42.3, .86, .08, SILVER, .035)
    # Crown and finial.
    m.prism(circle(0, 0, 1.28, 6, pi/6), 42.55, 44.05, BLUE, roof=circle(0, 0, .86, 6, pi/6), cap=STEEL)
    for k in range(6):
        a = radians(60*k)
        for t in ((-.24, 0, .24) if m.detail else (0,)):
            p, q = (1.14*cos(a)-t*sin(a), 1.14*sin(a)+t*cos(a)), (.8*cos(a)-t*sin(a), .8*sin(a)+t*cos(a))
            m.beam((*p, 42.72), (*q, 43.86), .055, TUBE, 4)
        if m.detail:
            x, y, a = corner(k, 1.1)
            m.box(x, y, 42.5, .34, .1, 1.05, STEEL, a)
            x, y, a = corner(k, .84)
            m.box(x, y, 43.7, .3, .1, .68, STEEL, a)
    m.column(0, 0, 44.05, .72, .62, BLUE, 6, .27, phase=pi/6)
    m.column(0, 0, 44.67, .27, 1.3, BLUE, 6, .24, phase=pi/6)
    m.column(0, 0, 45.97, .12, .3, TUBE, 6)
    if m.detail:
        m.column(0, 0, 44.67, .4, .07, STEEL, 6)
        for k in range(6):
            x, y, a = corner(k, .29)
            m.box(x, y, 44.85, .06, .1, 1.05, TUBE, a)
    for k in range(3):
        a = radians(120*k-60)
        m.light(3.9*cos(a), 3.9*sin(a), 25.2, 6.5, "ffe2b8")
        m.light(2.6*cos(a), 2.6*sin(a), 39.2, 5.2, "7f9dff")


# ---- auditorium -----------------------------------------------------------

def crest(m, wall, z=11.55, out=0.):
    """Scalloped parapet with a small finial between bays."""
    n = round(wall.length/1.46)
    w = wall.length/n
    back = -.32
    for i in range(n):
        s = i*w
        cuts = (0, .22, .5, .78, 1) if m.detail else (0, .5, 1)
        top = [z+.12+.5*(2*u-1)**2 for u in cuts]
        for (u, a), (v, b) in zip(zip(cuts, top), zip(cuts[1:], top[1:])):
            f0, f1 = wall.pt(s+u*w, a, out), wall.pt(s+v*w, b, out)
            b0, b1 = wall.pt(s+u*w, a, back), wall.pt(s+v*w, b, back)
            m.quad(wall.pt(s+u*w, z, out), wall.pt(s+v*w, z, out), f1, f0, WHITE)
            m.quad(wall.pt(s+v*w, 11, back), wall.pt(s+u*w, 11, back), b0, b1, SHADE)
            m.quad(f0, f1, b1, b0, WHITE)
        if i:
            x, y = wall.xy(s, -.14)
            m.column(x, y, z+.5, .17, .56, WHITE, 6 if m.detail else 4, .05 if m.detail else 0, phase=pi/4)
        if m.detail:
            # Plain roundels in the frieze.
            for q, tint, out in ((.5, FRIEZE, .055), (.27, WHITE, .065)):
                ring = [wall.pt(s+w/2+q*cos(pi*j/5), 10.83+q*sin(pi*j/5), out) for j in range(10)]
                for j in range(1, 9):
                    m.tri(ring[0], ring[j], ring[j+1], tint)
            wall.panel(s, 10.2, .13, 1.4, WHITE, .1)
            if i % 2:
                wall.panel(s, 1.2 if wall.b[1] != wall.a[1] else 7.3, .07, 8.6 if wall.b[1] != wall.a[1] else 2.5, SHADE, .03)
    wall.box(wall.length/2, 9.93, wall.length, .24, .2, WHITE, .02)
    wall.panel(wall.length/2, 10.13, wall.length, 1.42, RELIEF, .045)


def beast(m, x, y, a):
    """Abstract winged corner finial, facing direction a."""
    n = 16 if m.detail else 6
    m.column(x, y, 6.5, .3, .75, SHADE, n, 1.15, cap=False)
    m.column(x, y, 7.25, 1.15, 4.75, WHITE, n)
    m.column(x, y, 9.93, 1.27, .2, WHITE, n)
    m.column(x, y, 12, 1.25, .2, WHITE, n)
    c, s = cos(a), sin(a)
    def at(u, v): return x+u*c-v*s, y+u*s+v*c
    m.column(*at(.1, 0), 12.2, .42, .9, WHITE, 8 if m.detail else 5, .26)
    m.column(*at(.24, 0), 13.05, .25, .42, WHITE, 8 if m.detail else 5, .14)
    # Swept wings, a thin solid on each side.
    for t in (-1, 1):
        wing = [(.3, 12.25), (.72, 12.3), (1.3, 13.3), (1.36, 13.7), (.36, 13.62)]
        front = [(*at(.02-.14*v, t*v), z) for v, z in wing]
        back = [(*at(-.24-.14*v, t*v), z) for v, z in wing]
        if t < 0:
            front, back = back, front
        for i in (1, 2, 3):
            m.tri(front[0], front[i], front[i+1], WHITE)
            m.tri(back[0], back[i+1], back[i], WHITE)
        for i in range(1, 5):
            j = (i+1) % 5
            m.quad(front[i], back[i], back[j], front[j], WHITE)


def vault(m):
    """A shallow curved roof. Both ends dip below the flat deck at the parapet."""
    n = 12 if m.detail else 5
    x0, x1 = W+.3, E-.3
    rows = [(S+.3, 2.45), (S+3.4, 1.2), (S+7, 0), (31.4, 0), (34.6, .95), (N-.5, 2.4)]
    def p(i, row):
        u = i/n
        return x0+(x1-x0)*u, row[0], 11.05+3.06*(1-(2*u-1)**2)-row[1]
    for r, q in zip(rows, rows[1:]):
        for i in range(n):
            m.quad(p(i, r), p(i+1, r), p(i+1, q), p(i, q), ROOF)
    for row, step in ((rows[0], 1), (rows[-1], -1)):
        for i in range(n)[::step]:
            a, b = (p(i, row), p(i+1, row))[::step]
            if min(a[2], b[2]) > 11:
                m.quad((*a[:2], 11), (*b[:2], 11), b, a, ROOF)


def auditorium(m):
    ring = rectangle((W+E)/2, (S+N)/2, E-W, N-S)
    m.prism(ring, -.4, 11.55, WHITE, cap=False)
    south, east, north, west = m.walls(ring)
    m.quad((W, S, 11.02), (E, S, 11.02), (E, N, 11.02), (W, N, 11.02), ROOF)
    vault(m)
    for wall in (south, east, west):
        crest(m, wall)
    north.box(north.length/2, 11.5, north.length, .5, 1.12, WHITE, -.25)
    beast(m, W+.1, S+.1, radians(225))
    beast(m, E-.1, S+.1, radians(315))

    # Stage range with its lean-to roof and two ventilators.
    a, b, y = W, E, 42.2
    m.quad((b, y, -.4), (a, y, -.4), (a, y, 8.05), (b, y, 8.05), WHITE)
    m.quad((a, y, -.4), (a, N, -.4), (a, N, 10.35), (a, y, 8.05), WHITE)
    m.quad((b, N, -.4), (b, y, -.4), (b, y, 8.05), (b, N, 10.35), WHITE)
    m.quad((a, N, 10.35), (b, N, 10.35), (b, y, 8.05), (a, y, 8.05), LOW_ROOF)
    for x in (-28.4, -19.8):
        m.box(x, 40.35, 8.6, 1.1, 1.1, 3.45, SHADE, bottom=False)
        m.box(x, 40.35, 12.05, 1.45, 1.45, .45, LOW_ROOF)
    rear = m.wall((E, y), (W, y))
    rear.panel(15, 0, 3.6, 3.8, SHADE, .05)
    rear.panel(5, 0, 1.2, 2.3, "8c8d88", .05)

    # Louvres and plain service openings on the west side.
    for s, z, w, h in ((40.3, 7.4, 1.15, 2.2), (38.6, 7.4, 1.15, 2.2), (36.9, 8.4, .95, .85), (39.4, 3.7, 1.7, 1.6)):
        west.panel(s, z, w, h, DARK, .06)
        if m.detail:
            for j in range(4):
                west.panel(s, z+h*(j+.4)/4, w, .06, SHADE, .1)
    for s in (13.6, 25.8, 33.4):
        west.panel(s, 0, 1.9, 2.35, "9a9b95", .06)
        west.box(s, 2.55, 2.4, .6, .14, WHITE, .3)
    m.box(-39.15, 10.9, -.3, 1.3, 10.4, 5.1, WHITE, top=LOW_ROOF, bottom=False)
    for i in range(4):
        south.panel(16.2+i*1.7, 7.75, .62, 1.55, warm("c6a878") if i == 2 else DARK, .06)

    # Low ranges against the south wall.
    m.prism(rectangle(-24.65, -5.8, 22.1, 2.4), -.3, 7.1, WHITE, cap=LOW_ROOF)
    m.box(-21.5, -9.45, -.3, 24.4, 5, 5.05, WHITE, top=LOW_ROOF, bottom=False)
    m.box(-11.4, -5.85, -.3, 4.4, 2.35, 5.05, WHITE, top=LOW_ROOF, bottom=False)
    m.box(-23.7, -9.45, 4.75, 6, 4.9, 1.78, WHITE, top=LOW_ROOF, bottom=False)
    face = m.wall((-33.7, -11.95), (-9.3, -11.95))
    for s in (3.4, 7.6, 16.8, 20.4):
        face.panel(s, 2.5, 1.1, 1.2, warm("bf9d70") if s == 16.8 else DARK, .05)
    if m.detail:
        for x, y, z, h in ((-31, -9.8, 4.75, .9), (-15.6, -9, 4.75, 1.1), (-22.6, -9.3, 6.53, .7)):
            m.box(x, y, z, 1.5, 1.2, h, PLANT, bottom=False)


# ---- shops on Weyburn -----------------------------------------------------

def shops(m):
    """The tiled range that joins the foyer to Weyburn Avenue."""
    top, hip = site(3.4, -16.3), site(3.4, -24.9)
    eave, turn = site(9.7, -16.3), site(9.7, -26.8)
    knee, west, end, nose = site(3.4, -33.9), site(-9.7, -42.5), site(-6.8, -46.9), site(13.7, -33.4)
    m.quad((*top, 7.6), (*hip, 7.6), (*turn, 6.4), (*eave, 6.4), TILE)
    m.quad((*hip, 7.6), (*knee, 5.8), (*nose, 4.55), (*turn, 6.4), TILE)
    m.quad((*knee, 5.8), (*west, 5.8), (*end, 4.55), (*nose, 4.55), TILE)
    for p, q, zp, zq in ((west, end, 5.8, 4.55), (end, nose, 4.55, 4.55), (nose, turn, 4.55, 6.4),
                         (turn, eave, 6.4, 6.4), (hip, knee, 7.6, 5.8), (knee, west, 5.8, 5.8), (top, hip, 7.6, 7.6)):
        m.quad((*p, -.3), (*q, -.3), (*q, zq), (*p, zp), WHITE)
    # Flat service roof behind the ridge, with a plain screen.
    back = [site(3.4, -24.8), site(-13, -35.6), west, knee]
    m.prism(back, -.3, 5.2, WHITE, cap=LOW_ROOF)
    screen = m.wall(site(-9.3, -34.9), site(-4, -31.4))
    screen.box(screen.length/2, 5.2, screen.length, .3, 1.7, WHITE)
    if m.detail:
        for x, y, h in ((-6.5, -37.2, .9), (-2.4, -34.2, 1.1), (.6, -30.4, .8)):
            m.box(*site(x, y), 5.2, 1.6, 1.2, h, PLANT, radians(33), bottom=False)
        for p, q, z, y in ((top, hip, 7.62, 7.62), (hip, turn, 7.62, 6.42), (knee, west, 5.82, 5.82)):
            m.beam((*p, z), (*q, y), .13, RIDGE, 6)
        for p, q, z, y in ((end, nose, 4.5, 4.5), (nose, turn, 4.5, 6.35), (turn, eave, 6.35, 6.35)):
            m.beam((*p, z), (*q, y), .1, RIDGE, 4)
    front = m.wall(end, nose)
    bay = front.length/7
    for i in range(7):
        s = (i+.5)*bay
        front.panel(s, .55, bay-.8, 2.2, warm("d9b27c") if i in (1, 5) else DARK, .06)
        # Plain fabric shades over the shop windows.
        lo, hi = s-bay/2+.3, s+bay/2-.3
        q = [front.pt(lo, 2.75, .95), front.pt(hi, 2.75, .95), front.pt(hi, 3.35, .06), front.pt(lo, 3.35, .06)]
        m.quad(*q, SHADE_CLOTH)
        m.quad(*q[::-1], SHADE_CLOTH)
        if m.detail:
            for t in (-.25, .25):
                front.panel(s+t*bay, .55, .08, 2.2, WHITE, .1)
            front.box(s-bay/2+.02, 0, .34, .3, 3.7, WHITE, .08)
    side = m.wall(nose, turn)
    for t in (.28, .7):
        side.panel(side.length*t, .55, 2.1, 2.2, warm("d9b27c") if t < .5 else DARK, .06)
    side = m.wall(turn, eave)
    for i in range(3):
        s = 1.6+i*2.1
        side.panel(s, 0, .7, 3.5, GOLD, .06)
        side.panel(s+1.05, .7, 1.05, 2, DARK, .06)


# ---- entrance -------------------------------------------------------------

def foyer(m):
    m.prism([(-8.95, -4.4), (-2.95, -4.4), (-2.95, 4.8), (-8.95, 4.8)], -.2, 7.4, WHITE, cap=LOW_ROOF)
    m.box(-6.35, -4, 7.4, 5.2, .8, 3.43, WHITE, bottom=False)
    screen = m.wall((-8.95, -4.4), (-3.75, -4.4))
    screen.box(2.6, 10.58, 5.2, .2, .25, SHADE, .02)
    for i in range(3):
        s = 1.35+i*1.3
        screen.arch(s, 7.75, .84, 2.2, SHADE, .04, 8 if m.detail else 4)
        screen.arch(s, 7.82, .68, 2.05, warm("dcb67e") if i == 1 else DARK, .08, 8 if m.detail else 4)
        if m.detail:
            screen.panel(s, 7.85, .05, 1.95, WHITE, .12)
    # Doors behind the open tower base.
    wall = m.wall((-2.95, -4.4), (-2.95, 4.6))
    wall.panel(4.5, 0, 9, 3, GOLD, .04)
    wall.panel(4.5, 0, 9, .42, "557487", .07)
    for i in range(5):
        s = 2.3+i*1.1
        wall.panel(s, .05, 1.04, 2.35, WOOD, .1)
        wall.panel(s, .5, .66, 1.68, warm("dfb272") if i in (1, 2) else DARK, .14)
    for k in range(6):
        x, y, a = corner(k, 3.55)
        m.box(x, y, 0, 1.5, 1.35, 3.1, GOLD, a, bottom=False)
        m.box(x, y, 3.1, 1.7, 1.55, .98, WHITE, a, top=False)
        if m.detail:
            m.box(x, y, 0, 1.56, 1.41, .42, "557487", a, bottom=False)
            m.box(x, y, 2.55, 1.6, 1.45, .13, "e0bb62", a)
            # Blank display cases face the pavement.
            x, y, a = corner(k, 4.33)
            m.box(x, y, .8, .08, .96, 1.65, SILVER, a)
            x, y, a = corner(k, 4.38)
            m.box(x, y, .9, .08, .76, 1.45, warm("d9cfb6"), a)


def marquee(m):
    m.prism(CANOPY, 4.05, 5.5, STEEL, cap=LOW_ROOF)
    m.cap(CANOPY[::-1], 4.04, WHITE)
    for j in (1, 2, 3):
        wall = m.wall(CANOPY[j], CANOPY[j+1])
        n, mid = wall.length, wall.length/2
        wall.panel(mid, 4.22, n-.5, .92, BOARD, .06)
        wall.box(mid, 4.0, n, .22, .2, SILVER, .05)
        wall.box(mid, 5.16, n, .2, .1, SILVER, .05)
        # Shallow scallops rise to a central arch.
        arch = min(1.35, n*.2)
        count = 20 if m.detail else 8
        def crown(u):
            d = abs(u-.5)*n
            return 6.05+.1*abs(sin(u*pi*6))+(.62*(1-(d/arch)**2)**.5 if d < arch else 0)
        for i in range(count):
            u, v = i/count, (i+1)/count
            for out, flip in ((.1, False), (-.06, True)):
                q = [wall.pt(u*n, 5.26, out), wall.pt(v*n, 5.26, out),
                     wall.pt(v*n, crown(v), out), wall.pt(u*n, crown(u), out)]
                m.quad(*(q[::-1] if flip else q), STEEL)
            if m.detail:
                m.beam(wall.pt(u*n, crown(u), .1), wall.pt(v*n, crown(v), .1), .055, SILVER, 4)
        if m.detail:
            wall.panel(mid, 5.4, n-1, .5, metal("8499af"), .13)
            wall.panel(mid, 5.38, n-.9, .035, TUBE, .16)
            wall.panel(mid, 4.13, n-.4, .035, TUBE, .17)
    for x, y in CANOPY[1:5]:
        m.box(x, y, 3.92, .42, .42, 2.75, SILVER, pi/6)
        if m.detail:
            m.box(x, y, 4.2, .5, .12, 2.1, TUBE, pi/3)
    if m.detail:
        for x, y in ((5.8, -2.8), (5.8, 0), (5.8, 2.8), (3.3, -5.2), (.8, -6.6), (3.6, 4.7), (0, 0), (0, 1.8), (0, -1.8)):
            m.cap(circle(x, y, .16, 8)[::-1], 4.0, lit("ffe3ae"))
        for a, b in (((4.1, -2.4, 7.1), (6.9, -4, 5.6)), ((4.1, 2.4, 7.1), (6.9, 4, 5.6)), ((0, -4.7, 7.1), (0, -8, 5.6))):
            m.beam(a, b, .06, WHITE, 5)
    for x, y in ((5.6, -2.8), (5.6, 2.8), (0, -6.2)):
        m.light(x, y, 3.5, 6, "ffd08a")


def awning(m):
    """The bent barrel canopy that reaches from the doors toward the kerb."""
    path = [(7, -3.75), (9.5, -6.05), (16.6, -6.15)]
    sides = [(.677, .736), (.38, .98), (.014, 1.)]
    n = 8 if m.detail else 4
    def arc(k):
        (x, y), (p, q) = path[k], sides[k]
        size = 1.5 if k != 1 else 1.58
        return [(x+p*size*cos(pi*i/n), y+q*size*cos(pi*i/n), 2.62+.9*sin(pi*i/n)) for i in range(n+1)]
    rows = [arc(k) for k in range(3)]
    for a, b in zip(rows, rows[1:]):
        for i in range(n):
            m.quad(a[i], a[i+1], b[i+1], b[i], AWNING)
            m.quad(a[i+1], a[i], b[i], b[i+1], "245078")
        for i in (0, n):
            u, v = a[i], b[i]
            lo = (*u[:2], 2.32), (*v[:2], 2.32)
            m.quad(lo[0], lo[1], v, u, AWNING)
            m.quad(lo[1], lo[0], u, v, AWNING)
    end = rows[-1]
    foot = [(*end[0][:2], 2.32), (*end[-1][:2], 2.32)]
    face = [foot[1], foot[0]]+end
    for i in range(1, len(face)-1):
        m.tri(face[0], face[i], face[i+1], "d8c489")
        m.tri(face[0], face[i+1], face[i], "d8c489")
    for x, y in ((9.05, -4.62), (9.95, -7.5), (13.2, -4.65), (13.2, -7.6), (16.5, -4.68), (16.5, -7.6)):
        m.column(x, y, 0, .06, 2.35, BLUE, 6 if m.detail else 4)


def forecourt(m):
    m.cap(FORECOURT, .05, STONE)
    for x, y, w, d in ((9.2, 3.2, 2.7, 3.9), (3.2, -10.6, 6.4, 1)):
        m.box(x, y, .05, w+.3, d+.3, .3, SHADE, bottom=False)
        m.box(x, y, .35, w, d, .7, HEDGE, bottom=False)
    m.tree(9.6, 3.5, .3, 11.6, "palm")
    m.tree(3.7, -11.9, .3, 12.1, "palm")


def build(m):
    auditorium(m)
    shops(m)
    foyer(m)
    tower(m)
    marquee(m)
    awning(m)
    forecourt(m)
