"""Dewey Square Tunnel fan chamber at Essex and South streets.

A windowless brick stack with three shafts open to the sky.
"""
from art import ashlar, brick, glass, metal, rectangle

W, D, TOP = 19.31, 6.12, 25.96  # surveyed envelope
BASE = 3.3                      # stone plinth, by eye
SHAFTS = [(-9.06, -3.44), (-2.63, 2.47), (3.28, 8.99)]  # surveyed openings
SILL = 19.7                     # surveyed level inside the shafts

PLACE = dict(name="Essex Street Fan Chamber", group="attraction",
             at=[-71.05734871, 42.35236913], angle=19.86,
             view=[0, 0, 11, 19.45, 42, 15], anchor=[0, 0, 28],
             replace=[[0, 0, 19, 5.8]], detail=52)

BRICK = brick("8c4f43")
BAND = brick("995b4d")
STONE = ashlar("c9c5bb")
TRIM = "d8d1c2"
COPING = "cbc8c0"
GRILLE = metal("343a3e")
RIB = metal("50585c")
PANE = glass("39474d")
SHAFT = "4a4845"
DEEP = "202326"

# South wall, metres from its west end: s0, s1, z0, z1
LOUVER = (12.72, W, BASE, 25.62)
STRIPE = (11.95, 12.3, BASE, 25.62)
FEATURES = [LOUVER, STRIPE, (5.1, 12.72, 8.25, 10.55), (5.1, 8.1, 10.55, 14.75)]


def patch(w, s0, s1, z0, z1, paint, depth):
    """Applied slab without a hidden back."""
    m = w.model
    a, b, c, d = w.xy(s0), w.xy(s0, depth), w.xy(s1, depth), w.xy(s1)
    for p, q in ((a, b), (b, c), (c, d)):
        m.quad((*p, z0), (*q, z0), (*q, z1), (*p, z1), paint)
    m.quad(*[(*p, z1) for p in (a, b, c, d)], paint)
    m.quad(*[(*p, z0) for p in (d, c, b, a)], paint)


def courses(w, blocked=()):
    """The rebuilt skin steps in and out in bands, broken by corner zones."""
    n = 36
    pitch = (25.5-BASE)/n
    joints = [.05, 1.35, w.length-1.35, w.length-.05]
    for k in range(n):
        z0 = BASE+.12+k*pitch
        z1 = z0+pitch*.5
        if k % 6 == 5:
            continue            # a flat course at each shelf angle
        for j, (a, b) in enumerate(zip(joints, joints[1:])):
            runs = [(a+.03, b-.03)]
            for s0, s1, u, v in blocked:
                if z1 > u-.05 and z0 < v+.05:
                    runs = [r for p, q in runs
                            for r in ((p, min(q, s0-.06)), (max(p, s1+.06), q))
                            if r[1]-r[0] > .2]
            for p, q in runs:
                patch(w, p, q, z0, z1, BAND, .075 if j == 1 else .045)


def south(w):
    # Tall black intake grille over the eastern shaft.
    s0, s1, z0, z1 = LOUVER
    patch(w, s0, s1-.03, z0, z1, GRILLE, .1)
    patch(w, *STRIPE, TRIM, .11)
    # The pale L embraces a square panel and sits on a dark ribbon.
    patch(w, 5.1, 11.95, 9.6, 10.45, TRIM, .13)
    patch(w, 12.3, 12.72, 9.6, 10.45, TRIM, .13)
    patch(w, 5.1, 5.6, 10.45, 14.0, TRIM, .13)
    patch(w, 5.68, 8.0, 10.53, 14.65, PANE, .06)
    patch(w, 5.75, 11.9, 8.35, 9.52, PANE, .06)
    if w.model.detail:
        for i in range(1, 7):
            z = z0+(z1-z0)*i/7
            patch(w, s0+.04, s1-.07, z-.045, z+.045, RIB, .15)
        for i in range(1, 5):
            s = s0+(s1-s0)*i/5
            patch(w, s-.035, s+.035, z0+.05, z1-.05, RIB, .135)
        for i in (1, 2):
            s = 5.68+2.32*i/3
            patch(w, s-.03, s+.03, 10.56, 14.62, RIB, .09)
        for i in (1, 2, 3):
            z = 10.53+4.12*i/4
            patch(w, 5.7, 7.98, z-.03, z+.03, RIB, .1)
        for i in range(1, 6):
            s = 5.75+6.15*i/6
            patch(w, s-.03, s+.03, 8.37, 9.5, RIB, .09)


def build(m):
    ring = rectangle(0, 0, W, D)
    foot = rectangle(0, 0, W+.16, D+.16)
    m.prism(foot, -.35, BASE, STONE)
    m.prism(ring, BASE, 25.62, BRICK, cap=False)

    # One coping sheet has three real holes, down to the surveyed inner level.
    lip = rectangle(0, 0, W+.36, D+.36)
    holes = [rectangle((a+b)/2, .01, b-a, 4.9) for a, b in SHAFTS]
    m.prism(lip, 25.62, TOP, COPING, cap=False)
    m.cap(lip, TOP, COPING, [h[::-1] for h in holes])
    for (a, b), (c, d) in zip(zip(ring, ring[1:]+ring[:1]),
                              zip(lip, lip[1:]+lip[:1])):
        m.quad((*a, 25.62), (*b, 25.62), (*d, 25.62), (*c, 25.62), COPING)
    for h in holes:
        r = h[::-1]
        m.sides(r, SILL, r, TOP, SHAFT)
        m.cap(h, SILL, DEEP)

    walls = m.walls(ring)
    south(walls[0])
    if m.detail:
        for i, w in enumerate(walls):
            courses(w, FEATURES if i == 0 else ())
        for w in m.walls(foot):      # joints between the plinth panels
            n = round(w.length/1.6)
            for i in range(1, n):
                w.panel(w.length*i/n, .05, .035, BASE-.12, "8f8d87", .012)
        for h in holes:              # light bracing inside each shaft
            for a, b in ((h[0], h[2]), (h[1], h[3])):
                m.beam((*a, SILL+.5), (*b, SILL+.5), .07, "5d615f", 4)
