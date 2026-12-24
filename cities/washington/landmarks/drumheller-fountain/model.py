"""Drumheller Fountain. A wide granite-rimmed pool with a tall central plume.

Plan and rim heights follow USGS lidar returns. Local zero is the city terrain
at the pool centre, .34 m below the surrounding walk. Jets are estimates.
"""
from math import pi, tau, cos, sin
from art import circle, water, spray, washed, pavers, metal
from details import jet

GRADE = .34            # surveyed walk, above local zero
POOL = GRADE - .28     # surveyed water surface
INNER, OUTER = 29.04, 30.16
PLUME = 15.0           # display height, below the published 100 ft maximum
WALK = 35.6

PLACE = dict(
    name="Drumheller Fountain", at=[-122.30778432, 47.65380748], angle=0,
    group="attraction", detail=150, replace=[],
    cut=[circle(0, 0, 29.8, 32)],
    area=circle(0, 0, OUTER, 32),
    view=[0, 0, 3.2, 19.0, 64, 152],
)

GRANITE = washed("cbb2a6")
PLINTH = washed("b39c92")
JOINT = "8f7c74"
WATER = water("3f7476")
FOAM = spray("e6f7f8")
CORE = spray("f4fcfc")
RIPPLE = washed("cfe3e2")
PIPE = metal("3c4a4b")


def at(a, r, z):
    return r*cos(a), r*sin(a), z


def basin(m):
    n = 96 if m.detail else 48
    # The plinth continues below grade so the slope never opens a gap.
    m.lathe(0, 0, [(30.2, -.5), (30.2, GRADE+.14), (30.04, GRADE+.17)], PLINTH, n)
    coping = [(30.04, .17), (OUTER, .22), (OUTER, .31), (30.02, .4), (29.8, .435),
              (29.4, .435), (29.16, .385), (INNER, .28), (INNER, -.7)]
    if not m.detail:
        coping = [coping[i] for i in (0, 2, 4, 5, 7, 8)]
    m.lathe(0, 0, [(r, GRADE+z) for r, z in coping], GRANITE, n)
    m.cap(circle(0, 0, INNER+.03, n), POOL, WATER)
    if m.detail:
        # Thin mortar joints over the rounded coping blocks.
        for i in range(n):
            a = tau*i/n
            for (r, z), (s, t) in zip(coping[1:6], coping[2:7]):
                def edge(side, q, h):
                    b = a+side*.016/30
                    return q*cos(b), q*sin(b), GRADE+h+.007
                lift = .012
                m.quad(edge(-1, r+lift, z), edge(1, r+lift, z),
                       edge(1, s+lift, t), edge(-1, s+lift, t), JOINT)


def walk(m):
    n = 64 if m.detail else 32
    with m.drape():
        m.cap(circle(0, 0, WALK, n), .07, pavers("b9b2a6"),
              [circle(0, 0, 30.0, n)[::-1]])


def ragged(m, profile, n, paint, amount, seed=0):
    """Uneven falling water. The profile is radius and height, closed at the top."""
    rows = []
    for j, (r, z) in enumerate(profile):
        rows.append([at(tau*(i+.5*(j % 2))/n,
                        r*(1+amount*sin(i*2.4+j*1.7+seed)), z) for i in range(n)])
    for j, (low, high) in enumerate(zip(rows, rows[1:])):
        for i in range(n):
            k = (i+1) % n
            if j % 2:
                m.tri(low[i], low[k], high[k], paint)
                m.tri(low[i], high[k], high[i], paint)
            else:
                m.tri(low[i], low[k], high[i], paint)
                m.tri(low[k], high[k], high[i], paint)


def splash(m, a, r, wide, n):
    """Flat broken water where a jet lands."""
    x, y, z = at(a, r, POOL+.09)
    m.cap([(x+wide*(1+.06*sin(i*2.4+a))*cos(tau*i/n),
            y+wide*(1+.06*sin(i*2.4+a))*sin(tau*i/n)) for i in range(n)], z, RIPPLE)


def plume(m):
    # Feathery column, widest above the middle, with uneven tufts on top.
    n = 22 if m.detail else 11
    ragged(m, [(.8, POOL), (.92, 2.4), (1.06, 5.0), (1.2, 7.8), (1.22, 10.2),
               (1.16, 12.2), (.95, 13.5), (.6, 14.2), (.1, 14.5)], n, CORE, .07)
    for i in range(9 if m.detail else 5):
        a, r = i*2.39996, .1+.085*i
        m.beam(at(a, r*.9, 11.8), at(a, r, PLUME-.16*i), .36, FOAM, 6, .16)
    # A loose veil of falling strands keeps the edge soft at both levels.
    count = 34 if m.detail else 12
    for i in range(count):
        a = i*2.39996
        z = 12.6-9.4*((i*.7549+.13) % 1)
        drop = 2.6+.9*sin(i*1.9)
        m.beam(at(a, 1.12, z), at(a+.05, 1.36+.22*sin(i), max(POOL, z-drop)),
               .13, FOAM, 4, .03)
    splash(m, 0, 0, 2.5, 28 if m.detail else 14)


def ring(m):
    # Eight short arcs and eight longer, flatter sprays from one pipe ring.
    r = 5.0
    m.edge(circle(0, 0, r, 32 if m.detail else 16), POOL+.03, .075, PIPE, 4)
    for i in range(8):
        a = tau*(i+.5)/8
        x, y, z = at(a, r, POOL+.35)
        jet(m, x, y, z, 3.0, 2.7, a, .19, FOAM, 9 if m.detail else 5)
        b = a+pi/8
        x, y, z = at(b, r, POOL+.3)
        jet(m, x, y, z, 2.1, 9.0, b, .15, FOAM, 9 if m.detail else 5)
        for turn, land, wide in ((a, r+2.7, .6), (b, r+9, .95)):
            splash(m, turn, land, wide, 12 if m.detail else 7)
        if m.detail:
            for turn in (a, b):
                m.beam(at(turn, r, POOL), at(turn, r+.12, POOL+.4), .06, PIPE, 5)


def build(m):
    walk(m)
    basin(m)
    ring(m)
    plume(m)
    m.light(0, 0, POOL+1.0, 8, "cfe6e6")
