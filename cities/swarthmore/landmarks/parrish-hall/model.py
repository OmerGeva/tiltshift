"""Swarthmore's long granite hall: a domed mansard centre between two smaller ones.

Local +X runs along the building toward its north-east end, -Y is the front.
Plan and roof levels come from USGS lidar. Openings and mouldings are drawn by eye.
"""
from art import rectangle, circle, glass, warm, ashlar, shingle
from architecture import pillar, steps
from details import flag, hip

PLACE = dict(
    name="Parrish Hall",
    at=[-75.3541671, 39.9051676],
    angle=35.8,
    group="attraction",
    detail=62,
    replace=[],
    view=[0, 0, 11, 18.55, 57, -20],
)

STONE = ashlar("aaa49b")
BELT = "bdb7ad"
PLINTH = "a39e97"
WHITE = "f0eee7"
SHADE = "d9d8d2"
SLATE = shingle("7d838f")
DECK = "c3c7c8"
DARK = glass("39444f")
LAMP = (warm("6d5b47"), warm("5f5145"), warm("75644c"))
BASE = -1.7
EAVE = 12.8
PAV = 46.7


def pane(seed):
    """A sparse, repeatable scatter of occupied rooms, the same at both levels."""
    k = (seed*7919+seed*seed*31+17) % 101
    return LAMP[k % 3] if k < 23 else DARK


def opening(w, s, z, width, h, seed, arched=False):
    m, fill = w.model, pane(seed)
    if not m.detail:
        w.panel(s, z, width+.12, h, fill, .07)
        return
    draw = (lambda *a: w.arch(*a, n=6)) if arched else w.panel
    draw(s, z-.12, width+.34, h+.29, WHITE, .05)
    draw(s, z, width, h, fill, .09)
    w.panel(s, z+h*.49, width, .1, WHITE, .12)
    w.panel(s, z, .07, h*(.86 if arched else 1), WHITE, .12)
    w.box(s, z-.3, width+.5, .22, .17, BELT, .1)


def windows(w, at, rows, seed):
    """Rows are (sill, height, width, arched)."""
    for j, (z, h, width, arched) in enumerate(rows):
        for i, s in enumerate(at):
            opening(w, s, z, width, h, seed+i*13+j*37, arched)


def even(a, b, n):
    return [a+(b-a)*(i+.5)/n for i in range(n)]


def along_y(wall, v):
    """Distance along a side wall at a local Y coordinate."""
    return (v-wall.a[1])*wall.sn


def along_x(wall, u):
    return (u-wall.a[0])*wall.cs


def cornice(m, x, y, w, d, z, h=.62, out=.5, blocks=True):
    m.prism(rectangle(x, y, w+out, d+out), z-h, z-h*.45, SHADE, cap=False, bottom=True)
    m.prism(rectangle(x, y, w+2*out, d+2*out), z-h*.45, z, WHITE, bottom=True)
    if m.detail and blocks:
        for e in m.walls(rectangle(x, y, w, d)):
            for s in even(0, e.length, round(e.length/1.15)):
                e.box(s, z-h*.98, .26, out*.8, h*.5, WHITE, out*.45)


def dormer(w, s, z, width, h, rise, depth, seed, count=1, out=0):
    """White gabled dormer. Depth goes back into the slate."""
    m, P = w.model, w.pt
    a, b, back = s-width/2, s+width/2, out-depth
    m.quad(P(a, z, out), P(b, z, out), P(b, z+h, out), P(a, z+h, out), WHITE)
    m.quad(P(a, z, back), P(a, z, out), P(a, z+h, out), P(a, z+h, back), SHADE)
    m.quad(P(b, z, out), P(b, z, back), P(b, z+h, back), P(b, z+h, out), SHADE)
    o, f, top = .24, out+.28, z+h+rise
    m.tri(P(a-o, z+h, f), P(b+o, z+h, f), P(s, top, f), WHITE)
    m.quad(P(a-o, z+h, out), P(b+o, z+h, out), P(b+o, z+h, f), P(a-o, z+h, f), WHITE)
    m.quad(P(a-o, z+h, back), P(a-o, z+h, f), P(s, top, f), P(s, top, back), SLATE)
    m.quad(P(b+o, z+h, f), P(b+o, z+h, back), P(s, top, back), P(s, top, f), SLATE)
    if m.detail:
        w.box(s, z+h-.13, width+.42, .3, .15, WHITE, out+.16)
        m.tri(P(a+.25, z+h+.13, f+.03), P(b-.25, z+h+.13, f+.03),
              P(s, top-.24, f+.03), SHADE)
    size = min(.95, width/count*.62)
    for i, q in enumerate(even(a+.12, b-.12, count)):
        w.panel(q, z+h*.14, size, h*.7, pane(seed+i*5), out+.05)
        if m.detail:
            w.panel(q, z+h*.48, size, .08, WHITE, out+.08)


def chimney(m, x, y, z, top, w=1.0, d=1.5):
    m.box(x, y, z, w, d, top-.35-z, STONE, top=False, bottom=False)
    m.box(x, y, top-.35, w+.26, d+.26, .35, "77736f")


def curved_roof(m, x, y, profile, dy=0):
    """Convex slate mansard with the broad white hips seen on all three pavilions."""
    if not m.detail:
        profile = profile[::2] + ([] if len(profile) % 2 else profile[-1:])
    rings = [(rectangle(x, y, 2*r, 2*(r+dy)), z) for r, z in profile]
    t, o = .62, .09
    for (a, z0), (b, z1) in zip(rings, rings[1:]):
        m.sides(a, z0, b, z1, SLATE)
        for p, q in zip(a, b):
            sx, sy = (1 if p[0] > x else -1), (1 if p[1] > y else -1)
            low, high = [(c[0]+sx*o, c[1]+sy*o, z+o) for c, z in ((p, z0), (q, z1))]
            for ax, ay, flip in ((sx*t, 0, sx*sy > 0), (0, sy*t, sx*sy < 0)):
                face = ((low[0]-ax, low[1]-ay, low[2]), low, high,
                        (high[0]-ax, high[1]-ay, high[2]))
                m.quad(*(face[::-1] if flip else face), WHITE)


def balustrade(m, x, y, z, r, h, n, flare=.25):
    """A flared white railing of thin posts, kept as a rim and posts from afar."""
    sides = 4 if m.detail else 3
    top = circle(x, y, r+flare, n)
    m.edge(top, z+h, .09, WHITE, sides)
    for i, (p, q) in enumerate(zip(circle(x, y, r, n), top)):
        if m.detail or i % 2 == 0:
            m.beam((*p, z), (*q, z+h+.12), .07, WHITE, sides)
    if m.detail:
        k = n*3
        for i, (p, q) in enumerate(zip(circle(x, y, r, k), circle(x, y, r+flare, k))):
            if i % 3:
                m.beam((*p, z), (*q, z+h), .035, WHITE, 3)


TALL = [(1.35, 2.75, 1.25, True), (5.35, 2.45, 1.2, True), (9.2, 2.15, 1.15, False)]
WING = [(1.35, 2.35, 1.12, False), (5.3, 2.25, 1.12, False), (9.2, 2.05, 1.12, False)]


def stone_block(m, x, y, w, d, top, belts=()):
    """South, east, north and west walls of a rectangular granite block."""
    ring = rectangle(x, y, w, d)
    m.prism(ring, BASE, top, STONE, cap=SLATE)
    if m.detail:
        for e in m.walls(ring):
            for z in belts:
                e.box(e.length/2, z, e.length+.1, .12, .22, BELT, .03)
    return m.walls(ring)


def centre(m):
    y, w, d = -.3, 18.6, 18.6
    s, e, n, west = stone_block(m, 0, y, w, d, 21.2, (6.55, 11.1))
    cornice(m, 0, y, w, d, 16.7, .75, .55)
    cornice(m, 0, y, w, d, 21.6, .85, .55)
    rows = [(1.6, 3.0, 1.35, True), (7.35, 2.75, 1.3, True), (12.1, 2.75, 1.25, False)]
    upper = [(17.35, 2.15, 1.25, False)]
    windows(s, even(.9, 17.7, 5), rows[1:], 3)
    windows(s, [2.6, 5.9, 12.7, 16], rows[:1], 77)
    windows(s, even(.9, 17.7, 5), upper, 151)
    # Behind the front bay the lower storeys join the wings.
    for wall, front, seed in ((e, 2.4, 211), (west, w-2.4, 257)):
        windows(wall, [front], rows, seed)
        windows(wall, even(1, 17.6, 5), upper, seed+90)
    curved_roof(m, 0, y, [(9.1, 21.6), (8.8, 22.9), (8.3, 23.9), (7.7, 24.8),
                          (6.9, 25.6), (5.9, 26.5), (5, 27.1), (3.2, 27.8)])
    for i, wall in enumerate((s, e, west)):
        dormer(wall, 9.3, 21.65, 3.3, 3.15, 1.35, 3.5, 311+i*9, 2, -.35)
    for side in (-1, 1):
        chimney(m, side*8.9, -3.7, 21.6, 27.8, .95, 1.6)
    # Lantern deck, railing and the two masts.
    k = 24 if m.detail else 16
    m.column(0, y, 27.4, 3.55, .7, WHITE, k)
    m.column(0, y, 28.1, 3.2, 1.55, SHADE, k)
    m.column(0, y, 29.65, 3.5, .45, WHITE, k, cap=DECK)
    balustrade(m, 0, y, 30.1, 3.0, .85, k)
    flag(m, -.3, 0, 30.1, 6.0, .62)
    m.column(0, -2.5, 30.1, .09, 5.85, "aab0b2", 6 if m.detail else 4, .05)
    if m.detail:
        for z, r in ((33.1, .75), (35.0, .55)):
            m.beam((-r, -2.5, z), (r, -2.5, z), .045, "aab0b2", 4)
    entrance(m, s)


def entrance(m, w):
    """Full-width white porch with the pedimented bay over the front steps."""
    P, c, floor = w.pt, w.length/2, .62
    w.box(c, BASE, 19.6, 4, floor-BASE, PLINTH, 2)
    w.box(c, BASE, 6, 1.0, floor-BASE, PLINTH, 4.5)
    w.box(c, 5.0, 19.8, 4.1, .8, WHITE, 2.05)
    w.box(c, 5.8, 20.3, 4.4, .4, SHADE, 2.2, top=DECK)
    w.box(c, 5.0, 5.8, 1.1, .8, WHITE, 4.55)
    w.box(c, 5.8, 6.3, 1.3, .3, SHADE, 4.7)
    a, b, peak = c-3.15, c+3.15, 7.65
    m.tri(P(a, 6.1, 5.3), P(b, 6.1, 5.3), P(c, peak, 5.3), WHITE)
    m.quad(P(a, 6.1, 1.5), P(a, 6.1, 5.36), P(c, peak, 5.36), P(c, peak, 1.5), SLATE)
    m.quad(P(b, 6.1, 5.36), P(b, 6.1, 1.5), P(c, peak, 1.5), P(c, peak, 5.36), SLATE)
    if m.detail:
        m.rail([P(a, 6.16, 5.36), P(c, peak+.03, 5.36), P(b, 6.16, 5.36)], .1, WHITE, 4)
        for q in even(c-9.6, c+9.6, 16):
            if abs(q-c) > 3.3:
                w.panel(q, 5.2, .82, .42, SHADE, 4.13)
    posts = [(side*q, 3.6) for side in (-1, 1) for q in (9.4, 7.0, 6.1)]
    posts += [(side*q, 4.65) for side in (-1, 1) for q in (2.55, 1.75)]
    for q, out in posts:
        pillar(m, *w.xy(c+q, out), floor, 5.0-floor, .36, WHITE, WHITE, n=10)
    w.arch(c, floor, 2.5, 3.75, WHITE, .12)
    w.arch(c, floor, 1.95, 3.4, LAMP[1], .16)
    if m.detail:
        w.panel(c, floor, .12, 2.4, WHITE, .2)
        w.panel(c, floor+2.35, 1.95, .14, WHITE, .2)
    steps(w, c, floor, 3.3, 1.7, 1.05, "b5b0a7", count=6, out=5, base=BASE, rails=.4)
    m.light(*w.xy(c, 2.6), 4.4, 8, "ffc27a")
    for side in (-1, 1):
        m.light(*w.xy(c+side*6.4, 2.4), 4.5, 6, "ffc27a")


def wing(m, side):
    """Three stone storeys, paired dormers and the flat link next to the centre."""
    y, d, x0, x1 = 2.45, 14.1, 14.6, 40.6
    mid, length, z, rise = side*(x0+x1)/2, x1-x0, EAVE+.15, 17.05
    s, _, n, _ = stone_block(m, mid, y, length, d, EAVE, (4.6, 8.6))
    cornice(m, mid, y, length, d, z, .55, .36, False)
    a, b = sorted((side*x0, side*(x1+1.5)))
    lo, hi = y-d/2-.36, y+d/2+.36
    m.quad((a, lo, z), (b, lo, z), (b, y, rise), (a, y, rise), SLATE)
    m.quad((b, hi, z), (a, hi, z), (a, y, rise), (b, y, rise), SLATE)
    end = [(side*x0, hi, z), (side*x0, lo, z), (side*x0, y, rise)]
    m.tri(*(end if side > 0 else end[::-1]), SLATE)
    front, back = [37, 30.4, 23.8, 17.1], [36.9, 30.2, 23.8]
    for wall, places, seed in ((s, front, 401), (n, back, 457)):
        for i, u in enumerate(places):
            dormer(wall, along_x(wall, side*u), 13.0, 2.7, 2.35, 1.4, 6.2,
                   seed+i*11+side*3, 2, -.25)
        at = [along_x(wall, side*(x0+1.75+3.43*i)) for i in range(7)]
        windows(wall, at, WING, seed+100+side*23)
    # Link: a slight forward projection with a steep slate face and a flat roof.
    lx, lw = side*11.95, 5.3
    ls, _, ln, _ = stone_block(m, lx, y, lw, d+.6, EAVE, (4.6, 8.6))
    cornice(m, lx, y, lw, d+.6, z, .55, .36, False)
    m.prism(rectangle(lx, y, lw, d+.9), z, 16.6, SLATE, cap=DECK,
            roof=rectangle(lx, y, lw, d-.9))
    windows(ls, [1.35, 2.65, 3.95], [(v, h, .8, True) for v, h, *_ in WING], 601+side*7)
    windows(ln, [1.35, 3.95], WING, 641+side*7)
    dormer(ls, 2.65, 13.0, 1.4, 2.0, .75, 1.6, 677+side, 1, -.1)
    # The level deck continues farther along the rear slope.
    m.prism(rectangle(side*17.75, 6.0, 6.4, 7.2), z, 16.6, SLATE, cap=DECK,
            roof=rectangle(side*17.75, 5.7, 6.4, 6.4))
    unit = (-17.2, 4.7, 16.6, 4.0, 1.7, 2.1) if side < 0 else (16.1, 4.8, 16.6, 1.6, 1.4, 1.95)
    m.box(*unit, "9fa5a8", bottom=False)


def pavilion(m, side):
    x, y, w, d = side*PAV, .25, 12.8, 14.7
    s, e, n, west = stone_block(m, x, y, w, d, EAVE, (4.6, 8.6))
    cornice(m, x, y, w, d, 13.0, .7, .5)
    outer = e if side > 0 else west
    c = w/2
    windows(s, [c-4.3, c+4.3], TALL, 701+side*19)
    windows(s, [c-.85, c+.85], [(z, h, .95, a) for z, h, _, a in TALL[1:]], 731+side*19)
    windows(outer, even(.6, d-.4, 4), TALL, 761+side*19)
    # White attic band under a convex roof and a metal cap.
    m.prism(rectangle(x, y, w+.15, d+.15), 13.0, 14.25, WHITE, cap=SHADE)
    curved_roof(m, x, .4, [(6.35, 14.25), (6.25, 15.4), (6.05, 16.5), (5.8, 17.5),
                           (5.35, 18.4), (4.5, 19.2)], .75)
    m.prism(rectangle(x, .4, 9.05, 10.55), 19.2, 19.95, "d3d6d5",
            roof=rectangle(x, .2, 3.6, 3.6))
    m.column(x, .1, 19.7, 1.75, 1.15, WHITE, 16 if m.detail else 10)
    m.column(x, .1, 20.85, 1.95, .25, SHADE, 16 if m.detail else 10, cap=DECK)
    balustrade(m, x, .1, 21.1, 1.7, .8, 12, .15)
    m.column(x, .1, 21.1, .75, .85, WHITE, 8, .5)
    m.column(x, .1, 21.95, .07, .85, WHITE, 5, .03)
    dormer(s, c, 13.05, 3.2, 2.5, 1.35, 2.6, 801+side, 2, .12)
    for i, q in enumerate((c-4.3, c+4.3)):
        dormer(s, q, 13.05, 1.5, 2.35, .85, 2, 811+i*9+side*5, 1, .1)
    dormer(outer, along_y(outer, 1.2), 13.05, 3.0, 2.6, 1.4, 2.6, 821+side*3, 2, .12)
    for i, v in enumerate((-5.3, 6.1)):
        dormer(outer, along_y(outer, v), 13.05, 1.4, 2.35, .8, 2, 831+i*9+side*3, 1, .1)
    if m.detail:
        # Round vents near the crown of the front slope.
        for q in (-2.1, 2.1):
            m.ellipsoid(x+q, -6.05, 17.75, .42, .4, .45, WHITE, 8, 4)
    chimney(m, side*52.85, -2.8, 13, 20.2, .9, 1.5)
    chimney(m, side*39.95, -4.5, 12, 20.1, .9, 1.4)
    porch(m, s)
    return_wing(m, side)


def porch(m, w):
    c, floor = w.length/2, .35
    w.box(c, BASE, 4.9, 3.6, floor-BASE, PLINTH, 1.8)
    w.box(c, 4.1, 4.7, 3.55, .7, WHITE, 1.77)
    w.box(c, 4.8, 5.3, 3.9, .32, SHADE, 1.95, top=DECK)
    for side in (-1, 1):
        for q, out in ((2.0, 3.2), (1.45, 3.2), (2.0, .4)):
            pillar(m, *w.xy(c+side*q, out), floor, 4.1-floor, .22, WHITE, WHITE)
    w.arch(c, floor, 1.75, 3.2, WHITE, .12)
    w.arch(c, floor, 1.35, 2.95, glass("315447"), .16)
    steps(w, c, floor, 2.4, .9, .75, "b5b0a7", count=4, out=3.6, base=BASE)
    m.light(*w.xy(c, 1.9), 3.6, 5, "ffc27a")


def return_wing(m, side):
    x, y0, y1, w = side*PAV, 7.6, 21.5, 12.9
    y, d = (y0+y1)/2, y1-y0
    _, e, n, west = stone_block(m, x, y, w, d, EAVE, (4.6, 8.6))
    z, h, r, far = EAVE+.15, 17.0, w/2+.36, y1+.36
    cornice(m, x, y, w, d, z, .55, .36, False)
    outer, inner = (e, west) if side > 0 else (west, e)
    p, q = (x, y0-1, h), (x, far-4.9, h)
    m.quad((x+r, y0, z), (x+r, far, z), q, p, SLATE)
    m.quad((x-r, far, z), (x-r, y0, z), p, q, SLATE)
    m.tri((x+r, far, z), (x-r, far, z), q, SLATE)
    for i, v in enumerate((11.0, 16.6)):
        dormer(outer, along_y(outer, v), 13.0, 2.7, 2.35, 1.4, 5.5, 901+i*7+side, 2, -.2)
    dormer(inner, along_y(inner, 12.3), 13.0, 2.7, 1.9, 1.2, 5, 921+side, 2, -.2)
    dormer(n, w/2, 13.0, 2.7, 1.85, 1.1, 4, 931+side, 2, -.2)
    windows(outer, even(.4, d-.5, 4), WING, 941+side*11)
    windows(n, even(.5, w-.5, 4), WING, 971+side*11)
    windows(inner, [along_y(inner, v) for v in (11.3, 14.4)], WING, 991+side*11)
    # Square stone stair tower with a slate pyramid.
    tx, ty = side*37.75, 18.9
    walls = stone_block(m, tx, ty, 5.2, 5.0, 15.7)
    m.box(tx, ty, 15.45, 5.5, 5.3, .26, WHITE)
    hip(m, tx, ty, 15.71, 5.9, 5.7, 3.2, SLATE, ridge=.2)
    slits = [(z, 1.9, 1, False) for z in (3.4, 7.4, 11.3)]
    for i, wall in enumerate((walls[0], walls[2])):
        windows(wall, [wall.length/2], slits, 1013+side+i*8)


def rear(m):
    """The old rear block, its lower northern hall and the west lean-to."""
    y0, y1, w = 9, 24.9, 18.0
    _, e, n, west = stone_block(m, 0, (y0+y1)/2, w, y1-y0, 16.4, (4.9, 9.2))
    cornice(m, 0, (y0+y1)/2, w, y1-y0, 16.6, .55, .38, False)
    r, z, top, far, near = w/2+.38, 16.6, 22.5, y1+.38, y0-.8
    m.quad((r, near, z), (r, far, z), (0, far, top), (0, near, top), SLATE)
    m.quad((-r, far, z), (-r, near, z), (0, near, top), (0, far, top), SLATE)
    m.tri((r, far, z), (-r, far, z), (0, far, top), STONE)
    m.rail([(-r, far, z), (0, far, top), (r, far, z)], .16, WHITE, 4)
    chimney(m, .1, 23.9, 21.5, 25.75, 1.5, 1.3)
    rows = [(1.6, 2.6, 1.2, False), (6.2, 2.5, 1.2, False), (10.5, 2.4, 1.2, False)]
    for wall, seed in ((e, 1103), (west, 1151)):
        for i, v in enumerate((10.7, 17.9)):
            dormer(wall, along_y(wall, v), 16.65, 3.0, 2.8, 1.45, 5.8, seed+i*7, 2, -.2)
        windows(wall, [along_y(wall, v) for v in (11.6, 14.9, 18.2, 21.5)],
                rows if wall is e else rows[1:], seed+30)
    # Hipped northern hall.
    hy0, hy1, hw = 24.9, 39.9, 14.2
    _, e, n, west = stone_block(m, 0, (hy0+hy1)/2, hw, hy1-hy0, 12.4)
    cornice(m, 0, (hy0+hy1)/2, hw, hy1-hy0, 12.6, .5, .32, False)
    r, z, h, far = hw/2+.32, 12.6, 16.2, hy1+.32
    p, q = (0, hy0, h), (0, far-6.4, h)
    m.quad((r, hy0, z), (r, far, z), q, p, SLATE)
    m.quad((-r, far, z), (-r, hy0, z), p, q, SLATE)
    m.tri((r, far, z), (-r, far, z), q, SLATE)
    tall = [(1.5, 2.5, 1.2, False), (5.3, 2.4, 1.2, False), (9.1, 2.1, 1.2, False)]
    for wall, seed in ((e, 1201), (west, 1249), (n, 1301)):
        windows(wall, even(.7, wall.length-.7, 4), tall, seed)
    m.box(-11.5, 16.4, BASE, 4.9, 14.2, 4.25-BASE, STONE, top=False)
    m.prism(rectangle(-11.5, 16.4, 5.1, 14.4), 4.25, 4.6, WHITE, cap=DECK)


def build(m):
    rear(m)
    for side in (-1, 1):
        wing(m, side)
        pavilion(m, side)
    centre(m)
