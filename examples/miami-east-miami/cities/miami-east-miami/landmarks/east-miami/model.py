"""EAST Miami, a hotel tower at 788 Brickell Plaza.

+X runs east along the long axis and the street is on the negative Y side.
Heights are metres above the surveyed street, 1.90 m NAVD88.
"""
from math import cos, pi, sin
from art import ashlar, glass, metal, pavers, turf, warm


PLACE = dict(name="EAST Miami", at=[-80.19276131, 25.76665481], angle=2.2,
             group="building", view=[0, 0, 82, 17.95, 60, 155], detail=70,
             replace=[[-32.95, -9.1, 32.95, 9.1]],
             lot=dict(ground=[-34, -10.1, 34, 10.1], surface="plaza"))

W, E, HALF = -32.95, 32.95, 9.1     # glass planes
REACH = 10.4                        # balcony edge
STEP = 4.5                          # the roof breaks down to the garden here
DECK, SOFFIT, FIRST, FLOOR = 24.2, 39.0, 40.2, 3.25
GARDEN, CREST = 142.1, 166.6
UPPER = [129.0, 133.6, 138.1, 142.7, 147.3, 151.9, 156.5, 161.1]

SKIN = glass("4e7f8b")
CROWN = glass("5f97a3")
PANE = glass("35606c")
LIT = warm("55808a")
SPANDREL = metal("a9b8ba")
SLAB = "d9dbd7"
RAIL = glass("83a0a5")
CONCRETE = "bdbab2"
WHITE = "eceeeb"
DARK = "34393c"
ZINC = [metal(c) for c in ("8b9193", "9aa0a1", "7c8386")]
TIMBER = "a8713f"

# Balcony bays read off the point cloud, as start and end along each face.
SOUTH = [(-26.7+4.6*k, -23.5+4.6*k) for k in range(12)]
SOUTH_LOW = [(-22.3, -17), (-12.7, -7.9), (-3.6, -1), (1, 5.9), (14.9, 19.7)]
NORTH = [(23.4, 26.7), (14.3, 17.4), (9.6, 13), (4.7, 8.4), (-27, -23.6)]
NORTH_LOW = [(9.6, 15.3)]


def occupied(floor, bay, face, share):
    """Scattered rooms, identical at both detail levels."""
    n = (floor*73856093) ^ (bay*19349663) ^ (face*83492791)
    n = ((n ^ (n >> 13))*1274126177) & 0xffffffff
    return ((n ^ (n >> 16)) % 1000) < share*1000


def top(x):
    """Parapet height. The west half climbs in one straight line."""
    return 152.6+(CREST-152.6)*(STEP-x)/(STEP-W) if x < STEP else GARDEN


def block(m, x0, y0, z0, x1, y1, z1, tint, **k):
    m.box((x0+x1)/2, (y0+y1)/2, z0, x1-x0, y1-y0, z1-z0, tint, **k)


def flank(m, side, x0, x1, z0, z1, tint, out=0, z2=None):
    """Upright sheet on the south or north face. z2 is the top at x1."""
    y, z2 = side*(HALF+out), z1 if z2 is None else z2
    ring = [(x0, y, z0), (x1, y, z0), (x1, y, z2), (x0, y, z1)]
    m.quad(*(ring if side < 0 else ring[::-1]), tint)


def end(m, side, y0, y1, z0, z1, tint, out=0, x=None):
    x = side*(E+out) if x is None else x
    ring = [(x, y0, z0), (x, y1, z0), (x, y1, z1), (x, y0, z1)]
    m.quad(*(ring if side > 0 else ring[::-1]), tint)


def tower(m):
    for side in (-1, 1):
        flank(m, side, W, STEP, DECK, GARDEN, SKIN)
        flank(m, side, STEP, E, SOFFIT, GARDEN, SKIN)
        flank(m, side, W, STEP, GARDEN, CREST, CROWN, z2=152.6)
    end(m, -1, -HALF, HALF, DECK, GARDEN, SKIN)
    end(m, -1, -HALF, HALF, GARDEN, CREST, CROWN)
    end(m, 1, -HALF, HALF, SOFFIT, GARDEN, SKIN)
    end(m, 1, -HALF, HALF, GARDEN, 152.6, CROWN, x=STEP)
    # Metal bands close the plant floors on the west end.
    end(m, -1, -HALF+.2, HALF-.2, 147.5, 156.4, metal("b9c0bf"), .1)
    # The elevator core shows as a dark blank wall on the north side.
    flank(m, 1, -21.5, STEP-.2, FIRST, 133.4, DARK, .12)
    for i in range(27):
        z = FIRST+i*FLOOR+.75
        for x, skip in ((-14, 5), (1, 3)):
            on = occupied(i+1, skip, 9, .72)
            if on or m.detail:
                flank(m, 1, x-.55, x+.55, z, z+1.5, LIT if on else PANE, .2)
    if m.detail:
        for z in [FIRST+i*FLOOR for i in range(27)]+UPPER[:3]:
            for side in (-1, 1):
                if side < 0:
                    flank(m, side, W, E, z-.3, z, SPANDREL, .05)
                else:
                    flank(m, side, W, -21.5, z-.3, z, SPANDREL, .05)
                    flank(m, side, STEP, E, z-.3, z, SPANDREL, .05)
    for z in [FIRST+i*FLOOR for i in range(27)]+UPPER[:3]:
        for side in (-1, 1):
            end(m, side, -HALF, HALF, z-.3, z, SPANDREL, .05)
    for z in (30, 33.4, 36.8):
        end(m, -1, -HALF, HALF, z-.3, z, SPANDREL, .05)
        for side in (-1, 1):
            flank(m, side, W, STEP, z-.3, z, SPANDREL, .05)
    for z in UPPER[3:]:
        reach = min(STEP, STEP-(z-152.6)*(STEP-W)/(CREST-152.6))
        for side in (-1, 1):
            flank(m, side, W, reach, z-.35, z, SPANDREL, .06)
        if not 147.4 < z < 156.4:
            end(m, -1, -HALF, HALF, z-.35, z, SPANDREL, .06)
    if m.detail:
        for x in [W+.05+4.68*k for k in range(1, 8)]:
            for side in (-1, 1):
                flank(m, side, x-.07, x+.07, 133.7, top(x)-.7, SPANDREL, .08)


def balcony(m, x0, y0, x1, y1, z, faces):
    """An open slab with a glass guard on its outer edges."""
    if m.detail:
        block(m, x0, y0, z-.24, x1, y1, z+.04, SLAB)
    else:
        m.quad((x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z), SLAB)
    low, high = (z+.1, z+1.12) if m.detail else (z-.24, z+.5)
    tint = RAIL if m.detail else SLAB
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    for i, a in enumerate(ring):
        if "senw"[i] in faces:
            b = ring[(i+1) % 4]
            m.quad((*a, low), (*b, low), (*b, high), (*a, high), tint)


def balconies(m):
    near = "sew" if m.detail else "s"
    far = "new" if m.detail else "n"
    for i in range(29):
        z = FIRST+i*FLOOR if i < 27 else UPPER[i-27]
        south = SOUTH if i > 11 else SOUTH_LOW
        north = NORTH if i > 11 else NORTH_LOW
        if i == 28:
            south, north = [SOUTH[k] for k in (1, 4, 7, 10)], NORTH[:2]
        for side, bays, faces in ((-1, south, near), (1, north, far)):
            for k, (a, b) in enumerate(bays):
                y0, y1 = sorted((side*HALF, side*REACH))
                balcony(m, a, y0, b, y1, z, faces)
                if occupied(i+1, k+1, side+2, .15):
                    flank(m, side, a+.3, b-.3, z+.12, z+2.75, LIT, .07)
        if i > 27:
            continue
        # Corner decks wrap both ways.
        corners = [(-1, 1, 29.3, 34.5, -4)]
        if i:
            corners.append((1, 1, 28.1, 34.5, 7.2))
        if i < 27:
            corners += [(-1, -1, -28.1, -34.6, -4.7), (1, -1, -30.7, -34.6, 3)]
        for k, (side, tip, inner, outer, turn) in enumerate(corners):
            x0, x1 = sorted((inner, outer))
            y0, y1 = sorted((side*HALF, side*REACH))
            balcony(m, x0, y0, x1, y1, z, ("s" if side < 0 else "n")+("e" if tip > 0 else "w"))
            x0, x1 = sorted((tip*E, outer))
            y0, y1 = sorted((side*HALF, turn))
            balcony(m, x0, y0, x1, y1, z, "e" if tip > 0 else "w")
            if occupied(i+1, k+1, 5, .15):
                end(m, tip, y0+.2, y1-.2, z+.12, z+2.75, LIT, .07)
            if occupied(i+1, k+1, 7, .13):
                a, b = sorted((inner, tip*(E-.3)))
                flank(m, side, a, b, z+.12, z+2.75, LIT, .07)


def coping(m, y0, y1):
    """White rim that follows the slope of the crown."""
    x0, x1, a, b, t = W-.35, STEP+.3, CREST+.1, 152.6, .9
    lo, hi = [(x0, a-t), (x1, b-t)], [(x0, a), (x1, b)]
    for y, flip in ((y0, False), (y1, True)):
        ring = [(lo[0][0], y, lo[0][1]), (lo[1][0], y, lo[1][1]),
                (hi[1][0], y, hi[1][1]), (hi[0][0], y, hi[0][1])]
        m.quad(*(ring[::-1] if flip else ring), WHITE)
    m.quad((x0, y0, a), (x1, y0, b), (x1, y1, b), (x0, y1, a), WHITE)


def fan(m, x, y, z, h):
    m.box(x, y, z, 5.4, 6.2, h-.9, metal("8d9392"), bottom=False)
    m.column(x, y, z+h-.9, 2.35, .9, metal("a7adab"), 12 if m.detail else 8, cap=DARK)
    if m.detail:
        for k in range(3):
            a = k*pi/3
            m.box(x, y, z+h+.03, 4.2, .34, .06, metal("c2c6c3"), a, bottom=False)


def roof(m):
    x0, x1, y = -31.3, -24, 7.9
    drop = .8
    for side in (-1, 1):
        coping(m, *sorted((side*y, side*(HALF+.35))))
    # West ledge, cooling tower well, then one white plane falling east.
    block(m, W-.35, -y, CREST-1.1, x0, y, CREST+.1, WHITE)
    m.quad((x0, -y, 153), (x1, -y, 153), (x1, y, 153), (x0, y, 153), "8e9391")
    a, b, c = top(x0)-drop, top(x1)-drop, top(STEP)-drop
    m.quad((x1, -y, 153), (x0, -y, 153), (x0, -y, a), (x1, -y, b), "b7bbb8")
    m.quad((x0, y, 153), (x1, y, 153), (x1, y, b), (x0, y, a), "b7bbb8")
    m.quad((x1, y, 153), (x1, -y, 153), (x1, -y, b), (x1, y, b), "b7bbb8")
    m.quad((x0, -y, 153), (x0, y, 153), (x0, y, a), (x0, -y, a), "b7bbb8")
    m.quad((x1, -y, b), (STEP, -y, c), (STEP, y, c), (x1, y, b), WHITE)
    for side in (-1, 1):
        fan(m, -27.65, side*4, 153, 7.6)
    if m.detail:
        for x, v, w, d, h in ((-14.5, 6.6, 1.6, 1.5, .8), (-8, 4, .9, 1.4, .8), (-1.5, 4.6, 5.2, .5, .5),
                              (1.5, 6.4, 1.3, 1.2, .9), (.8, -5.6, 1.4, 2, .8)):
            m.box(x, v, top(x)-drop-.4, w, d, h+.4, metal("a9afad"), bottom=False)


def garden(m):
    """Open air bar and planting inside a tall white frame."""
    x0, x1, y = STEP, E, HALF
    m.quad((x0, -y, GARDEN+.3), (x1, -y, GARDEN+.3), (x1, y, GARDEN+.3), (x0, y, GARDEN+.3), pavers("a48a6c"))
    for side in (-1, 1):
        a, b = sorted((side*(y-.4), side*(y+.12)))
        block(m, x0, a, GARDEN-.5, x1+.12, b, 144, CONCRETE)
    block(m, x1-.4, -y+.4, GARDEN-.5, x1+.12, y-.4, 144, CONCRETE)
    for a, b, c, d in ((6, 5.6, 30.5, 8.4), (6, -8.4, 30.5, -5.8), (12, -3.2, 19, .6), (24, 1.4, 30, 4.6)):
        block(m, a, b, GARDEN+.3, c, d, 143.2, "77705f", top=turf("5f8048"), bottom=False)
    for k, (x, v, h) in enumerate(((7.5, -7, 5.6), (11.5, 6.8, 4), (15, -1.4, 8), (17.5, -.4, 7.6), (13, -7, 5.4),
                                   (18.5, 6.6, 7.4), (22, 6.6, 7.6), (24.5, 3.4, 7), (20, -7, 6.6), (26.5, -7, 5),
                                   (29, 2.6, 5.4), (28, 6.8, 4.6))):
        m.tree(x, v, 143.1, h, "palm" if k % 4 == 0 else "oak")
    for side in (-1, 1):
        a, b = sorted((side*8, side*8.95))
        block(m, x0, a, 151.6, 32.5, b, 152.4, WHITE)
        for x in (13.8, 22.8, 31.9):
            m.box(x, side*8.45, 143.6, 1.05, .9, 8, CONCRETE, top=False, bottom=False)
    block(m, 31.5, -8, 151.6, 32.5, 8, 152.4, WHITE)
    for x, v in ((9, 2), (21.5, -4.2), (27, -3.4)):
        m.light(x, v, 145, 6, "ffc27d", m.detail)


def disc(m, x, y, z, r, tint, n=10):
    ring = [(x, y+r*cos(2*pi*i/n), z+r*sin(2*pi*i/n)) for i in range(n)]
    for i, p in enumerate(ring):
        m.tri((x, y, z), p, ring[(i+1) % n], tint)


def base(m):
    """The east end stands on splayed concrete legs over the pool deck."""
    m.quad((STEP, HALF, SOFFIT), (E, HALF, SOFFIT), (E, -HALF, SOFFIT), (STEP, -HALF, SOFFIT), WHITE)
    for side in (-1, 1):
        flank(m, side, STEP, E+.1, SOFFIT, FIRST-.1, WHITE, .1)
    end(m, 1, -HALF-.1, HALF+.1, SOFFIT, FIRST-.1, WHITE, .1)
    block(m, STEP, -8.3, DECK, 22.5, 8.3, SOFFIT, CONCRETE, top=False, bottom=False)
    for y, foot, head in ((-7.7, 1.5, 2.6), (.1, 1.9, 1.3), (7.9, 1.7, 2)):
        ring = [(31.1-.9, y-foot/2), (31.1+.9, y-foot/2), (31.1+.9, y+foot/2), (31.1-.9, y+foot/2)]
        cap = [(28.6, y-head/2), (32.8, y-head/2), (32.8, y+head/2), (28.6, y+head/2)]
        m.prism(ring, DECK, SOFFIT, "cbc8c0", cap=False, roof=cap)
    disc(m, 22.56, -3.6, 26.3, 2.05, DARK, 16 if m.detail else 8)
    if m.detail:
        for k in range(26):
            y = -7.2+(k*5 % 13)*1.18
            z = 28.9+(k*7 % 9)*1.08
            if abs(y+3.6) > 2.4 or z > 29.4:
                disc(m, 22.56, y, z, .24+.12*(k*3 % 4), DARK, 8)
    for y in (-5, 4.5):
        m.light(24.5, y, 27.5, 7, "ffcf94")


def podium(m):
    """A plinth within the tower outline. The shared podium stays on the map."""
    x0, x1, y0, y1 = W, E, -HALF, HALF
    inner = y0+2
    block(m, x0, y0, 7.6, x1, y1, DECK, ZINC[2], top=pavers("9c9a94"))
    block(m, x0+.4, inner, 0, x1-.4, y1-.2, 6.2, DARK, top=False, bottom=False)
    block(m, x0, y0-.1, 6.2, x1, y1, 7.6, "2b2f31", top=False)
    m.quad((x0, inner, 6.15), (x1, inner, 6.15), (x1, y0-.1, 6.15), (x0, y0-.1, 6.15), TIMBER)
    # Long overlapping zinc strips, shuffled along the block.
    wall = m.wall((x0, y0), (x1, y0))
    rows = 7 if m.detail else 3
    rise = 15.4/rows
    for j in range(rows):
        s = 0
        k = 0
        while s < wall.length-.5:
            w = min(7+((j*5+k*3) % 4)*3.2, wall.length-s)
            if (j*3+k*5) % 7:
                wall.panel(s+w/2, 8.1+j*rise, w-.25, rise-.22, ZINC[(j+k*2) % 3], .12+.08*((j+k) % 3))
            s += w
            k += 1
    front = m.wall((x0+.4, inner), (x1-.4, inner))
    for k in range(9):
        x = -30+7.5*k
        m.prism([(x-.6, y0+.2), (x+.6, y0+.2), (x+.5, y0+1.5), (x-.5, y0+1.5)], 0, 6.2, "cbc8c0", cap=False)
        if k < 8:
            on = k % 3 != 1
            for t in ((2.2, 5.4) if m.detail else (3.8,)):
                front.panel(x-x0-.4+t, .5, 2.9 if m.detail else 6.1, 4.6, LIT if on else PANE, .06)


def build(m):
    podium(m)
    base(m)
    tower(m)
    balconies(m)
    roof(m)
    garden(m)
