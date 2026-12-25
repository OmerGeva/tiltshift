"""Maratha Mandir, the 1958 cinema facing Mumbai Central station.

Local X runs along the street front, left to right as seen from the road.
Local -Y faces Dr Anandrao Nair Marg. Heights are estimates by eye.
"""
from math import hypot
from art import glass, metal, standing_seam, warm, washed

PLACE = dict(
    name="Maratha Mandir", at=[72.8221872, 18.9711045], angle=-106.4,
    group="attraction", view=[0, -4, 8, 19.55, 61, 114], detail=54,
    replace=[[[-19.8, -16.65], [19.8, -16.65], [19.8, -11.4], [23.2, -11.4], [23.2, -4.6],
              [19.8, -4.6], [19.8, 12.7], [14.2, 12.7], [14.2, 16.65], [-19.8, 16.65]]],
    lot=dict(ground=[-21, -17.85, 24.4, 17.85], surface="plaza"))

CREAM = "ebe3cd"
SHADE = "d3c9b1"
SALMON = "dd8162"
DEEP = "b9614a"
MARBLE = "4a5b51"
PLINTH = "aaa396"
ROOF = "a9a698"
SHEET = standing_seam("8f9a9b")
DARK = glass("34414a")
VOID = "4c4a44"
STEEL = metal("7e8587")
SIGN = "a5313c"
BLANK = "c9cdc6"
CASE = washed("8d9187")
BOARD = "51616d"

FRONT, WALL, SHOP = -16.65, -15.75, -12.9   # canopy edge, upper wall, ground floor wall
CANOPY, DECK, CORNICE, PARAPET, TOP = 4.0, 6.9, 12.5, 15.6, 20.4


def extrude(m, quad, y0, y1, tint, skip=(), back=True):
    """Push a convex X/Z outline, counterclockwise from the street, back from y0 to y1."""
    front = [(x, y0, z) for x, z in quad]
    rear = [(x, y1, z) for x, z in quad]
    for i in range(1, len(quad)-1):
        m.tri(front[0], front[i], front[i+1], tint)
        if back:
            m.tri(rear[0], rear[i+1], rear[i], tint)
    for i in range(len(quad)):
        if i not in skip:
            j = (i+1) % len(quad)
            m.quad(front[j], front[i], rear[i], rear[j], tint)


def ribbon(m, path, width, y0, y1, tint):
    """A mitred band. The path is its upper left edge, the band hangs below or to its right-hand side."""
    normals = []
    for (a, b), (c, d) in zip(path, path[1:]):
        n = hypot(c-a, d-b)
        normals.append(((d-b)/n, -(c-a)/n))
    inner = []
    for i, (x, z) in enumerate(path):
        p, q = normals[max(0, i-1)], normals[min(i, len(normals)-1)]
        k = width/(1+p[0]*q[0]+p[1]*q[1])
        inner.append((x+(p[0]+q[0])*k, z+(p[1]+q[1])*k))
    last = len(path)-2
    for i in range(last+1):
        skip = [s for s, hide in ((3, i > 0), (1, i < last)) if hide]
        extrude(m, [inner[i], inner[i+1], path[i+1], path[i]], y0, y1, tint, skip)


def masses(m):
    m.prism([(-19.8, FRONT), (19.8, FRONT), (19.8, 12.7), (14.2, 12.7), (14.2, 16.65), (-19.8, 16.65)],
            0, .14, PLINTH)
    # Recessed ground floor, then the foyer range over it.
    m.box(0, (SHOP-5)/2, .14, 38.6, -5-SHOP, CANOPY-.14, CREAM, top=False, bottom=False)
    m.box(0, (WALL-5)/2, CANOPY, 39.2, -5-WALL, 14.5-CANOPY, CREAM, top=ROOF)
    # Auditorium behind, with the small rear notch.
    hall = [(-19.6, -5), (19.6, -5), (19.6, 12.7), (14.2, 12.7), (14.2, 16.5), (-19.6, 16.5)]
    m.prism(hall, .14, 15.7, SHADE, ROOF)
    m.box(-1.9, 5.4, 15.7, 30.4, 18.2, .75, SHADE, top=False, bottom=False)
    a, b, s, n = -17.1, 13.3, -3.7, 14.5
    ridge, eave = 18.5, 16.45
    y = (s+n)/2
    m.quad((a, s, eave), (b, s, eave), (b, y, ridge), (a, y, ridge), SHEET)
    m.quad((b, n, eave), (a, n, eave), (a, y, ridge), (b, y, ridge), SHEET)
    m.tri((a, n, eave), (a, s, eave), (a, y, ridge), SHADE)
    m.tri((b, s, eave), (b, n, eave), (b, y, ridge), SHADE)
    # Service wing on the south side.
    m.box(21.4, -8, 0, 3.6, 6.8, 11.3, CREAM, top=ROOF, bottom=False)
    m.box(21.4, -8, 11.3, 3.6, 6.8, .3, SHADE, bottom=False)


def pylon(m):
    """Tall left-hand block with a slanted edge flowing into the long cornice."""
    extrude(m, [(-18.6, 10.6), (-5.1, 10.6), (-5.1, CORNICE), (-8.4, TOP-.45), (-18.6, TOP-.45)],
            WALL-.12, -5.1, CREAM, skip=(0,))
    ribbon(m, [(-19.8, TOP), (-8.05, TOP), (-4.55, CORNICE), (19.8, CORNICE)], .72, FRONT-.05, WALL+.05, SALMON)
    # Roof hood and its return on the north side.
    m.box(-13.9, -10.25, TOP-.45, 11.7, 10.3, .45, SALMON, top=ROOF)
    m.quad((-19.8, WALL, TOP), (-19.8, WALL, TOP-.72), (-19.8, -5.1, TOP-1.6), (-19.8, -5.1, TOP), DEEP)
    m.box(-19.22, -5.25, 10.85, 1.16, .3, TOP-10.85, SALMON, bottom=False)
    m.column(-18.55, WALL-.2, 10.5, .74, TOP-.7-10.5, SALMON, 14 if m.detail else 7, cap=False)
    # Pointed blade on the blank wall.
    extrude(m, [(-13.2, 15.55), (-7.0, 15.05), (-7.2, 15.6)], WALL-.6, WALL-.1, SALMON)


def parapet(m):
    m.box(7.2, WALL+.1, 14.5, 24.6, .4, .8, CREAM, bottom=False)
    extrude(m, [(-5.7, 15.05), (11.4, 15.05), (12.1, PARAPET), (-5.95, PARAPET)], WALL-.55, WALL+.35, SALMON)
    ribbon(m, [(10.8, 16.25), (14.3, 16.25), (14.3, 13.75), (19.6, 13.75)], .36, WALL-.42, WALL-.08, SALMON)
    m.box(12.55, WALL+.05, 15.25, 3.4, .3, .7, CREAM, bottom=False)
    m.box(19.45, -10.3, 14.5, .35, 10.5, .8, CREAM, bottom=False)
    # Blank red sign, with the lettering left out.
    m.box(3.1, WALL-.25, PARAPET+.12, 11.6, .32, 1.65, SIGN)
    if m.detail:
        for x in (-2, .5, 3.1, 5.7, 8.2):
            m.beam((x, WALL-.05, PARAPET+1.5), (x, WALL+1.5, 14.5), .06, STEEL, 4)


def canopy(m):
    # The deck wraps around both street corners.
    m.box(0, (FRONT-12)/2, CANOPY, 39.6, 4.65, .3, SHADE, top=False)
    m.box(0, FRONT+.15, CANOPY, 39.6, .3, DECK-CANOPY, SALMON)
    m.box(19.65, -14, CANOPY, .3, 5, DECK-CANOPY, SALMON)
    m.box(-19.65, -10.75, CANOPY, .3, 11.2, DECK-CANOPY, SALMON)
    # Slanted frame around the entrance hoarding.
    z0, z1 = DECK, 10.9
    extrude(m, [(-20.15, z1-.7), (-8.0, z1-.7), (-7.75, z1), (-20.3, z1)], FRONT-.3, WALL, SALMON)
    extrude(m, [(-19.8, z0), (-18.55, z0), (-18.85, z1-.7), (-20.15, z1-.7)], FRONT-.3, WALL, SALMON, skip=(0, 2))
    extrude(m, [(-10.35, z0), (-9.05, z0), (-8.0, z1-.7), (-9.45, z1-.7)], FRONT-.3, WALL, SALMON, skip=(0, 2))
    m.box(-19.75, -10.42, z1-.7, .9, 10.6, .7, SALMON)
    m.box(-14.4, WALL-.2, 7.15, 7.6, .16, 2.85, BLANK)
    # Main hoarding, blank.
    m.box(-2.1, FRONT+.45, DECK+.1, 12.6, .22, 3.35, BOARD)
    if m.detail:
        for x in (-8.4, -2.1, 4.2):
            m.box(x, FRONT+.33, DECK+.05, .1, .1, 3.45, STEEL)
        for z in (DECK+.08, DECK+3.42):
            m.box(-2.1, FRONT+.33, z, 12.7, .1, .1, STEEL)


def bands(m):
    """Balcony band with its pierced screen, wrapping the right-hand corner."""
    lo, hi = 7.75, 10.35
    m.box(12.1, WALL-.3, lo, 15.4, .6, hi-lo, CREAM)
    m.box(19.55, -13.6, lo, .5, 4.3, hi-lo, CREAM)
    front = m.wall((4.4, WALL-.6), (19.8, WALL-.6))
    side = m.wall((19.8, WALL-.6), (19.8, -11.5))
    m.wall((4.4, WALL), (19.6, WALL)).panel(7.6, DECK, 15.2, lo-DECK, VOID, .03)
    for face in (front, side):
        n = round(face.length/(.46 if m.detail else 1.38))
        for row in range(3 if m.detail else 1):
            z = 8.78+row*.38 if m.detail else 8.86
            face.row(n, z, .22 if m.detail else .7, .23 if m.detail else .5, VOID if m.detail else SHADE, .2, .03)
        for z in (8.35, 10.02):
            if m.detail:
                face.panel(face.length/2, z, face.length, .09, SALMON, .05)
    # Cornice returns to the side wall.
    m.box(19.6, -10.9, CORNICE-.72, .4, 10, .72, SALMON)


def windows(m):
    face = m.wall((-19.6, WALL), (19.6, WALL))
    occupied = {2, 7}
    for i, x in enumerate((-3.7, -1.2, 1.2, 4.1, 6.7, 9.2, 11.8, 14.4, 17.2)):
        s = x+19.6
        w = 1.35 if i > 2 else .95
        if m.detail or i in occupied:
            face.panel(s, 10.58, w, .95, warm("9c9078") if i in occupied else DARK, .06)
        if m.detail:
            face.box(s, 10.46, w+.2, .22, .1, SHADE, .1)
            face.panel(s, 10.58, .06, .95, CREAM, .09)
            face.box(s, 11.56, w+.24, .34, .08, CREAM, .16)
    if not m.detail:
        face.panel(31.1, 10.68, 14.2, .72, DARK, .03)
    # Side elevations and rear exits are plain in the available evidence. Sparse openings are estimates.
    north, south = m.wall((-19.6, 16.5), (-19.6, -5)), m.wall((19.6, -4.4), (19.6, 12.7))
    rear = m.wall((14.2, 16.5), (-19.6, 16.5))
    for face, count in ((north, 5), (south, 4), (rear, 7)):
        for j, z in enumerate((4.7, 9.1)):
            for i in range(count):
                s = face.length*(i+.5)/count
                on = (i*5+j*7+count) % 13 == 0
                if m.detail or on:
                    face.panel(s, z, 1.2, 1.3, warm("9c9078") if on else DARK, .05)
                if m.detail:
                    face.box(s, z+1.4, 1.5, .5, .09, SHADE, .24)
        if m.detail:
            for i in range(count+1):
                face.box(max(.25, min(face.length-.25, face.length*i/count)), .14, .42, .34, 15.3, SHADE, .1)
            for t in (.25, .75):
                face.panel(face.length*t, .14, 1.9, 2.4, STEEL, .06)
    wing = m.wall((23.2, -11.4), (23.2, -4.6))
    fore = m.wall((19.8, -11.4), (23.2, -11.4))
    for f in range(3):
        z = 1.3+f*3.4
        for face, spots in ((wing, (1.7, 5.1)), (fore, (1.7,))):
            for i, s in enumerate(spots):
                on = f == 1 and face is wing and i == 0
                if m.detail or on:
                    face.panel(s, z, 1.15, 1.5, warm("9c9078") if on else DARK, .05)
                if m.detail:
                    face.box(s, z+1.6, 1.45, .5, .09, SHADE, .24)


def entrance(m):
    face = m.wall((-19.3, SHOP), (19.3, SHOP))
    face.panel(19.3, .14, 38.6, 2.95, MARBLE, .04)
    # Alternating display cases, doors and the booking window.
    kinds = "ocddocxooc"
    for i, kind in enumerate(kinds):
        s = 2.2+i*3.8
        if kind == "d":
            if m.detail:
                face.panel(s, .14, 3.0, 2.75, SALMON, .07)
            for t in (-.68, .68):
                face.panel(s+t, .18, 1.22, 2.45, warm("a88f6a"), .1)
        elif kind == "x":
            face.panel(s, 1.05, 1.5, 1.15, warm("a88f6a"), .08)
        elif m.detail or kind == "c":
            if m.detail:
                face.panel(s, .78, 2.5, 1.75, SALMON, .07)
            face.panel(s, .9, 2.26, 1.51, CASE if kind == "c" else DARK, .1)
    for i in range(8):
        x = -18.4+i*5.257
        m.box(x, -15.75, .14, .62, .62, 2.75, MARBLE, top=False, bottom=False)
        m.column(x, -15.75, 2.89, .27, CANOPY-2.89, CREAM, 10 if m.detail else 5, cap=False)
    for x in (-15, -7.5, 0, 7.5, 15):
        m.light(x, -14.7, 3.7, 4.2, "ffd49a")
    m.light(-14.4, -17.4, 9, 4.6, "ffe2b8")
    m.light(-2.1, -17.4, 8.8, 5.2, "ffe2b8")


def rooftop(m):
    """Estimated plant, simplified but present from afar."""
    for x in (15.8, 17.7):
        m.column(x, 7.6, 15.7, .82, 1.6, "4a4d4d", 12 if m.detail else 6)
    m.box(16.7, 1.6, 15.7, 3.6, 3.4, 2.2, CREAM, top=ROOF, bottom=False)
    for x in (0, 4.2, 8.4):
        m.box(x, -8.4, 14.5, 2.2, 1.5, 1.25, STEEL, bottom=False)
        if m.detail:
            m.column(x, -8.4, 15.75, .52, .1, VOID, 12)
    m.wire((-17.2, -7.6, TOP), (-17.2, -7.6, TOP+.9), .05, STEEL)
    if m.detail:
        for x in (-12, -5, 2, 9):
            m.column(x, 5.4, 18.35, .38, .7, STEEL, 8)
        m.beam((-1, -7.2, 14.75), (10, -7.2, 14.75), .16, STEEL, 5)
        m.box(16.7, -.13, 15.7, .9, .08, 1.9, STEEL)
        for x in (4.9, 13.4):
            m.beam((x, WALL-.12, 10.4), (x, WALL-.12, CORNICE-.7), .06, SHADE, 5)


def build(m):
    masses(m)
    pylon(m)
    parapet(m)
    canopy(m)
    bands(m)
    windows(m)
    entrance(m)
    rooftop(m)
