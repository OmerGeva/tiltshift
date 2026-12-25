"""Collcutt's surviving Imperial Institute tower, on the Imperial College campus."""
from math import cos, pi, sin, tau
from art import ashlar, brass, brick, circle, glass, metal, pavers, rectangle, standing_seam, warm

PLACE = dict(name="Queen's Tower", at=[-0.1768552, 51.4983533], angle=7.13,
             group="attraction", view=[0, 0, 42, 18.35, 57, -32], detail=54,
             replace=[[[-6.04, -6.02], [6.04, -6.02], [6.04, 6.02], [-6.04, 6.02]]],
             lot=dict(ground=[-9.2, -9.2, 9.2, 9.2], surface="plaza"))

STONE = ashlar("ece4d3")
PALE = ashlar("f6efe0")
SHADE = ashlar("cbc1ae")
LEAD = metal("747a7c")
BRICK = brick("b7643f")
LOUVRE = metal("a4512d")
DARK = glass("343d43")
COPPER = standing_seam("85503f")
RIB = metal("9f6350")
BRONZE = metal("6d4238")
GILT = brass("e2b354")
YORK = pavers("c8bda8")

HALF = 5.72          # shaft face
TOP = 87.5           # 287 ft


def ring(m, half, z, h, tint, top=None):
    m.box(0, 0, z, half*2, half*2, h, tint, top=top or False, bottom=False)


def ledge(m, half, z, h, tint, top):
    """A projecting course with a visible underside."""
    m.box(0, 0, z, half*2, half*2, h, tint, top=top)


def octagon(half, cut):
    h, c = half, half-cut
    return [(-c, -h), (c, -h), (h, -c), (h, c), (c, h), (-c, h), (-h, c), (-h, -c)]


def balustrade(m, half, z, posts):
    """Rail and plinth stay in the overview. Balusters fill the gap close up."""
    if not m.detail:
        return ring(m, half, z, 1.14, PALE, PALE)
    for f in m.walls(rectangle(0, 0, half*2, half*2)):
        s = f.length/2
        f.box(s, z, f.length, .3, .2, PALE, -.15)
        f.box(s, z+.94, f.length, .34, .2, PALE, -.15)
        f.panel(s, z+.2, f.length, .74, SHADE, -.27)
        for i in range(posts):
            f.panel((i+.5)*f.length/posts, z+.2, .17, .74, PALE, -.03)
        for t in (.02, .34, .66, .98):
            f.box(t*f.length, z, .5, .42, 1.2, PALE, -.12)


def opening(m, f, s, z, w, h, tint, out, trim=.28):
    n = 8 if m.detail else 3
    f.arch(s, z, w+trim*2, h+trim, PALE, out, n)
    f.arch(s, z, w, h, tint, out+.05, n)


def pierced(m, f, s, z, w, h, top, thick):
    """A see-through arch joining a corner pier to the belfry."""
    n = 8 if m.detail else 3
    spring, r = z+h-w/2, w/2
    pts = [(s-r*cos(pi*i/n), spring+r*sin(pi*i/n)) for i in range(n+1)]
    for (a, u), (b, v) in zip(pts, pts[1:]):
        m.quad(f.pt(a, u), f.pt(b, v), f.pt(b, top), f.pt(a, top), STONE)
        m.quad(f.pt(b, v, -thick), f.pt(a, u, -thick), f.pt(a, top, -thick), f.pt(b, top, -thick), STONE)
        m.quad(f.pt(a, u, -thick), f.pt(b, v, -thick), f.pt(b, v), f.pt(a, u), SHADE)
    m.quad(f.pt(s-r, top), f.pt(s+r, top), f.pt(s+r, top, -thick), f.pt(s-r, top, -thick), LEAD)


def podium(m):
    for i in range(4):
        m.box(0, 0, i*.17, 17.2-i*.8, 17.2-i*.8, .17, YORK, bottom=False)
    ring(m, 6.04, .68, 7.72, STONE)
    ring(m, 6.42, .68, .62, PALE, PALE)
    for j, f in enumerate(m.walls(rectangle(0, 0, 12.08, 12.04))):
        c = f.length/2
        for t in (-5.55, -2.05, 2.05, 5.55):
            f.box(c+t, 1.3, 1.1, .5, 7.1, PALE, .1)
        for t in (-3.8, 3.8):
            f.panel(c+t, 1.45, 2.3, 1.9, BRICK, .07)
        f.panel(c, 1.45, 2.9, 1.9, BRICK if j else SHADE, .07)
        if not j:
            f.panel(c, .7, 1.7, 3.05, BRONZE, .42)
        for z in (3.45, 5.45, 6.75):
            for t, w in ((-3.8, 2.4), (0, 3), (3.8, 2.4)):
                f.panel(c+t, z, w, .26 if z > 4 else .2, BRICK if z > 4 else PALE, .08)
        if m.detail:
            for t in (-5.55, -2.05, 2.05, 5.55):
                f.box(c+t, 7.25, 1.2, 1.1, 1.15, SHADE, .3)
    ledge(m, 6.75, 8.4, .35, SHADE, PALE)
    ledge(m, 7.3, 8.75, .4, PALE, PALE)
    balustrade(m, 7.18, 9.15, 34)


def shaft(m):
    ring(m, HALF, 9.15, 43.5, STONE)
    # Vertical ribs leave a wider central window bay. Orange courses cross them.
    for j, f in enumerate(m.walls(rectangle(0, 0, HALF*2, HALF*2))):
        c = f.length/2
        for t, w in ((-4.98, 1.62), (-3.17, 1.6), (-1.6, 1.2), (1.6, 1.2), (3.17, 1.6), (4.98, 1.62)):
            f.box(c+t, 9.15, w, .28, 43.4, PALE, -.01, top=False)
        opening(m, f, c, 9.2, 1.75, 3.25, DARK, .2, .25)
        for i, z in enumerate((38.2, 48.4)):
            lit = (j*3+i*5) % 7 == 1
            f.arch(c, z-.25, 1.36, 3.65, PALE, .15, 8 if m.detail else 4)
            f.panel(c, z, .64, 1.95, warm("a08c6b") if lit else DARK, .2)
            if m.detail:
                f.panel(c, z+1.02, .7, .12, PALE, .24)
                f.box(c, z+2.12, 1.55, .24, .18, SHADE, .24)
                f.box(c, z-.42, 1.45, .26, .18, SHADE, .24)
    for z in (13.05, 14.0, 25.4, 36.6, 46.9, 51.6):
        ring(m, HALF+.2, z, .26, BRICK, SHADE)
        if m.detail:
            ledge(m, HALF+.27, z+.26, .13, PALE, PALE)


def upper_stage(m):
    # Dentilled cornice, first gallery and paired arches.
    ledge(m, HALF+.3, 52.55, .5, SHADE, PALE)
    if m.detail:
        for f in m.walls(rectangle(0, 0, HALF*2+.6, HALF*2+.6)):
            for i in range(17):
                f.box((i+.5)*f.length/17, 52.62, .32, .4, .55, PALE, .16)
    ledge(m, 6.42, 53.15, .28, LEAD, LEAD)
    balustrade(m, 6.3, 53.43, 32)
    ring(m, HALF, 53.4, 6.9, STONE)
    for z in (55.35, 56.15, 56.95, 57.75, 58.55):
        ring(m, HALF+.055, z, .2, BRICK)
    for f in m.walls(rectangle(0, 0, HALF*2, HALF*2)):
        c = f.length/2
        for t in (-5.1, 5.1):
            f.box(c+t, 53.43, 1.1, .3, 6.7, PALE, 0)
        f.panel(c, 54.6, 3.55, 3.45, PALE, .12)
        for t in (-.78, .78):
            opening(m, f, c+t, 54.7, 1.05, 2.75, DARK, .16, .16)
            if m.detail:
                for k in range(3):
                    f.panel(c+t, 55.05+k*.52, .96, .18, LOUVRE, .24)
        if m.detail:
            f.box(c, 54.65, .24, .3, 1.95, PALE, .3)
            for t in (-3.2, 3.2):
                for i in range(6):
                    f.panel(c+t+(i-2.5)*.42, 59.05, .23, .62, SHADE, .1)
        # Round corbel under the bowed centre of the gallery.
        x, y = f.xy(c, 0)
        n = 14 if m.detail else 8
        m.lathe(x, y, [(.35, 58.05), (.75, 58.4), (.85, 58.9), (1.35, 59.35), (1.8, 60.3)], PALE, n)
    ledge(m, 6.4, 60.15, .32, LEAD, LEAD)
    balustrade(m, 6.28, 60.47, 32)
    for f in m.walls(rectangle(0, 0, 12.56, 12.56)):
        x, y = f.xy(f.length/2, -.55)
        m.column(x, y, 60.3, 1.85, 1.38, PALE, 14 if m.detail else 8)


def belfry(m):
    body = octagon(5.05, 2.35)
    m.prism(body, 60.45, 67.2, STONE, cap=False)
    for z in (61.8, 62.65, 63.5, 64.35, 65.2):
        o = octagon(5.1, 2.37)
        m.prism(o, z, z+.2, BRICK, cap=False)
    m.prism(octagon(5.35, 2.45), 67.2, 67.55, LEAD, bottom=True)
    for f in [w for i, w in enumerate(m.walls(body)) if i % 2 == 0]:
        c = f.length/2
        for t in (-1.95, 1.95):
            f.box(c+t, 60.5, .85, .4, 6.7, PALE, .12)
        f.panel(c, 61.4, 3.1, 4.3, PALE, .1)
        opening(m, f, c, 61.5, 2.1, 3.55, DARK, .14, .24)
        for k in range(4 if m.detail else 2):
            step = .6 if m.detail else 1.1
            f.panel(c, 61.72+k*step, 1.98, .34 if m.detail else .55, LOUVRE, .24)
        # Blank frieze. The royal initials on the real building are omitted.
        f.panel(c, 65.75, 3, 1.1, PALE, .13)
        if m.detail:
            f.box(c, 65.65, .62, .3, 1.35, SHADE, .22)
    # Detached corner piers, open arches, round turrets and small stone domes.
    for sx in (-1, 1):
        for sy in (-1, 1):
            x, y = sx*5.35, sy*5.35
            m.box(x, y, 60.45, 1.05, 1.05, 6.25, PALE, bottom=False)
            for z in (62.2, 63.2, 64.2):
                m.box(x, y, z, 1.13, 1.13, .2, BRICK, top=False, bottom=False)
            m.box(x, y, 66.7, 1.32, 1.32, .25, LEAD, bottom=m.detail)
            m.box(x, y, 66.95, .78, .78, 1.15, PALE, bottom=False)
            m.box(x, y, 68.1, 1, 1, .16, SHADE, bottom=m.detail)
            m.column(x, y, 68.26, .42, .85, PALE, 8 if m.detail else 4, 0)
            n = 12 if m.detail else 7
            tx, ty = sx*3.95, sy*3.95
            m.column(tx, ty, 60.45, .95, 7.1, STONE, n, cap=False)
            if m.detail:
                for z in (62.2, 63.2, 64.2):
                    m.column(tx, ty, z, 1, .2, BRICK, n, cap=False)
            m.column(tx, ty, 67.5, 1.2, .25, SHADE, n)
            m.dome(tx, ty, 67.75, 1.08, 1.5, PALE, n, 4 if m.detail else 2)
            m.column(tx, ty, 69.2, .16, .5, PALE, 6, 0)
    for f in m.walls(rectangle(0, 0, 11.3, 11.3)):
        for s in (1.72, f.length-1.72):
            pierced(m, f, s, 61.7, 1.85, 3.5, 66.55, .55)
            f.box(s, 66.55, 1.95, .75, .25, SHADE, -.27)


def crown(m):
    n = 32 if m.detail else 14
    # Low circular drum with alternating stone piers and shaded openings.
    m.column(0, 0, 67.5, 5.05, .6, PALE, n)
    m.column(0, 0, 68.1, 4.72, 1.75, STONE, n, cap=False)
    for z in (68.45, 69.1):
        m.column(0, 0, z, 4.78, .24, BRICK, n, cap=False)
    k = 16
    for i in range(k):
        a = tau*(i+.5)/k
        if m.detail:
            m.box(4.75*cos(a), 4.75*sin(a), 68.1, .5, .72, 1.75, PALE, a, top=False, bottom=False)
            b = tau*i/k
            m.box(4.72*cos(b), 4.72*sin(b), 68.4, .24, .5, 1.05, DARK, b, top=False, bottom=False)
    m.column(0, 0, 69.85, 5.2, .4, PALE, n, 5.5, cap=False)
    m.column(0, 0, 70.25, 5.5, .18, LEAD, n)
    dome = [(5.32, 70.43), (5.3, 71.2), (5.02, 72.6), (4.45, 74), (3.6, 75.35), (2.65, 76.4), (1.85, 77.0)]
    m.lathe(0, 0, dome if m.detail else dome[::2], COPPER, n)
    for i in range(16 if m.detail else 0):
        a = tau*i/16
        p = [((r+.03)*cos(a), (r+.03)*sin(a), z) for r, z in dome]
        m.rail(p, .1, RIB, 4)
    # Open copper lantern with columns, inner drum and its own small dome.
    q = 16 if m.detail else 9
    m.lathe(0, 0, [(2.0, 76.8), (2.0, 77.15), (1.75, 77.35), (1.7, 78.0), (1.9, 78.15)], BRONZE, q)
    m.cap(circle(0, 0, 1.9, q), 78.15, BRONZE)
    m.column(0, 0, 78.15, .85, 2.35, DARK, 8, cap=False)
    for i in range(8):
        a = tau*(i+.5)/8
        m.column(1.45*cos(a), 1.45*sin(a), 78.15, .17, 2.35, RIB, 6 if m.detail else 4, cap=False)
    if m.detail:
        m.edge(circle(0, 0, 1.75, 16), 79.0, .06, RIB, 4)
        for i in range(24):
            a = tau*i/24
            m.wire((1.75*cos(a), 1.75*sin(a), 78.15), (1.75*cos(a), 1.75*sin(a), 79), .03, RIB)
    m.cap(circle(0, 0, 1.8, q)[::-1], 80.5, BRONZE)
    m.lathe(0, 0, [(1.8, 80.5), (1.78, 80.95), (2.02, 81.15), (2.02, 81.3), (1.62, 81.4),
                   (1.55, 82.0), (1.2, 82.75), (.5, 83.3)], COPPER, q)
    m.box(0, 0, 83.2, .7, .7, .85, BRONZE)
    m.box(0, 0, 84.05, 1.12, 1.12, .2, BRONZE)
    m.column(0, 0, 84.25, .5, .45, BRONZE, 4, .14, phase=pi/4)
    # Gilded ball and spike. The crown on the spike is reduced to a simple flare.
    m.ellipsoid(0, 0, 85.1, .34, .34, .4, GILT, 8 if m.detail else 5, 4 if m.detail else 3)
    m.column(0, 0, 85.4, .16, .65, GILT, 6 if m.detail else 4, .1)
    m.column(0, 0, 86.0, .1, .35, GILT, 6 if m.detail else 4, .27)
    m.column(0, 0, 86.35, .1, TOP-86.35, GILT, 6 if m.detail else 4, 0)


def build(m):
    podium(m)
    shaft(m)
    upper_stage(m)
    belfry(m)
    crown(m)
    # Soft architectural uplight, reduced from the college's occasional color washes.
    for f in m.walls(rectangle(0, 0, 13.2, 13.2)):
        m.light(*f.xy(f.length/2, .5), 10.2, 7, "ffd7a0")
        for t in (.2, .8):
            m.light(*f.xy(f.length*t, .6), 55.2, 5.5, "ffd7a0")
            m.light(*f.xy(f.length*t, .6), 63.6, 5.5, "ffcf96")
