"""634-640 Clay Street, a 1912 brick residential hotel through to Merchant Street.

Local metres, 9.1 degrees off north. Clay Street is south (-Y), Merchant north.
Massing, roof, light wells and fire escape levels come from the laser survey.
Window bays, storefronts, colours and mouldings are estimates. See source.json.
"""
from art import brick, glass, metal, warm, window

W, S = 8.15, 17.0
PLACE = dict(name="640 Clay Street", at=[-122.4038595, 37.794798], angle=9.1,
             group="building", view=[0, -6, 6, 19.75, 50, -6], detail=52,
             replace=[[(-7.6, -16.4), (7.6, -16.4), (7.6, 16.4), (-7.6, 16.4)]])

BASE, PARAPET, TOP = -1.6, 14.95, 15.8
FLOORS = (4.7, 7.7, 10.7)                       # measured at the escape landings
RED, SIDE = brick("9b6150"), brick("a58372")
TRIM, SHADE, ROOF = "ddd3bf", "c4b8a2", "dcdcd6"
CURB, PLANT = "b9b3a8", "a9aaa4"
PANE, SHOP, FRAME, IRON = glass("36434b"), glass("2b363d"), "e2dccd", metal("35393a")
ROOMS = ("8c7856", "7f735e", "93805f")
# Light wells: opening x0, x1, y0, y1, floor and curb width.
WELLS = ((-1.7, 5.2, -9.2, -8.3, 4.9, .6), (-6.1, 5.7, -.75, .45, 5.0, .22),
         (-3.7, 5.1, 8.2, 8.8, 4.8, .6))


def room(floor, bay, side):
    """The same few occupied rooms at both detail levels."""
    n = (floor*31 + bay*17 + side*43 + floor*bay*7) % 23
    return window(ROOMS[n % 3]) if n in (1, 6, 11, 17, 20) else PANE


def slab(m, w, a, b, z, top, out, paint, bottom=True):
    """A projecting course or pier without its concealed back."""
    p = w.pt
    m.quad(p(a, z, out), p(b, z, out), p(b, top, out), p(a, top, out), paint)
    m.quad(p(a, z), p(a, z, out), p(a, top, out), p(a, top), paint)
    m.quad(p(b, z, out), p(b, z), p(b, top), p(b, top, out), paint)
    m.quad(p(a, top, out), p(b, top, out), p(b, top), p(a, top), paint)
    if bottom:
        m.quad(p(a, z), p(b, z), p(b, z, out), p(a, z, out), paint)


def rooms(m, w, bays, side):
    """Three hotel floors of single sash windows."""
    step = (w.length - .7)/bays
    for f, level in enumerate(FLOORS):
        z = level + .72
        for i in range(bays):
            s = .35 + step*(i + .5)
            w.panel(s, z, 1.16, 1.72, room(f, i, side), .05)
            if m.detail:
                slab(m, w, s-.72, s+.72, z-.16, z, .16, TRIM)
                slab(m, w, s-.72, s+.72, z+1.72, z+1.96, .1, TRIM if side == 0 else SHADE)
                for q in (-.58, .58):
                    w.panel(s+q, z, .09, 1.72, FRAME, .08)
                w.panel(s, z+.84, 1.16, .08, FRAME, .08)


def clay_front(m, w):
    rooms(m, w, 7, 0)
    grade = lambda s: .5 - s*.068              # Clay Street falls to the east
    # Hotel door at the uphill end, then two wide shopfronts.
    lines = (.0, 3.6, 9.85, w.length)
    for i, (a, b) in enumerate(zip(lines, lines[1:])):
        a, b = a+.42, b-.42
        c, width, g = (a+b)/2, b-a, grade(a)
        if i == 0:
            w.panel(c, g, width, 3.55-g, SHADE, .04)
            w.panel(c, g+.08, 1.25, 2.3, warm("94754e"), .08)
            w.panel(c, 2.75, 1.25, .5, SHOP, .08)
        else:
            w.panel(c, g+.1, width, 3.55-g-.1, SHOP, .05)
            w.panel(c, grade(b)-.3, width, g+.75-grade(b), "6a625a", .09)
            lite = width/4
            w.panel(a+lite*(2.5 if i == 1 else .5), g+.45, lite-.12, 1.9, window("8d7a5a"), .08)
            if m.detail:
                for j in range(1, 4):
                    w.panel(a+lite*j, g+.45, .09, 3.1-g, "b5b0a4", .11)
                w.panel(c, 2.75, width, .1, "b5b0a4", .12)
                w.panel(a+lite*1.5, grade(a+lite*1.5), 1.0, 2.4, "4a4e4e", .1)
        slab(m, w, a, b, 3.55, 4.2, .1, SHADE)   # blank sign panel
    for s in lines:
        a, b = max(0, s-.42), min(w.length, s+.42)
        slab(m, w, a, b, BASE, 4.2, .16, TRIM, False)
    slab(m, w, 0, w.length, 4.2, 4.55, .3, TRIM)
    slab(m, w, 0, w.length, 13.55, 13.75, .12, TRIM)


def merchant_front(m, w):
    rooms(m, w, 6, 1)
    slab(m, w, 0, w.length, 4.25, 4.45, .08, SHADE)
    for i, (s, width, h) in enumerate(((1.9, 1.3, 2.4), (5.1, 2.2, 1.7), (8.3, 2.2, 1.7),
                                      (11.3, 1.2, 2.4), (14.1, 2.2, 1.7))):
        z = .15 if h > 2 else 1.5
        w.panel(s, z, width, h, "5b605c" if h > 2 else PANE, .05)
        if i == 3:
            w.panel(s, z+h+.15, width, .45, window(ROOMS[1]), .06)
        if m.detail:
            slab(m, w, s-width/2-.12, s+width/2+.12, z+h, z+h+.14, .1, SHADE)
            if h < 2:
                for j in range(1, 3):
                    w.panel(s-width/2+width*j/3, z, .07, h, FRAME, .08)


def cornice(m, w):
    """The deep pale cornice reaches 1.2 m over the Clay Street sidewalk."""
    n = w.length
    slab(m, w, 0, n, 14.05, 14.55, .18, TRIM)
    slab(m, w, 0, n, 14.55, 15.1, .42, SHADE)
    slab(m, w, 0, n, 15.1, 15.38, 1.02, TRIM)
    slab(m, w, 0, n, 15.38, TOP, 1.2, TRIM)
    if m.detail:
        for i in range(17):
            s = .3 + (n-.6)*i/16
            slab(m, w, s-.13, s+.13, 14.62, 15.1, .92, TRIM)


def escape(m, w, a, b, stair):
    """Iron landings and ladders. The overview keeps the landings."""
    depth = .9
    p = w.pt
    for i, level in enumerate(FLOORS):
        slab(m, w, a, b, level, level+.1, depth, IRON)
        for h in ((.5, .95) if m.detail else (.95,)):
            m.rail([p(a, level+h), p(a, level+h, depth), p(b, level+h, depth), p(b, level+h)],
                   .03, IRON, 4 if m.detail else 3)
        if m.detail:
            n = round((b-a)/.45)
            for j in range(n+1):
                q = a+(b-a)*j/n
                m.beam(p(q, level, depth), p(q, level+.95, depth), .018, IRON, 3)
        if i < 2:
            for q in ((.3, .72) if m.detail else (.5,)):
                m.beam(p(stair-.65, level+.1, q), p(stair+.65, level+3, q), .035, IRON, 4 if m.detail else 3)
            if m.detail:
                for j in range(1, 10):
                    s, z = stair-.65+1.3*j/10, level+.1+2.9*j/10
                    m.beam(p(s, z, .3), p(s, z, .72), .018, IRON, 3)
    if m.detail:                                # gooseneck ladder over the roof edge
        for q in (-.2, .2):
            m.beam(p(stair+q, FLOORS[2]+.1, .5), p(stair+q, 14.0, .5), .025, IRON, 4)


def height(y):
    """A gentle ridge near mid-block drains to both streets."""
    return 14.68 - .031*abs(y+1.0)


def roof(m):
    x0, x1 = -W+.32, W-.32
    ys = sorted({-16.2, -1.0, 16.7}.union(*[(q[2], q[3]) for q in WELLS]))
    # The middle well crosses the ridge, so its edges set the high point.
    ys.remove(-1.0)
    def patch(a, b, y, t):
        m.quad((a, y, height(y)), (b, y, height(y)), (b, t, height(t)), (a, t, height(t)), ROOF)
    for y, t in zip(ys, ys[1:]):
        hole = next((q for q in WELLS if q[2] == y and q[3] == t), None)
        if hole:
            patch(x0, hole[0], y, t)
            patch(hole[1], x1, y, t)
        else:
            patch(x0, x1, y, t)
    for a, b, y, t, floor, rim in WELLS:
        ring = [(a, y), (b, y), (b, t), (a, t)]
        top = 15.4 if rim > .5 else 15.1
        m.cap(ring, floor, "7b7d79")
        m.sides(ring[::-1], floor, ring[::-1], top, SIDE)
        outer = [(a-rim, y-rim), (b+rim, y-rim), (b+rim, t+rim), (a-rim, t+rim)]
        m.sides(outer, 14.1, outer, top, CURB)
        m.cap(outer, top, "c9c5bb", [ring[::-1]])
        if m.detail:                            # sash facing across each shaft
            for f, level in enumerate(FLOORS):
                for k, wall in enumerate((m.wall(ring[1], ring[0]), m.wall(ring[3], ring[2]))):
                    wall.row(3, level+.8, 1.5, .85, PANE, .5, .03)

    # Side and rear parapets, and the inner face of the street parapet.
    # The outer faces belong to the walls, so only inner faces and copings go here.
    ix, front, back = W-.32, -S+.8, S-.3
    for a, b in (((ix, front), (ix, back)), ((ix, back), (-ix, back)), ((-ix, back), (-ix, front))):
        m.quad((*b, 14.0), (*a, 14.0), (*a, PARAPET), (*b, PARAPET), SIDE)
    m.cap([(-W, front), (-ix, front), (-ix, back), (ix, back), (ix, front),
           (W, front), (W, S), (-W, S)], PARAPET, TRIM)
    m.quad((W, front, 14.0), (-W, front, 14.0), (-W, front, TOP), (W, front, TOP), SHADE)
    m.cap([(-W, -S), (W, -S), (W, front), (-W, front)], TOP, TRIM)
    for x, a, b in ((W, -S, front), (-W, front, -S)):
        m.quad((x, a, PARAPET), (x, b, PARAPET), (x, b, TOP), (x, a, TOP), SHADE)

    # Stair head beside the middle well and the block west of the south well.
    m.box(.3, 2.35, 14.4, 4.6, 2.1, 1.8, PLANT, top="cfcfc8", bottom=False)
    m.box(-4.2, -8.8, 14.2, 2.7, 2.7, 2.1, PLANT, top="cfcfc8", bottom=False)
    # Low hatches and plant at surveyed high spots.
    for x, y, w, d, top in ((-5.95, 12.2, 1.4, 1.5, 15.2), (-4.7, 10.7, .9, .8, 15.4),
                            (-6.2, -11.8, .9, 1.8, 15.2), (7.05, -10.8, 1.1, 1.6, 15.4),
                            (-1.5, 1.9, .7, .7, 16.4)):
        m.box(x, y, 14.1, w, d, top-14.1, metal("a5aaa8"), bottom=False)
    if not m.detail:
        return
    m.wall((2.6, 1.3), (2.6, 3.4)).panel(1.05, 14.6, .85, 1.5, "666a68", .04)
    m.beam((-5.6, -10.3, 14.3), (-5.6, -10.3, 16.8), .16, metal("8f9693"), 8)
    m.beam((-1.7, -9.9, 14.4), (-1.7, -9.9, 16.5), .13, metal("8f9693"), 8)
    for x in (-5, -2.5, 0, 2.5, 5):             # steel braces to the street parapet
        m.beam((x, -16.2, 15.6), (x, -15.1, 14.25), .05, IRON, 4)
    for x, y in ((3.4, 13.2), (-2.4, 5.6), (4.6, -4.2), (-4.4, -3.6), (1.8, -13.0)):
        m.column(x, y, 14.2, .09, .85, metal("8f9693"), 7)


def build(m):
    sw, se, ne, nw = (-W, -S), (W, -S), (W, S), (-W, S)
    clay, east, merchant, west = m.wall(sw, se), m.wall(se, ne), m.wall(ne, nw), m.wall(nw, sw)
    for w, paint, top in ((clay, RED, 14.05), (east, SIDE, PARAPET),
                          (merchant, SIDE, PARAPET), (west, SIDE, PARAPET)):
        m.quad(w.pt(0, BASE), w.pt(w.length, BASE), w.pt(w.length, top), w.pt(0, top), paint)
    clay_front(m, clay)
    merchant_front(m, merchant)
    cornice(m, clay)
    roof(m)
    escape(m, clay, W-1.5, W+1.5, W)
    escape(m, merchant, W-5.9, W-1.5, W-3.8)
