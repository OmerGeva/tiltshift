"""39-41 Mount Vernon Street, Boston. A 1917 limestone and brick corner block,
seen after its 2018 conversion with a glazed rooftop house.

Coordinates are metres from the middle of the main block. Elevations follow
the survey, so the walls run below zero where Joy Street falls to the north.
"""
from math import atan2, hypot
from zlib import crc32
from art import (ashlar, brick, glass, window, metal, pavers, turf, warm, edges)

PLACE = dict(
    name="39–41 Mount Vernon Street", group="building",
    at=[-71.0649199, 42.3585397], angle=0,
    view=[0, -2, 10, 19.3, 52, 24], detail=70,
    replace=[[5, 7, 2.4, 4]],
    # The survey joins this block to the row houses at 31-37. Clip only our part.
    buildingCut=[
        [(-8.4, -13.7), (8.0, -12.6), (7.4, 1.35), (-8.4, 1.35)],
        [(-8.4, 1.3), (7.22, 1.3), (7.0, 7.0), (6.4, 13.3), (-8.4, 13.3)],
        [(7.4, -9.8), (8.17, -9.8), (8.17, -7.85), (7.4, -7.85)],
        [(7.1, -3.9), (7.87, -3.9), (7.87, -1.35), (7.1, -1.35)],
    ])

BRICK = brick("a86a57")
REAR = brick("9e6858")
STONE = ashlar("dccfba")
TRIM = "eadfcb"
SHADE = "b9ab96"
SASH = "f3efe4"
BLACK = metal("2b3034")
ROOF = pavers("b9b7ae")
DARK = "4b5156"
BRONZE = metal("7b5a3f")
WOOD = "b98654"
HEDGE = "557c46"
PANE = glass("40525f")
LIT = window("6a7074")

SW, SE, EN, IN, NE, NW = RING = [
    (-7.5, -12.85), (7.9, -11.85), (7.3, 1.35),
    (2.15, 1.3), (2.45, 12.75), (-7.55, 12.2)]
FOOT, BASE, DECK, TOP = -2.4, 7.25, 23.42, 24.5
SOUTH = [2.0, 4.5, 7.64, 10.78, 13.28]
ROWS = [(12.0, 1.8), (14.85, 1.8), (17.7, 1.8), (20.55, 1.6)]


def inset(ring, d):
    """Move every edge inward by d and meet at the corners."""
    lines = []
    for (x, y), (u, v) in edges(ring):
        n = hypot(u-x, v-y)
        a, b = -(v-y)/n, (u-x)/n
        lines.append((a, b, a*x+b*y+d))
    out = []
    for i, (a, b, c) in enumerate(lines):
        p, q, r = lines[i-1]
        k = p*b-a*q
        out.append(((r*b-c*q)/k, (p*c-a*r)/k))
    return out


def lamp_on(face, bay, floor):
    """Repeatable occupied rooms, about one in five."""
    return crc32(bytes((face, bay, floor, 41))) % 100 < 21


def bars(w, s, z, wd, h, cols, rows, out):
    """White sash bars over one pane, with a stronger meeting rail."""
    for i in range(1, cols):
        w.panel(s+wd*(i/cols-.5), z, .035, h, SASH, out)
    for i in range(1, rows):
        t = .085 if 2*i == rows else .035
        w.panel(s, z+h*i/rows-t/2, wd, t, SASH, out+.012)


def sash(m, w, s, z, wd, h, on, trim=TRIM, plain=False):
    """A stone-trimmed double-hung window."""
    pane = LIT if on else PANE
    w.panel(s, z-.05, wd+.2, h+.12, SASH, .04)
    w.panel(s, z+.04, wd-.03, h-.08, pane, .08)
    if not m.detail:
        if not plain:
            w.panel(s, z+h+.07, wd+.5, .28, trim, .06)
        return
    bars(w, s, z+.04, wd-.03, h-.08, 3, 4, .11)
    w.box(s, z-.17, wd+.36, .2, .13, trim, .07)
    if plain:
        w.panel(s, z+h+.07, wd+.24, .2, SHADE, .05)
    else:
        w.box(s, z+h+.06, wd+.42, .16, .25, trim, .06)
        w.box(s, z+h+.29, wd+.56, .24, .08, trim, .09)


def tall(m, w, s, on):
    """Principal floor windows in full limestone surrounds."""
    w.panel(s, 8.05, 1.85, 3.15, TRIM, .06)
    w.panel(s, 8.27, 1.3, 2.62, SASH, .09)
    w.panel(s, 8.33, 1.18, 2.5, LIT if on else PANE, .125)
    if m.detail:
        bars(w, s, 8.33, 1.18, 2.5, 4, 6, .155)
        w.box(s, 11.08, 2.05, .34, .17, TRIM, .13)


def arched(m, w, s, on):
    """Tall round-headed window in the ashlar ground floor."""
    n = 12 if m.detail else 6
    w.arch(s, 2.45, 1.72, 3.6, TRIM, .05, n)
    w.arch(s, 2.55, 1.42, 3.33, SASH, .085, n)
    w.arch(s, 2.62, 1.29, 3.19, LIT if on else PANE, .12, n)
    if not m.detail:
        return
    bars(w, s, 2.62, 1.29, 2.54, 4, 6, .15)
    w.panel(s, 5.12, 1.29, .08, SASH, .165)
    for dx, dz in ((-.4, .42), (0, .6), (.4, .42)):
        m.beam(w.pt(s, 5.17, .15), w.pt(s+dx, 5.17+dz, .15), .021, SASH, 3)
    w.box(s, 5.86, .27, .25, .5, TRIM, .08)
    for q in (-1, 1):
        p = [w.pt(s+q*u, z, .07) for u, z in ((.14, 6.26), (.5, 6.04), (.94, 6.28), (.97, 5.88))]
        for a, b in zip(p, p[1:]):
            m.beam(a, b, .05, TRIM, 4)


def strip(ring, i, z, h, out, tint, m):
    """A moulding along one side, carried round both of its corners."""
    outer = inset(ring, -out)
    a, b = ring[i], ring[(i+1) % len(ring)]
    c, d = outer[i], outer[(i+1) % len(ring)]
    m.quad((*c, z), (*d, z), (*d, z+h), (*c, z+h), tint)
    m.quad((*c, z+h), (*d, z+h), (*b, z+h), (*a, z+h), tint)
    m.quad((*a, z), (*b, z), (*d, z), (*c, z), tint)


def closed(m, p, q, z, h, tint):
    """End cap for a moulding that stops at a party wall."""
    m.quad((*p, z), (*q, z), (*q, z+h), (*p, z+h), tint)
    m.quad((*q, z), (*p, z), (*p, z+h), (*q, z+h), tint)


def shell(m):
    for i, (a, b) in enumerate(edges(RING)):
        street = i in (0, 5)
        low = BASE if street else FOOT
        if street:
            m.quad((*a, FOOT), (*b, FOOT), (*b, BASE), (*a, BASE), STONE)
        m.quad((*a, low), (*b, low), (*b, 23), (*a, 23), BRICK if street else REAR)
        m.quad((*a, 23), (*b, 23), (*b, TOP), (*a, TOP), TRIM if street or i == 4 else REAR)
    inner = inset(RING, .34)
    m.cap(RING, TOP, TRIM, [inner[::-1]])
    m.sides(inner[::-1], DECK, inner[::-1], TOP, SHADE)
    m.cap(inner, DECK, ROOF)
    for z, h, out in ((6.55, .32, .14), (6.87, .38, .42), (11.27, .3, .09),
                      (20.12, .2, .09), (22.42, .34, .16), (22.76, .3, .5)):
        outer = inset(RING, -out)
        for i in (5, 0):
            strip(RING, i, z, h, out, TRIM, m)
        closed(m, SE, outer[1], z, h, TRIM)
        closed(m, NW, outer[5], z, h, TRIM)
    # Plain limestone blocking course under the principal floor.
    for i in (5, 0):
        strip(RING, i, BASE, .78, .05, TRIM, m)


def balusters(m, w, stations, width):
    for s in stations:
        w.panel(s, 23.5, width, .66, SHADE, .04)
        if m.detail:
            n = 6
            for j in range(n):
                w.panel(s+width*((j+.5)/n-.5), 23.5, .11, .66, TRIM, .075)


def entrance(m, w):
    s = SOUTH[2]
    # Shallow porch with two pairs of columns.
    for i in range(4 if m.detail else 1):
        k = i if m.detail else 1
        w.box(s, FOOT, 2.7-.05*k, 2.7-.5*k, 2.4+.65+.24*k, SHADE, .55)
    for side in (-1, 1):
        w.box(s+side*1.68, FOOT, 1.12, 1.0, 4.05, STONE, .5)
        for dx in (1.42, 1.94):
            x, y = w.xy(s+side*dx, .68)
            n = 10 if m.detail else 6
            m.column(x, y, 1.65, .2, 4.4, TRIM, n, .165, cap=False)
            if m.detail:
                w.box(s+side*dx, 1.65, .5, .5, .13, TRIM, .68)
                w.box(s+side*dx, 5.94, .46, .46, .15, TRIM, .68)
    w.box(s, 6.08, 4.5, 1.05, .78, TRIM, .5)
    w.box(s, 6.86, 4.95, 1.4, .39, TRIM, .6)
    # Dark doors below a warm fanlight.
    n = 14 if m.detail else 7
    w.arch(s, 1.4, 2.35, 4.45, TRIM, .06, n)
    w.arch(s, 1.4, 1.84, 4.12, BLACK, .1, n)
    w.arch(s, 4.62, 1.56, .78, warm("eda75c"), .13, n)
    if m.detail:
        w.panel(s, 1.65, .88, 2.55, metal("171c20"), .13)
        w.panel(s, 2.35, .48, 1.6, glass("5a5348"), .16)
        for q in (-1, 1):
            w.panel(s+q*.68, 2.2, .22, 1.95, warm("c08a50"), .13)
        for dx in (-.48, 0, .48):
            m.beam(w.pt(s, 4.62, .16), w.pt(s+dx, 5.3-abs(dx)*.3, .16), .025, BLACK, 3)
        m.light(*w.pt(s, 4.2, .75), 4.5, "ffc27a", False)
    # Balustrade over the porch.
    for q in (-1, 1):
        w.box(s+q*1.95, 7.25, .75, .34, .88, TRIM, .92)
    w.box(s, 7.25, 3.2, .3, .14, TRIM, .92)
    w.box(s, 7.98, 3.2, .3, .15, TRIM, .92)
    if m.detail:
        for j in range(11):
            m.column(*w.xy(s-1.4+j*.28, .92), 7.39, .07, .59, TRIM, 5, cap=False)
    else:
        w.panel(s, 7.39, 3.15, .59, SHADE, .92)
    # Curved gable over the central window, reduced to simple planes.
    w.box(s, 11.1, 2.3, .4, .2, TRIM, .16)
    top = [(-1.12, 11.3), (1.12, 11.3), (.78, 11.52), (.42, 11.95), (0, 12.1), (-.42, 11.95), (-.78, 11.52)]
    for a, b in zip(top[1:], top[2:]):
        m.tri(w.pt(s+top[0][0], top[0][1], .22), w.pt(s+a[0], a[1], .22), w.pt(s+b[0], b[1], .22), TRIM)
    if m.detail:
        loop = [w.pt(s+a, z, .24) for a, z in top[1:]+top[:1]]
        m.rail(loop, .06, TRIM, 5)
        m.ellipsoid(*w.pt(s, 11.66, .24), .22, .1, .28, SHADE, 8, 4, w.angle)
        for q in (-1, 1):
            m.beam(w.pt(s+q*1.0, 8.1, .1), w.pt(s+q*.93, 8.8, .1), .13, TRIM, 5, .05)
    # Inclined pole with a plain navy flag, without its emblem.
    a, b = w.pt(s, 8.15, .95), w.pt(s, 10.35, 3.75)
    m.beam(a, b, .055, TRIM, 6 if m.detail else 4)
    if m.detail:
        m.ellipsoid(*b, .1, .1, .1, metal("d9ab55"), 6, 4)
    p = [w.pt(s, 10.2, 3.56), w.pt(s, 9.22, 2.31), w.pt(s+.12, 7.95, 2.75), w.pt(s+.05, 8.0, 3.5)]
    m.quad(*p, "31445f")
    m.quad(*p[::-1], "31445f")


def street_fronts(m):
    south, west = m.wall(SW, SE), m.wall(NW, SW)
    joy = [west.length*(i+.5)/9 for i in range(9)]
    for face, (w, bays) in enumerate(((south, SOUTH), (west, joy))):
        for i, s in enumerate(bays):
            tall(m, w, s, lamp_on(face, i, 1))
            for f, (z, h) in enumerate(ROWS):
                sash(m, w, s, z, 1.12, h, lamp_on(face, i, f+2))
            if face or i != 2:
                arched(m, w, s, lamp_on(face, i, 0))
        balusters(m, w, bays, 1.5)
    entrance(m, south)
    for i in (0, 1, 3, 4):
        s = SOUTH[i]
        south.panel(s, .95, 1.2, .55, BLACK, .05)
        if m.detail:
            for j in range(7):
                south.panel(s-.51+j*.17, .95, .04, .55, SHADE, .08)
            south.box(s, 2.16, 1.45, .36, .28, DARK, .22)
            for j in range(4):
                x, y = south.xy(s-.52+j*.35, .24)
                m.dome(x, y, 2.4, .21, .33, HEDGE, 6, 2)
                m.ellipsoid(*south.pt(s-.52+j*.35, 2.42, .43), .15, .1, .1, "a789be", 5, 3)
    # Joy Street falls away, giving the northern end a full basement storey.
    for i, s in enumerate(joy):
        if i == 3:
            west.panel(s, -.75, 1.35, 2.7, TRIM, .05)
            west.panel(s, -.75, 1.05, 2.5, BLACK, .09)
            continue
        z, h = (-.05, 1.75) if i < 5 else (.95, .95)
        for q in (-.42, .42):
            west.panel(s+q, z, .68, h, SASH, .05)
            west.panel(s+q, z+.06, .56, h-.12, LIT if (i, q) == (1, .42) else PANE, .085)
            if m.detail:
                west.panel(s+q, z+h/2-.03, .56, .05, SASH, .115)
    if m.detail:
        for q in (-1, 1):
            x, y = south.xy(SOUTH[2]+q*2.6, .85)
            m.column(x, y, -.1, .3, 1.35, DARK, 9, .43, cap=HEDGE)
            m.column(x, y, 1.2, .42, 1.75, HEDGE, 8, 0)


def rear(m):
    """Plain brick courtyard faces. Their bay positions are estimated."""
    north, court, back = m.wall(NE, NW), m.wall(IN, NE), m.wall(EN, IN)
    for f, (z, h) in enumerate([(8.6, 2.1)]+ROWS):
        for i in range(4):
            sash(m, north, north.length*(i+.5)/4, z, 1.05, h, lamp_on(2, i, f), plain=True)
        for i in range(4):
            sash(m, court, court.length*(i+.5)/4, z, 1.05, h, lamp_on(3, i, f), plain=True)
    sash(m, back, 3.6, 20.55, 1.0, 1.6, False, plain=True)
    # Stepped stair wing, lower ell and terraces from the 2021 roof returns.
    m.prism([(2.15, 1.32), (7.15, 1.36), (7.1, 5.3), (2.24, 5.3)], FOOT, 16.5, REAR, DARK)
    m.prism([(2.15, 1.33), (5.98, 1.36), (5.98, 2.95), (2.19, 2.95)], 16.5, 19.6, REAR, DARK)
    m.box(6.98, 4.2, 16.5, .24, 2.1, 1.1, REAR, top=TRIM)
    step = m.wall((7.1, 5.3), (2.24, 5.3))
    for f, z in enumerate((4.7, 7.7, 10.7, 13.7)):
        for i, s in enumerate((1.3, 3.5)):
            sash(m, step, s, z, 1.0, 1.7, lamp_on(4, i, f), plain=True)
    m.prism([(2.25, 5.3), (7.1, 5.3), (6.95, 8.25), (2.33, 8.25)], FOOT, 3.24, REAR, ROOF)
    m.prism([(5.02, 8.25), (6.95, 8.25), (6.75, 12.65), (5.02, 12.65)], FOOT, 3.46, REAR, ROOF)
    ell = [(2.33, 8.25), (5.02, 8.25), (5.02, 12.85), (2.45, 12.75)]
    m.prism(ell, FOOT, 7.3, REAR, ROOF)
    m.box(4.86, 10.5, 7.3, .3, 4.4, .65, HEDGE)
    m.box(3.7, 12.6, 7.3, 2.4, .28, .65, HEDGE)
    guard = m.wall((7.1, 5.3), (6.75, 12.65))
    guard.box(guard.length/2, 3.1, guard.length, .2, 1.24, REAR, -.09, top=TRIM)
    m.box(5.9, 12.55, 3.46, 1.75, .2, .9, REAR, top=TRIM)
    for i, s in enumerate((1.2, 3.3)):
        sash(m, m.wall((5.02, 8.25), (5.02, 12.85)), s, 4.4, 1.15, 1.9, i == 0, plain=True)
    # Joined chimney stacks along the party wall.
    for x, y, w, d, z, top, pots in ((6.68, 1.9, 1.52, 2.2, 16.4, 28.7, 2),
                                     (7.3, -2.6, 1.14, 2.4, 15.5, 25.55, 1),
                                     (7.67, -8.8, .98, 1.95, 14, 25.65, 1),
                                     (-6.62, .8, 1.35, 1.4, DECK, 27.9, 1),
                                     (-6.6, -4.0, 1.35, 1.55, DECK, 27.8, 1)):
        m.box(x, y, z, w, d, top-z-.25, REAR, top=False, bottom=False)
        m.box(x, y, top-.25, w+.18, d+.18, .25, TRIM)
        if m.detail:
            for j in range(pots):
                m.box(x, y+(j-(pots-1)/2)*.95, top+.005, .62, .55, .02, "343638", bottom=False)


def rooftop(m):
    """Glazed penthouse, roof garden and mechanical area."""
    roof = [(-3.65, -7.9), (5.4, -7.9), (5.4, -1.55), (3.5, -1.55), (3.5, .98),
            (1.75, .98), (1.75, 4.7), (-3.65, 4.7)]
    body = inset(roof, .42)
    m.sides(body, DECK, body, 26.2, WOOD)
    m.prism(roof, 26.2, 26.5, BRONZE, "656b6e", bottom=True)
    for k, w in enumerate(m.walls(body)):
        n = max(1, round(w.length/1.75))
        for i in range(n):
            s, wd = w.length*(i+.5)/n, w.length/n-.13
            on = (k*5+i*3) % 7 == 1
            w.panel(s, DECK+.12, wd, 2.45, LIT if on else glass("536a74"), .05)
    for x, y in ((1.5, -1.3), (-1.55, -1.2), (-2.5, -2.9)):
        m.box(x, y, 26.5, .55, .55, .95, metal("8c9395"))
    # Eight condensers behind a planted screen at the north end.
    for x in (-6.2, -4.75, -.75, .85):
        for y in (9.85, 11.25):
            m.box(x, y, DECK+.15, .98, 1.02, 1.25, metal("c9cdca"), bottom=False)
            if m.detail:
                m.column(x, y, DECK+1.41, .37, .03, DARK, 10)
    m.box(-2.75, 10.55, DECK, 2.35, 2.5, .22, DARK, bottom=False)
    m.box(-2.4, 8.25, DECK, 8.3, .6, 2.0, HEDGE, bottom=False)
    m.box(1.45, 6.6, DECK, .5, 2.4, 1.9, HEDGE, bottom=False)
    m.quad((-6.9, 4.9, DECK+.05), (1.1, 4.9, DECK+.05), (1.1, 7.8, DECK+.05), (-6.9, 7.8, DECK+.05), turf("72974f"))
    m.box(-6.75, 5.0, DECK, .5, 5.2, .55, HEDGE, bottom=False)
    a = atan2(1, 15.25)
    for x in (-3.5, 1.9):
        m.box(x, -11.35+x*.065, DECK, 4.4, .5, .6, HEDGE, a, bottom=False)
    m.box(6.5, -5.5, DECK, .45, 3.4, .8, HEDGE, bottom=False)
    if m.detail:
        for x, y, w, d in ((-4.8, -9.6, 2.0, .8), (-5.6, -8.3, .8, 1.6), (.1, -9.75, 2.1, .85), (3.6, -9.6, 1.6, .85)):
            m.box(x, y, DECK, w, d, .42, "d9d4c7", bottom=False)
        m.box(-3.9, -8.75, DECK, 1.0, .75, .36, WOOD, bottom=False)
        m.box(1.95, -9.5, DECK, .8, .8, .38, WOOD, bottom=False)
        m.column(-5.35, 6.4, DECK+.05, .75, .7, "d3cfc2", 12)


def build(m):
    shell(m)
    street_fronts(m)
    rear(m)
    rooftop(m)
