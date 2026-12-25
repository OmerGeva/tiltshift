"""Hollywood Bowl shell, the 2004 stage house at 2301 North Highland Avenue.

The origin is on the axis of the shell, 13.5 m behind the proscenium arch. The
audience is on the negative Y side. Zero height is the paving at the stage
front. Plan, curves and heights follow the 2023 federal lidar.
"""
from math import asin, cos, pi, sin, sqrt, tau

from art import glass, lit, metal, warm, washed

FRONT, BAND = -13.5, -7.0         # proscenium face, back of the arch band
REAR = 8.0                        # upper end of the tapered roof
PIT = [(17.7 * sin(a * .1 * pi / 2), FRONT - .02 - 5 * cos(a * .1 * pi / 2)) for a in range(-10, 11)]

PLACE = dict(
    name="Hollywood Bowl Shell",
    at=[-118.33884513, 34.1127641],
    angle=-25,
    group="attraction",
    view=[0, -4, 8.5, 18.85, 68, 42],
    detail=55,
    replace=[[[-35.6, -8.8], [-30.7, -8.8], [-30.7, -15.5], [-22, -15.5], [-22, FRONT], [22, FRONT],
              [22, -15.3], [29.5, -15.3], [29.5, -8.7], [24.8, -8.7], [24.8, 10], [16, 10], [16, 12.7],
              [-21.7, 12.7], [-29.5, 13], [-29.5, 10.8], [-34.3, 10.8], [-34.3, 4], [-35.6, 4]]],
    lot=dict(ground=[[-36.6, -9.8], [-31.7, -9.8], [-31.7, -16.8], [-18.6, -16.8], [-13.5, -18.2], [-7, -19.6],
                     [7, -19.6], [13.5, -18.2], [18.6, -16.8], [30.5, -16.8], [30.5, -7.7], [25.8, -7.7],
                     [25.8, 11], [17, 11], [17, 13.7], [-21.7, 13.7], [-30.5, 14], [-30.5, 11.8],
                     [-35.3, 11.8], [-35.3, 5], [-36.6, 5]], surface="plaza"),
)

WHITE = "f1f0eb"
SHADE = "d9d9d5"
TRIM = "e6e6e1"
CONE = "8f938f"
DECK = "c9cac6"
TAN = "c8b08c"
STEEL = metal("e4e5e2")
UNIT = metal("a7adae")
DARK = "33383b"
STAGE = "68635f"
PANE = glass("3d474e")
LAMP = warm("3d474e")
SHELL = washed("f1eef0")          # the plaster vault, lit from the stage
STEP = washed("d6d0da")           # risers between its rings
SPOT = lit("ffe3bd")

OUTER = (22.2, -2.2)              # radius and centre height of the arch
MOUTH = (18.0, -1.5)


def cone(y):
    return 16.08 - .373 * y, .7


def vault(y):
    t = (y - FRONT) / (6.5 - FRONT)
    return MOUTH[0] - 6 * t, MOUTH[1] + 1.7 * t


def half(y):
    """Outer wall under the tapered roof."""
    return 15.7 + max(0, 5 - y) * 4.3 / 12


def face(m, points, normal, tint):
    """A quad that always faces the given way."""
    a, b, c = points[:3]
    u, v = [q - p for p, q in zip(a, b)], [q - p for p, q in zip(a, c)]
    n = (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])
    m.quad(*(points if sum(p * q for p, q in zip(n, normal)) > 0 else points[::-1]), tint)


def arc(circle, y, n, base):
    r, cz = circle
    s = asin(max(-1, min(1, (base - cz) / r)))
    return [(r * cos(a), y, cz + r * sin(a)) for a in (s + (pi - 2 * s) * i / n for i in range(n + 1))]


def loft(m, a, b, tint, way):
    """Join two arcs. `way` is out, in, or the sign of the Y normal."""
    for p, q, r, s in zip(a, a[1:], b[1:], b):
        x, z = (p[0] + q[0]) / 2, (p[2] + q[2]) / 2
        normal = {"out": (x, 0, z), "in": (-x, 0, -z)}.get(way) or (0, way, 0)
        face(m, [p, q, r, s], normal, tint)


def shell(m):
    n = 36 if m.detail else 18
    edge = arc(OUTER, FRONT, n, 0)
    loft(m, edge, [(MOUTH[0], FRONT, 0)] + arc(MOUTH, FRONT, n, 1)[1:-1] + [(-MOUTH[0], FRONT, 0)], WHITE, -1)
    loft(m, edge, arc(OUTER, BAND, n, 0), WHITE, "out")
    loft(m, arc(OUTER, BAND, n, 9.95), arc(cone(BAND), BAND, n, 9.95), SHADE, 1)
    loft(m, arc(cone(BAND), BAND, n, 9.95), arc(cone(REAR), REAR, n, 9.95), CONE, "out")
    end = arc(cone(REAR), REAR, n, 8.8)
    for p, q in zip(end, end[1:]):
        face(m, [p, q, (q[0], REAR, 8.8), (p[0], REAR, 8.8)], (0, 1, 0), TRIM)
    # Concentric plaster rings step in toward the back wall.
    k = 9 if m.detail else 5
    for i in range(k):
        y0, y1 = (FRONT + (6.5 - FRONT) * j / k for j in (i, i + 1))
        a, b = arc(vault(y0), y0, n, 1), arc(vault(y0), y1, n, 1)
        loft(m, a, b, SHELL, "in")
        loft(m, b, arc(vault(y1), y1, n, 1), STEP, -1)
    back = arc(vault(6.5), 6.5, n, 1)
    for p, q in zip(back, back[1:]):
        face(m, [p, q, (q[0], 6.5, 1), (p[0], 6.5, 1)], (0, -1, 0), SHELL)
    # Flat ledges and plain walls carry the tapered roof.
    for s in (-1, 1):
        r0, r1 = (sqrt(cone(y)[0] ** 2 - 9.25 ** 2) for y in (BAND, REAR))
        a, b, c = (s * half(BAND), BAND), (s * 15.7, 5), (s * 15.7, REAR)
        mid = s * (r0 + (r1 - r0) * 12 / 15)
        face(m, [(s * r0, BAND, 9.95), (*a, 9.95), (*b, 9.95), (mid, 5, 9.95)], (0, 0, 1), DECK)
        face(m, [(mid, 5, 9.95), (*b, 9.95), (*c, 9.95), (s * r1, REAR, 9.95)], (0, 0, 1), DECK)
        for p, q in ((a, b), (b, c)):
            face(m, [(*p, 0), (*q, 0), (*q, 9.95), (*p, 9.95)], (s, .2, 0), WHITE)
        face(m, [(s * r1, REAR, 8.8), (*c, 8.8), (*c, 9.95), (s * r1, REAR, 9.95)], (0, 1, 0), WHITE)


def stage(m):
    y, w, b = FRONT + .15, 17.8, 12.2
    m.quad((-w, y, 1.1), (w, y, 1.1), (b, 6.5, 1.1), (-b, 6.5, 1.1), STAGE)
    m.quad((-w, y, 0), (w, y, 0), (w, y, 1.1), (-w, y, 1.1), WHITE)
    # The shallow crescent in front of the stage, with its pale curb.
    pit = PIT if m.detail else PIT[::2]
    m.cap(pit, .22, "557386")
    for a, c in zip(pit, pit[1:]):
        k = [(p[0] * .982, FRONT + (p[1] - FRONT) * .94) for p in (a, c)]
        m.quad((*a, 0), (*c, 0), (*c, .5), (*a, .5), WHITE)
        m.quad((*a, .5), (*c, .5), (*k[1], .5), (*k[0], .5), WHITE)
        m.quad((*k[1], .2), (*k[0], .2), (*k[0], .5), (*k[1], .5), SHADE)
    # Folding panels stand in a shallow curve at the back of the stage.
    k = 12 if m.detail else 6
    line = [(-11 + 22 * i / k, 4.6 - 3.4 * abs(2 * i / k - 1) ** 2 + (.45 if i % 2 else 0)) for i in range(k + 1)]
    for i, (a, c) in enumerate(zip(line, line[1:])):
        h = 5.4 + 1.2 * (1 - abs((2 * i + 1) / k - 1))
        m.quad((*a, 1.1), (*c, 1.1), (*c, h), (*a, h), washed("cdc6d4" if i % 2 else "e2dce6"))
    m.light(0, -5, 5, 11, "c8a2ff")
    m.light(0, -14.5, 3, 9, "e0c4ff")


def halo(m):
    """The lighting and acoustic ring, tilted up toward the audience."""
    n = 40 if m.detail else 18

    def at(a, k, lift):
        x, y = 10.35 * k * cos(a), 11.9 * k * sin(a)
        return x, y - 6.4, 9.7 - .176 * y + lift
    skin, top = washed("e9e6e4"), metal("8b9094")
    rows = [((1, 0), (.95, -.42), skin, (0, 0, -1)), ((.95, -.42), (.8, -.5), skin, (0, 0, -1)),
            ((.8, -.5), (.8, .22), DARK, None), ((.8, .22), (1, 0), top, (0, 0, 1))]
    for i in range(n):
        a, b = tau * i / n, tau * (i + 1) / n
        for p, q, tint, way in rows:
            face(m, [at(a, *p), at(b, *p), at(b, *q), at(a, *q)], way or (-cos(a), -sin(a), 0), tint)
    # Cross trusses, hinged panels and fixtures inside the ring.
    for v in (-6.3, -2.1, 2.1, 6.3):
        x = 10.35 * .81 * sqrt(1 - (v / (11.9 * .81)) ** 2)
        z = 9.7 - .176 * v
        m.box(0, v - 6.4, z - .35, 2 * x, 1.5, .16, "c9cac9")
        if m.detail:
            for dy in (-.35, .35):
                m.beam((-x, v - 6.4 + dy, z + .5), (x, v - 6.4 + dy, z + .5), .06, DARK, 4)
        for i in range(-3, 4):
            if m.detail or i % 2:
                m.box(i * x / 3.7, v - 7.4, z - .7, .34, .34, .34, SPOT if (i + int(v)) % 2 else DARK)
    # Leaning struts tie the front and rear of the ring to the vault.
    for s in (-1, 1):
        for y, tips in ((-14.3, ((3.7, -12.7, 16.0), (5.6, -12.7, 15.2), (7.9, -12.7, 13.8))),
                        (1.2, ((3.6, -.5, 12.9), (6.4, -.5, 11.6)))):
            z = 9.7 - .176 * (y + 6.4) + .1
            for x, v, h in tips:
                m.beam((s * 5.8, y, z), (s * x, v, h), .13, STEEL, 5 if m.detail else 3)
    if m.detail:
        ring = [at(tau * i / 24, .97, 1.0) for i in range(24)]
        m.rail(ring, .035, UNIT, 3, True)
        for i, p in enumerate(ring):
            m.beam((p[0], p[1], p[2] - .95), p, .03, UNIT, 3)


def towers(m):
    """Three speaker towers rise through the arch and lean out at the top."""
    for x in (-11.9, 0, 11.9):
        w, foot = 1.65, 15.4 if x else 16.4
        side = [(-13.85, foot), (-11.2, foot), (-10.9, 20.9), (-10.9, 24.4), (-15.55, 24.4), (-15.55, 22.6),
                (-13.85, 21.0)]
        for (a, za), (b, zb) in zip(side, side[1:] + side[:1]):
            face(m, [(x - w, a, za), (x + w, a, za), (x + w, b, zb), (x - w, b, zb)],
                 (0, za - zb, b - a), SHADE if zb < za and a < -14 else WHITE)
        for s in (-1, 1):
            e = x + s * w
            face(m, [(e, -13.85, foot), (e, -11.2, foot), (e, -10.9, 20.9), (e, -13.85, 21)], (s, 0, 0), WHITE)
            face(m, [(e, -13.85, 21), (e, -10.9, 20.9), (e, -10.9, 24.4), (e, -13.85, 24.4)], (s, 0, 0), WHITE)
            face(m, [(e, -15.55, 22.6), (e, -13.85, 21), (e, -13.85, 24.4), (e, -15.55, 24.4)], (s, 0, 0), WHITE)
            # Open steel frame behind each tower.
            z0 = 17.6 if x else 19.9
            q = x + s * 1.45
            m.beam((q, -8.4, z0), (q, -8.6, 21.7), .12, STEEL, 4)
            m.beam((q, -8.6, 21.7), (q, -10.9, 21.9), .1, STEEL, 4)
            if m.detail:
                m.beam((q, -8.4, z0 + .3), (q, -10.9, 21.8), .07, STEEL, 4)
                m.beam((q, -10.9, z0 + .4), (q, -8.6, 21.6), .07, STEEL, 4)
        if m.detail:
            m.beam((x - 1.45, -8.6, 21.7), (x + 1.45, -8.6, 21.7), .1, STEEL, 4)
            m.quad((x - 1.1, -15.57, 22.95), (x + 1.1, -15.57, 22.95), (x + 1.1, -15.57, 23.02),
                   (x - 1.1, -15.57, 23.02), SHADE)
            m.quad((x - w, -13.87, 18.55), (x + w, -13.87, 18.55), (x + w, -13.87, 18.63),
                   (x - w, -13.87, 18.63), SHADE)


def masts(m):
    for x in (-3.5, 3.3):
        y, z0, z1 = -6.8, 18.6, 35.0
        legs = [(x + .26 * cos(tau * i / 3), y + .26 * sin(tau * i / 3)) for i in range(3)]
        if m.detail:
            for p in legs:
                m.beam((*p, z0), (*p, z1), .05, UNIT, 3)
            for i in range(20):
                z = z0 + (z1 - z0) * i / 20
                m.beam((*legs[i % 3], z), (*legs[(i + 1) % 3], z + .8), .035, UNIT, 3)
        else:
            m.beam((x, y, z0), (x, y, z1), .16, UNIT, 3)
    for s in (-1, 1):
        x, y = s * 20.2, -14.2
        m.beam((x, y, 0), (x, y, 17.4), .09, STEEL, 6 if m.detail else 3, .05)
        if m.detail:
            m.dome(x, y, 17.4, .15, .2, metal("d9c47c"), 6, 2)


def catwalk(m):
    """Guard rail along the back of the arch, stepped like the real walkway."""
    n = 22 if m.detail else 12
    path = [p for p in arc((21.9, -1.9), -7.4, n, 13)]
    for lift in (.55, 1.05) if m.detail else (1.05,):
        m.rail([(x, y, z + lift) for x, y, z in path], .05, UNIT, 3)
    if m.detail:
        for x, y, z in path:
            m.beam((x, y, z - .3), (x, y, z + 1.05), .045, UNIT, 3)


def block(m, x0, y0, x1, y1, h, deck=DECK, rim=.5, wall=WHITE):
    """A plain volume with a flat roof set behind its parapet."""
    x, y, w, d = (x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0
    m.box(x, y, 0, w, d, h, wall, top=deck, bottom=False)
    if rim:
        for a, b, p, q in ((x, y0 + .15, w, .3), (x, y1 - .15, w, .3), (x0 + .15, y, .3, d - .6), (x1 - .15, y, .3, d - .6)):
            m.box(a, b, h - .02, p, q, rim, wall, bottom=False)


def wings(m):
    block(m, -15.7, REAR, 16, 12.7, 8.8, rim=1.0)
    block(m, -21.75, 10.8, -15.7, 12.7, 8.8, rim=0)
    block(m, -34.3, 3.2, -15.7, 10.8, 9.15)
    block(m, -29.5, 10.8, -21.75, 13, 7.55, rim=0)
    block(m, -33.2, -8.8, -22, 3.2, 8.2, TAN, .25)
    block(m, -35.6, -8.8, -33.2, 4, 6.3, rim=0)
    block(m, -22, -8.7, -15.8, 3.2, 6.3, rim=0)
    block(m, -30.7, -15.5, -22.3, -8.8, 4.75, rim=0)
    block(m, 15.8, -8.7, 24.8, 10, 5.25)
    block(m, 22.3, -15.3, 29.5, -8.7, 5.0, rim=0)
    # Plant on the roof behind the shell, and a hatch at its rear crown.
    for x, y, w, d, z, top in ((-10.2, 9.7, 3.6, 2.3, 8.8, 12.1), (-3.9, 9.6, 2.9, 2.3, 8.8, 13.4),
                               (6, 9.6, 3, 2.3, 8.8, 13.3), (10.6, 9.7, 3.3, 2.3, 8.8, 11.9),
                               (.4, 7.1, 3.0, 3.2, 13.6, 16.3), (-18.2, 9.4, 3, 2, 9.1, 10.5)):
        m.box(x, y, z, w, d, top - z, UNIT, bottom=False)
        if m.detail:
            m.box(x, y, top, w * .55, d * .6, .16, DARK, bottom=False)
            for i in range(4):
                m.box(x, y + d / 2 + .02, z + (top - z) * (.35 + .14 * i), w * .8, .04, .1, DARK, bottom=False)
    for x, y, w, d, h in ((-29, 0, 2.2, 1.5, .9), (-25.5, -5, 1.6, 1.6, .7), (20.2, 4, 2, 3, 1.0), (20.8, -2.5, 1.6, 1.8, .8)):
        m.box(x, y, 5.25 if x > 0 else 8.2, w, d, h, UNIT, bottom=False)
    openings(m)


def openings(m):
    """Restrained service doors and dressing-room windows."""
    back = m.wall((16, 12.7), (-21.7, 12.7))
    for i, s in enumerate((5, 14.5, 24)):
        back.panel(s, .05, 3.4, 3.7, "aeb3b3", .04)
        if m.detail:
            for j in range(5):
                back.panel(s, .7 + .6 * j, 3.3, .06, "8f9696", .06)
    for i in range(8):
        back.panel(3 + i * 4.5, 5.6, 1.7, 1.05, LAMP if i in (1, 4, 5) else PANE, .05)
    east = m.wall((24.8, -8.7), (24.8, 10))
    for i in range(5):
        east.panel(2.2 + i * 3.6, 1.9, 1.5, 1.3, LAMP if i == 3 else PANE, .05)
    west = m.wall((-35.6, 4), (-35.6, -8.8))
    for i in range(3):
        west.panel(2.3 + i * 4.1, 2.6, 1.5, 1.4, LAMP if i == 1 else PANE, .05)


def screens(m):
    """Side frames for the video screens. Panels are left blank."""
    for s in (-1, 1):
        a = -s * .14
        cx, cy = s * 25.35, -13.6

        def pt(u, v, z):
            return cx + u * cos(a) - v * sin(a), cy + u * sin(a) + v * cos(a), z
        m.box(cx, cy, 9.75, 7.6, 2.3, .65, WHITE, a)
        for u in (-3.6, 3.6):
            for v in (-.95, .95):
                m.box(*pt(u, v, 0)[:2], 4.7, .3, .3, 5.1, STEEL, a, bottom=False)
        m.box(*pt(0, .3, 0)[:2], 5.5, 5.9, .25, 3.7, glass("2b3238"), a)
        if m.detail:
            for v in (-.95, .95):
                m.beam(pt(-3.6, v, 4.9), pt(-3.0, v, 9.7), .07, STEEL, 4)
                m.beam(pt(3.6, v, 4.9), pt(3.0, v, 9.7), .07, STEEL, 4)
            for u in (-3.6, 3.6):
                m.beam(pt(u, -.95, 4.9), pt(u, .95, 9.7), .07, STEEL, 4)
                m.beam(pt(u, .95, 4.9), pt(u, -.95, 9.7), .07, STEEL, 4)


def build(m):
    shell(m)
    stage(m)
    halo(m)
    towers(m)
    masts(m)
    catwalk(m)
    wings(m)
    screens(m)
