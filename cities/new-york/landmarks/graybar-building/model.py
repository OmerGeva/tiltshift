"""Graybar Building, from the Lexington Avenue portals to the stepped roofs.

+X faces Lexington Avenue, +Y faces 44th Street. The setbacks are nested
tiers. Windows sit on one shared grid, so bays line up through every setback.
"""
from math import ceil, floor
from art import ashlar, brass, brick, glass, metal, rectangle, warm, window

PLACE = dict(name="Graybar Building", at=[-73.9758553, 40.75269585],
             angle=-28.88, group="tower", replace=[[0, 1, 8, 8]],
             view=[4, 0, 58, 17.85, 40, -86], detail=60)

BUFF = brick("d9bf9d")
STONE = ashlar("dccfb9")
TRIM = "e6dac5"
CARVED = "c9bba4"
BLACK = "3c3d42"
DARK = glass("4b5a66")
LIT = window("7b7061")
SHOP = warm("665f55")
BRONZE = metal("96733f")
GILT = brass("d3a84f")
OLIVE = metal("7f7b58")
IRON = metal("33383b")
TAR = "6d6b6d"
PALE = "b9b0a4"
TERRACE = "ab8d7f"
PLANT = "a7a9a8"

BAY, STOREY, FIRST = 3.25, 3.54, 11.5
COURT = -3.15             # middle of the Lexington light court
WINGS = (-27.55, 21.3)    # middles of the two street wings
SOUTH, NORTH, WEST, EAST = -37.4, 38.15, -40.95, 41.4

# Survey roof steps, lowest first. Each ring runs counterclockwise.
TIERS = [
    (11.5, 54, TERRACE, [
        (WEST, SOUTH), (-23.7, SOUTH), (-23.7, -12.7), (-6.9, -12.7), (-6.9, SOUTH),
        (EAST, SOUTH), (EAST, -17.8), (20.4, -17.8), (20.4, 11.5), (EAST, 11.5),
        (EAST, 31.1), (-6.9, 31.1), (-6.9, 6.3), (-23.7, 6.3), (-23.7, 31.1), (WEST, 31.1)]),
    (54, 62.2, TERRACE, [
        (WEST, SOUTH), (-23.7, SOUTH), (-23.7, -12.7), (-6.9, -12.7), (-6.9, SOUTH),
        (33.8, SOUTH), (33.8, -34.05), (EAST, -34.05), (EAST, -21.05), (33.8, -21.05),
        (33.8, -17.8), (20.4, -17.8), (20.4, 11.5), (33.8, 11.5), (33.8, 14.8),
        (EAST, 14.8), (EAST, 27.8), (33.8, 27.8), (33.8, 31.1), (-6.9, 31.1),
        (-6.9, 6.3), (-23.7, 6.3), (-23.7, 31.1), (WEST, 31.1)]),
    (62.2, 68.1, TERRACE, [
        (WEST, SOUTH), (-23.7, SOUTH), (-23.7, -12.7), (-6.9, -12.7), (-6.9, SOUTH),
        (33.8, SOUTH), (33.8, -17.8), (20.4, -17.8), (20.4, 11.5), (33.8, 11.5),
        (33.8, 31.1), (-6.9, 31.1), (-6.9, 6.3), (-23.7, 6.3), (-23.7, 31.1), (WEST, 31.1)]),
    (68.1, 83.1, TERRACE, [
        (WEST, SOUTH), (-23.7, SOUTH), (-23.7, -12.7), (-6.9, -12.7), (-6.9, SOUTH),
        (33.8, SOUTH), (33.8, -17.8), (15, -17.8), (15, 11.5), (33.8, 11.5),
        (33.8, 31.1), (-6.9, 31.1), (-6.9, 6.3), (-23.7, 6.3), (-23.7, 31.1), (WEST, 31.1)]),
    (83.1, 104.5, TAR, [
        (WEST, SOUTH), (-23.7, SOUTH), (-23.7, -12.7), (-6.9, -12.7), (-6.9, SOUTH),
        (29.1, SOUTH), (29.1, -17.8), (15, -17.8), (15, 11.5), (29.1, 11.5),
        (29.1, 31.1), (-6.9, 31.1), (-6.9, 6.3), (-23.7, 6.3), (-23.7, 31.1), (WEST, 31.1)]),
    (104.5, 108, TERRACE, [
        (-10.8, -12.7), (-6.9, -12.7), (-6.9, SOUTH), (20.6, SOUTH), (20.6, -33.8),
        (29.1, -33.8), (29.1, -21.4), (20.6, -21.4), (20.6, -17.8), (15, -17.8),
        (15, 11.5), (20.6, 11.5), (20.6, 15.2), (29.1, 15.2), (29.1, 27.3),
        (20.6, 27.3), (20.6, 31.1), (-6.9, 31.1), (-6.9, 6.3), (-10.8, 6.3)]),
    (108, 111.7, TAR, [
        (-10.8, -12.7), (-6.9, -12.7), (-6.9, -31.6), (-.8, -31.6), (-.8, SOUTH),
        (14.3, SOUTH), (14.3, -31.1), (29.1, -31.1), (29.1, -24.2), (9.5, -24.2),
        (9.5, -17.8), (15, -17.8), (15, 11.5), (9.7, 11.5), (9.7, 17.7),
        (29.1, 17.7), (29.1, 24.9), (14.7, 24.9), (14.7, 31.1), (-1.3, 31.1),
        (-1.3, 25.1), (-6.9, 25.1), (-6.9, 6.3), (-10.8, 6.3)]),
]
# Penthouse volumes standing on the top tier: x, y, width, depth, top, roof.
BLOCKS = [(11, -3.3, 8, 18.2, 116.4, TERRACE), (6.65, 20.4, 11.1, 8.4, 114.4, TAR),
          (7.3, -26.2, 11.8, 10, 114.5, PLANT), (18.8, -27.65, 11.2, 6.8, 117, TAR)]
CORE = [(-10.8, -12.8), (-2.1, -12.8), (-2.1, -18.8), (7, -18.8),
        (7, 12.4), (-2.1, 12.4), (-2.1, 6.3), (-10.8, 6.3)]


def inside(p, ring):
    odd = False
    for (a, b), (c, d) in zip(ring, ring[1:]+ring[:1]):
        if (b > p[1]) != (d > p[1]) and p[0] < a+(p[1]-b)*(c-a)/(d-b):
            odd = not odd
    return odd


def occupied(x, y, k):
    v = round(x*7)*131 + round(y*7)*197 + k*311
    return (v*v//41 + v*17) % 23 < 3


def centres(w):
    """Shared window centres that fit on a wall, as (distance, world x, world y)."""
    along_y = abs(w.sn) > .5
    a, b = (w.a[1], w.b[1]) if along_y else (w.a[0], w.b[0])
    origin = COURT if along_y else EAST-1.65
    low, high = min(a, b)+1.25, max(a, b)-1.25
    for i in range(ceil((low-origin)/BAY-.02), floor((high-origin)/BAY+.02)+1):
        p = origin+i*BAY
        s = abs(p-a)
        yield (s, *w.xy(s))


def banded(w, x, y):
    """Bays with black brick between their windows."""
    if w.sn > .5:                                  # facing Lexington Avenue
        if x < 21:
            return COURT-15 < y < COURT+15
        return min(abs(y-c) for c in WINGS) < 2
    if abs(w.cs) > .5 and x > 8:                   # sides of the wings
        court = -18 < y < 12
        return x < 28 if court else 12 < x < 19
    return False


def exposed(a, b, upper):
    """Parts of a tier edge that still have open sky above them."""
    dx, dy = b[0]-a[0], b[1]-a[1]
    n = abs(dx)+abs(dy)
    ux, uy = dx/n, dy/n
    cuts = sorted({0, n, *(t for x, y in upper
                          if 0 < (t := (x-a[0])*ux+(y-a[1])*uy) < n)})
    start = None
    for s, e in zip(cuts, cuts[1:]):
        mid = (s+e)/2
        clear = not inside((a[0]+ux*mid-uy*.2, a[1]+uy*mid+ux*.2), upper)
        if clear and start is None:
            start = s
        if not clear and start is not None:
            yield start, s
            start = None
    if start is not None:
        yield start, n


def windows(m, w, low, high, skip=None):
    for s, x, y in centres(w):
        rows = [k for k in range(ceil((low-FIRST-.5)/STOREY), 32)
                if FIRST+k*STOREY+2.75 < high]
        if skip:
            rows = [k for k in rows if not skip(y, k)]
        if not rows:
            continue
        z0 = FIRST+rows[0]*STOREY+.65
        z1 = FIRST+rows[-1]*STOREY+2.75
        dark = banded(w, x, y)
        if dark or not m.detail:
            w.panel(s, z0, 1.5, z1-z0, BLACK if dark else "94836f", .05)
        for k in rows:
            on = occupied(x, y, k)
            if m.detail or on:
                z = FIRST+k*STOREY+.65
                w.panel(s, z, 1.5, 2.1, LIT if on else DARK, .1)
                if m.detail and w.sn > .5:
                    w.panel(s, z+1.02, 1.5, .1, BLACK, .14)


def portal_zone(y, k):
    return k < 2 and min(abs(y-c) for c in WINGS) < 6


def tower(m):
    for i, (low, high, roof, ring) in enumerate(TIERS):
        m.prism(ring, low, high, BUFF, cap=roof)
        upper = TIERS[i+1][3] if i+1 < len(TIERS) else []
        for w in m.walls(ring):
            street = i == 0 and w.sn > .5 and w.a[0] > 40
            windows(m, w, low, high, portal_zone if street else None)
            for s, e in exposed(w.a, w.b, upper):
                w.panel((s+e)/2, high-.75, e-s, .75, TRIM, .12)
                if m.detail:
                    w.box((s+e)/2, high, e-s, .4, .95, TRIM, -.2)


def fan(m, x, y, z, r):
    m.column(x, y, z, r, .5, IRON, 12, cap="4d5356")
    m.box(x, y, z+.52, r*1.7, .22, .06, PALE, bottom=False)
    m.box(x, y, z+.52, .22, r*1.7, .06, PALE, bottom=False)


def roofs(m):
    for x, y, w, d, top, tint in BLOCKS:
        m.box(x, y, 111.7, w, d, top-111.7, BUFF, top=tint, bottom=False)
    m.prism(CORE, 111.7, 119.5, BUFF, cap=PALE)
    for w in m.walls(CORE):
        w.panel(w.length/2, 118.8, w.length, .7, TRIM, .08)
    # The raised centre above the court: dark slots between four water spouts.
    front = m.wall((15, -12.4), (15, 5.8))
    front.panel(9.1, 115.6, 18.2, .8, TRIM, .1)
    for i in range(5):
        front.panel(9.1+(i-2)*2.2, 111.9, .85, 3.1, BLACK, .1)
    for i in range(4):
        front.box(9.1+(i-1.5)*2.2, 112.9, .6, 1.5, .65, TRIM, .7)
        front.box(9.1+(i-1.5)*2.2, 111.2, .5, .7, 1.7, TRIM, .3)
    m.box(11.75, -3.1, 116.4, 2.9, 10.8, 2.5, PLANT, bottom=False)
    # The set-back middle of the court wall, two floors above its shoulders.
    m.box(17.7, -3.3, 68.1, 5.4, 11.3, 4.2, STONE, top=TERRACE, bottom=False)
    # Bulkhead and cooling towers on the plain western slab.
    m.box(-28.8, 2, 104.5, 10.1, 8.5, 3, BUFF, top=TAR, bottom=False)
    m.box(-29, -24.7, 104.5, 6.6, 11, 6.7, PLANT, bottom=False)
    for j in (-1, 0, 1):
        fan(m, -29, -24.7+j*3.5, 111.2, 1.55)
        fan(m, -2.55, -25+j*3.7, 114, 1.15)
    m.box(-2.55, -25, 111.7, 2.7, 11.4, 2.3, PLANT, bottom=False)
    if not m.detail:
        return
    for x, y in ((37.1, -12.2), (29.3, -13.6), (28.8, -2), (37.3, 0)):
        m.box(x, y, 11.5, 2.1, 2.2, 1.9, PLANT, bottom=False)
        m.column(x, y, 13.4, .8, .3, IRON, 8)
    for x, y in ((2, 8), (4, 2), (2.5, -5), (4.5, -13), (-6, 1), (-5.5, -6)):
        m.column(x, y, 119.5, .65, .9, IRON, 8)
    m.box(2.2, -3, 119.5, .5, 30, .5, TRIM, bottom=False)
    # Small units, skylights and vents. Kept to repeated boxes.
    for i, (x, y) in enumerate(((-36, 26), (-31, 24), (-27, 27), (-34, 20), (-29, 18),
                                (-37, 12), (-30, 12), (-37, 0), (-36, -9), (-28, -8),
                                (-15, 2), (-13, -9), (-18, -10))):
        m.box(x, y, 104.5, 1.6+i % 3*.6, 1.4+i % 2, 1+i % 4*.3, PLANT, bottom=False)
    for y in (29.3, 4, -15, -35.6):
        m.box(-39.6, y, 104.5, 2.1, 3, 2.6, BUFF, top=TAR, bottom=False)
    for x, y in ((3, 28), (9, 28), (18, 21), (24, 21), (3, -34), (9, -34)):
        m.box(x, y, 111.7, 2.4, 1.6, 1.3, PLANT, bottom=False)


def figure(w, s):
    """A plain raised tablet with a robed outline, suggesting the 1926 reliefs."""
    w.box(s, 12.4, 2.1, .3, 6.9, TRIM, .72)
    if w.model.detail:
        w.panel(s, 13, 1.7, 5.9, CARVED, .9)
        w.box(s, 14.4, .95, .24, 3.1, TRIM, .98)
        w.box(s, 17.6, .5, .3, .75, TRIM, .98)
        w.panel(s-.2, 13.1, .4, 1.3, TRIM, .95)


def street_portal(m, w, s, terminal):
    # Stone surround, proud of the wall so the entrance reads as a recess.
    for k in (-1, 1):
        w.box(s+k*3.7, 0, 1.5, .6, 11.5, STONE, .3)
        figure(w, s+k*4.75)
    w.box(s, 9.9, 5.9, .6, 1.6, STONE, .3)
    w.box(s, 11.5, 12, .6, 7.8, STONE, .3, top=TRIM)
    w.panel(s, 0, 5.9, 8.6, SHOP if not terminal else DARK, .06)
    m.quad(w.pt(s-2.95, 8.3, .08), w.pt(s+2.95, 8.3, .08),
           w.pt(s+2.95, 9.9, .6), w.pt(s-2.95, 9.9, .6), CARVED)
    for k in (-1, 0, 1):
        w.panel(s+k*1.4, 12.1, .85, 2.3, DARK, .66)
    # Blue and gold tiles between three windows.
    w.panel(s, 15.55, 6, 2.15, "343d5e", .66)
    for k in range(4):
        w.panel(s+(k-1.5)*1.6, 15.7, .65, 1.85, GILT, .7)
    for k in (-1, 0, 1):
        w.panel(s+k*1.6, 15.7, .78, 1.85, LIT if k == 0 else DARK, .7)
    if terminal:
        for u, wide in ((0, 6.8), (-7.05, 4.9), (7.05, 4.9)):
            w.panel(s+u, 0, wide-1.2 if u else 5.7, 3.8, SHOP, .12)
            w.box(s+u, 4, wide, 3, .75, OLIVE, 1.55)
            if m.detail:
                w.box(s+u, 3.93, wide-.5, 2.6, .06, warm("e1b06b"), 1.55)
                m.light(*w.pt(s+u, 3.6, 2), 6, "ffc27a")
                for k in (-1, 0, 1):
                    q = s+u+k*(1.9 if u == 0 else 1.75)
                    top = 9.2 if u == 0 else 6.6
                    m.beam(w.pt(q, 4.75, 2.6), w.pt(q, top, .35), .11, TRIM, 4)
                    if u == 0:    # the cones that keep rats off a ship's hawser
                        m.beam(w.pt(q, 6.6, 1.7), w.pt(q, 7.1, 1.45), .36, BRONZE, 7, .1)
                    else:
                        w.box(q, 6.4, .75, .8, 1.2, TRIM, .4)
    else:
        for k in (-1, 1):
            w.panel(s+k*7.05, .5, 4.4, 3.9, SHOP, .1)
            w.panel(s+k*7.05, 4.4, 4.4, .8, BRONZE, .12)
            for j in (-1, 0, 1):
                w.panel(s+k*7.05+j*1.35, 6.9, .8, 2.5, DARK, .1)
        w.panel(s, 3.7, 5.9, .8, BRONZE, .2)
    if m.detail:
        for j in range(5):
            w.panel(s+(j-2)*1.18, 0, .12, 8.3, BRONZE, .16)
        for z in (5.6, 7):
            w.panel(s, z, 5.9, .12, BRONZE, .18)


def court_front(m, w, s):
    """Shops, the middle entrance and the flagpole below the light court."""
    for u in (-11.8, -5.9, 5.9, 11.8):
        w.panel(s+u, .2, 4.9, 6.4, BRONZE, .06)
        w.panel(s+u, .6, 4.5, 2.7, SHOP, .1)
        w.panel(s+u, 4.2, 4.5, 2.1, SHOP if u in (-5.9, 11.8) else DARK, .1)
        w.panel(s+u, 3.3, 4.5, .8, BLACK, .12)
    for k in (-1, 1):
        w.panel(s+k*9.6, 8.1, 9.5, 2.5, BUFF, .06)
        for i in range(6):
            w.panel(s+k*(5.9+i*1.46), 8.6, .5, 1.45, DARK, .1)
        w.box(s+k*9.65, 11.3, 9.9, .55, .7, TRIM, .2)
        figure(w, s+k*3.6)
    w.box(s, 7.2, 9.4, .6, 5.6, STONE, .3, top=TRIM)
    w.box(s, 12.8, 5.6, .6, .7, TRIM, .3)
    w.panel(s, 0, 4.8, 3.9, SHOP, .1)
    for k in (-1, 0, 1):
        w.panel(s+k*1.55, 4.6, 1.05, 2.5, BRONZE, .1)
    w.box(s, 3.9, 5.2, 2, .55, BRONZE, 1)
    x, y = w.xy(s, 1.15)
    m.column(x, y, 7.8, .3, 3.9, IRON, 6, .45)
    m.column(x, y, 11.7, .65, 1.9, GILT, 6)
    m.column(x, y, 13.6, .16, 22, "ded9cd", 6, .08)
    if m.detail:
        w.box(s, 7.5, 1.1, 1.3, .5, TRIM, .8)
        for z in (11.6, 13.5):
            m.column(x, y, z, .78, .22, IRON, 6)
        m.column(x, y, 35.6, .2, .35, GILT, 6)
        for k in (-1, 1):
            w.box(s+k*3, 3.4, .3, .3, 1.7, warm("ffe0a8"), .25)
        m.light(*w.pt(s, 3.6, 1.8), 6, "ffc27a")


def base(m):
    ring = [(WEST, SOUTH), (EAST, SOUTH), (EAST, NORTH), (WEST, NORTH)]
    m.prism(ring, -2, 11.5, STONE, cap=TAR)
    south, front, north, west = m.walls(ring)
    front.panel(front.length/2, 0, front.length, .55, "7d7772", .03)
    street_portal(m, front, WINGS[0]-SOUTH, True)
    street_portal(m, front, WINGS[1]-SOUTH, False)
    court_front(m, front, COURT-SOUTH)
    # Low shop at the 44th Street corner.
    s = 34.62-SOUTH
    front.panel(s, .3, 5.7, 6.8, BRONZE, .06)
    front.panel(s, .5, 5.3, 2.8, SHOP, .1)
    front.panel(s, 4.2, 5.3, 2.7, DARK, .1)
    front.box(s, 11.3, 7, .55, .8, TRIM, .2)
    for k in (-1, 0, 1):
        front.panel(s+k*1.7, 8.7, .6, 1.5, DARK, .1)
    # Service fronts on the private streets behind the terminal.
    for i in range(9):
        west.panel(6+i*8, .3, 5.6, 4.6, BLACK, .06)
    for i in range(18):
        north.panel(4+i*4.4, 7.3, 1.9, 2.3, LIT if i % 7 == 2 else DARK, .06)
    if m.detail:
        for w in (north, west):
            w.panel(w.length/2, 10.8, w.length, .7, TRIM, .08)


def build(m):
    base(m)
    tower(m)
    roofs(m)
