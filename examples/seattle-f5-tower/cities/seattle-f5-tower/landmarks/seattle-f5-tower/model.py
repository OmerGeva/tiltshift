"""F5 Tower, Fifth Avenue and Columbia Street, Seattle.

+X faces Fifth Avenue and -Y faces Columbia Street. Zero is the Fifth Avenue
grade. Four faces fold along the exposed braces, which meet at the west and
east corners low down and at the north and south corners higher up.
"""
from art import ashlar, clear_glass, curtain, glass, leaf, metal, warm

PLACE = dict(name="F5 Tower", at=[-122.33106863, 47.60520315], angle=32,
             group="attraction", view=[0, 0, 98, 17.25, 60, 108], detail=65,
             replace=[[(-17, -18.7), (21, -18.7), (21, 16), (-17, 16)]],
             lot=dict(ground=[-17.6, -19.4, 23.5, 16.6], surface="plaza"))

SKIN = curtain("7db0cd")
BAND = glass("a6cddb")
BRACE = metal("dfe5e8")
STEEL = metal("b9c0c4")
SCREEN = metal("e6eaec")
STONE = ashlar("d8c8aa")
DECK = "d9dcda"
PLANT = metal("a3abae")
DARK = glass("35454e")

FLOOR = 4.07            # the storey of the shared glass material
SOFFIT, DECK_Z = 21, 181

# Corners: west, south, east, north. Counterclockwise from above.
BASE = [(-19.6, 17.5, SOFFIT), (-19.6, -18.7, SOFFIT), (21.65, -18.7, SOFFIT), (21.7, 17.5, SOFFIT)]
NODE = [(-21.1, 20.1, 60), (-20.5, -19.9, 100.5), (20.5, -19.3, 60), (21.1, 20.3, 100.5)]
TOP = [(-20.2, 19.2, 201), (-20.2, -19.2, 184), (20.4, -19.2, 184.5), (20.3, 19.2, 184)]


def lerp(a, b, t):
    return tuple(p+(q-p)*t for p, q in zip(a, b))


def cross(a, b):
    return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])


def facets():
    """Triangles and brace lines of the four folded faces."""
    skin, braces = [], []
    for i in range(4):
        j = (i+1) % 4
        low, high = (i, j) if i % 2 == 0 else (j, i)
        foot = lerp(BASE[low], BASE[high], .62)
        k, n = NODE[low], NODE[high]
        parts = [(BASE[low], foot, k), (foot, BASE[high], k), (BASE[high], n, k),
                 (k, n, TOP[low]), (n, TOP[high], TOP[low])]
        skin += parts if low == i else [(a, c, b) for a, b, c in parts]
        braces += [(TOP[low], n), (n, k), (k, lerp(k, foot, 60/39))]
    return skin, braces


def slab(face, low, high):
    """The part of a facet between two heights."""
    for z, sign in ((low, 1), (high, -1)):
        out = []
        for a, b in zip(face, face[1:]+face[:1]):
            da, db = sign*(a[2]-z), sign*(b[2]-z)
            if da >= 0:
                out.append(a)
            if da*db < 0:
                out.append(lerp(a, b, da/(da-db)))
        face = out
    return face


def rooms(m, face, side):
    """A fixed scatter of occupied rooms, the same at both distances."""
    a, b, c = face
    n = cross([q-p for p, q in zip(a, b)], [q-p for p, q in zip(a, c)])
    size = sum(v*v for v in n)**.5
    n = [v/size for v in n]
    flat = (n[0]*n[0]+n[1]*n[1])**.5
    d = (-n[1]/flat, n[0]/flat)             # along the wall, left to right
    reach = sum(p*q for p, q in zip(a, n))

    def point(s, z):
        out = (reach-n[2]*z)/flat
        return (d[0]*s+n[0]/flat*out, d[1]*s+n[1]/flat*out, z)

    def within(p):
        return all(sum(u*v for u, v in zip(cross([w-q for q, w in zip(i, j)],
                   [w-q for q, w in zip(i, p)]), n)) > 0 for i, j in ((a, b), (b, c), (c, a)))

    for f in range(5, 44):
        for bay in range(-7, 8):
            pick = (f*37+bay*bay*13+bay*29+side*41+f*bay*7) % 97
            if pick >= (13 if f < 15 else 5):
                continue
            s, z = bay*2.6, f*FLOOR+.62
            quad = [point(s-1, z), point(s+1, z), point(s+1, z+2.8), point(s-1, z+2.8)]
            if all(within(p) for p in quad):
                m.quad(*[tuple(p+.09*q for p, q in zip(v, n)) for v in quad],
                       warm("9dbdc6" if pick % 2 else "8bb2c6"))


def tower(m):
    skin, braces = facets()
    for i, face in enumerate(skin):
        m.tri(*face, SKIN)
        rooms(m, face, i//5)
        # One offset for a whole face, so bands stay joined across a fold.
        lift = [(-.08, 0, 0), (0, -.08, 0), (.08, 0, 0), (0, .08, 0)][i//5]
        for f in range(6, 46):
            ring = [tuple(p+q for p, q in zip(v, lift))
                    for v in slab(list(face), f*FLOOR-.47, f*FLOOR+.47)]
            for b, c in zip(ring[1:], ring[2:]):
                m.tri(ring[0], b, c, BAND)
    for a, b in braces:
        m.beam(a, b, .72, BRACE, 4)
    for x, y, z in NODE:
        m.box(x, y, z-.8, 1.5, 1.5, 1.6, BRACE)
    # Belt around the overhang, and its underside.
    ring = [p[:2] for p in BASE]
    m.sides(ring, SOFFIT-1.7, ring, SOFFIT, STEEL)
    m.quad(*[(*p, SOFFIT-1.7) for p in ring[::-1]], "8b8478")


def crown(m):
    """An open louvred lid folded from the high west corner to the east."""
    w, s, e, n = TOP
    inner = [lerp(p, (0, 0, p[2]), .012) for p in TOP]
    m.quad(*[(*p[:2], DECK_Z) for p in inner], DECK)
    for a, b in zip(inner, inner[1:]+inner[:1]):
        m.quad((*b[:2], DECK_Z), (*a[:2], DECK_Z), a, b, "c3ccd0")
        m.beam(a, b, .33, SCREEN, 4)
    middle = lerp(w, e, .5)
    count = 27 if m.detail else 15
    for tip in (n, s):
        ridge = lerp(middle, tip, .15)
        for a in (w, e):
            m.beam(a, ridge, .3, SCREEN, 4)
        for i in range(count):
            t = .09+.89*(i+.5)/count
            a, b = lerp(w, tip, t), lerp(e, tip, t)
            half = .17 if m.detail else .3
            step = lerp((0, 0, 0), tuple(q-p for p, q in zip(middle, tip)), half/19.5)
            quad = [tuple(p-q for p, q in zip(a, step)), tuple(p-q for p, q in zip(b, step)),
                    tuple(p+q for p, q in zip(b, step)), tuple(p+q for p, q in zip(a, step))]
            m.quad(*(quad if tip is n else quad[::-1]), SCREEN)
        if m.detail:
            for t in (.2, .4, .6, .8):
                a = lerp(w, e, t)
                m.beam(lerp(a, tip, .12), lerp(lerp(w, tip, .5), lerp(e, tip, .5), t), .13, SCREEN, 4)
                m.beam(lerp(lerp(w, tip, .5), lerp(e, tip, .5), t), lerp(tip, a, .06), .13, SCREEN, 4)
    # Solid panel at the south tip, then plant seen between the louvres.
    m.tri(lerp(w, s, .74), s, lerp(e, s, .74), "e9ecec")
    m.box(-7, 9.5, DECK_Z, 14, 9, 6.2, PLANT, top="8f999d")
    m.box(-2, -1, DECK_Z, 15, 6.5, 6.4, PLANT, top="c9cecc")
    m.box(8.5, 4, DECK_Z, 6, 9, 3.4, PLANT)
    if m.detail:
        for x in (-10.5, -3.5):
            m.column(x, 9.5, DECK_Z+6.2, 2.5, .7, "747e82", 12, cap="4c5559")
        m.box(-3, -10.5, DECK_Z, 13, 3, 2.1, "b7bdbc")
        m.box(10.5, -7, DECK_Z, 4, 6, 2.2, PLANT)
        # Window-cleaning crane parked along the open ridge.
        m.box(-9, 2.6, DECK_Z, 2.4, 2.4, 8.4, "c9ced0")
        m.beam((-14, 6.4, DECK_Z+9), (1, -.4, DECK_Z+9), .5, "aeb6b9", 4)
        for i in range(5):
            m.beam((4+2.6*i, 2.4, DECK_Z), (4+2.6*i, 2.4, DECK_Z+2.6), .45, "d5dad9", 8)
        m.beam((3.4, 2.4, DECK_Z+2.6), (15, 2.4, DECK_Z+2.6), .55, "c3cacb", 8)


def fins(m, a, b, z, h, n):
    """Green glass between vertical blades."""
    wall = m.wall(a, b)
    wall.panel(wall.length/2, z, wall.length, h, curtain("5f8f8a"), 0)
    for i in range(n+1 if m.detail else 0):
        wall.box(wall.length*i/n, z, .16, .6, h, metal("7fa39c"), .3)


def podium(m):
    top = SOFFIT-1.7
    # Stone blocks and glazed lobby, set well back under the tower.
    m.box(1.5, -3.5, 0, 29, 23, top, STONE, top=False, bottom=False)
    m.box(1.5, 10, 0, 26, 4, 14.4, DARK, top="6d777a", bottom=False)
    fins(m, (16.05, -15), (16.05, -7.2), 4.6, top-4.6, 6)
    fins(m, (-6, -15.05), (16, -15.05), 4.6, top-4.6, 14)
    for a, b, n in [((16.06, -15), (16.06, -7.2), 2), ((-6, -15.06), (16, -15.06), 5)]:
        wall = m.wall(a, b)
        wall.panel(wall.length/2, .1, wall.length, 4.3, DARK)
        for i in range(n):
            if i % 2 == 0:
                wall.panel(wall.length*(i+.5)/n, .3, wall.length/n*.8, 3.3, warm("a8845a"), .1)
    fifth = m.wall((16, -15), (16, 8))
    fifth.panel(13.4, .3, 9, 3.4, DARK, .06)
    fifth.panel(20.6, .3, 2.6, 3.2, warm("a8845a"), .08)
    # Lobby hall beside the old church.
    hall = m.wall((14.5, 8), (14.5, 12))
    hall.panel(2, .2, 3.6, 13.6, warm("9c6a45"), .06)
    church = m.wall((14.5, 12), (-11.5, 12))
    for i in range(6):
        if i in (1, 2, 4):
            church.panel(26*(i+.5)/6, .4, 3.7, 4.2, warm("a8845a"), .08)
    if m.detail:
        for i in range(14):
            church.box(2*i, 0, .14, .24, 14.4, STEEL, .08)
        for z in (4.8, 9.6):
            church.box(13, z, 26, .2, .16, STEEL, .08)
        for i in range(7):
            fifth.box(8.9+1.5*i, .3, .1, .16, 3.4, STEEL, .1)
        for x in (-14, -10):
            m.box(x, -19, 0, 2.4, .6, .8, "c9c2b4", top=leaf("7c9a5b"))
    # Steel legs. The north pair lean outward over the church court.
    for y in (-17.4, -8.7, 0, 8.7, 16):
        m.box(20.75, y, 0, 1.3, 1.5, top, STEEL, top=False, bottom=False)
    for x in (-17.6, -9.3, -.5, 8.3):
        m.box(x, -17.75, 0, 1.4, 1.2, top, STEEL, top=False, bottom=False)
    for y in (-8.7, 0, 8.7):
        m.beam((-16, y, 0), (-18.6, y, top), .75, STEEL, 4)
    for x in (-13, -3.5, 6):
        m.beam((x, 13.6, 0), (x-3.4, 16.4, top), .7, STEEL, 4)
        if m.detail:
            m.beam((x, 13.6, 0), (x+3.4, 16.4, top), .7, STEEL, 4)
    # Glass canopy along Fifth Avenue.
    m.box(21.35, 0, 4.15, 4, 33, .12, clear_glass("c4d6da"))
    m.box(23.3, 0, 4.1, .14, 33, .24, STEEL)
    if m.detail:
        for i in range(17):
            m.box(21.35, -16+2*i, 4.3, 4, .1, .3, STEEL)
    # Planted edge above Columbia Street.
    m.box(0, -19, 0, 20, .6, 1.3, leaf("66834e"), top=leaf("7c9a5b"), bottom=False)
    for y in (-12, -4, 4, 12):
        m.light(18.4, y, 2.4, 6.5, "ffc685")
    for x in (-10, 2, 12):
        m.light(x, -16.4, 3, 6, "ffc685")
    m.light(17.5, 10, 9, 9, "ffb46c")


def build(m):
    podium(m)
    tower(m)
    crown(m)
