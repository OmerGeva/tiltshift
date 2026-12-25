"""Maple Leaf Gardens, Toronto, 1931. Ross and Macdonald, architects.

The origin is the middle of the City's surveyed outline, under the lantern.
Carlton Street is on the negative Y side and Church Street on positive X.
All signs are blank.
"""
from math import cos, pi, sin

from art import (ashlar, brick, glass, lit, metal, warm, washed)

PLACE = dict(
    name="Maple Leaf Gardens",
    at=[-79.38030078, 43.66218445],
    angle=16.65,
    group="attraction",
    view=[0, -2, 15, 18.05, 56, -52],
    replace=[[[-53.3, -42.1], [-41.4, -42.8], [41.4, -42.8], [53.3, -42.1],
              [53.3, 42.1], [41.4, 42.8], [-41.4, 42.8], [-53.3, 42.1]]],
    lot=dict(ground=[-53.9, -43.2, 53.4, 43.2], surface="plaza"),
)

BRICK = brick("d6c18f")
RIB = brick("e0cd9f")
JOINT = "a08b62"
STONE = ashlar("bdb3a2")
SPANDREL = "a89d8c"
COPING = "3d8b74"
STEEL = "587a72"
DECK = "8d8e8b"
TERRACE = "a39a8c"
PANE = glass("3c4b52")
ROOM = warm("3c4b52")                 # the same glass by day, lit at night
SHOP = glass("2c363b")
SHOPLIT = warm("2c363b")
DARK = "2e2d2d"
DOME = "dcddd9"
UNIT = metal("b9bdbd")
WHITE = metal("e6e7e4")
GLOW = washed("dec897")               # brick flutes under the cornice lamps

EX, EY = 53.3, 42.1                   # corner blocks
SX, SY = 41.4, 42.8                   # stepped blocks beside them
MX, MY = 31.8, 43.07                  # the main Carlton and Wood fronts
IN = 34.8                             # back of the corner setbacks
CORNER, STEP, TOP = 24.8, 26.4, 28.0  # three parapet levels
ROOF = 27.0
BAND, SIXTH, UPPER = 5.0, 20.6, 23.6  # undersides of the stone bands
BAY = 6.9
DX, DY = 31.55, 34.3                  # half the published 207 by 225 ft dome


def ring4(quarter):
    """Mirror the southeast quarter into a counterclockwise rectilinear ring."""
    se = quarter
    ne = [(x, -y) for x, y in se[::-1]]
    return se + ne + [(-x, -y) for x, y in se] + [(-x, -y) for x, y in ne]


def inset(ring, d):
    out = []
    for i, (x, y) in enumerate(ring):
        normals = set()
        for (a, b), (u, v) in ((ring[i - 1], ring[i]), (ring[i], ring[(i + 1) % len(ring)])):
            n = abs(u - a) + abs(v - b)
            normals.add((round(-(v - b) / n), round((u - a) / n)))
        out.append((x + d * sum(n[0] for n in normals), y + d * sum(n[1] for n in normals)))
    return out


def lip(m, ring, z, top, out, tint, inner=0.0):
    """A projecting course with its own top and underside."""
    outer = inset(ring, -out)
    back = inset(ring, inner)
    m.sides(outer, z, outer, top, tint)
    m.cap(outer, top, tint, [back[::-1]])


def parapet(m, ring, top, deck, tint, holes=()):
    lip(m, ring, top - .4, top, .12, COPING, .5)
    back = inset(ring, .5)
    m.sides(back[::-1], deck, back[::-1], top, BRICK)
    m.cap(back, deck, tint, holes)


FOOT = ring4([(MX, -MY), (MX, -SY), (SX, -SY), (SX, -EY), (EX, -EY)])
MAIN = ring4([(MX, -MY), (MX, -IN), (EX, -IN)])


def shell(m):
    def face(a, b, z, top):
        m.quad((*a, z), (*b, z), (*b, top), (*a, top), BRICK)
    for x, y in ((1, -1), (1, 1), (-1, 1), (-1, -1)):
        def wall(a, b, z, top):
            a, b = [(p * x, -q * y) for p, q in (a, b)]
            face(*((a, b) if x * y < 0 else (b, a)), z, top)
        wall((MX, -MY), (MX, -SY), 0, STEP)
        wall((MX, -SY), (SX, -SY), 0, STEP)
        wall((SX, -SY), (SX, -EY), 0, CORNER - .9)
        wall((SX, -EY), (EX, -EY), 0, CORNER)
        wall((EX, -EY), (EX, -IN), 0, CORNER)
        # Upper faces around the two setbacks.
        wall((SX, -SY), (SX, -IN), CORNER - .9, STEP)
        wall((MX, -MY), (MX, -IN), STEP - .9, TOP)
        wall((MX, -IN), (SX, -IN), STEP - .9, TOP)
        wall((SX, -IN), (EX, -IN), CORNER - .9, TOP)
        def block(a, b, c, d):
            r = [(a * x, b * y), (c * x, b * y), (c * x, d * y), (a * x, d * y)]
            return r if x * y > 0 else r[::-1]
        parapet(m, block(MX + .14, IN, SX, SY), STEP, STEP - .9, TERRACE)
        parapet(m, block(SX + .14, IN, EX, EY), CORNER, CORNER - .9, TERRACE)
    for y in (-1, 1):
        a, b = (-MX * -y, y * MY), (MX * -y, y * MY)
        face(a, b, 0, TOP)
    for x in (-1, 1):
        face((x * EX, -x * IN), (x * EX, x * IN), 0, TOP)
    parapet(m, MAIN, TOP, ROOF, DECK,
            [[(-DX, DY), (DX, DY), (DX, -DY), (-DX, -DY)]])
    lip(m, FOOT, BAND, BAND + 1.0, .14, STONE)
    lip(m, FOOT, SIXTH, SIXTH + .95, .14, STONE)
    if m.detail:
        lip(m, FOOT, SIXTH - .22, SIXTH - .02, .07, JOINT)
        lip(m, FOOT, 0, .55, .05, STONE)


def sash(m, w, s, z, width, h, on=False, across=3, up=3, sill=True):
    """Steel sash. The frame stays green, as painted."""
    w.panel(s, z, width, h, ROOM if on else PANE, .05)
    if not m.detail:
        return
    t = .07
    for i in range(across + 1):
        w.panel(s - width / 2 + width * i / across, z, t if i in (0, across) else .045, h, STEEL, .08)
    for i in range(up + 1):
        w.panel(s, z + h * i / up - .03, width, .06, STEEL, .085)
    if sill:
        w.box(s, z - .2, width + .3, .24, .18, STONE)


def flutes(m, w, s, half, z, top, glow=False):
    """Corbelled brick ribs that frame a bay."""
    tint = GLOW if glow else RIB
    for side in (-1, 1):
        if m.detail:
            for k in range(3):
                w.box(s + side * (half + .2 + .38 * k), z, .2, .5 - .12 * k, top - z, tint)
                w.panel(s + side * (half + .39 + .38 * k), z, .1, top - z, JOINT, .03)
        else:
            w.panel(s + side * (half + .5), z, .9, top - z, tint, .1)


def rustic(m, w, s, width=2.6):
    if m.detail:
        for i in range(17):
            w.panel(s, 6.5 + i * .84, width, .13, JOINT, .04)
            w.panel(s, 6.63 + i * .84, width, .06, RIB, .05)


def tall(m, w, s, on, louver=False, glow=True):
    """One of the great Carlton Street bays with its rounded stone spandrel."""
    top = 17.7 if louver else 19.2
    flutes(m, w, s, .95, BAND + 1.0, 19.9, glow)
    sash(m, w, s, 6.25, 1.6, 1.4, on == 2, 3, 1, False)
    w.panel(s, 11.6, 1.7, top - 11.6, PANE, .05)
    for k in range(4):
        if on and (k + on) % 4 < 2:
            w.panel(s, 11.6 + (top - 11.6) * k / 4, 1.6, (top - 11.6) / 4 - .1, ROOM, .06)
    if m.detail:
        for i in range(5):
            w.panel(s - .85 + 1.7 * i / 4, 11.6, .06, top - 11.6, STEEL, .09)
        for i in range(13):
            w.panel(s, 11.6 + (top - 11.6) * i / 12 - .03, 1.7, .12 if i % 3 == 0 else .045, STEEL, .095)
        x, y = w.xy(s, -.45)
        for i in range(4):
            z = 7.8 + i * .94
            half_drum(m, w, s, z, .72, .5, SPANDREL)
            half_drum(m, w, s, z + .72, .22, .62, STONE)
        for i in range(2):
            w.box(s, 19.45 + i * .3 if not louver else 19.95, 2.1 + .4 * i, .24 + .12 * i, .14, STONE)
    else:
        w.box(s, 7.8, 1.8, 1.0, 3.75, STONE)
    if louver:
        w.panel(s, 18.0, 1.7, 1.75, STONE, .1)
        for i in range(5 if m.detail else 0):
            w.panel(s, 18.15 + i * .32, 1.5, .14, DARK, .13)
        for side in (-1, 1) if m.detail else ():
            for k in range(3):
                w.box(s + side * (1.15 + .38 * k), 19.3 - .2 * k, .26, .62 - .1 * k, .75, STONE)


def half_drum(m, w, s, z, h, out, tint, n=6):
    arc = [(s - .9 * cos(pi * i / n), out * sin(pi * i / n) + .04) for i in range(n + 1)]
    for (a, p), (b, q) in zip(arc, arc[1:]):
        m.quad(w.pt(a, z, p), w.pt(b, z, q), w.pt(b, z + h, q), w.pt(a, z + h, p), tint)
        m.tri(w.pt(s, z + h, 0), w.pt(a, z + h, p), w.pt(b, z + h, q), tint)
        m.tri(w.pt(s, z, 0), w.pt(b, z, q), w.pt(a, z, p), tint)


ROWS = ((7.9, 2.9), (13.4, 2.0), (16.8, 2.1))


def shoulders(m, side, seed):
    """Corner and stepped blocks on the Carlton or Wood Street front."""
    for end in (-1, 1):
        # Walk outward to inward, whichever way the front is seen.
        def wall(x0, x1, y):
            a, b = sorted((end * x0, end * x1))
            return m.wall((a, side * y), (b, side * y)) if side < 0 else m.wall((b, side * y), (a, side * y))
        flip = end * -side                      # +1 when s grows toward the outer corner
        for x0, x1, y, cols, width in ((SX, EX, EY, (47.0, 43.8), 1.35), (MX, SX, SY, (36.8, 34.2), 1.15)):
            w = wall(x0, x1, y)
            def at(x):
                return x - x0 if flip > 0 else x1 - x
            rustic(m, w, at(x1 - 1.5))
            for j, x in enumerate(cols):
                for k, (z, h) in enumerate(ROWS):
                    n = seed + 5 * j + 3 * k + (7 if x0 == SX else 0) + end
                    sash(m, w, at(x), z, width, h, n % 4 == 0, 3, 4 if k == 0 else 3)
                if x0 == MX:
                    sash(m, w, at(x), 21.85, width, 1.6, (seed + j + end) % 3 == 0, 3, 2, False)
            mid, half = at(sum(cols) / 2), (cols[0] - cols[1]) / 2 + width / 2
            flutes(m, w, mid, half, BAND + 1.0, SIXTH - .3, side < 0)
            if m.detail:
                for d in (-.3, 0, .3):
                    w.box(mid + d, BAND + 1, .13, .26, SIXTH - BAND - 1.3, RIB)


def front(m, side):
    """Seven tall bays facing Carlton Street. Wood Street keeps the rhythm."""
    a, b = (-MX, MX) if side < 0 else (MX, -MX)
    w = m.wall((a, side * MY), (b, side * MY))
    c = MX
    for i in range(-2, 3):
        tall(m, w, c + i * BAY, (2, 0, 1, 3, 0)[i + 2] if side < 0 else (0, 1, 0, 0, 2)[i + 2], False, side < 0)
        sash(m, w, c + i * BAY, UPPER - 1.75, .75, 1.7, i == 1, 2, 3, False)
    for e in (-1, 1):
        tall(m, w, c + e * 24.6, 1 if e * side > 0 else 0, True, side < 0)
        sash(m, w, c + e * 21.0, UPPER - 1.75, .75, 1.7, False, 2, 3, False)
        rustic(m, w, c + e * (MX - 1.5))
        for x in (20.8, 28.2):
            sash(m, w, c + e * x, 6.25, 1.3, 1.4, e * side * x > 28, 3, 2, False)
    m.box(0, side * MY, UPPER, 2 * MX, .28, .95, STONE)
    shoulders(m, side, 1 if side < 0 else 2)


def shop(m, w, s, width, on, z=.55, top=4.3):
    w.panel(s, z, width, top - z, SHOP, .05)
    if on:
        for k in range(2):
            w.panel(s + (k - .5) * width * .46, z + .2, width * .4, (top - z) * .55, SHOPLIT, .07)
    if m.detail:
        n = max(2, round(width / 1.3))
        for i in range(n + 1):
            w.panel(s - width / 2 + width * i / n, z, .09, top - z, DARK, .1)
        for t in (z, z + (top - z) * .68, top - .1):
            w.panel(s, t, width, .1, DARK, .105)


def carlton(m):
    front(m, -1)
    w = m.wall((-MX, -MY), (MX, -MY))
    c = MX
    # Three wide sets of doors between limestone piers, under the marquee.
    w.panel(c, 0, 26.4, 4.9, STONE, .02)
    for i in (-1, 0, 1):
        shop(m, w, c + i * 8.1, 6.2, True, .05, 4.0)
    for e in (-1, 1):
        for x in (15.6, 17.8):
            sash(m, w, c + e * x, 1.7, 1.25, 1.9, x < 16, 2, 3)
        shop(m, w, c + e * 22.4, 3.6, e > 0)
        shop(m, w, c + e * 28.0, 4.8, e < 0)
    marquee(m)
    # Garage entry in the west corner, with a plain stone surround.
    w = m.wall((-EX, -EY), (-SX, -EY))
    w.panel(5.95, 0, 11.5, BAND, STONE, .02)
    w.panel(5.95, 0, 8.8, 4.1, "3b3c3b", .05)
    w.panel(5.95, 3.45, 8.4, .5, warm("8d9088"), .07)
    for x in (1.0, 10.9):
        w.box(x, 2.9, .3, .3, .4, lit("ffd8a0"), out=.15)
    for x0 in (-SX, MX):
        w = m.wall((x0, -SY), (x0 + SX - MX, -SY))
        for s in (4.0, 6.2):
            sash(m, w, s, 2.3, 1.1, 1.4, False, 3, 2)
        w.panel(1.4 if x0 < 0 else 8.2, .1, 1.7, 2.9, DARK, .05)
    # Flagpoles stand on brackets against the upper stone band.
    for x in (-21, 0, 21):
        y = -MY - .75
        m.beam((x, y, 23.7), (x, y, 38.2), .19, "e9e9e5", 8 if m.detail else 4, .1)
        m.column(x, y, 38.15, .2, .3, "d9c27a", 6)
        for z in (24.1, 27.0):
            m.beam((x, -MY, z), (x, y, z), .11, "cfd0cb", 4)
        for k, tint in enumerate(("c6362f", "f2efe8", "c6362f")):
            u = [x + .15 + 1.0 * j for j in (k, k + 1)]
            v = [y - .22 * sin(1.7 * j) for j in (k, k + 1)]
            p = [(u[0], v[0], 35.7), (u[1], v[1], 35.6), (u[1], v[1], 37.4), (u[0], v[0], 37.5)]
            m.quad(*p, tint)
            m.quad(*[(a, b + .02, z) for a, b, z in p[::-1]], tint)


def marquee(m):
    y0, y1, half = -MY, -MY - 3.3, 24.2
    mid, deep = (y0 + y1) / 2, y0 - y1
    m.box(0, mid, 5.0, 2 * half, deep, 1.75, "3a302e", top="55504c")
    sign = lit("efe9da")
    w = m.wall((-half, y1), (half, y1))
    for s, width in ((half, 28.6), (4.75, 8.9), (2 * half - 4.75, 8.9)):
        w.panel(s, 5.28, width, 1.2, sign, .05)
    for a, b in (((-half, y0), (-half, y1)), ((half, y1), (half, y0))):
        m.wall(a, b).panel(deep / 2, 5.28, deep - .4, 1.2, sign, .05)
    # Small lamps show through a glazed fringe below the sign.
    fringe = m.wall((-half + .15, y1 + .15), (half - .15, y1 + .15))
    fringe.panel(fringe.length / 2, 4.35, fringe.length, .65, glass("5e5346"), .02)
    n = 30 if m.detail else 15
    fringe.row(n, 4.55, .22, .62 if m.detail else .8, lit("ffc56e"), .5, .05)
    if m.detail:
        for i in range(31):
            fringe.panel(fringe.length * i / 30, 4.35, .06, .65, DARK, .07)
    for i in range(-3, 3):
        x = (i + .5) * BAY
        m.beam((x, y0, 9.4), (x, y1 + .5, 6.75), .08, COPING, 5 if m.detail else 3)
        if m.detail:
            m.box(x, y0 - .1, 9.1, .6, .2, .6, COPING)
    for x in (-16, -5.3, 5.3, 16):
        m.light(x, mid, 4.2, 6.5, "ffc987")


def church(m):
    w = m.wall((EX, -EY), (EX, EY))
    c = EY
    for e in (-1, 1):
        rustic(m, w, c + e * (EY - 1.5))
        rustic(m, w, c + e * (IN - 1.4))
        for k, (z, h) in enumerate(((7.6, 2.5), (11.5, 2.1), (14.8, 2.1), (18.0, 1.6))):
            sash(m, w, c + e * 37.6, z, 1.35, h, (k + e) % 4 == 0, 3, 3)
        flutes(m, w, c + e * 37.6, .75, BAND + 1.0, SIXTH - .3)
        for x in (28.6, 20.4):
            for k, z in enumerate((8.2, 12.3, 16.4)):
                sash(m, w, c + e * x, z, 1.1, 1.9, (k * 3 + round(x) + e) % 5 == 0)
        s = c + e * 24.5
        flutes(m, w, s, .75, BAND + 1.0, 19.2)
        for k, z in enumerate((8.2, 12.3, 15.4)):
            sash(m, w, s, z, 1.1, 1.9, (k + e) % 3 == 1)
        w.panel(s, 17.9, 1.5, 1.6, STONE, .1)
        for i in range(4 if m.detail else 0):
            w.panel(s, 18.05 + i * .36, 1.3, .15, DARK, .13)
        for side in (-1, 1) if m.detail else ():
            for k in range(3):
                w.box(s + side * (.95 + .38 * k), 18.7 - .2 * k, .26, .62 - .1 * k, .75, STONE)
    for i in range(-3, 4):
        s = c + i * 5.4
        flutes(m, w, s, 1.05, BAND + 1.0, SIXTH - .4)
        sash(m, w, s, 14.7, .85, 4.6, i in (-2, 1), 2, 7)
        w.panel(s, 14.0, 1.6, .5, STONE, .09)
        for k, z in enumerate((7.9, 11.0)):
            for d in (-.55, .55):
                sash(m, w, s + d, z, .75, 1.7, (i * 5 + k * 3 + (d > 0)) % 6 == 0, 2, 3, d > 0)
        shop(m, w, s, 4.3, i % 2 == 0, .35)
    for i in range(9):
        w.panel(c + (i - 4) * 6.4, UPPER - 1.75, .62, 1.7, DARK, .05)
    w.box(c, UPPER, 2 * IN, .28, .95, STONE)
    for s in (EY + 21.6, EY + 26.6):
        shop(m, w, s, 4.0, s > 65, .35)
    sash(m, w, c - 21.7, 2.2, 1.1, 1.6)
    w.panel(c - 24.0, .1, 1.7, 2.9, DARK, .05)
    # Corner shop: dark canopy wrapping Church and Carlton streets.
    shop(m, w, 6.0, 9.0, True, .3)
    shop(m, w, 13.4, 4.2, False, .3)
    v = m.wall((SX, -EY), (EX, -EY))
    v.panel(5.95, 0, 11.5, BAND, STONE, .02)
    shop(m, v, 4.0, 5.2, True, .1)
    shop(m, v, 9.2, 3.4, False, .3)
    a, y = 1.9, -26.0
    canopy = [(SX - 1.2, -EY - a), (EX + a, -EY - a), (EX + a, y), (EX, y), (EX, -EY), (SX - 1.2, -EY)]
    # The west end meets the slightly prouder stepped block.
    canopy[-1] = (SX - 1.2, -SY)
    canopy[-2:] = [(EX, -EY), (SX, -EY), (SX, -SY), (SX - 1.2, -SY)]
    m.prism(canopy, 4.35, 4.95, metal("3c3836"), bottom=True)
    for x, yy in ((44, -EY - 1), (50, -EY - 1), (EX + 1, -37), (EX + 1, -30)):
        m.column(x, yy, 4.1, .22, .24, lit("ffcf8c"), 6)
    m.light(48, -EY - 1, 4, 5, "ffc987")
    m.light(EX + 1, -34, 4, 5, "ffc987")


def wood(m):
    front(m, 1)
    w = m.wall((MX, MY), (-MX, MY))
    # The 80 by 16 ft loading opening made during the 2009 to 2012 conversion.
    w.panel(MX, 0, 24.4, 4.88, "4a4a48", .04)
    for i in range(5):
        w.panel(MX + (i - 2) * 4.8, .1, 4.3, 4.3, metal("a4a7a4"), .07)
        for k in range(6 if m.detail else 0):
            w.panel(MX + (i - 2) * 4.8, .7 + k * .62, 4.3, .05, "7f8380", .09)
    for e in (-1, 1):
        for x in (16.6, 21, 26):
            sash(m, w, MX + e * x, 2.0, 1.3, 1.7, False, 3, 2)


def west(m):
    """A plain party side, close to the neighboring hotel."""
    w = m.wall((-EX, EY), (-EX, -EY))
    for e in (-1, 1):
        rustic(m, w, EY + e * (EY - 1.5))
        for k, (z, h) in enumerate(ROWS):
            sash(m, w, EY + e * 37.6, z, 1.35, h, (k + e) % 3 == 0)
    w.box(EY, UPPER, 2 * IN, .28, .95, STONE)


# Share of the half span, height. Straight runs that flatten toward the lantern.
PROFILE = [(1, ROOF), (1, 27.5), (.765, 34.4), (.52, 39.9), (.3, 43.3), (.09, 45.0)]


def dome(m):
    rings = [([(-DX * t, -DY * t), (DX * t, -DY * t), (DX * t, DY * t), (-DX * t, DY * t)], z) for t, z in PROFILE]
    for k, ((a, z), (b, top)) in enumerate(zip(rings, rings[1:])):
        m.sides(a, z, b, top, DOME if k else UNIT)
    if m.detail:
        for i in range(4):
            m.rail([(*r[i], z + .03) for r, z in rings[1:]], .13, "c4c6c2", 4)
    # The crowning lantern, a low louvered box.
    m.box(0, 0, 44.3, 6.8, 6.8, 3.2, metal("b8b8b2"), top=False, bottom=False)
    m.box(0, 0, 47.5, 7.4, 7.4, .5, "a19d95")
    for w in m.walls([(-3.4, -3.4), (3.4, -3.4), (3.4, 3.4), (-3.4, 3.4)]):
        for i in range(3):
            w.box(3.4, 45.25 + i * .75, 6.9, .4, .22, "d3d3cd")
            w.panel(3.4, 45.47 + i * .75, 6.3, .48, "5b5d5c", .03)


def plant(m):
    """Rooftop units on both long terraces, with hoods into the dome."""
    def unit(x, y, a, b, h, tint=UNIT, z=ROOF + .7):
        m.box(x, y, z, a, b, h, tint, bottom=False)
        if m.detail:
            for u in (-.42, .42):
                for v in (-.4, .4):
                    m.box(x + u * a, y + v * b, ROOF, .2, .2, z - ROOF, "6c7070", top=False, bottom=False)
            w = m.wall((x - a / 2, y - b / 2), (x + a / 2, y - b / 2))
            for i in range(1, 4):
                w.panel(a * i / 4, z + .2, .07, h - .4, "888c8c", .03)
    def hood(side, y):
        x = side * 31.2
        m.box(x, y, ROOF, 3.6, 3.0, 3.3, UNIT, bottom=False)
        m.box(side * 34.2, y, ROOF + 1.0, 3.4, 1.8, 1.7, UNIT, bottom=False)
    for y in (13.5, 8.0, -1.0):
        unit(41, y if y > 0 else -1.0, 9.6, 3.9, 2.9, WHITE)
    unit(42, 3.6, 9, 2.5, 2.2)
    unit(42, -6, 7.6, 3.0, 2.4)
    for y in (13.5, 8.0, -1.0):
        hood(1, y)
    for y in (3.0, -11.5):
        unit(-41, y, 9.4, 4.4, 2.9, WHITE)
        hood(-1, y)
    for y in (22.5, 16.0, 9.5):
        unit(-39.5, y, 5.2, 4.3, 2.5)
    unit(-41, -17.2, 8.2, 3.2, 2.2)
    # Cooling towers at the northeast.
    for x, y, a in ((39.5, 26.5, 7.6), (39.5, 20.6, 4.2)):
        unit(x, y, a, 4.2, 3.0)
        for d in ((-1.8, 1.8) if a > 5 else (0,)):
            m.column(x + d, y, ROOF + 3.7, 1.45, .35, "8f9493", 12 if m.detail else 8, cap="4e5353")
    # A long duct and one unit above Wood Street.
    m.box(-9, 37.4, ROOF + .3, 23, .9, 1.0, UNIT, bottom=False)
    unit(-20.5, 37.4, 5, 2.2, 1.7)
    unit(13, 38.8, 6.4, 3.4, 2.3)
    for x, y, a, b, h in ((49.6, 19, 1.8, 2.6, .8), (49.2, 6, 1.6, 2.2, .7), (49.4, -10, 1.6, 2.6, .8),
                          (-49, 12, 1.4, 4.2, .8), (-49.2, 24, 1.4, 2, .7), (-47, -31, 2.6, 3.2, 1.6),
                          (45, -24, 2.4, 2.2, 1.2), (48, -26, 1.6, 2.2, 1.1)):
        m.box(x, y, ROOF, a, b, h, WHITE, bottom=False)
    m.rail([(39.5, -12, 28.3), (39.5, -20, 28.3), (42.5, -24, 28.3)], .5, UNIT, 6 if m.detail else 4)
    if m.detail:
        for x, y in ((46, 31), (48.4, 31), (50.6, 31), (44, 28), (-49, 31), (-47, 31), (-45, 31),
                     (44, -19), (47.5, -20.5), (50, -18.5), (24, -39.5), (27, -39.5), (-27, -39), (-34, -26)):
            m.column(x, y, ROOF, .35, .9, UNIT, 7)
            m.dome(x, y, ROOF + .9, .55, .35, UNIT, 7, 2)
        # Access steps up the west face of the dome.
        for a, b in zip(PROFILE[1:4], PROFILE[2:4]):
            for v in (-.45, .45):
                m.beam((-DX * a[0], -2 + v, a[1] + .35), (-DX * b[0], -2 + v, b[1] + .35), .05, "8c908f", 4)


def build(m):
    shell(m)
    carlton(m)
    church(m)
    wood(m)
    west(m)
    dome(m)
    plant(m)
