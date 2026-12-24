"""Farnsworth Street Garage, 17-31 Farnsworth Street, Fort Point.

A brick screen of open bays faces the street. Behind it, flat decks step
half a level at a time down a ramp along the service alley, where the
frame shows as concrete edges, steel posts and pipe rails.
Local axes: +Y runs northeast along the street, -X is the street front.
"""
from art import brick, glass, lit, metal

PLACE = dict(name="Farnsworth Street Garage", group="building",
             at=[-71.04817852, 42.35143398], angle=-29.828,
             view=[-2, 0, 10, 18.9, 50, 62], detail=60,
             replace=[[0, 0, 28, 58]])

W, E = -14.51, 14.51              # street and alley faces
S, N = -29.67, 29.67              # 5 cm inside the shared party walls
FLOOR = [.2 + 3.05*i for i in range(7)]
ROOF = FLOOR[6]
R0, R1 = -17.5, 14.5              # ramp, one storey between these points
RX = 5.2                          # west edge of the ramp bay
SPLIT = -1.5                      # the roof ramp dives below its raised half

BRICK = brick("b2604b")
BAND = brick("a4543f")
STONE = "c9c0ae"
DECK = "96948f"
EDGE = "bdb8a8"
DARK = "34363a"
STEEL = metal("77818d")
RAIL = metal("8b949e")
GRILLE = metal("4b535b")
STUCCO = "a9a49b"
YELLOW = "e6bd2f"
LAMP = lit("ffdca6")

CORNER = 4.7
WIDE = 1.7
SLIM = 1.05


def layout():
    """Centre and width of the piers and openings, south to north."""
    piers, bays = [(S+.5, 1.)], []
    clear = CORNER-1.-WIDE/2
    y = S+1.
    bays.append((y+clear/2, clear, -1))
    y += clear
    slot = (N-S-2*(1+clear)-5*WIDE-8*SLIM)/12
    for g in range(4):
        piers.append((y+WIDE/2, WIDE))
        y += WIDE
        for j in range(3):
            bays.append((y+slot/2, slot, g))
            y += slot
            if j < 2:
                piers.append((y+SLIM/2, SLIM))
                y += SLIM
    piers.append((y+WIDE/2, WIDE))
    y += WIDE
    bays.append((y+clear/2, clear, -1))
    piers.append((N-.5, 1.))
    return piers, bays


def deck(n, y):
    """Height of ramp n on the alley side."""
    t = min(1, max(0, (y-R0)/(R1-R0)))
    return FLOOR[n]-3.05*t


def crest(y):
    """The raised north half of the roof ramp."""
    return ROOF + 3.05*max(0, R1-y)/(R1-R0)


def slab(m, a, za, b, zb, x0, x1, t, tint, side=None, ends=False):
    """A sloping plate between two Y stations. za and zb are its top."""
    side = side or tint
    m.quad((x0, a, za), (x1, a, za), (x1, b, zb), (x0, b, zb), tint)
    m.quad((x0, b, zb-t), (x1, b, zb-t), (x1, a, za-t), (x0, a, za-t), side)
    m.quad((x1, a, za-t), (x1, b, zb-t), (x1, b, zb), (x1, a, za), side)
    m.quad((x0, b, zb-t), (x0, a, za-t), (x0, a, za), (x0, b, zb), side)
    if ends:
        m.quad((x0, a, za-t), (x1, a, za-t), (x1, a, za), (x0, a, za), side)
        m.quad((x1, b, zb-t), (x0, b, zb-t), (x0, b, zb), (x1, b, zb), side)


def street(m):
    piers, bays = layout()
    length = N-S
    x = W+.42
    for y, w in piers:
        m.box(W+.35, y, -.3, .7, w, 18.3, BRICK, top=False, bottom=False)
    # Brick aprons with a concrete sill. The first one carries the string course.
    m.box(x, 0, 2.6, .6, length, 1.5, BAND)
    m.box(W+.3, 0, 4.1, .74, length, .22, STONE)
    for n in range(2, 6):
        m.box(x, 0, FLOOR[n]-.42, .6, length, 1.22, BAND, bottom=True)
        if m.detail:
            for y, w, g in bays:
                m.box(W+.33, y, FLOOR[n]+.8, .6, w-.02, .14, STONE)
    # Parapet, slightly higher over the two stair bays.
    m.box(W+.36, 0, 17.82, .66, length, .2, STONE)
    m.box(W+.35, 0, 18.02, .7, length, 1.72, BRICK, top=False)
    m.box(W+.35, 0, 19.74, .84, length, .16, STONE)
    for end in (S+CORNER/2, N-CORNER/2):
        m.box(W+.34, end, 19.9, .76, CORNER, .28, BRICK, top=STONE)
    for i, (y, w, g) in enumerate(bays):
        if g != 0:
            # Low wall under the screened ground floor windows.
            m.box(x, y, -.3, .5, w, 1.35 if g > 0 else .5, BRICK)
        if not m.detail:
            continue
        levels = [0] if g > 0 else []
        if g < 0:
            levels = range(6)
        for n in levels:
            low = 1.05 if n == 0 else FLOOR[n]+.94
            if n == 1:
                low = 4.32
            high = 2.6 if n == 0 else FLOOR[n+1]-.42 if n < 5 else 17.82
            count = 7
            for j in range(count):
                s = y+w*((j+.5)/count-.5)
                m.box(W+.36, s, low, .05, .055, high-low, GRILLE, top=False, bottom=False)
            for z in (low+.12, high-.2):
                m.box(W+.33, y, z, .05, w, .07, GRILLE)
        if g == 0:
            # Entry and exit lanes.
            m.box(W+.3, y, 2.28, .12, w*.72, .16, metal("3f6fa0"))
            for t in (-1, 1):
                m.column(W-.3, y+t*(w/2+.12), -.1, .11, 1.25, YELLOW, 6)


def alley(m):
    step = (N-S)/8
    posts = [S+.16+i*(N-S-.32)/8 for i in range(9)]
    # Ground floor and the plates above it.
    for n in range(1, 7):
        runs = [(S, R0), (R0, R1), (R1, N)]
        for a, b in runs:
            slab(m, a, deck(n, a), b, deck(n, b), 8.6 if n < 6 else RX, E-.12, .46, DECK, EDGE)
            if n > 1 or a < 0:
                slab(m, a, deck(n, a)-.46, b, deck(n, b)-.46, E-.5, E-.24, .4, STEEL)
    # Solid wall below the bottom of the first ramp.
    x = E-.14
    zero = -.3
    m.quad((x, -4, zero), (x, R1, zero), (x, R1, FLOOR[0]), (x, -4, deck(1, -4)-.4), EDGE)
    m.box(E-.25, (S-4)/2, zero, .3, -4-S, .75, EDGE)
    m.box(E-.25, (R1+N)/2, zero, .3, N-R1, .75, EDGE)
    # Raised half of the roof ramp.
    for a, b in ((SPLIT, R1), (R1, N)):
        slab(m, a, crest(a), b, crest(b), RX, E-.12, .46, DECK, EDGE, a == SPLIT)
    m.tri((RX, R1, ROOF), (RX, SPLIT, ROOF), (RX, SPLIT, crest(SPLIT)), EDGE)
    # Cheek wall beside the descending ramp and the dark mouth below the crest.
    m.tri((RX+.02, R0, ROOF), (RX+.02, SPLIT, deck(6, SPLIT)), (RX+.02, SPLIT, ROOF), EDGE)
    m.quad((RX, SPLIT+2.5, 16.4), (E-.5, SPLIT+2.5, 16.4), (E-.5, SPLIT+2.5, 19.4),
           (RX, SPLIT+2.5, 19.4), DARK)
    y = SPLIT+2.5
    m.quad((RX+.02, SPLIT, deck(6, SPLIT)), (RX+.02, y, deck(6, y)), (RX+.02, y, crest(y)-.4),
           (RX+.02, SPLIT, crest(SPLIT)-.4), EDGE)
    for a, b in ((y, R1), (R1, N)):
        m.quad((8.6, a, deck(6, a)-.3), (8.6, b, deck(6, b)-.3), (8.6, b, crest(b)-.4),
               (8.6, a, crest(a)-.4), DARK)
    for y in posts:
        top = crest(y) if y > SPLIT else deck(6, y)
        m.box(E-.02, y, -.3, .3, .3, top+1.4, STEEL, bottom=False)
    # Four pipe rails on each deck. Three remain as one flat strip at a distance.
    decks = [(lambda y, n=n: deck(n, y), S, N, n) for n in range(1, 6)]
    decks += [(lambda y: deck(6, y), S, SPLIT, 6), (crest, SPLIT, N, 6)]
    for height, start, stop, n in decks:
        marks = [start]+[p for p in (R0, R1) if start < p < stop]+[stop]
        for a, b in zip(marks, marks[1:]):
            if m.detail:
                for z in (.3, .55, .8, 1.05):
                    m.beam((E-.05, a, height(a)+z), (E-.05, b, height(b)+z), .045, RAIL, 4)
            else:
                for z in (.35, .9):
                    m.quad((E-.05, a, height(a)+z), (E-.05, b, height(b)+z),
                           (E-.05, b, height(b)+z+.12), (E-.05, a, height(a)+z+.12), RAIL)
        if m.detail:
            for i in range(8):
                y = posts[i]+step/2
                if start < y < stop:
                    m.box(E-.05, y, height(y), .1, .1, 1.1, RAIL, bottom=False)
    if m.detail:
        # Pickets close the two storeys within reach of the alley.
        for i in range(108):
            y = S+.6+i*(N-S-1.2)/107
            z = deck(1, y)
            m.box(E-.12, y, z+.1, .04, .05, 1.95, GRILLE, top=False, bottom=False)
            if y < -9:
                m.box(E-.12, y, .45, .04, .05, z-1.35, GRILLE, top=False, bottom=False)
        for a, b in ((S, R0), (R0, R1), (R1, N)):
            m.beam((E-.1, a, deck(1, a)+2.05), (E-.1, b, deck(1, b)+2.05), .05, RAIL, 4)


def roof(m):
    # Deck, in front of and around the ramp bay.
    m.box((W+.7+RX)/2, 0, ROOF-.3, RX-W-.7, N-S, .3, DECK, bottom=False)
    # Stair and elevator tower, against the south wall.
    m.prism([(-13.4, S), (-5.2, S), (-5.2, -25.), (-8.5, -25.), (-8.5, -27.5), (-13.4, -27.5)],
            ROOF, 26.5, STUCCO, cap="c6c3bb")
    m.box(-6.85, -24.97, ROOF, 1.9, .1, 2.25, "8e5a3c")
    if m.detail:
        m.box(-6.85, -24.8, ROOF+2.4, 2.4, .5, .12, STONE)
        m.box(-11.0, -27.46, 24.6, 1.3, .1, .7, DARK)
    # Open-topped north stair.
    x0, x1, y0, y1 = -13.5, -8., 25.7, N
    for x, y, w, d in (((x0+x1)/2, y0+.12, x1-x0, .24), (x0+.12, (y0+y1)/2, .24, y1-y0),
                       (x1-.12, (y0+y1)/2, .24, y1-y0)):
        m.box(x, y, ROOF, w, d, 3.25, "bd7350", bottom=False)
    m.quad((x0, y0, ROOF+.05), (x1, y0, ROOF+.05), (x1, y1, ROOF+.05), (x0, y1, ROOF+.05), DARK)
    # Kerb along the ramp, then two lighting masts.
    m.box(RX-.15, (R0+SPLIT)/2, ROOF, .2, SPLIT-R0, .2, EDGE, bottom=False)
    slab(m, SPLIT, crest(SPLIT)+.28, R1, ROOF+.28, RX-.02, RX+.2, .28, EDGE, ends=True)
    for y in (-.85, 15.5):
        base = ROOF
        m.column(RX-.3, y, base, .16, 7.1, GRILLE, 6, .09)
        for t in (-1, 1):
            m.box(RX-.3+t*.6, y, 25.45, .75, .34, .16, GRILLE)
            m.box(RX-.3+t*.6, y, 25.4, .6, .26, .05, LAMP)
        m.light(RX-.3, y, 24.9, 9, "ffd9a0")
    if m.detail:
        m.beam((RX-.15, R0+2, ROOF+1.), (RX-.15, SPLIT, ROOF+1.), .05, RAIL, 4)
        m.beam((RX-.15, R0+2, ROOF+.6), (RX-.15, SPLIT, ROOF+.6), .05, RAIL, 4)
        for i in range(6):
            m.box(RX-.15, R0+2+i*(SPLIT-R0-2)/5, ROOF, .09, .09, 1.05, RAIL, bottom=False)
        # Painted stalls beside the street parapet and the middle aisle.
        for i in range(17):
            y = -23.4+i*2.85
            m.box(W+3.3, y, ROOF+.015, 4.9, .11, .015, "ded6b5", bottom=False)
            if -22 < y < 22:
                m.box(1.9, y, ROOF+.015, 4.8, .11, .015, "ded6b5", bottom=False)
    cars = ["d9dcde", "4c5661", "aab0b5", "7f3530", "2f353c", "5b7089", "e6e5df"]
    for i in range(16):
        for k, x in enumerate((W+3.2, 1.9)):
            y = -21.975+i*2.85
            if (i*5+k*3+i*i) % 7 > 2 or k and abs(y) > 20:
                continue
            tint = cars[(i*3+k) % 7]
            m.box(x, y, ROOF+.28, 4.4, 1.78, .62, tint)
            m.prism([(x-1.45, y-.8), (x+1.2, y-.8), (x+1.2, y+.8), (x-1.45, y+.8)],
                    ROOF+.9, ROOF+1.45, glass("3b444d"), cap=tint,
                    roof=[(x-1., y-.68), (x+.75, y-.68), (x+.75, y+.68), (x-1., y+.68)])


def inside(m):
    """Open floors stay visible for a few metres before a dark back wall."""
    m.quad((-9.6, N, -.3), (-9.6, S, -.3), (-9.6, S, ROOF-.3), (-9.6, N, ROOF-.3), DARK)
    for a, b in ((S, R0), (R0, R1), (R1, N)):
        m.quad((8.6, a, -.3), (8.6, b, -.3), (8.6, b, deck(6, b)-.3), (8.6, a, deck(6, a)-.3), DARK)
    m.box((W-9.6)/2+.3, 0, -.1, -9.6-W-.6, N-S, .15, "8c8984", bottom=False)
    m.box((E+8.6)/2-.1, 0, -.1, E-8.8, N-S, .15, "8c8984", bottom=False)
    for n in range(1, 6):
        m.box((W-9.6)/2+.3, 0, FLOOR[n]-.36, -9.6-W-.6, N-S, .36, "8c8984")
    # Shared walls against the neighbours.
    for y in (S+.1, N-.1):
        m.box(0, y, -.3, E-W-.8, .2, ROOF+.3, "8f7163", bottom=False)
    # Sparse ceiling lamps, the same ones at both levels of detail.
    piers, bays = layout()
    for n in range(6):
        for i, (y, w, g) in enumerate(bays):
            if (i*7+n*5+i*n) % 9 < 3:
                z = FLOOR[n+1]-(.44 if n < 5 else .38)
                m.box(-11.4, y, z, .22, 1.25, .07, LAMP)
        for i in range(8):
            y = S+(i+.5)*(N-S)/8
            if (i*5+n*7) % 8 < 3 and (n > 0 or y < -8):
                z = deck(n+1, y)
                m.box(12.4, y, z-.56, .22, 1.25, .07, LAMP)
    for n in (0, 2, 4):
        m.light(-11.4, -21+n*9, FLOOR[n]+2.2, 6.5, "ffd29a")
    m.light(W-.6, -20, 2.2, 7, "ffcf96")


def build(m):
    inside(m)
    street(m)
    alley(m)
    roof(m)
