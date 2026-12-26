"""McMaster Hall, 273 Bloor Street West, Toronto.

Local -Y faces Bloor Street, so +X runs west along the front. The plan follows
the City's massing record. Storey, eaves and roof heights are judged by eye
below its single measured height, which the spire carries.
"""
from math import cos, sin, pi, hypot
from art import (Paint, ashlar, brick, circle, edges, glass, metal, rectangle,
                 shingle, standing_seam, warm)

# The slate hall, the entry link and the 1901 memorial wing, one ring each.
HALL = [(-16, -11), (-11.7, -11), (-9.8, -9.1), (-9.8, -7.6), (12, -7.6), (12, -8.1),
        (21.4, -8.1), (21.4, 10), (12, 10), (12, 9.2), (-19.8, 9.2), (-21.5, 7.4),
        (-21.5, 3.3), (-19.8, 1.6), (-17.8, 1.6), (-17.8, -9.1)]
LINK = [(-21.6, -17), (-16.5, -17), (-16.5, -12.9), (-17.8, -12.9), (-17.8, 1.6), (-21.6, 1.6)]
WING = [(-36.2, -18.5), (-21.6, -18.5), (-21.6, 4.4), (-36.2, 4.4)]

PLACE = dict(name="McMaster Hall", at=[-79.39622357, 43.66790361], angle=196.1,
             group="attraction", view=[-4, -3, 11, 18.95, 58, -170], detail=60,
             replace=[HALL, LINK, WING],
             lot=dict(ground=[-37.3, -22, 22.5, 11], surface="plaza"))

STONE = ashlar("8f7467")
BASE = ashlar("b3a88f")
BAND = ashlar("cabd9f")
BRICK = brick("9f523f")
PORCH = brick("ad5b3e")
SHADE = brick("753b2f")
SLATE = shingle("6f7a82")
SLATE_DARK = shingle("56616a")
COPING = ashlar("7d766a")
TIMBER = Paint("cfc6b0")
GLASS = glass("35434d")
DARK = metal("33302e")
COPPER = standing_seam("7ba893")
DOOR = Paint("5a2c20")
LIT = ("f2c987", "e8b873", "f6d9a4")

EAVES, DECK, RIDGE, TOP = 18, 22, 24.6, 33.9
FLOORS = ((4.7, 3.5), (9.75, 2.45), (13.95, 2.35))  # sill and height


def room(*key):
    """One pane in five has its lights on. The same rooms at every distance."""
    n = 17
    for k in key:
        n = (n*31+int(round(k*7))) % 1009
    n = n*n % 1009
    return warm(LIT[n % 3]) if n % 100 < 21 else GLASS


def grow(ring, d):
    """Move every wall of a counterclockwise ring outward."""
    out = []
    for i, b in enumerate(ring):
        a, c = ring[i-1], ring[(i+1) % len(ring)]
        u, v = (b[0]-a[0], b[1]-a[1]), (c[0]-b[0], c[1]-b[1])
        p, q = hypot(*u), hypot(*v)
        n, k = (u[1]/p, -u[0]/p), (v[1]/q, -v[0]/q)
        f = d/(1+n[0]*k[0]+n[1]*k[1])
        out.append((b[0]+f*(n[0]+k[0]), b[1]+f*(n[1]+k[1])))
    return out


def belt(m, ring, z, h, d, paint, ledge=False):
    outer = grow(ring, d)
    m.sides(outer, z, outer, z+h, paint)
    if ledge:
        for (a, b), (p, q) in zip(edges(outer), edges(ring)):
            m.quad((*a, z+h), (*b, z+h), (*q, z+h), (*p, z+h), paint)


def sash(f, s, z, w, h, out, key, arched=False, trim=BRICK):
    m = f.model
    pane = room(*key)
    if arched:
        if m.detail:
            f.arch(s, z-.12, w+.75, h+.5, trim, out+.05, 8)
        f.arch(s, z, w, h, pane, out+.1, 8 if m.detail else 3)
    else:
        if m.detail:
            f.panel(s, z-.1, w+.5, h+.1, trim, out+.05)
        f.panel(s, z, w, h, pane, out+.1)
    if m.detail:
        f.panel(s, z+h*.48, w, .1, DARK, out+.14)
        f.box(s, z-.24, w+.4, .3, .16, BAND, out+.08)


def gabled(f, s, w, z, shoulder, apex, out, back, paint, slate=SLATE):
    """A bay or dormer with a pointed front and a small roof behind it."""
    m = f.model
    a, b = s-w/2, s+w/2
    p = f.pt
    m.quad(p(a, z, out), p(b, z, out), p(b, shoulder, out), p(a, shoulder, out), paint)
    m.tri(p(a, shoulder, out), p(b, shoulder, out), p(s, apex, out), paint)
    m.quad(p(a, z, -back), p(a, z, out), p(a, shoulder, out), p(a, shoulder, -back), paint)
    m.quad(p(b, z, out), p(b, z, -back), p(b, shoulder, -back), p(b, shoulder, out), paint)
    e, k = .16, (apex-shoulder)/(w/2)
    low, ridge = shoulder-e*k+.1, apex+.1
    m.quad(p(b+e, low, out-.18), p(b+e, low, -back), p(s, ridge, -back), p(s, ridge, out-.18), slate)
    m.quad(p(a-e, low, -back), p(a-e, low, out-.18), p(s, ridge, out-.18), p(s, ridge, -back), slate)
    if z > 1:
        m.quad(p(a, z, -.05), p(b, z, -.05), p(b, z, out), p(a, z, out), paint)


def coping(f, s, w, shoulder, apex, out, r=.13, paint=COPING):
    m = f.model
    m.beam(f.pt(s-w/2-.1, shoulder, out), f.pt(s, apex+.08, out), r, paint, 4)
    m.beam(f.pt(s, apex+.08, out), f.pt(s+w/2+.1, shoulder, out), r, paint, 4)
    m.box(*f.xy(s, out-.05), apex-.05, 2.2*r, 2.2*r, 3.6*r, paint, f.angle)


def dormer(f, s):
    gabled(f, s, 1.4, EAVES+.05, 20.25, 21.45, -.35, 2.3, TIMBER, SLATE_DARK)
    f.arch(s, 18.5, .86, 1.75, room(s, f.a[0], f.a[1], 4), -.31, 6 if f.model.detail else 2)
    if f.model.detail:
        coping(f, s, 1.5, 20.2, 21.42, -.28, .085, TIMBER)


def pair(f, s, front=True):
    """The projecting brick bay with twin windows and its own gable."""
    m, w, out = f.model, 3.7, .5
    gabled(f, s, w, 8.6, 21.3, 23.7, out, 5.4, BRICK)
    for i, (z, h) in enumerate(FLOORS[1:]+((18.55, 2.3),)):
        for t in (-.72, .72):
            sash(f, s+t, z, .95, h, out, (s, t, z, f.a[0], f.a[1]), i == 2, SHADE)
        if m.detail and i < 2:
            f.panel(s, z+h, w, .4, BAND, out+.07)
            for t in (-.72, .72):
                f.panel(s+t, z+h+.62, .95, .62, STONE, out+.06)
            f.box(s, z-.4, w+.12, .3, .16, COPING, out)
    if m.detail:
        for t in (-1.55, 1.55):                      # corbels over the ground floor
            f.box(s+t, 7.75, .6, .42, .9, BRICK, .2)
        f.panel(s, 8.72, 2.2, .42, SHADE, out+.05)
        f.panel(s, 21.45, 1.5, .55, STONE, out+.05)
        coping(f, s, w, 21.3, 23.7, out)


def singles(f, places, dormers=True):
    for s in places:
        for i, (z, h) in enumerate(FLOORS):
            sash(f, s, z, 1.08, h, 0, (s, z, f.a[0], f.a[1]), i == 0)
            if f.model.detail and i == 1:
                f.arch(s, 12.62, 1.6, .85, BRICK, .07, 6)
                f.arch(s, 12.62, 1.05, .56, STONE, .1, 6)
        f.panel(s, 1.05, 1.1, 1.45, room(s, 9, f.a[0]), .14)
        if dormers:
            dormer(f, s)


def under(f, s):
    z, h = FLOORS[0]
    sash(f, s, z, 1.08, h, 0, (s, z, f.a[0], f.a[1]), True)
    f.panel(s, 1.05, 1.1, 1.45, room(s, 9, f.a[1]), .14)


def chimney(m, x, y):
    m.box(x, y, 21.6, .7, 2.3, 4.4, BRICK, bottom=False, top=False)
    m.box(x, y, 26, .94, 2.54, .35, BRICK)
    m.box(x, y, 26.35, .8, 2.4, .5, SHADE, top=DARK, bottom=False)
    if m.detail:
        m.box(x, y, 23.9, .86, 2.46, .22, SHADE)
        for t in (-.8, -.27, .27, .8):
            for side in (-1, 1):
                m.box(x+side*.38, y+t, 24.12, .12, .24, 1.88, BRICK, top=False, bottom=False)


def finial(m, x, y, z, h):
    m.column(x, y, z-.1, .09, h, DARK, 5, .02)
    if m.detail:
        m.ellipsoid(x, y, z+h*.35, .17, .17, .17, DARK, 6, 4)


def roofs(m):
    # Main range: a steep lower slope, a dark vent strip and a low hipped top.
    low = [(-12.5, -7.9), (14, -7.9), (14, 9.5), (-12.5, 9.5)]
    deck = [(-12.5, -5.5), (14, -5.5), (14, 7.1), (-12.5, 7.1)]
    m.sides(low, EAVES, deck, DECK, SLATE)
    m.sides(deck, DECK, deck, DECK+.5, DARK)
    lip = grow(deck, .22)
    m.prism(lip, DECK+.5, DECK+.62, COPING, cap=False)
    m.prism(lip, DECK+.62, RIDGE, SLATE, roof=[(-11, .79), (10.6, .79), (10.6, .81), (-11, .81)])
    if m.detail:
        f = m.wall(deck[0], deck[1])
        f.row(40, DECK+.08, .36, .3, COPING, .5, .04)
        m.beam((-11, .8, RIDGE+.02), (10.6, .8, RIDGE+.02), .1, COPING, 4)

    # West pavilion, with the pointed roof behind the street gable.
    rim = grow(rectangle(16.7, .95, 9.4, 18.1), .3)
    top = grow(rectangle(16.7, .95, 9.4, 18.1), -2.4)
    m.prism(rim, EAVES, DECK, SLATE, SLATE_DARK, roof=top)
    m.prism([(12.2, -7.6), (20.7, -7.6), (20.7, 1.6), (12.2, 1.6)], EAVES+.7, 26, SLATE,
            cap=False, roof=[(16.44, -3.01), (16.46, -3.01), (16.46, -2.99), (16.44, -2.99)])
    finial(m, 16.45, -3, 26, 1.3)

    # East pavilion. Two peaks and the ridge that joins them.
    ring = grow([(-16, -11), (-11.7, -11), (-9.8, -9.1), (-9.8, 5), (-17.8, 5), (-17.8, -9.1)], .3)
    m.prism(ring, EAVES, 25.9, SLATE, cap=False,
            roof=[(-13.81, -5.8), (-13.79, -5.8), (-13.79, -5.7), (-13.79, 4), (-13.81, 4), (-13.81, -5.7)])
    finial(m, -13.8, -5.8, 25.9, 1.3)
    ring = grow([(-19.8, 1.6), (-13, 1.6), (-13, 9.2), (-19.8, 9.2), (-21.5, 7.4), (-21.5, 3.3)], .3)
    m.prism(ring, EAVES, 25.6, SLATE, cap=False,
            roof=[(-17+.01*cos(a*pi/3-2), 5.35+.01*sin(a*pi/3-2)) for a in range(6)])
    finial(m, -17, 5.35, 25.6, 1.3)


def spire(m):
    x, y = 1.3, .8
    m.box(x, y, 23, 2, 2, 5.1, SLATE_DARK, top=False, bottom=False)
    for f in m.walls(rectangle(x, y, 2, 2)):
        for t in (.62, 1.38):
            f.panel(t, 25.6, .52, 2.1, TIMBER, .05)
            if m.detail:
                for z in (25.8, 26.15, 26.5, 26.85, 27.2):
                    f.panel(t, z, .46, .13, DARK, .08)
        if m.detail:
            f.panel(1, 25.2, 2, .18, TIMBER, .06)
    m.box(x, y, 28.1, 2.7, 2.7, .22, DARK)
    eaves = rectangle(x, y, 2.7, 2.7)
    m.prism(eaves, 28.32, 29.2, SLATE, cap=False, roof=rectangle(x, y, 1.75, 1.75))
    m.prism(rectangle(x, y, 1.75, 1.75), 29.2, 32.7, SLATE, cap=False, roof=rectangle(x, y, .08, .08))
    m.column(x, y, 32.5, .07, TOP-32.5, DARK, 5, .03)
    if m.detail:
        m.box(x, y, 33.25, .62, .05, .06, DARK)
        m.box(x, y, 33.25, .05, .62, .06, DARK)


def centre(m):
    """The tall entrance gable."""
    front = m.wall((-1.5, -7.6), (4.2, -7.6))
    s, w, out = 2.85, 5.7, 1.3
    gabled(front, s, w, 0, 23, 26.5, out, 8.2, BRICK)
    front.panel(s, 0, w, 3.2, BASE, out+.05)
    for i, (z, h) in enumerate(((10.35, 1.85), (13.95, 2.35), (18.3, 2.35))):
        for t in (-1.2, 0, 1.2):
            sash(front, s+t, z, .88, h, out, (t, z, 5), False, SHADE)
        front.panel(s, z+h+.02, w-.02 if i < 2 else 3.7, .34, BAND, out+.07)
        if m.detail:
            front.box(s, z-.42, w+.14, .34, .18, COPING, out)
            for t in (-1.2, 0, 1.2):
                front.panel(s+t, z-1.15, .88, .6, STONE, out+.07)
    front.arch(s, 21.05, 4.1, 2.75, SHADE, out+.06, 12 if m.detail else 5)
    front.arch(s, 21.05, 3.5, 2.45, STONE, out+.1, 12 if m.detail else 5)
    if m.detail:
        for t, h in ((-1.2, .75), (0, 1.4), (1.2, .75)):
            front.arch(s+t, 21.05, 1.1, h, BRICK, out+.14, 8)
            front.arch(s+t, 21.05, .72, h-.2, STONE, out+.18, 8)
        front.arch(s, 24.45, .42, .95, DARK, out+.08, 6)
        for t in (-2.6, -2.1, 2.1, 2.6):
            front.box(s+t, 12.8, .3, .2, 9.4, BRICK, out)
        coping(front, s, w, 23, 26.5, out, .17)
    m.column(*front.xy(s, out-.1), 26.4, .22, 1, COPING, 6, .03)

    back = m.wall((4.2, 9.2), (-1.5, 9.2))
    gabled(back, 2.85, 4.4, 0, 21.6, 24.5, .5, 7, BRICK)
    back.panel(2.85, 0, 4.4, 3.2, BASE, .55)
    for z, h in FLOORS+((18.6, 2.2),):
        for t in (-1.2, 0, 1.2):
            sash(back, 2.85+t, z, .85, h, .5, (t, z, 8), False, SHADE)


def porch(m):
    x0, x1, y0, y1, floor = -1.2, 4, -11.3, -8.9, 2.1
    f = m.wall((x0, y0), (x1, y0))
    mid, half, spring, head = 2.6, 1.45, 5.95, 10.1
    m.box(1.4, (y0+y1)/2, 0, 5.2, 2.4, floor, BASE, top=BASE, bottom=False)
    for s in (.575, 4.625):
        x, _ = f.xy(s)
        m.box(x, y0+.6, floor, 1.15, 1.2, 1.2, BASE, top=BASE, bottom=False)
        m.box(x, y0+.6, 3.3, 1.02, 1.08, spring-3.3, PORCH, top=False, bottom=False)
        m.box(x, y0+.6, spring-.28, 1.2, 1.26, .28, BAND)
    # An open arch in the front. Its soffit runs back to the doors.
    n = 14 if m.detail else 6
    pts = [(mid-half*cos(pi*i/n), spring+half*sin(pi*i/n)) for i in range(n+1)]
    f.panel(mid-half-.575, spring, 1.15, head-spring, PORCH, 0)
    f.panel(mid+half+.575, spring, 1.15, head-spring, PORCH, 0)
    for (a, p), (b, q) in zip(pts, pts[1:]):
        m.quad(f.pt(a, p), f.pt(b, q), f.pt(b, head), f.pt(a, head), PORCH)
        m.quad(f.pt(a, p, -2.3), f.pt(b, q, -2.3), f.pt(b, q), f.pt(a, p), SHADE)
        if m.detail:
            k = 1.27
            o = [(mid+(u-mid)*k, spring+(v-spring)*k) for u, v in ((a, p), (b, q))]
            m.quad(f.pt(a, p, .06), f.pt(b, q, .06), f.pt(*o[1], .06), f.pt(*o[0], .06), SHADE)
    for a, b in (((x1, y0), (x1, y1)), ((x0, y1), (x0, y0))):
        g = m.wall(a, b)
        g.panel(g.length/2, floor, g.length, head-floor, PORCH, 0)
        g.arch(g.length/2, floor+1.2, 1.05, 3.9, DARK, .05, 8 if m.detail else 3)
    m.quad((x0, y0, head), (x1, y0, head), (x1, y1, head), (x0, y1, head), COPING)
    # Doors and the fanlight above.
    d = m.wall((x0, y1-.06), (x1, y1-.06))
    d.panel(mid, floor, 2.9, 2.75, DOOR, .02)
    d.arch(mid, 4.85, 2.9, 2.4, warm("e6a964"), .02, 8 if m.detail else 4)
    if m.detail:
        d.box(mid, 4.72, 2.9, .2, .22, BAND, .05)
        for t in (-1, -.35, .35, 1):
            d.arch(mid+t, 3.3, .42, 1.2, warm("cf9550"), .07, 5)
        for s in (1.4, 3.8):
            m.column(*f.xy(s, -.25), 3.3, .24, spring-3.55, ashlar("a0624e"), 8)
        f.panel(mid, 8.05, 3.3, .3, SHADE, .06)
        f.box(mid, 8.5, 5.4, .25, .16, COPING, .02)
        for i in range(7):
            f.panel(mid-1.5+i*.5, 8.98, .2, .55, DARK, .05)
        for s in (.45, 4.75):
            f.box(s, 8.6, .8, .36, 1.75, PORCH, .06, COPING)
    f.box(mid, head-.24, 5.5, .4, .24, COPING, .04)
    # Seven steps between plain stone cheeks.
    n = 7 if m.detail else 3
    for i in range(n):
        h = floor*(n-i)/(n+1)
        m.box(1.4, y0-(i+.5)*2.9/n, 0, 3.5, 2.9/n, h, BAND, bottom=False)
    for x in (-.6, 3.4):
        m.prism(rectangle(x, y0-1.6, .5, 3.2), 0, .55, BASE, cap=False)
        a, b, y, z = x-.25, x+.25, y0, y0-3.2
        m.quad((a, z, .55), (b, z, .55), (b, y, 2.2), (a, y, 2.2), BAND)
        m.quad((b, z, .55), (b, y, .55), (b, y, 2.2), (b, z, .55), BASE)
        m.quad((a, y, .55), (a, z, .55), (a, z, .55), (a, y, 2.2), BASE)
    if m.detail:
        m.rail([(1.4, y0-2.8, 1.2), (1.4, y0-.2, 3)], .035, DARK, 4)
    m.light(1.4, y0-.6, 5.2, 5.5, "ffc37c")


def hall(m):
    m.prism(HALL, 0, EAVES, STONE, cap=False)
    belt(m, HALL, 0, 3.2, .1, BASE, True)
    belt(m, HALL, 12.2, .4, .05, BAND)
    belt(m, HALL, 16.3, .38, .05, BAND)
    belt(m, HALL, 16.7, 1.05, .1, BRICK)
    if m.detail:
        belt(m, HALL, 3.2, .18, .14, BAND, True)
        belt(m, HALL, 8.95, .26, .05, SHADE)
        belt(m, HALL, 13.2, .22, .05, SHADE)
        belt(m, HALL, 17.0, .16, .17, SHADE)
        belt(m, HALL, 17.32, .16, .2, SHADE)
    belt(m, HALL, 17.75, .27, .34, COPING, True)
    f = m.walls(HALL)
    pair(f[0], 2.15); under(f[0], 2.15)
    for i in (1, 15):
        singles(f[i], (f[i].length/2,), False)
    singles(f[3], (1.45, 6.8, 15.3, 20.4))
    for s in (4.15, 17.9):
        pair(f[3], s); under(f[3], s)
    singles(f[5], (1.2, 8.2))
    pair(f[5], 4.7); under(f[5], 4.7)
    singles(f[6], (2.4, 12, 15.6))
    pair(f[6], 7.1); under(f[6], 7.1)
    singles(f[7], (1.6, 7.8))
    pair(f[7], 4.7); under(f[7], 4.7)
    singles(f[9], (1.4, 6.6, 15.1, 20.2, 23.1))
    for s in (3.9, 17.65):
        pair(f[9], s); under(f[9], s)
    singles(f[9], (27.6,), False)
    for i in (10, 11, 12):
        singles(f[i], (f[i].length/2,), i == 11)
    singles(f[14], (1.7, 8.9))
    pair(f[14], 5.2)
    roofs(m)
    for x in (12.55, 3.8, -1.15, -10.05):
        chimney(m, x, -4)
    for x in (12.55, 3.8, -1.15, -7.95):
        chimney(m, x, 5.5)
    if m.detail:                                     # downpipes at the pavilions
        for x, y in ((-9.55, -7.85), (11.75, -7.85)):
            m.beam((x, y, .2), (x, y, 17.8), .09, DARK, 4)


def link(m):
    # A low passage beside the hall, and the gabled side entrance ahead of it.
    m.prism([(-21.6, -13), (-17.8, -13), (-17.8, 1.6), (-21.6, 1.6)], 0, 4.4, STONE, COPING)
    ring = [(-21.6, -17), (-16.5, -17), (-16.5, -12.9), (-21.6, -12.9)]
    m.prism(ring, 0, 5.9, STONE, cap=False)
    belt(m, ring, 0, 3.2, .1, BASE, True)
    belt(m, ring, 5.5, .4, .06, BRICK)
    a, b, c, d = ring
    y = -14.95
    m.quad((a[0], a[1]-.25, 5.8), (b[0]-.4, b[1]-.25, 5.8), (b[0]-.4, y, 7.9), (a[0], y, 7.9), SLATE)
    m.quad((c[0]-.4, c[1]+.25, 5.8), (d[0], d[1]+.25, 5.8), (d[0], y, 7.9), (c[0]-.4, y, 7.9), SLATE)
    m.tri((*b, 5.9), (*c, 5.9), (b[0], y, 8.1), STONE)
    m.tri((c[0]-.45, c[1], 5.9), (b[0]-.45, b[1], 5.9), (b[0]-.45, y, 8.1), STONE)
    for p in (b, c):
        q = (b[0], y)
        m.quad((*p, 5.9), (*q, 8.1), (q[0]-.45, y, 8.1), (p[0]-.45, p[1], 5.9), COPING)
        m.quad((p[0]-.45, p[1], 5.9), (q[0]-.45, y, 8.1), (*q, 8.1), (*p, 5.9), COPING)
    e = m.wall(b, c)
    e.arch(2.05, 2, 2, 4.1, BRICK, .13, 8 if m.detail else 4)
    e.arch(2.05, 2, 1.25, 3.65, DOOR, .17, 8 if m.detail else 4)
    g = m.wall(a, b)
    for s in (1.7, 2.6, 3.5):
        if m.detail:
            g.arch(s, 4, .85, 1.35, BRICK, .05, 6)
        g.arch(s, 4.1, .5, 1.1, GLASS, .09, 5 if m.detail else 2)
    for i in range(4 if m.detail else 2):
        n = 4 if m.detail else 2
        m.box(-16.5+(i+.5)*2/n, y, 0, 2/n, 1.7, 1.9*(n-i)/n, BAND, bottom=False)
    m.light(-15.6, y, 4.6, 3.2, "ffc37c")


def wing(m):
    """Castle Memorial Hall of 1901, now the Mazzoleni concert hall."""
    x0, x1, y0, y1 = -36.2, -21.6, -18.5, 4.4
    x, wall, peak = (x0+x1)/2, 9.6, 15.4
    m.prism(WING, 0, wall, STONE, cap=False)
    belt(m, WING, 0, 3.3, .1, BASE, True)
    f = m.walls(WING)
    for g in (f[0], f[2]):
        m.tri(g.pt(0, wall), g.pt(g.length, wall), g.pt(g.length/2, peak), STONE)
    o, dz = .35, .35*(peak-wall)/7.3
    for side in (-1, 1):
        lo = [(x+side*(7.3+o), y, wall-dz+.12) for y in (y0+.35, y1-.35)]
        hi = [(x, y, peak+.12) for y in (y0+.35, y1-.35)]
        q = (lo[0], lo[1], hi[1], hi[0])
        m.quad(*(q if side > 0 else q[::-1]), SLATE)
        for y in (y0+.18, y1-.18):
            m.beam((x+side*7.45, y, wall+.02), (x, y, peak+.15), .24, COPING, 4)
    g = f[0]
    s = g.length/2
    for i, t in enumerate((-3.6, -1.2, 0, 1.2)):
        g.panel(s+t, .8, .95, 2, room(i, 3, 21), .14)
    for t in (-2.55, -1.3, 0, 1.3, 2.55):            # bricked-up openings
        g.panel(s+t, 5.1, .95, 1.4, BRICK, .06)
    if m.detail:
        g.box(s, 6.5, 6.4, .2, .25, BAND, .03)
        g.box(s, 4.85, 6.4, .25, .2, BAND, .03)
        g.box(s, 7.95, 4.6, .25, .2, BAND, .04)
    for t in (-.95, .95):
        g.arch(s+t, 8.15, 1.95, 3.9, SHADE, .05, 9 if m.detail else 4)
        g.arch(s+t, 8.15, 1.3, 3.5, BRICK, .09, 9 if m.detail else 4)
    disc = [(s+cos(2*pi*i/10), 13.05+sin(2*pi*i/10)) for i in range(10)]
    for r, paint, d in ((.88, BRICK, .06), (.46, DARK, .1)):
        ring = [g.pt(s+(a-s)*r, 13.05+(b-13.05)*r, d) for a, b in disc]
        for a, b in edges(ring):
            m.tri(g.pt(s, 13.05, d), a, b, paint)
    # Tall arched windows down each side, between plain buttresses.
    for k in (1, 3):
        g = f[k]
        for i in range(5):
            s = 3.2+i*4.15
            if m.detail:
                g.arch(s, 4.3, 2.1, 4.2, BRICK, .05, 8)
            g.arch(s, 4.55, 1.4, 3.65, room(i, k, 6), .1, 8 if m.detail else 3)
            g.panel(s, 1, 1.2, 1.6, room(i, k, 13), .14)
        for i in range(6):
            g.box(1.1+i*4.15, 0, .7, .5, 7.8, STONE, .2, BAND)
        g.panel(g.length/2, wall-.75, g.length, .5, BRICK, .06)
    # Round stair at the inner front corner.
    c = (-23.8, -18.7)
    n = 20 if m.detail else 12
    m.column(*c, 0, 2.3, 3.3, BASE, n, cap=BASE)
    m.column(*c, 3.3, 2.2, 5.6, STONE, n, cap=False)
    m.column(*c, 8.9, 2.28, .45, BRICK, n, cap=False)
    m.column(*c, 9.3, 2.5, 2.6, COPPER, n, 0)
    for i, a in enumerate((-2.2, -1.45, -.7)):
        p, q = [(c[0]+2.24*cos(a+t), c[1]+2.24*sin(a+t)) for t in (-.17, .17)]
        g = m.wall(p, q)
        g.panel(g.length/2, 6.2+i*.65, .55, 1.15, GLASS if i else BRICK, .06)
        g.panel(g.length/2, .8, .8, 1.9, GLASS, .13)
    # Slate ventilator on the ridge.
    m.box(-28.9, -13.9, 14.6, 1.35, 1.35, 1.7, SLATE_DARK, top=False, bottom=False)
    m.box(-28.9, -13.9, 16.3, 1.75, 1.75, .16, DARK)
    m.prism(rectangle(-28.9, -13.9, 1.7, 1.7), 16.46, 19.9, SLATE, cap=False,
            roof=rectangle(-28.9, -13.9, .05, .05))


def build(m):
    hall(m)
    centre(m)
    porch(m)
    spire(m)
    link(m)
    wing(m)
