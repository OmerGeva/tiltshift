"""122-126 Bowdoin Street: brick flats over a two-storey limestone street base."""
from math import pi, cos, sin
from art import ashlar, brick, glass, metal, warm, window, lit, convex_parts, edges

# Local east/north metres. The first two walls bend along Bowdoin Street, the
# notch on the east is the light court shared with 20 Ashburton Place.
RING = [(-8.7, 12.2), (-7.9, -5.7), (-5.7, -17.2), (2.0, -15.9), (1.0, -10.9),
        (2.4, -10.6), (2.7, -11.6), (11.3, -9.6), (9.1, -.6), (3.85, -1.95),
        (1.95, 5.7), (3.2, 4.45), (5.0, 4.8), (5.5, 6.5), (3.9, 13.4)]
PENT = [(-2.7, -6.1), (.6, -3.2), (3.8, -2.4), (1.85, 5.7), (-3.3, 2.2)]
STACK = [(-3.5, 4.4), (-1.6, 4.4), (-1.6, 6.3), (-3.5, 6.3)]
# The survey shell is quantised, so the cut runs slightly past every open face.
# It clears the open light court and northeast recess and stops at the 20 Ashburton Place wall.
CUT = [(-9.3, 12.8), (-8.5, -5.7), (-6.2, -17.9), (2.7, -16.5), (1.8, -11.4),
       (2.2, -12.3), (11.5, -10.1), (9.1, -.6), (7.1, -1.05), (4.85, 8.7),
       (6.6, 10.45), (9.0, 10.9), (9.0, 14.6)]

PLACE = dict(name="122–126 Bowdoin Street", at=[-71.0627169, 42.3588598], angle=0,
             group="building", view=[-3, 0, 14, 18.75, 58, 118], detail=70,
             replace=[PENT, STACK], buildingCut=convex_parts(CUT))

FOOT, BASE, ROOF, TOP = -1.5, 8.1, 30.2, 31.2
FLOOR = (ROOF-.3-BASE)/7
RED = brick("a1695a")
SIDE = brick("94675a")
LIME = ashlar("d9cfba")
TRIM = "e6dcc8"
SHADE = "c6bba5"
GRANITE = "8d8a84"
GREEN = metal("2f5f55")
TEAL = metal("2d5a62")
NAVY = metal("2b3d56")
FRAME = metal("43474a")
DARK = glass("36434b")
PANE = glass("465862")
TAR = "6f7376"


def occupied(floor, bay, side):
    """About one room in five, unrelated between floors and fronts."""
    k = (floor*47 + bay*83 + side*29 + floor*bay*13 + floor*floor*7) % 101
    return warm("8a7a5e") if k < 11 else window("7f7f70") if k < 20 else None


def sashes(m, w, s, z, h, count, floor, bay, side, frame=GREEN):
    """A pair or a run of three sashes. One merged pane when far away."""
    pane, gap = (.86, .1) if count == 3 else (.95, .85)
    if count == 1:
        pane, gap = 1.05, 0
    span = count*pane + (count-1)*gap
    light = occupied(floor, bay, side)
    joined = count == 3
    groups = [(s, span)] if joined or count == 1 else [
        (s-(pane+gap)/2, pane), (s+(pane+gap)/2, pane)]
    for c, width in groups:
        if m.detail:
            w.panel(c, z-.09, width+.22, h+.18, frame, .04)
            w.box(c, z-.24, width+.42, .22, .15, TRIM, .07)
        else:
            w.panel(c, z, width+.1, h, DARK, .05)
    for i in range(count):
        c = s + (i-(count-1)/2)*(pane+gap)
        on = light if light and i == (floor+bay+side) % count else None
        if m.detail:
            w.panel(c, z, pane, h, on or (PANE if (i+floor) % 2 else DARK), .06)
            w.panel(c, z+h*.49, pane, .07, frame, .08)
            w.panel(c, z+h*.52, .04, h*.48, frame, .075)
        elif on:
            w.panel(c, z, pane, h, on, .08)
    return groups


def quoins(m, w, s, z, top):
    if not m.detail:
        return
    n = 0
    while z+.4 < top:
        w.panel(s, z, .95 if n % 2 else .68, .36, TRIM, .045)
        z += .78
        n += 1


def surround(w, groups, z, h):
    for c, width in groups:
        for side in (-1, 1):
            w.panel(c+side*(width/2+.21), z-.1, .2, h+.34, TRIM, .055)
        w.panel(c, z+h+.09, width+.62, .22, TRIM, .055)
        w.panel(c, z+h+.12, .26, .42, TRIM, .09)


def shop(m, w, s, width, seed):
    """Teal cast shopfront with a transom and an unlettered fascia."""
    w.panel(s, .55, width, 3.2, FRAME, .07)
    w.panel(s, 3.75, width, .72, NAVY, .1)
    n = max(3, round(width/1.1))
    step = (width-.3)/n
    for i in range(n):
        c = s-width/2+.15+step*(i+.5)
        w.panel(c, .68, step-.1, 1.95, warm("806d50") if (i+seed) % 3 == 0 else DARK, .1)
        if m.detail:
            w.panel(c, 2.85, step-.1, .8, PANE, .1)
    if m.detail:
        w.panel(s, 0, width, .55, "7d4b45", .09)
        for side in (-1, 1):
            w.box(s+side*(width/2+.1), 0, .24, .26, 4.5, TEAL, .1)
            x, y = w.xy(s+side*(width/2+.1), .1)
            m.column(x, y, 4.62, .06, .34, "bd9e60", 6, upper=.13)
        w.box(s, 4.47, width+.5, .42, .15, TEAL, .13)
        # Low scrolled crest around a blank oval.
        w.panel(s, 4.62, 1.15, .2, TEAL, .16)
        o = [w.pt(s+.25*cos(2*pi*i/10), 5.0+.36*sin(2*pi*i/10), .16) for i in range(10)]
        for i in range(1, 9):
            m.tri(o[0], o[i], o[i+1], TEAL)


def portal(m, w, s, door):
    """Radiating stone arch, small fanlight and a green-framed doorway."""
    n = 10 if m.detail else 5
    w.arch(s, .1, 2.75, 4.95, SHADE, .05, n)
    w.panel(s, 2.75, 1.95, .3, GREEN, .12)
    w.panel(s, .1, 1.75, 2.65, GREEN if door else FRAME, .08)
    centre = w.pt(s, 3.05, .1)
    fan = [w.pt(s+.72*cos(pi*i/n), 3.05+.95*sin(pi*i/n), .1) for i in range(n+1)]
    for a, b in zip(fan, fan[1:]):
        m.tri(centre, a, b, warm("a08d68"))
    if m.detail:
        for side in (-1, 1):
            w.panel(s+side*.42, .55 if door else .2, .68, 1.95 if door else 2.35,
                    DARK if door else warm("6f6652"), .11)
        for i in range(1, 8):
            t = pi*i/8
            c, q = cos(t), sin(t)
            a = [w.pt(s+r*c+e*q, 3.63+r*q-e*c, .075)
                 for r, e in ((.75, -.018), (1.33, -.045), (1.33, .045), (.75, .018))]
            m.quad(*a[::-1], TRIM)


def lantern(m, w, s):
    if m.detail:
        w.box(s, 2.65, .08, .42, .08, NAVY, .2)
        w.box(s, 2.72, .24, .24, .42, lit("f2b55f"), .36)
        x, y = w.xy(s, .36)
        m.column(x, y, 3.14, .2, .24, NAVY, 6, upper=.03)
    m.light(*w.pt(s, 2.9, .5), 3.2, "ffbf78")


def upper(m, w, bays, side, street=True):
    """Seven brick storeys above the base course."""
    for j in range(7):
        z = BASE+.85+j*FLOOR
        for b, (s, count) in enumerate(bays):
            g = sashes(m, w, s, z, 1.68, count, j+2, b, side)
            if m.detail and street and j == 0:
                surround(w, g, z, 1.68)
            if m.detail and street and (j*5+b*3+side) % 11 == 2:
                w.box(g[0][0], z, .62, .5, .4, "d4d5d0", .24)


def street(m, w, a, b):
    """Limestone and brick skins, courses and cornice for one public front."""
    mid, long = w.length/2, w.length
    m.quad((*a, FOOT), (*b, FOOT), (*b, BASE), (*a, BASE), LIME)
    m.quad((*a, BASE), (*b, BASE), (*b, TOP-.2), (*a, TOP-.2), RED)
    w.panel(mid, FOOT, long, .55-FOOT, GRANITE, .06)
    w.box(mid, BASE-.3, long+.3, .7, .34, TRIM, .1)
    if m.detail:
        w.box(mid, BASE-.48, long+.12, .32, .18, SHADE, .04)
        w.box(mid, BASE+FLOOR, long+.06, .2, .2, TRIM, .02)
        w.box(mid, ROOF-FLOOR-.15, long+.06, .24, .24, TRIM, .02)
    w.box(mid, ROOF-.05, long+.3, .6, .34, TRIM, .12)


def build(m):
    walls = m.walls(RING)
    pairs = list(edges(RING))
    for i, (w, (a, b)) in enumerate(zip(walls, pairs)):
        if i in (0, 1, 14):
            street(m, w, a, b)
        elif i != 8:
            m.quad((*a, FOOT), (*b, FOOT), (*b, TOP-.2), (*a, TOP-.2), SIDE)
        else:   # party line with 20 Ashburton Place
            m.quad((*a, FOOT), (*b, FOOT), (*b, ROOF), (*a, ROOF), SIDE)
        if i in (8, 9, 10, 11, 12):
            continue
        # White-coped parapet, with a real back face over the roof.
        m.quad(w.pt(w.length, ROOF, -.42), w.pt(0, ROOF, -.42),
               w.pt(0, TOP-.2, -.42), w.pt(w.length, TOP-.2, -.42), SIDE)
        w.box(w.length/2, TOP-.2, w.length+.1, .56, .2, "ece7dc", -.17)
    m.cap(RING, ROOF, TAR)

    north, south, ashburton = walls[0], walls[1], walls[14]
    # Bowdoin Street, read north to south.
    shop(m, north, 3.05, 4.25, 0)
    arches = (7.4, 11.0, 14.6)
    for i, s in enumerate(arches):
        portal(m, north, s, i == 2)
    for s in (9.2, 12.8):
        lantern(m, north, s)
    for s in (5.65, 9.2, 12.8, 16.35):
        north.box(s, .55, .5, .2, BASE-.95, TRIM, .02)
        if m.detail:
            north.box(s, 6.95, .66, .3, .22, SHADE, .06)
    shop(m, south, 2.05, 3.45, 1)
    shop(m, south, 8.35, 3.45, 2)
    shop(m, ashburton, ashburton.length-3.1, 4.1, 1)

    first = [(3.05, 3), *[(s, 2) for s in arches]]
    second = [(1.95, 3), (8.35, 2)]
    side = [(3.6, 2), (ashburton.length-3.1, 3)]
    for k, (w, bays) in enumerate(((north, first), (south, second), (ashburton, side))):
        for b, (s, count) in enumerate(bays):
            sashes(m, w, s, 5.5, 1.75, count, 1, b, k)
        upper(m, w, bays, k)
    for w, spots in ((north, (.5, 5.4, 16.5)), (south, (5.15, south.length-.5)),
                     (ashburton, (.5, 6.4, ashburton.length-.5))):
        for s in spots:
            quoins(m, w, s, BASE+.25, ROOF-.3)
    # Plain rear, court and Ashburton recess windows.
    for i, spots in ((2, (2.0, 5.7)), (3, (2.6,)), (6, (2.2, 6.2)), (13, (3.0,))):
        for j in range(8):
            z = 5.5 if j == 0 else BASE+.85+(j-1)*FLOOR
            for b, s in enumerate(spots):
                sashes(m, walls[i], s, z, 1.62, 1, j+1, b, i+3)
    for i, s in ((9, 3.9), (12, .9)):
        for j in range(3, 8):
            sashes(m, walls[i], s, BASE+.85+(j-1)*FLOOR, 1.5, 1, j+1, 0, i+3)

    # Five-sided elevator and stair penthouse, square boiler stack and roof plant.
    m.prism(PENT, ROOF, 36.0, SIDE, cap="787c7e")
    if m.detail:
        for w in m.walls(PENT):
            w.box(w.length/2, 35.9, w.length+.08, .3, .18, "cfcac0", -.08)
        w = m.wall(PENT[4], PENT[0])
        w.panel(5.6, ROOF, .95, 2.1, FRAME, .05)
        w.panel(2.8, ROOF+2.6, 1.1, 1.1, DARK, .05)
        m.box(-1.6, 2.1, 36.0, .8, .8, .5, "dcded9")
        m.box(.1, -1.3, 36.0, 1.1, .7, .7, metal("b7bcbc"))
    m.box(-2.55, 5.35, ROOF, 1.8, 1.8, 5.3, SIDE)
    m.box(-2.55, 5.35, ROOF+5.3, 2.05, 2.05, .25, TRIM)
    if m.detail:
        m.column(-2.55, 5.35, ROOF+5.55, .5, .12, "34383a", 12)
        m.box(-4.7, 9.8, ROOF, .9, 1.0, 1.7, SIDE)
        m.box(-4.7, 9.8, ROOF+1.7, 1.05, 1.15, .15, TRIM)
        m.box(-5.1, -5.6, ROOF, 1.3, 1.6, 2.1, "c8c6bd")
        m.box(-7.0, -5.6, ROOF, 1.5, .4, 1.05, TRIM)
        m.box(3.0, 10.6, ROOF+.25, 1.0, 2.3, 1.0, metal("c9cdcc"))
        for x, y in ((6.6, -5.2), (-2.4, -11.3), (.6, -5.6)):
            m.column(x, y, ROOF, .16, .75, metal("bfc4c3"), 7)
