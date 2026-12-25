"""The Grand by Gehry, the residential tower of The Grand LA.

Outlines are in survey metres: U runs north-east along Olive Street and V
north-west along Second Street. `at` moves them to the model origin.
"""
from math import hypot
from art import glass, leaf, metal, pavers, warm, water


def at(points):
    return [(round(u+35, 2), round(v+10, 2)) for u, v in points]


# name, outline, bottom, parapet, edges in curtain wall, blank edges
TOWER = [
    ("base", at([(-56.9, -44.1), (-45.6, -44.1), (-45.6, -45.7), (-21.5, -45.7), (-21.5, -44.4),
                 (-7.6, -44.9), (-2.9, -26), (-2.9, -21.5), (-7, -21.5), (-7, -18), (-26.5, -18.5),
                 (-26.5, -10), (-35, -10), (-37, 13.5), (-38.6, 24.6), (-55.4, 24.6), (-55.4, -19),
                 (-56.9, -19)]), 0, 29, (0, 17), (1, 3, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16)),
    ("west 4", at([(-55.7, -20), (-36, -20), (-35.5, 0), (-36.2, 14.6), (-38.9, 15), (-38.9, 24.8),
                   (-56, 24.8), (-56, 13.2), (-57.1, 13)]), 28, 54.7, (5,), (0, 3, 7)),
    ("east 4", at([(-44, -43.95), (-24, -43.6), (-11, -44.7), (-4.2, -45.7), (.5, -25.5), (-6, -24),
                   (-30, -19.5)]), 12.6, 54.7, (), (6,)),
    ("corner", at([(-56.7, -43.8), (-46, -43.8), (-46, -28), (-56.7, -28)]), 28, 73.8, (0, 3), (1, 2)),
    ("west 3", at([(-54.5, -21), (-35, -21), (-34.6, -9.5), (-37, 7), (-39.5, 7.3), (-40.5, 19.2),
                   (-55.7, 16.5)]), 28, 73.8, (), (0, 3)),
    ("east 3", at([(-32, -39.6), (-19.5, -42.4), (-10.6, -44.4), (-6, -25.5), (-14, -23.5),
                   (-32, -19.3)]), 28, 73.8, (), (5,)),
    ("west 2", at([(-52.3, -21), (-35.1, -21), (-35.2, -9), (-36.5, 1.3), (-54, -3)]), 28, 97, (), (0,)),
    ("east 2", at([(-37, -38.5), (-19.8, -42.2), (-14.5, -22.8), (-23.5, -18.6), (-33, -18)]), 28, 97, (), (4,)),
    # The chamfer at Second and Olive is one uninterrupted sheet of glass.
    ("prow", at([(-51.8, -44.2), (-48.9, -42.15), (-46, -42.15), (-46, -31), (-55.1, -31), (-55.1, -36.6),
                 (-56.9, -37.5)]), 72, 151, (6,), (0, 2, 3, 5)),
    ("south", at([(-50, -42), (-36.3, -42), (-36.3, -39.2), (-23, -39.2), (-23, -20.5), (-54.8, -20.5),
                  (-54.8, -35), (-50, -35)]), 28, 149, (), (1, 6, 7)),
    ("north", at([(-51.8, -25), (-40, -25), (-40, -7.8), (-51.8, -7.8)]), 28, 148.2, (), (0,)),
    ("court", at([(-44.5, -25), (-26.4, -25), (-26.4, -10.2), (-36.3, -10.2), (-36.3, -7.7),
                  (-44.5, -7.7)]), 28, 151, (), (0, 3)),
]
PODIUM = [
    ("second", at([(-63.2, 21), (-57.2, -19.2), (-55.6, -19.2), (-55.6, 21)]), 0, 30.4),
    ("pool", at([(-37.4, 13.5), (-30, 13.5), (-30, 18.7), (-16.8, 18.7), (-16.2, 38), (-37.4, 38)]), 0, 30.5),
    ("ledge", at([(-37.2, 18), (-13.3, 20.6), (-13.3, 41), (-37.2, 41.8)]), 0, 25),
    ("garden", at([(-58.7, 24), (-37.3, 24), (-37.3, 38.8), (-58.7, 38.8)]), 0, 26.4),
    ("grand", at([(-62.2, 20), (-37.1, 20), (-37.1, 43.5), (-62.2, 43.5)]), 0, 20),
    ("stair", at([(-36, -11), (-26, -11), (-27, -5), (-20, 16.5), (-37, 14.5)]), 0, 22),
    ("terrace", at([(-27, -19), (-6.2, -18.7), (-6.2, -12.2), (-26.3, -9.8)]), 0, 23.6),
]
# The four tallest blocks share one sunken roof. The last figure is the
# parapet height along the edge that starts at each corner.
MAIN_DECK = 144.6
ROOFLINE = list(zip(at([(-51.8, -44.2), (-48.9, -42.15), (-36.3, -42), (-36.3, -39.2), (-23, -39.2), (-23, -20.5),
                        (-26.4, -20.5), (-26.4, -10.2), (-36.3, -10.2), (-36.3, -7.7), (-44.5, -7.8),
                        (-51.8, -7.8), (-51.8, -20.5), (-54.8, -20.5), (-55.1, -36.6), (-56.9, -37.5)]),
                    (151, 149, 149, 149, 149, 149, 151, 151, 151, 151, 148.2, 148.2, 149, 149, 151, 151)))
SITE = at([(-57.2, -44.4), (-45.8, -46), (-4, -46), (.8, -25.4), (-2.6, -21.3), (-5.9, -12), (-25.9, -9.5),
           (-26.6, -5), (-19.7, 17), (-13, 20.4), (-13, 41.2), (-37, 43.8), (-62.5, 43.8), (-63.5, 21)])
LOT = at([(-58.6, -45.8), (-46.2, -47.4), (-3, -47.4), (2.3, -25), (-1.3, -20.6), (-4.7, -10.9), (-24.7, -8.3),
          (-25, -5.2), (-18.6, 15.7), (-11.6, 19.2), (-11.6, 42.5), (-36.9, 45.2), (-63.9, 45.2), (-64.9, 21)])

PLACE = dict(name="The Grand by Gehry", at=[-118.24894340, 34.05439535], angle=52.75,
             group="attraction", view=[-8, -14, 74, 17.5, 60, -28], detail=60, replace=[SITE],
             lot=dict(ground=LOT, surface="plaza"))

FLOOR = 3.22
LEVELS = [14.1+i*3.7 for i in range(4)]+[28.9+i*FLOOR for i in range(37)]
STONE = "e2d6c2"
COPING = "eee5d4"
TAN = "d5bf9d"
DECK = pavers("b6ada0")
ROOF = "b9b6ae"
GLASS = glass("50667a")
SASH = glass("7891a3")
SKY = glass("7895a6")
BAR = metal("c3cbd0")
DARK = metal("4a4f54")
SHADE = "8f8778"
LAMP = warm("a59a86")
GREEN = leaf("64794a")


def inside(ring, x, y):
    hit = False
    for (a, b), (c, d) in zip(ring, ring[1:]+ring[:1]):
        if (b > y) != (d > y) and x < (c-a)*(y-b)/(d-b)+a:
            hit = not hit
    return hit


def inset(ring, r):
    """A parallel outline, r metres to the left of every edge."""
    out = []
    for i, (x, y) in enumerate(ring):
        (a, b), (c, d) = ring[i-1], ring[(i+1) % len(ring)]
        p, q = hypot(x-a, y-b), hypot(c-x, d-y)
        n, o = (-(y-b)/p, (x-a)/p), (-(d-y)/q, (c-x)/q)
        k = r/(1+n[0]*o[0]+n[1]*o[1])
        out.append((x+(n[0]+o[0])*k, y+(n[1]+o[1])*k))
    return out


def block(m, ring, z, top, tint, deck, rise=1.0, soffit=False):
    """Walls, a coping and a sunken terrace. One outline for both levels."""
    m.prism(ring, z, top, tint, cap=False, bottom=soffit)
    inner = inset(ring, .4)
    m.cap(ring, top, COPING, holes=[inner[::-1]])
    m.cap(inner, top-rise, deck)
    if m.detail:
        m.sides(inner[::-1], top-rise, inner[::-1], top, tint)


SOLIDS = [(n, r, z, t) for n, r, z, t, *_ in TOWER+PODIUM]


def exposed(name, face, s, half, z, h):
    for u in (s-half, s+half):
        x, y = face.xy(u, .35)
        for n, ring, low, top in SOLIDS:
            if n != name and z+h > low and z < top and inside(ring, x, y):
                return False
    return True


def occupied(key, bay, floor):
    """About one room in ten, scattered, and identical at both levels."""
    v = (key*7919+bay*104729+floor*1299709+bay*floor*31+(bay*bay+floor)*613) & 0xffffff
    v = (v*2654435761 >> 7) & 0xffff
    return v % 100 < 10


def runs(values):
    out = []
    for v in values:
        if out and v == out[-1][1]+1:
            out[-1][1] = v
        else:
            out.append([v, v])
    return out


def punched(m, name, key, face, floors):
    """Stacks of windows. Precast floor bands cross continuous dark strips."""
    count = max(1, round((face.length-.7)/3.3))
    step = face.length/count
    wide = min(2.35, step-.8)
    open_at = {(i, k) for i in range(count) for k in floors
               if exposed(name, face, (i+.5)*step, wide/2, LEVELS[k]+.5, 2.2)}
    for i in range(count):
        s = (i+.5)*step
        for a, b in runs([k for k in floors if (i, k) in open_at]):
            face.panel(s, LEVELS[a]+.55, wide, LEVELS[b]-LEVELS[a]+2.1, GLASS, .07)
        for k in floors:
            if (i, k) not in open_at:
                continue
            side = -1 if (i+k//3) % 2 else 1
            if occupied(key, i, k):
                face.panel(s-side*wide*.2, LEVELS[k]+.6, wide*.56, 2, LAMP, .13)
            if m.detail:
                face.panel(s+side*wide*.29, LEVELS[k]+.6, wide*.36, 2, SASH, .13)
    for k in floors:
        if k+1 not in floors:
            continue
        for a, b in runs([i for i in range(count) if (i, k) in open_at and (i, k+1) in open_at]):
            z = LEVELS[k]+2.65
            face.panel((a+b+1)*step/2, z, (b-a)*step+wide+.1, LEVELS[k+1]+.55-z, STONE, .17)


def curtain_wall(m, name, key, face, z, top):
    s = face.length/2
    face.panel(s, z, face.length-.3, top-z, SKY, .07)
    lines = [v for v in LEVELS+[5.6, 9.9] if z+.4 < v < top-.4]
    for v in lines:
        face.panel(s, v-.2, face.length-.3, .42, BAR, .15)
    count = max(2, round(face.length/1.9))
    step = (face.length-.3)/count
    for k, v in enumerate(LEVELS):
        if z <= v < top-2.5:
            for i in range(count):
                if occupied(key+3, i, k) and exposed(name, face, (i+.5)*step+.15, .5, v+.4, 2):
                    face.panel((i+.5)*step+.15, v+.35, step-.2, 2.3, LAMP, .12)
    if m.detail:
        for i in range(count+1):
            face.panel(.15+i*step, z, .11, top-z, BAR, .2)


def tower(m):
    for key, (name, ring, z, top, sheet, blank) in enumerate(TOWER):
        if top > 100:
            m.prism(ring, z, MAIN_DECK, STONE, cap=False, bottom=name == "prow")
        else:
            block(m, ring, z, top, STONE, DECK, soffit=name == "east 4")
        floors = [k for k, v in enumerate(LEVELS) if v >= z-.1 and v+2.8 < min(top, MAIN_DECK+.5)]
        for j, face in enumerate(m.walls(ring)):
            if j in sheet:
                curtain_wall(m, name, key*20+j, face, max(z, .5), top-1)
            elif j not in blank and face.length > 2.6:
                punched(m, name, key*20+j, face, floors)


def street(m):
    base = m.walls(TOWER[0][1])
    # Recessed shops below the lifted Olive Street wing.
    for j, bays in ((2, 6), (4, 4), (5, 5), (3, 0)):
        face = base[j]
        for i in range(bays):
            step = face.length/bays
            face.panel((i+.5)*step, .5, step-.7, 4.7, LAMP if (i+j) % 3 == 0 else GLASS, .08)
            if m.detail:
                face.panel((i+.5)*step, 3.9, step-.7, .14, DARK, .14)
                face.panel((i+.5)*step, .5, .1, 4.7, DARK, .14)
        if bays:
            face.box(face.length/2, 5.7, face.length-.6, 1.4, .3, DARK, .6)
    for face, s in ((base[0], 5.6), (base[17], 20)):
        face.box(s, 5.3, 9, 2.6, .35, DARK, 1.1)
        m.light(*face.xy(s, 2), 3.2, 7, "ffcf94")


def podium(m):
    for name, ring, z, top in PODIUM:
        block(m, ring, z, top, TAN if name != "stair" else STONE, DECK)
    faces = {name: m.walls(ring) for name, ring, *_ in PODIUM}
    # Shop fronts, then the broad openings of the galleries above.
    for name, j, bays in (("grand", 2, 5), ("ledge", 2, 5), ("ledge", 1, 4), ("grand", 3, 4), ("second", 0, 7),
                          ("terrace", 1, 1), ("stair", 2, 4)):
        face = faces[name][j]
        step = face.length/bays
        for i in range(bays):
            s = (i+.5)*step
            face.panel(s, .5, step-1.1, 4.8, LAMP if (i*3+j) % 4 == 0 else GLASS, .08)
            if (i+j) % 3 != 1:
                face.panel(s, 12.6, step-1.5, 3.8, GLASS, .08)
            if m.detail:
                for t in (-.17, .17):
                    face.panel(s+t*(step-1.1), .5, .1, 4.8, DARK, .14)
        face.box(face.length/2, 5.8, face.length-1, 1.1, .28, DARK, .45)
    for name, j, bays, z, h in (("pool", 4, 5, 26, 3), ("garden", 2, 6, 21.2, 3.6), ("second", 0, 9, 22.5, 3.6)):
        face = faces[name][j]
        for i in range(bays):
            face.panel((i+.5)*face.length/bays, z, face.length/bays-.8, h, LAMP if i % 5 == 2 else GLASS, .08)
    # Residents' pool and planted decks, in survey axes.
    x, y = at([(-26.8, 29.75)])[0]
    m.box(x, y, 29.55, 12.2, 6.5, .1, "e8ddc8", bottom=False)
    m.box(x, y, 29.65, 10.6, 4.9, .07, water("4db4c6"), bottom=False)
    m.light(x, y, 30.3, 8, "8fdde6")
    for u, v, z, w, d in ((-49.6, 42.7, 19, 22, 1), (-61.3, 32, 19, 1, 21), (-25.6, 40, 24, 21, 1.1),
                          (-14.4, 30.5, 24, 1.1, 18), (-48, 37.7, 25.4, 19, 1.1), (-34.9, 20.5, 29.5, 2.3, 9),
                          (-17.7, 23, 29.5, 1.4, 7), (-16, -13.1, 22.6, 14, 1)):
        px, py = at([(u, v)])[0]
        m.box(px, py, z, w, d, 1.45, GREEN, bottom=False)
    for u, v, z, h in ((-34.5, 36, 29.5, 5), (-18.2, 35.8, 29.5, 5), (-34, 17, 29.5, 5.6), (-18.6, 25, 29.5, 4.6),
                       (-48, 34, 25.4, 7), (-53, 29.5, 25.4, 6.4), (-43, 28, 25.4, 6), (-60, 41, 19, 5.5),
                       (-53, 41.4, 19, 5), (-42, 41.4, 19, 5)):
        m.tree(*at([(u, v)])[0], z, h)
    if m.detail:
        for i in range(8):
            px, py = at([(-31.6+i*1.4, 34.6)])[0]
            m.box(px, py, 29.55, .65, 1.8, .38, "f1efe8", bottom=False)
        for u in (-29, -24.6):
            px, py = at([(u, 35.3)])[0]
            m.column(px, py, 29.55, .07, 2.6, DARK, 5, cap=False)
            m.column(px, py, 32.1, 1.7, .5, "3f8a88", 8, upper=.1)
        for name in ("pool", "ledge", "garden", "grand"):
            ring = inset(dict((n, r) for n, r, *_ in PODIUM)[name], .2)
            top = dict((n, t) for n, _, _, t in PODIUM)[name]
            m.edge(ring, top+.55, .045, DARK, 3)


def crown(m):
    def spot(u, v):
        return at([(u, v)])[0]
    outline = [p for p, _ in ROOFLINE]
    m.cap(outline, MAIN_DECK, ROOF)
    for face, (_, top) in zip(m.walls(outline), ROOFLINE):
        face.box(face.length/2, MAIN_DECK, face.length, .45, top-MAIN_DECK, STONE, -.225, COPING)
    # Stone lift and plant house, 155.7 m, then the washing crane above it.
    ring = at([(-44.8, -33.5), (-33.8, -33.5), (-33.8, -17.6), (-44.8, -17.6)])
    m.prism(ring, MAIN_DECK, 155.7, STONE, cap=ROOF)
    for face in m.walls(ring):
        for i in range(3):
            face.panel((i+.5)*face.length/3, 151.6, face.length/3-.9, 2.7, SHADE, .08)
    m.box(*spot(-38.6, -21.4), 155.7, 5, 4.6, 2.9, DARK, bottom=False)
    a, b, c = spot(-41.4, -18.1), spot(-27.7, -31.2), spot(-38.6, -21.4)
    m.column(*c, 158.6, .9, .7, BAR, 8)
    m.beam((*a, 159.75), (*b, 159.75), .65, BAR, 4)
    m.box(*a, 158.6, 2.1, 2.1, 1.4, DARK, .76)
    # Raised plant enclosures behind the parapets, with estimated fans.
    for u, v, w, d, top in ((-51.2, -35, 5.6, 7.6, 151.2), (-41, -38.9, 10, 3.8, 147.9),
                            (-34.2, -15.8, 14.4, 7.2, 149.2), (-49.6, -18.8, 3, 3, 148)):
        x, y = spot(u, v)
        m.box(x, y, MAIN_DECK, w, d, top-MAIN_DECK, "aaaaa5", bottom=False)
        if m.detail:
            for t in (-.27, .27):
                m.column(x+t*(w if w > d else 0), y+t*(0 if w > d else d), top, min(w, d)*.2, .25, DARK, 8)
    if m.detail:
        for name, ring, z, top, *_ in TOWER:
            if 50 < top < 100:
                m.edge(inset(ring, .2), top+.5, .045, BAR, 3)


def build(m):
    tower(m)
    street(m)
    podium(m)
    crown(m)
