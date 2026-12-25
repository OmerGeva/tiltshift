"""399 Geary Street (340 Mason): a 1968 arcaded brick block with a white glazed
third floor and terrace of 2019. Metres, x along Geary, y up Mason.
See source.json for what is measured and what is estimated."""
from math import cos, pi, sin
from art import brick, clear_glass, glass, leaf, metal, warm, window

W, E, S, N = -10.9, 8.2, -15.9, 16.85     # brick faces
UW, UE, UN = -10.45, 8.1, 16.35           # third-floor frame
WING, WINGN = 16.15, -8.05                # rear wing behind 381-383 Geary
BACK = 10.6                               # rear line of the terrace
BASE = -1.6
FLOOR, BRICK, ROOF, TOP = 9.72, 10.43, 14.93, 15.33
MASK = [[W, S], [WING, S], [WING, -7.3], [E, -7.3], [E, N], [W, N]]
PLACE = dict(name='399 Geary Street', at=[-122.4095924, 37.7869456], angle=9.2,
             group='building', view=[0, 1, 6, 19.75, 52, 142], detail=50,
             replace=[MASK])

TAN = brick('c2a67e')
SOLDIER = 'b0936a'
WHITE = 'eceeec'
FRAME = 'dfe3e2'
SIDE = 'cfd0cb'
CURB = 'd9d7d0'
DECK = 'd3d5d2'
BLACK = '26282b'
PANE = glass('48575e')
SHOP = glass('53636a')
STEEL = metal('aeb4b5')
INNER = -.42                              # glazing sits back in the arches
CROWN, WIDE = 8.78, 4.75
SPRING = CROWN-WIDE/2
BAND, SILL = 4.5, 5.5                     # white panel between the two shop floors
MASON = [3.55+6.3*i for i in range(5)]    # arch centres, from Geary southward
GEARY = [9.3, 15.55]                      # arch centres, from the east end


def bx(m, x0, x1, y0, y1, z0, z1, paint, top=None):
    m.box((x0+x1)/2, (y0+y1)/2, z0, x1-x0, y1-y0, z1-z0, paint, top=top, bottom=False)


def arch_path(c, half, spring, foot, n):
    """Points up the right jamb, over the arch and down the left jamb."""
    curve = [(c+half*cos(pi*i/n), spring+half*sin(pi*i/n)) for i in range(n+1)]
    return [(c+half, foot)] + curve + [(c-half, foot)]


def arcade(m, w, centres, start, stop):
    """A brick wall with real arched openings and glazing set behind it."""
    n = 14 if m.detail else 8
    at = start
    for c in centres:
        a, b = c-WIDE/2, c+WIDE/2
        w.panel((at+a)/2, BASE, a-at, BRICK-BASE, TAN, 0)
        path = arch_path(c, WIDE/2, SPRING, BASE, n)
        for (s, z), (t, y) in zip(path, path[1:]):
            m.quad(w.pt(s, z), w.pt(t, y), w.pt(t, y, INNER), w.pt(s, z, INNER), TAN)
            if s-t > .001:
                m.quad(w.pt(t, y), w.pt(s, z), w.pt(s, BRICK), w.pt(t, BRICK), TAN)
        if m.detail:
            rim = arch_path(c, WIDE/2+.38, SPRING, .95, n)
            path[0], path[-1] = (b, .95), (a, .95)
            for (p, q), (r, t) in zip(zip(path, path[1:]), zip(rim, rim[1:])):
                m.quad(w.pt(*q, .035), w.pt(*p, .035), w.pt(*r, .035), w.pt(*t, .035), SOLDIER)
        at = b
    w.panel((at+stop)/2, BASE, stop-at, BRICK-BASE, TAN, 0)


def shopfront(m, w, c, face, i, door):
    """Shop glass, white panel, then the arched upstairs window."""
    out = INNER
    w.panel(c, BASE, WIDE, .75-BASE, CURB, out+.06)
    w.panel(c, .75, WIDE, BAND-.75, SHOP, out)
    w.panel(c, BAND, WIDE, SILL-BAND, WHITE, out+.06)
    w.arch(c, SILL, WIDE, CROWN-SILL, PANE, out, 14 if m.detail else 8)
    # A few panes stay lit after dark, the same ones at both levels of detail.
    for j in range(4):
        s = c+(j-1.5)*1.17
        if (face*5+i*3+j*7+i*j) % 9 < 3:
            w.panel(s, SILL+.86, .98, 1.02, warm('8d7a5d'), out+.025)
        if (face*3+i*5+j*4) % 7 < 3:
            w.panel(s, 1.0, .98, 2.3, window('87806f'), out+.025)
    if door:
        w.panel(c, .15, 2.0, 2.75, glass('323a3e'), out+.09)
    if not m.detail:
        return
    for s in (-1.17, 0, 1.17):
        h = SPRING+(WIDE**2/4-s*s)**.5
        w.box(c+s, SILL, .09, .1, h-SILL, WHITE, out+.05)
    for s in ((-1.17, 1.17) if door else (0,)):
        w.box(c+s, .75, .09, .1, BAND-.75, WHITE, out+.05)
    for z in (SILL+.72, 3.35):
        w.box(c, z, WIDE, .1, .09, WHITE, out+.05)
    w.box(c, SILL-.05, WIDE, .2, .1, FRAME, out+.1)
    w.box(c, BAND-.05, WIDE, .2, .1, FRAME, out+.1)


def entrance_bay(m, w):
    """The full-height glass bay cut into the east end of the Geary front."""
    a, b = 1.65, 5.2
    c, wide, out = (a+b)/2, b-a, -.22
    w.panel(a/2, BASE, a, BRICK-BASE, TAN, 0)
    w.panel(c, BASE, wide, .3-BASE, CURB, out+.05)
    w.panel(c, .3, wide, BAND-.3, SHOP, out)
    w.panel(c, BAND, wide, 1.25, WHITE, out+.05)
    w.panel(c, 5.75, wide, 2.6, PANE, out)
    w.panel(c, 8.35, wide, 1.5, WHITE, out+.05)
    w.panel(c, 9.85, wide, 1.55, glass('8fa3a8'), out)
    w.panel(c-.45, 5.85, .8, 1.7, warm('8d7a5d'), out+.03)
    w.panel(c, -.35, 1.75, 3.1, glass('2b3033'), out+.08)
    w.panel(c+.42, .1, .5, 1.9, warm('8f7c5e'), out+.1)
    for s, side in ((a, 1), (b, -1)):         # brick returns
        p, q = (0, out) if side > 0 else (out, 0)
        m.quad(w.pt(s, BASE, q), w.pt(s, BRICK, q), w.pt(s, BRICK, p), w.pt(s, BASE, p), TAN)
    if m.detail:
        for s in (a+.05, c-.88, c, c+.88, b-.05):
            w.box(s, 5.75, .08, .1, 2.6, WHITE, out+.05)
            w.box(s, 9.85, .08, .1, 1.55, WHITE, out+.05)
        for s in (a+.05, c-.95, c+.95, b-.05):
            w.box(s, .3, .08, .1, BAND-.3, WHITE, out+.05)
        for z in (3.35, 6.4, 8.3, 9.85, 11.36):
            w.box(c, z, wide, .12, .08, WHITE, out+.05)


def brick_base(m):
    north, west = m.wall((E, N), (W, N)), m.wall((W, N), (W, S))
    entrance_bay(m, north)
    arcade(m, north, GEARY, 5.2, north.length)
    arcade(m, west, MASON, 0, west.length)
    for i, c in enumerate(GEARY):
        shopfront(m, north, c, 1, i, i == 1)
    for i, c in enumerate(MASON):
        shopfront(m, west, c, 2, i, i in (0, 4))
    # Plain party walls and the low yard roof beside the wing.
    m.wall((W, S), (WING, S)).panel((WING-W)/2, BASE, WING-W, TOP-BASE, SIDE, 0)
    m.wall((E, WINGN), (E, N)).panel((N-WINGN)/2, BASE, N-WINGN, BRICK-BASE, SIDE, 0)
    bx(m, E, WING-.3, WINGN, -7.3, BASE, 4.6, SIDE, DECK)
    # Dark coping on the brick, 0.45 m deep, with a soldier course under it.
    bx(m, W-.04, W+.45, S, N+.04, BRICK-.02, BRICK+.06, '5b4b38')
    for x0, x1 in ((W+.45, E-5.2), (E-1.65, E)):
        bx(m, x0, x1, N-.5, N+.04, BRICK-.02, BRICK+.06, '5b4b38')
    if m.detail:
        north.panel((5.2+north.length)/2, BRICK-.62, north.length-5.2, .56, SOLDIER, .03)
        north.panel(.825, BRICK-.62, 1.65, .56, SOLDIER, .03)
        west.panel(west.length/2, BRICK-.62, west.length, .56, SOLDIER, .03)
        for w, cs, end in ((north, GEARY, north.length), (west, MASON, west.length)):
            stops = [5.2 if w is north else 0]
            for c in cs:
                stops += [c-WIDE/2, c+WIDE/2]
            stops.append(end)
            for a, b in zip(stops[::2], stops[1::2]):   # white plinths
                w.panel((a+b)/2, BASE, b-a, .7-BASE, CURB, .045)


def third_floor(m):
    # Terrace deck runs to the back of the brick parapet.
    m.quad((W, BACK, FLOOR), (E, BACK, FLOOR), (E, N-.25, FLOOR), (W, N-.25, FLOOR), 'a9aaa6')
    head = 14.42
    bays = [N-c for c in MASON]
    posts = [UN-.42] + [(p+q)/2 for p, q in zip(bays, bays[1:])] + [S+.75]
    # Mason side: posts and head, first bay open to the terrace.
    bx(m, UW, UW+.55, S, UN, head, TOP, WHITE)
    for i, y in enumerate(posts):
        half = .42 if i == 0 else .75 if i == 5 else .5
        bx(m, UW, UW+.55, y-half, y+half, FLOOR, head, WHITE, False)
    glazed = m.wall((UW+.3, BACK), (UW+.3, S))
    glazed.panel(glazed.length/2, FLOOR, glazed.length, head-FLOOR, PANE, 0)
    for i, (p, q) in enumerate(zip(posts[1:], posts[2:])):
        for j in range(4):
            y = p+(q-p)*(j+.5)/4
            if (i*5+j*3+i*j) % 8 < 2:
                glazed.panel(BACK-y, 11.75, .95, 1.75, warm('8d7a5d'), .03)
        if m.detail:
            for j in range(1, 4):
                glazed.box(BACK-(p+(q-p)*j/4), FLOOR, .09, .1, head-FLOOR, WHITE, .06)
            glazed.box(BACK-(p+q)/2, 11.4, abs(q-p)-1, .1, .09, WHITE, .06)
    # Geary side: three open bays.
    bx(m, UW+.55, UE, UN-.55, UN, head, TOP, WHITE)
    beams = (-4.5, 1.55)
    for x in beams:
        bx(m, x-.5, x+.5, UN-.55, UN, FLOOR, head, WHITE, False)
        bx(m, x-.55, x+.55, BACK, UN-.55, ROOF-.4, TOP-.1, WHITE)
    bx(m, UE-.75, UE, UN-.55, UN, FLOOR, head, WHITE, False)
    # Undersides seen from the street.
    m.quad((UW, UN, head), (UE, UN, head), (UE, UN-.55, head), (UW, UN-.55, head), FRAME)
    # East wall, blind above the neighbour's roof.
    bx(m, UE-.35, UE, WINGN, UN-.55, BRICK-.3, TOP, SIDE, WHITE)
    m.wall((E, WINGN), (E, UN)).panel((UN-WINGN)/2, FLOOR, UN-WINGN, .75, SIDE, 0)
    # Rear glass wall of the terrace with a few warm bays.
    rear = m.wall((UE-.35, BACK), (UW+.55, BACK))
    rear.panel(rear.length/2, FLOOR, rear.length, ROOF-FLOOR, PANE, 0)
    for s in (2.1, 7.4, 8.9, 14.6):
        rear.panel(s, FLOOR+.15, 1.25, 2.2, warm('917d5e'), .03)
    if m.detail:
        rear.box(rear.length/2, 12.4, rear.length, .16, .5, WHITE, .08)
        for i in range(11):
            rear.box(rear.length*(i+.5)/11, FLOOR, .1, .12, ROOF-FLOOR, WHITE, .06)
    # Glass guard behind the brick parapet.
    rail = clear_glass('b9d0d2')
    for a, b in (((UE-.75, UN-.1), (UW, UN-.1)), ((UW+.1, UN), (UW+.1, BACK))):
        w = m.wall(a, b)
        w.panel(w.length/2, BRICK, w.length, .95, rail, 0)
        if m.detail:
            w.box(w.length/2, BRICK+.93, w.length, .08, .07, WHITE)
    # Glazed roof in three bays with white rafters.
    for a, b in ((UW+.55, beams[0]-.55), (beams[0]+.55, beams[1]-.55), (beams[1]+.55, UE-.35)):
        m.quad((a, BACK+.5, 14.63), (b, BACK+.5, 14.63), (b, UN-.55, 14.63), (a, UN-.55, 14.63),
               clear_glass('dbe6e6'))
        k = 5 if m.detail else 2
        for i in range(1, k):
            x = a+(b-a)*i/k
            bx(m, x-.06, x+.06, BACK+.5, UN-.55, 14.5, 14.7, WHITE)
        bx(m, a, b, 13.35, 13.5, 14.48, 14.72, WHITE)
    if m.detail:                               # tables and dark lounge seats
        for i in range(6):
            x = -8.9+i*2.95
            for y in (12.2, 14.6):
                m.box(x, y, FLOOR, 1.15, 1.0, .74, 'e8e6df', bottom=False)
                for d in (-.95, .95):
                    m.box(x+d, y, FLOOR, .5, .6, .8, '45474a', bottom=False)


def roof(m):
    ring = [(UW, S), (WING, S), (WING, WINGN), (UE, WINGN), (UE, BACK), (UW, BACK)]
    m.cap(ring, ROOF, DECK)
    m.wall((WING, S), (WING, WINGN)).panel((WINGN-S)/2, BASE, WINGN-S, TOP-BASE, SIDE, 0)
    m.wall((WING, WINGN), (UE, WINGN)).panel((WING-UE)/2, BASE, WING-UE, TOP-BASE, SIDE, 0)
    # Parapet inner faces and copings.
    bx(m, UW+.55, WING, S, S+.35, ROOF, TOP, SIDE, WHITE)
    bx(m, WING-.35, WING, S+.35, WINGN, ROOF, TOP, SIDE, WHITE)
    bx(m, UE, WING-.35, WINGN-.35, WINGN, ROOF, TOP, SIDE, WHITE)
    bx(m, UW+.55, UE-.35, BACK-.5, BACK+.5, ROOF-.4, TOP-.1, WHITE)
    # Equipment yard. Boxes follow the plan and tops of the lidar returns.
    light, mid, dark = metal('b9bdbd'), metal('8f9698'), metal('6f777b')
    units = [(-6.5, -5.0, -2.5, 2.5, 16.83, light), (-4.4, -2.5, -6.9, -4.6, 17.43, mid),
             (-4.4, -2.5, -4.3, -.4, 17.73, light), (-4.4, -2.6, 0, 1.9, 16.95, mid),
             (-4.4, 1.9, 3.9, 5.4, 17.45, light), (-1.5, 3.4, 1.0, 2.9, 17.13, mid),
             (-1.0, 3.3, -1.9, -.4, 16.87, light), (.5, 1.9, -4.1, -2.3, 17.43, dark),
             (-1.4, 3.3, -5.9, -4.5, 16.8, light), (.5, 1.9, -9.0, -6.0, 17.43, mid),
             (-3.9, -2.5, -10.0, -7.2, 17.13, light), (-1.0, 1.4, -10.8, -9.1, 17.23, dark)]
    for x0, x1, y0, y1, top, paint in units:
        foot = ROOF+.32 if m.detail else ROOF
        bx(m, x0, x1, y0, y1, foot, top, paint)
        if not m.detail:
            continue
        m.quad((x0, y1, foot), (x1, y1, foot), (x1, y0, foot), (x0, y0, foot), dark)
        for x in (x0+.15, x1-.15):
            bx(m, x-.08, x+.08, y0, y1, ROOF, foot, '6a6e70', False)
        long = y1-y0 > x1-x0
        size = (y1-y0) if long else (x1-x0)
        r = min(x1-x0, y1-y0)*.36
        for i in range(max(1, int(size/1.9))):
            k = (i+.5)/max(1, int(size/1.9))
            x = (x0+x1)/2 if long else x0+(x1-x0)*k
            y = y0+(y1-y0)*k if long else (y0+y1)/2
            m.column(x, y, top, r, .08, '7d8487', 10, cap='3d4346')
        for z in (foot+.45, foot+.95):
            for w in (m.wall((x1, y1), (x0, y1)), m.wall((x0, y1), (x0, y0))):
                w.panel(w.length/2, z, w.length-.3, .16, '5e6669', .02)
    # Low ducts, hatches and vents.
    for x0, x1, y0, y1, top in ((-4.3, -3.1, -12.7, -11.3, 16.0), (-2.4, -1.6, -8.7, 3.4, 15.75),
                                (3.6, 5.8, 1.9, 2.9, 15.95), (9.0, 9.8, -13.2, -12.4, 15.9),
                                (12.0, 12.8, -13.2, -12.4, 15.85)):
        bx(m, x0, x1, y0, y1, ROOF, top, light)
    if m.detail:
        for x, y in ((-7.0, 3.8), (4.2, 3.9), (6.4, -.2), (6.1, -12.3)):
            m.column(x, y, ROOF, .22, .8, STEEL, 8)


def street_pieces(m):
    # Four-post entrance canopy, two shop canopies, blank blade signs.
    bx(m, 3.0, 6.55, N-.1, 20.4, 3.05, 3.8, BLACK, '3c3f42')
    m.quad((3.0, 20.4, 3.05), (6.55, 20.4, 3.05), (6.55, N-.1, 3.05), (3.0, N-.1, 3.05), '55585a')
    for x in (3.2, 6.35):
        for y in (17.5, 20.2) if m.detail else (20.2,):
            bx(m, x-.1, x+.1, y-.1, y+.1, BASE+.6, 3.05, BLACK, False)
    m.box(-7.3, N+.7, 4.1, 5.4, 1.4, .8, BLACK, top='45484a')
    m.box(W-.75, 12.85, 4.1, 1.5, 5.3, .8, BLACK, top='45484a')
    m.box(2.3, N+.62, 4.7, .26, .8, 3.6, BLACK)
    m.box(W-.62, -14.4, 4.7, .8, .26, 3.6, BLACK)
    m.box(W-.33, N+.33, 3.9, .95, .24, 2.8, BLACK, 3*pi/4)
    if m.detail:
        m.light(4.8, 18.8, 2.6, 3.4, 'ffc48a')
        for x in (2.25, 7.3):                  # potted conifers beside the door
            m.box(x, N+.85, -.75, .85, .85, 1.15, '65696c', bottom=False)
            m.column(x, N+.85, .4, .42, 2.35, leaf('3f6a43'), 8, upper=.04)


def build(m):
    brick_base(m)
    third_floor(m)
    roof(m)
    street_pieces(m)
