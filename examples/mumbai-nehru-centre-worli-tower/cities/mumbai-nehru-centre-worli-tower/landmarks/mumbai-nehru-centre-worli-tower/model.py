"""Nehru Centre tower, Dr Annie Besant Road, Worli. I. M. Kadri, 1985.

A white cylinder in a diagonal lattice, on a terraced podium.
The nodes of the lattice repeat 21 times around and every 4.9 m up.
"""
from math import atan2, cos, pi, sin
from art import circle, glass, leaf, scale, warm

# Footprint 7JCJXRR7+2WP6, metres from the middle of its main rectangle.
PLAN = [(30.11, 5.15), (1.63, 30.52), (-10.14, 17.31), (-15.43, 22.03),
        (-24.07, 12.32), (-18.78, 7.6), (-30.12, -5.14), (-1.63, -30.52)]

PLACE = dict(name="Nehru Centre", at=[72.8148233, 18.9900756], angle=0,
             group="attraction", view=[0, 0, 38, 18.35, 60, 52], detail=70,
             replace=[PLAN],
             lot=dict(ground=[(round(x*1.005, 2), round(y*1.005, 2)) for x, y in PLAN],
                      surface="plaza"))

WHITE = "f3efe5"
WALL = "ded8ca"
SILL = "ebe6da"
SHADE = "aaa69b"
DECK = "c4beb0"
DARK = glass("35444f")
ROOM = warm("8d9490")

N = 21                    # window bays around the drum
STEP = 4.9                # floor to floor
FACE, CORE = 17.5, 16.4   # lattice face and wall behind it
BASE, CROWN = 12.8, 76.3
FLOORS = 12               # the top one is an open screen
TURN = -pi/2              # one bay faces due south


def node(half, z, r=FACE):
    a = TURN+half*pi/N
    return (r*cos(a), r*sin(a), z)


def rib(m, i, z0, z1, screen=False):
    """One edge of a diamond, from node i to node i+1."""
    t = .36
    a, b, c, d = node(i, z0-t), node(i+1, z1-t), node(i+1, z1+t), node(i, z0+t)
    m.quad(a, b, c, d, WHITE)
    if screen or m.detail:
        back = 16.15
        e, f, g, h = (node(i, z0-t, back), node(i+1, z1-t, back),
                      node(i+1, z1+t, back), node(i, z0+t, back))
        if screen:
            m.quad(f, e, h, g, SILL)
        if m.detail:
            m.quad(d, c, g, h, SILL)
            m.quad(b, a, e, f, SILL)


def pane(m, wall, z, tint, w=1.6, h=.98):
    s = wall.length/2
    p = [wall.pt(s+x*w, z+y*h, .06) for x, y in
         ((-1, 0), (-.58, -1), (.58, -1), (1, 0), (.58, 1), (-.58, 1))]
    if m.detail:
        m.quad(p[0], p[1], p[2], p[3], tint)
        m.quad(p[0], p[3], p[4], p[5], tint)
        m.box(*wall.xy(s, .1), z-h, .11, .1, 2*h, WHITE, wall.angle, top=False, bottom=False)
    else:
        wall.panel(s, z-h, 1.58*w, 2*h, tint, .06)


def tower(m):
    roof = CROWN-STEP
    # Wall corners sit behind the blank diamonds, so each window gets one flat bay.
    ring = circle(0, 0, CORE, N, TURN-pi/N)
    m.sides(ring, BASE, ring, roof, WALL)
    m.cap(ring, roof, DECK)
    for k, wall in enumerate(m.walls(ring)):
        for j in range(1, FLOORS):
            z = CROWN-(j+.5)*STEP
            pane(m, wall, z, ROOM if (k*7+j*11+k*j*3) % 17 < 4 else DARK)
        pane(m, wall, BASE+2.1, DARK, 1.3, .8)
    for k in range(N):
        for j in range(FLOORS):
            z, i = CROWN-(j+.5)*STEP, 2*k
            half, top = STEP/2, j == 0
            rib(m, i-1, z, z+half-(.36 if top else 0), top)
            rib(m, i, z+half-(.36 if top else 0), z, top)
            if j < FLOORS-1:
                rib(m, i-1, z, z-half, top)
                rib(m, i, z-half, z, top)
                if m.detail:   # sloping sill in the blank diamond between windows
                    m.tri(node(i, z-half, 16.24), node(i+1, z-STEP+.36, FACE-.2),
                          node(i+2, z-half, 16.24), SILL)
        a = TURN+(2*k+1)*pi/N
        m.box(16.8*cos(a), 16.8*sin(a), BASE, .95, 1.4, CROWN-(FLOORS-.5)*STEP-BASE+.36,
              WHITE, a+pi/2, top=False, bottom=False)
    # Crown ring, recessed plant room, stair drum and rods.
    outer, inner = circle(0, 0, 17.75, 2*N, TURN), circle(0, 0, 16.1, 2*N, TURN)
    m.sides(outer, CROWN-.05, outer, 78, WHITE)
    m.cap(outer, 78, WHITE, [inner[::-1]])
    m.sides(inner[::-1], CROWN-.05, inner[::-1], 78, SILL)
    m.column(0, 0, roof, 10.6, 77.4-roof, WALL, N, cap=DECK)
    m.column(0, 0, 77.4, 7.4, 1.8, WHITE, N, cap=SILL)
    for x, y in ((-6, 1.5), (-2.8, -5), (3.4, 5), (5.8, -2)):
        m.box(x, y, 79.2, .16, .16, 2.6, "8d918f", bottom=False)
    if m.detail:
        m.box(3, 1.6, 79.2, 3.2, 2.2, .7, SHADE, .6, bottom=False)
        for k in range(0, N, 2):   # floodlight brackets below the crown
            a = TURN+2*k*pi/N
            m.box(18*cos(a), 18*sin(a), CROWN-.7, .7, .5, .5, "4c5254", a+pi/2)


def podium(m):
    """Three terraces with deep white parapets and shaded walls between them."""
    for z, wall, band, foot, top in ((0, .965, 1, 4.6, 5.9), (5.9, .94, .967, 8.2, 9.4),
                                     (9.4, .92, .935, 11.4, BASE)):
        inside, edge = scale(PLAN, wall), scale(PLAN, band)
        m.sides(inside, z, inside, foot, WALL if z == 0 else SHADE)
        m.prism(edge, foot, top, WHITE, cap=DECK)
        for q, w in enumerate(m.walls(inside)):
            n = int(w.length//(3.3 if z == 0 else 4.4))
            for i in range(n):
                s = w.length*(i+.5)/n
                tint = ROOM if (i*5+q*3+int(z)) % 9 < 2 else DARK
                if z == 0 and m.detail:
                    w.arch(s, .5, 1.7, 3.3, tint, .06, 5)
                else:
                    w.panel(s, z+(.5 if z == 0 else .7), 1.7 if z == 0 else 2.6,
                            3.1 if z == 0 else 1.1, tint, .06)
    # Planting on the corners of the top terrace, clear of the drum.
    for i in (0, 1, 6, 7):
        x, y = PLAN[i]
        d = (x*x+y*y)**.5
        u, v = x/d, y/d
        a = atan2(v, u)
        m.box(u*22.2, v*22.2, BASE, 1.5, 6.4, .7, leaf("5e7a43"), a, bottom=False)
        if m.detail:
            m.box(u*24.6, v*24.6, BASE, 1.3, 2.4, 1.1, leaf("6e8a4c"), a, bottom=False)


def build(m):
    podium(m)
    tower(m)
