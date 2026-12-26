"""Dhirubhai Ambani International School, Mumbai. The street is on the negative Y side.

Local +X runs south along the street and +Y runs east to the playing field.
A classroom wing steps down to the north, an open-gallery block marks the
entrance, and planted terraces climb the street wing to a taller south end.
"""
from zlib import crc32
from art import circle, glass, metal, pavers, warm

PLACE = dict(
    name="Dhirubhai Ambani International School",
    at=[72.87079666, 19.06677017],
    angle=-84.7,
    group="attraction",
    view=[1, -4, 12, 18.45, 60, 122],
    detail=45,
    replace=[[-45, 1, -12, 17], [-12, -2, 8, 16], [6, -20, 46, -3], [8, -3, 46, 9]],
    lot=dict(
        ground=[[-34, -30], [48, -30], [48, 11], [10, 18.5], [-47, 18.5], [-47, -9]],
        driveway=dict(path=[[-3, -12], [-3, -29.8]], width=6.5, color="b98370"),
    ),
)

CREAM = "ead3a6"
LIGHT = "f3e2bd"
SHADE = "d5b987"
CLAD = metal("cdb083")
ROOF = "c9bda4"
TILE = pavers("b8785f")
BLUE = glass("6c93b5")
DARK = glass("47525a")
FRAME = "5b6064"
STEEL = metal("a9a08c")
RAIL = metal("8f8d84")
LEAF = "56813f"
SIGN = "2f6fb2"

BASE = 7.4      # top of the entrance level and its clad band
FLOOR = 3.6
TOP = BASE+5*FLOOR
CROWN = TOP+4.2


def level(k):
    return BASE+k*FLOOR


def block(m, box, z, top, tint=CREAM, cap=ROOF):
    w, s, e, n = box
    m.prism([(w, s), (e, s), (e, n), (w, n)], z, top, tint, cap)


def lit(*key):
    """A few occupied rooms. The same rooms glow at both detail levels."""
    return crc32(repr(key).encode()) % 100 < 14


def opening(m, face, s, z, w, h, pane, bars=3, out=.05):
    if m.detail:
        face.panel(s, z-.12, w+.24, h+.24, FRAME, out)
    face.panel(s, z, w, h, pane, out+.05)
    if m.detail:
        for i in range(1, bars+1):
            face.panel(s-w/2+w*i/(bars+1), z, .09, h, LIGHT, out+.09)


def parapet(m, box, z, sides="wsen"):
    """Low solid coping that stands proud of each roof."""
    w, s, e, n = box
    for key, (x, y, a, b) in dict(w=(w+.14, (s+n)/2, .28, n-s), e=(e-.14, (s+n)/2, .28, n-s),
                                  s=((w+e)/2, s+.14, e-w, .28), n=((w+e)/2, n-.14, e-w, .28)).items():
        if key in sides:
            m.box(x, y, z, a, b, .75, CREAM, top=LIGHT, bottom=False)


def railing(m, a, b, z):
    if m.detail:
        for h in (.35, .65):
            m.wire((*a, z+h), (*b, z+h), .035, RAIL)


def shrub(m, x, y, z, r):
    if m.detail:
        m.ellipsoid(x, y, z+r*.75, r, r*.9, r*.85, LEAF, 7, 4)
    else:
        m.column(x, y, z, r, r*1.3, LEAF, 5, r*.45)


def classrooms(m):
    """Five bays. The two at the north end stop short."""
    pitch = 6.6
    rows = (1, 3, 4, 4, 4)
    for i, n in enumerate(rows):
        w = -45+i*pitch
        z = level(n)
        block(m, (w, 1, w+pitch, 17), BASE, z)
        if i < 2:
            parapet(m, (w, 1, w+pitch, 17), z, "wsn")
            railing(m, (w+.14, 1.14), (w+pitch, 1.14), z+.75)
        front = m.wall((w, 1), (w+pitch, 1))
        rear = m.wall((w+pitch, 17), (w, 17))
        for k in range(n):
            room = lit(i+1, k, 0)
            opening(m, front, pitch/2, level(k)+1.05, 4.5, 1.65, warm("9fb4c0") if room else BLUE)
            opening(m, rear, pitch/2, level(k)+1.05, 4.2, 1.6, warm("9fb4c0") if lit(i, k, 3) else BLUE)
            if m.detail:
                front.panel(pitch/2, level(k)+.02, pitch-.5, .12, SHADE, .04)
        if m.detail:
            front.box(0 if i else .25, BASE, .5, .34, z-BASE, LIGHT, .06)
    # End rooms look over the low north roof.
    for i, below in ((0, 0), (1, 1), (2, 3)):
        w = -45+i*pitch
        face = m.wall((w, 17), (w, 1))
        for k in range(below, rows[i]):
            for s in (4, 8, 12):
                opening(m, face, s, level(k)+1.05, 1.5, 1.6, BLUE, 1)
    # Entrance level is set back behind round columns, below a clad band.
    block(m, (-45, 3.6, -12, 17), 0, 5.2, SHADE, False)
    block(m, (-45.2, .8, -12, 17.2), 5.2, BASE+.05, CLAD, ROOF)
    under = m.wall((-45, 3.6), (-12, 3.6))
    for i in range(5):
        m.column(-44.4+i*pitch, 1.7, 0, .55, 5.2, LIGHT, 12 if m.detail else 6, cap=False)
        under.panel(3.3+i*pitch, .25, 4.8, 2.7, DARK, .05)
        under.panel(3.3+i*pitch, 3.2, 4.8, 1.5, warm("a9a98c") if i in (1, 3) else DARK, .05)
        if m.detail:
            for d in (-1.2, 0, 1.2):
                under.panel(3.3+i*pitch+d, .25, .12, 2.7, "92623a", .1)
    if m.detail:
        band = m.wall((-45.2, .8), (-12, .8))
        for i in range(1, 22):
            band.panel(i*33.2/22, 5.2, .07, 2.2, SHADE, .03)
    # Rear ground-floor rooms face the playing field. Layout estimated.
    back = m.wall((-12, 17.2), (-45.2, 17.2))
    for i in range(5):
        opening(m, back, 3.4+i*6.6, 1, 4.4, 2.8, DARK, 3)
    # Metal-clad upper room and the blank sign panel in front of it.
    block(m, (-29, 4.6, -12, 15), level(4), level(4)+3.3, CLAD)
    m.wall((-29, 4.6), (-12, 4.6)).panel(5, level(4)+.7, 8.6, 1.3, BLUE, .05)
    parapet(m, (-31.8, 1, -12, 17), level(4), "wsn")
    m.box(-18.2, 1.25, level(4)+.35, 11.8, .3, 2.3, SIGN)
    if m.detail:
        m.edge([(-24.1, 1.08), (-12.3, 1.08)], level(4)+2.7, .05, LIGHT, 4)
    # Solar water heating noted by the school. Exact layout estimated.
    for i in range(3):
        x = -30.2+i*.01
        m.quad((x, 5+i*3.4, level(4)+.35), (x+1.0, 5+i*3.4, level(4)+.35),
               (x+1.0, 7.6+i*3.4, level(4)+1.15), (x, 7.6+i*3.4, level(4)+1.15), glass("28384c"))


def galleries(m):
    """Open corridors over the entrance, with a glazed top floor above."""
    block(m, (-12, 1.6, 8, 16), 0, 5.4, SHADE, False)
    block(m, (-12, -2, 8, 16), 5.4, TOP)
    entry = m.wall((-12, 1.6), (8, 1.6))
    entry.panel(9.5, .15, 12, 4.2, warm("c1a071"), .06)
    if m.detail:
        for i in range(7):
            entry.panel(3.5+i*2, .15, .16, 4.2, FRAME, .1)
    for x in (-10.8, -4.6, 1.6, 7):
        m.column(x, -1.1, 0, .62, 5.4, LIGHT, 12 if m.detail else 6, cap=False)
    front = m.wall((-12, -2), (8, -2))
    side = m.wall((-12, 1), (-12, -2))
    rear = m.wall((8, 16), (-12, 16))
    for k in range(5):
        for i, s in enumerate((3.4, 9.2, 15)):
            pane = warm("b69c70") if lit(i+3, k, 5) else DARK
            opening(m, front, s, level(k)+1.15, 5, 2.0, pane, 4)
            opening(m, rear, s+1.6, level(k)+1.05, 4.2, 1.6, warm("9fb4c0") if lit(i, k, 8) else BLUE)
        if k == 0:
            for s in (5, 10.8, 16.6):
                opening(m, rear, s, 1, 4.2, 2.8, DARK, 3)
        side.panel(1.3, level(k)+1.15, 1.7, 2.0, DARK, .06)
        if m.detail:
            front.box(10, level(k)+.95, 19, .3, .16, LIGHT, .12)
    m.column(-12, -2, 5.4, .5, TOP-5.4, LIGHT, 10 if m.detail else 6, cap=False)
    for s in (6.3, 12.1, 17.9):
        front.box(s, 5.4, .55, .5, TOP-5.4, LIGHT, .12)


def crown(m):
    """One broken clad strip ties the galleries to the south end."""
    for i, box in enumerate(((-11.6, -1.6, 14, 14.5), (14, -.2, 31, 8.6))):
        w, s, e, n = box
        block(m, box, TOP, CROWN-i*.5, CLAD)
        front, back = m.wall((w, s), (e, s)), m.wall((e, n), (w, n))
        for face in (front, back):
            count = round(face.length/3.4)
            for j in range(count):
                x = face.length*(j+.5)/count
                on = lit(j+2, i+6, 1)
                face.panel(x, TOP+.35, face.length/count-.2, 1.35, warm("b7c4c4") if on else BLUE, .06)
            if m.detail:
                for j in range(1, round(face.length/1.7)):
                    face.panel(j*1.7, TOP+1.9, .06, 1.7, SHADE, .03)
        end = m.wall((w, n), (w, s)) if i == 0 else m.wall((e, s), (e, n))
        end.panel(end.length/2, TOP+.35, end.length-1, 1.35, BLUE, .06)
    # Rooftop plant. Layout estimated.
    for x, y, a, b, h in ((-5, 9, 4.2, 3, 1.5), (3, 10, 3, 3, 1.1)):
        m.box(x, y, CROWN, a, b, h, "b9b4a7", bottom=False)
    for x in (20, 23.4, 26.8):
        m.column(x, 5.2, CROWN-.5, 1.05, 1.5, "ddd9cc", 12 if m.detail else 6)


def terraces(m):
    """Planted roofs climb five floors behind the street face."""
    block(m, (8, -3, 31, 9), 0, TOP)
    spine = m.wall((8, -3), (31, -3))
    rear = m.wall((31, 9), (8, 9))
    for i in range(4):
        opening(m, rear, 3+i*5.7, 1, 4, 2.8, DARK, 3)
    for k in range(5):
        for i in range(4):
            opening(m, rear, 3+i*5.7, level(k)+1.05, 4, 1.6, warm("9fb4c0") if lit(i+2, k, 6) else BLUE)
        # Galleries continue above each terrace.
        for i in range(max(0, min(4, k))):
            opening(m, spine, 2.6+i*5, level(k)+1.15, 3.8, 1.9, warm("b69c70") if lit(i, k, 2) else DARK, 3)
    for i in range(5):
        w, z = 6+i*5, level(i)+.2
        n = -3 if i else -2
        block(m, (w, -20, w+5, n), 0, z)
        parapet(m, (w, -20, w+5, n), z, "ws")
        railing(m, (w+.14, -19.86), (w+5, -19.86), z+.75)
        railing(m, (w+.14, -19.86), (w+.14, n), z+.75)
        street = m.wall((w, -20), (w+5, -20))
        for k in range(-1, i):
            z0 = level(k)+1.05
            opening(m, street, 2.5, z0, 3.3, 1.6, warm("9fb4c0") if lit(i, k+1, 4) else BLUE)
        riser = m.wall((w, n), (w, -20))
        if i:
            for s in (4.5, 7):
                opening(m, riser, s, z-FLOOR+1.2, 1.0, 1.3, DARK, 1)
            # Angular shadow-line frame repeated on every riser.
            for s, y, a, b in ((12, 2.7, 5, .28), (9.64, 1.6, .28, 1.2), (14.36, 1.6, .28, 1.2)):
                riser.panel(s, z-FLOOR+y, a, b, "85847d", .06)
        shrub(m, w+2.2, -17.6, z, 1.25+.15*(i % 2))
        shrub(m, w+2.6, -10.5+(i % 3), z, 1.0+.2*(i % 3))
        if m.detail:
            shrub(m, w+1.3, -14.2, z, .7)
            shrub(m, w+3.6, -6.5, z, .8)
    # Picture window beside the entrance.
    front = m.wall((6, -2), (6, -20))
    front.box(3.6, 3.2+.35, 5, .5, 4.2, LIGHT, .1)
    front.panel(3.6, 3.95, 4.3, 3.4, DARK, .4)
    for s, z, a, b in ((12, 5.3, 5.4, .3), (9.45, 3.9, .3, 1.4), (14.55, 3.9, .3, 1.4)):
        front.panel(s, z, a, b, "85847d", .06)


def south(m):
    top = TOP+3.1
    block(m, (31, -20, 46, 9), 0, top)
    block(m, (33, -14, 42, -4), top, CROWN+.4, CREAM)
    parapet(m, (31, -20, 46, 9), top)
    faces = (m.wall((31, -20), (46, -20)), m.wall((46, -20), (46, 9)), m.wall((46, 9), (31, 9)))
    for j, face in enumerate(faces):
        bays = max(3, round(face.length/4.8))
        wide = face.length/bays
        for k in range(-1, 6):
            for i in range(bays):
                pane = warm("9fb4c0") if lit(i+j*2, k+1, j+1) else BLUE
                # The street bays read as ribbons. Gaps keep rooms separate.
                opening(m, face, (i+.5)*wide, level(k)+1.05, wide-(.35 if j == 0 else 1.2), 1.65, pane, 3)
        if j:
            for i in range(bays):
                opening(m, face, (i+.5)*wide, .9, wide-1.6, 1.9, DARK, 3)
    riser = m.wall((31, -3), (31, -20))
    for s, z, a, b in ((11, level(5)+1.2, 5, .28), (8.64, level(5)+.1, .28, 1.2), (13.36, level(5)+.1, .28, 1.2)):
        riser.panel(s, z, a, b, "85847d", .06)


def canopy(m):
    """Bowed entrance roof on slim posts, with steel ribs past its edge."""
    n = 10 if m.detail else 6
    curve = [(-12+18*i/n, -7-6.2*(1-(2*i/n-1)**2)**.5) for i in range(n+1)]
    ring = [(-12, -2.1), *curve, (6, -2.1)]
    m.prism(ring, 5.75, 6.5, metal("b7a27c"), "dccba4", bottom=True)
    for x, y in ((-8.4, -10), (2.6, -10), (-3, -11.8)):
        m.column(x, y, 0, .24, 5.75, LIGHT, 8 if m.detail else 5, cap=False)
    ribs = 11 if m.detail else 5
    for i in range(ribs):
        x = -13+20*i/(ribs-1)
        x2 = -3+(x+3)*1.18
        y = -7-6.2*max(0, 1-((x+3)/10.5)**2)**.5
        if x2 < 5.6:
            m.beam((x, y+1.4, 6.6), (x2, y-2.2, 6.75), .11, STEEL, 4)
    m.light(-3, -7, 5, 11, "ffd9a0")


def grounds(m):
    # Original paving layout. Public street and sidewalk stay on the live map.
    m.box(-3, -20.9, 0, 6.5, 17.8, .12, "b98370", bottom=False)
    court = [(-33, -28), (-6.25, -28), (-6.25, -2), (-45, -2), (-45, -8.5)]
    m.prism(court, 0, .09, TILE)
    m.prism([(.25, -28), (5.8, -28), (5.8, -2), (.25, -2)], 0, .09, TILE)
    m.prism([(-20+8*x, -15+5.5*y) for x, y in circle(0, 0, 1, 18 if m.detail else 10)], .05, .14, "6f9c4d")
    # Low front wall leaves the gate open.
    for a, b in ((-32, -6.8), (.8, 5.2), (5.2, 47)):
        m.box((a+b)/2, -29, 0, b-a, .35, 1.7, "e0bd85", top=LIGHT, bottom=False)
        if m.detail:
            for i in range(int((b-a)/4)+1):
                m.box(a+.3+i*(b-a-.6)/max(1, int((b-a)/4)), -29, 1.7, .5, .5, .35, LIGHT, bottom=False)
    # Round gatehouse and a blank striped awning.
    sides = 16 if m.detail else 8
    m.column(3.4, -25.4, 0, 1.7, 2.8, LIGHT, sides, cap=False)
    m.column(3.4, -25.4, 1.1, 1.74, 1.1, DARK, sides, cap=False)
    m.column(3.4, -25.4, 2.8, 2.7, .5, LIGHT, sides)
    m.column(3.4, -25.4, 3.3, 1.1, .35, CREAM, sides)
    stripes = 8 if m.detail else 4
    for i in range(stripes):
        a, b = 7+6*i/stripes, 7+6*(i+1)/stripes
        m.quad((a, -27.4, 2.3), (b, -27.4, 2.3), (b, -25.2, 3), (a, -25.2, 3), "3f78ba" if i % 2 else "f4f3ea")
    for i in range(6):
        m.tree(10+i*6.6, -25, 0, 8.4+(i % 3)*.7, "palm")
    for x, y, h in ((-29, -23, 7), (-36, -10, 6.2), (-13, -25.5, 6.5)):
        m.tree(x, y, 0, h)


def build(m):
    classrooms(m)
    galleries(m)
    crown(m)
    terraces(m)
    south(m)
    canopy(m)
    grounds(m)
