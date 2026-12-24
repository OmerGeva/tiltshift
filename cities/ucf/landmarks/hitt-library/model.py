"""John C. Hitt Library: the 1968 block, 1984 wing and the 2018-20 additions.

Plan coordinates below are the ucf site frame in metres and heights are survey
elevations. S shifts both to the anchor. The four masses and their roofs follow
USGS returns. The glass link opened after that survey and is an estimate.
"""
from math import cos, sin, pi, radians, hypot
from art import (brick, glass, curtain, warm, metal, washed, pavers, edges, along)

PLACE = dict(
    name="John C. Hitt Library", at=[-81.20133, 28.60054], angle=0,
    group="landmark", detail=62, replace=[],
    view=[2, 4, 9, 18.3, 57, 156],
)

AX, AY, G = -130.09, -272.64, 23.23     # anchor and the map ground there
TURN = radians(-30.3)                   # axis of the 1968 block
CU, SU = cos(TURN), sin(TURN)

RED = brick("a65b42")
RUST = brick("99523d")
BROWN = brick("8a5a47")
CONCRETE = "e9e0cf"
SHADE = "4a3b36"
ROOF = "a7a8a3"
PALE = "dfe1dc"
DARK = glass("26343d")
PANE = glass("3d6472")
ROOM = warm("4c5550")
FRAME = metal("e3e8e8")


def S(points):
    return [(x-AX, y-AY) for x, y in points]


def B(u, v):
    """The original block's own axes, u along the pond front, v to the rear."""
    return (-147.8-AX+u*CU-v*SU, -301.9-AY+u*SU+v*CU)


def rect(u0, v0, u1, v1):
    return [B(u0, v0), B(u1, v0), B(u1, v1), B(u0, v1)]


def inset(ring, d):
    """Move every edge inwards by d and join them again at the corners."""
    out = []
    n = len(ring)
    for i in range(n):
        (ax, ay), (bx, by), (cx, cy) = ring[i-1], ring[i], ring[(i+1) % n]
        p, q = hypot(bx-ax, by-ay), hypot(cx-bx, cy-by)
        ux, uy, vx, vy = (bx-ax)/p, (by-ay)/p, (cx-bx)/q, (cy-by)/q
        k = d/(1+ux*vx+uy*vy)
        out.append((bx-(uy+vy)*k, by+(ux+vx)*k))
    return out


def ledge(m, outer, inner, z, tint, up=True):
    for (a, b), (c, d) in zip(edges(outer), edges(inner)):
        q = [(*a, z), (*b, z), (*d, z), (*c, z)]
        m.quad(*(q if up else q[::-1]), tint)


def parapet(m, ring, z, top, wide, wall, roof, coping):
    """A real upstand with its deck set below the rim."""
    inner = inset(ring, wide)
    m.sides(ring, z, ring, top, wall)
    ledge(m, ring, inner, top, coping)
    return inner


def deck(m, ring, z, top, tint, wall):
    m.sides(ring[::-1], z, ring[::-1], top, wall)
    m.cap(ring, z, tint)


# Counterclockwise outlines from the survey roof edges.
WING = S([(-156.0, -250.5), (-151.6, -269.0), (-152.8, -274.0), (-133.9, -284.6),
          (-130.9, -282.8), (-125.5, -286.0), (-92.8, -275.6), (-85.4, -261.4), (-88.4, -250.1), (-94.5, -250.2),
          (-109.0, -241.6), (-124.4, -246.8), (-127.2, -234.0), (-150.3, -240.1)])
ARC = S([(-96.7, -228.3), (-75.6, -243.1), (-62.7, -198.4), (-88.9, -199.8)])
SCREEN = S([(-89.0, -219.9), (-77.1, -228.7), (-71.5, -209.4), (-86.0, -210.5)])
# The link fills the surveyed gap between those two outlines.
LINK = S([(-127.2, -234.0), (-124.4, -246.8), (-109.0, -241.6), (-94.5, -250.2),
          (-88.4, -250.1), (-80.6, -239.6), (-96.7, -228.3), (-111.5, -230.2)])
PROW = S([(-111.5, -230.2), (-103.2, -231.6), (-97.6, -227.6), (-106.2, -224.2)])


def original(m):
    zb = 20.8-G
    sill, crown = 39.2-G, 44.05-G
    core = rect(-26.2, -19.0, 26.2, 19.0)
    m.prism(core, zb, sill, RED, cap=False)
    # Gallery floor: cantilevered on every side below a flat concrete roof.
    out = rect(-29.5, -22.3, 29.5, 22.3)
    glazed = inset(out, .75)
    ledge(m, out, core, sill, "9d9588", up=False)
    m.sides(out, sill, out, sill+1.55, CONCRETE)
    ledge(m, out, glazed, sill+1.55, CONCRETE)
    m.sides(glazed, sill+1.55, glazed, crown-.85, DARK)
    ledge(m, out, glazed, crown-.85, "c3baaa", up=False)
    inner = parapet(m, out, crown-.85, crown, .45, CONCRETE, ROOF, CONCRETE)
    deck(m, inner, crown-.12, crown, ROOF, CONCRETE)
    # Which stretch of each side stays clear of a stair tower.
    skips = ((11.8, 18.0), (12.1, 18.2), None, (4.7, 10.9))
    for k, wall in enumerate(m.walls(out)):
        bays = round(wall.length/2.45)
        step = wall.length/bays
        for i in range(bays+1):
            s = i*step
            if skips[k] and skips[k][0]-.2 < s < skips[k][1]+.2:
                continue
            if m.detail:
                wall.box(min(max(s, .22), wall.length-.22), sill+1.55, .34, .55,
                         crown-sill-2.4, CONCRETE, -.31, top=False)
            elif i % 2 == 0:
                wall.panel(min(max(s, .3), wall.length-.3), sill+1.55, .5,
                           crown-sill-2.4, CONCRETE, -.4)
        for i in range(bays):
            if (i*7+k*5) % 11 in (0, 4):
                wall.panel((i+.5)*step, sill+1.75, step-.6, crown-sill-2.8, ROOM, -.7)
        if m.detail:
            # Shallow vertical ribs in the balustrade.
            for i in range(bays*2):
                wall.box((i+.5)*step/2, sill+.42, .16, .2, .82, "f4ecdc", .06)
            wall.box(wall.length/2, sill, wall.length+.24, .24, .3, "f4ecdc", .06)
    # Rooftop plant room. The survey shows a level top and two small units.
    plant = rect(-14.6, -7.0, 14.4, 14.3)
    rim = parapet(m, plant, crown-.12, 48.88-G, .4, RED, ROOF, CONCRETE)
    deck(m, rim, 48.55-G, 48.88-G, ROOF, RED)
    for u, v, w, d, h in ((6.1, 3.1, 1.3, 1.8, 1.85), (-13.6, -2.2, 1.4, 4, 2.1)):
        m.box(*B(u, v), 48.55-G, w, d, h, metal("b9bfbd"), TURN)
    # Low screened yard on the north-west roof.
    if m.detail:
        for a, b in (((-26, 13), (-15, 13)), ((-26, 1), (-26, 13)), ((-26, 1), (-15, 1))):
            m.rail([(*B(*a), 45.6-G), (*B(*b), 45.6-G)], .09, "85898a", 4)
            for t in (0, .33, .67, 1):
                p = B(*along(a, b, t))
                m.beam((*p, crown-.12), (*p, 45.6-G), .07, "85898a", 4)
    # Three brick stair towers with half-round outer ends.
    tower(m, (-14.6, -17.8), (0, -1), 9.9, 6.1, True)
    tower(m, (25.0, -7.1), (1, 0), 9.9, 6.1, True)
    tower(m, (-25.0, 14.5), (-1, 0), 9.9, 6.1, False)
    # Hooded brick study bays, open below and glazed above.
    body = m.walls(core)
    study(m, body[0], [23.4, 30.3, 37.2, 44.1], 0)     # pond front
    study(m, body[1], [18.6, 25.0, 31.4], 1)           # south-east
    study(m, body[3], [15.2, 21.4, 27.6, 33.6], 2)     # north-west
    # Tall arched opening beside the pond tower.
    front = body[0]
    front.arch(17.1, 24.7-G, 3.9, 10.2, CONCRETE, .08, 10)
    front.arch(17.1, 24.7-G, 3.2, 9.8, DARK, .16, 10)
    # Entrance canopy with a blank fascia and rooflights.
    top = 29.92-G
    canopy = rect(-10, -30.0, 4, -18.9)
    m.prism(canopy, top-1.35, top, CONCRETE, "d9d3c7", bottom=True)
    lobby = rect(-8.2, -27.2, 2.2, -18.9)
    m.prism(lobby, 23.4-G, top-1.35, DARK, cap=False)
    m.light(*B(-3, -28.6), 26.6-G, 7, "ffc888")
    for i in range(5):
        for j in range(2):
            u, v = -8.6+2.8*i, -28.6+3.2*j
            m.quad(*[(*p, top+.05) for p in rect(u-1.1, v-1.3, u+1.1, v+1.3)], PANE)
    if m.detail:
        for u in (-9.4, 3.4):
            m.box(*B(u, -29.2), 23.6-G, .7, .7, top-1.35-23.6+G, CONCRETE, TURN, top=False)
        door = m.walls(lobby)[0]
        for i in range(6):
            door.panel(1.1+i*1.65, 24.75-G, .12, 3.6, FRAME, .05)
        door.panel(5.2, 27.3-G, 10.2, .14, FRAME, .06)


def tower(m, base, way, length, wide, open_top):
    """A stadium-shaped shaft. Its flat end lies inside the block."""
    (u, v), (du, dv), r = base, way, wide/2
    n = 14 if m.detail else 10

    def shape(e):
        k = r-e
        pts = [(e, -k)]+[(length-r+k*cos(t), k*sin(t))
                         for t in (pi*(i/n-.5) for i in range(n+1))]+[(e, k)]
        return [B(u+a*du-b*dv, v+a*dv+b*du) for a, b in pts]
    ring = shape(0)
    top = (47.2 if open_top else 46.9)-G
    m.sides(ring, 20.8-G, ring, top-.45, RED)
    band = shape(-.12)
    ledge(m, band, ring, top-.45, CONCRETE, up=False)
    m.sides(band, top-.45, band, top, CONCRETE)
    if open_top:
        rim = shape(.7)
        ledge(m, band, rim, top, CONCRETE)
        deck(m, rim, 44.04-G, top, ROOF, RED)
    else:
        m.cap(band, top, PALE)


def study(m, wall, places, seed):
    z0, z1, z2 = 30.0-G, 35.0-G, 37.0-G
    w, d = 5.0, 2.1
    for i, s in enumerate(places):
        # A glazed ground floor sits in the shade of each bay.
        wall.panel(s, 24.9-G, w-.3, z0-24.9+G, DARK, .06)
        wall.panel(s, z2-.2, w-.3, 38.9-z2-G+.2, DARK, .06)
        a, b = s-w/2, s+w/2
        p = lambda q, z, o: wall.pt(q, z, o)
        m.quad(p(a, z0+.35, d), p(b, z0+.35, d), p(b, z1, d), p(a, z1, d), RED)
        for q, flip in ((a, 1), (b, 0)):
            side = [p(q, z0, 0), p(q, z0, d), p(q, z1, d), p(q, z2, 0)]
            m.quad(*(side[::-1] if flip else side), RED)
        # The hood is glazed on its slope.
        m.quad(p(a, z1, d), p(b, z1, d), p(b, z2, 0), p(a, z2, 0), DARK)
        if (i+seed) % 3 == 1:
            c = lambda q, t: p(q, z1+(z2-z1)*t+.05, d*(1-t)+.04)
            m.quad(c(a+.4, .1), c(b-.4, .1), c(b-.4, .9), c(a+.4, .9), ROOM)
        m.quad(p(a, z0, 0), p(b, z0, 0), p(b, z0, d), p(a, z0, d), SHADE)
        wall.box(s, z0, w+.1, .2, .4, CONCRETE, d+.02)
        if m.detail:
            wall.box(s, z1-.12, w+.1, .2, .22, CONCRETE, d+.02)
            for t in (-.25, 0, .25):
                wall.panel(s+t*w, 25-G, .1, 4.1, FRAME, .1)
                m.beam(p(s+t*w, z1+.05, d+.03), p(s+t*w, z2+.05, .06), .05, FRAME, 4)


def wing(m):
    """The windowless 1984 wing steps out twice as it rises."""
    top, zb = 40.08-G, 20.6-G
    low, mid = inset(WING, 1.7), inset(WING, .85)
    m.sides(low, zb, low, 28.2-G, brick("7d4535"))
    ledge(m, mid, low, 28.2-G, SHADE, up=False)
    m.sides(mid, 28.2-G, mid, 33.2-G, RUST)
    ledge(m, WING, mid, 33.2-G, SHADE, up=False)
    rim = parapet(m, WING, 33.2-G, top, .45, RUST, ROOF, PALE)
    deck(m, rim, 39.4-G, top, "93958f", RUST)
    # Brick connection beneath the original block's cantilever.
    m.prism(S([(-151.0, -273.7), (-153.2, -278.0), (-135.5, -288.5), (-133.5, -283.0)]),
            zb, 39.1-G, RUST)
    m.prism(S([(-133.5, -283.0), (-135.5, -288.5), (-124.6, -294.0), (-121.8, -287.3), (-126.0, -283.5)]),
            zb, 28.94-G, RUST, ROOF)
    # Low service annex, with a higher edge, between the two older buildings.
    annex = S([(-125.6, -283.0), (-127.0, -292.3), (-115.6, -299.0), (-112.6, -298.4), (-103.8, -277.2)])
    m.sides(annex, zb, annex, 26.35-G, BROWN)
    m.cap(annex, 26.35-G, ROOF)
    dock = m.wall(annex[3], annex[4])
    dock.box(dock.length/2, 26.0-G, dock.length, .5, 1.0, CONCRETE, -.1)
    for s in (5, 10, 15):
        dock.panel(s, 22.3-G, 3.4, 3.2, "6f7775", .06)
    if m.detail:
        for x, y, w, d in ((-139, -259, 3, 1), (-132, -259, 3.4, 1.1), (-124, -254, 2.4, .8),
                           (-118, -254, 2.4, .8), (-112, -259, 3, 1), (-133, -268, 1.2, 1.2),
                           (-141, -249, 1.1, 1.1), (-101, -258, 1.2, 1.2)):
            m.box(x-AX, y-AY, 39.4-G, w, d, .55, "d5d8d5", .28)


def archive(m):
    """Retrieval centre: tall brick store under a glazed reading room."""
    zb, top = 20.8-G, 42.4-G
    rim = parapet(m, ARC, zb, top, 1.1, BROWN, ROOF, PALE)
    deck(m, rim, 41.0-G, top, "b4b1a8", BROWN)
    high = parapet(m, SCREEN, 41.0-G, 46.45-G, .5, metal("8f8983"), ROOF, FRAME)
    deck(m, high, 44.35-G, 46.45-G, "87908a", metal("8f8983"))
    m.box(-79.9-AX, -218.8-AY, 44.35-G, 4.2, 3, 1.3, "c5c9c5", -.25)
    walls = m.walls(ARC)
    floor4, head4 = 36.0-G, 40.2-G

    def opening(wall, s, z, w, h, tint):
        if m.detail:
            wall.box(s, z-.14, w+.34, .16, h+.28, FRAME, .04)
        wall.panel(s, z, w, h, tint, .15)

    # Fourth floor: corner glazing, wide views and narrow slots.
    for k, wide in ((1, (4.2, 13.4, 24.6, 34.2, 43.8)), (2, (3.2, 13.2, 23.0)),
                    (3, (3.4, 14.6, 25.8))):
        wall = walls[k]
        for i, s in enumerate(wide):
            opening(wall, s, floor4, 5.2, head4-floor4, PANE)
            if (i+k) % 3 == 0:
                wall.panel(s-1.3, floor4+.1, 2.4, head4-floor4-.2, ROOM, .18)
            if m.detail:
                for t in (-1.3, 0, 1.3):
                    wall.box(s+t, floor4, .1, .12, head4-floor4, FRAME, .2)
        for a, b in zip(wide, wide[1:]):
            opening(wall, (a+b)/2, floor4-.2, 1.25, head4-floor4+.2, DARK)
        # Offset slots on the lower levels.
        for row in range(3):
            z = 25.0-G+row*3.6
            n = max(3, int(wall.length/6.2))
            for i in range(n):
                s = (i+(.3, .62, .42)[row])*wall.length/n
                if k == 3 and s > 24 and row < 2:
                    continue        # the entrance canopy meets the brick here
                opening(wall, s, z, 1.15, 2.7, ROOM if (i*5+row*3+k) % 13 == 2 else DARK)


def curtainwall(m, a, b, z, top, rows, step):
    """One-sided glazing, white lines and a slim head."""
    wall = m.wall(a, b)
    wall.panel(wall.length/2, z, wall.length, top-z, curtain("568d99"), 0)
    wall.box(wall.length/2, top-.35, wall.length, .3, .4, FRAME, .05)
    if m.detail:
        for i in range(1, rows):
            wall.box(wall.length/2, z+(top-z)*i/rows, wall.length, .12, .09, FRAME, .05)
        n = max(1, round(wall.length/step))
        for i in range(n+1):
            wall.box(min(max(i*wall.length/n, .07), wall.length-.07), z, .09, .14,
                     top-z, FRAME, .05, top=False)


def link(m):
    zb, floor, top = 20.6-G, 23.6-G, 38.9-G
    m.cap(LINK, top, "eceeea")
    # Glass faces turn towards the Student Union, with a small rear return.
    w0, sw, w1 = LINK[0], LINK[6], LINK[7]
    m.sides([w0, w1, sw], zb, [w0, w1, sw], floor, BROWN)
    curtainwall(m, w1, w0, floor, top, 10, 2.4)
    curtainwall(m, sw, w1, floor, top, 10, 2.4)
    curtainwall(m, LINK[4], LINK[5], zb, top, 10, 2.4)
    # Tall entrance prow. Front eaves climb towards one outer point.
    west, back, east, tip = PROW
    eave, peak = 40.1-G, 43.6-G
    for a, b, za, zb2 in ((east, tip, eave, peak), (tip, west, peak, eave)):
        m.quad((*a, floor), (*b, floor), (*b, zb2), (*a, za), curtain("6799a1"))
        wall = m.wall(a, b)
        n = 5
        for i in range(n+1):
            s = min(max(wall.length*i/n, .08), wall.length-.08)
            z = za+(zb2-za)*s/wall.length
            if m.detail or i in (0, n):
                m.beam(wall.pt(s, floor, .07), wall.pt(s, z, .07), .08, FRAME, 4)
        if m.detail:
            for i in range(1, 11):
                z = floor+1.65*i
                s0 = 0 if za > z else wall.length*(z-za)/(zb2-za)
                s1 = wall.length if zb2 > z else wall.length*(za-z)/(za-zb2)
                if s1-s0 > .4:
                    wall.box((s0+s1)/2, z, s1-s0, .1, .08, FRAME, .06)
    m.sides([west, back, east], top, [west, back, east], eave, FRAME)
    # Folded white roof with a deep overhang and warm soffit.
    cx, cy = [sum(p[i] for p in PROW)/4 for i in (0, 1)]
    roof = [(cx+(x-cx)*k, cy+(y-cy)*k) for (x, y), k in zip(PROW, (1.34, 1.34, 1.05, 1.34))]
    hi = [eave+.25, eave+.1, eave+.25, peak+1.1]
    pts = [(*p, z) for p, z in zip(roof, hi)]
    low = [(x, y, z-.42) for x, y, z in pts]
    m.tri(pts[0], pts[1], pts[3], "f4f5f1")
    m.tri(pts[1], pts[2], pts[3], "f4f5f1")
    m.tri(low[3], low[1], low[0], washed("d9d2c5"))
    m.tri(low[3], low[2], low[1], washed("d9d2c5"))
    for i in range(4):
        j = (i+1) % 4
        m.quad(low[i], low[j], pts[j], pts[i], FRAME)
    # Doors sit beneath a blank projecting canopy.
    front = m.wall(east, tip)
    c = front.length/2
    front.box(c+1.3, floor+4.4, front.length-.6, 4.0, .55, metal("75797a"), 1.5, top=PALE)
    for j in range(4):
        s = c+(j-1.5)*1.9
        front.panel(s, floor+.05, 1.65, 2.75, FRAME, .18)
        for t in (-.39, .39):
            front.panel(s+t, floor+.17, .64, 2.45, DARK, .22)
    m.light(*front.xy(c, 2.5), floor+2.6, 9, "ffd3a0")
    # Paved landing meets the existing grade and the brick store.
    pad = S([(-122.5, -232.7), (-111.5, -230.2), (-106.2, -224.2), (-97.6, -227.6),
             (-96.7, -228.3), (-94.0, -218.4), (-104.5, -214.6), (-119.0, -222.0)])
    m.prism(pad, zb, floor, "b9aa97", cap=pavers("a9674f"))
    if m.detail:
        path = [(*p, floor+1.05) for p in inset(pad, .35)[6:]+inset(pad, .35)[:1]]
        m.rail(path, .045, FRAME, 4)
        m.rail([(x, y, z-.45) for x, y, z in path], .03, FRAME, 4)
        for a, b in zip(path, path[1:]):
            n = round(hypot(b[0]-a[0], b[1]-a[1])/2)
            for i in range(n+1):
                x, y, z = along(a, b, i/n)
                m.beam((x, y, floor), (x, y, z), .045, FRAME, 4)


def walkway(m):
    """The surveyed covered passage along the service road."""
    ring = S([(-86.3, -261.4), (-82.2, -261.7), (-77.0, -242.4), (-81.0, -240.8)])
    m.prism(ring, 28.45-G, 28.92-G, PALE, bottom=True)
    for i in range(5):
        for a, b in ((ring[0], ring[3]), (ring[1], ring[2])):
            x, y = along(a, b, .06+.22*i)
            m.box(x, y, 21-G, .4, .4, 28.45-21, CONCRETE, top=False)


def build(m):
    original(m)
    wing(m)
    archive(m)
    link(m)
    walkway(m)
