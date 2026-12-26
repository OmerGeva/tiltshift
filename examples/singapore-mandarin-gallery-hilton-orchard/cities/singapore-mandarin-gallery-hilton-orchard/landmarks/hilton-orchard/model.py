"""Hilton Singapore Orchard and the Mandarin Gallery podium, Orchard Road.

Local -Y faces Orchard Road. Local +X runs toward Orchard Link. The front
slab lies along Orchard Road, the taller rear slab stands across it.
"""
from math import cos, sin, pi, sqrt, tau
from art import circle, clear_glass, glass, leaf, metal, pavers, rectangle, warm, water

# Clockwise along the mall front in plan, from the Grange Road end to Orchard
# Link. The glass sweeps back gently toward the central entrance.
X0, X1 = -79, 63


def front(x):
    s = (x+8)/71
    return -18.2 - 4.8*s*s


FRONT = [(x, front(x)) for x in (-76.5, -62, -46, -29, -8, 13, 30, 47, 60.4)]
OUTLINE = [(X0, -20.2), *FRONT, (X1, -20.2), (X1, 89), (25.5, 89), (25.5, 22), (.6, 22), (.6, 13), (X0, 13)]
# The lot stops just past the building line. The canopies reach over the promenade.
GROUND = [(-80, -24.2), (64, -24.2), (64, 89.3), (25.1, 89.3), (25.1, 23), (-.4, 23), (-.4, 14), (-80, 14)]

PLACE = dict(name="Hilton Singapore Orchard", at=[103.8365728, 1.3021036], angle=153.3,
             group="attraction", view=[-2, 22, 62, 17.5, 60, 158], detail=60,
             replace=[OUTLINE], lot=dict(ground=GROUND, surface="plaza"))

WHITE = "e8e4dc"
RIB = "f2eee6"
SHADE = "cfcbc4"
SOFFIT = "a9a6a1"
PANE = glass("39424a")
# Panes and pale spandrels averaged into one strip for the distant version.
STRIP = "8f9294"
ROOMS = [window for window in (warm("ffd79a"), warm("f3bf7c"), warm("ffe6bd"))]
STEEL = metal("8d949a")
DARK = metal("4b5157")
FIN = metal("72808a")
CLEAR = clear_glass("b5d6d8")
DECK, TOP, SHOP = 19.6, 23.2, 9.0


def flare(face, s, half, z0, z1, out, side):
    """One rib opening into a round-headed vault and an upturned horn.

    side is 0 for a full rib, -1 or 1 where only one half meets the end wall.
    """
    n = 7 if face.model.detail else 4

    def section(i):
        t = i/n
        w = .55 + (half-.55)*(1-sqrt(max(0, 1-t*t)))
        d = .6 + (out-.6)*t**2.4
        z = z0 + (z1-z0)*t
        tip = z + 2.6*t**4
        left = [(-w, 0, z), (-.4*w-.1, .34*d, z+.5*(tip-z)), (-.42, d, tip)]
        right = [(-a, b, c) for a, b, c in left[::-1]]
        pts = left+right
        if side > 0:
            pts = [(0, 0, z), (0, d, tip)]+right
        if side < 0:
            pts = left+[(0, d, tip), (0, 0, z)]
        return [face.pt(s+a, c, b) for a, b, c in pts]

    levels = [section(i) for i in range(n+1)]
    for low, high in zip(levels, levels[1:]):
        for i in range(len(low)-1):
            face.model.quad(low[i], low[i+1], high[i+1], high[i], RIB)
    edge = levels[-1]
    for i in range(1, len(edge)-1):
        face.model.tri(edge[0], edge[i], edge[i+1], WHITE)


def rooms(m, face, start, bay, bays, base, floors, pitch, z0, z1, out, seed):
    """Paired guest-room windows between ribs, under the vaulted heads."""
    for i in range(bays+1):
        s = start+i*bay
        side = 1 if s < .1 else -1 if s > face.length-.1 else 0
        a = s if side > 0 else s-.55
        w = .55 if side else 1.1
        # Three visible faces of the rib. Its back is the wall.
        pts = [(a, 0), (a, .6), (a+w, .6), (a+w, 0)]
        for (p, d), (q, e) in zip(pts, pts[1:]):
            m.quad(face.pt(p, DECK, d), face.pt(q, DECK, e), face.pt(q, z0, e), face.pt(p, z0, d), RIB)
        flare(face, s, bay/2, z0, z1, out, side)
    for i in range(bays):
        c = start+(i+.5)*bay
        if m.detail:
            face.panel(c, base, .62, floors*pitch, RIB, .3)
        for k in (-1, 1):
            s = c+k*bay*.215
            w = bay*.27
            if not m.detail:
                face.panel(s, base+.7, w, floors*pitch-1.1, STRIP, .06)
            for f in range(floors):
                key = (i*37+f*53+(k+1)*29+seed*17+(i*f*7) % 31+f*f*3) % 101
                bright = key < 17
                if m.detail or bright:
                    face.panel(s, base+.8+f*pitch, w, 1.75, ROOMS[key % 3] if bright else PANE, .1)


def coping(m, face, z):
    """The end walls finish in a shallow sagging lip between two horns."""
    n = 8 if m.detail else 4
    L = face.length

    def at(i):
        u = 2*i/n-1
        return L*i/n, z+3.4*abs(u)**1.7, .35+1.5*u*u

    for i in range(n):
        (s, h, d), (q, k, e) = at(i), at(i+1)
        m.quad(face.pt(s, z-3.6, .04), face.pt(q, z-3.6, .04), face.pt(q, k, e), face.pt(s, h, d), RIB)
        m.quad(face.pt(s, h, d), face.pt(q, k, e), face.pt(q, k, -.9), face.pt(s, h, -.9), WHITE)
        m.quad(face.pt(q, z-.6, -.9), face.pt(s, z-.6, -.9), face.pt(s, h, -.9), face.pt(q, k, -.9), SHADE)


def parapet(m, x, y, w, d, z, h, tint, t=.5):
    inner = rectangle(x, y, w-2*t, d-2*t)
    outer = rectangle(x, y, w, d)
    m.sides(inner[::-1], z, inner[::-1], z+h, SHADE)
    m.cap(outer, z+h, tint, holes=[inner[::-1]])


def front_tower(m):
    w, d, roof = 98, 19, 138.4
    m.box(0, 0, DECK, w, d, roof-DECK, WHITE, top="b9b7b2", bottom=False)
    faces = m.walls(rectangle(0, 0, w, d))
    for j in (0, 2):
        rooms(m, faces[j], 0, 9.8, 10, 24, 32, 3.4, 121, 140, 5.4, j)
    for j in (1, 3):
        coping(m, faces[j], 140)
        # Blank panel where the hotel sign hangs. No lettering.
        faces[j].panel(9.5, 121, 14.2, 5.2, "ded9d0", .09)
    for y in (-9.2, 9.2):
        m.box(0, y, roof, w-.2, .5, 1.6, WHITE, bottom=False)
    # The former revolving restaurant, a round glazed room on a drum.
    x, r = -5, 8.6
    n = 28 if m.detail else 14
    m.column(x, 0, roof, 6.4, 1.2, SHADE, n, cap=False)
    m.column(x, 0, roof+1.2, r, .55, WHITE, n, cap=False)
    m.column(x, 0, roof+1.75, r-.15, 2, PANE, n, cap=False)
    for i in range(n):
        if i % 7 in (1, 4):
            a, b = [circle(x, 0, r-.08, n)[(i+q) % n] for q in (0, 1)]
            m.quad((*a, roof+1.8), (*b, roof+1.8), (*b, roof+3.6), (*a, roof+3.6), warm("ffd79a"))
    m.column(x, 0, roof+3.75, r+.4, .6, WHITE, n, cap="c6c4bf")
    m.column(x, 0, roof+4.35, 2.6, .9, SHADE, 10)
    for x, w, d, h in ((-36, 11, 9, 3.2), (-22, 7, 8, 2.4), (18, 12, 9, 3), (36, 9, 8, 2.6)):
        m.box(x, 0, roof, w, d, h, SHADE, top="aaa9a5", bottom=False)
        if m.detail:
            for i in range(3):
                m.column(x+(i-1)*w*.3, 0, roof+h, 1.1, .35, DARK, 10)


def rear_tower(m):
    x, y, w, d = 39.25, 63.7, 19.5, 50
    roof = 150.4
    m.box(x, y, DECK, w, d, roof-DECK, WHITE, top="b9b7b2", bottom=False)
    ring = rectangle(x, y, w, d)
    m.sides(ring, roof, ring, 152, WHITE)
    parapet(m, x, y, w, d, roof, 1.6, WHITE)
    faces = m.walls(ring)
    # East-side wall runs away from the front slab, the west-side one back to it.
    rooms(m, faces[1], 7, 8.6, 5, 24, 34, 3.4, 124, 142.4, 5, 5)
    rooms(m, faces[3], 0, 8.6, 5, 24, 34, 3.4, 124, 142.4, 5, 7)
    faces[2].panel(9.75, 131, 13, 5, "ded9d0", .09)
    # Stair and lift shafts step up the blank wall behind the front slab.
    for s, sw, out, h in ((2, 3.2, 2, 88), (5.4, 2.6, 2.6, 103), (8.6, 3, 2, 97),
                          (13.6, 5.6, 3.4, 117), (18, 2.4, 2.2, 101)):
        a, b = s-sw/2, s+sw/2
        ring = [faces[0].xy(a, out), faces[0].xy(b, out), faces[0].xy(b, 0), faces[0].xy(a, 0)]
        m.prism(ring, DECK, h, RIB, cap=SHADE)
        if m.detail:
            faces[0].panel(s, DECK+4, .35, h-DECK-7, SHADE, out+.05)
    # Low equipment stays under the parapet.
    for dy, h in ((-16, 1.1), (-3, 1.4), (12, 1.1)):
        m.box(x, y+dy, roof, 10, 8, h, SHADE, top="a3a39f", bottom=False)


def glazing(m, face, seed, start=0):
    """Dark vision glass under a pale screen, with irregular fins and light boxes."""
    L = face.length-start
    n = max(1, round(L/2.1))
    pitch = L/n
    mid = start+L/2
    face.panel(mid, SHOP+1, L, 3.1, PANE, .05)
    face.panel(mid, SHOP+4.9, L, 5, PANE, .05)
    face.panel(mid, SHOP+10.1, L, TOP-SHOP-10.3, glass("a9c5cb"), .05)
    for i in range(n):
        key = (i*i*5+i*11+seed*7) % 13
        s = start+(i+.5)*pitch
        if key in (1, 6, 9):
            face.panel(s, SHOP+4.9, .55, 9.1, warm("f4ecc6"), .11)
        elif key in (3, 11):
            face.panel(s, SHOP+1.1, pitch*.8, 2.9, warm("f0c98f"), .09)
        elif key in (4, 7, 12) and m.detail:
            face.panel(s, SHOP+5, pitch*.92, 8.4, glass("8fa9b2"), .08)
        if m.detail:
            low = SHOP+1+(key % 3)*1.9
            for depth in (.62,):
                x = start+i*pitch
                a, b = face.pt(x, low, .06), face.pt(x, low, depth)
                c, d = face.pt(x, TOP+.3*(key % 2), depth), face.pt(x, TOP, .06)
                m.quad(a, b, c, d, FIN)
                m.quad(b, a, d, c, FIN)
                face.panel(x, low, .16, TOP-low, FIN, depth)


def podium(m):
    # Recessed shops under the sweeping glass. The soffit closes the overhang.
    core = [(-73.5, -15)] + [(x, y+6) for x, y in FRONT[1:-1]] + \
           [(56.5, -15), (56.5, 19), (X1, 19)] + OUTLINE[11:]
    m.prism(core, 0, SHOP, "55514d", cap=False)
    upper = OUTLINE
    m.sides(upper, SHOP, upper, TOP, "a7adaf")
    m.cap(upper[::-1], SHOP, SOFFIT)
    m.cap(upper, DECK, pavers("bdb8ae"))
    # A thin glass screen stands above the deck on the street sides.
    inner = [(x+(.4 if x < -70 else -.4 if x > 55 else 0), y+.4) for x, y in upper[:11]]
    for (a, b), (c, d) in zip(zip(upper[:11], upper[1:11]), zip(inner, inner[1:])):
        m.quad((*c, TOP), (*a, TOP), (*b, TOP), (*d, TOP), STEEL)
        m.quad((*d, DECK), (*c, DECK), (*c, TOP), (*d, TOP), "9fb0b4")
    walls = m.walls(upper)
    for j, face in enumerate(walls[:10]):
        glazing(m, face, j)
    # Orchard Link: glass for the first bays, then flat grey cladding.
    link = m.wall((X1, -20.2), (X1, 20))
    glazing(m, link, 5)
    side = m.wall((X1, 20), (X1, 89))
    side.panel(34.5, SHOP+.6, 69, TOP-SHOP-.8, metal("a3a7aa"), .06)
    if m.detail:
        for i in range(15):
            side.panel(3+i*4.4, SHOP+1+(i*5 % 7), 2.1, 3.4, metal("8c9195"), .1)
    side.panel(24, 1, 34, 4.6, DARK, .06)
    glazing(m, m.wall((X0, 13), (X0, -20.2)), 9)
    # Flush shopfronts, rebuilt as blank glazed bays with no names.
    shop = m.walls(core)
    for j, face in enumerate(shop[:9]):
        k = max(1, round(face.length/7))
        step = face.length/k
        for i in range(k):
            s = (i+.5)*step
            key = (j*3+i*5) % 4
            face.panel(s, .5, step*.72, 3.7, warm("f6c98d") if key != 2 else PANE, .06)
            face.panel(s, 5.1, step*.72, 2.7, warm("dca873") if key == 1 else PANE, .06)
            if m.detail:
                face.box(s, 4.3, step*.78, .3, .6, "ded9d0" if key % 2 else DARK, .2)
                for t in (-.18, .18):
                    face.panel(s+t*step, .5, .14, 3.7, DARK, .12)
    # Leaning steel columns carry both street corners.
    for y in (-15.5, -8, .5, 9):
        m.beam((61.8, y+1.4, 0), (59.6, y, SHOP), .62, STEEL, 10 if m.detail else 5)
    for y in (-15.5, -8.5, -1.5):
        m.beam((-77.8, y+1.4, 0), (-75.6, y, SHOP), .62, STEEL, 10 if m.detail else 5)


def glass_canopy(m, x0, x1, deep):
    """Ribbed glass sheets, 8 m deep at the corner and tapering inward."""
    n = 9 if m.detail else 4

    def lip(i):
        x = x0+(x1-x0)*i/n
        t = i/n
        k = deep*sqrt(max(0, 1-t**3.2))
        return x, front(x), front(x)-max(k, .4)

    z = SHOP+.35
    for i in range(n):
        (x, y, e), (u, v, f) = sorted((lip(i), lip(i+1)))
        for flip in (0, 1):
            ring = [(x, e, z+.9), (u, f, z+.9), (u, v, z), (x, y, z)]
            m.quad(*(ring[::-1] if flip else ring), CLEAR)
        m.beam((x, e, z+.9), (u, f, z+.9), .16, DARK, 4)
        a, b, c = lip(i)
        m.beam((a, b, z-.05), (a, c, z+.85), .15, DARK, 4)
        if m.detail and i % 2 == 0:
            m.beam((a, b, z+4.2), (a, (b+c)/2, z+.4), .09, STEEL, 4)


def ellipse(x, y, a, b, n):
    return [(x+a*cos(tau*i/n), y+b*sin(tau*i/n)) for i in range(n)]


def entrance(m):
    n = 32 if m.detail else 16
    # A tall oval roof over the main stair, on two round columns.
    outer, inner = ellipse(-13, -23.6, 13, 6, n), ellipse(-13, -23.4, 11.4, 4.9, n)
    m.cap(inner[::-1], 14.3, "77716e")
    m.sides(inner, 14.3, outer, 15, STEEL)
    m.sides(outer, 15, outer, 15.4, metal("a8acae"))
    m.cap(outer, 15.4, metal("9a9fa2"))
    for x in (-18.5, -7.5):
        m.column(x, -23.8, 0, .72, 14.4, STEEL, 12 if m.detail else 6, cap=False)
    # The second-level landing and its lower, wider companion canopy.
    land = [(-21, -19), (-19, -25), (-9, -27.4), (3, -27), (12, -24), (15, -18), (0, -17), (-14, -17)]
    m.prism(land, 4.7, 5.6, metal("9ba1a3"), cap=pavers("bdb8ae"), bottom=True)
    for a, b in zip(land[:5], land[1:6]):
        for p, q in ((a, b), (b, a)):
            m.quad((*p, 5.6), (*q, 5.6), (*q, 6.7), (*p, 6.7), CLEAR)
    face = m.wall((-9, -27.45), (3, -27.05))
    face.panel(6, 4.85, 10.4, .6, "ded9d0", .06)
    low = ellipse(15, -22.4, 11, 4.9, n)
    m.prism(low, 8.6, 9.2, STEEL, cap=metal("9a9fa2"), bottom=True)
    for x in (2, 9, 20):
        m.column(x, -24.2, 0, .6, 4.7 if x < 5 else 8.6, STEEL, 10 if m.detail else 6, cap=False)
    # Escalator from the promenade to the landing.
    for y in (-25.4, -23.8, -22.2) if m.detail else (-23.8,):
        w = .62 if m.detail else 2.2
        a, b = (-33, y), (-20.4, y)
        for s, z in ((-w, 1), (w, 1)):
            ring = [(*a, 0), (*b, 4.6), (*b, 5.7), (*a, 1.1)]
            ring = [(p, q+s, r) for p, q, r in ring]
            m.quad(*(ring if s < 0 else ring[::-1]), "a9c0bf")
        m.quad((a[0], y-w, .5), (a[0], y+w, .5), (b[0], y+w, 5.1), (b[0], y-w, 5.1), DARK)
        m.quad((a[0], y+w, .3), (a[0], y-w, .3), (b[0], y-w, 4.7), (b[0], y+w, 4.7), STEEL)


def deck(m):
    """The hotel lobby level with its pool between the two slabs."""
    m.box(41, 24.5, DECK, 19, 9, .5, pavers("d9d2c4"), bottom=False)
    m.box(41, 24.5, DECK+.5, 16.5, 6.5, .06, water("4fa9b8"), bottom=False)
    m.box(28.2, 17, DECK, 4.4, 4.4, .5, pavers("d9d2c4"), bottom=False)
    m.box(28.2, 17, DECK+.5, 3.2, 3.2, .06, water("4fa9b8"), bottom=False)
    m.box(56, 62.5, DECK, 11, 48, 4.6, "ddd5c5", top="b7b3aa", bottom=False)
    m.box(27.4, 62.5, DECK, 3.4, 48, 3.4, SHADE, top="aeaca6", bottom=False)
    for x, w, d in ((-66, 12, 14), (56, 6, 9)):
        m.box(x, 0, DECK, w, d, 2.6, SHADE, top="aaa9a5", bottom=False)
        if m.detail:
            for t in (-.25, .25):
                m.column(x+t*w, 0, DECK+2.6, 1.3, .4, DARK, 10)
    if m.detail:
        for x in range(33, 52, 3):
            m.box(x, 31.3, DECK, .8, 2, .45, "efe9dc", bottom=False)
        for x, y in ((20, 17.5), (12, 17.5), (28, 27), (54, 17), (54, 30), (35, 35), (47, 35)):
            m.tree(x, y, DECK, 4.2, "palm")
    for x, y, w, d in ((43.5, 17.3, 19, 1.3), (59.8, 27, 1.4, 14), (-40, 11.6, 60, 1.2)):
        m.box(x, y, DECK, w, d, 1.1, leaf("5f7d4e"), bottom=False)


def plaza(m):
    m.cap(GROUND, .05, pavers("b9b4ab"))
    for x in (-66, -44, -13, 16, 45):
        m.light(x, -20.5, 3.5, 11, "ffcf94")


def build(m):
    plaza(m)
    podium(m)
    glass_canopy(m, 65, 19, 8)
    glass_canopy(m, -80, -36, 8)
    entrance(m)
    deck(m)
    front_tower(m)
    rear_tower(m)
