"""Spring Condominiums and the attached Fifth Street shops · Austin, Texas."""
from art import (
    ashlar, circle, curtain, glass, metal, pavers, rectangle, turf,
    warm, water,
)
from architecture import mechanical

PODIUM = [(-40.5, -60.8), (-2.9, -60.8), (-2.9, -62), (34.1, -62), (34.1, -55.9),
          (38.3, -55.9), (38.3, -11), (-3, -11), (-3, 2), (-24.5, 2), (-40.5, 2.6)]
SHOPS = [(-32, 5.9), (37.7, 5.9), (37.7, 10.4), (38.8, 10.4), (38.8, 59.9),
         (36.3, 63.3), (-27.4, 63.3), (-30.6, 61.9), (-32, 58.7)]

PLACE = {'name': 'Spring Condominiums',
 'at': [-97.7539754, 30.2693194],
 'angle': -23.85,
 'group': 'building',
 'order': 98,
 'view': [10, -36, 58, 17.75, 58, -42],
 'detail': 67,
 'replace': [[0, 0, 3, 3]],
 'anchor': [21.5, -45, 131]}

RISE = 3.115      # 33 storeys between the terrace and the lower roof
BASE = 15.4
LOW = BASE + 33*RISE
HIGH = LOW + 2*RISE

STONE = "ded3bd"
TRIM = "f0eadb"
CONCRETE = "cfc4ae"
DARK = "3f4b50"


def rect(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def occupied(face, floor, bay):
    return (face*13 + floor*7 + bay*11 + floor*bay*3 + floor//4) % 17 < 4


def punched(m, wall, face, places, floors=33):
    """Individual square windows. The same rooms stay lit at both scales."""
    for i in range(floors):
        z = BASE + i*RISE
        for j, (s, width) in enumerate(places):
            tint = warm("53626a") if occupied(face, i, j) else glass("53727f")
            wall.panel(s, z+.72, width, 1.86, tint, .05)
            if m.detail:
                wall.panel(s, z+.56, width+.24, .16, TRIM, .1)
                if width > 1.8:
                    wall.panel(s+width*.16, z+.72, .08, 1.86, DARK, .08)
        if m.detail:
            wall.panel(wall.length/2, z-.03, wall.length, .07, "b7ac97", .03)


def glazed(m, wall, z, floors, bay=1.5):
    """Green glass with a pale slab edge at each storey and fine mullions."""
    if wall.length < .6:
        return
    for i in range(0, floors+1, 1 if m.detail else 2):
        wall.panel(wall.length/2, z+i*RISE-.2, wall.length, .4, TRIM, .07)
    if m.detail:
        n = max(1, round(wall.length/bay))
        for j in range(n+1):
            wall.panel(.05+(wall.length-.1)*j/n, z, .1, floors*RISE, "d9dfd9", .11)
        for i in range(floors):
            wall.panel(wall.length/2, z+i*RISE+.93, wall.length, .07, "c3d0cb", .09)


def balconies(m, wall, s, width, deep, floors, z=BASE):
    rail = glass("6fa79d")
    for i in range(floors):
        low = z+i*RISE
        if m.detail:
            wall.box(s, low-.18, width, deep, .26, TRIM, deep/2)
            wall.panel(s, low+.12, width-.08, .98, rail, deep-.05)
            wall.panel(s, low+1.1, width, .07, "dbe2dc", deep-.03)
        else:
            wall.panel(s, low-.18, width, 1.1, "9cbbb0", deep-.05)


def corner(m, x, y, sx, sy, floors):
    """Balcony plates filling an open corner of a glass wing."""
    a = 2.5
    cx, cy = x-sx*a/2, y-sy*a/2
    r = rectangle(cx, cy, a, a)
    walls = m.walls(r)
    outer = [walls[1 if sx > 0 else 3], walls[2 if sy > 0 else 0]]
    for i in range(floors):
        z = BASE+i*RISE
        if m.detail:
            m.box(cx, cy, z-.18, a, a, .26, TRIM)
        for w in outer:
            if not m.detail:
                w.panel(a/2, z-.18, a, 1.1, "9cbbb0", -.02)
                continue
            w.panel(a/2, z-.18, a, .26, TRIM, .02)
            w.panel(a/2, z+.1, a, .98, glass("6fa79d"), -.05)


def parapet(m, ring, z, h, tint, thick=.35):
    for w in m.walls(ring):
        x, y = w.xy(w.length/2, -thick/2)
        m.box(x, y, z, w.length, thick, h, tint, w.angle, bottom=False)


def tower(m):
    view = curtain("4f8f91")
    roof = pavers("cbc5b8")
    # Opposite glass wings rise two floors above the concrete quadrants.
    a = [(5.4, -45), (21.5, -45), (21.5, -32.6), (7.9, -32.6), (7.9, -35.1), (5.4, -35.1)]
    b = [(21.5, -57.6), (34.7, -57.6), (34.7, -55.1), (37.2, -55.1), (37.2, -44.6), (21.5, -44.6)]
    for ring, skip in ((a, ()), (b, ())):
        m.prism(ring, 12.4, HIGH, view, roof)
        for w in m.walls(ring):
            glazed(m, w, BASE, 35)
        parapet(m, ring, HIGH, 1.15, glass("83b3ae"))
    corner(m, 5.4, -32.6, -1, 1, 34)
    corner(m, 37.2, -57.6, 1, -1, 34)

    c = rect(6.9, -57.35, 21.5, -45)
    d = rect(21.5, -44.6, 35.4, -32.9)
    for face, ring in enumerate((c, d)):
        m.prism(ring, 12.4, LOW, STONE, roof)
        walls = m.walls(ring)
        # Street face, then the side elevation, mirrored about the core.
        front, side = (walls[0], walls[3]) if face == 0 else (walls[2], walls[1])
        if face == 0:
            punched(m, front, 0, [(1.55, 2.1), (5.15, 2.2), (8.55, 2.2)])
            punched(m, side, 1, [(2.2, 2.2), (5.6, 2.2), (9.4, 2.2)])
        else:
            punched(m, front, 2, [(1.55, 2.1), (5.05, 2.2), (8.45, 2.2)])
            punched(m, side, 3, [(2.2, 2.2), (5.6, 2.2), (9.1, 2.2)])
        # The open bay beside the glass wing holds a stack of balconies.
        s = front.length-2.05
        front.panel(s, BASE, 3.7, LOW-BASE-.8, glass("416a70"), .04)
        balconies(m, front, s, 3.7, 1.35, 33)
        if m.detail:
            balconies(m, front, 1.55, 2.5, .55, 33)
        parapet(m, ring, LOW, 1.05, STONE)

    # Stepped glass penthouses behind the lower terraces.
    for ring in (rect(12.3, -51.4, 21.5, -45), rect(21.5, -44.6, 29.5, -34.6)):
        m.prism(ring, LOW, HIGH-RISE, view, roof)
        for w in m.walls(ring):
            glazed(m, w, LOW, 1)
    # Solid lift and plant enclosure, with the thin mast seen above it.
    core = [(15.7, -48.1), (27.8, -48.1), (27.8, -42.6), (25.8, -42.6),
            (25.8, -40.7), (17.4, -40.7), (17.4, -42.6), (15.7, -42.6)]
    m.prism(core, LOW, 127.7, STONE, "c5bdad")
    m.box(20.2, -45.4, 127.7, 3.2, 2.6, .7, "b2b0a7", bottom=False)
    m.column(24.6, -45.2, 127.7, .13, 3, metal("d9dad6"), 5)
    m.column(24.6, -45.2, 130.45, .2, .28, metal("b85b50"), 6)
    for x, y, w, h in ((9.4, -39.5, 3, 1.3), (13.6, -36.2, 4.1, 1.2),
                       (30.8, -52.4, 4.6, 1.4)):
        mechanical(m, x, y, HIGH, w, 2.4, h, metal("a9afad"), vents=1)


def pergola(m, x0, y0, x1, y1, z=21.3, floor=15.4):
    """Broad concrete roof slab on round posts at the podium edge."""
    x, y = (x0+x1)/2, (y0+y1)/2
    m.box(x, y, z-.62, x1-x0, y1-y0, .62, STONE)
    long = x1-x0 > y1-y0
    span = max(x1-x0, y1-y0)
    n = max(2, round(span/3.2))
    for i in range(n):
        t = -span/2+.75+(span-1.5)*i/(n-1)
        p = (x+t, y) if long else (x, y+t)
        m.column(*p, floor, .42, z-.62-floor, STONE, 8 if m.detail else 5, cap=False)


def garage(m, wall, start=0, end=None):
    """Ground-floor bays below three bands of open parking and a loft level."""
    end = wall.length if end is None else end
    span = end-start
    n = max(1, round(span/6.2))
    step = span/n
    for j in range(n):
        s = start+step*(j+.5)
        shop = (j*5+n) % 3 == 0
        wall.panel(s, .25, step-1.15, 2.95, warm("5a5145") if shop else glass("48555a"), .06)
        for z in (4.75, 7.45, 10.1):
            if m.detail:
                wall.panel(s, z, step-1.15, 1.18, "55534e", .05)
                wall.panel(s, z+.52, step-1.15, .1, CONCRETE, .09)
                wall.panel(s, z, .13, 1.18, CONCRETE, .1)
        if m.detail:
            wall.panel(s, .25, .12, 2.95, DARK, .1)
            wall.panel(s, 2.45, step-1.15, .11, DARK, .11)
    if not m.detail:
        # Piers stand in front of these joined openings.
        for z in (4.75, 7.45, 10.1):
            wall.panel((start+end)/2, z, span-1.15, 1.18, "55534e", .05)
    for j in range(n+1):
        if not m.detail:
            wall.panel(min(end-.4, max(start+.4, start+step*j)), -2, 1.15, 14.3, STONE, .2)
            continue
        wall.box(min(end-.4, max(start+.4, start+step*j)), -2, .8, .4, 14.3, STONE, .2)
    wall.box((start+end)/2, 3.55, span, .55, .4, TRIM, .27)


def podium(m):
    deck = pavers("c9bda8")
    m.prism(PODIUM, -2.5, 12.4, STONE, "8f9291")
    walls = m.walls(PODIUM)
    for i in (0, 2, 5, 6, 7, 10):
        garage(m, walls[i])
    for i in (8,):
        walls[i].panel(walls[i].length/2, 4.8, walls[i].length-1, 1.2, "55534e", .05)
    # Upper resident level supports the tower and its narrow terraces.
    upper = [(-2.9, -62), (34.1, -62), (34.1, -55.9), (38.3, -55.9), (38.3, -30), (-2.9, -30)]
    m.prism(upper, 12.4, BASE, STONE, deck)
    for i in (0, 3, 4, 5):
        w = m.wall(upper[i], upper[(i+1) % 6])
        n = round(w.length/3.1)
        for j in range(n):
            tint = warm("536c70") if (j*7+i) % 5 == 0 else glass("5f9493")
            w.panel(w.length*(j+.5)/n, 13, w.length/n*.76, 1.65, tint, .06)
        w.box(w.length/2, BASE-.35, w.length, .5, .45, TRIM, .2)
    # Glass lobby bay brings the residential corner down to the pavement.
    bay = rect(32.4, -60.7, 37, -55.6)
    m.prism(bay, -2, 17.6, curtain("6fa9a0"), TRIM)
    if m.detail:
        for w in [m.walls(bay)[i] for i in (0, 1)]:
            for j in range(4):
                w.panel(.06+(w.length-.12)*j/3, 0, .12, 17.6, TRIM, .06)
            for z in (3.4, 6.2, 9, 11.8, 14.6, 17.4):
                w.panel(w.length/2, z, w.length, .2, TRIM, .08)
    for q in ((3, -61.9, 10.8, -58.7), (14.7, -61.9, 23.4, -58.7), (27, -61.9, 33.9, -59.1),
              (36.0, -55, 38.8, -45.4), (36.0, -41, 38.8, -31)):
        pergola(m, *q)
    pergola(m, -2.2, -40.4, 4.7, -34, 18.1)
    # Pale shade roofs cover two of every four parking lanes.
    for x0, y0, x1, y1, z in ((-40.3, -28.6, -33.4, 2.2, 15.25), (-27.3, -35, -15, -4.8, 15.2),
                              (-8.6, -17.2, -3, 1.8, 15.3), (-3, -17.7, 31.6, -11.1, 15.2),
                              (-8.6, -28.9, 27.8, -23.8, 14.8), (31.6, -29.4, 38.2, -11.1, 15.1)):
        x, y = (x0+x1)/2, (y0+y1)/2
        m.box(x, y, z-.3, x1-x0, y1-y0, .3, "d6c9b0")
        long = x1-x0 > y1-y0
        span = max(x1-x0, y1-y0)
        n = round(span/7)
        if m.detail:
            for i in range(n+1):
                t = -span/2+.5+(span-1)*i/n
                for e in (-1, 1):
                    k = e*(min(x1-x0, y1-y0)/2-.5)
                    p = (x+t, y+k) if long else (x+k, y+t)
                    m.box(*p, 12.4, .35, .35, z-12.7, CONCRETE, top=False, bottom=False)
    # Pool court and planting on the western terrace.
    m.box(-21.8, -48.8, 12.4, 37.4, 23.4, .42, deck, bottom=False)
    m.box(-24.3, -50.2, 12.82, 23.6, 6, .16, TRIM, bottom=False)
    m.box(-24.3, -50.2, 12.98, 22.6, 5, .06, water("50bfd1"), bottom=False)
    parapet(m, rect(-40.5, -60.8, -2.9, -37), 12.4, 1.45, STONE)
    for x0, x1 in ((-40.2, -34.4), (-28, -13.8)):
        m.box((x0+x1)/2, -59.5, 15.2, x1-x0, 2.3, .35, TRIM)
        for x in (x0+.4, x1-.4):
            m.box(x, -59.5, 12.8, .4, .4, 2.4, STONE, top=False, bottom=False)
    m.box(-22, -39.2, 12.82, 15, 2.6, 2.5, STONE, bottom=False)
    for x, y, w, d in ((-39.2, -47, 1.3, 14), (-8, -41, 7, 1.4), (-6, -57.5, 4.5, 1.6)):
        m.box(x, y, 12.82, w, d, .75, "c8bca7", top=turf("6d8d4c"), bottom=False)
    if m.detail:
        for x in range(-35, -12, 3):
            m.box(x, -45.6, 12.85, .75, 1.9, .4, "f3efe2", bottom=False)
        for x, y in ((-39.2, -52), (-39.2, -45), (-9, -41), (-6, -57.5)):
            m.tree(x, y, 13.5, 2.8, "oak")
    for x in (-32, -24.3, -16.6):
        m.light(x, -50.2, 13.2, 4.6, "68d9e4")
    for x in (5, 17, 28):
        m.light(x, -63, 3.4, 5, "ffc587", True)


def shops(m):
    tan = ashlar("cdb898")
    gravel = "a59a83"
    west = [(-32, 5.9), (25.5, 5.9), (25.5, 63.3), (-27.4, 63.3), (-30.6, 61.9), (-32, 58.7)]
    east = [(25.5, 5.9), (37.7, 5.9), (37.7, 10.4), (38.8, 10.4), (38.8, 59.9), (36.3, 63.3), (25.5, 63.3)]
    m.prism(west, -2.5, 12, tan, gravel)
    m.prism(east, -2.5, 12.9, tan, gravel)
    m.prism(rect(-32, 2.1, -24.5, 5.9), -2.5, 11, tan, gravel)
    # Raised spine between the main roof and the Bowie Street wing.
    m.box(26, 34, 12, .7, 47, 2.6, tan, bottom=False)
    parapet(m, west, 12, .5, TRIM)
    parapet(m, east, 12.9, .5, TRIM)
    # Round corner parapet, visible in the aerial record.
    drum = circle(-27.2, 58.5, 4.7, 24 if m.detail else 14)
    m.sides(drum, 12, drum, 13.5, tan)
    m.sides([(x, y) for x, y in circle(-27.2, 58.5, 4.4, 24 if m.detail else 14)][::-1], 12,
            circle(-27.2, 58.5, 4.4, 24 if m.detail else 14)[::-1], 13.5, tan)
    for face, (ring, i, bay) in enumerate(((west, 5, 6.6), (west, 2, 6.4), (east, 5, 5.4), (east, 3, 6.2),
                                           (west, 0, 9.5))):
        w = m.wall(ring[i], ring[(i+1) % len(ring)])
        n = max(1, round(w.length/bay))
        step = w.length/n
        for j in range(n):
            s = step*(j+.5)
            if face == 4:
                w.panel(s, .1, 2.6, 2.8, "77736a", .06)
                continue
            on = (j*5+face*3) % 7 < 3
            w.panel(s, .4, step-1.4, 3.7, warm("665847") if on else glass("4b6168"), .06)
            w.panel(s, 6.5, step-2.4, 2.4, warm("5d5c51") if (j+face) % 6 == 1 else glass("56717a"), .06)
            if m.detail:
                w.box(s, 4.35, step-1.1, 1.5, .22, metal("6c665b"), .75)
                for k in (-1/6, 1/6):
                    w.panel(s+(step-1.4)*k, .4, .11, 3.7, DARK, .1)
                w.panel(s, 3.1, step-1.4, .1, DARK, .11)
                w.panel(s, 6.5, .1, 2.4, DARK, .1)
        for j in range(n+1):
            if not m.detail:
                w.panel(min(w.length-.4, max(.4, step*j)), -2, .8, 13.4, tan, .17)
                continue
            w.box(min(w.length-.4, max(.4, step*j)), -2, .8, .35, 13.4, tan, .17)
        w.box(w.length/2, 5.35, w.length, .4, .35, TRIM, .2)
        w.box(w.length/2, 11.5, w.length, .55, .5, TRIM, .25)
    # Package units follow the irregular rows seen from above.
    units = [(-11.4, 52, 1.9), (-11.2, 46, 1.9), (-11, 40, 2.1), (-11, 35, 1.9), (-11, 29, 2),
             (-11, 21, 2), (-10.8, 12, 1.8), (-23.6, 45, 1.8), (-23.5, 36, 1.7), (-24, 23, 1.8),
             (-23.5, 17, 1.8), (17, 50, 2.1), (17.5, 41, 1.9), (3.6, 36, 1.9), (17.6, 24, 2),
             (11, 20, 1.9), (17.5, 13.6, 2.1), (11, 13.4, 1.9)]
    for x, y, r in units:
        m.box(x, y, 12, r, r*1.12, 1.25, metal("b9bab4"), bottom=False)
        if m.detail:
            m.column(x, y, 13.25, r*.32, .12, "5d6566", 8)
    for x, y, a, b in ((32.4, 16, 2.2, 4.2), (32.2, 29, 2, 2.2)):
        m.box(x, y, 12.9, a, b, 1.7, metal("c0c0ba"), bottom=False)


def build(m):
    podium(m)
    tower(m)
    shops(m)
