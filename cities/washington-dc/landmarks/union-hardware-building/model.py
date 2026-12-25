"""Union Hardware Building, 709-711 D Street NW.

Two linked halves share one lot. 709 is a narrow four-storey brick house of
1904 beside the alley. 711 is a brick infill front with a planted terrace and
a taller block set back behind it. The plan follows the District footprint.
"""
from art import brick, ashlar, glass, metal, warm, lit, edges

PLACE = dict(
    name='Union Hardware Building',
    at=[-77.0225189, 38.895036],
    angle=0,
    group='landmark',
    detail=52,
    replace=[[0, 0, 5, 5]],
    view=[0, -9.5, 7.5, 20.7, 44, -24],
)

W, E, S, N = -6.39, 6.38, -15.40, 15.34    # surveyed outline
P = .89                                    # party wall, 709 is 18 ft wide
B = 5.94                                   # rear of 709, 70 ft deep
T = -10.90                                 # set-back front above the terrace
FOOT = -2.5

old = brick("ad6e5b")
new = brick("a66553")
side = brick("a06a5a")
band = "4d3a38"
stone = ashlar("b98f7c")
coping = "dfd9cc"
iron = metal("33373b")
clad = metal("5b6065")
deck = "6d6b69"
tar = "565657"
unit = "8f9598"
dark = [glass("3d4a54"), glass("46525a"), glass("37434d")]
room = warm("6b5f50")


def pane(i, on):
    return room if on else dark[i % 3]


def pierced(w, z, top, openings, paint, depth=.3):
    """Brick skin in front of a recessed core. Openings are (s0,s1,z0,z1)
    columns, all sharing the same sill and head levels per storey."""
    cols = sorted({(a, b) for a, b, _, _ in openings})
    rows = sorted({(c, d) for _, _, c, d in openings})
    s = 0
    for a, b in cols + [(w.length, None)]:
        w.box((s+a)/2, z, a-s, depth, top-z, paint, -depth/2)
        if b is None:
            break
        y = z
        for c, d in rows + [(top, None)]:
            if c > y:
                w.box((a+b)/2, y, b-a, depth, c-y, paint, -depth/2)
            y = d
        s = b


def flat(m, ring, z, paint):
    m.cap(ring, z, paint)


def upstand(m, a, b, z, h, paint, t=.26, cap=None):
    """Parapet held inside the line from a to b."""
    w = m.wall(a, b)
    w.box(w.length/2, z, w.length, t, h, paint, -t/2, cap or paint)


def condenser(m, x, y, z, w, d, h, fans=2):
    m.box(x, y, z+.25, w, d, h, unit)
    if m.detail:
        m.box(x, y, z, w*.8, d*.8, .25, iron, top=False, bottom=False)
        for i in range(fans):
            m.column(x+w*.27, y+d*((i+.5)/fans-.5), z+.25+h, d/fans*.33, .09, iron, 8)


def front_709(m):
    w = m.wall((P, S), (E, S))
    c = w.length/2
    cols = [(.78, 2.50), (2.99, 4.71)]
    rows = [(4.95, 7.05), (8.05, 10.15), (11.15, 13.2)]
    pierced(w, 4.3, 15.0, [(*a, *r) for a in cols for r in rows], old)
    lights = {(1, 0, 0), (1, 0, 1), (2, 1, 0)}
    for j, (lo, hi) in enumerate(rows):
        for i, (a, b) in enumerate(cols):
            mid = (a+b)/2
            for k in (0, 1):
                w.panel(mid+(k-.5)*.86, lo, .8, hi-lo, pane(i+j+k, (j, i, k) in lights), -.27)
            w.box(mid, lo, .14, .1, hi-lo, iron, -.2)
            w.box(mid, hi, b-a+.34, .16, .42, stone, .05)       # rough lintel
            w.box(mid, lo-.18, b-a+.2, .2, .18, stone, .07)     # sill
            if m.detail:
                w.box(mid, (lo+hi)/2-.04, b-a, .08, .08, iron, -.21)
                for s in (a+.05, b-.05):
                    w.box(s, lo, .1, .1, hi-lo, iron, -.21)
    # Belt, bracketed metal cornice, and the two corner piers above it.
    w.box(c, 13.82, w.length-1.2, .16, .22, stone, .05)
    w.box(c, 14.42, w.length-1.16, .5, .2, iron, .2)
    w.box(c, 14.72, w.length-1.0, .78, .28, iron, .33)
    if m.detail:
        for i in range(9):
            w.box(.95+i*(w.length-1.9)/8, 14.2, .17, .36, .22, iron, .16)
    for s in (.32, w.length-.32):
        w.box(s, 13.3, .64, .62, 2.1, old, -.19)
        w.box(s, 13.12, .74, .3, .34, stone, .06)
        w.box(s, 15.4, .76, .74, .2, iron, -.19)
    # Shopfront below a thin cornice. The upstairs door is on the west.
    w.box(c, 4.02, w.length, .5, .28, iron, .12)
    for s, b in ((.18, .36), (1.42, .22), (w.length-.2, .4)):
        w.box(s, FOOT, b, .3, 4.02-FOOT, old if b > .3 else iron, -.15)
    w.box(3.31, FOOT, 3.56, .24, .62-FOOT, iron, -.14)
    w.panel(.88, .1, .9, 2.45, metal("4a3b34"), -.26)
    w.panel(.88, 2.7, .9, 1.2, dark[1], -.26)
    for i in range(4):
        s = 1.55+(i+.5)*.885
        w.panel(s, .66, .83, 2.26, pane(i, i in (1, 2)), -.26)
        w.panel(s, 3.0, .83, .98, dark[i % 3], -.26)
    if m.detail:
        w.box(3.31, 2.92, 3.56, .1, .09, iron, -.2)
        for i in range(1, 4):
            w.box(1.55+i*.885, .62, .08, .1, 3.4, iron, -.2)
        # Blank blade sign on the pier shared with 711.
        w.box(.2, 4.75, .12, .95, 1.9, iron, .62)


def side_709(m):
    """Alley elevation. Nine arched bays and a blind bay beside D Street."""
    w = m.wall((E, S), (E, B))
    lights = {(2, 0), (3, 0), (6, 1), (7, 2), (1, 2)}
    for j, z in enumerate((5.0, 8.1, 11.2)):
        for i in range(9):
            s = 3.2+i*2.05
            on = (i, j) in lights
            if m.detail:
                w.arch(s, z, .92, 1.92, pane(i+j, on), .04, 4)
                w.box(s, z-.14, 1.12, .14, .14, stone, .06)
            else:
                w.panel(s, z, .92, 1.78, pane(i+j, on), .04)
    if m.detail:
        for i in range(1, 9, 2):
            w.panel(3.2+i*2.05, 1.7, .92, 1.5, dark[i % 3], .04)


def front_711(m):
    w = m.wall((W, S), (P, S))
    c = w.length/2
    a, b = .92, w.length-.92
    rows = [(.35, 4.65), (5.9, 9.55), (10.75, 14.35)]
    pierced(w, FOOT, 16.35, [(a, b, *r) for r in rows], new)
    for j, (lo, hi) in enumerate(rows):
        # Dark steel head, slim mullions and tall panes set back in the brick.
        head = .78
        w.box(c, hi-head, b-a, .14, head, iron, -.2)
        n = 4
        step = (b-a)/n
        for i in range(n):
            on = (j, i) in {(0, 1), (0, 2), (1, 0), (2, 2), (2, 3)}
            split = lo+(hi-head-lo)*.36
            s = a+(i+.5)*step
            w.panel(s, lo, step, split-lo, dark[(i+j+1) % 3], -.27)
            w.panel(s, split, step, hi-head-split, pane(i+j, on), -.27)
            if i:
                w.box(a+i*step, lo, .1, .1, hi-head-lo, iron, -.21)
        if m.detail:
            w.box(c, split-.04, b-a, .08, .08, iron, -.22)
            for s in (a+.06, b-.06):
                w.box(s, lo, .12, .1, hi-head-lo, iron, -.21)
    # Dark string courses between floors and a banded brick frieze.
    zs = (5.05, 5.45, 9.85, 10.2, 10.5) if m.detail else (5.25, 10.2)
    for z in zs:
        w.box(c, z, w.length, .07, .12, band, .035)
    for z in ((14.8, 15.15, 15.5, 15.85) if m.detail else (15.0, 15.6)):
        w.box(c, z, w.length, .1, .15, band, .05)
    w.box(c, 16.35, w.length, .56, .25, coping, -.14)
    if m.detail:
        w.box(1.5, 3.35, 1.2, .85, .14, iron, .42)    # door hood


def top_711(m):
    """The taller set-back range, with a rear wing across the full lot."""
    ring = [(W, T), (P, T), (P, B), (E, B), (E, N), (W, N)]
    sides = m.walls(ring)
    rear = {2, 3, 4}
    for i, ((a, b), w) in enumerate(zip(edges(ring), sides)):
        z = {0: 15.55, 1: 13.6, 2: 13.6}.get(i, FOOT)
        paint = side if i in rear or i == 5 else clad
        w.panel(w.length/2, z, w.length, 20.5-z, paint, 0)
        upstand(m, a, b, 20.15, .45, paint, cap=iron)
    flat(m, ring, 20.15, deck)
    # Glazed doors to the terrace.
    s = sides[0]
    s.box(s.length/2, 19.3, s.length-.7, .12, .12, iron, .06)
    n = 5
    for i in range(n):
        u = .5+(i+.5)*(s.length-1)/n
        s.panel(u, 15.75, 1.08, 3.45, pane(i, i in (1, 3)), .04)
    # High windows over the lower roof of 709.
    e = sides[1]
    for i in range(6):
        e.panel(1.7+i*2.7, 16.3, 1.75, 2.1, pane(i, i in (1, 4)), .04)
        if m.detail:
            e.box(1.7+i*2.7, 16.16, 1.95, .14, .14, iron, .06)
    # Plain brick rear wing on the alley and the inner court.
    for k, w, n in ((0, sides[3], 3), (1, sides[4], 4)):
        for j, z in enumerate((5.6, 10.6, 15.6)):
            for i in range(n):
                u = (i+.5)*w.length/n
                w.panel(u, z, 1.2, 2.15, pane(i+j, (k, j, i) in {(0, 1, 1), (0, 2, 0), (1, 1, 2), (1, 2, 0)}), .04)
                if m.detail:
                    w.box(u, z-.14, 1.4, .14, .14, stone, .06)


def terrace(m):
    ring = [(W, S+.3), (P, S+.3), (P, T), (W, T)]
    flat(m, ring, 15.55, "8d8175")
    e = m.wall((P, S+.02), (P, T))
    e.box(e.length/2, 13.6, e.length, .3, 2.75, new, -.15)
    e.box(e.length/2, 16.35, e.length, .5, .25, coping, -.12)
    upstand(m, (W, T), (W, S+.3), 15.55, .8, new, cap=coping)
    # Planting in the corner beside the neighbor, and a low table.
    m.box(-5.45, -11.75, 15.55, 1.35, 1.0, .5, "5b4c43", bottom=False)
    m.ellipsoid(-5.45, -11.75, 16.45, .85, .62, .62, "5f8050", 7, 4)
    if m.detail:
        m.box(-3.3, -13.2, 15.55, 2.3, .7, .62, "62594f", bottom=False)
        for x in (-4.0, -2.6):
            m.box(x, -12.25, 15.55, .6, .5, .42, "4c4a48", bottom=False)


def roof_709(m):
    z, y0 = 14.1, S+.3
    m.quad((P, y0, z), (E, y0, z), (E, B, z-.3), (P, B, z-.3), tar)
    # The alley parapet carries small pale caps at a regular pitch.
    upstand(m, (E, S+.3), (E, B), 13.7, .72, side, t=.24)
    for i in range(5):
        m.box(E-.16, -8.75+i*3.12, 14.42, .5, .5, .3, coping)
    for x in (1.45, 3.75):
        m.box(x, -11.7, 14.0, .55, .42, .5, coping)
    for i in range(3):
        m.box(2.05+i*1.2, -9.55, 13.92, .78, 2.1, .4, iron, top=dark[i])


def equipment(m):
    z = 20.15
    # Stair and lift bulkhead against the taller neighbor.
    m.box(-4.45, -3.6, z, 3.1, 6.1, 2.6, clad, top=tar, bottom=False)
    m.box(-4.45, -3.6, z+2.6, 3.3, 6.3, .14, iron)
    condenser(m, -1.25, -4.95, z, 2.9, 2.15, 1.6)
    condenser(m, -1.25, -7.75, z, 2.9, 2.15, 1.6)
    condenser(m, -3.15, 3.9, z, 2.9, 2.2, 1.5)
    # Pale supply ducts from the bulkhead to the two southern units.
    m.box(-4.4, -7.55, z+.35, 3.4, .85, .75, coping)
    m.box(-5.55, -7.05, z+.35, .75, 1.0, .75, coping)
    m.column(-5.75, 6.55, z, .34, .75, coping, 8 if m.detail else 5)
    # Hoist beam that reaches over the alley at the rear.
    m.box(4.55, 12.5, z+.95, 5.1, .42, .42, "a0665a")
    m.box(2.65, 12.5, z, 1.3, .95, 1.0, "6f9583")
    m.box(5.95, 12.5, z, .34, .5, .95, "a0665a")
    if m.detail:
        m.rail([(-6.0, 7.4, z+.3), (-6.0, 14.6, z+.3)], .09, coping, 4)
        m.rail([(-2.6, .1, z+1.0), (.45, .1, z+1.0), (.45, -8.9, z+1.0)], .045, "b69a4c", 4)
        for x, y in ((-2.6, .1), (-1.1, .1), (.45, .1), (.45, -3.0), (.45, -6.0), (.45, -8.9)):
            m.beam((x, y, z), (x, y, z+1.0), .045, "b69a4c", 4)
        m.box(-3.9, 1.0, z, .9, .45, .55, coping)
        m.column(-2.95, 1.05, z, .27, .6, coping, 8)
        m.box(-5.75, -9.75, z, .7, .7, .6, unit)


def build(m):
    # Recessed shells behind the two street fronts. Party faces stay hidden.
    for a, b, top in ((W, P, 15.55), (P, E, 14.1)):
        w = m.wall((a, S+.29), (b, S+.29))
        w.panel(w.length/2, FOOT, w.length, top-FOOT, iron, 0)
    e = m.wall((E, S), (E, B))
    e.panel(e.length/2, FOOT, e.length, 14.42-FOOT, side, 0)
    front_709(m)
    side_709(m)
    front_711(m)
    top_711(m)
    terrace(m)
    roof_709(m)
    equipment(m)
    m.light(-2.7, S-1.2, 3.0, 5.5, "ffc27c")
    m.light(4.2, S-1.2, 3.0, 4.5, "ffc27c")
