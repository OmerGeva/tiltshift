"""American School of Bombay, secondary campus, Bandra Kurla Complex.

Local +X runs southeast along the entrance front and +Y northeast.
"""
from math import cos, pi, sin
from art import ashlar, glass, metal, pavers, standing_seam, warm

PLACE = dict(name="American School of Bombay", at=[72.87078,19.0676482], angle=-57,
             group="attraction", view=[-2, -3, 10, 18.45, 58, 88],
             replace=[[(-24.5, -14), (-12.5, -14), (-12.5, -21), (1, -21), (1, -33), (25, -33),
                       (25, 19), (15, 19), (15, 27), (1, 27), (1, 32), (-24.5, 32)],
                      [(27, -36), (40, -36), (40, 17), (27, 17)]],
             lot=dict(ground=[(-26, -15.5), (-14, -23), (-8, -35), (1, -38), (41.5, -38),
                              (41.5, 18.5), (26, 20), (16, 28.5), (2, 33.5), (-26, 33.5)],
                      surface="plaza"))

WALL = ashlar("d9bf9c")
BASE = ashlar("b99b78")
TRIM = ashlar("dcc6a5")
ROOF = "a9a197"  # paving paint would fade out near the lot edge
SHADE = ashlar("8d7860")
TEAL = glass("2f6a68")
FRAME = metal("54605f")
SILVER = metal("aeb4b7")
SEAM = standing_seam("c3c8ca")
FASCIA = metal("858d93")
SOFFIT = metal("39474b")
STEEL = metal("a5a29a")
FABRIC = "f0eee7"
BLUE = metal("3f76b0")
PAVE = pavers("b1a797")
LIT = warm("d9b987")

WING = [(1, -33), (25, -33), (25, 19), (15, 19), (15, 27), (1, 27)]
CANOPY = [(-20, -11), (-15, -11), (-15, -18), (-9, -18), (-9, -24), (1, -24), (3, -22), (3, 24), (-20, 24)]


def opening(m, face, s, z, w, h, lit=False):
    if m.detail:
        face.panel(s, z-.12, w+.24, h+.24, FRAME, .05)
    face.panel(s, z, w, h, LIT if lit else TEAL, .1)


def mass(m, ring, z, top, parapet=.9):
    """Walls rise past a sunken roof deck."""
    m.prism(ring, z, top, WALL, cap=False)
    m.cap(ring, top-parapet, ROOF)
    for face in m.walls(ring):
        # Inner side of the parapet and its coping.
        a, b = face.pt(0, top, -.3), face.pt(face.length, top, -.3)
        m.quad(b, a, (*a[:2], top-parapet), (*b[:2], top-parapet), WALL)
        m.quad(face.pt(0, top), face.pt(face.length, top), b, a, TRIM)


def west_block(m):
    ring = [(-24.5, -14), (-12.5, -14), (-12.5, 18), (-12.5, 32), (-24.5, 32)]
    mass(m, ring, 0, 16.5)
    front, _, _, _, street = m.walls(ring)
    for f, z in enumerate((4.6, 8.4, 12.2)):
        opening(m, front, 9.4, z, 1.15, 1.2, f == 1)
    # Small rooms along the northwest street, under a blank hall wall.
    for f, z in enumerate((1.6, 12.4)):
        for i in range(7):
            opening(m, street, 4+i*5.1, z, 1.2, 1.1, (i*5+f*3) % 11 == 2)
    # Silver corner bay, with three green glass bands.
    for face, s in ((street, street.length-2.1), (front, 1.0)):
        w = 4.2 if face is street else 2.0
        face.panel(s, 2.6, w, 12.3, SILVER, .16)
        for f, z in enumerate((4, 8, 12)):
            face.panel(s, z, w-.3, 2.2, LIT if f == 0 and face is front else TEAL, .24)
            if m.detail:
                face.panel(s, z+1.05, w-.3, .09, SILVER, .29)


def back_block(m):
    ring = [(-12.5, 18), (1, 18), (1, 32), (-12.5, 32)]
    mass(m, ring, 0, 21.5)
    inner, _, back, _ = m.walls(ring)
    for f, z in enumerate((6.4, 10.2, 14, 17.8)):
        inner.panel(6.7, z, 12, 1.8, TEAL, .06)
        if f % 2:
            inner.panel(3.4, z+.1, 2.2, 1.6, LIT, .12)
        for i in range(4):
            opening(m, back, 2.2+i*3, z, 1.25, 1.2, (i+f*3) % 7 == 1)


def rounded_bay(m, face):
    """Projecting bay high on the entrance front."""
    n = 8 if m.detail else 5
    def ring(z, r=1.):
        points = []
        for i in range(n+1):
            t = pi*i/n
            points.append((*face.xy(9.65-2.35*cos(t)*r, 1.65*sin(t)**.6*r if 0 < i < n else 0), z))
        return points
    levels = [(14.0, SILVER), (15.2, TEAL), (17.0, SILVER), (18.7, TEAL), (20.6, SILVER), (21.9, None)]
    for (z, tint), (top, _) in zip(levels, levels[1:]):
        a, b = ring(z), ring(top)
        for i in range(n):
            m.quad(a[i], a[i+1], b[i+1], b[i], tint)
    low, high, tip = ring(14.0), ring(21.9), face.pt(9.65, 13.2)
    for i in range(n):
        m.tri(low[i+1], low[i], tip, SILVER)
        m.tri(high[i], high[i+1], face.pt(9.65, 21.9), SILVER)


def wing(m):
    mass(m, WING, 0, 23)
    front, side, notch, step, back, court = m.walls(WING)
    rows = [(18.5, (3.5, 6, 13)), (14.6, (3.5, 6, 13)), (10.6, (3.5, 6, 8.4, 10.8, 13)),
            (4.7, (6.2, 8.4, 10.8, 13))]
    for f, (z, columns) in enumerate(rows):
        for i, s in enumerate(columns):
            opening(m, front, s, z, 1.1, 1.15, (f*2+i) % 6 == 1)
        if m.detail:
            front.panel(15.9, z+.3, .65, .5, SHADE, .05)
    rounded_bay(m, front)
    for f in range(5):
        z = 3+f*3.9
        for i in range(12):
            opening(m, side, 3+i*4.1, z, 1.35, 1.25, (i*7+f*5+i*f) % 13 == 3)
        for i in range(3):
            opening(m, back, 2.8+i*4.2, z, 1.3, 1.2, (i*2+f*3) % 9 == 4)
        # The return wall beside the entrance has one window a floor.
        opening(m, court, 56.6, z, 1.15, 1.15, f == 3)
        if f:
            # Glazed galleries overlook the covered court.
            court.panel(27, z-.2, 34, 2.1, TEAL, .06)
            for i in range(5):
                if (i*3+f*2) % 5 < 2:
                    court.panel(13.4+i*6.8, z, 3, 1.7, LIT, .12)
            if m.detail:
                for i in range(12):
                    court.panel(10.4+i*3, z-.2, .12, 2.1, SILVER, .17)


def entrance(m):
    """Stepped forecourt, blank name panel and raised court."""
    m.prism([(-12.5, -17), (-2.6, -17), (-2.6, 18), (-12.5, 18)], 0, 5.2, WALL, PAVE)
    m.prism([(-2.6, -10), (1, -10), (1, 18), (-2.6, 18)], 0, 5.2, WALL, PAVE)
    face = m.wall((-12.5, -17), (-2.6, -17))
    face.panel(5, .9, 7.6, 2.45, glass("385250"), .08)
    for i in (0, 3):
        face.panel(2.15+i*1.9, 1.05, 1.7, 2.1, LIT, .14)
    face.box(5, 3.5, 9.6, .35, 2.5, TRIM, .2)
    steps = 5 if m.detail else 2
    for i in range(steps):
        m.box(-7.6, -18.9+i*.38, 0, 9.8, 3.8-i*.76, .9*(i+1)/steps, BASE, bottom=False)
    # Flight to the court, tucked against the tall wing.
    steps = 13 if m.detail else 5
    for i in range(steps):
        d = 7/steps
        m.box(-.8, -17+(i+.5)*d, 0, 3.4, d, 5.2*(i+1)/steps, BASE, bottom=False)
    m.quad((-2.65, -17.2, 0), (-2.65, -10, 0), (-2.65, -10, 6.1), (-2.65, -17.2, 1.2), WALL)
    colors = ("b7463f", "e6e1d3", "3c6593", "4c8558", "dfb551", "e6e1d3")
    count = 18 if m.detail else 9
    for i in range(count):
        s = .5+9*i/(count-1)
        if m.detail:
            face.panel(s, 6, .06, 1.9, SILVER, .3)
        face.panel(s+.2, 6.6, .34 if m.detail else .62, 1.2, colors[i % 6], .34)
    m.light(-7.6, -18.5, 3, 8, "ffd19a")
    m.light(-6, 0, 9, 13, "ffd9ad")


def canopy(m):
    """Broad metal roof with a sawtooth corner over the open court."""
    low, high = 23.7, 25.7
    m.sides(CANOPY, low+.7, CANOPY, high, FASCIA)
    m.cap(CANOPY, high, SEAM)
    # Fascia folds inward before meeting the dark underside.
    inner = [(-18.6, -9.6), (-13.6, -9.6), (-13.6, -16.6), (-7.6, -16.6), (-7.6, -22.6),
             (.4, -22.6), (1.6, -21.4), (1.6, 22.6), (-18.6, 22.6)]
    m.sides(inner, low, CANOPY, low+.7, FASCIA)
    # The soffit faces down.
    before = len(m.faces)
    m.cap(inner, low, SOFFIT)
    m.faces[before:] = [(c, b, a, t) for a, b, c, t in m.faces[before:]]
    for x, y in ((-17, -6), (-17, 8), (-17, 20)):
        m.column(x, y, 15.6, .36, 6.4, TRIM, 8, cap=False)
        for dx, dy in ((-1.5, -1.5), (1.5, -1.5), (1.5, 1.5), (-1.5, 1.5)):
            m.beam((x, y, 21.8), (x+dx, y+dy, low), .13, STEEL, 4 if m.detail else 3)
    if m.detail:
        # Space frame below the soffit.
        for i in range(12):
            y = -8+i*2.7
            for j in range(6):
                x = -17.3+j*3.3
                m.wire((x, y, low-.05), (x+1.65, y, low-1.4), .07, STEEL)
                m.wire((x+1.65, y, low-1.4), (x+3.3, y, low-.05), .07, STEEL)
            m.wire((-15.65, y, low-1.4), (.85, y, low-1.4), .07, STEEL)


def rooftop(m):
    # Stair and lift rooms over the northeast range.
    m.box(-20.2, 28, 15.6, 7.4, 7, 9.6, WALL, top=ROOF)
    m.box(-4, 28.6, 20.6, 7.2, 5.6, 4.5, WALL, top=ROOF)
    m.box(-4, 28.6, 25.1, 7.9, 6.3, .4, TRIM)
    for f in range(2):
        m.wall((-7.6, 25.8), (-.4, 25.8)).panel(2+f*3.3, 21.6, 2.2, 2.4, TEAL, .06)
    m.column(-5.6, 29, 25.5, 1, 1.5, metal("383d40"), 12 if m.detail else 7)
    # Daylit rooftop studio.
    m.box(9.4, 15, 22.1, 9.2, 13, 2.9, WALL, top=SEAM)
    studio = m.wall((14, 8.5), (14, 21.5))
    for i in range(4):
        studio.panel(1.9+i*3, 22.9, 2.3, 1.6, LIT if i == 2 else TEAL, .07)
    # Chillers and blue pipework.
    for i in range(6):
        y = -16.4+i*3.8
        m.box(16.4, y, 22.3, 6.8, 2.5, 2.1, SILVER, bottom=False)
        for dx in (-2.1, 0, 2.1):
            if m.detail:
                m.column(16.4+dx, y, 24.4, .78, .22, FRAME, 9)
    for x in (12.1, 20.7):
        m.beam((x, -18, 22.9), (x, 4.5, 22.9), .28, BLUE, 6 if m.detail else 4)
    m.beam((12.1, -18, 22.9), (20.7, -18, 22.9), .28, BLUE, 6 if m.detail else 4)
    # Screened store behind the front parapet.
    m.box(6.2, -26.5, 22.1, 7.6, 5, 1.5, metal("48675b"))
    for x, y, h in ((22.7, -12, 6), (23.2, 9, 5)):
        m.beam((x, y, 22.1), (x, y, 22.1+h), .13, SILVER, 4)
        if m.detail:
            m.box(x, y, 21.4+h, .9, .16, 1.1, SILVER)


def tent(m, w, s, e, n, eave, peak, bays):
    """White tensile roof, one high ridge point in each bay."""
    long_y = n-s > e-w
    size = (n-s if long_y else e-w)/bays
    for i in range(bays):
        a, b = (s if long_y else w)+i*size, (s if long_y else w)+(i+1)*size
        ring = [(w, a), (e, a), (e, b), (w, b)] if long_y else [(a, s), (b, s), (b, n), (a, n)]
        cx, cy = sum(p[0] for p in ring)/4, sum(p[1] for p in ring)/4
        mid = [(cx+(x-cx)*.42, cy+(y-cy)*.42) for x, y in ring]
        rise = eave+(peak-eave)*.36
        for k in range(4):
            j = (k+1) % 4
            p, q, r, t = (*ring[k], eave), (*ring[j], eave), (*mid[j], rise), (*mid[k], rise)
            m.quad(p, q, r, t, FABRIC)
            m.tri(t, r, (cx, cy, peak), FABRIC)
            # The underside hangs clear of the top sheet.
            t, r, q, p, tip = ((*v[:2], v[2]-.22) for v in (t, r, q, p, (cx, cy, peak)))
            m.quad(t, r, q, p, "cbc9c2")
            m.tri(r, t, tip, "cbc9c2")
            if m.detail or i in (0, bays-1):
                m.beam((*ring[k], 0), (*ring[k], eave), .1, SILVER, 4)


def grounds(m):
    m.cap(PLACE["lot"]["ground"], .05, PAVE)
    tent(m, 27, -36, 40, 17, 4.6, 8.4, 4)
    tent(m, 2, -37, 12, -33.4, 3, 4.1, 2)
    m.light(33, -10, 3, 9, "ffe0b8")
    for x, y in ((-5.5, -27), (-3.5, -31), (-1, -35), (15, -35.8), (19.5, -35.8), (24, -35.8)):
        m.tree(x, y, 0, 8.5, "royal palm")


def build(m):
    grounds(m)
    west_block(m)
    back_block(m)
    wing(m)
    entrance(m)
    canopy(m)
    rooftop(m)
