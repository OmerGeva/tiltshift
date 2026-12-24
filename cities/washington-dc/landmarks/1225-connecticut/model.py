"""1225 Connecticut Avenue. Glass offices, open corner lantern and raised penthouse."""
from art import (clear_glass, glass, leaf, metal, pavers, rectangle, warm, washed)

PLACE = dict(
    name="1225 Connecticut Avenue",
    at=[-77.0411053, 38.9069811],
    angle=0,
    group="building",
    detail=62,
    replace=[[0, 0, 4, 4]],
    view=[-6, 0, 15, 18.35, 57, 128],
)

# Survey elevations above local ground. Floor lines divide the surveyed rise.
BASE, ROOF, PEAK = 4.7, 28.02, 36.3
FLOORS = 7
RISE = (ROOF-BASE)/FLOORS
LANTERN = 33.7

pane = glass("4d7b80")
slot = glass("2c464f")
shop = glass("2b3a40")
spandrel = "95b6b3"
frame = "b9cac7"
steel = metal("74736f")
white = washed("e6e9e5")
clear = clear_glass("a5d0d0")
room = [warm("56797c"), warm("4f7377"), warm("5f7d7c")]

BODY = [(-36.75, -18.2), (26.4, -18.2), (26.4, -17.9), (28.3, -17.9), (28.3, -18.35),
        (37.1, -18.35), (37.1, 18.55), (28.3, 18.55), (28.3, 18.05), (26.3, 18.05),
        (26.3, 18.55), (16.3, 18.55), (16.3, 18.05), (14.3, 18.05), (14.3, 18.55),
        (4.2, 18.55), (4.2, 18.05), (2.4, 18.05), (2.4, 18.55), (-7.7, 18.55),
        (-7.7, 18.05), (-9.6, 18.05), (-9.6, 18.55), (-19.7, 18.55), (-19.7, 18.05),
        (-21.7, 18.05), (-21.7, 18.55), (-37.25, 18.55), (-37.25, 8.4), (-36.75, 8.4)]
# The lower four office floors step forward and wrap the south-west corner.
BOX = [(-37.25, -18.9), (-31.2, -18.9), (-31.2, -18.2), (-36.75, -18.2),
       (-36.75, 5), (-37.25, 5)]


def glazing(m, w, seed, first, last, joint=1.58, lamps=True):
    """Floor-height glass with pale spandrels, slim mullions and a few lit rooms."""
    c, z = w.length/2, BASE+first*RISE
    h = (last-first)*RISE
    n = max(1, round(w.length/joint))
    step = w.length/n
    for j in range(first, last):
        a = BASE+j*RISE
        w.panel(c, a, w.length, .62, spandrel, .05)
        for k in range(n if lamps else 0):
            # Occupied rooms cluster in pairs and shift from floor to floor.
            if (5*(k//2)+7*j+3*seed+(k//2)*j) % 13 < 2:
                w.panel((k+.5)*step, a+.7, step-.14, RISE-.78,
                        room[(j+k//2+seed) % 3], .045)
    if not m.detail:
        return
    for k in range(n+1):
        w.panel(min(max(k*step, .05), w.length-.05), z, .1, h, frame, .085)
    for k in range(1, n, 2):
        # Pale perimeter columns read through the glass on alternate joints.
        for j in range(first, last):
            w.panel(k*step+.2, BASE+j*RISE+.68, .3, RISE-.74, "a8bdbb", .06)
    for j in range(first, last):
        for v in (0, .6):
            w.panel(c, BASE+j*RISE+v, w.length, .085, frame, .068)


def guard(m, w, z, h, posts=2.4):
    """Glass parapet on a solid white curb, with a rail along the top."""
    c = w.length/2
    w.box(c, z, w.length, .3, .32, white, -.15)
    w.box(c, z+.32, w.length, .06, h-.32, clear, -.1)
    w.box(c, z+h, w.length, .13, .09, frame, -.1)
    if m.detail:
        n = max(1, round(w.length/posts))
        for k in range(n+1):
            w.box(min(max(k*w.length/n, .08), w.length-.08), z+.32, .1, .12, h-.32, white, -.24)


def street(m):
    x0, x1, y0, y1 = -36.45, 36.8, -17.75, 17.65
    base = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.prism(base, -3, 3.75, shop, cap=False)
    m.prism(BODY, 3.75, BASE, steel, cap=False)
    # Soffit over the recessed shopfronts.
    under = [(x, y, 3.75) for x, y in rectangle(0, .15, 74.2, 36.6)]
    m.quad(*under[::-1], "626664")
    for i, w in enumerate(m.walls(base)):
        if i == 0:
            continue
        n = 14 if i == 2 else 7
        step = w.length/n
        for k in range(n+1):
            s = min(max(k*step, .35), w.length-.35)
            w.box(s, -3, .7, .55, 6.75, "686b69", .2)
        for k in range(n):
            if (k*3+i) % 5 == 0:
                w.panel((k+.5)*step, .5, step*.55, 2.55, warm("6d6a5d"), .06)
            if m.detail:
                w.panel((k+.5)*step, 3.0, step-.7, .12, frame, .09)
                w.panel((k+.5)*step, 0, .1, 3.7, frame, .09)
    west = m.wall((-37.25, 8.4), (-37.25, -18.9))
    west.box(27.3/2, 3.75, 27.3, .5, BASE-3.75, steel, -.25)
    # Blank entrance canopy. The building number is deliberately omitted.
    west.box(10.2, 3.62, 11.5, 2.1, .3, "a9aeaa", 1.05)
    m.light(*west.xy(10.2, 1.2), 3.4, 5, "ffcf94")
    # Low service enclosure at the alley, from its own surveyed outline.
    m.box(17.55, -19.55, -3, 5.5, 2.75, 6.76, "d4d5cf", bottom=False)


def lantern(m):
    """The corner bay continues above the roof as an unroofed glass frame."""
    x, y, w, d = -33.3, 13.475, 7.9, 10.15
    ring = rectangle(x, y, w, d)
    m.box(x, y, ROOF, w, d, .08, pavers("b8b7ad"), bottom=False)
    for i, wall in enumerate(m.walls(ring)):
        c, h = wall.length/2, LANTERN-ROOF
        wall.box(c, ROOF, wall.length, .16, .55, spandrel, -.08)
        wall.box(c, ROOF+.55, wall.length, .06, h-.55, clear, -.08)
        for z in (ROOF+3.35, ROOF+4.0, LANTERN-.1):
            wall.box(c, z, wall.length, .16, .12, frame, -.08)
        n = 6 if wall.length > 9 else 5
        for k in range(n+1):
            if m.detail or k in (0, n):
                s = min(max(k*wall.length/n, .08), wall.length-.08)
                wall.box(s, ROOF, .13, .2, h, frame, -.08)
    # Terrace shade on four masts.
    a, b = 2.35, 3.1
    top = ROOF+3.05
    pts = [(x-a, y-b), (x+a, y-b), (x+a, y+b), (x-a, y+b)]
    for (px, py), (qx, qy) in zip(pts, pts[1:]+pts[:1]):
        m.tri((px, py, top), (qx, qy, top), (x, y, top+1), "c9cbc4")
        m.tri((qx, qy, top), (px, py, top), (x, y, top+.96), "a9aea9")
        if m.detail:
            m.column(px, py, ROOF+.08, .09, 2.97, white, 6)
    if m.detail:
        for u in (-2.6, 0, 2.6):
            m.box(x+3.1, y+u, ROOF+.08, .7, 1.5, .55, "73736c", top=leaf("6e8d4f"))


def fans(m, x, y, z, w, d, h, nx, ny):
    m.box(x, y, z, w, d, h, metal("b7bcb9"), bottom=False)
    if m.detail:
        for i in range(nx):
            for j in range(ny):
                m.column(x+w*((i+.5)/nx-.5), y+d*((j+.5)/ny-.5), z+h,
                         min(w/nx, d/ny)*.38, .09, "4c5759", 10)


def penthouse(m):
    x, y, w, d = .1, .4, 50, 17.8
    foot, z, deck = ROOF, ROOF+1.55, 35.15
    m.box(x, y, foot, w-1.8, d-1.8, 1.55, "9da3a2", top=False, bottom=False)
    ring = rectangle(x, y, w, d)
    m.sides(ring, z, ring, deck, glass("547d80"))
    m.quad(*[(*p, z) for p in ring[::-1]], "8c9493")
    m.cap(ring, deck, "e1e2dc")
    for i, wall in enumerate(m.walls(ring)):
        c = wall.length/2
        wall.box(c, z-.1, wall.length+.14, .22, .3, frame, -.02)
        for q in (z+.95, z+3.55, z+4.25):
            wall.panel(c, q, wall.length, .14, frame, .07)
        wall.box(c, deck, wall.length, .08, PEAK-.08-deck, clear, -.06)
        wall.box(c, PEAK-.08, wall.length, .16, .08, frame, -.06)
        n = round(wall.length/1.67)
        for k in range(n+1):
            if m.detail:
                s = min(max(k*wall.length/n, .05), wall.length-.05)
                wall.panel(s, z, .09, PEAK-.08-z, frame, .09)
            if m.detail and k % 2 == 0:
                px, py = wall.xy(min(max(k*wall.length/n, .2), wall.length-.2), -.2)
                m.box(px, py, foot, .32, .32, 1.55, white, top=False, bottom=False)
    # Sunken cooling plant in the north-east corner, then small roof services.
    m.box(21.3, 4.0, deck, 5.3, 7.9, .5, "59615f", bottom=False)
    fans(m, 21.6, 4.0, deck+.5, 3.2, 6.4, .45, 1, 2)
    m.box(21.3, -2.0, deck, 4, 2.6, .4, white, top=glass("3c4b52"), bottom=False)
    m.box(1.0, -.2, deck, 10.6, .95, .75, metal("aebbc0"), bottom=False)
    if m.detail:
        for px, py in ((-13, -1.8), (-3.6, -4), (13.6, .7)):
            m.column(px, py, deck, .3, .7, metal("8c9390"), 7)
        m.box(-16, 4, deck, 2.6, 3.4, .16, "cfd1cb", bottom=False)


def roof(m):
    m.cap(BODY, ROOF, "c9c8c0")
    # Two planted L-shaped beds. Each patch owns its own surface.
    sedum, moss = leaf("6c7850"), leaf("7d6750")
    h = ROOF+.2
    m.prism([(-28.4, 11.2), (25.8, 11.2), (25.8, -2.2), (34.6, -2.2), (34.6, 16.4),
             (-28.4, 16.4)], ROOF, h, "a9aaa4", sedum)
    m.prism([(-34.6, -15.5), (-13.8, -15.5), (-13.8, -10.2), (-26.2, -10.2),
             (-26.2, 6.8), (-34.6, 6.8)], ROOF, h, "a9aaa4", sedum)
    if m.detail:
        for x, y, w, d in ((-17, 14.7, 15, 1.9), (6, 12.8, 18, 1.7), (30.2, 5, 3, 9),
                           (-30.5, -12.4, 5.4, 3.2), (-32.8, 1.3, 1.8, 7.6)):
            m.box(x, y, h, w, d, .1, moss, bottom=False)
    m.box(-29.9, -3, ROOF, .3, 15.5, 1.7, metal("aebfc0"), bottom=False)
    for x in (2.1, 11.4):
        for y in (-11.1, -14.4):
            fans(m, x, y, ROOF, 4.3, 2.2, 1.5, 4, 2)
    m.box(6.7, -12.8, ROOF, 1.7, 4.4, 1.3, "b2b1a8", bottom=False)
    fans(m, 17.7, -10.9, ROOF, 5.2, 1.3, 1.2, 6, 1)
    m.box(-7.5, -11.8, ROOF, 2.2, 1.5, 1.1, white, bottom=False)


def build(m):
    street(m)
    m.prism(BODY, BASE, ROOF, pane, cap=False)
    for i, w in enumerate(m.walls(BODY)):
        if w.length < 1:
            continue
        if w.length < 2.5:
            # Dark vertical slots divide the projecting glass bays.
            w.panel(w.length/2, BASE, w.length, ROOF-BASE, slot, .03)
            for j in range(FLOORS):
                w.panel(w.length/2, BASE+j*RISE, w.length, .35, "617d80", .05)
        else:
            glazing(m, w, i, 0, FLOORS, 1.6)
        if i not in (26, 27, 28):
            guard(m, w, ROOF, 1.25)
    # Dress the exposed part of the north-west bay beside the lantern.
    guard(m, m.wall((-21.7, 18.55), (-29.35, 18.55)), ROOF, 1.25)
    # Upright fins stop just above the parapet at every north bay edge.
    for x in (28.3, 26.3, 16.3, 14.3, 4.2, 2.4, -7.7, -9.6, -19.7, -21.7):
        m.box(x, 18.45, BASE, .16, .75, ROOF+1.6-BASE, frame, bottom=False)
    m.prism(BOX, BASE-.02, BASE+4*RISE, pane, metal("b9cac7"))
    for i in (0, 1, 5):
        w = m.wall(BOX[i], BOX[(i+1) % 6])
        if w.length > 1:
            glazing(m, w, i+3, 0, 4)
        w.box(w.length/2, BASE+4*RISE-.05, w.length, .14, .3, frame, .04)
    roof(m)
    lantern(m)
    penthouse(m)
