"""Offset glass houses on pale concrete plates, stacked above Tribeca."""
from art import clear_glass, curtain, edges, glass, metal, rectangle, window

PLACE = dict(name="56 Leonard Street", at=[-74.00630121, 40.71765161], angle=-30.602,
             group="tower", order=116, detail=77, view=[0, 0, 145.0, 17.11, 51.0, -28],
             anchor=[0, 0, 250.2], replace=[[-0.22, 0.56, 9, 9]])

SITE = [(6.9, -12.2), (22.6, -12.2), (22.6, 17.1), (-15.8, 17.1), (-15.8, 12.7), (-22.1, 12.8),
        (-22.6, -16.6), (6.9, -17.1)]
# The lobby stands back under the Church and Leonard corner.
LOBBY = [(6.9, -12.2), (22.3, -12.2), (22.3, 8.6), (14.2, 8.6), (14.2, 16.8), (-15.8, 16.8),
         (-15.8, 12.7), (-22.1, 12.8), (-22.6, -16.6), (6.9, -17.1)]

SLAB = "e6e1d5"
DECK = "cdcbc4"
FRAME = metal("d3dada")
SKIN = curtain("a3b3b8")
SHADE = curtain("7e929b")
RECESS = glass("71848c")
GUARD = clear_glass("c3d6da")
OCCUPIED = (window("93a3a8"), window("a3afb0"))

SHAFT = rectangle(0, 0, 27.4, 21.4)
FOOT, HEAD, FLOORS = 22, 197, 43
RISE = (HEAD-FOOT)/FLOORS
ROOF = 245.8


def guard(m, ring, z):
    for a, b in edges(ring):
        w = m.wall(a, b)
        w.panel(w.length/2, z, w.length, 1.02, GUARD, -.12)
        w.box(w.length/2, z+1.02, w.length, .09, .08, FRAME, -.12)


def house(m, x0, x1, y0, y1, z, top, skin=SKIN):
    """One glass volume on its own plate, with an open terrace above."""
    x, y, w, d = (x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0
    ring = rectangle(x, y, w, d)
    m.prism(rectangle(x, y, w+.63, d+.63), z, z+.62, SLAB, bottom=m.detail)
    m.prism(ring, z+.62, top, skin, DECK)
    # One occupied room on two faces, identical at both scales.
    walls = m.walls(ring)
    k = round(z*3+x0) % 4
    for side in (walls[k], walls[k-1]):
        n = max(1, round(side.length/2.6))
        side.panel((k % n+1 if k+1 < n else n/2)*side.length/n, z+.9, 1.9, top-z-1.4,
                   OCCUPIED[k % 2], .1)
    if not m.detail:
        return
    for side in walls:
        n = max(1, round(side.length/2.6))
        for j in range(n):
            side.panel((j+.5)*side.length/n, z+.62, .12, top-z-.62, FRAME, .07)
    guard(m, ring, top)


def level(m, x, y, w, d, z, top, split, shift):
    """Two interlocked houses that together fill one storey's envelope."""
    x0, x1, y0, y1 = x-w/2, x+w/2, y-d/2, y+d/2
    c = x0+w*split
    s = abs(shift)
    if shift > 0:
        house(m, x0, c, y0, y1-s, z, top)
        house(m, c, x1, y0+s, y1, z, top, SHADE)
    else:
        house(m, x0, c, y0+s, y1, z, top, SHADE)
        house(m, c, x1, y0, y1-s, z, top)


def balcony(m, wall, u, z, width, depth):
    """A cantilevered plate in front of a recessed dark room."""
    a, b = u-width/2, u+width/2
    t = z+.5
    p = wall.pt
    m.quad(p(a, z, depth), p(b, z, depth), p(b, t, depth), p(a, t, depth), SLAB)
    m.quad(p(a, z), p(a, z, depth), p(a, t, depth), p(a, t), SLAB)
    m.quad(p(b, z, depth), p(b, z), p(b, t), p(b, t, depth), SLAB)
    m.quad(p(a, t, depth), p(b, t, depth), p(b, t), p(a, t), DECK)
    wall.panel(u, t, width-.5, RISE-.75, RECESS, .1)
    if m.detail:
        m.quad(p(a, z), p(b, z), p(b, z, depth), p(a, z, depth), DECK)
        e, h = depth-.08, t+1.02
        m.quad(p(a, t, e), p(b, t, e), p(b, h, e), p(a, h, e), GUARD)
        m.quad(p(a, t), p(a, t, e), p(a, h, e), p(a, h), GUARD)
        m.quad(p(b, t, e), p(b, t), p(b, h), p(b, h, e), GUARD)
        wall.box(u, h, width, .09, .08, FRAME, e)


def shaft(m):
    m.prism(SHAFT, FOOT, HEAD, SKIN, DECK)
    walls = m.walls(SHAFT)
    # Whole-floor houses that push through the shaft between balconies.
    houses = {9: 1, 18: 3, 26: 0, 27: 2, 35: 1, 39: 3}
    for i in range(FLOORS):
        z = FOOT+RISE*i
        for k, wall in enumerate(walls):
            if i and (m.detail or i % 4 == 1):
                wall.panel(wall.length/2, z, wall.length, .5, SLAB, .08)
            if houses.get(i) == k:
                w = wall.length*.62
                u = w/2 if i % 2 else wall.length-w/2
                wall.box(u, z, w+.5, 3.3, .55, SLAB, 1.62)
                wall.box(u, z+.55, w, 3, RISE-.55, SKIN, 1.5, top=DECK)
                continue
            # Places drift from floor to floor so plates never align in a column.
            for j in range(2 if (i+k) % 3 else 1):
                width = (6.2, 8.4, 5.2, 7.4, 9.2)[(2*i+3*j+k) % 5]
                depth = (3.3, 4.6, 2.6, 3.9)[(i+2*j+k) % 4]
                drift = (0, 2.4, .9, 3.3)[(3*i+j+k) % 4]
                u = width/2+drift if j == 0 else wall.length-width/2-drift*.6
                # The neighbour to the south rises to 43 m beside the notch.
                if k == 0 and z < 44:
                    depth = 1.2
                balcony(m, wall, u, z, width, depth)
            # Scattered occupied rooms, identical at both scales.
            if (7*i+5*k) % 9 < 3:
                n = round(wall.length/2.6)
                b = (5*i+3*k) % (n-1)
                wall.panel((b+.5)*wall.length/n, z+.75, 1.9, RISE-1.2,
                           OCCUPIED[(i+k) % 2], .13)
    if m.detail:
        for wall in walls:
            n = round(wall.length/2.6)
            for j in range(n+1):
                wall.panel(.07+(wall.length-.14)*j/n, FOOT, .13, HEAD-FOOT, FRAME, .06)


def street(m):
    m.prism(LOBBY, -3.4, 6.4, glass("43535b"), cap=False)
    m.prism(SITE, 6.4, 7.1, SLAB, DECK, bottom=True)
    for k, wall in enumerate(m.walls(LOBBY)):
        n = max(1, round(wall.length/2.9))
        for j in range(n):
            u = (j+.5)*wall.length/n
            if (3*j+k) % 5 == 1 and wall.length > 6:
                wall.panel(u, .4, wall.length/n-.5, 3.1, OCCUPIED[0], .05)
            if m.detail:
                wall.panel(j*wall.length/n+.07, 0, .12, 6.4, FRAME, .08)
        if m.detail:
            wall.panel(wall.length/2, 3.7, wall.length, .13, FRAME, .09)
    if m.detail:
        guard(m, SITE, 7.1)


def crown(m):
    storeys = [
        (-2, 1, 32, 23, .58, 4.2), (3, -2, 29, 26, .40, -5.0), (0, 3, 26, 24, .62, 3.6),
        (-4, -3, 29, 20, .45, -2.6), (1.5, 1.5, 35, 22, .55, 4.4), (3, -3, 23, 27, .42, -5.6),
        (-3.8, .4, 26, 20, .60, 2.8), (-1, 3.6, 30, 20, .38, -3.2), (3.8, 0, 24, 23, .56, 4.6)]
    z, step = HEAD, (ROOF-HEAD)/10
    for i, (x, y, w, d, split, shift) in enumerate(storeys):
        top = z+step+(.35 if i % 2 else -.35)
        if i == 8:
            top = ROOF-step
        level(m, x, y, w, d, z, top, split, shift)
        z = top
    house(m, -15.6, 8.4, -12.2, 7.4, z, ROOF)


def rooftop(m):
    """Screened coolers, plant block, twin tanks and the facade crane."""
    z, top = ROOF, 250.2
    x0, x1, y0, y1 = -15.6, -2.2, -12.2, -2.6
    t = .45
    cx, cy = (x0+x1)/2, (y0+y1)/2
    for x, y, w, d in ((cx, y0+t/2, x1-x0, t), (cx, y1-t/2, x1-x0, t),
                       (x0+t/2, cy, t, y1-y0-2*t), (x1-t/2, cy, t, y1-y0-2*t)):
        m.box(x, y, z, w, d, top-z, SLAB, bottom=False)
    m.cap(rectangle(cx, cy, x1-x0-2*t, y1-y0-2*t), z+.05, "6b7072")
    for y in (cy-2.1, cy+2.1):
        m.box(cx, y, z+.05, 11.2, 2.9, 2.5, metal("8d9697"), bottom=False)
        if m.detail:
            for j in range(7):
                m.column(cx+1.55*(j-3), y, z+2.55, .62, .16, "343c40", 8)
    m.box(3.3, -7.3, z, 8.6, 8.4, 2.9, "e9e6de", top="f0eee8", bottom=False)
    m.box(-2.6, .2, z, 9.5, 3.2, 2.2, "dcd8ce", top="e9e6de", bottom=False)
    for x in (-5.6, -2.1):
        n = 12 if m.detail else 7
        m.column(x, 4.4, z, 1.5, 3.0, "9a7354", n, cap=False)
        m.column(x, 4.4, z+3.0, 1.62, .8, "7f6450", n, upper=.1)
    m.box(5.2, 4.0, z, 5.2, 5.6, .14, "bf9f78", bottom=False)
    m.box(-12.3, 2.6, z, 4.4, 5.2, .16, "aeb1ac", bottom=False)
    # Parked just under the parapet line, clear of the plant block.
    crane = metal("c5c9c6")
    m.box(-7.8, -.6, z, 1.2, 1.2, 3.5, crane, bottom=False)
    m.beam((-13.6, .2, z+3.7), (-3.8, -1.2, z+3.9), .32, crane, 4)
    if m.detail:
        m.box(4.6, -8.2, z+2.9, 2.6, 2.2, .8, metal("a9b0b1"), bottom=False)
        m.box(1.4, -5.6, z+2.9, 1.6, 2.6, .6, metal("a9b0b1"), bottom=False)


def build(m):
    street(m)
    # Interlocking low houses step out over the lobby.
    level(m, -1, 0, 35.4, 23.3, 7.1, 12.9, .55, 3.4)
    level(m, 1.6, 1.9, 37.4, 26.2, 12.9, 18.5, .42, -4.2)
    level(m, -3.2, .7, 33.2, 24.8, 18.5, 22, .60, 2.4)
    shaft(m)
    crown(m)
    rooftop(m)
