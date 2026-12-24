"""World War II Memorial Campanile, University of Kansas. Original geometry in metres."""
from math import pi, sqrt
from art import ashlar, brass, glass, metal

PLACE = dict(name="Campanile", at=[-95.246918906, 38.960000321], angle=-22, group="attraction",
             view=[0, 0, 18.2, 19.95, 60, 47], detail=24, anchor=[0, 0, 37.4], replace=[])

FACE = 3.38      # Surveyed half width of the shaft
CHAMFER = 2.67   # Where each face turns onto the diagonal corner
JAMB = 1.17      # Half width of the tall slot in every face
BELFRY = 23.0    # Top of the central ribs
HEAD = 29.6      # Head of the slot (estimated)
ROOF = 31.7      # Surveyed shoulder

# Height, inner and outer distance along the diagonal, half thickness
FIN = [(31.7, .95, 3.95, .60), (32.05, .95, 3.86, .58), (32.4, .95, 3.36, .54), (33.0, .95, 2.99, .50),
       (33.8, .95, 2.80, .47), (35.2, .95, 2.65, .46), (36.6, .95, 2.52, .45), (36.86, 1.12, 2.40, .38)]


def turn(points, i):
    """Quarter turns about the shaft keep the four faces exact."""
    for _ in range(i):
        points = [(-y, x) for x, y in points]
    return points


def octagon(face, corner):
    return [p for i in range(4) for p in turn([(face, -corner), (face, corner)], i)]


def build(m):
    stone = ashlar("e6dcc3")
    trim = "e6ddc8"
    base = ashlar("817d74")
    shade = "6f6a60"
    white = "dfe3e3"
    steel = metal("56646b")
    bronze = metal("5b4a39")

    def block(i, x, y, z, w, d, h, tint, **kw):
        """A box given in the frame of one face, with y pointing outward."""
        (x, y), = turn([(x, y)], i)
        m.box(x, y, z, *((w, d) if i % 2 == 0 else (d, w)), h, tint, **kw)

    # Four L-shaped corner piers leave the slots open from side to side.
    pier = [(FACE, JAMB), (FACE, CHAMFER), (CHAMFER, FACE), (JAMB, FACE),
            (JAMB, 2.5), (2.5, 2.5), (2.5, JAMB)]
    foot = [(FACE+.09, JAMB), (FACE+.09, CHAMFER+.04), (CHAMFER+.04, FACE+.09), (JAMB, FACE+.09),
            (JAMB, 2.4), (2.4, 2.4), (2.4, JAMB)]
    for i in range(4):
        m.prism(turn(foot, i), -.6, 1.25, base)
        m.prism(turn(pier, i), 1.25, HEAD, stone, cap=False)

    # A solid stone band ties the piers together under the crown.
    m.prism(octagon(FACE, CHAMFER), HEAD, ROOF, stone, cap="aaa496", bottom=True)

    # The memorial room is closed. The levels above are open between the slabs.
    m.box(0, 0, -.6, 4.98, 4.98, 5.3, shade)
    for z in (9.6, 14.3, 19.0, 22.45):
        m.box(0, 0, z, 4.98, 4.98, .22, shade)

    for i in range(4):
        door = i in (0, 2)
        bottom = 3.75 if door else 1.25
        # Local +Y faces north-northeast, so doors open toward the stadium and Memorial Drive.
        block(i, 0, 3.02, bottom, .74, .78, BELFRY-bottom, trim, bottom=False)
        block(i, 0, 3.24, HEAD+.12, .70, .50, 2.24, trim)
        for j in range(8):
            z = 4.95+j*2.35
            for side in (-1, 1):
                block(i, side*.77, 2.78, z, .80, .34, .48, trim)
        for side in (-1, 1):
            block(i, side*.77, 2.78, 22.52, .80, .34, .48, trim)
        if door:
            # A projecting surround and a pair of plain bronze leaves.
            for side in (-1, 1):
                block(i, side*1.20, 3.28, -.6, .34, .92, 3.70, trim, top=False)
            block(i, 0, 3.28, 3.10, 2.74, .92, .65, trim)
            block(i, 0, 2.86, -.6, 2.06, .12, 3.70, bronze, top=False)
            if m.detail:
                for side in (-1, 1):
                    for z in (.45, 1.30, 2.15):
                        block(i, side*.51, 2.95, z, .46, .07, .66, metal("77593c"))
                block(i, 0, 2.94, .3, .04, .06, 2.74, "2d2823")
        else:
            block(i, 0, 2.75, -.6, 2.34, .52, 1.85, base)
            for side in (-1, 1):
                block(i, side*.77, 2.60, 1.25, .80, .12, 3.70, glass("38444a"), top=False)

    # Steel bell frame, seen through the four belfry openings.
    posts = [(-1.75, -1.75), (1.75, -1.75), (1.75, 1.75), (-1.75, 1.75)]
    levels = (24.7, 26.5, 28.3)
    for x, y in posts:
        m.box(x, y, 22.67, .16, .16, HEAD-22.67, steel, top=False, bottom=False)
    for z in levels:
        for s in (-1, 1):
            m.box(0, s*1.75, z, 3.4, .16, .18, steel)
            m.box(s*1.75, 0, z, .16, 3.4, .18, steel)
        m.box(0, 0, z, 3.4, .16, .18, steel)
    n = 10 if m.detail else 6
    for j, z in enumerate(levels):
        r = (.58, .40, .27)[j]
        for x in ((-.8, .8) if j == 0 else (-1.1, 0, 1.1)):
            for y in (-1.15, 1.15):
                if m.detail:
                    m.lathe(x, y, [(r, z-1.5*r), (r*.72, z-1.05*r), (r*.56, z-.3*r), (.03, z)],
                            brass("7f6d4c"), n)
                else:
                    m.column(x, y, z-1.5*r, r, 1.5*r, brass("7f6d4c"), n, upper=r*.5, cap=False)
    if m.detail:
        for i in range(4):
            for s in (-1, 1):
                (a, b), = turn([(s*1.7, 1.86)], i)
                (c, d), = turn([(-s*1.7, 1.86)], i)
                m.beam((a, b, 22.75), (c, d, 24.7), .045, steel, 4)
            for x in (-.39, .39):
                block(i, x, 2.72, BELFRY, .05, .05, HEAD-BELFRY, steel, top=False, bottom=False)

    # Four white fins stand on the diagonals and flare outward at the shoulder.
    q = 1/sqrt(2)
    for i in range(4):
        def ring(a, b, t):
            section = [(a, -t), (b-.24, -t), (b, -t*.55), (b, t*.55), (b-.24, t), (a, t)]
            return turn([((u-v)*q, (u+v)*q) for u, v in section], i)
        for (z0, *low), (z1, *high) in zip(FIN, FIN[1:]):
            m.sides(ring(*low), z0, ring(*high), z1, white)
        m.cap(ring(*FIN[-1][1:]), FIN[-1][0], white)
        (x, y), = turn([(1.75*q, 1.75*q)], i)
        m.wire((x, y, 36.8), (x, y, 37.35), .018, "aeb4b4")
        if m.detail:
            # Maintenance rail between neighbouring fins.
            a, b = turn([(1.3, 1.95), (-1.3, 1.95)], i)
            for z in (32.25, 32.75):
                m.wire((*a, z), (*b, z), .025, "c4c9c8")

    # Restrained entrance pools and a low belfry glow (illustrative).
    for y in (-4.7, 4.7):
        m.light(0, y, .35, 3.2, "ffc68a")
    m.light(0, 0, 23.0, 3.0, "ffc68a")
