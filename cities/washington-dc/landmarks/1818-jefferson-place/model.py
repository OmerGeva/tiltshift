"""Three-storey brick row house with a deep rear wing and roof terrace."""
from math import cos, sin, pi
from art import brick, glass, warm, metal, clay
from details import sash, shrub

PLACE = dict(
    name="1818 Jefferson Place NW",
    at=[-77.0424992, 38.9062407],
    angle=0,
    group="landmark",
    detail=62,
    replace=[[0.03, 0.2, 5, 28]],
    view=[0, 2, 6.2, 20.1, 48, 207],
)

FRONT = [(-3.02, 3.3), (2.98, 3.3), (2.79, 15.6), (-2.94, 15.52)]
REAR = [(-3.10, -12.9), (3.14, -12.9), (2.98, 3.3), (-3.02, 3.3)]
ALLEY = [(-3.11, -15.10), (3.17, -15.02), (3.14, -12.9), (-3.10, -12.9)]

red = brick("a95a48")
back = brick("b0705a")
trim = "d3c4ad"
white = "d9d7cf"
gravel = "bcb7ab"
deck = "a08d78"
steel = metal("a9b3b5")
dark = [glass("3d4d5a"), glass("465863"), glass("36454f")]
lamp = warm("d9a868")


def tier(m, ring, z, roof, top, paint, surface, coping, skip=()):
    """Walls, coping and roof. Each surface is drawn once."""
    t = .24
    (a, b, c, d) = ring
    inner = [(a[0]+t, a[1]+t), (b[0]-t, b[1]+t), (c[0]-t, c[1]-t), (d[0]+t, d[1]-t)]
    walls = m.walls(ring)
    for i, w in enumerate(walls):
        # An internal wall starts at the adjoining roof.
        low = dict(skip).get(i, z)
        m.quad(w.pt(0, low), w.pt(w.length, low), w.pt(w.length, top), w.pt(0, top), paint)
    m.cap(ring, top, coping, [inner[::-1]])
    m.sides(inner[::-1], roof, inner[::-1], top, coping)
    m.cap(inner, roof, surface)
    return walls


def skylight(m, x, y, z, w, d):
    m.box(x, y, z, w, d, .3, white, bottom=False)
    m.box(x, y, z+.3, w-.22, d-.22, .07, glass("66777f"), bottom=False)


def condenser(m, x, y, z, size=.85, h=.95):
    m.box(x, y, z, size, size, h, "d5d6cf", bottom=False)
    if m.detail:
        m.column(x, y, z+h, size*.37, .05, "444d52", 10)


def build(m):
    front = tier(m, FRONT, -3, 11.3, 11.65, red, gravel, white, {0: 10.55})[2]
    rear = tier(m, REAR, -3, 10.55, 10.95, back, deck, "c9c3b7", {0: 3.9, 2: 10.55})[0]
    alley = tier(m, ALLEY, -3, 3.9, 4.2, back, gravel, "c9c3b7", {2: 3.9})[0]
    mid = front.length/2
    bays = (mid-1.88, mid, mid+1.88)

    # Street front. The same rooms are lit at both detail levels.
    for j, (z, h, arched) in enumerate([(2.2, 2.45, False), (5.55, 2.2, False), (8.5, 1.9, True)]):
        for k, s in enumerate(bays):
            if j == 0 and k == 2:
                continue
            fill = lamp if (j, k) in ((0, 0), (1, 1)) else dark[(j+2*k) % 3]
            sash(front, s, z, 1.02, h, fill, trim, arched=arched)
            if m.detail and not arched:
                front.box(s, z+h+.12, 1.42, .2, .24, trim, .09)
    for s in bays[:2]:
        front.panel(s, .3, 1.0, .85, dark[2], .06)
    if m.detail:
        front.panel(mid, 1.5, front.length, .22, trim, .07)
        for z in (5.16, 8.1):
            front.panel(mid, z, front.length, .15, trim, .06)

    # Entrance and stoop on the west bay.
    door = bays[2]
    front.panel(door, 1.55, 1.36, 3.1, trim, .1)
    front.panel(door, 1.55, 1.0, 2.2, "38493f", .14)
    front.panel(door, 3.86, 1.0, .55, lamp, .14)
    front.box(door, 4.68, 1.75, .5, .24, trim, .25)
    n = 7 if m.detail else 3
    for i in range(n):
        top = 1.5*(1-i/n)
        front.box(door, -.6, 1.5, 1.95/n, top+.6, "b9aa97", 1.95*(i+.5)/n)
    if m.detail:
        for side in (-.72, .72):
            m.beam(front.pt(door+side, 2.4, .1), front.pt(door+side, 1.05, 1.9), .03, "2f3436", 4)
            for t in (.1, 1, 1.9):
                m.beam(front.pt(door+side, 1.5-.72*t, t), front.pt(door+side, 2.475-.75*t, t), .022, "2f3436", 4)
    m.light(*front.pt(door, 3.7, .7), 3.6, "ffc081")

    # Bracketed cornice with a low rounded crest.
    front.box(mid, 10.72, front.length-.02, .3, .42, trim, .15)
    front.box(mid, 11.14, front.length-.02, .7, .3, trim, .35)
    front.box(mid, 11.44, front.length-.02, .82, .21, trim, .41)
    if m.detail:
        for i in range(9):
            front.box(.3+(front.length-.6)*i/8, 10.78, .15, .28, .36, "cdbb9f", .42)
    n = 8 if m.detail else 4
    arc = [(mid+.95*cos(pi*i/n), 11.65+.82*sin(pi*i/n)) for i in range(n+1)]
    for out, order in ((.62, 1), (.2, -1)):
        for p, q in list(zip(arc, arc[1:])):
            tri = [front.pt(mid, 11.65, out), front.pt(*p, out), front.pt(*q, out)]
            m.tri(*tri[::order], trim)
    for p, q in zip(arc, arc[1:]):
        m.quad(front.pt(*p, .62), front.pt(*p, .2), front.pt(*q, .2), front.pt(*q, .62), white)

    # Rear windows overlook the low alley extension.
    for j, z in enumerate((4.95, 7.95)):
        for k, s in enumerate((1.15, 3.12, 5.09)):
            fill = lamp if (j, k) == (1, 0) else dark[(j+k) % 3]
            sash(rear, s, z, 1.0, 1.75, fill, trim, arched=False)
    alley.panel(2.15, -.75, 2.9, 2.75, "7d8584", .06)
    alley.panel(5.05, -.75, 1.0, 2.35, "4a5557", .06)
    if m.detail:
        for i in range(1, 5):
            alley.panel(2.15, -.75+.55*i, 2.9, .05, "656e6e", .09)

    # Front roof.
    skylight(m, -1.6, 10.4, 11.3, 1.3, 1.3)
    skylight(m, 1.55, 10.2, 11.3, 1.1, 1.2)
    condenser(m, 1.0, 11.9, 11.3)
    m.box(2.55, 9.4, 11.3, .56, 1.3, 3.65, red, bottom=False)
    m.box(2.55, 9.4, 14.95, .66, 1.42, .14, trim)
    for y in (9.05, 9.75):
        m.column(2.55, y, 15.09, .15, .2, clay("b56b4c"), 7)
    if m.detail:
        m.box(.5, 10.7, 11.3, .9, .35, .5, white, bottom=False)
        m.column(1.9, 6, 11.3, .23, .6, steel, 8)
        m.column(1.9, 6, 11.9, .34, .14, steel, 8)
        m.column(-2.5, 6.4, 11.3, .06, .9, steel, 6)

    # Terrace stair enclosure, skylights, cooling units and planting.
    m.box(-1.5, 2.2, 10.55, 2.55, 1.8, 2.15, "ddd9cd", bottom=False, top=white)
    m.box(1.45, 2.45, 10.55, 1.9, 1.05, .3, "8f9490", bottom=False)
    condenser(m, .98, 2.45, 10.85, .8, .8)
    condenser(m, 1.92, 2.45, 10.85, .8, .8)
    skylight(m, -1.75, -.1, 10.55, 1.8, 1.7)
    skylight(m, 1.6, -.1, 10.55, 1.5, 1.8)
    pots = [(-2.35, -7.6), (2.3, -7.6), (-2.35, -10.7), (2.3, -10.7)]
    for i, (x, y) in enumerate(pots):
        m.column(x, y, 10.55, .3, .5, clay("a9694c"), 8 if m.detail else 5, .4)
        if m.detail:
            shrub(m, x, y, 11.05, .42, "6f8f55", 7)
    if m.detail:
        m.box(-1.5, 1.28, 10.55, .85, .06, 1.95, "5a6668")
        m.column(-.5, -5.4, 10.55, .07, .72, steel, 6)
        m.column(-.5, -5.4, 11.27, .62, .06, "d8d5cb", 12)
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            m.box(-.5+dx, -5.4+dy, 10.55, .42, .42, .45, "59636a")
    # A light metal guard on the open sides of the terrace.
    path = [(3.01, 1.2), (3.02, -12.78), (-2.98, -12.78), (-2.92, 1.2)]
    m.rail([(*p, 11.6) for p in path], .035, "4a5254", 4)
    if m.detail:
        for a, b in zip(path, path[1:]):
            w = m.wall(a, b)
            n = max(2, round(w.length/1.5))
            for i in range(n):
                m.beam(w.pt(w.length*i/n, 10.95), w.pt(w.length*i/n, 11.6), .025, "4a5254", 4)
