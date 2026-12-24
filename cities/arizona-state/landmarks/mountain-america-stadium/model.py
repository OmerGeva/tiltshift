"""Mountain America Stadium · Tempe, Arizona.

Local axes follow the pitch. +Y runs toward the north scoreboard, +X toward
the east stand. Heights are metres above the sunken playing surface.
"""
from math import atan2, cos, hypot, pi, sin
from art import (
    along, display, edges, glass, lit, metal, rectangle, seats, turf, window,
)

# The smooth city terrain cannot follow the sunken grass. The model has its own
# complete floor inside this ring, so the ground mesh stops there.
BOWL = [(26, -95.5), (51, -92.7), (61, -86.3), (98.5, -58.5), (98.5, 62), (90, 85), (62, 104), (34, 111),
        (-34, 111), (-62, 107), (-90, 85), (-100, 66), (-112, 42), (-112, -46), (-61, -86.3), (-51, -92.7), (-26, -95.5)]

PLACE = dict(name="Mountain America Stadium", at=[-111.93256201, 33.42642702],
             angle=-14.28, group="attraction", order=1,
             view=[-4, -2, 13, 17.12, 50, -52], detail=118, replace=[], cut=[BOWL],
             anchor=[-101, 0, 63])

CONCRETE = "c9c2b4"
SHADE = "a49e93"
DECK = "d3cec3"
BRONZE = metal("4b4642")
STEEL = metal("8c8a83")
GOLD = metal("d9a32f")
CHAIR = seats("85898c")
BENCH = seats("bfc3c4")
GOLDSEAT = seats("e2ab33")
LEVEL = 12.3          # main concourse, 12.1 m above the grass in the survey


def flip(points, s):
    return [(s*x, y) for x, y in points][::s]


def rows(m, near, far, z, h, tint, n, aisles=0, step=True):
    """Stepped seating between two edges. Both edges run the same way."""
    n = n if m.detail else 1
    for i in range(n):
        s, t = i/n, (i+1)/n
        a, b = along(near[0], far[0], s), along(near[1], far[1], s)
        c, d = along(near[0], far[0], t), along(near[1], far[1], t)
        low, top = z+s*(h-z), z+t*(h-z)
        if m.detail:
            m.quad((*a, low), (*b, low), (*b, top), (*a, top), tint)
            low = top
        m.quad((*a, low), (*b, low), (*d, top), (*c, top), tint)
    if not m.detail:
        return
    lift = (h-z)/n+.07
    for i in range(aisles):
        k = (i+.5)/aisles
        p, q = along(*near, k), along(*far, k)
        w = .62/max(1, hypot(near[1][0]-near[0][0], near[1][1]-near[0][1]))
        a, b = along(*near, k-w), along(*near, k+w)
        w = .62/max(1, hypot(far[1][0]-far[0][0], far[1][1]-far[0][1]))
        c, d = along(*far, k-w), along(*far, k+w)
        m.quad((*a, z+lift), (*b, z+lift), (*d, h+.07), (*c, h+.07), "dcd8cd")


def upright(m, a, b, z0, z1, h0, h1, tint):
    """Vertical plane from a to b with independent lower and upper heights."""
    m.quad((*a, z0), (*b, z1), (*b, h1), (*a, h0), tint)


def field(m):
    z = .3
    m.cap(rectangle(0, 1.5, 71, 169), .04, "9b958a")
    m.cap(rectangle(0, 1.8, 69.4, 133.4), z-.12, turf("4c7a3b"))
    for i in range(10):
        m.cap(rectangle(0, (i-4.5)*9.144, 48.77, 9.144), z,
              turf("5b9145" if i % 2 else "518540"))
    white = "f1f0e2"
    for s in (-1, 1):
        m.cap(rectangle(0, s*50.292, 48.77, 9.144), z, turf("437237"))
        m.cap(rectangle(s*24.9, 0, 1.1, 111.6), z+.07, white)
        m.cap(rectangle(0, s*55.3, 48.7, 1.1), z+.07, white)
        y = s*55.1
        m.column(0, s*56.6, z, .2, 3.05, "e8bd3d", 6)
        m.wire((0, s*56.6, z+3.05), (0, y, z+3.05), .15, "e8bd3d")
        m.wire((-2.82, y, z+3.05), (2.82, y, z+3.05), .14, "f0cc4e")
        for k in (-2.82, 2.82):
            m.wire((k, y, z+3.05), (k, y, z+12.2), .12, "f0cc4e")
    for i in range(-10, 11):
        m.cap(rectangle(0, i*4.572, 48.77, .34 if i % 2 == 0 else .2), z+.06, white)
    if m.detail:
        for i in range(-49, 50, 2):
            if i % 5:
                for x in (-6.1, 6.1):
                    m.cap(rectangle(x, i*.9144, .8, .22), z+.07, white)


def lower_bowl(m):
    # One continuous lower tier, with ramps cut through the four corners.
    side = 65.6
    for s in (-1, 1):
        n0, n1 = [(s*34.8, -49), (s*34.8, 48)][::s]
        f0, f1 = [(s*side, -55), (s*side, 54)][::s]
        rows(m, (n0, n1), (f0, f1), 1.55, 11.0, CHAIR, 20, 11)
        upright(m, f0, f1, 11.0, 11.0, LEVEL, LEVEL, SHADE)
        m.quad((*n0, 0), (*n1, 0), (*n1, 1.55), (*n0, 1.55), BRONZE)
        # The corner rows finish a step above the sheltered side rows.
        for y, z in ((-49, -55), (48, 54)):
            for a, b in (((34.8, y), (side, z)), ((side, z), (34.8, y))):
                (a, b), h = [(s*x, w) for x, w in (a, b)], (1.4, LEVEL)[::1 if a[0] < 40 else -1]
                upright(m, a, b, 1.2 if h[0] < 2 else 10, 1.2 if h[1] < 2 else 10, *h, CONCRETE)
        corner = [
            # bowl edge along the wall, bowl edge at the concourse
            ([(34.8, 48), (34.8, 55), (34.4, 60), (33.4, 63.6), (32, 65.5)],
             [(side, 54), (68.4, 62.5), (62.5, 79), (51, 89.6), (34.4, 96.4)]),
            ([(31.3, -64.5), (33, -62.8), (34.4, -59.6), (34.8, -55), (34.8, -49)],
             [(34.6, -95.4), (51.3, -89.2), (63.4, -77.2), (69, -62), (side, -55)])]
        for near, far in corner:
            near, far = flip(near, s), flip(far, s)
            for p, q in zip(zip(near, near[1:]), zip(far, far[1:])):
                rows(m, p, q, 1.55, LEVEL, CHAIR, 20, 1)
                upright(m, *p, 0, 0, 1.55, 1.55, BRONZE)
        # Ramps, with a dark opening below the upper rows of each corner.
        for y0, y1, y2, z1, inner, outer in (
                (66, 82, 96, 6.8, 24.6, 32), (-65, -79, -95, 5.2, 24, 31.3)):
            foot, head = ((32, 65.5), (34.4, 96.4)) if y0 > 0 else ((31.3, -64.5), (34.6, -95.4))
            edge, last = [along(foot, head, (y-foot[1])/(head[1]-foot[1]))[0] for y in (y1, y2)]
            a, b, c, d = [(s*x, y) for x, y in
                          ((inner, y1), (edge, y1), (last, y2), (inner, y2))]
            # The upper rows close above the opening.
            k = s*(1 if y0 < 0 else -1)
            rows(m, (a, b)[::k], (d, c)[::k], z1, LEVEL, CHAIR, 9)
            upright(m, *(a, b)[::k], .4, .4, z1, z1, "38352f")
            m.quad((s*inner, y0, .45), (s*outer, y0, .45), (*b, .55), (*a, .55), "9b958a")
            for p, q, z in (((s*inner, y1), (s*inner, y2), (z1, LEVEL)),
                            ((s*inner, y2), (s*inner, y1), (LEVEL, z1))):
                upright(m, p, q, z[0]-2.5, z[1]-2.5, *z, CONCRETE)
            foot = 3.3 if y0 > 0 else 1.55
            upright(m, (s*inner, y0), a, 0, 0, foot, z1, CONCRETE)
            upright(m, (s*outer, y0), b, 0, 0, 1.55, z1+.3, CONCRETE)
    # The north and south end sections are straight.
    rows(m, ((24.6, 71), (-24.6, 71)), ((24.6, 93.2), (-24.6, 93.2)), 3.3, 10.6, BENCH, 17, 6)
    upright(m, (24.6, 71), (-24.6, 71), 0, 0, 3.3, 3.3, GOLD)
    upright(m, (24.6, 93.2), (-24.6, 93.2), 10.6, 10.6, 15.4, 15.4, SHADE)
    rows(m, ((-24, -66), (24, -66)), ((-24, -89.6), (24, -89.6)), 1.55, 9.3, BENCH, 18, 6)
    upright(m, (-24, -66), (24, -66), 0, 0, 1.55, 1.55, BRONZE)
    upright(m, (-24, -89.6), (24, -89.6), 9.3, 9.3, LEVEL, LEVEL, SHADE)
    if m.detail:
        # Field suites and the dark mouth of the north team tunnel.
        for x in (-17, 0, 17):
            m.box(x, 70.4, .3, 4.4, 1.2, 2.5, "35322e", bottom=False)
    return side


ARC = [(26.4, -108), (34.5, -106.2), (45, -101.6), (55, -95.4), (65, -89), (73, -82),
       (84, -74), (99, -67)]


def approach(m, a, b):
    """Broad southwest entrance steps between two blank slatted gate leaves."""
    w = m.wall(a, b)
    n = 14 if m.detail else 5
    run, z0 = 15.4, 2.6
    for i in range(n):
        h = LEVEL-(i+1)*(LEVEL-z0)/n
        w.box(w.length/2, -1, w.length, run/n, h+1, DECK if i % 2 else CONCRETE, (i+.5)*run/n)
    for k in (0, w.length):
        p, q = w.xy(k), w.xy(k, run)
        for e, f, h in ((p, q, (LEVEL+1, z0+1)), (q, p, (z0+1, LEVEL+1))):
            upright(m, e, f, -1, -1, *h, SHADE)
    for k in (1.8, w.length-1.8):
        for i in range(8 if m.detail else 1):
            w.box(k+(i-3.5)*.36 if m.detail else k, z0-.6, .16 if m.detail else 2.7, .3, 3.9, BRONZE, run+.8)


def concourse(m, side):
    inner = [(side, -55), (69, -62), (63.4, -77.2), (51.3, -89.2), (34.6, -95.4)]
    north = [(34.4, 96.4), (51, 89.6), (62.5, 79), (68.4, 62.5), (side, 54)]
    hole = ([(side, -55), (side, 54)]+north[::-1][1:]
            + [(24.6, 96), (24.6, 93.2), (-24.6, 93.2), (-24.6, 96)]
            + [(-x, y) for x, y in north] + [(-x, y) for x, y in inner]
            + [(-24, -95), (-24, -89.6), (24, -89.6), (24, -95)] + inner[::-1][:-1])
    out = (ARC+[(99, 66), (105, 78), (95, 100), (70, 104), (50, 113), (38.2, 117), (38.2, 162),
                (-38.2, 162), (-38.2, 117), (-48, 113), (-60, 118), (-79, 104), (-92, 85),
                (-103, 64), (-113, 58), (-113, -50), (-99, -67)]
           + [(-x, y) for x, y in ARC[::-1][1:]])
    m.cap(out, LEVEL, DECK, [hole[::-1]])
    # Outer edge of the deck, closed down into the slope.
    for a, b in edges(out):
        if max(a[1], b[1]) > -66:
            upright(m, a, b, -5, -5, LEVEL, LEVEL, SHADE)
    # Retaining walls hold back the butte at both long edges.
    for path in ([(84, -69.2, 12.5), (98.5, -58.5, 17), (98.5, -45, 17.6), (98.5, -13, 17.8), (98.5, 6, 17),
                  (98.5, 25, 15.4), (98.5, 43, 13.2)],
                 [(-90, 85, 12.5), (-100, 66, 14.9), (-112, 42, 18), (-112, 5, 16.6), (-112, -30, 15.2), (-112, -46, 12.9)]):
        for (x, y, z), (u, v, w) in zip(path, path[1:]):
            upright(m, (x, y), (u, v), LEVEL, LEVEL, z, w, "9a8871")
    # Curved ribbed fascia above the south approach, on deep concrete piers.
    for s in (-1, 1):
        path = flip(ARC, s)
        for a, b in zip(path, path[1:]):
            opening = s < 0 and a[1] == -89 and b[1] == -95.4
            if opening:
                approach(m, a, b)
            else:
                upright(m, a, b, 9.6, 9.6, 13.7, 13.7, BRONZE)
                upright(m, b, a, LEVEL, LEVEL, 13.7, 13.7, BRONZE)
            c, d = [(x*.972, y*.972) for x, y in (a, b)]
            upright(m, c, d, -2, -2, 9.6, 9.6, SHADE)
            m.quad((*c, 9.6), (*d, 9.6), (*b, 9.6), (*a, 9.6), "6b665f")
            if m.detail and not opening:
                w = m.wall(a, b)
                for i in range(max(1, round(w.length/2.2))):
                    w.panel((i+.5)*2.2, 9.8, .3, 3.7, metal("766d62"), .09)
                w.box(w.length/2, -2, 1.3, 1.4, 11.6, CONCRETE, -1.1)


def upper_deck(m, s, front, walk, back, top, y0, y1, zf, zw, zu, zb, tint):
    """A cantilevered rake with a cross aisle and an open underside."""
    def ring(x):
        return [(s*x, y0), (s*x, y1)][::s]
    rows(m, ring(front), ring(walk), zf, zw, tint, 5, 12)
    m.quad(*[(*p, zw) for p in ring(walk)], *[(*p, zw) for p in ring(back)[::-1]], DECK)
    upright(m, *ring(back), zw, zw, zu, zu, SHADE)
    rows(m, ring(back), ring(top), zu, zb, tint, 19, 12)
    if m.detail:
        # Vomitories open above the cross aisle.
        for i in range(6):
            y = y0+(i+.5)*(y1-y0)/6+4.6
            m.box(s*(back+1.6), y, zu-.6, 3.6, 2.5, 2.4, "3a3835", top=SHADE)
    soffit = "77736a"
    below = lambda z: z-1.9
    for (xa, za), (xb, zc) in (((front, zf), (back, zw)), ((back, zw), (top, zb))):
        a, b = ring(xa)[::-1], ring(xb)[::-1]
        m.quad((*a[0], below(za)), (*a[1], below(za)), (*b[1], below(zc)), (*b[0], below(zc)), soffit)
        for y in (y0, y1):
            m.quad((s*xa, y, below(za)), (s*xb, y, below(zc)), (s*xb, y, zc+1), (s*xa, y, za+1), BRONZE)
    # Slim fascia with a dark ribbon board toward the grass.
    upright(m, *ring(front), below(zf), below(zf), zf+.9, zf+.9, BRONZE)
    face = [(s*(front-.06), y) for y in ((y0+3, y1-3) if s > 0 else (y1-3, y0+3))]
    m.quad((*face[1], zf-1.1), (*face[0], zf-1.1), (*face[0], zf-.1), (*face[1], zf-.1), lit("d99a35"))
    # Gold loge rows, set below the upper deck.
    a, b = ring(front-1.3), ring(front+4.2)
    rows(m, a, b, 14.6, 16.7, GOLDSEAT, 3, 12)
    upright(m, *a, 13.3, 13.3, 15.3, 15.3, STEEL)
    m.quad(*[(*p, 13.3) for p in a[::-1]], *[(*p, 13.3) for p in b], soffit)
    c = ring(front+4.2)
    upright(m, *c, 13.3, 13.3, zw-1.9, zw-1.9, "57534d")
    n = 26
    for i in range(n):
        y = y0+(i+.5)*(y1-y0)/n
        occupied = i*7 % 11 in (1, 4, 6)
        if m.detail or occupied:
            m.quad(*[(s*(front+4.1), y+k*s*1.5, z) for k, z in ((-1, 17), (1, 17), (1, 19.3), (-1, 19.3))],
                   window("e8b36a") if occupied else glass("405260"))
    # The rear of the concourse is a gold screened wall among the frames.
    core = ring(back+4)
    upright(m, *core, LEVEL, LEVEL, zu-.9, zu-.9, GOLD)
    upright(m, *core[::-1], LEVEL, LEVEL, zu-.9, zu-.9, "6d675e")
    count = 9 if m.detail else 5
    for i in range(count):
        y = y0+1.6+i*(y1-y0-3.2)/(count-1)
        x = top-4.5
        z = zu+(x-back)/(top-back)*(zb-zu)-2.5
        m.box(s*x, y, LEVEL-4, 1.3, 1.7, z-LEVEL+4, CONCRETE, top=False, bottom=False)
        if m.detail:
            m.beam((s*(back+3), y, zw-2.6), (s*x, y, z-1), .62, STEEL, 4)
            m.beam((s*x, y, LEVEL+7), (s*(back+8), y, zw+1.1), .4, STEEL, 4)


def floodbank(m, x, y, z0, z, length, face, angle, high=2.2):
    """A raised row of lamps. `face` points toward the pitch."""
    ca, sa = cos(angle), sin(angle)
    m.box(x, y, z, length, .95, high, metal("70757a"), angle)
    for u in (-.31, .31):
        px, py = x+u*length*ca, y+u*length*sa
        m.box(px, py, z0, .75, .75, z-z0, STEEL, angle, top=False, bottom=False)
    fx, fy = face
    n = 9 if m.detail else 3
    for i in range(n):
        u = ((i+.5)/n-.5)*length*.97
        a, b = [(x+k*ca+fx*.56, y+k*sa+fy*.56) for k in (u-length*.39/n, u+length*.39/n)]
        if ca*fy-sa*fx > 0:
            a, b = b, a
        for lo, hi in (((.2, .92), (1.2, 1.95)) if m.detail else ((.35, 1.8),)):
            m.quad((*a, z+lo), (*b, z+lo), (*b, z+hi), (*a, z+hi), lit("fff4d8"))
    m.light(x+fx*2, y+fy*2, z+1, 26, "fff0cf", False)


def mast(m, x, y, top):
    """Freestanding lamp standard at an open corner."""
    r = hypot(x, y)
    face = (-x/r, -y/r)
    angle = atan2(-x, y)
    m.column(x, y, 4, .72, top-6, "bdbdb7", 8, .42)
    ca, sa = cos(angle), sin(angle)
    m.box(x, y, top-3.1, 6, .9, 3.1, metal("70757a"), angle)
    n = 5 if m.detail else 1
    for i in range(n):
        u = ((i+.5)/n-.5)*5.8
        w = 2.4/n
        a, b = [(x+k*ca+face[0]*.52, y+k*sa+face[1]*.52) for k in (u+w, u-w)]
        for lo, hi in (((.25, 1.35), (1.75, 2.85)) if m.detail else ((.4, 2.7),)):
            m.quad((*a, top-3.1+lo), (*b, top-3.1+lo), (*b, top-3.1+hi), (*a, top-3.1+hi), lit("fff4d8"))
    m.light(x+face[0]*2, y+face[1]*2, top-1.5, 24, "fff0cf", False)


def press_box(m):
    """Stacked concrete galleries over the west rake, carried on great piers."""
    pale = "d8d0c0"
    top = 51.2
    body = [(-108, -55.5), (-94.4, -55.5), (-94.4, 54), (-108, 54)]
    m.prism(body, 36.3, top, glass("44535d"), "dcd6c9", bottom=True)
    upright(m, (-94.4, -55.5), (-94.4, 54), 33.6, 33.6, 36.3, 36.3, SHADE)
    # Horizontal concrete trays give the west side its layered silhouette.
    for z, h, out in ((36.1, 1.45, .5), (40.2, 1.25, .9), (44.4, 1.3, 1.25), (49.3, 1.95, .7)):
        plan = [(-108.5, -56), (-94.4+out, -56), (-94.4+out, 54.5), (-108.5, 54.5)]
        m.prism(plan, z, z+h, pale, "dcd6c9", bottom=True)
    # Chamfered end galleries step past the seating.
    for y0, y1, s in ((-61.6, -56, -1), (54.5, 59.6, 1)):
        a, b = (y0, y1) if s > 0 else (y1, y0)
        plan = [(-108.4, a), (-99, a), (-99, b-s*2.4), (-101.4, b), (-106, b), (-108.4, b-s*2.4)]
        if s < 0:
            plan = plan[::-1]
        m.prism([(x if x < -100 else x-1, y) for x, y in plan], 37.4, 50.2, "51504b", False)
        for z in (36.1, 40.2, 44.4, 49.3):
            m.prism(plan, z, z+(1.5 if z < 49 else 2.2), pale, "dcd6c9", bottom=True)
        m.box(-104, (y0+y1)/2-s*2, 2, 5, 5.4, 34.2, CONCRETE, top=False, bottom=False)
    # Elevator core and rooftop house at the rear.
    m.prism([(-111.7, -21.5), (-107.9, -21.5), (-107.9, 22), (-111.7, 22)], 4, top, pale, "dcd6c9")
    # Stair slots and floor trays divide the rear core. Their spacing is estimated.
    rear = m.wall((-111.7, 22), (-111.7, -21.5))
    for x in (6.6, 21.75, 36.9):
        rear.panel(x, LEVEL+1, 3.1, top-LEVEL-3, glass("45545d"), .08)
    for z in (20, 28, 36.1, 40.2, 44.4):
        rear.box(21.75, z, 43.5, .5, 1, pale, .25)
    m.box(-108, -1.2, top, 7.8, 24.4, 3.7, "c9c2b3", top="aaa79f")
    m.box(-95.7, -2.5, top, 2, 8, 2.7, BRONZE)
    for y in (-40, 40):
        m.box(-104, y, 2, 5, 5.4, 34.2, CONCRETE, top=False, bottom=False)
    # Occupied rooms. The same rooms stay lit from a distance.
    levels = ((37.55, 2.65), (41.45, 2.95), (45.7, 3.6))
    for j, (z, h) in enumerate(levels):
        for i in range(24):
            if (i*7+j*5) % 12 in (0, 3, 7):
                y = -53.2+i*4.56
                m.quad((-94.34, y-1.9, z+.2), (-94.34, y+1.9, z+.2),
                       (-94.34, y+1.9, z+h-.2), (-94.34, y-1.9, z+h-.2), window("dcb67e"))
            if m.detail:
                y = -55.5+i*4.56
                m.box(-94.2, y, z, .4, .34, h, pale, top=False, bottom=False)
    if m.detail:
        w = m.wall((-108, 53), (-108, 23))
        v = m.wall((-108, -22.5), (-108, -54))
        for wall in (w, v):
            for j, (z, h) in enumerate(levels):
                for i in range(5):
                    wall.box(3+i*6, z, .8, .5, h, pale, .1)
        for y in (-30, -8, 10, 30, 44):
            m.box(-103, y, top, 3.2, 4.4, 1.2, metal("a4a7a5"))
    for y in (-28.7, 27.2):
        floodbank(m, -97, y, top, 59.4, 15.6, (1, 0), pi/2)


def west(m):
    upper_deck(m, -1, 65.3, 71.8, 76.2, 92.9, -59, 58, 19.2, 22.8, 25.4, 34.6, BENCH)
    press_box(m)


def east(m):
    upper_deck(m, 1, 64.3, 70.2, 75.4, 95.4, -56.5, 54, 20.9, 24.5, 27.9, 39.7, BENCH)
    # Dark metal skin and open galleries face the butte.
    y0, y1 = -56.5, 54
    upright(m, (95.6, y0), (95.6, y1), 31, 31, 40.9, 40.9, BRONZE)
    upright(m, (95.4, y1), (95.4, y0), 39.7, 39.7, 40.9, 40.9, STEEL)
    for z in (20, 27):
        m.box(94, -1.2, z, 7, 110, .8, SHADE)
        m.box(97.4, -1.2, z+.8, .16, 110, 1.15, BRONZE, bottom=False)
    if m.detail:
        for i in range(10):
            y = y0+2+i*11.8
            m.box(97, y, 8, .6, .7, 23, BRONZE, top=False)
            if i < 9:
                m.beam((97, y, 20.8), (97, y+5.9, 27), .22, STEEL, 4)
                m.beam((97, y+11.8, 20.8), (97, y+5.9, 27), .22, STEEL, 4)
    w = m.wall((95.6, y0), (95.6, y1))
    for i in range(28):
        if m.detail or i % 9 in (2, 5):
            w.panel(2.5+i*3.8, 33, 1.7, 3.7, window("e0b474") if i % 9 in (2, 5) else glass("52636d"), .07)
    # Paired stair and elevator towers at the ends.
    for s, a, b in ((1, 55, 62), (-1, -64, -57)):
        y = (a+b)/2
        m.box(90, y, 6, 7.8, b-a, 30.4, "6a635b", top="b7b0a3", bottom=False)
        m.box(99.3, y, 6, 10.8, b-a-.4, 24, BRONZE, top="a29c92", bottom=False)
        if m.detail:
            for z in (17, 22, 27):
                m.box(99.3, y, z, 11.2, b-a, .5, STEEL)
    for y in (-30.5, 28.3):
        floodbank(m, 95.5, y, 40, 52.8, 17, (-1, 0), pi/2)


def scoreboard(m, a, b, z, top, base, depth=1.6):
    """A plain video wall, facing right when moving from a to b."""
    w = m.wall(a, b)
    n = w.length
    w.box(n/2, z, n, depth, top-z, BRONZE, -depth/2)
    screen = display("7e5730")
    w.panel(n/2, z+1, n-2, top-z-2, screen, .12)
    k = 7 if n > 30 else 3
    for i in range(k):
        s = (i+.5)*n/k
        w.box(s, base, .8, .9, z-base, STEEL, -depth/2, False)
        if m.detail:
            foot, head = w.pt(s, base, -depth-3.3), w.pt(s, top-3, -depth)
            m.beam(foot, head, .23, STEEL, 4)


def north_end(m):
    # The field house roof is an extension of the main deck.
    block = [(38.2, 117), (38.2, 162), (-38.2, 162), (-38.2, 117)]
    for i, (a, b) in enumerate(zip(block, block[1:])):
        upright(m, a, b, -5, -5, LEVEL+1.1, LEVEL+1.1, "9b8d7d")
        upright(m, b, a, LEVEL, LEVEL, LEVEL+1.1, LEVEL+1.1, "b7ada0")
        w = m.wall(a, b)
        n = round(w.length/5.1)
        for z in (-1.4, 3.1, 7.6):
            if not m.detail:
                w.panel(w.length/2, z, w.length-1.4, 2.9, glass("475b67"), .06)
            for j in range(n):
                occupied = (j*5+int(z)*3+i) % 11 in (0, 4)
                if m.detail or occupied:
                    w.panel((j+.5)*w.length/n, z, 3.9, 2.9,
                            window("e4b978") if occupied else glass("475b67"), .06 if m.detail else .12)
    for s in (-1, 1):
        x = s*21.5
        m.box(x, 131, LEVEL, 13.4, 30, 4, "95806c", top="8c7a69", bottom=False)
        m.box(x, 113.3, LEVEL, 13, 5.2, 10, "786552", top="8c7a69", bottom=False)
        w = m.wall((s*14.8, 145), (s*14.8, 117)) if s > 0 else m.wall((s*14.8, 117), (s*14.8, 145))
        for i in range(7):
            if m.detail or i in (1, 4):
                w.panel(2+i*4, LEVEL+.4, 3, 2.7, window("e4b978") if i in (1, 4) else glass("4c5e68"))
        if m.detail:
            for y in (122, 131, 140):
                m.box(x, y, LEVEL+4, 3.7, 3.4, 1, metal("a5a6a1"))
    m.box(30.7, 155.2, LEVEL+4.8, 14.5, 6.5, .45, STEEL, top="8c7a69")
    for x in (24.5, 37):
        for y in (152.6, 157.8):
            m.box(x, y, LEVEL, .4, .4, 4.8, STEEL, top=False, bottom=False)
    # Trellised terrace beneath the largest board.
    m.box(0, 95.9, LEVEL, 49.2, 5.4, 3.1, SHADE, top=DECK, bottom=False)
    for y in (94.4, 98.2, 102.8, 107, 110.6):
        m.box(0, y, 18.7, 50, .3, .4, STEEL)
    for i in range(18 if m.detail else 5):
        x = -24.6+i*49.2/(17 if m.detail else 4)
        m.box(x, 102.5, 18.65, .22, 16.4, .32, STEEL)
    if m.detail:
        for i in range(8):
            for y in (94.4, 107):
                m.box(-24.6+i*7.03, y, LEVEL, .32, .32, 6.4, STEEL, top=False, bottom=False)
    scoreboard(m, (-25.5, 99), (25.5, 99), 22.3, 38.2, LEVEL, 2.4)


def south_end(m):
    tan = "c3b299"
    roof = "9c8876"
    main = [(-26.4, -112), (-18, -112), (-18, -119.6), (18, -119.6), (18, -112), (26.4, -112),
            (26.4, -94.3), (-26.4, -94.3)]
    m.prism(main, -3, 28.2, tan, roof)
    wing = [(-18, -119.6), (-18, -136), (-32, -136), (-33.7, -148), (-28, -151.8), (-18.5, -154.8),
            (0, -157), (18.5, -154.8), (28, -151.8), (33, -148), (31.5, -136), (18, -136), (18, -119.6)]
    m.prism(wing, -4, 16.1, tan, "b9b0a2")
    # Mechanical screens and the central roof house.
    for x, y, w, d, h in ((-15, -99.3, 20, 7.8, 4), (16, -99.3, 14.4, 7.8, 4), (.6, -98.8, 10.7, 9, 7),
                          (-12.1, -108.2, 11.2, 8.4, 3.9)):
        m.box(x, y, 28.2, w, d, h, STEEL if h < 5 else tan, top="bcb8ae", bottom=False)
    # Recessed bands wrap the office wing. A few rooms remain occupied.
    for i, (a, b) in enumerate(edges(main)):
        w = m.wall(a, b)
        for j, z in enumerate((14.4, 18.7, 23)):
            if i == 6 or (w.length < 9 and not m.detail):
                continue
            w.panel(w.length/2, z, w.length-1.2, 2.3, glass("41505a"), .05)
            for k in range(int(w.length/3.6)):
                if (k*5+j*3+i) % 9 in (1, 5):
                    w.panel(2.4+k*3.6, z+.15, 2.5, 2, window("e6bd80"), .1)
    for i, (a, b) in enumerate(list(edges(wing))[1:-2]):
        w = m.wall(a, b)
        for j, z in enumerate((4, 9)):
            w.panel(w.length/2, z, w.length-1, 2.8, glass("41505a"), .05)
            for k in range(int(w.length/4.2)):
                if (k*3+j*4+i) % 8 in (1, 6):
                    w.panel(2.3+k*4.2, z+.2, 2.6, 2.4, window("e6bd80"), .1)
    # Solar rows curve around a plain round court on the lower roof.
    n = 9 if m.detail else 5
    for i in range(n):
        y = -123-(i+.5)*30/n
        half = 15.7 if y > -137 else (30 if y > -149 else 22)
        for s in (-1, 1):
            r = 7.4
            gap = (r*r-(y+138)**2)**.5 if abs(y+138) < r else 1
            m.box(s*(half+gap)/2, y, 16.4, half-gap, 1.75 if m.detail else 2.7, .3, "465059", bottom=False)
    m.column(0, -138, 16.1, 5.7, .25, "d5c3a4", 20)
    # Two angled video boards complete the south skyline.
    for s in (-1, 1):
        a, b = (s*31, -99.4), (s*45.5, -94.7)
        if s < 0:
            a, b = b, a
        scoreboard(m, b, a, 21.5, 33.4, LEVEL, 1.4)
        m.box(s*40, -103.6, LEVEL, 12.5, 6.6, 5.7, STEEL, s*.32, top="b6b2a8", bottom=False)


def pavilions(m):
    for plan in ([(-95.3, 66.1), (-82.6, 61.9), (-76.8, 79.3), (-89.5, 83.5)],
                 [(-75.3, 101.6), (-68.1, 92.1), (-50.3, 105.5), (-57.4, 115)],
                 [(71.7, 87.1), (79.4, 70.5), (100.9, 80.5), (93.2, 97)]):
        m.prism(plan, 5, 16.1, "a08a73", "978270")
        x, y = [sum(p)/4 for p in zip(*plan)]
        for w in m.walls(plan):
            k = max(2, round(w.length/4))
            for i in range(k):
                if m.detail or i % 3 == 1:
                    w.panel((i+.5)*w.length/k, LEVEL+.3, 2.5, 2.4,
                            window("e8b566") if i % 3 == 1 else "49443e")
        if m.detail:
            m.box(x, y, 16.1, 4.2, 3, 1.1, metal("a5a6a1"), .4)


def build(m):
    field(m)
    side = lower_bowl(m)
    concourse(m, side)
    west(m)
    east(m)
    north_end(m)
    south_end(m)
    pavilions(m)
    for x, y, top in ((-70.2, -86.8, 44.1), (67.9, -91.3, 42.2),
                      (-84.6, 87.8, 49), (97.2, 90.7, 49)):
        mast(m, x, y, top)
    # Pools of working light over the grass, balanced from both sides.
    for x in (-19, 19):
        for y in (-38, 0, 38):
            m.light(x, y, 1, 30, "77786a", False)
