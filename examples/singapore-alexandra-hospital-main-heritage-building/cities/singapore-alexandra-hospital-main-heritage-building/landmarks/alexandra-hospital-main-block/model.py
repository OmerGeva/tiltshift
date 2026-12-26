"""Main block of Alexandra Hospital, the 1938 British Military Hospital, Singapore.

+X runs north-east along the ridge, -Y faces the entrance drive to the south-east.
"""
from art import clay, glass, metal, pavement, rectangle, warm


PLACE = dict(name="Alexandra Hospital", at=[103.801286, 1.2865543], angle=55.63,
             group="attraction", view=[0, -3, 5, 19.15, 57, -28], detail=70,
             replace=[[-40.6, -6.9, 40.6, 6.9], [-6.4, -10.4, 6.4, -6.9],
                      [-40.1, -10.4, -31.9, -6.9], [31.9, -10.4, 40.1, -6.9],
                      [-.95, 6.9, 9.25, 9.9]],
             lot=dict(ground=[[-42.5, -17], [9, -17], [16, -11.6], [42, -11.6], [42, 12], [-42.5, 12]]))

WALL = "eee3cd"
TRIM = "f6eddb"
SHADE = "d9cdb7"
SPANDREL = "b7b9c6"
PANE = glass("2b3138")
BAR = metal("4b4744")
TILE = clay("6d443c")
RIDGE = clay("5a372f")
DECK = "a9a79f"
SIGN = "dfe5e8"
ROAD = pavement("5a5c60")

HALF, DEEP = 39.7, 5.9          # wing walls
EAVE, SLOPE = 13.0, .55
# sill, height of the windows on each storey
STOREY = [(.95, 2.75), (5.35, 2.65), (10.15, 1.95)]
BANDS = [4.45, 9.15]


def occupied(face, bay, floor):
    return (face*7+bay*5+floor*11+bay*floor*3) % 19 < 3


def pane(m, w, s, z, wide, h, on, bars=True, out=.05):
    w.panel(s, z, wide, h, warm("a88f68") if on else PANE, out)
    if m.detail and bars:
        for t in ((-wide/6, wide/6) if wide > 1.2 else ()):
            w.panel(s+t, z, .07, h, BAR, out+.03)
        for t in ((1/3, 2/3) if wide > 1.2 else (.5,)):
            w.panel(s, z+h*t-.035, wide, .07, BAR, out+.03)


def bays(m, w, face, first, last, count, pilasters=True):
    """Regular wing bays. Tall lower windows, shorter ones under the eaves."""
    pitch = (last-first)/count
    for i in range(count):
        s = first+pitch*(i+.5)
        for f, (z, h) in enumerate(STOREY):
            pane(m, w, s, z, 1.86, h, occupied(face, i, f))
            if m.detail and f:
                w.panel(s, z-.72, 1.86, .6, SPANDREL, .05)
    if m.detail and pilasters:
        for i in range(count+1):
            s = first+pitch*i
            for z, h in ((.45, 3.95), (4.8, 4.2)):
                w.box(s, z, .72, .22, h, TRIM, .08, top=False)
                w.box(s, z+h-.36, .94, .36, .3, TRIM, .12)
    for z in BANDS:
        w.box((first+last)/2, z, last-first, .3, .32, TRIM, .12)


def cornice(m, x0, y0, x1, y1, z, sides="swe"):
    """Deep flat eaves of a pavilion, with paired brackets at the corners."""
    o = .95
    ring = [(x0-(o if "w" in sides else 0), y0-(o if "s" in sides else 0)),
            (x1+(o if "e" in sides else 0), y0-(o if "s" in sides else 0)),
            (x1+(o if "e" in sides else 0), y1+(o if "n" in sides else 0)),
            (x0-(o if "w" in sides else 0), y1+(o if "n" in sides else 0))]
    m.prism(ring, z, z+.42, TRIM, bottom=True)
    if m.detail and "s" in sides:
        front = m.wall((x0, y0), (x1, y0))
        for s in (.45, 1.25, front.length-1.25, front.length-.45):
            front.box(s, z-.5, .28, .75, .5, TRIM, .37, top=False)


def rim(m, x0, y0, x1, y1, z, h, t=.28):
    """Parapet around a flat deck."""
    m.quad((x0, y0, z+.06), (x1, y0, z+.06), (x1, y1, z+.06), (x0, y1, z+.06), DECK)
    for x, y, w, d in ((( x0+x1)/2, y0+t/2, x1-x0, t), ((x0+x1)/2, y1-t/2, x1-x0, t),
                       (x0+t/2, (y0+y1)/2, t, y1-y0-2*t), (x1-t/2, (y0+y1)/2, t, y1-y0-2*t)):
        m.box(x, y, z, w, d, h, TRIM, bottom=False)


def body(m, x0, y0, x1, y1, top):
    m.box((x0+x1)/2, (y0+y1)/2, 0, x1-x0, y1-y0, top, WALL, top=False, bottom=False)
    if m.detail:
        m.box((x0+x1)/2, (y0+y1)/2, 0, x1-x0+.24, y1-y0+.24, .5, SHADE, bottom=False)


def corners(m, w):
    if m.detail:
        for s in (.42, w.length-.42):
            w.box(s, .5, .84, .22, 13.7, TRIM, .06, top=False)
            w.box(s, 13.2, 1.04, .38, .34, TRIM, .1)


def wings(m):
    body(m, -HALF, -DEEP, HALF, DEEP, EAVE)
    south, _, north, _ = m.walls(rectangle(0, 0, 2*HALF, 2*DEEP))
    bays(m, south, 0, 8.0, 33.2, 9)
    bays(m, south, 1, 46.2, 71.4, 9)
    bays(m, north, 2, .9, 30.3, 10)        # north-east half of the rear
    bays(m, north, 3, 41.0, 78.5, 13)
    # The eaves slab and hipped tile roof. The ridge stops short of both ends.
    m.box(0, 0, EAVE-.28, 2*HALF+1.7, 2*DEEP+1.9, .28, TRIM, top=False)
    x, y = HALF+.85, DEEP+.95
    z, r = EAVE+y*SLOPE, x-y
    a, b, c, d = [(-x, -y, EAVE), (x, -y, EAVE), (x, y, EAVE), (-x, y, EAVE)]
    p, q = (-r, 0, z), (r, 0, z)
    m.quad(a, b, q, p, TILE)
    m.quad(c, d, p, q, TILE)
    m.tri(b, c, q, TILE)
    m.tri(d, a, p, TILE)
    if m.detail:
        for u, v in ((p, q), (a, p), (d, p), (b, q), (c, q)):
            m.beam(u, v, .13, RIDGE, 4)
    # End walls behind the corner pavilions.
    for j, w in enumerate((m.wall((HALF, -3.9), (HALF, DEEP)), m.wall((-HALF, DEEP), (-HALF, -3.9)))):
        for i, s in enumerate((2.0, 4.9, 7.8)):
            for f, (z, h) in enumerate(STOREY):
                pane(m, w, s, z, 1.3, h, occupied(4+j, i, f))


def end_pavilion(m, side):
    x0, x1 = sorted((side*31.7, side*40.05))
    y0, y1 = -10.2, -3.9           # the tile roof rises just behind the deck
    body(m, x0, y0, x1, y1, 14.2)
    walls = m.walls([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])
    inner = walls[3] if side > 0 else walls[1]
    outer = walls[1] if side > 0 else walls[3]
    for j, (w, mid, spread) in enumerate(((walls[0], 4.18, 1.55), (outer, 3.15, 1.5),
                                          (inner, 4.15 if side > 0 else 2.15, 1.1))):
        for i in (-1, 0, 1):
            for f, (z, h) in enumerate(STOREY):
                pane(m, w, mid+i*spread, z, .78, h, occupied(6+j+3*(side > 0), i+1, f))
        if w is not inner:
            corners(m, w)
            if m.detail:
                w.box(w.length/2, BANDS[0], w.length, .2, .3, TRIM, .08)
    cornice(m, x0, y0, x1, y1, 14.2)
    rim(m, x0+.35, y0+.35, x1-.35, y1, 14.62, 1.15)


def centre(m):
    x0, x1, y0, y1 = -6.3, 6.3, -10.2, -2.4
    body(m, x0, y0, x1, y1, 14.2)
    south, east, _, west = m.walls([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])
    for f, (z, h) in enumerate(STOREY):
        for i, (s, wide) in enumerate(((1.75, .72), (4.55, .8), (6.3, 1.9), (8.05, .8), (10.85, .72))):
            if f or i in (0, 4):
                pane(m, south, s, z, wide, h, f == 1 and i == 2 or occupied(12, i, f))
        for j, (w, mid) in enumerate(((east, 2.2), (west, 5.6))):
            for i, (s, wide) in enumerate(((-1.35, .6), (0, 1.5), (1.35, .6))):
                pane(m, w, mid+s, z, wide, h, occupied(13+j, i, f))
    if m.detail:
        for s in (3.15, 9.45):
            south.box(s, 5.2, .8, .26, 8.2, TRIM, .09, top=False)
            south.box(s, 13.1, 1.02, .42, .34, TRIM, .12)
        for w in (south, east, west):
            corners(m, w)
    cornice(m, x0, y0, x1, y1, 14.2)
    # Stepped blocking course and the small tiled cap seen from above.
    m.box(0, -6.35, 14.62, 11.3, 7.0, .85, TRIM, top=DECK, bottom=False)
    m.box(0, -6.35, 15.47, 7.6, 5.9, .55, TRIM, top=DECK, bottom=False)
    m.box(0, -6.35, 16.02, 4.9, 4.8, .3, TRIM, bottom=False)
    m.prism(rectangle(0, -6.35, 4.5, 4.4), 16.32, 17.35, TILE, roof=rectangle(0, -6.35, .3, .3))
    m.beam((0, -6.35, 17.2), (0, -6.35, 21.2), .06, metal("c9c7c0"), 4)


def rear_tower(m):
    # Stairs and lifts. The south-west part rises above the ridge.
    body(m, -.95, 5.2, 9.25, 9.7, 13.9)
    rim(m, -.95, 5.9, 9.25, 9.7, 13.9, .7)
    m.box(1.85, 7.45, 13.9, 5.6, 4.5, 4.0, WALL, top=False, bottom=False)
    rim(m, -1.13, 5.02, 4.83, 9.88, 17.9, .75)
    north = m.wall((9.25, 9.7), (-.95, 9.7))
    for f, (z, h) in enumerate(STOREY):
        for i, s in enumerate((1.6, 3.5, 7.4)):
            pane(m, north, s, z+.3, .95, 1.5, occupied(15, i, f))
    if m.detail:
        for z in BANDS:
            north.box(5.1, z, 10.2, .2, .28, TRIM, .08)


def lattice(m, a, b, z, h):
    """One crossed concrete balustrade panel."""
    (ax, ay), (bx, by) = a, b
    m.beam((ax, ay, z), (bx, by, z+h), .07, TRIM, 4)
    m.beam((ax, ay, z+h), (bx, by, z), .07, TRIM, 4)


def porte_cochere(m):
    x, y0, y1 = 5.1, -18.4, -10.2
    cy = (y0+y1)/2
    # Flat drive under the canopy, inside the lot.
    m.box(0, cy, 0, 11.6, 8.2, .07, ROAD, bottom=False)
    for sx in (-1, 1):
        for py in (-17.5, -13.6):
            m.box(sx*4.25, py, 0, .95, .95, 4.6, WALL, top=False, bottom=False)
            if m.detail:
                m.box(sx*4.25, py, 0, 1.2, 1.2, .55, SHADE, bottom=False)
                m.box(sx*4.25, py, 4.15, 1.25, 1.25, .3, TRIM)
    m.box(0, cy, 4.6, 2*x-.5, y1-y0-.3, .55, WALL, top=False)
    m.box(0, cy-.15, 5.15, 2*x+1.1, y1-y0+.5, .3, TRIM)
    # Solid pale parapet with crossed panels at the corners.
    for a, b in (((-x, y0), (x, y0)), ((x, y0), (x, y1)), ((-x, y1), (-x, y0))):
        w = m.wall(a, b)
        s0, s1 = (1.6, w.length-1.6) if a[1] == b[1] else ((1.6, w.length) if a[1] < b[1] else (0, w.length-1.6))
        w.box((s0+s1)/2, 5.45, s1-s0, .16, .82, SPANDREL, -.1, top=False)
        w.box(w.length/2, 6.27, w.length, .3, .16, TRIM, -.1)
        if m.detail:
            for s in ((s0, s1) if a[1] == b[1] else ((s0,) if a[1] < b[1] else (s1,))):
                w.box(s, 5.45, .3, .3, .82, TRIM, -.1, top=False)
            for t in ((.1, 1.5), (w.length-1.5, w.length-.1)):
                if (t[0] < 1) == (a[1] <= b[1]) or a[1] == b[1]:
                    lattice(m, w.xy(t[0], -.1), w.xy(t[1], -.1), 5.5, .75)
            n = int((s1-s0)/1.5)
            for i in range(1, n):
                w.panel(s0+(s1-s0)*i/n, 5.45, .1, .82, TRIM, .02)
    for sx in (-1, 1):
        m.box(sx*(x-.1), y0+.1, 5.45, .34, .34, 1.1, TRIM, bottom=False)
    # The name board stays blank.
    m.wall((-x, y0), (x, y0)).box(x, 4.25, 6.6, .14, .92, SIGN, .12)
    # Entrance hall behind.
    south = m.wall((-6.3, -10.2), (6.3, -10.2))
    south.panel(6.3, .1, 4.4, 3.5, PANE, .06)
    south.panel(6.3, .2, 2.2, 2.7, warm("b89a6a"), .1)
    if m.detail:
        for s in (4.1, 5.2, 7.4, 8.5):
            south.box(s, .1, .16, .16, 3.5, TRIM, .12, top=False)
        south.box(6.3, 3.6, 4.8, .3, .25, TRIM, .14)
    m.light(0, -13.8, .6, 3.6, "ffd6a0")


def build(m):
    wings(m)
    centre(m)
    end_pavilion(m, -1)
    end_pavilion(m, 1)
    rear_tower(m)
    porte_cochere(m)
