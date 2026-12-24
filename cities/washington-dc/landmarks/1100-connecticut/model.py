"""1100 Connecticut Avenue, a stone office block on the L Street corner.

An oblong wing follows Connecticut Avenue and ends in a sloped glass storey.
A taller service wing behind it squares up to L Street.
"""
from math import atan2
from art import curtain, glass, lit, metal, warm

PLACE = dict(
    name="1100 Connecticut Avenue",
    at=[-77.0406479, 38.904058],
    angle=0,
    group="building",
    detail=62,
    replace=[[-1, 2, 9, 9]],
    view=[0, 1, 20, 18.15, 58, -47],
)

stone = "d0c8bb"
smooth = "ddd5c7"
coping = "e9e5dc"
plinth = "6d6862"
shade = glass("35434d")
room = [warm("3b4749"), warm("38454f"), warm("414846")]
shop = curtain("4c6069")
slope = glass("3d505c")
bronze = metal("6d5a4b")
steel = metal("aeb6b8")
gravel = "c6b596"
paver = "aba69c"
pit = "3c454c"

# The corner of the avenue wing on L Street, and its two surveyed directions.
AX, AY = 2.42, -19.95
UX, UY = .9133, .4072
WIDE, LONG = 22.47, 38.93
TURN = atan2(UY, UX)

EAVE = 36.4      # stone front on the avenue
ROOF = 39.75     # avenue wing
STEP = 40.15     # west wing, street front
HIGH = 44.05     # west wing, set back
WELL = 41.3


def at(u, v):
    return AX + u*UX - v*UY, AY + u*UY + v*UX


def block(u, v, w, d):
    """Counterclockwise outline from minimum u and v."""
    return [at(u, v), at(u+w, v), at(u+w, v+d), at(u, v+d)]


def occupied(face, floor, bay):
    """Scattered late workers. Identical at both levels of detail."""
    return (floor*37 + bay*23 + face*41 + (floor*bay*7) % 19) % 100 < 19


def front(m, w, bays, z, top, floors, face, shift=0):
    """Dark window bands, crossed by projecting stone piers."""
    rise = (top-z)/floors
    step = w.length/bays
    pier = step*.27
    for j in range(floors):
        a = z + j*rise + .3*rise
        w.panel(w.length/2, a, w.length-pier, .58*rise, shade, .05)
        for k in range(bays):
            if occupied(face, j, k+shift):
                w.panel(step*(k+.5), a+.05, step-pier-.1, .58*rise-.1,
                        room[(j+2*k+face) % 3], .1)
            if m.detail:
                w.panel(step*(k+.5), a, .08, .58*rise, bronze, .14)
        if m.detail:
            w.panel(w.length/2, a-.13, w.length-pier, .13, coping, .13)
    for k in range(bays+1):
        s = min(max(step*k, pier/2), w.length-pier/2)
        if m.detail:
            w.model.sides(*pier_ring(w, s, pier), smooth)
        else:
            w.panel(s, 0, pier, top-.02, smooth, .17)


def pier_ring(w, s, pier):
    ring = [w.xy(s-pier/2, 0), w.xy(s-pier/2, .24), w.xy(s+pier/2, .24), w.xy(s+pier/2, 0)]
    return ring, 0, ring, w.top


def street(m, w, bays, skip=()):
    """Shopfronts between the piers, under one blank stone fascia."""
    step = w.length/bays
    for k in range(bays):
        if k in skip:
            continue
        s, size = step*(k+.5), step*.73
        w.panel(s, .5, size, 3.35, shop, .06)
        w.panel(s, 0, size, .5, plinth, .08)
        if m.detail:
            w.panel(s, 3.05, size, .1, bronze, .1)
            w.panel(s-size*.17, .5, .08, 3.35, bronze, .11)
    w.box(w.length/2, 4.2, w.length+.5, .34, .5, coping, .17)


def rim(m, ring, z, height=.32, width=.42, tint=coping):
    """Raised coping. The outside face continues the wall."""
    for w in m.walls(ring):
        w.box(w.length/2, z, w.length, width, height, tint, -width/2)


def pit_wall(m, ring, low, top):
    """Inner faces of a sunken plant court."""
    m.sides(ring[::-1], low, ring[::-1], top, pit)
    m.cap(ring, low, pit)


def cooler(m, u, v, w, d, z, height):
    """One boxed cooling tower with a recessed fan."""
    x, y = at(u, v)
    m.box(x, y, z, w, d, height, steel, TURN, bottom=False)
    if not m.detail:
        return
    r = min(w, d)*.4
    m.column(x, y, z+height, r, .22, "4b565c", 14)
    m.column(x, y, z+height+.22, r*.25, .1, coping, 8)
    for i in range(3):
        a = TURN + i*1.047
        m.box(x, y, z+height+.225, 1.7*r, .16, .05, coping, a, bottom=False)


def flue(m, x, y, z, r, height):
    n = 10 if m.detail else 6
    m.column(x, y, z, r*.62, height-.5, steel, n, cap=False)
    m.lathe(x, y, [(r*.62, z+height-.62), (r, z+height-.5), (r*.8, z+height-.12), (0, z+height)],
            coping, n)


def avenue_wing(m):
    plan = block(0, 0, WIDE, LONG)
    m.prism(plan, -2, EAVE, stone, coping)
    south, east, north, west = m.walls(plan)
    for w in (south, east, north, west):
        w.top = EAVE-.55
    front(m, south, 7, 4.9, EAVE-.55, 10, 1)
    front(m, east, 13, 4.9, EAVE-.55, 10, 2)
    front(m, north, 7, 4.9, EAVE-.55, 10, 3)
    # Only this part of the rear wall clears the west wing.
    rear = m.wall(at(0, LONG), at(0, 28.9))
    rear.top = EAVE-.55
    front(m, rear, 3, 4.9, EAVE-.55, 10, 4)
    street(m, south, 7)
    street(m, east, 13, skip=(8,))
    for w in (south, east, north):
        w.box(w.length/2, EAVE-.55, w.length+.5, .5, .6, coping, 0)

    # Sloped glass wraps the three open sides of the last storey.
    foot = [at(0, 1.25), at(WIDE-1.25, 1.25), at(WIDE-1.25, LONG-1.25), at(0, LONG-1.25)]
    head = [at(0, 3), at(WIDE-3, 3), at(WIDE-3, LONG-3), at(0, LONG-3)]
    low, high = EAVE+.05, ROOF-.3
    m.sides(foot, low, head, high, slope)
    ribs = (14, 26, 14)
    for i, n in enumerate(ribs):
        a, b, c, d = foot[i], foot[i+1], head[i], head[i+1]
        for k in range(n+1):
            if not m.detail and k not in (0, n):
                continue
            t = k/n
            p = [a[j]+(b[j]-a[j])*t for j in (0, 1)]
            q = [c[j]+(d[j]-c[j])*t for j in (0, 1)]
            m.beam((*p, low+.03), (*q, high+.03), .065, steel, 3)
        # Individual lit studios behind the slope.
        cells = (14, 26, 14)[i]
        for k in range(cells):
            if not occupied(i+5, 11, k):
                continue
            e, f = (k+.12)/cells, (k+.88)/cells
            w1, w2 = m.wall(a, b), m.wall(c, d)
            pts = []
            for s, h in ((e, .14), (f, .14), (f, .66), (e, .66)):
                x1, y1 = w1.xy(s*w1.length, .06)
                x2, y2 = w2.xy(s*w2.length, .06)
                pts.append((x1+(x2-x1)*h, y1+(y2-y1)*h, low+(high-low)*h+.04))
            m.quad(*pts, room[k % 3])
    m.prism(head, high, ROOF, coping, paver)
    rim(m, head, ROOF)
    m.cap([at(1.7, 4.9), at(WIDE-4.8, 4.9), at(WIDE-4.8, LONG-4.8), at(1.7, LONG-4.8)],
          ROOF+.06, gravel)
    for u, v in ((15.2, 27.2), (15.2, 10.4)):
        flue(m, *at(u, v), ROOF, .52, .95)
    m.box(*at(5.3, 28.6), ROOF, 1.05, 1.9, .85, steel, TURN, bottom=False)
    if m.detail:
        for v in (27.2, 30):
            m.box(*at(5.3, v), ROOF, 1.2, .5, .5, coping, TURN, bottom=False)


def west_wing(m):
    body = [(-21.17, -15.92), (.72, -15.92), at(.3, 28.9), (-21.27, 1.26)]
    m.prism(body, -2, STEP, stone, paver)
    south, _, north, _ = m.walls(body)
    south.top = STEP-.55
    north.top = STEP-.55
    front(m, south, 7, 4.9, STEP-.55, 11, 7)
    front(m, north, 5, 4.9, STEP-.55, 11, 8)
    for w in (south, north):
        w.box(w.length/2, STEP-.55, w.length, .4, .6, coping, .05)
    # Vehicle bays under the L Street front, then the small lobby.
    step = south.length/7
    street(m, south, 7, skip=(0, 1))
    for k in (0, 1):
        south.panel(step*(k+.5), 0, step*.73, 3.9, "30363a", .06)
        if m.detail:
            for z in (.8, 1.6, 2.4, 3.2):
                south.panel(step*(k+.5), z, step*.73, .07, "566067", .1)

    upper = [(-21.2, -14.6), at(-2.75, 6.6), at(3.2, 6.6), at(3.2, 28.9), (-21.25, 1.27)]
    m.sides(upper, ROOF-.1, upper, HIGH, stone)
    wells = [block(-.05, 16.7, 2.8, 2.9), block(-2.2, 12.25, 4.95, 3.7), block(-2.2, 7.1, 4.95, 4.4)]
    m.cap(upper, HIGH, paver, wells)
    rim(m, upper, HIGH, .3, .36)
    for ring in wells:
        pit_wall(m, ring, WELL, HIGH)
    cooler(m, 1.35, 18.15, 1.5, 1.8, WELL, 1.7)
    cooler(m, .3, 14.1, 3.6, 2.3, WELL, 2.1)
    cooler(m, .3, 9.3, 3.6, 2.5, WELL, 2.1)
    m.cap([(-19.4, -13), (-6.6, -13), (-9.4, -5.9), (-7.5, -4.8), (-8.2, -.6),
           (-5.4, .7), (-7, 5.4), (-19.4, -.1)], HIGH+.06, gravel)
    # The fourth tower stands in its own enclosure on the avenue roof.
    out = block(3.2, 9.7, 5.5, 5.7)
    hole = block(3.6, 10.1, 4.7, 4.9)
    m.sides(out, ROOF, out, HIGH-.5, "9d8c79")
    m.cap(out, HIGH-.5, bronze, [hole])
    pit_wall(m, hole, WELL, HIGH-.5)
    cooler(m, 6, 12.5, 2.3, 3.4, WELL, 1.6)
    # Two capped flues set the surveyed high point.
    for x in (-15.3, -11.1):
        flue(m, x, -9.8, HIGH, .46, 46.3-HIGH)
    flue(m, -15.8, .7, HIGH, .42, 1)
    m.box(-14, -4, HIGH, 1.7, 1.5, .8, steel, TURN, bottom=False)
    m.box(-17.3, -9.7, HIGH, 1.6, 1.4, .75, "8f665a", bottom=False)
    m.box(-12.3, -1, HIGH, 1.2, 1.3, .35, steel, TURN, bottom=False)
    # Lift overrun ladder and guard rail along the street edge.
    if m.detail:
        m.rail([(-20.9, -14.3, HIGH+1), (-3.6, -14.3, HIGH+1)], .035, steel, 3)
        for i in range(9):
            x = -20.9+17.3*i/8
            m.beam((x, -14.3, HIGH+.2), (x, -14.3, HIGH+1), .03, steel, 3)


def entrance(m):
    """Glazed canopy over the lobby door on Connecticut Avenue."""
    east = m.wall(at(WIDE, 0), at(WIDE, LONG))
    s, wide, deep, z = 25.45, 5.7, 2.6, 3.72
    east.panel(s, .02, 2.2, 3.5, lit("d8b989"), .07)
    east.panel(s, .02, .08, 3.5, bronze, .12)
    pts = [east.xy(s-wide/2, .24), east.xy(s-wide/2+.45, deep), east.xy(s+wide/2-.45, deep),
           east.xy(s+wide/2, .24)]
    m.prism(pts, z, z+.3, coping, glass("6e8791"), bottom=True)
    if m.detail:
        for t in (.28, .5, .72):
            a, b = s+(t-.5)*wide, s+(t-.5)*(wide-.9)
            m.beam((*east.xy(a, .24), z+.34), (*east.xy(b, deep), z+.34), .06, coping, 4)
        for out in (.95, 1.75):
            m.beam((*east.xy(s-wide/2+.25, out), z+.34),
                   (*east.xy(s+wide/2-.25, out), z+.34), .06, coping, 4)
    m.light(*east.xy(s, 1.5), 3.4, 5.5, "ffcf94")


def build(m):
    avenue_wing(m)
    west_wing(m)
    entrance(m)
