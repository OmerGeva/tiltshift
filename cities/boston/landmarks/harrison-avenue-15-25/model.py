"""15-25 Harrison Avenue, a vacant five-storey painted brick block in Chinatown."""
from art import brick, glass, metal

# Survey corners, southwest first and counterclockwise.
RING = [(-5.85, -9.87), (8.15, -9.17), (5.06, 10.38), (-7.71, 9.13)]
PLACE = dict(name="15–25 Harrison Avenue", at=[-71.0614584, 42.3519617], angle=0,
             group="building", view=[1, 0, 8.5, 19.35, 50, -150], detail=52,
             replace=[RING])

PAINT = brick("cfc3ad")
TRIM = "d8cebb"
PATCH = "d6d1c6"
RED = brick("9a4a3e")
CORBEL = "8a4037"
SHOP = "6d443b"
BOARD = "8b6f58"
FRAME = "494846"
GLASS = glass("303a44")
ROOF = "7d7f80"
PALE = "b7b9b8"
STEEL = metal("b9bec0")

BAYS = [2.15, 5.15, 8.6, 11.2, 14.65, 17.65]
PIERS = [6.95, 12.85]
FLOORS = [(7.45, 2.35, False), (11.2, 2.45, True), (15.2, 2.3, False)]


def segment(w, s, z, width, h, tint, out, rise=.24, n=6):
    """A window head with a shallow arc."""
    top = [(s+width*(i/n-.5), z+h-rise+rise*(1-(2*i/n-1)**2)) for i in range(n+1)]
    foot = w.pt(s, z, out)
    pts = [(s+width/2, z)] + top[::-1] + [(s-width/2, z)]
    for (a, b), (c, d) in zip(pts, pts[1:]):
        w.model.tri(foot, w.pt(a, b, out), w.pt(c, d, out), tint)


def opening(w, s, z, h, arched, fine):
    width = 1.16
    if arched:
        segment(w, s, z, width, h, GLASS, .05)
    else:
        w.panel(s, z, width, h, GLASS, .05)
    if not fine:
        return
    w.box(s, z-.16, width+.34, .22, .16, TRIM, .11)
    w.box(s, z+h*.49, width, .07, .08, FRAME, .085)
    for d in (-1, 1):
        w.box(s+d*(width/2-.035), z, .07, .07, h-(.24 if arched else 0), FRAME, .085, False)
    if arched:
        # Hood follows the arch and turns down at its ends.
        r = width/2+.16
        path = [w.pt(s+r*(i/3-1), z+h+.08-.3*(i/3-1)**2, .1) for i in range(7)]
        w.model.rail(path, .085, TRIM, 4)
    else:
        w.box(s, z+h, width+.3, .14, .22, TRIM, .07)


def front(w, fine):
    n = w.length
    # Patched render over the lost second-storey openings, then the closed shops.
    w.box(n/2, 3.45, n-.06, .1, 3.35, PATCH, .05)
    w.box(n/2, -.5, n-.04, .18, 3.72, SHOP, .09)
    w.box(n/2, 3.22, n, .34, .26, TRIM, .17)
    for z, h, arched in FLOORS:
        for s in BAYS:
            opening(w, s, z, h, arched, fine)
    # The narrow centre pair sits between two flat piers.
    for s in PIERS:
        w.box(s, 6.8, .5, .2, 12.1, TRIM, .1)
    for z in (10.35, 14.25):
        w.box(n/2, z, PIERS[1]-PIERS[0]-.5, .26, .3, "c5b49a", .13)
    w.box(n/2, 18.85, n, .22, .55, CORBEL, .11)
    w.box(n/2, 19.4, n+.1, .46, .5, RED, .18)
    w.box(n/2, 19.9, n+.2, .64, .22, CORBEL, .2)
    for s in PIERS:
        w.box(s, 18.35, .72, .62, 2.05, TRIM, .31)
        w.box(s, 20.4, .92, .8, .2, TRIM, .3)
        w.box(s, 20.6, .56, .5, .72, TRIM, .3)
        w.model.column(*w.xy(s, .3), 21.32, .3, .52, TRIM, 6, .08)
    if not fine:
        return
    for i in range(33):
        s = .45+(n-.9)*i/32
        if min(abs(s-p) for p in PIERS) > .5:
            w.box(s, 18.62, .24, .18, .3, CORBEL, .09)
    for s in (2.15, 5.15, 14.65, 17.65):
        w.panel(s, 18.02, .72, .32, "cbbda5", .04)
    # Boarded shopfronts and two plain doors. No signs or mural.
    for s, width in ((2.6, 3.7), (8.3, 3.3), (12.2, 2.6), (17.0, 3.9)):
        w.box(s, .55, width, .08, 2.05, BOARD, .22)
        w.box(s, 2.68, width, .12, .12, FRAME, .24)
    for s in (5.45, 14.2):
        w.panel(s, 0, 1.05, 2.45, "34383a", .2)
    for s in (5.4, 14.4):
        w.box(s, 4.35, 2.8, .05, .12, "cfc8bb", .11)


def rear(w, fine):
    # Rear openings are known to be boarded. Their count is estimated.
    for z, h, _ in [(3.6, 2.1, False)]+FLOORS:
        for i in range(5):
            s = w.length*(i+.5)/5
            w.panel(s, z, 1.05, 2.05, BOARD if (i+int(z)) % 3 else GLASS, .04)
            if fine:
                w.box(s, z-.14, 1.3, .16, .14, TRIM, .08)


def stack(m, ring, z, top, cap=TRIM):
    """Masonry above the roof. Paint only on the face toward the car park."""
    for w in m.walls(ring):
        north = w.cs < -.7
        m.quad(w.pt(0, z), w.pt(w.length, z), w.pt(w.length, top), w.pt(0, top),
               PAINT if north else RED)
    m.cap(ring, top, cap)


def roof(m):
    sw, se, ne, nw = RING
    m.cap(RING, 19.7, ROOF)
    # Pale repair and low rear membrane strip, placed by eye.
    m.prism([(-4.3, -8.8), (7.0, -8.2), (5.7, 2.4), (-4.9, 3.6)], 19.7, 19.78, PALE)
    m.prism([(-6.35, -3.0), (-4.55, -2.9), (-5.35, 6.2), (-7.1, 6.0)], 19.7, 20.05, "5f6467")
    for i, w in enumerate(m.walls(RING)):
        if i != 1:
            m.box(*w.xy(w.length/2, -.16), 19.7, w.length, .32, .3, PAINT, w.angle, TRIM, False)
    # Measured masonry masses along the north party wall.
    stack(m, [(-1.64, 5.75), (.87, 6.05), (.46, 9.56), (-2.06, 9.27)], 19.7, 21.73)
    stack(m, [(-7.48, 6.78), (-3.82, 7.14), (-3.21, 8.86), (-3.28, 9.52), (-7.66, 9.08)], 19.7, 21.73)
    stack(m, [(-7.44, 6.82), (-6.46, 6.92), (-6.62, 8.53), (-7.6, 8.43)], 21.73, 24.12, "6b5048")
    # Round vent within the surveyed rooftop envelope.
    m.column(1.97, 8.25, 19.7, .8, 1.7, STEEL, 12, cap=False)
    m.column(1.97, 8.25, 21.4, .8, .45, STEEL, 12, .28)
    # Slim corner post seen from the street. Height estimated.
    m.box(4.55, 9.85, 19.95, .5, .5, 1.55, PAINT, .1, TRIM, False)
    if m.detail:
        m.box(3.2, 5.2, 19.7, 1.1, .8, .7, metal("8f9698"), .1, bottom=False)
        for x, y in ((-2.6, 4.6), (2.6, -5.4), (-3.2, -6.6)):
            m.column(x, y, 19.7, .1, .75, STEEL, 6)


def build(m):
    for w in m.walls(RING):
        m.quad(w.pt(0, -.8), w.pt(w.length, -.8), w.pt(w.length, 19.7), w.pt(0, 19.7), PAINT)
    south, east, north, west = m.walls(RING)
    front(east, m.detail)
    rear(west, m.detail)
    roof(m)
    # Lower whitewash and exposed brick on the blind north wall.
    north.panel(north.length/2, 0, north.length-.1, 1.7, PATCH, .04)
    if m.detail:
        for s, z, width, h, color in ((2.0, 17.7, 1.6, .7, "b98a78"), (4.3, 18.6, 1.9, .5, "b98a78"),
                                      (8.6, 18.2, 1.3, .9, "b98a78"), (6.1, 11.3, .8, 1.1, "aaa69c")):
            north.panel(s, z, width, h, color, .04)
