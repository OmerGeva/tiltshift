"""A two-storey shop building with a timber beer-hall front on Third Avenue.

Local +X faces the avenue, +Y runs uptown along the frontage.
"""
from math import cos, pi, sin
from art import (brick, glass, leaf, lit, metal,
                 shingle, warm, window)

PLACE = dict(name="712 Third Avenue", at=[-73.9734903, 40.7526372],
             angle=-29.14, group="building", detail=46,
             view=[3, 0, 5, 20.3, 44, -27], anchor=[8, 0, 11],
             replace=[[0, 0, 8, 6]])

WEST, STEP, INNER, EAST = -14.52, -10.45, 12.75, 14.55
SIDE = 7.45
DECK, ROOF, PARAPET = 5.1, 9.1, 9.5
EAVE, PEAK = 8.0, 10.65

WHITE = brick("e6dfd1")
PARTY = brick("b9a999")
TIMBER = "6a5243"
BEAM = "7e5540"
PICKET = "bf9468"
SHADE = "3d2a21"
TRIM = "f3eee2"
FRAME = metal("4d4a46")
PANE = glass("42545c")
TAR = "5d5854"
COPING = metal("a9a59d")
GREEN = leaf("5c8045")


def front(m, x, y1, y2, z1, z2, paint):
    """One upright panel facing the avenue."""
    m.quad((x, y1, z1), (x, y2, z1), (x, y2, z2), (x, y1, z2), paint)


def slope(y):
    """Upper line of the front gable."""
    return PEAK - (PEAK-EAVE)*abs(y)/SIDE


def shell(m):
    whole = [(WEST, -SIDE), (EAST, -SIDE), (EAST, SIDE), (WEST, SIDE)]
    south, east, north, west = m.walls(whole)
    for wall in (south, north, west):
        m.quad(wall.pt(0, -.4), wall.pt(wall.length, -.4),
               wall.pt(wall.length, DECK), wall.pt(0, DECK), PARTY)
    front(m, EAST, -SIDE, SIDE, 3.45, DECK, WHITE)
    m.cap(whole, DECK, TAR)
    upper = [(STEP, -SIDE), (INNER, -SIDE), (INNER, SIDE), (STEP, SIDE)]
    for i, wall in enumerate(m.walls(upper)):
        m.quad(wall.pt(0, DECK), wall.pt(wall.length, DECK),
               wall.pt(wall.length, PARAPET), wall.pt(0, PARAPET),
               SHADE if i == 1 else PARTY)
    m.cap(upper, ROOF, TAR)
    # A low coping surrounds the flat roof.
    mid, span = (STEP+INNER)/2, INNER-STEP
    for y in (-SIDE+.14, SIDE-.14):
        m.box(mid, y, ROOF, span, .3, PARAPET-ROOF+.06, COPING, bottom=False)
    m.box(STEP+.14, 0, ROOF, .3, 2*SIDE-.6, PARAPET-ROOF+.06, COPING, bottom=False)
    if m.detail:
        m.box(WEST+.12, 0, DECK, .24, 2*SIDE, .3, COPING, bottom=False)
        for y in (-SIDE+.12, SIDE-.12):
            m.box((WEST+STEP)/2+.1, y, DECK, STEP-WEST-.3, .24, .3, COPING, bottom=False)


def shops(m):
    """Three street openings. Their division and trim are estimates."""
    x = EAST-.35
    front(m, x, -SIDE, SIDE, 0, 3.45, PANE)
    m.quad((x, -SIDE, 3.45), (x, SIDE, 3.45), (EAST, SIDE, 3.45), (EAST, -SIDE, 3.45), SHADE)
    for y, w in ((-7.2, .5), (-2.05, .4), (.05, .4), (7.2, .5)):
        m.box(EAST-.18, y, -.4, .38, w, 3.85, WHITE, top=False, bottom=False)
    # The same rooms are occupied in both levels of detail.
    for y1, y2, paint in ((-6.8, -5.3, warm("8e7c62")), (-3.75, -2.35, window("8b8a78")),
                          (.4, 1.95, warm("8e7c62")), (3.55, 5.05, window("8b8a78")),
                          (-1.65, -.35, warm("7b5a3c"))):
        front(m, x+.03, y1, y2, .62, 2.6, paint)
    # Plain sign bands, left without names or marks.
    for y, w, paint in ((-4.6, 4.7, "e8e4d8"), (3.5, 6.5, "c2a070")):
        m.box(EAST+.1, y, 2.78, .24, w, .74, paint)
    m.box(EAST+.1, -1, 2.78, .24, 1.7, .55, BEAM)
    m.box(EAST+.5, -4.6, 2.62, .9, 4.5, .13, "bd9250")
    if not m.detail:
        return
    for y1, y2, n in ((-6.95, -2.25, 3), (.25, 6.95, 4)):
        for i in range(n+1):
            m.box(x+.09, y1+(y2-y1)*i/n, 0, .11, .09, 2.78, FRAME, top=False, bottom=False)
        for z, h in ((0, .55), (2.6, .1)):
            m.box(x+.07, (y1+y2)/2, z, .12, y2-y1, h, FRAME, bottom=False)
    m.box(x+.07, -1, 0, .12, .1, 2.6, BEAM, bottom=False)
    for y in (-1.75, -.25):
        m.box(x+.07, y, 0, .12, .14, 2.7, BEAM, bottom=False)
    for y in (-3.05, .95):
        m.box(x+.13, y, .95, .06, .06, .65, metal("c8c2b4"))


def balcony(m):
    # Recessed terrace behind a continuous rail.
    for y in (-SIDE+.24, SIDE-.24):
        m.box((INNER+EAST)/2, y, DECK, EAST-INNER, .48, EAVE-DECK, TIMBER, top=False, bottom=False)
    front(m, INNER+.04, -6.9, 6.9, DECK+.1, 7.62, PANE)
    for i in (1, 2, 5, 8):
        y = -6.9+13.8*(i+.5)/10
        front(m, INNER+.07, y-.6, y+.6, DECK+.75, 7.4,
              warm("8b6944") if i % 2 else window("91805f"))
    m.quad((INNER, 6.97, 7.72), (EAST, 6.97, 7.72), (EAST, -6.97, 7.72),
           (INNER, -6.97, 7.72), TRIM)
    m.box(EAST+.16, 0, 4.72, .52, 14.86, .62, BEAM)
    front(m, EAST+.3, -7.3, 7.3, 5.34, 6.32, SHADE)
    m.quad((EAST+.24, 7.3, 5.34), (EAST+.24, -7.3, 5.34),
           (EAST+.24, -7.3, 6.32), (EAST+.24, 7.3, 6.32), PICKET)
    m.box(EAST+.27, 0, 6.32, .24, 14.86, .1, FRAME)
    # Planting runs along the foot of the rail.
    m.box(EAST+.45, 0, 5.24, .16, 14.5, .2, GREEN)
    if not m.detail:
        front(m, EAST+.33, -7.3, 7.3, 5.4, 6.27, PICKET)
        return
    piers = (-6.95, -3.5, 3.5, 6.95, 0)
    for y in piers[:4]:
        m.box(EAST+.34, y, 5.36, .1, .62, .96, BEAM)
    m.box(EAST+.45, 0, 4.84, .08, 1.65, .42, "a56a42")
    n = 46
    for i in range(n):
        y = -7.2+14.4*(i+.5)/n
        if min(abs(y-p) for p in piers[:4]) < .42:
            continue
        # A narrow waist gives the sawn boards their pierced outline.
        a = [(-.13, 5.38), (.13, 5.38), (.085, 5.84), (.13, 6.3), (-.13, 6.3), (-.085, 5.84)]
        p = [(EAST+.34, y+u, z) for u, z in a]
        m.quad(p[0], p[1], p[2], p[5], PICKET)
        m.quad(p[5], p[2], p[3], p[4], PICKET)
    for i in range(24):
        y = -7+14*(i+.5)/24
        h = .15+.13*((i*7) % 5)/4
        m.box(EAST+.5, y, 5.3-h, .17, .36, h+.22, GREEN, bottom=False)
    # Blue and white bunting drops in shallow swags between the posts.
    for start, end in ((-6.5, -3.9), (-3.1, -.9), (.9, 3.1), (3.9, 6.5)):
        count = 6
        for i in range(count):
            t = (i+.5)/count
            y = start+(end-start)*t
            z = 6.24-.24*sin(pi*t)
            m.tri((EAST+.41, y-.14, z), (EAST+.41, y, z-.3), (EAST+.41, y+.14, z),
                  "4d86b8" if i % 2 else "eef1ee")
    for i in range(11):
        y = -6.9+13.8*i/10
        m.box(INNER+.11, y, DECK+.1, .1, .13, 7.62-DECK-.1, BEAM, top=False, bottom=False)
    for z in (5.8, 6.7):
        m.box(INNER+.1, 0, z, .07, 13.8, .06, BEAM)
    for i in range(13):
        m.box((INNER+EAST)/2, -6.6+1.1*i, 7.58, EAST-INNER-.1, .15, .13, SHADE, top=False)
    for y in (-4.95, -1.65, 1.65, 4.95):
        m.box(13.75, y, 7.64, .2, .2, .06, lit("ffd199"))
    for y in (-2.2, 2.2):
        m.box(EAST-.15, y, 7.38, .04, .04, .4, FRAME)
        m.ellipsoid(EAST-.15, y, 7.2, .36, .36, .3, GREEN, 7, 4)


def gable(m):
    """The timber false gable, with a broad white scalloped bargeboard."""
    x, back = EAST+.1, EAST-1.05
    m.tri((x, -SIDE, EAVE), (x, SIDE, EAVE), (x, 0, PEAK), TIMBER)
    m.tri((back, SIDE, EAVE), (back, -SIDE, EAVE), (back, 0, PEAK), TIMBER)
    front(m, x, -SIDE, SIDE, 7.72, EAVE, BEAM)
    m.box(EAST+.14, 0, 7.7, .32, 14.5, .4, BEAM)
    # Roof covering over the narrow gable and a white leading edge.
    out = EAST+.44
    for side in (-1, 1):
        edge = SIDE+.14
        low = slope(edge)
        a, b = (0, PEAK+.12), (side*edge, low+.12)
        if side < 0:
            a, b = b, a
        m.quad((back-.1, a[0], a[1]), (out, a[0], a[1]),
               (out, b[0], b[1]), (back-.1, b[0], b[1]), shingle("665b50"))
        m.quad((out, a[0], a[1]-.5), (out, b[0], b[1]-.5),
               (out, b[0], b[1]), (out, a[0], a[1]), TRIM)
        m.quad((x, a[0], a[1]-.5), (x, b[0], b[1]-.5),
               (out, b[0], b[1]-.5), (out, a[0], a[1]-.5), SHADE)
        if m.detail:
            n = 9
            for i in range(n):
                y = side*(edge*(i+.55)/n)
                r = edge/n*.42
                foot = [(out+.025, y+u, slope(y+u)-.375) for u in (-r, r)]
                arc = [(out+.025, y+r*cos(pi*j/6), slope(y+r*cos(pi*j/6))-.375+.29*sin(pi*j/6))
                       for j in range(7)]
                mid = (out+.025, y, slope(y)-.375)
                for p, q in zip(arc, arc[1:]):
                    m.tri(mid, p, q, TIMBER)
    m.cap([(INNER, -SIDE), (EAST, -SIDE), (EAST, SIDE), (INNER, SIDE)], EAVE, TAR)
    # A living screen stands behind the gable at both ends.
    m.box(INNER+.16, 0, EAVE, .32, 14.9, 10.1-EAVE, GREEN, bottom=False)
    # Blank dimensional sign bar.
    m.box(EAST+.2, 0, 8.3, .2, 7.4, .42, metal("7f9bb5"))
    if m.detail:
        m.box(x+.05, 0, 8.72, .14, .24, 1.62, BEAM)
        for side in (-1, 1):
            m.beam((x+.05, side*.95, 8.72), (x+.05, side*2.75, 9.42), .1, BEAM, 4)
        for i in range(1, 25):
            y = -7+14*i/25
            top = slope(y)-.4
            if top > 8.15 and abs(y) > .2:
                front(m, x+.02, y-.018, y+.018, 8.1, top, SHADE)
        m.column(EAST-.2, 0, PEAK+.1, .025, 1.15, FRAME, 5)
        m.quad((EAST-.2, .02, 11.4), (EAST-.2, .62, 11.35),
               (EAST-.2, .62, 11.75), (EAST-.2, .02, 11.8), "dfe9ef")
        m.quad((EAST-.21, .62, 11.35), (EAST-.21, .02, 11.4),
               (EAST-.21, .02, 11.8), (EAST-.21, .62, 11.75), "dfe9ef")


def skylight(m):
    """Glazed roof lantern above the hall, its ridge running back from the street."""
    x, y, w, d = 4.2, -.35, 9.2, 5.7
    base, top = ROOF+.5, ROOF+1.75
    m.box(x, y, ROOF, w+.3, d+.3, base-ROOF, metal("c9c9c4"), bottom=False)
    l, r, s, n = x-w/2, x+w/2, y-d/2, y+d/2
    m.quad((l, s, base+.01), (r, s, base+.01), (r, y, top), (l, y, top), glass("6b8c96"))
    m.quad((r, n, base+.01), (l, n, base+.01), (l, y, top), (r, y, top), glass("6b8c96"))
    m.tri((r, s, base+.01), (r, n, base+.01), (r, y, top), TRIM)
    m.tri((l, n, base+.01), (l, s, base+.01), (l, y, top), TRIM)

    # Scattered lit panes suggest the hall below without a glowing roof.
    count = 9
    for i, side in ((1, -1), (4, -1), (5, 1), (7, 1)):
        a, b = l+w*(i+.08)/count, l+w*(i+.92)/count
        def at(u, t):
            return (u, y+side*d/2*(1-t), base+.045+(top-base)*t)
        corners = [at(a, .08), at(b, .08), at(b, .92), at(a, .92)]
        if side > 0:
            corners.reverse()
        m.quad(*corners, warm("8d9a8e"))
    m.box(x, y, top-.03, w+.2, .24, .22, TRIM)
    if m.detail:
        for i in range(count+1):
            u = l+w*i/count
            for side in (-1, 1):
                m.beam((u, y+side*d/2, base+.09), (u, y, top+.08), .075, TRIM, 4)


def services(m):
    """Rooftop air handlers, duct and vents. Sizes are estimates."""
    steel = metal("a7aaa7")
    for x, y, w, d, h in ((-6.3, -4.6, 2.7, 1.8, 1.45), (-7.5, 4.6, 2.5, 1.5, 1.3)):
        m.box(x, y, ROOF+.35, w, d, h, steel)
        if m.detail:
            for side in (-1, 1):
                m.box(x+side*w*.35, y, ROOF, .15, d+.3, .35, FRAME, bottom=False)
            m.column(x-.55, y, ROOF+.35+h, .48, .12, "5a5e5f", 10)
            for i in range(4):
                m.box(x+.35+i*.2, y, ROOF+.7, .06, d+.06, h-.6, FRAME, bottom=False)
    m.box(-4.6, 2, ROOF+.3, 5.4, .55, .5, steel)
    m.box(-3.6, -4.5, ROOF, 1.9, 2, 1.1, metal("6d7070"), bottom=False)
    if m.detail:
        for x, y, h in ((9.9, 4.9, .7), (.4, 5.4, .55), (-1.4, -5.8, .8), (10.4, -5.2, .5)):
            m.column(x, y, ROOF, .17, h, steel, 8)
        m.box(-9.1, 0, ROOF, 1.1, 1.2, .6, COPING, bottom=False)
        m.box(-12.5, -3.2, DECK, 1.7, 1.4, 1, steel, bottom=False)
        m.box(-12.6, 2.9, DECK, 1.2, 2.2, .7, COPING, bottom=False)


def north_side(m):
    """Small sash windows look over the single-storey neighbour."""
    wall = m.wall((INNER, SIDE), (STEP, SIDE))
    for i in range(5):
        s = 3.4+i*3.05
        paint = warm("82745c") if i in (1, 3) else PANE
        wall.panel(s, 6.05, .95, 1.6, paint, .05)
        if m.detail:
            wall.box(s, 5.93, 1.3, .16, .12, TRIM, .06)
            wall.box(s, 7.65, 1.2, .12, .13, TRIM, .05)
            for u in (-.54, 0, .54):
                wall.panel(s+u, 6.05, .11 if u else .05, 1.6, TRIM, .08)
            for z in (6.42, 6.82, 7.22):
                wall.panel(s, z, .95, .05, TRIM, .09)


def build(m):
    shell(m)
    shops(m)
    balcony(m)
    gable(m)
    skylight(m)
    services(m)
    north_side(m)
