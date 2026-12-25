"""211 Walter Seaholm, the low retail and office building · Austin, Texas."""
from math import hypot
from art import ashlar, brick, edges, glass, metal, pavers, rectangle, window

PLACE = {'name': '211 Walter Seaholm',
 'at': [-97.7527166, 30.2675226],
 'angle': -18,
 'group': 'building',
 'order': 118,
 'view': [-4, 2, 4, 18.75, 56, 118],
 'detail': 60,
 'replace': [[-1, 0, 3, 3]],
 'anchor': [0, 0, 14]}

# Counterclockwise from the southwest corner. x is east along Third Street.
RING = [(-10, -49), (8.4, -49), (8.5, -45.7), (13.28, -45.7), (13.28, -11.46),
        (14.46, -11.46), (17.43, -.75), (27.93, -.7), (27.96, 9.21), (31.52, 9.21),
        (31.64, 29.5), (8.47, 31.4), (8.38, 30.2), (-17.35, 32.3), (-17.25, 33.5),
        (-28.66, 34.4), (-28.72, 25.45), (-27.85, 25.45), (-27.3, 8.72),
        (-21.97, 8.71), (-21.92, -9.64), (-14.98, -34.37), (-9.93, -34.03)]
FLOOR, DECK, ROOF, SCREEN = 5.6, 10.55, 11.0, 12.77

WHITE = "e2dccf"
COPING = "eee9de"
ROOFING = "cfcfca"
STONE = ashlar("bfac8b")
RIBBED = metal("5b5f62")
RIB = metal("777c7f")
FRAME = metal("3c4347")
BRICK = brick("98583f")
TEAL = glass("41717a")
DARK = glass("2b4148")
ROOMS = [window("55675f"), window("675a45")]


def pane(seed, share=4):
    """A few occupied rooms, identical at both scales."""
    k = (seed*seed*7+seed*13+5) % 23
    return ROOMS[k % 2] if k < share else (TEAL if seed % 3 else DARK)


def inset(ring, d):
    out = []
    for i, (x, y) in enumerate(ring):
        (a, b), (p, q) = ring[i-1], ring[(i+1) % len(ring)]
        l, r = hypot(x-a, y-b), hypot(p-x, q-y)
        ux, uy, vx, vy = (x-a)/l, (y-b)/l, (p-x)/r, (q-y)/r
        k = d/(1+ux*vx+uy*vy)
        out.append((x-(uy+vy)*k, y+(ux+vx)*k))
    return out


def shell(m, ring, z, deck, top):
    """Wall, coping and a roof set below the parapet."""
    inner = inset(ring, .35)
    m.sides(ring, z, ring, top, WHITE)
    for (a, b), (c, d) in zip(edges(ring), edges(inner)):
        m.quad((*a, top), (*b, top), (*d, top), (*c, top), COPING)
        m.quad((*d, deck), (*c, deck), (*c, top), (*d, top), WHITE)
    m.cap(inner, deck, ROOFING)


def glazing(m, w, a, b, z, h, n, seed, share=4, split=.62, out=.1):
    """Framed panes in one opening, with a transom close up."""
    step = (b-a)/n
    if m.detail:
        w.panel((a+b)/2, z-.1, b-a+.2, h+.2, FRAME, out-.04)
    gap = .1 if m.detail else 0
    for i in range(n):
        s = a+step*(i+.5)
        w.panel(s, z, step-gap, h, pane(seed+i, share), out)
        if m.detail and split:
            w.panel(s, z+h*split, step, .09, FRAME, out+.04)


def ribs(m, w, a, b, z, top, out=.12):
    """Dark standing-seam cladding on the feature bays."""
    w.panel((a+b)/2, z, b-a, top-z, RIBBED, .05)
    if m.detail:
        n = max(1, round((b-a)/.62))
        for i in range(n+1):
            w.panel(a+.04+(b-a-.08)*i/n, z, .07, top-z, RIB, .075)


def slits(m, w, groups, seed, z=6.75, h=2.5, width=.95):
    """Tall narrow openings in irregular runs along the white upper wall."""
    k = seed
    for start, count, pitch in groups:
        for i in range(count):
            s = start+i*pitch
            if m.detail:
                w.panel(s, z-.09, width+.18, h+.18, FRAME, .05)
            w.panel(s, z, width, h, pane(k, 5), .09)
            k += 1


def joints(m, w, z, top, pitch=3.1):
    if m.detail:
        n = max(1, round(w.length/pitch))
        for i in range(1, n):
            w.panel(w.length*i/n, z, .045, top-z, "cbc4b5", .03)


def shops(m, w, a, b, bays, seed, z=.35, top=4.75, pier=BRICK):
    """Storefront glass between solid piers."""
    step = (b-a)/bays
    for i in range(bays):
        s = a+step*i
        glazing(m, w, s+.55, s+step-.55, z, top-z, 4, seed+5*i, 7, .7)
        w.panel(s, z-.35, 1.0, top-z+.35, pier, .13)
    w.panel(b, z-.35, 1.0, top-z+.35, pier, .13)


def canopy(m, w, a, b, z, depth, posts=0):
    w.box((a+b)/2, z, b-a, depth, .2, FRAME, depth/2+.02, top="9da3a3")
    for i in range(posts):
        x, y = w.xy(a+(b-a)*(i+.5)/posts, depth-.35)
        m.column(x, y, -.6, .11, z+.6, FRAME, 6, cap=False)


def plant(m, ring, units):
    """Open-topped louvred enclosure with condensers standing inside."""
    inner = inset(ring, .16)
    tint = metal("a7aba8")
    m.sides(ring, DECK, ring, SCREEN, tint)
    for (a, b), (c, d) in zip(edges(ring), edges(inner)):
        m.quad((*a, SCREEN), (*b, SCREEN), (*d, SCREEN), (*c, SCREEN), "c8cac5")
        m.quad((*d, DECK), (*c, DECK), (*c, SCREEN), (*d, SCREEN), "8b908f")
    m.cap(inner, DECK+.04, "b1b2ac")
    if m.detail:
        for w in m.walls(ring):
            for j in range(1, 5):
                w.panel(w.length/2, DECK+.43*j, w.length, .1, "7f8584", .04)
    for x, y, wide, deep, fans in units:
        m.box(x, y, DECK+.05, wide, deep, 1.5, metal("d0d3cf"), bottom=False)
        if m.detail:
            for i in range(fans):
                for u in (-.24, .24):
                    v = deep*((i+.5)/fans-.5)
                    m.column(x+u*wide, y+v, DECK+1.55, min(.5, wide*.2), .16, "4c5558", 10)


def build(m):
    # The street falls toward the lake, exposing the garage level on the west.
    m.prism(RING, -7, .3, STONE, cap=False)
    shell(m, RING, .3, DECK, ROOF)
    w = m.walls(RING)
    # A slightly lower corner beside the residential tower.
    corner = [(27.96, 4.61), (31.49, 4.61), (31.52, 9.21), (27.96, 9.21)]
    m.prism(corner, -7, 9.2, WHITE, ROOFING)
    c = m.walls(corner)
    glazing(m, c[0], .45, 3.1, .35, 4.3, 2, 71, 6)
    glazing(m, c[1], .5, 4.1, .35, 4.3, 3, 74, 6)
    glazing(m, c[1], .5, 4.1, 6.4, 2.2, 3, 78)

    # Southwest feature bay facing the plant and the street.
    ribs(m, w[0], 0, 9.4, FLOOR-.4, 10.1)
    glazing(m, w[0], .8, 8.6, 6.7, 2.35, 6, 11)
    glazing(m, w[0], .4, 9.0, .5, 4.4, 6, 18, 6)
    glazing(m, w[0], 10, 14.2, .5, 9.1, 3, 25, 3, .55)
    glazing(m, w[0], 15, 17.9, .5, 4.2, 2, 29, 6)
    slits(m, w[0], [(15.4, 2, 1.7)], 31)
    ribs(m, w[22], 0, w[22].length, FLOOR-.4, 10.1)
    glazing(m, w[22], 5.2, 14.3, 6.7, 2.35, 7, 33)
    glazing(m, w[22], 5.2, 14.6, .5, 4.4, 7, 41, 5)
    glazing(m, w[21], .5, 4.6, .8, 8.8, 3, 48, 3, .55)

    # Lawn frontage, a white frame around dark metal and wide office windows.
    f = w[3]
    ribs(m, f, .9, f.length-.8, FLOOR-.35, 9.75)
    for i, (a, b, n) in enumerate([(2, 6.6, 4), (8.4, 15.2, 6), (17.2, 24, 6), (25.8, 32.2, 5)]):
        glazing(m, f, a, b, 6.65, 2.35, n, 53+8*i, 6)
    shops(m, f, .8, f.length-.8, 5, 82)
    canopy(m, f, 1.4, f.length-1.2, 4.85, 1.75)
    glazing(m, w[2], .5, 4.2, .5, 4.2, 3, 104, 6)
    # Grocery entrance at the inside corner of the lawn.
    glazing(m, w[5], .6, 10.5, .35, 4.35, 7, 107, 8)
    glazing(m, w[5], .6, 10.5, 6.5, 2.6, 7, 116)
    ribs(m, w[6], .4, 10.1, FLOOR-.35, 9.75)
    glazing(m, w[6], 1.3, 9.2, 6.65, 2.35, 6, 125, 6)
    glazing(m, w[6], .6, 9.9, .35, 4.35, 6, 132, 9)
    canopy(m, w[6], .2, 10.2, 4.85, 3.2, 3)
    glazing(m, w[7], .5, 4.8, .35, 4.3, 3, 139, 5)

    # East frontage on the paved passage.
    f = w[9]
    shops(m, f, .8, f.length-.8, 4, 143, pier=STONE)
    canopy(m, f, 1.2, f.length-1.2, 4.85, 1.4)
    glazing(m, f, 11.6, 19.2, 6.4, 3.1, 6, 166, 5)
    slits(m, f, [(2.4, 5, 1.75)], 173)
    joints(m, f, 5.5, 10.9)

    # Third Street. The central wall sits behind a long sidewalk canopy.
    f = w[10]
    glazing(m, f, .9, 8.4, 6.2, 3.4, 5, 181, 5)
    slits(m, f, [(11, 6, 1.95)], 187)
    shops(m, f, .8, f.length-.8, 4, 194, pier=STONE)
    joints(m, f, 5.5, 10.9)
    f = w[12]
    slits(m, f, [(2, 4, 1.8), (10.2, 4, 1.8), (18.4, 4, 1.8)], 217)
    shops(m, f, .8, f.length-.8, 5, 230, pier=STONE)
    canopy(m, f, .1, f.length-.1, 4.95, 3.0)
    joints(m, f, 5.5, 10.9)
    # Glazed northwest corner under a deep white fascia.
    for f, a, b in ((w[14], .5, w[14].length), (w[15], 0, w[15].length-.1)):
        ribs(m, f, a, b, FLOOR-.5, 9.85)
    glazing(m, w[14], 1.6, w[14].length-.15, 6.75, 2.35, 7, 257, 5)
    glazing(m, w[15], .15, 7.6, 6.75, 2.35, 5, 265, 5)
    glazing(m, w[14], .8, w[14].length-.15, .35, 4.6, 7, 271, 5, .5)
    glazing(m, w[15], .15, 5.9, .35, 4.6, 4, 279, 5, .5)

    # Walter Seaholm Drive. White office floor over a tan base.
    f = w[17]
    slits(m, f, [(1.9, 7, 2.12)], 284)
    f.panel(f.length/2+1, -1.5, f.length-3, 6.2, "4c4a45", .08)
    for i in range(5):
        f.box(2.5+3.45*i, -7, .55, .5, 12.2, STONE, .2)
    joints(m, f, 5.5, 10.9)
    glazing(m, w[18], .4, 5, 6.2, 3.4, 4, 293, 4)
    slits(m, w[19], [(1.5, 5, 1.42), (10.4, 5, 1.42)], 298)
    slits(m, w[20], [(1.6, 4, 1.5), (9.1, 4, 1.5), (16.8, 5, 1.5)], 310)
    for f in (w[19], w[20]):
        joints(m, f, .4, 10.9)
        f.panel(f.length/2, 5.12, f.length, .12, "bdb5a5", .055)
        f.panel(f.length/2, .28, f.length, 1.5, STONE, .055)
    for f, s, wide in ((w[19], 13, 5.4), (w[20], 12, 6.2), (w[20], 20, 5.4)):
        f.panel(s, -7, wide, 8.2, "3e4040", .09)
        if m.detail:
            f.panel(s, 1.2, wide+.5, .22, COPING, .12)

    # Roof plant, walkway pads, access hatch and small exhausts.
    plant(m, [(8.5, 12.5), (15.5, 12.5), (15.5, 18.8), (25.5, 18.8),
              (25.5, 26), (8.5, 26)],
          [(11.2, 22.8, 2.2, 4.4, 3), (14.8, 22.8, 2.2, 4.4, 3), (18.6, 22.4, 2.2, 4.4, 3),
           (22.7, 22.4, 2.2, 4.4, 3), (12, 16, 4.6, 4.2, 2)])
    plant(m, rectangle(3.6, -34, 8, 9), [(3.6, -34, 3.8, 5, 3)])
    if m.detail:
        path = [(12, 12.3), (-3, 0), (2.8, -29.3)]
        for a, b in zip(path, path[1:]):
            r = m.wall(a, b)
            m.box(*r.xy(r.length/2), DECK, r.length, .75, .05, pavers("b6b4ac"),
                  r.angle, bottom=False)
        m.box(-3, 0, DECK, 1.5, 1.5, .5, "b9aa9b", bottom=False)
        for x, y in ((-9, 17), (-1, 14), (-6, 8), (-7, -5), (-9, -10), (-5, -18), (6, -14)):
            m.box(x, y, DECK, .8, .8, .7, metal("9a9e9c"), bottom=False)
        for q in (.2, .5, .8):
            m.light(*w[3].xy(w[3].length*q, 1.2), 4.7, 5, "ffbd76")
            m.light(*w[12].xy(w[12].length*q, 1.8), 4.8, 5, "ffbd76")
        m.light(*w[6].xy(5, 1.8), 4.7, 6, "ffbd76")
