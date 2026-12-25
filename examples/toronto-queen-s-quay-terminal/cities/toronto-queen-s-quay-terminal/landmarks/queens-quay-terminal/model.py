"""Queen's Quay Terminal, 207 Queens Quay West, Toronto.

The local frame has the clock tower and Queens Quay on the negative Y side,
the harbour slip to the east on negative X, and the lake on positive Y.
"""
from math import cos, pi, sin, tau

from art import clear_glass, edges, glass, metal, rectangle, warm, washed

BASE = [(-29.8, -69.5), (30.4, -69.5), (31.1, 59.8), (-30.3, 69.9)]
# The south-east corner is an open colonnade below the third floor.
FOOT = [(-29.8, -69.5), (30.4, -69.5), (31.1, 59.8), (-12.4, 67), (-12.4, 55.8), (-30.25, 55.8)]
LOT = [(-36, -76), (35.2, -76), (35.2, 63.4), (32.8, 65.4), (-11.4, 72.8), (-36, 72.8)]

PLACE = dict(name="Queen's Quay Terminal", at=[-79.38059976, 43.63879495], angle=197,
             group="attraction", view=[0, -6, 17, 17.55, 57, 122],
             anchor=[.4, -66.8, 47], detail=125, replace=[BASE],
             lot=dict(ground=LOT, surface="plaza"))

CONCRETE = "cfbe9e"
RIB = "d9caad"
EDGE = "e2d5bb"
SHADE = "ab9c80"
PANE = glass("587f84")
SLIM = glass("3f565d")
ROOM = warm("a99a78")
FRAME = metal("33564e")
ORIEL = metal("3d5f55")
AQUA = "b9dccb"
AQUA_EDGE = "d0eadf"
AQUA_GLASS = glass("86b3ab")
CANOPY = glass("93bfae")
RAIL = clear_glass("a9d8cf")
ROOF = "c9bfac"
PALE = "dcdcd6"
CHARCOAL = "43474a"
SEDUM = "87905c"
GARDEN = "66804e"
DARK = metal("25292b")
TIMBER = "9a6540"

SOFFIT = 8.82
EAVE = 31.2
DECK = 30.3
TOP = 42.9
PITCH = 3.62


def floor(k):
    """Sill level of the windows on storey k, counted from one at street level."""
    return 5.2 + (k-2)*PITCH + .78


def occupied(face, bay, k):
    """The same few rooms at both detail levels."""
    return (face*17 + bay*29 + k*13 + bay*k*7 + bay*bay*3) % 31 < 5


def pane(m, wall, s, z, w, h, tint, out, face, bay, k, bars=()):
    wall.panel(s, z, w, h, ROOM if occupied(face, bay, k) else tint, out)
    if m.detail:
        for t in bars:
            wall.panel(s+t*w, z, .13, h, FRAME, out+.04)


def slab(m, x0, y0, x1, y1, z, h, tint, top=None):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, h, tint, top=top, bottom=False)


def flat(m, x0, y0, x1, y1, z, tint):
    m.quad((x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z), tint)


def warehouse(m):
    m.prism(FOOT, 0, SOFFIT, CONCRETE, cap=False)
    m.prism(BASE, SOFFIT, EAVE, CONCRETE, cap=False)
    under = [(-30.25, 55.8), (-12.4, 55.8), (-12.4, 67), (-30.3, 69.9)]
    m.cap(under[::-1], SOFFIT, SHADE)
    inner = [(-29.25, -68.95), (29.85, -68.95), (30.5, 59.3), (-29.7, 69.25)]
    m.cap(BASE, EAVE, EDGE, [inner[::-1]])
    m.sides(inner[::-1], DECK, inner[::-1], EAVE, CONCRETE)
    m.cap(inner, DECK, ROOF)
    for x, y in ((-29.5, 58.2), (-29.5, 63.65), (-29.5, 68.95), (-24.25, 68.05), (-18.2, 67.1)):
        slab(m, x-.75, y-.75, x+.75, y+.75, 0, SOFFIT, RIB, False)
    # Shopfronts set back behind the colonnade.
    for wall, n in ((m.wall((-12.4, 67), (-12.4, 55.8)), 2), (m.wall((-12.4, 55.8), (-30.25, 55.8)), 3)):
        for i in range(n):
            wall.panel((i+.5)*wall.length/n, .5, wall.length/n-1.1, 6.6, SLIM, .07)
    north, west, south, east = m.walls(BASE)

    # Slightly raised blank piers bracket the old street front.
    for x0, x1 in ((-29.85, -25.7), (26.4, 30.45)):
        slab(m, x0, -70.25, x1, -63.4, 0, 32, CONCRETE, EDGE)

    # North: four pairs of small industrial windows on each side of the tower.
    for i in range(8):
        x = (-22.7+i*5.55) if i < 4 else (6.75+(i-4)*5.55)
        s = x+29.8
        for k in range(2, 9):
            for j, t in enumerate((-.83, .83)):
                pane(m, north, s+t, floor(k), 1.42, 2.1, SLIM, .07, 0, i*2+j, k, (0,))
        if m.detail:
            north.panel(s, 1.1, 3.3, 3.1, SLIM, .07)
            for k in range(2, 9):
                north.panel(s, floor(k)-.2, 3.4, .17, EDGE, .1)
            for t in (-2.62, 2.62):
                north.box(s+t, 0, .5, .5, EAVE+.18, RIB, .1)

    # Long sides: 21 wide bays between square corners.
    for face, wall, count, low, high in ((1, west, 21, 6.7, 6.6), (2, south, 9, 3.6, 3.6),
                                         (3, east, 21, 7, 6.4)):
        step = (wall.length-low-high)/count
        for i in range(count):
            s = low+(i+.5)*step
            x, y = wall.xy(s)
            canopied = face == 3 or (face == 1 and y > 26) or (face == 2 and x > -11)
            oriel = face == 3 and (count-1-i) % 3 == 1
            colonnade = face == 2 and x < -11
            for k in range(3 if canopied or colonnade else 2, 9):
                if oriel and k in (5, 6, 7):
                    continue
                pane(m, wall, s, floor(k), step-1.45, 2.24, PANE, .07, face, i, k, (-.24, .24))
            if not (canopied or colonnade):
                wall.panel(s, .5, step-1.45, 3.9, SLIM, .07)
            if m.detail:
                for k in range(3, 9):
                    if not (oriel and k in (5, 6, 7)):
                        wall.panel(s, floor(k)-.2, step-1.3, .17, EDGE, .1)
            if oriel:
                # Dark green glazed boxes replace three ordinary storeys.
                z = floor(5)-.72
                wall.box(s, z, step-.7, 1.1, 3*PITCH-.1, ORIEL, .5)
                for k in (5, 6, 7):
                    pane(m, wall, s, floor(k)-.05, step-1.3, 2.28, PANE, 1.1, face, i, k, (-.24, .24))
        if m.detail:
            for i in range(count+1):
                s = low+i*step
                bottom = SOFFIT if face == 3 and s < 13 or face == 2 and s > 44 else 0
                wall.box(s, bottom, 1, .55, EAVE+.3-bottom, RIB, .08)
        if face != 2:
            # Slender paired slots at the building corners.
            for s in ((low/2, wall.length-high/2)):
                for t in (-.85, .85):
                    for k in range(3, 9):
                        wall.panel(s+t, floor(k), .62, 2.5, SLIM, .07 if -62 < wall.xy(s)[1] else .16)
    # Planted strips on the setback roof.
    flat(m, -29, -62, -27.6, 65, DECK+.06, SEDUM)
    flat(m, -24, -68.2, -5, -61.6, DECK+.06, SEDUM)
    flat(m, 6, -68.2, 25, -62.3, DECK+.06, SEDUM)
    if m.detail:
        for x in (-19, -13, 12, 18):
            m.quad((x, -68.2, DECK+.1), (x+.7, -68.2, DECK+.1), (x+4, -62.3, DECK+.1),
                   (x+3.3, -62.3, DECK+.1), EDGE)


def dial(m, wall, s, z, r):
    n = 28 if m.detail else 12

    def at(a, d, out):
        return wall.pt(s+d*sin(a), z+d*cos(a), out)
    for i in range(n):
        a, b = -tau*i/n, -tau*(i+1)/n
        m.tri(at(0, 0, .16), at(a, r, .16), at(b, r, .16), washed("f1ead6"))
        m.quad(at(a, r, .2), at(a, r*1.13, .2), at(b, r*1.13, .2), at(b, r, .2), DARK)

    def hand(a, near, far, w):
        u, v = cos(a)*w, sin(a)*w
        def p(d, k):
            return wall.pt(s+d*sin(a)+k*u, z+d*cos(a)-k*v, .24)
        m.quad(p(near, -1), p(near, 1), p(far, 1), p(far, -1), DARK)
    if m.detail:
        for i in range(12):
            hand(tau*i/12, r*.74, r*.93, r*.045)
    hand(tau*10.16/12, -r*.12, r*.5, r*.06)
    hand(tau*10/60, -r*.12, r*.76, r*.045)


def tower(m):
    x, y = .35, -66.8
    slab(m, x-3.15, y-3.2, x+3.15, y+3.2, 0, 45.1, CONCRETE, SHADE)
    for u in (-1, 1):
        for v in (-1, 1):
            m.box(x+u*2.75, y+v*2.8, 0, 1.4, 1.4, 45.6, RIB, top=EDGE, bottom=False)
    for i, wall in enumerate(m.walls(rectangle(x, y, 6.3, 6.4))):
        s = wall.length/2
        wall.box(s, 45.1, 3.8, .7, .9, EDGE, -.2)
        dial(m, wall, s, 41.6, 1.42)
        for t in (-1.05, 0, 1.05):
            wall.panel(s+t, 33.4, .5, 4.7 if t else 5.2, SLIM, .1)
        if m.detail:
            for t in (-1.58, -.53, .53, 1.58):
                wall.box(s+t, 32.5, .26, .3, 6.6, RIB, .1)
        if i == 0:
            for k in range(3, 9):
                for t in (-.75, .75):
                    wall.panel(s+t, floor(k), .72, 2.3, SLIM, .1)
            if m.detail:
                for t in (-1.5, 0, 1.5):
                    wall.box(s+t, 5.6, .3, .35, 26.7, RIB, .1)
            wall.panel(s, .1, 3.3, 3.7, warm("a8936a"), .1)
        m.light(*wall.xy(s, 1.6), 39.5, 6, "ffd79c")
    # Plain red and white bands. No emblem.
    m.beam((x, y, 45), (x, y, 56.3), .13, metal("d6d9d8"), 6 if m.detail else 4)
    for a, b, tint in ((0, 1.05, "bf3531"), (1.05, 3.15, "f0efea"), (3.15, 4.2, "bf3531")):
        for flip in (0, 1):
            p = [(x+.13+a, y+a*.1, 53.7), (x+.13+b, y+b*.1, 53.7),
                 (x+.13+b, y+b*.1, 56), (x+.13+a, y+a*.1, 56)]
            m.quad(*(p[::-1] if flip else p), tint)


def penthouse(m):
    ring = [(-25.2, -60.2), (-10.8, -60.2), (-10.8, -54.3), (7.2, -54.3), (7.2, -60.3), (19.2, -60.3),
            (18.7, 50.4), (17.1, 54), (13.2, 55.7), (2.75, 55.7), (2.75, 43.7), (8.8, 43.7),
            (9.1, -42.3), (-14.9, -42.2), (-15.3, 51.8), (-9.3, 51.8), (-9.3, 63.8), (-20.3, 63.9),
            (-24, 61.8), (-25.3, 58.4)]
    m.prism(ring, DECK, TOP, AQUA, ROOF)
    walls = m.walls(ring)

    def windows(wall, face, count, width, floors=4, low=0, high=0):
        step = (wall.length-low-high)/count
        for i in range(count):
            for k in range(floors):
                pane(m, wall, low+(i+.5)*step, DECK+.7+k*3.08, width, 2.05, AQUA_GLASS, .07,
                     face, i, k, (0,))
    # Walls 5 and 19 are the long west and east fronts.
    for face, index in ((4, 5), (5, 19)):
        wall = walls[index]
        step = wall.length/10
        for i in range(10):
            s = (i+.5)*step
            # Each glazed bay steps outward as it goes down.
            tiers = ((0, 2.35), (1, 1.8), (2, 1.2), (3, .65)) if m.detail else ((0, 2.1), (2, .95))
            for k, reach in tiers:
                tall = 3 if m.detail else 6.1
                wall.box(s-1.7, DECK+k*3.08, 4.7, reach, tall, AQUA, reach/2, AQUA_EDGE)
            for k in range(4):
                reach = (2.35, 1.8, 1.2, .65)[k] if m.detail else (2.1, 2.1, .95, .95)[k]
                pane(m, wall, s-1.7, DECK+.55+k*3.08, 4.2, 2.25, AQUA_GLASS, reach+.05, face, i*2, k,
                     (-.25, 0, .25))
                pane(m, wall, s+3.1, DECK+.55+k*3.08, 3.1, 2.25, AQUA_GLASS, .07, face, i*2+1, k, (0,))
                if k:
                    if m.detail:
                        wall.box(s+3.1, DECK+k*3.08-.1, 3.3, 1.75, .2, EDGE, .87)
                        wall.panel(s+3.1, DECK+k*3.08+.1, 3.3, .95, RAIL, 1.74)
                    else:
                        wall.panel(s+3.1, DECK+k*3.08-.1, 3.3, .3, EDGE, .3)
    windows(walls[0], 6, 3, 3)
    windows(walls[4], 7, 3, 2.6)
    # Rounded lakefront ends with small balconies.
    windows(walls[8], 8, 3, 2.7)
    windows(walls[16], 9, 3, 2.9)
    for i in (6, 7, 17, 18):
        windows(walls[i], 10+i, 1, 2.8)
    if m.detail:
        for k in (1, 2, 3):
            for i in (7, 17, 18):
                wall = walls[i]
                wall.box(wall.length/2, DECK+k*3.08-.1, wall.length*.95, 1.5, .2, EDGE, .75)
                wall.panel(wall.length/2, DECK+k*3.08+.1, wall.length*.95, .95, RAIL, 1.49)
    # Quiet windows around the three roof gardens.
    windows(walls[11], 30, 18, 2.6, low=1)
    windows(walls[13], 31, 18, 2.6, low=1)
    windows(walls[12], 32, 4, 3.6)

    # The black screen behind the clock tower.
    slab(m, -10.8, -58.4, 7.2, -54.3, DECK, 11.4, DARK, CHARCOAL)
    # Two cross wings divide the garden into three courts.
    for y0, y1, face in ((-10.3, -8.3, 33), (19.7, 21.8, 34)):
        slab(m, -15.1, y0, 9, y1, DECK, 12.1, AQUA, EDGE)
        for wall in (m.wall((-15.1, y0), (9, y0)), m.wall((9, y1), (-15.1, y1))):
            windows(wall, face, 5, 3.4)
    # A lower glass roof closes the south court.
    p = [(-9.3, 45.4), (2.8, 45.4), (2.8, 60.2), (-9.3, 60.2)]
    m.prism(p[:], DECK, 36.6, CANOPY, cap=False)
    m.quad((-9.3, 52.3, 40.9), (2.8, 52.3, 40.9), (2.8, 60.2, 36.6), (-9.3, 60.2, 36.6), CANOPY)
    slab(m, -9.3, 45.4, 2.8, 52.3, 36.6, 4.3, AQUA, PALE)
    if m.detail:
        for i in range(7):
            x = -9.2+i*1.98
            m.beam((x, 52.3, 40.95), (x, 60.2, 36.65), .07, AQUA_EDGE, 3)
            slab(m, x-.06, 60.18, x+.06, 60.3, DECK, 6.3, AQUA_EDGE)
        for t in (.33, .67):
            y, z = 52.3+7.9*t, 40.95-4.3*t
            m.beam((-9.3, y, z), (2.8, y, z), .06, AQUA_EDGE, 3)


def courts(m):
    for y0, y1 in ((-42.1, -10.4), (-8.2, 19.6), (21.9, 45.3)):
        flat(m, -14.9, y0, 8.8, y1, DECK+.07, GARDEN)
        flat(m, -14.9, y0, -11.7, y1, DECK+.1, ROOF)
    # Skylights over the public atriums below, placed from the survey courts by eye.
    for x, y in ((-6.3, -32), (3.2, -32), (-6.3, -20), (3.2, -20), (-7, 29), (2.5, 29), (-2.4, 38)):
        lo, hi = rectangle(x, y, 6.4, 5.8), rectangle(x, y, 2.8, 2.4)
        m.prism(lo, DECK+.1, DECK+1.9, glass("a9bdb9"), roof=hi)
        if m.detail:
            for a, b in zip(lo, hi):
                m.beam((*a, DECK+.12), (*b, DECK+1.94), .1, "efeee7", 3)
            for ring, z in ((lo, DECK+.16), (hi, DECK+1.95)):
                m.edge(ring, z, .1, "efeee7", 3)
            for (a, b), (c, d) in zip(edges(lo), edges(hi)):
                m.beam((*[(u+v)/2 for u, v in zip(a, b)], DECK+.12),
                       (*[(u+v)/2 for u, v in zip(c, d)], DECK+1.94), .07, "efeee7", 3)
    # Raised timber walk through the middle garden.
    slab(m, -2.7, -8.3, -1.1, 19.7, 33.1, .25, TIMBER)
    if m.detail:
        for x in (-2.65, -1.15):
            m.beam((x, -8.3, 34.3), (x, 19.7, 34.3), .06, TIMBER, 3)
            for i in range(8):
                y = -7.5+i*3.7
                m.beam((x, y, 33.3), (x, y, 34.3), .05, TIMBER, 3)
    for i, (x, y) in enumerate(((-9.7, -38.5), (-1.5, -26), (6.8, -37), (7, -14), (4, -4), (6.4, 3),
                                (3.4, 10), (6.7, 16), (-9.6, 23.8), (7, 34.6), (6, 42.5), (-10, 41))):
        m.tree(x, y, DECK, 3.1+(i*7 % 5)*.35)


def rooftop(m):
    # Tinted sections of the membrane follow the overhead comparison.
    flat(m, -25, -41.5, -15.1, -23, TOP+.05, CHARCOAL)
    flat(m, 9.2, -37, 18.9, -4, TOP+.05, PALE)
    # Six surveyed penthouses. Their individual heights are estimates.
    for x0, y0, x1, y1, h in ((-.9, -42.3, 4.1, -37.3, 2.4), (-4.9, -42.2, -.9, -38.2, 1.6),
                              (9, -8.3, 14, -2.3, 2.6), (8.9, 21.7, 13.9, 27.7, 2.6),
                              (-20, -16.1, -15, -10.2, 2.7), (-20.1, 13.8, -15.1, 19.8, 2.7)):
        z = DECK if x0 > -5 and x1 < 5 else TOP
        slab(m, x0, y0, x1, y1, z, TOP+h-z, "bfae98", ROOF)
    if m.detail:
        units = ((-20, -51, 2.6, 1.7), (-12, -52, 1.7, 1.7), (-5, -49, 3.1, 1.5), (3, -47, 1.8, 1.2),
                 (11, -50, 1.4, 1.4), (14.5, -28, 1.5, 1.3), (12.2, -21, 1.8, 1.1), (15.4, 8, 2.8, 1.7),
                 (12, 14, 2.2, 1.5), (16, 34, 1.7, 2.4), (13, 41, 3.6, 1.4), (11.5, 47, 2, 2),
                 (-20, -31, 1.2, 1.2), (-19, 1, 1.5, 1.2), (-21, 26, 2.8, 1.7), (-20, 43, 1.6, 1.6))
        for i, (x, y, w, d) in enumerate(units):
            m.box(x, y, TOP, w, d, .7+(i*3 % 4)*.2, "aeb2ae", top="c7cac5", bottom=False)
        for x0, y0, x1, y1 in ((11, 31, 11.6, 50), (14, 36, 14.6, 49), (11, 36, 16, 36.6)):
            slab(m, x0, y0, x1, y1, TOP, .5, metal("b8bdba"))


def lean_to(m, a, b, reach, face, ends=True, high=8.55, low=4.9):
    """A sloping glass gallery along the promenade."""
    wall = m.wall(a, b)
    n = max(1, round(wall.length/6))
    m.quad(wall.pt(0, low, reach), wall.pt(wall.length, low, reach),
           wall.pt(wall.length, high, .1), wall.pt(0, high, .1), CANOPY)
    m.quad(wall.pt(0, 0, reach), wall.pt(wall.length, 0, reach),
           wall.pt(wall.length, low, reach), wall.pt(0, low, reach), SLIM)
    if ends:
        for s, turn in ((0, 1), (wall.length, 0)):
            p = [wall.pt(s, 0, .1), wall.pt(s, 0, reach), wall.pt(s, low, reach), wall.pt(s, high, .1)]
            m.quad(*(p if turn else p[::-1]), CANOPY)
    step = wall.length/n
    for i in range(n):
        s = (i+.5)*step
        if (i*5+face*3) % 7 < 3:
            wall.panel(s, .5, step-1, 2.9, ROOM, reach+.05)
    if m.detail:
        wall.box(wall.length/2, low-.12, wall.length, .22, .26, FRAME, reach)
        wall.box(wall.length/2, 3.5, wall.length, .16, .16, FRAME, reach+.04)
        for i in range(2*n+1):
            s = i*step/2
            m.beam(wall.pt(s, low+.06, reach), wall.pt(s, high+.06, .1), .08, AQUA_EDGE, 3)
            wall.box(s, 0, .17, .17, low, FRAME, reach+.04)
        for t in (.33, .67):
            m.beam(wall.pt(0, low+(high-low)*t+.05, reach*(1-t)),
                   wall.pt(wall.length, low+(high-low)*t+.05, reach*(1-t)), .05, AQUA_EDGE, 3)
    for i in range(0, n, 3):
        m.light(*wall.xy((i+.5)*step, reach+1), 2.5, 6.5, "ffcf94")


def galleries(m):
    # East promenade. The surveyed ranges are followed by an estimated north return.
    lean_to(m, (-30.2, 52), (-30.1, 9.2), 4.45, 1)
    lean_to(m, (-30, -7.4), (-29.8, -64), 4.45, 2)
    # Low entrance between the two ranges.
    lean_to(m, (-30.1, 9.2), (-30, -7.4), 3, 3, False, 6.3, 4)
    # Quarter-round glass at the north-east entrance.
    n = 8 if m.detail else 4
    arc = [(-29.8-4.45*cos(pi/2*i/n), -64-4.45*sin(pi/2*i/n)) for i in range(n+1)]
    for a, b in zip(arc, arc[1:]):
        m.quad((*a, 0), (*b, 0), (*b, 4.9), (*a, 4.9), CANOPY)
        m.tri((*a, 4.9), (*b, 4.9), (-29.85, -64, 8.55), CANOPY)
        if m.detail:
            m.beam((*a, 0), (*a, 4.9), .08, FRAME, 3)
            m.beam((*a, 4.95), (-29.85, -64, 8.6), .07, AQUA_EDGE, 3)
    # South-west galleries meet at a rounded corner.
    lean_to(m, (30.9, 26.4), (31.1, 59.6), 3.6, 4)
    lean_to(m, (30.6, 59.9), (-11.4, 66.8), 3.7, 5)
    corner = [(34.7, 59.6), (34.5, 61.7), (33.3, 62.9), (31.2, 63.55)]
    for a, b in zip(corner, corner[1:]):
        m.quad((*a, 0), (*b, 0), (*b, 4.9), (*a, 4.9), CANOPY)
        m.tri((*a, 4.9), (*b, 4.9), (31, 59.75, 8.55), CANOPY)
    # Small estimated glass covers mark the street and drive entrances.
    for x0, y0, x1, y1 in ((-7.2, -74.8, 7.9, -70.2), (30.9, -34, 34.3, -28.6)):
        slab(m, x0, y0, x1, y1, 4.4, .2, CANOPY)
        if m.detail:
            m.edge([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], 4.6, .12, FRAME, 4)
            for x in ((x0+.4, x1-.4) if x0 < 0 else (x1-.4,)):
                for y in ((y0+.4,) if x0 < 0 else (y0+.4, y1-.4)):
                    m.column(x, y, 0, .15, 4.4, FRAME, 6, cap=False)


def build(m):
    warehouse(m)
    tower(m)
    penthouse(m)
    courts(m)
    rooftop(m)
    galleries(m)
