"""Stacked balconies interlock with flush blue glass between blank end walls."""
from art import glass, metal, pavers, rectangle, turf, warm, window
from details import planter, shrub

PLACE = dict(name="The Azure", at=[-73.98377884, 40.69079919], angle=-2.078,
             group="tower", detail=92, view=[3, 0, 50, 17.8, 48, 52],
             anchor=[4, 0, 107.5], replace=[[0, 0, 8, 8]])

CONCRETE = "d9d6cb"
JOINT = "aaa9a2"
SLAB = "c3c4bf"
RAIL = metal("a5afb4")
MULLION = metal("8a9ca8")
DARK = metal("363f46")
RECESS = glass("31444f")
BLUE = glass("376b91")
SKY = glass("427f9f")
VENT = glass("1f4260")
ROOMS = [warm("6d6a63"), warm("5d6468"), window("5b7480")]

PODIUM, FIRST, PITCH, ROOF = 9.9, 15.2, 3.13, 94.6
LEVELS = [PODIUM] + [FIRST+PITCH*i for i in range(25)] + [ROOF]
SOUTH, NORTH = -15.66, 15.66
WEST, EAST = -5.5, 12.9            # slab edges
BACK, FRONT = -3.9, 11.35          # recessed window lines

# (start, end, first floor, last floor) along each face, left to right.
FLUSH_EAST = [(6.3, 11.1, 0, 26), (11.1, 13.9, 9, 26), (3.1, 6.3, 19, 26),
              (17.4, 21.6, 17, 26), (21.6, 26.9, 10, 26)]
FLUSH_WEST = [(12.2, 21.9, 0, 26), (8.8, 12.2, 8, 26), (5.4, 8.8, 19, 26)]


def flush(blocks, s, row):
    return any(a < s < b and low <= row < high for a, b, low, high in blocks)


def apartments(m, wall, depth, blocks, face):
    """One long facade. The wall follows the slab edge; windows sit behind."""
    span = wall.length
    n = 20
    step = span/n
    for a, b, low, high in blocks:
        z, top = LEVELS[low], LEVELS[high]
        wall.box((a+b)/2, z, b-a, depth, top-z, BLUE if low else SKY, -depth/2+.07)
        if m.detail:
            count = round((b-a)/1.6)
            for j in range(count+1):
                s = min(b-.05, max(a+.05, a+(b-a)*j/count))
                wall.panel(s, z, .1, top-z, MULLION, .13)
            for row in range(low, high):
                rise = LEVELS[row+1]-LEVELS[row]
                wall.panel((a+b)/2, LEVELS[row], b-a, .3, MULLION, .11)
                for j in range(count):
                    if (j+row) % 2 == 0:
                        wall.panel(a+(b-a)*(j+.5)/count, LEVELS[row]+1.15,
                                   .72, rise-1.55, VENT, .1)
    for row in range(26):
        z, rise = LEVELS[row]+.12, LEVELS[row+1]-LEVELS[row]-.36
        # Occupied rooms stay in the same bays at both scales.
        for j in range(n):
            seed = (row*733+j*191+face*59+row*j*17+j*j*13)**2 % 101
            if seed >= 13:
                continue
            s = (j+.5)*step
            edges = [e for a, b, low, high in blocks if low <= row < high for e in (a, b)]
            if any(abs(s-e) < step/2 for e in edges):
                continue
            out = .12 if flush(blocks, s, row) else -depth+.07
            wall.panel(s, z+.35, step-.3, rise-.6, ROOMS[seed % 3], out)
        if not m.detail:
            continue
        for j in range(n+1):
            s = min(span-.4, max(.4, j*step))
            if not flush(blocks, s, row):
                wall.panel(s, z, .12, rise, MULLION, -depth+.1)
        if not row:
            continue
        # Balcony guards fill the open runs between the glass bays.
        cuts = sorted((a, b) for a, b, low, high in blocks if low <= row < high)
        start = 0
        for a, b in cuts+[(span, span)]:
            if a-start > .3:
                width, mid = a-start, (a+start)/2
                wall.box(mid, z+1.0, width, .07, .08, RAIL, -.1)
                wall.panel(mid, z+.12, width, .05, RAIL, -.09)
                posts = max(1, round(width/.95))
                for j in range(posts+1):
                    s = start+.05+(width-.1)*j/posts
                    wall.panel(s, z, .055, 1.0, RAIL, -.09)
            start = max(start, b)


def tower(m):
    core = rectangle((BACK+FRONT)/2, 0, FRONT-BACK, NORTH-SOUTH-.6)
    m.prism(core, PODIUM, ROOF, RECESS, cap=False)
    middle, width = (WEST+EAST)/2, EAST-WEST
    for z in LEVELS[1:-1]:
        m.box(middle, 0, z-.12, width, NORTH-SOUTH, .24, SLAB)
    m.box(middle, 0, ROOF-.3, width, NORTH-SOUTH, .5, SLAB, top="c4c3bb")
    # Blank concrete end walls, jointed at each storey.
    for sign in (-1, 1):
        y = sign*(NORTH-.12)
        m.box((BACK+FRONT)/2, y, PODIUM, FRONT-BACK+.8, .5, ROOF+1.1-PODIUM, CONCRETE)
        a, b = (BACK-.4, sign*(NORTH+.13)), (FRONT+.4, sign*(NORTH+.13))
        wall = m.wall(a, b) if sign < 0 else m.wall(b, a)
        if m.detail:
            for z in LEVELS[1:]:
                wall.panel(wall.length/2, z-.05, wall.length, .1, JOINT, .03)
            for s in (5.2, 10.7):
                wall.panel(s, PODIUM, .07, ROOF-PODIUM, JOINT, .03)
    apartments(m, m.wall((EAST, SOUTH), (EAST, NORTH)), EAST-FRONT, FLUSH_EAST, 0)
    apartments(m, m.wall((WEST, NORTH), (WEST, SOUTH)), BACK-WEST, FLUSH_WEST, 1)


def roof(m):
    z = ROOF+.2
    for x in (WEST+.1, EAST-.1):
        m.box(x, 0, z, .14, 31, 1.15, SKY if x > 0 else RAIL, bottom=False)
    # Lift and plant bulkhead with an open steel frame above its deck.
    m.box(3.85, .8, z, 8.7, 7.6, 7.1, CONCRETE, top="979d9e", bottom=False)
    deck = z+7.1
    m.box(5.1, 2.1, deck, 3.3, 2.6, 2.1, metal("c1c8c9"), bottom=False)
    m.box(1.8, -.7, deck, 2.7, 2.9, 1.6, metal("9ca7aa"), bottom=False)
    for y in (-2.9, 4.5):
        m.box(3.85, y, 105.2, 8.7, .24, .3, RAIL)
    for x in (-.4, 8.1):
        m.box(x, .8, 105.2, .24, 7.6, .3, RAIL)
        for y in (-2.9, 4.5):
            m.box(x, y, deck, .24, .24, 105.2-deck, RAIL, bottom=False)
    # North timber terrace, south lounge and the angled planting on the street side.
    m.box(4, 10.3, z, 8, 9.2, .12, "86695a", bottom=False)
    m.box(5.9, -11.4, z, 4.6, 3.7, 2.1, "806b5c", -.55, bottom=False)
    m.prism([(11.3, -14.6), (12.5, -14.6), (12.1, 14.6), (9.9, 14.6)],
            z, z+.55, "77736b", turf("66865a"))
    if m.detail:
        for x in (1.8, 3.85, 5.9):
            m.box(x, .8, 105.24, .16, 7.4, .2, RAIL)
        m.column(5.1, 2.1, deck+2.1, .95, .25, DARK, 12)
        for x in (.2, 7.8):
            for y in (6.2, 14.4):
                m.box(x, y, z+.12, .18, .18, 2.8, DARK, bottom=False)
        for x in (.2, 7.8):
            m.box(x, 10.3, z+2.92, .18, 8.4, .2, DARK)
        for i in range(8):
            m.box(4, 6.3+i*1.15, z+3.12, 8, .12, .14, DARK)
        for i in range(6):
            m.box(.6, -5.4-i*1.25, z, 1.9, .65, .4, "e6e2d6", bottom=False)
        for i in range(9):
            shrub(m, 11.8-i*.1, -13+i*3.2, z+.5, .55, ("5d7f4d", "728d58")[i % 2], 6)


def podium(m):
    m.box(2.6, 0, -3, 30, 31.32, PODIUM+3, metal("5d6467"), top=pavers("b9b7ad"), bottom=False)
    # The gravelled rear wing is one storey lower.
    m.box(-15, 0, -3, 5.2, 31.32, 9.1, "a8a59b", top="b8a98d", bottom=False)
    for x, w, z in ((2.6, 30, PODIUM), (-15, 5.2, 6.1)):
        for y in (-15.48, 15.48):
            m.box(x, y, z, w, .3, .9, CONCRETE, bottom=False)
    m.box(-17.43, 0, 6.1, .3, 30.6, .9, CONCRETE, bottom=False)
    m.box(17.4, 0, PODIUM, .28, 30.6, 1.05, DARK, bottom=False)

    street = m.wall((17.6, SOUTH), (17.6, NORTH))
    pane = glass("35525c")
    bays = [(.45, 3.35), (3.35, 6.25), (6.25, 9.15), (13.95, 17.25), (17.25, 20.55),
            (20.55, 23.85), (23.85, 27.3), (27.3, 30.87)]
    for i, (a, b) in enumerate(bays):
        s, w = (a+b)/2, b-a-.24
        street.panel(s, .35, w, 4.1, warm("6b675d") if i in (1, 4, 6) else pane, .06)
        street.panel(s, 5.05, w, 4.2, warm("6f6a5e") if i in (2, 5) else pane, .06)
        if m.detail:
            for z, h in ((.35, 4.1), (5.05, 4.2)):
                street.panel(s, z, .09, h, DARK, .1)
                street.panel(s, z+h*.7, w, .09, DARK, .11)
        street.box(b, 0, .24, .32, PODIUM, DARK, .1)
    street.box(15.66, 4.5, 31.3, .3, .5, DARK, .1)
    street.box(15.66, 9.35, 31.3, .34, .6, DARK, .1)
    # Board-marked entrance portal and its projecting concrete canopy.
    street.box(11.55, 0, 4.8, .5, PODIUM, CONCRETE, .2)
    street.panel(11.55, .1, 2.6, 3.3, warm("8a7558"), .5)
    street.box(11.55, 4.15, 5.6, 2.5, .75, CONCRETE, 1.6)
    m.light(*street.xy(11.55, 1.6), 3.8, 4.5, "ffc98c")
    if m.detail:
        for j in range(15):
            street.panel(9.35+j*.315, 4.95, .07, 4.8, JOINT, .47)
        for j in range(12):
            street.box(9.1+j*.445, 4.05, .12, 2.4, .1, JOINT, 1.6)
        street.panel(11.55, .1, .09, 3.3, DARK, .54)

    # Street-side planting, then the rear terrace between two plant yards.
    m.box(16.5, 0, PODIUM, 1.5, 29.6, .5, "77736b", top=turf("5f8052"), bottom=False)
    m.box(-9, .5, PODIUM, 6.2, 11, .1, "a99a8a", bottom=False)
    for y in (-11.1, 11.4):
        m.box(-9, y, PODIUM, 5.6, 6, 1.5, metal("9ca4a4"), bottom=False)
    if m.detail:
        for i in range(10):
            shrub(m, 16.5, -13.5+i*3, PODIUM+.45, .8, ("587c49", "6f8d55", "7c9661")[i % 3], 6)
        for y in (-11.1, 11.4):
            for x in (-10.6, -9, -7.4):
                m.box(x, y, PODIUM+1.5, .9, 4.8, .5, metal("c3c9c8"), bottom=False)
        for x, y in ((-10.6, 3.8), (-7.6, -3)):
            planter(m, x, y, PODIUM+.1, .85)


def build(m):
    podium(m)
    tower(m)
    roof(m)
