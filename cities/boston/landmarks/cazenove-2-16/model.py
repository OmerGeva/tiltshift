"""Eight joined brick rowhouses on the east side of Cazenove Street.

Nos. 2, 4 and 6 have canted bays that run up through a mansard. Nos. 8 to 16
are the lower flat-fronted run. Local +Y runs up the street to No. 16 and
-X faces the street. Z starts at the sidewalk.
"""
from art import ashlar, brick, glass, metal, rectangle, shingle, warm, window

PLACE = dict(name="2–16 Cazenove Street", at=[-71.0725188, 42.3470817], angle=19.25,
             group="building", order=60, view=[-1.5, -1.5, 4.4, 19.3, 47, 140], detail=58,
             replace=[[.3, -.2, 12.4, 42.2]])

RED = brick("9d6453")
REAR = brick("946355")
BAND = brick("855244")
TRIM = "30343a"
CORNICE = metal("343940")
SLATE = shingle("59616b")
ROOF = "7b838a"
EDGE = "a3aaae"
STONE = ashlar("a49d92")
BASE = "9c958b"
PANE = glass("3d4c59")
ROOM = window("5b5a50")
AMBER = warm("6a5d4b")
SASH = "4a5056"
OAK = "7b4a30"
DOORS = ("7a3a2c", "6a4632", "85502f", "5f3529")
STACK = brick("8d5a4b")
RAIL = metal("3a4046")
SKY = glass("9fb8c6")

LOW = [-5.5, -.2, 5.1, 10.4, 15.7, 21.04]      # party walls of Nos. 8 to 16
HIGH = [-21.45, -15.94, -10.6, -5.5]           # party walls of Nos. 2, 4 and 6
BAYS = [-18.85, -13.5, -8.35]                  # bay centers
FRONT, BACK = -5.45, 6.0                       # low run
HFRONT, HBACK = -4.9, 6.62                     # tall run
EAVE, TOP = 8.45, 11.15

# Occupied rooms, by house, storey and window from the north. Both levels of
# detail read the same table, so rooms never switch off with distance.
LOW_LIT = {(0, 0, 1), (1, 1, 0), (1, 1, 1), (3, 0, 0), (3, 1, 2), (4, 0, 0)}
HIGH_LIT = {(0, 1, 1), (1, 0, 0), (1, 0, 1), (2, 2, 1)}
REAR_LIT = {(0, 1, 1), (2, 0, 0), (3, 1, 0), (5, 1, 1), (6, 0, 1), (7, 1, 0)}


def pane(w, s, z, width, h, on, out=.05, head=True):
    """A dark sash window with a stone head and sill, flush in the brick."""
    if w.model.detail:
        w.panel(s, z-.05, width+.16, h+.1, TRIM, out-.018)
        w.panel(s, z, width, h, (ROOM if h < 1.95 else AMBER) if on else PANE, out)
        w.panel(s, z+h*.5-.035, width, .07, SASH, out+.016)
        w.panel(s, z, .045, h, SASH, out+.02)
        if head:
            w.box(s, z+h+.03, width+.4, .2, .25, TRIM, .04)
            w.box(s, z-.17, width+.3, .24, .13, TRIM, .05)
    else:
        w.panel(s, z, width, h, (ROOM if h < 1.95 else AMBER) if on else PANE, out)
        w.panel(s, z+h, width+.3, .28, TRIM, out)


def door(w, s, tint):
    """Paired leaves below a transom, reached by a few granite steps."""
    w.panel(s, .84, 1.3, 2.98, TRIM, .04)
    w.panel(s, .86, 1.12, 2.2, tint, .07)
    w.panel(s, 3.14, 1.12, .5, AMBER, .07)
    w.box(s, 0, 1.55, .72, .8, STONE, .36)
    if w.model.detail:
        w.panel(s, .9, .035, 2.12, TRIM, .09)
        for d in (-.28, .28):
            for z, h in ((1.02, .72), (1.92, .98)):
                w.panel(s+d, z, .36, h, OAK, .085)
        w.box(s, 3.84, 1.72, .24, .3, TRIM, .06)
        w.box(s, 0, 1.55, .3, .53, STONE, .87)
        w.box(s, 0, 1.55, .3, .27, STONE, 1.17)
        for d in (-.72, .72):
            w.model.beam(w.pt(s+d, 1.62, .1), w.pt(s+d, .95, 1.25), .027, RAIL, 4)
            w.model.beam(w.pt(s+d, .27, 1.25), w.pt(s+d, .95, 1.25), .027, RAIL, 4)
        w.box(s+.86, 2.75, .15, .18, .32, warm("d8b67f"), .13)


def low_run(m):
    y0, y1 = LOW[0], LOW[-1]
    # The roof drains gently from the street cornice to the garden side.
    a, b = (FRONT, y1), (FRONT, y0)
    m.quad((*a, 0), (*b, 0), (*b, 8.02), (*a, 8.02), RED)
    m.quad((BACK, y0, -2.6), (BACK, y1, -2.6), (BACK, y1, 7.8), (BACK, y0, 7.8), REAR)
    m.quad((FRONT, y0, 8.1), (BACK, y0, 7.8), (BACK, y1, 7.8), (FRONT, y1, 8.1), ROOF)
    # The low front stands slightly forward of No. 6.
    m.wall((FRONT, y0), (HFRONT, y0)).panel((HFRONT-FRONT)/2, 0, HFRONT-FRONT, 8.05, RED, 0)
    w = m.wall((FRONT, y1), (FRONT, y0))
    w.box(w.length/2, 7.78, w.length+.1, .42, .42, CORNICE, .1)
    w.panel(w.length/2, 7.1, w.length, .52, BAND, .03)
    w.panel(w.length/2, 0, w.length, .42, STONE, .03)
    for i in range(5):
        # Read from the north in house order 8 to 16, two windows then a door.
        north = y1-LOW[i+1]
        width = LOW[i+1]-LOW[i]
        for j in range(3):
            s = north+width*(j+.5)/3
            pane(w, s, 4.9, .98, 1.94, (i, 1, j) in LOW_LIT)
            if j < 2:
                pane(w, s, 1.64, .98, 2.12, (i, 0, j) in LOW_LIT)
                if m.detail:
                    w.panel(s, .44, .82, .5, PANE, .05)
                    w.panel(s, .94, .98, .12, BAND, .05)
            else:
                door(w, s, DOORS[i % 4])
        if m.detail:
            w.panel(north+.03, 0, .035, 7.1, BAND, .02)
    if m.detail:
        n = 66
        for i in range(n):
            w.panel((i+.5)*w.length/n, 7.16, .17, .4, RED, .1)
        # Iron tie plates between the storeys.
        for i in range(12):
            w.box((i+.7)*w.length/12, 4.32, .2, .07, .2, TRIM, .04)


def north_end(m):
    """The blank party wall beside No. 16, with its raised coping."""
    y = LOW[-1]
    w = m.wall((BACK, y), (FRONT, y))
    w.panel(w.length/2, -2.6, w.length, 11.02, RED, 0)
    w.panel(w.length/2, 0, w.length-.1, .82, BASE, .04)
    m.box((FRONT+BACK)/2, y-.15, 7.7, BACK-FRONT, .32, .74, RED, top=EDGE)
    for x in (-3.35, 3.4):
        chimney(m, x, y-.34, 7.8, .72, .62, 9.0)
    m.column(.25, y-.42, 7.85, .08, 1.5, TRIM, 6)


def chimney(m, x, y, z, w, d, top):
    m.box(x, y, z, w, d, top-z-.12, STACK, top=False, bottom=False)
    m.box(x, y, top-.12, w+.14, d+.14, .12, "70685f")
    if m.detail:
        for i in (-.2, .2):
            m.column(x, y+i*d, top, .1, .24, "b07052", 6)


def canted(y, half, face, back, out):
    return [(back, y+half), (out, y+face), (out, y-face), (back, y-half)]


def tall_run(m):
    y0, y1 = HIGH[0], HIGH[-1]
    ring = [(HFRONT, y0), (HBACK, y0), (HBACK, y1), (HFRONT, y1)]
    south, east, north, west = m.walls(ring)
    south.panel(south.length/2, -2.6, south.length, EAVE+2.6, RED, 0)
    east.panel(east.length/2, -2.6, east.length, 10.8+2.6, REAR, 0)
    north.panel(north.length/2, -2.6, north.length, EAVE+2.6, RED, 0)
    west.panel(west.length/2, 0, west.length, EAVE, RED, 0)
    west.panel(west.length/2, 0, west.length, .42, STONE, .03)
    # Mansard on the street, then a nearly flat roof falling to the garden.
    slope = [(HFRONT, EAVE), (-4.35, 10.8), (-2.2, TOP), (5.3, TOP), (HBACK, 10.8)]
    for (xa, za), (xb, zb), paint in zip(slope, slope[1:], (SLATE, ROOF, ROOF, ROOF)):
        m.quad((xa, y1, za), (xa, y0, za), (xb, y0, zb), (xb, y1, zb), paint)
    for y, flip in ((y0, False), (y1, True)):
        pts = [(x, y, z) for x, z in [(HBACK, EAVE)]+slope[::-1]]
        for p, q in zip(pts[1:-1], pts[2:]):
            m.tri(*((pts[0], q, p) if flip else (pts[0], p, q)), RED)
    west.box(west.length/2, EAVE-.4, west.length+.08, .34, .4, CORNICE, .1)
    east.box(east.length/2, 10.62, east.length, .16, .22, CORNICE, .07)
    for i, y in enumerate(BAYS):
        bay(m, i, y)
        # The entrance sits beside the bay on the uphill, north side.
        edge = HIGH[i+1]
        s = y1-(edge-.6)
        door(west, s, DOORS[(i+1) % 4])
        pane(west, s, 5.0, .66, 1.84, False)
        if m.detail:
            m.box(HFRONT+.17, edge-.02, EAVE, .8, .16, 1.5, SLATE)


def bay(m, i, y):
    ring = canted(y, 1.62, .84, HFRONT, -6.1)
    parts = [m.wall(a, b) for a, b in zip(ring, ring[1:])]
    for k, w in enumerate(parts):
        w.panel(w.length/2, 0, w.length, EAVE, RED, 0)
        w.panel(w.length/2, 0, w.length, .42, STONE, .03)
        w.panel(w.length/2, EAVE-.98, w.length, .5, BAND, .03)
        width = .94 if k == 1 else .72
        pane(w, w.length/2, 1.62, width, 2.12, (i, 0, k) in HIGH_LIT)
        pane(w, w.length/2, 5.0, width, 1.94, (i, 1, k) in HIGH_LIT)
        if m.detail:
            w.panel(w.length/2, .46, width*.85, .5, PANE, .05)
            for z in (4.38, 4.62):
                w.panel(w.length/2, z, w.length, .07, BAND, .025)
            n = 6 if k == 1 else 5
            for j in range(n):
                w.panel((j+.5)*w.length/n, EAVE-.92, .14, .36, RED, .09)
    lip = canted(y, 1.86, .98, HFRONT, -6.38)
    m.prism(lip, EAVE-.4, EAVE, CORNICE, bottom=True)
    # The bay continues through the mansard as a dormer.
    dorm = canted(y, 1.38, .76, HFRONT+.02, -5.88)
    for k, (a, b) in enumerate(zip(dorm, dorm[1:])):
        w = m.wall(a, b)
        w.panel(w.length/2, EAVE, w.length, 2.2, SLATE, 0)
        pane(w, w.length/2, EAVE+.38, .92 if k == 1 else .64, 1.5,
             (i, 2, k) in HIGH_LIT, head=False)
    cheek = [(-4.25, y+1.38), dorm[0], dorm[3], (-4.25, y-1.38)]
    for a, b in ((cheek[0], cheek[1]), (cheek[2], cheek[3])):
        w = m.wall(a, b)
        w.panel(w.length/2, EAVE, w.length, 2.2, SLATE, 0)
    hood = [(-4.2, y+1.52), (HFRONT, y+1.52), (-6.04, y+.84), (-6.04, y-.84),
            (HFRONT, y-1.52), (-4.2, y-1.52)]
    m.prism(hood, 10.6, 10.84, CORNICE, cap=ROOF, bottom=True)


def rear(m):
    """Segmental-headed windows above the gardens, one floor below the street."""
    low = m.wall((BACK, LOW[0]), (BACK, LOW[-1]))
    high = m.wall((HBACK, HIGH[0]), (HBACK, HIGH[-1]))
    for n in range(8):
        w, lots, k = (high, HIGH, n) if n < 3 else (low, LOW, n-3)
        start, width = lots[k]-lots[0], lots[k+1]-lots[k]
        for f, z in enumerate((1.75, 4.85, 8.25) if n < 3 else (1.55, 4.8)):
            for j in range(2):
                pane(w, start+width*(.28+.44*j), z, 1.02, 1.85,
                     (n, f, j) in REAR_LIT, head=m.detail)
    # The surveyed garden projections behind Nos. 2, 4 and 12.
    m.box(BACK+.62, 7.25, -2.6, 1.26, 4.4, 7.4, "3f464d", top=ROOF)
    w = m.wall((BACK+1.25, 5.05), (BACK+1.25, 9.45))
    for i in range(3):
        pane(w, .85+i*1.35, 1.7, 1.05, 2.0, i == 1, head=False)
    m.box(HBACK+1.7, -17.4, -2.6, 3.4, 2.4, 3.6, REAR, top=OAK)
    m.box(HBACK+1.2, -13.6, 1.72, 2.4, 4.1, .2, OAK)
    fence(m, rectangle(HBACK+1.7, -17.4, 3.3, 2.3), 1.0, .95, 5)
    fence(m, rectangle(HBACK+1.2, -13.6, 2.3, 4.0), 1.92, .95, 7)
    for y in (-15.5, -11.7):
        m.box(HBACK+2.2, y, -2.6, .14, .14, 4.3, TRIM)


def fence(m, ring, z, h, n):
    """Black metal guards. Posts stay at a distance and balusters do not."""
    for a, b in zip(ring, ring[1:]+ring[:1]):
        length = ((a[0]-b[0])**2+(a[1]-b[1])**2)**.5
        r = .035 if m.detail else .05
        m.beam((*a, z), (*a, z+h), r, RAIL, 4)
        m.beam((*a, z+h), (*b, z+h), r, RAIL, 4)
        if m.detail:
            m.beam((*a, z+.12), (*b, z+.12), .022, RAIL, 3)
            count = max(2, round(length/.36))
            for i in range(1, count):
                p = [a[k]+(b[k]-a[k])*i/count for k in (0, 1)]
                m.box(*p, z+.12, .03, .03, h-.12, RAIL, top=False, bottom=False)


def deck(m, x, y, w, d, z, base, tint, h=.95):
    m.box(x, y, base, w, d, z-base, tint, bottom=False)
    if m.detail:
        n = round(d/.42)
        for i in range(1, n):
            m.box(x, y-d/2+i*d/n, z, w-.1, .035, .012, "6b4a38", bottom=False)
    fence(m, rectangle(x, y, w-.12, d-.12), z, h, 0)


def skylight(m, x, y, z, w=.95, d=.75):
    m.box(x, y, z-.2, w, d, .42, EDGE, bottom=False)
    m.box(x, y, z+.22, w-.2, d-.2, .04, SKY, bottom=False)


def unit(m, x, y, z, s=.78):
    m.box(x, y, z-.1, s, s, .84, "c3c7c6", bottom=False)
    if m.detail:
        m.column(x, y, z+.74, s*.36, .04, "60676b", 10)


def rooftop(m):
    # Raised party walls and stacks on the tall houses.
    for y in HIGH[1:3]:
        m.box(.3, y, 10.9, 7.6, .28, .52, RED, top=EDGE)
    m.box(.65, HIGH[0]+.13, 10.6, 11.0, .3, .66, RED, top=EDGE)
    chimney(m, -2.8, HIGH[0]+.36, 10.9, .9, .6, 11.95)
    chimney(m, 4.2, HIGH[0]+.36, 10.9, .9, .6, 11.95)
    chimney(m, 1.8, HIGH[1]-.1, 10.9, 1.45, .62, 12.35)
    chimney(m, .55, HIGH[2]+.1, 10.9, 1.25, .62, 12.95)
    deck(m, .9, -18.5, 6.4, 3.5, 11.5, 11.0, "b9ab96")
    deck(m, 1.05, -14.2, 8.4, 2.35, 11.55, 11.0, "a99d8d")
    deck(m, 1.2, -8.15, 4.8, 3.3, 11.55, 11.0, "8d6b57")
    unit(m, -3.0, -17.9, TOP-.05)
    unit(m, 5.0, -7.2, TOP)
    unit(m, 5.0, -8.3, TOP)
    # The stair bulkhead of No. 4 is the highest point on the row.
    y0, y1 = -12.95, -11.35
    side = [(-1.1, TOP-.1), (2.9, TOP-.1), (2.9, 12.85), (-.4, 13.55), (-1.1, 13.3)]
    for (xa, za), (xb, zb), paint in zip(side, side[1:]+side[:1],
                                         (ROOF, CORNICE, metal("8d979c"), metal("8d979c"), CORNICE)):
        m.quad((xa, y0, za), (xa, y1, za), (xb, y1, zb), (xb, y0, zb), paint)
    for y, flip in ((y0, False), (y1, True)):
        p = [(x, y, z) for x, z in side]
        for i in range(1, 4):
            m.tri(*((p[0], p[i+1], p[i]) if flip else (p[0], p[i], p[i+1])), CORNICE)
    m.wall((2.9, y0), (2.9, y1)).panel(.8, TOP, .78, 1.55, "59636a", .03)

    # Lower roofs. Low party curbs keep the five houses legible from above.
    for y in LOW[1:-1]:
        m.box(.2, y, 7.75, 10.9, .22, .44, RED, top=EDGE)
    chimney(m, 3.5, LOW[1]-.2, 7.8, 1.0, .62, 9.3)
    chimney(m, 3.3, LOW[2]+.05, 7.8, 1.1, .62, 9.8)
    chimney(m, 2.6, LOW[3]+.05, 7.8, .85, .62, 9.0)
    deck(m, .1, 7.6, 5.0, 3.9, 8.32, 7.8, "b3a793", .9)
    deck(m, .4, 12.6, 3.8, 2.5, 8.3, 7.8, "947560", .9)
    for x, y in ((-.4, -2.7), (-1.9, 2.3), (2.4, 3.4), (-2.6, 11.5), (-2.1, 16.9), (.9, 18.2)):
        skylight(m, x, y, 7.97-.026*x)
    unit(m, -2.9, 13.7, 8.02)
    unit(m, 3.4, 11.7, 7.88)
    unit(m, 1.9, -1.3, 7.93)
    if m.detail:
        for x, y, z in ((3.1, -3.9, 7.8), (-3, 1.2, 8), (4.2, 7.7, 7.8), (3.7, 17.3, 7.8), (4.8, -19.9, 11.1)):
            m.column(x, y, z, .065, .62, "565d62", 6)


def build(m):
    low_run(m)
    north_end(m)
    tall_run(m)
    rear(m)
    rooftop(m)
