"""Palace of Fine Arts. Local X faces the lagoon, Y follows the two wings."""
from math import atan2, cos, pi, sin, tan

from art import circle, lit_stone, pavement, washed


PLACE = dict(
    name="Palace of Fine Arts", at=[-122.44839926, 37.8029252], angle=8.823,
    group="attraction", order=7, view=[0, 0, 17, 17.82, 65, -92],
    detail=128, anchor=[-.5, -.4, 49],
    # Survey anchors for the rotunda, two sweeps and two detached end groups.
    replace=[[-.95, -.05, 3, 3], [2.7, 69.9, 3, 3], [3.65, -70.1, 3, 3],
             [11.9, 105.3, 3, 3], [12.8, -105.1, 3, 3]],
)

CENTRE = (-.52, -.41)
STEP = pi / 4
STONE = lit_stone("dfb68c")
ROSE = washed("c27e6a")
SHAFT = washed("dfae81")
EDGE = lit_stone("f5d5a6")
BAND = "a87459"
SOFFIT = washed("dfa16b")
ROOF = "efe1ce"


def polar(a, r, side=0):
    return (CENTRE[0] + r*cos(a) - side*sin(a),
            CENTRE[1] + r*sin(a) + side*cos(a))


def arch(m, a):
    """Span one face of the octagon, tapering the vault toward the interior."""
    spring, crown = 18.2, 25.0
    outer, inner = 20.3, 14.4
    half = tan(STEP / 2)
    count = 12 if m.detail else 6

    def pt(r, t, z):
        return (*polar(a, r, t), z)

    def curve(r, i, trim=0):
        b = pi * i / count
        return pt(r, -(r * .287 + trim)*cos(b), spring + (5.9 + trim)*sin(b))

    for r, facing in ((outer, 1), (inner, -1)):
        for sign in (-1, 1):
            t, end = sign*r*.287, sign*r*half
            m.quad(pt(r, t, .2), pt(r, end, .2), pt(r, end, crown), pt(r, t, crown), STONE)
        for i in range(count):
            p, q = curve(r, i), curve(r, i+1)
            m.quad(p, q, (*q[:2], crown), (*p[:2], crown), STONE)
            if m.detail:
                face = r + facing*.15
                lip, end = curve(face, i), curve(face, i+1)
                m.quad(p, q, end, lip, EDGE)
                m.quad(lip, end, curve(face, i+1, .44), curve(face, i, .44), EDGE)

    for sign in (-1, 1):
        t, u = sign*outer*.287, sign*inner*.287
        m.quad(pt(outer, t, .2), pt(inner, u, .2),
               pt(inner, u, spring), pt(outer, t, spring), STONE)
        if m.detail:
            m.box(*polar(a, 17.7, sign*6.12), 17.48, 6.1, 3.0, .72, EDGE, a)
    for i in range(count):
        m.quad(curve(outer, i), curve(inner, i),
               curve(inner, i+1), curve(outer, i+1), SOFFIT)

    if m.detail:
        m.box(*polar(a, 20.43), 23.78, .48, .91, 1.13, EDGE, a)
        # Recessed panels between the projecting piers of the upper drum.
        wall = m.wall(polar(a, 20.36, -5.8), polar(a, 20.36, 5.8))
        for s in (2.94, 8.66):
            wall.panel(s, 29.32, 5.38, 4.84, BAND)
            wall.panel(s, 29.54, 4.98, 4.41, SHAFT, .14)
        for i in range(-6, 7):
            m.box(*polar(a, 20.58, i*.89), 27.23, .63, .46, .51, EDGE, a, top=False)


def flutes(x, y, radius):
    # Shallow fluting follows the taper of each rose shaft.
    return [(x + (radius - .085*(j % 2))*cos(j*pi/16),
             y + (radius - .085*(j % 2))*sin(j*pi/16)) for j in range(32)]


def pier(m, a):
    """Paired pink shafts on a broad sandstone base at each corner."""
    def block(r, z, depth, width, height, tint):
        m.box(*polar(a, r), z, depth, width, height, tint, a, bottom=z > 0)

    block(21.3, -.8, 7.0, 6.65, 6.04, STONE)
    block(26.5, -.8, 4.1, 5.04, 5.87, STONE)
    block(26.5, 5.07, 4.4, 5.47, .38, EDGE)
    block(21.6, 5.24, 7.25, 7.12, .46, EDGE)
    block(22.48, 5.7, 3.65, 6.03, 1.24, STONE)
    for side in (-1.55, 1.55):
        x, y = polar(a, 22.76, side)
        n = 14 if m.detail else 7
        if m.detail:
            m.sides(flutes(x, y, 1.12), 6.94, flutes(x, y, .95), 22.75, ROSE)
        else:
            m.column(x, y, 6.94, 1.08, 15.81, ROSE, n, .91, cap=False)
        m.column(x, y, 22.75, .91, 1.69, EDGE, n, 1.49, cap=False)
        if m.detail:
            m.column(x, y, 6.94, 1.36, .51, EDGE, n)
            m.column(x, y, 22.48, 1.11, .32, BAND, n)
            m.column(x, y, 23.35, 1.34, .33, STONE, n)
            # The smaller shafts face the inside of the vault.
            m.column(*polar(a, 16, side*.58), .22, .8, 17.56, STONE, 8, .68)
    block(22.3, 24.44, 4.6, 6.32, 3.3, STONE)
    block(22.3, 27.74, 5.5, 7.35, .83, EDGE)
    block(21.9, 28.57, 4.05, 5.98, 6.43, STONE)
    block(21.9, 35, 4.84, 6.64, .55, EDGE)
    if m.detail:
        block(26.48, .15, 5.11, 6, .71, EDGE)
        block(26.48, 4.61, 4.57, 5.42, .32, BAND)
        block(24.69, 5.45, 1.51, 5.67, 1.12, STONE)
        block(24.69, 6.57, 1.69, 5.87, .31, EDGE)
        block(22.4, 24.52, 5.05, 6.96, .54, EDGE)
        block(22.4, 27.27, 5.08, 7.1, .46, BAND)
        block(23.95, 29.14, .36, 4.96, 5.42, BAND)
        block(24.14, 29.38, .27, 4.53, 4.94, STONE)
        for t in (-2.72, 2.72):
            m.box(*polar(a, 23.98, t), 28.62, .61, .53, 6.32, EDGE, a)
    m.light(*polar(a, 26.4), 8.5, 12, "ffa84d")
    m.light(*polar(a, 21.7), 35.6, 9, "ffb859")
    m.light(*polar(a, 13), 14, 16, "ffb35d")


def canopy(m):
    def octagon(r):
        return circle(*CENTRE, r / cos(STEP / 2), 8, STEP / 2)

    # Each moulding owns its top only where the next course steps back.
    for z, top, r, tint in [(25, 27.72, 20.3, STONE), (27.72, 28.05, 21.12, BAND),
                             (28.05, 28.59, 21.44, EDGE), (28.59, 34.65, 20.3, STONE),
                             (34.65, 35.01, 20.65, BAND), (35.01, 35.49, 20.94, EDGE)]:
        m.prism(octagon(r), z, top, tint, cap=False)
    m.cap(octagon(21.12), 27.72, BAND, [octagon(20.3)])
    m.cap(octagon(21.44), 28.59, EDGE, [octagon(20.3)])
    m.cap(octagon(20.65), 34.65, BAND, [octagon(20.3)])
    m.cap(octagon(20.94), 35.49, EDGE, [circle(*CENTRE, 19.48, 32 if m.detail else 16)])
    m.cap(octagon(14.4), 25, SOFFIT)

    n = 32 if m.detail else 16
    if m.detail:
        m.lathe(*CENTRE, [(19.48, 35.49), (19.48, 35.98), (19.96, 36.14)], BAND, n)
        m.lathe(*CENTRE, [(19.96, 36.14), (19.96, 36.58), (18.78, 36.82)], EDGE, n)
    else:
        m.lathe(*CENTRE, [(19.48, 35.49), (19.48, 36.58), (18.78, 36.82)], STONE, n)
    profile = [(18.78, 36.82), (18, 39.2), (16.5, 40.96), (15, 42.25),
               (13.5, 44), (11.5, 45.72), (9.5, 46.94), (7.5, 47.77),
               (5.5, 48.33), (3.5, 48.72), (1.5, 48.9), (0, 48.95)]
    m.lathe(*CENTRE, profile if m.detail else profile[::2] + [profile[-1]], ROOF, n)


def column(m, x, y, a):
    if not m.detail:
        m.column(x, y, -1, .9, 16.55, SHAFT, 6, .78, cap=False)
        return
    m.column(x, y, -1, 1.15, 1.63, STONE, 8, cap=EDGE)
    m.column(x, y, .63, .86, 13.43, SHAFT, 10, .71, cap=False)
    m.column(x, y, 14.06, .71, 1.22, EDGE, 8, 1.13, cap=False)
    m.box(x, y, 15.28, 2.27, 2.27, .27, EDGE, a, top=False)


def pavilion(m, x, y, a):
    """Clusters of columns carry the tall square attic blocks."""
    if m.detail:
        for u in (-1.58, 1.58):
            for v in (-1.58, 1.58):
                column(m, x + u*cos(a) - v*sin(a), y + u*sin(a) + v*cos(a), a)
        m.box(x, y, 15.55, 5.55, 5.55, 1.88, STONE, a, top=False)
        m.box(x, y, 17.43, 6.15, 6.15, .44, EDGE, a)
        m.box(x, y, 17.87, 5.24, 5.24, 3.38, STONE, a, top=False, bottom=False)
        m.box(x, y, 21.25, 5.74, 5.74, .42, EDGE, a)
        for j in range(4):
            b = a + pi*j/2
            u, v = x + 2.62*cos(b), y + 2.62*sin(b)
            face = m.wall((u + 2*sin(b), v - 2*cos(b)), (u - 2*sin(b), v + 2*cos(b)))
            face.panel(2, 18.27, 4.23, 2.62, BAND, .08)
            face.panel(2, 18.46, 3.84, 2.24, STONE, .16)
    else:
        for s in (-1.52, 1.52):
            column(m, x - s*sin(a), y + s*cos(a), a)
        m.box(x, y, 15.55, 5.65, 5.65, 6.1, STONE, a, top=EDGE)
    m.light(x, y, 4, 12.5, "ffae52")


def colonnade(m, sign):
    # Separate bends and end returns from the two DataSF outlines.
    if sign > 0:
        centres = [(-30.6, 30.8), (-21.3, 50.5), (-7.7, 67.9), (12.6, 78.7),
                   (27.3, 79.1), (28.2, 104.7), (11.9, 105.3)]
    else:
        centres = [(-30.3, -30.9), (-20.8, -50.7), (-6.9, -68), (13.5, -78.6),
                   (28.1, -79.2), (29.1, -104.6), (12.8, -105.1)]

    for (x, y), angle in zip(centres, (1.26, 1.02, .76, .18, 0, 0, 0)):
        pavilion(m, x, y, sign*angle)
    # The terminal groups have wider, staggered outlines at the two
    # entrances. Add an outer pair of columns and a lower crosspiece.
    for (x, y), side in zip(centres[-2:], (1, -1)):
        for u, v in ((4.64*side, -.8*sign), (-1.12*side, 4.48*sign)):
            column(m, x + u, y + v, 0)
        m.box(x + 3.95*side, y - .8*sign, 15.55, 3.72, 4.03, 4.91, STONE, top=EDGE)
        m.box(x - 1.12*side, y + 3.96*sign, 15.55, 3.27, 3.49, 4.91, STONE, top=EDGE)
    # The group at the end nearest the hall stands free.
    for i, ((x, y), (u, v)) in enumerate(zip(centres[:5], centres[1:6])):
        dx, dy = u - x, v - y
        a = atan2(dy, dx)
        # Let the lintels follow the slight bow of the first three spans.
        bow = sign * (.63, .73, 1.23, 0, 0)[i]

        def along(t):
            d = 4 * t * (1-t) * bow
            return (x + dx*t - d*sin(a), y + dy*t + d*cos(a))

        count = (3, 3, 3, 1, 4)[i]
        for j in range(count):
            column(m, *along((j+1)/(count+1)), a)
        # End the lintels inside the pavilions, short of their outer faces.
        sections = 3 if bow and m.detail else 1
        for j in range(sections):
            p, q = along(j/sections), along((j+1)/sections)
            w = m.wall(p, q)
            mid = w.length / 2
            if m.detail:
                w.box(mid, 15.55, w.length+.24, 2.02, 1.61, STONE, top=False)
                w.box(mid, 17.16, w.length+.34, 2.7, .48, EDGE)
                # Shadow line and dentils just below each cornice.
                for out in (-1, 1):
                    w.panel(mid, 16.64, w.length, .51, BAND, out*1.06)
                    teeth = round(w.length / 1.08)
                    for k in range(teeth):
                        w.panel((k+.5)*w.length/teeth, 16.69, .42, .46, EDGE, out*1.19)
            else:
                w.box(mid, 15.55, w.length, 2.58, 2.09, STONE, top=EDGE)


def garden(m):
    # Representative crowns inferred from clusters of tall lidar returns
    # outside the building footprints. No individual species assumed.
    crowns = [
        (-43, 37, 21), (-41, 44, 19), (-32, 58, 25), (-26, 70, 24),
        (-16, 81, 21), (-9, 85, 24), (1, 94, 22), (7, 99, 23),
        (40, 103, 27), (37, 78, 18), (36, 68, 19), (19, 30, 18),
        (-13, 31, 16), (31, 14, 19), (28, 21, 14), (-48, -17, 17),
        (-46, -28, 16), (-45, -34, 17), (-41, -42, 18), (-38, -52, 13),
        (-33, -60, 13), (-27, -68, 12), (-20, -76, 11), (-12, -86, 18),
        (-6, -90, 16), (0, -95, 13), (37, -91, 17), (38, -99, 15),
        (22, -69, 21), (20, -30, 15),
    ]
    with m.drape():
        for x, y, height in crowns:
            m.tree(x, y, 0, height)


def build(m):
    m.column(*CENTRE, -1.3, 26.15, 1.44, pavement("e8cfa9"), 32)
    m.column(*CENTRE, .14, 24.8, .12, pavement("d6bfa5"), 32)
    for i in range(8):
        arch(m, i*STEP)
        pier(m, (i+.5)*STEP)
    canopy(m)
    for sign in (-1, 1):
        colonnade(m, sign)
    garden(m)
