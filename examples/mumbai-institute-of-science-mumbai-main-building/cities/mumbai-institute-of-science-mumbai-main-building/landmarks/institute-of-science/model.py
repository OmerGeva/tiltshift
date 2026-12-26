"""Institute of Science, Mumbai: George Wittet's connected range of 1920.

The origin is the middle of the entrance pavilion. Madam Cama Road is on the
negative Y side. The west wing bends north along an arc. The south wing runs
east to the domed hall, and the east wing turns up M.G. Road from there. Plan
sizes are approximate and all heights are estimates.
"""
from math import cos, pi, radians, sin

from art import ashlar, glass, leaf, metal, rectangle, warm

# South wing: street line, then depth. West wing: one arc around CX, CY.
SA, SB, DEPTH = (9.2, -7.1), (78.4, -3.1), 13.4
CX, CY, OUTER, INNER = 4.0, 63.3, 71.4, 58.6
START, END = 200.6, 259.3
SOUTH_BAYS, WEST_BAYS = 16, 17
_l = ((SB[0] - SA[0]) ** 2 + (SB[1] - SA[1]) ** 2) ** .5
UX, UY = (SB[0] - SA[0]) / _l, (SB[1] - SA[1]) / _l


def south(s, d):
    """A point s metres east along the south wing and d metres behind its front."""
    return SA[0] + s * UX - d * UY, SA[1] + s * UY + d * UX


def arc(r, i, n=WEST_BAYS):
    a = radians(START + (END - START) * i / n)
    return CX + r * cos(a), CY + r * sin(a)


def west(r0, r1):
    return ([arc(r1, i) for i in range(WEST_BAYS + 1)] +
            [arc(r0, i) for i in range(WEST_BAYS, -1, -1)])


# East wing: its road face runs north from EA. The hall is a drum around HX, HY.
EA, EL, ED, EAST_BAYS = (94.0, 32.4), 52.6, 13.8, 12
EX, EY = -.568, .823
HX, HY, HR, AXIS = 97.0, 11.0, 12.0, radians(-23)


def east(s, d):
    """A point s metres north along the east wing and d metres behind its front."""
    return EA[0] + s * EX - d * EY, EA[1] + s * EY + d * EX


def hall(u, v):
    """A point u metres out from the hall's centre toward the circle, v to the left."""
    return HX + u * cos(AXIS) - v * sin(AXIS), HY + u * sin(AXIS) + v * cos(AXIS)


BLOCKS = [[south(s, d) for s, d in ((68.6, -1.2), (77.6, -1.2), (77.6, 14.2), (68.6, 14.2))],
          [east(s, d) for s, d in ((-8.4, -1.0), (.4, -1.0), (.4, 14.6), (-8.4, 14.6))]]
GARDEN = 2.6                      # planted strip in front of the arcades
STEPS = -11.3

PLACE = dict(
    name="Institute of Science",
    at=[72.83044796, 18.92600877],
    angle=-15.5,
    group="attraction",
    view=[24, 16, 8, 18.2, 56, -6],
    detail=60,
    replace=[
        [[-9.5, -8], [9.5, -8], [9.5, 7.8], [-9.5, 7.8]],
        [south(0, 0), south(_l, 0), south(_l, DEPTH), south(0, DEPTH)],
        west(INNER, OUTER),
        *BLOCKS,
        [east(0, 0), east(EL, 0), east(EL, ED), east(0, ED)],
        [(HX + HR * cos(pi * i / 10), HY + HR * sin(pi * i / 10)) for i in range(20)],
        [hall(8, -5.8), hall(18.6, -5.8), hall(18.6, 5.8), hall(8, 5.8)],
    ],
    lot=dict(surface="plaza", ground=(
        [arc(OUTER + GARDEN + .5, max(i, -.1)) for i in range(-1, WEST_BAYS)] +
        [(-10.6, -9.2), (-7.6, STEPS - .5), (7.6, STEPS - .5), (10.6, -9.8),
         south(_l - 1, -GARDEN - .5), south(77.9, -2), hall(9, -11), hall(14, -7), hall(21.5, -6.6),
         hall(21.5, 6.6), hall(14, 7), hall(9, 11), east(-8.9, -2), east(EL + .6, -1.5), east(EL + .6, ED + 1),
         east(-9, 15.4), (84.6, 15.6), south(76, 15), south(68, 15), south(1.5, DEPTH + 1),
         (9.6, 9), (-9.6, 9)] +
        [arc(INNER - 1, max(i, -.1)) for i in range(WEST_BAYS - 1, -2, -1)])),
)

STONE = ashlar("c6a579")          # yellow Kharodi basalt
PALE = "d3b88f"
WORN = "94806a"                   # rain-darkened cornices
SHADE = "6a5641"
JOINT = "a88a63"
VOID = "2c2925"
PANE = glass("3a4247")
LAMP = warm("3a4247")
WOOD = "6b3f2d"
ROOF = "aaa59a"
ROOF2 = "a39682"
IRON = metal("33332f")
GREEN = leaf("4f6f3c")

GRADE, LEDGE, RAIL1 = .75, 6.2, 7.25
MAIN, SCREEN, UPPER, LINTEL = 9.7, 9.7, 12.05, 13.35
CORNICE, DECK, TOP = 14.75, 14.95, 16.05
ATTIC, CROWN, PEAK, MAST = 14.95, 18.05, 19.2, 24.0


def occupied(i, floor, face):
    """A few rooms lit at night, the same ones at both detail levels."""
    return (i * 7 + floor * 5 + face * 11 + i * i * 3) % 13 < 2


def course(m, w, s, z, width, depth, h, tint, out=0):
    """A long band. From afar only its front, top and underside are drawn."""
    if m.detail:
        w.box(s, z, width, depth, h, tint, out)
        return
    f, b = out + depth / 2, out - depth / 2
    l, r = s - width / 2, s + width / 2
    w.panel(s, z, width, h, tint, f)
    m.quad(w.pt(l, z + h, f), w.pt(r, z + h, f), w.pt(r, z + h, b), w.pt(l, z + h, b), tint)
    if z >= DECK:
        m.quad(w.pt(r, z, b), w.pt(l, z, b), w.pt(l, z + h, b), w.pt(r, z + h, b), tint)


def balustrade(m, w, a, b, z, h, out, pedestal=.0, tint=PALE, count=None):
    s, length = (a + b) / 2, b - a
    if not m.detail:
        w.panel(s, z, length, h, tint, out + .12)
        return
    w.box(s, z, length, .3, .16, WORN, out)
    w.box(s, z + h - .18, length, .34, .18, tint, out)
    for i in range(count or max(2, round(length / .5))):
        n = count or max(2, round(length / .5))
        w.box(a + length * (i + .5) / n, z + .16, .17, .17, h - .34, tint, out, top=False)


def arched_opening(m, w, s, z, width, h, a, b, top, tint, reveal=.55, back=VOID, n=6):
    """Wall from a to b with a round-headed opening cut through it."""
    r = width / 2
    spring = z + h - r
    w.panel((a + s - r) / 2, z, s - r - a, top - z, tint, 0)
    w.panel((s + r + b) / 2, z, b - s - r, top - z, tint, 0)
    pts = [(s + r * cos(pi * i / n), spring + r * sin(pi * i / n)) for i in range(n + 1)]
    for (p, u), (q, v) in zip(pts, pts[1:]):
        m.quad(w.pt(q, v), w.pt(p, u), w.pt(p, top), w.pt(q, top), tint)
        m.quad(w.pt(p, u), w.pt(q, v), w.pt(q, v, -reveal), w.pt(p, u, -reveal), SHADE)
    for e, f in ((s - r, 0), (s + r, 1)):
        p = [w.pt(e, z), w.pt(e, z, -reveal), w.pt(e, spring, -reveal), w.pt(e, spring)]
        m.quad(*(p if not f else p[::-1]), SHADE)
    w.panel(s, z, width + .02, h, back, -reveal)
    m.quad(w.pt(s - r, z), w.pt(s + r, z), w.pt(s + r, z, -reveal), w.pt(s - r, z, -reveal), SHADE)


def street_bay(m, a, b, i, face):
    """Arcade, balustraded gallery, pierced parapet and low upper gallery."""
    w = m.wall(a, b)
    c, L = w.length / 2, w.length
    pier = 1.42                    # gap between neighbouring openings
    o = L - pier
    lamp1, lamp2 = occupied(i, 1, face), occupied(i, 2, face)
    if not m.detail:
        w.panel(c, 0, L, LEDGE, STONE, 0)
        w.arch(c, GRADE, 2.75, 4.35, VOID, .05, 4)
        w.panel(c, LEDGE, L, LINTEL + 1.4 - LEDGE, STONE, 0)
        w.panel(c, RAIL1, o, MAIN - RAIL1, VOID, .05)
        w.panel(c, LEDGE + .1, o, RAIL1 - LEDGE - .1, PALE, .05)
        w.panel(c, UPPER, o, LINTEL - UPPER, VOID, .05)
        w.panel(c, SCREEN + .75, 1.7, .85, SHADE, .05)
        # Occupied rooms keep the same small panes as in the close view.
        if lamp1:
            w.panel(c, RAIL1 + .1, 1.15, 1.9, LAMP, .09)
        if lamp2:
            w.panel(c, UPPER + .15, 1.15, .9, LAMP, .09)
        w.panel(0, LEDGE, .95, LINTEL + .1 - LEDGE, PALE, .16)
        return
    arched_opening(m, w, c, GRADE, 2.75, 4.35, 0, L, LEDGE - .3, STONE)
    w.panel(c, 0, L, GRADE, WORN, .06)
    w.box(c, 4.95, .42, .3, .85, PALE, .1)
    for s in (c - 1.62, c + 1.62):
        w.box(s, 3.55, .5, .14, .22, PALE, .05)
    # The galleries are real recesses between stone piers.
    back = -.7
    for z, top in ((LEDGE, MAIN), (UPPER, LINTEL)):
        w.panel(c, z, o, top - z, VOID, back)
        for e, f in ((pier / 2, 0), (L - pier / 2, 1)):
            p = [w.pt(e, z), w.pt(e, z, back), w.pt(e, top, back), w.pt(e, top)]
            m.quad(*(p if not f else p[::-1]), SHADE)
    m.quad(w.pt(pier / 2, UPPER, back), w.pt(pier / 2, UPPER), w.pt(L - pier / 2, UPPER),
           w.pt(L - pier / 2, UPPER, back), PALE)
    w.panel(c, RAIL1 - .4, 1.15, 2.3, LAMP if lamp1 else PANE, back + .06)
    w.panel(c, UPPER + .15, 1.15, .9, LAMP if lamp2 else PANE, back + .06)
    balustrade(m, w, pier / 2, L - pier / 2, LEDGE + .05, RAIL1 - LEDGE - .05, -.2, count=6)
    for s in (pier / 4, L - pier / 4):
        w.panel(s, LEDGE - .3, pier / 2, LINTEL + 1.7 - LEDGE, STONE, 0)
    w.panel(c, LINTEL, o, 1.4, STONE, 0)
    w.panel(c, SCREEN, o, UPPER - SCREEN, STONE, 0)
    # Pierced stone parapet: three dark grilles crossed by a small lattice.
    w.panel(c, SCREEN + .6, 2.15, 1.05, PALE, .05)
    for d in (-.68, 0, .68):
        w.panel(c + d, SCREEN + .72, .54, .8, SHADE, .08)
        w.panel(c + d, SCREEN + .72, .07, .8, PALE, .11)
        w.panel(c + d, SCREEN + 1.08, .54, .07, PALE, .11)
    w.box(c, SCREEN + .02, o, .3, .14, PALE, .05)
    w.box(c, UPPER - .16, o, .34, .16, PALE, .05)
    # Half of each paired pilaster belongs to its neighbour.
    w.box(0, LEDGE, .95, .34, LINTEL + .1 - LEDGE, STONE, .08)
    w.panel(0, LEDGE + 1.1, .55, 4.9, PALE, .28)
    w.box(0, LINTEL - .55, 1.05, .44, .55, PALE, .1)
    for d in (-.3, 0, .3):
        w.panel(d, LINTEL - .47, .09, .38, SHADE, .335)


def street_bands(m, a, b, pedestal=True):
    """Unbroken courses over one straight run of street front."""
    w = m.wall(a, b)
    c, L = w.length / 2, w.length
    if not m.detail:
        course(m, w, c, LEDGE - .3, L, .5, .3, WORN, .1)
        course(m, w, c, CORNICE - .35, L + .1, 1.1, .55, WORN, .25)
        return
    w.box(c, LEDGE - .3, L + .05, .62, .16, WORN, .1)
    w.box(c, LEDGE - .14, L + .1, .9, .14, PALE, .12)
    w.panel(c, LINTEL + .62, L, .1, WORN, .06)
    w.box(c, CORNICE - .4, L + .08, .8, .2, PALE, .1)
    w.box(c, CORNICE - .2, L + .14, 1.5, .4, WORN, .2)


def court_bay(m, a, b, i, face):
    """The garden side is simplified: three rows of tall sashes."""
    w = m.wall(a, b)
    c, L = w.length / 2, w.length
    w.panel(c, 0, L, DECK, STONE, 0)
    for floor, (z, h) in enumerate(((1.6, 3.2), (7.0, 3.0), (11.2, 2.1))):
        on = occupied(i, floor, face)
        if m.detail:
            w.panel(c, z - .15, 1.95, h + .3, PALE, .04)
            w.panel(c, z, 1.6, h, LAMP if on else PANE, .08)
            w.panel(c, z, .08, h, WOOD, .11)
            w.panel(c, z + h * .68, 1.6, .08, WOOD, .11)
        else:
            w.panel(c, z, 1.6, h, LAMP if on else PANE, .06)
    if m.detail:
        w.box(0, 0, .7, .24, LINTEL + .3, STONE, .06)
        w.box(c, LEDGE - .25, L, .24, .25, PALE, .06)
    course(m, w, c, CORNICE - .3, L + .1, .7, .3, WORN, .15)


def parapet(m, w, a, b, pedestals):
    """Balustrade above the cornice, on solid pedestals over the piers."""
    c, L = (a + b) / 2, b - a
    course(m, w, c, DECK, L, .34, TOP - DECK, PALE, -.05)
    if m.detail:
        # Dark gaps between the balusters, cut into one continuous parapet.
        n = max(4, round((L - 1) / .42))
        for i in range(n):
            w.panel(a + .6 + (L - 1.2) * (i + .5) / n, DECK + .25, .17, TOP - DECK - .47, SHADE, .145)
        for s in pedestals:
            w.box(s, DECK, .95, .46, TOP - DECK + .06, STONE, -.05)


def wings(m):
    n = SOUTH_BAYS
    front = [south(_l * i / n, 0) for i in range(n + 1)]
    rear = [south(_l * i / n, DEPTH) for i in range(n + 1)]
    for i in range(n):
        street_bay(m, front[i], front[i + 1], i, 0)
        court_bay(m, rear[i + 1], rear[i], i, 1)
    street_bands(m, front[0], front[-1])
    w = m.wall(front[0], front[-1])
    for i in range(n if m.detail else 1):
        k = _l / n if m.detail else _l
        parapet(m, w, i * k, (i + 1) * k, [i * k])
    m.cap([front[0], front[-1], rear[-1], rear[0]], DECK, ROOF)
    course(m, m.wall(rear[-1], rear[0]), _l / 2, DECK, _l, .3, .5, STONE, -.15)

    n = WEST_BAYS
    out = [arc(OUTER, i) for i in range(n + 1)]
    inn = [arc(INNER, i) for i in range(n + 1)]
    for i in range(n):
        street_bay(m, out[i], out[i + 1], i, 2)
        street_bands(m, out[i], out[i + 1])
        court_bay(m, inn[i + 1], inn[i], i, 3)
        w = m.wall(out[i], out[i + 1])
        parapet(m, w, 0, w.length, [0])
        w = m.wall(inn[i + 1], inn[i])
        course(m, w, w.length / 2, DECK, w.length, .3, .5, STONE, -.15)
        m.quad(*[(*p, DECK) for p in (out[i], out[i + 1], inn[i + 1], inn[i])], ROOF2)
    end_wall(m, inn[0], out[0])


def end_wall(m, a, b):
    w = m.wall(a, b)
    c, L = w.length / 2, w.length
    w.panel(c, 0, L, DECK, STONE, 0)
    w.box(c, CORNICE - .35, L + .3, .7, .55, WORN, .1)
    w.box(c, DECK, L, .34, TOP - DECK, PALE, -.17)
    if m.detail:
        w.box(c, LEDGE - .3, L, .4, .3, PALE, .05)


def oculus(m, w, s, z, r, out, on=False):
    n = 14 if m.detail else 6
    for radius, tint, d in ((r + .32, PALE, .05), (r, LAMP if on else PANE, .1)):
        p = [w.pt(s + radius * cos(2 * pi * i / n), z + radius * sin(2 * pi * i / n), out + d) for i in range(n)]
        for i in range(1, n - 1):
            m.tri(p[0], p[i], p[i + 1], tint)


def tall_window(m, w, s, z, width, h, out, on=False):
    w.panel(s, z - .1, width + .5, h + .35, PALE, out + .04)
    w.panel(s, z, width, h, LAMP if on else PANE, out + .09)
    if m.detail:
        w.panel(s, z, .1, h, WOOD, out + .12)
        w.panel(s, z + h * .66, width, .1, WOOD, out + .12)
        w.box(s, z + h + .3, width + .9, .45, .2, PALE, out + .1)


def pavilion(m):
    """Three entrance arches under a giant Ionic order and a tall attic."""
    F, C, R, X, K = -8.0, -7.25, 7.75, 9.5, 4.45
    LAND = 1.35
    detail = m.detail
    # Main block. The front is stepped: two broad piers and a recessed centre.
    for side in (-1, 1):
        x0, x1 = sorted((side * K, side * X))
        w = m.wall((x0, F), (x1, F))
        c, L = w.length / 2, w.length
        w.panel(c, 0, L, ATTIC, STONE, 0)
        inner = m.wall((x1, F), (x1, C)) if side < 0 else m.wall((x0, C), (x0, F))
        inner.panel(inner.length / 2, LEDGE, inner.length, ATTIC - LEDGE, STONE, 0)
        w.arch(c, 2.35, 1.6, 2.9, PALE, .04, 8 if detail else 4)
        w.arch(c, 2.5, 1.25, 2.55, PANE, .09, 8 if detail else 4)
        tall_window(m, w, c, 7.6, 1.3, 2.35, 0, side > 0)
        oculus(m, w, c, 11.45, .55, 0)
        for s in (.62, L - .62):
            w.box(s, LEDGE + .1, 1.0, .3, 6.5, STONE, .05)
            w.box(s, 12.1, 1.1, .4, .55, PALE, .07)
            if detail:
                w.panel(s, LEDGE + .8, .6, 4.8, PALE, .23)
                for d in (-.33, -.11, .11, .33):
                    w.panel(s + d, 12.17, .1, .4, SHADE, .30)
        if detail:
            for i in range(9):
                z = .85 + i * .56
                for a, b in (((0, L),) if z < 2.3 else ((0, c - .85), (c + .85, L))):
                    w.panel((a + b) / 2, z, b - a, .07, JOINT, .025)
    # Ground floor of the centre stands flush with the piers, under the balcony.
    w = m.wall((-K, F), (K, F))
    w.panel(K, 0, 2 * K, LAND, STONE, 0)
    doors = [K - 2.92, K, K + 2.92]
    cuts = [0, K - 1.46, K + 1.46, 2 * K]
    for i, s in enumerate(doors):
        if detail:
            arched_opening(m, w, s, LAND, 1.95, 3.75, cuts[i], cuts[i + 1], LEDGE, STONE, .5, VOID, 10)
            w.panel(s, LAND + 2.7, 1.95, .14, WOOD, -.42)
            w.arch(s, LAND + 2.84, 1.85, .9, LAMP, -.40, 8)
            for d in (-.86, .86):
                w.panel(s + d, LAND, .16, 2.75, WOOD, -.42)
            for t in (30, 60, 90, 120, 150):
                a = radians(t)
                q = [(s + r * cos(a) + e * sin(a), LAND + 2.775 + r * sin(a) - e * cos(a))
                     for r, e in ((1.1, .035), (1.75, .035), (1.75, -.035), (1.1, -.035))]
                if max(v for _, v in q) < LEDGE and abs(q[1][0] - s) < 1.45:
                    m.quad(*[w.pt(u, v, .025) for u, v in q], JOINT)
            w.box(s, LAND + 3.72, .4, .3, .6, PALE, .05)
        else:
            w.panel((cuts[i] + cuts[i + 1]) / 2, LAND, cuts[i + 1] - cuts[i], LEDGE - LAND, STONE, 0)
            w.arch(s, LAND, 1.95, 3.75, VOID, .05, 5)
            w.arch(s, LAND + 2.84, 1.85, .9, LAMP, .09, 4)
    if detail:
        for s in (K - 1.46, K + 1.46):
            w.panel(s, LAND + 1.0, .62, 1.55, WOOD, .06)   # blank tablets by the doors
    # Balcony on paired brackets.
    m.box(0, F - .35, LEDGE - .3, 2 * K + .3, 1.5, .42, WORN)
    if detail:
        for x in (-4.1, -1.75, -1.15, 1.15, 1.75, 4.1):
            m.box(x, F - .4, LEDGE - .95, .38, .8, .65, PALE)
    up = m.wall((-K, C), (K, C))
    up.panel(K, LEDGE, 2 * K, ATTIC - LEDGE, STONE, 0)
    rail = m.wall((-K, F - .85), (K, F - .85))
    edges = [.15, K - 1.95, K - 1.0, K + 1.0, K + 1.95, 2 * K - .15]
    for a, b in zip(edges[::2], edges[1::2]):
        balustrade(m, rail, a, b, LEDGE + .12, 1.0, 0)
    for x in (-1.47, 1.47):
        m.box(x, F - .4, LEDGE + .12, .98, 1.15, 1.05, STONE)
        m.column(x, F - .02, 7.37, .46, .22, PALE, 12 if detail else 6)
        m.column(x, F - .02, 7.59, .39, 4.6, PALE, 14 if detail else 6, .34, cap=False)
        m.box(x, F - .02, 12.28, .98, .86, .37, PALE)
        if detail:
            for d in (-.42, .42):
                m.beam((x + d, F - .5, 12.32), (x + d, F + .42, 12.32), .19, PALE, 8)
    for i, x in enumerate((-2.92, 0, 2.92)):
        tall_window(m, up, K + x, 7.0, 1.5, 3.0, 0, i == 2)
        oculus(m, up, K + x, 11.45, .55, 0)
    # Entablature breaks forward over the piers.
    for x, width, y in ((-6.98, 5.2, F), (0, 2 * K, F + .3), (6.98, 5.2, F)):
        depth = 1.2
        m.box(x, y + depth / 2 - .15, 12.65, width, depth, 1.5, STONE)
        m.box(x, y + depth / 2 - .25, 13.25, width + .05, depth + .1, .12, WORN)
        m.box(x, y + depth / 2 - .5, 14.15, width + .3, depth + .4, .25, PALE)
        m.box(x, y + depth / 2 - .75, 14.4, width + .7, depth + .9, .5, WORN)
        if detail:
            k = round(width / .42)
            for j in range(k):
                m.box(x - width / 2 + width * (j + .5) / k, y - .4, 13.95, .2, .5, .2, PALE, top=False)
    # Garden side.
    w = m.wall((X, R), (-X, R))
    w.panel(X, 0, 2 * X, ATTIC, STONE, 0)
    for i, s in enumerate((2.6, 6.05, 9.5, 12.95, 16.4)):
        for f, (z, h) in enumerate(((1.6, 3.2), (7.0, 3.0), (11.2, 2.0))):
            tall_window(m, w, s, z, 1.4, h, 0, occupied(i, f, 5))
    w.box(X, LEDGE - .3, 2 * X, .4, .3, PALE, .05)
    w.box(X, 14.35, 2 * X + .5, 1.0, .5, WORN, .1)
    for side in (-1, 1):
        a, b = ((X, F), (X, R)) if side > 0 else ((-X, R), (-X, F))
        w = m.wall(a, b)
        w.panel(w.length / 2, 0, w.length, ATTIC, STONE, 0)
        w.box(w.length / 2, 14.35, w.length, .6, .5, WORN, .1)
    # Attic, with blank panels where the building carries lettering and relief.
    ring = [(-9.0, -7.5), (-4.2, -7.5), (-4.2, -6.9), (4.2, -6.9), (4.2, -7.5), (9.0, -7.5),
            (9.0, 7.2), (-9.0, 7.2)]
    m.prism(ring, ATTIC - .1, CROWN, STONE, ROOF2)
    m.cap(rectangle(0, -.1, 19.0, 15.7), ATTIC - .06, WORN)
    front = m.wall((-9, -7.5), (9, -7.5))
    for s, width, out in ((2.4, 3.1, 0), (9, 7.0, -.6), (15.6, 3.1, 0)):
        front.panel(s, 15.65, width, 1.65, PALE, out + .04)
        front.panel(s, 15.85, width - .4, 1.25, STONE, out + .08)
    if detail:
        for s in (.45, 4.35, 13.65, 17.55):
            front.box(s, 15.1, .5, .2, 2.8, PALE, .04)
    for x, y, a, d in ((-6.6, -7.5, 5.4, .9), (6.6, -7.5, 5.4, .9), (0, -6.9, 8.4, .9), (0, 7.2, 18.6, .8)):
        m.box(x, y, CROWN - .3, a, d, .4, WORN)
    for x in (-9, 9):
        m.box(x, -.15, CROWN - .3, .8, 14.6, .4, WORN)
    z, h = CROWN + .1, PEAK - CROWN - .1
    for a, b, spans in (((-9, -7.35), (-4.2, -7.35), 1), ((-4.2, -6.75), (4.2, -6.75), 3),
                        ((4.2, -7.35), (9, -7.35), 1)):
        w = m.wall(a, b)
        k = w.length / spans
        for i in range(spans):
            balustrade(m, w, i * k + .3, (i + 1) * k - .3, z, h - .06, 0)
            if not detail:
                w.box((i + .5) * k, z, k, .3, h, PALE)
        if detail:
            for i in range(spans + 1):
                w.box(i * k, z, .7, .55, h, STONE)
    for x in (-8.85, 8.85):
        m.box(x, 0, z, .3, 14.6, h, STONE)
    m.box(0, 7.05, z, 18, .3, h, STONE)
    # Broad front steps between low cheek walls.
    n = 7
    for i in range(n if detail else 3):
        k = i if detail else i * 3
        y = STEPS + .1 + k * .36
        rise = LAND * (k + 1) / n
        m.box(0, (y + F) / 2, 0, 12.4 - k * .35, F - y, rise, PALE, bottom=False)
    # Flagpoles, without flags.
    m.beam((0, -5.8, CROWN), (0, -5.8, MAST), .07, "e2ded2", 5, .04)
    m.beam((0, F - .8, LEDGE), (0, F - 1.3, 12.2), .05, "e2ded2", 5)


def road_bay(m, a, b, i):
    """M.G. Road front: arches below, framed windows and a low upper row."""
    w = m.wall(a, b)
    c, L = w.length / 2, w.length
    on1, on2 = occupied(i, 1, 6), occupied(i, 2, 6)
    n = 8 if m.detail else 4
    w.panel(c, 0, L, DECK, STONE, 0)
    if m.detail:
        w.arch(c, GRADE - .1, 2.6, 4.2, PALE, .04, n)
    w.arch(c, GRADE, 2.1, 3.85, VOID, .08, n)
    tall_window(m, w, c, 7.3, 1.4, 2.7, 0, on1)
    for d in (-.85, .85):
        w.panel(c + d, UPPER - .2, 1.0, 1.3, LAMP if on2 and d > 0 else VOID, .06)
    if m.detail:
        w.box(0, LEDGE, .9, .3, LINTEL - LEDGE, STONE, .06)
        w.box(0, LINTEL - .5, 1.0, .4, .5, PALE, .08)
        w.panel(c, SCREEN + 1.25, L - 1, .2, PALE, .05)


def east_wing(m):
    n = EAST_BAYS
    front = [east(EL * i / n, 0) for i in range(n + 1)]
    rear = [east(EL * i / n, ED) for i in range(n + 1)]
    for i in range(n):
        road_bay(m, front[i], front[i + 1], i)
        court_bay(m, rear[i + 1], rear[i], i, 7)
    street_bands(m, front[0], front[-1])
    w, k = m.wall(front[0], front[-1]), EL / n
    for i in range(n if m.detail else 1):
        d = k if m.detail else EL
        parapet(m, w, i * d, (i + 1) * d, [i * d])
    course(m, m.wall(rear[-1], rear[0]), EL / 2, DECK, EL, .3, .5, STONE, -.15)
    m.cap([front[0], front[-1], rear[-1], rear[0]], DECK, ROOF2)
    end_wall(m, front[-1], rear[-1])


def domed_hall(m):
    """The former Cowasji Jehangir Hall, between the south and east wings."""
    detail = m.detail
    k = pi / 10
    for i in range(-10, 10):
        a, b = (( HX + HR * cos(AXIS + k * (i + e)), HY + HR * sin(AXIS + k * (i + e))) for e in (-.5, .5))
        w = m.wall(a, b)
        c, L = w.length / 2, w.length
        if 2 <= abs(i) <= 6:
            street_bay(m, a, b, abs(i) + 3, 8)
        elif abs(i) > 6:
            w.panel(c, 0, L, DECK, STONE, 0)
            w.panel(c, 7.4, 1.5, 3.0, PANE, .06)
        street_bands(m, a, b)
        parapet(m, w, 0, L, [0])
    m.column(HX, HY, DECK - .1, HR, .1, ROOF, 20, phase=AXIS - k / 2)
    dome = [(11.0, 15.0), (10.9, 16.5), (8.6, 18.15), (5.6, 19.55), (2.7, 20.4)]
    m.lathe(HX, HY, dome, "d5d2c8", 28 if detail else 16)
    m.lathe(HX, HY, [(2.45, 20.3), (2.45, 21.4), (2.8, 21.5), (2.8, 21.8), (0, 22.4)], "c9c5b9", 16 if detail else 8)
    # Square stair blocks where the wings meet the drum.
    for n, ring in enumerate(BLOCKS):
        m.prism(ring, 0, 17.0, STONE, ROOF2)
        for (a, b), front in zip(zip(ring, ring[1:] + ring[:1]), (1, 0, 0, 0)):
            w = m.wall(a, b)
            c, L = w.length / 2, w.length
            course(m, w, c, CORNICE - .35, L + .6, .9, .55, WORN, .2)
            course(m, w, c, 17.0, L, .3, 1.0, PALE, -.15)
            course(m, w, c, 18.0, L + .2, .5, .2, WORN, -.1)
            if front:
                w.arch(c, 1.6, 1.5, 3.0, PANE, .06, 8 if detail else 4)
                tall_window(m, w, c, 7.3, 1.5, 2.7, 0, n == 1)
                w.panel(c, UPPER - .1, 1.6, 1.1, PANE, .06)
                course(m, w, c, LEDGE - .3, L + .2, .5, .3, WORN, .1)
                for s in ((.8, L - .8) if detail else ()):
                    w.box(s, LEDGE, 1.1, .3, LINTEL + .4 - LEDGE, STONE, .06)
    # Upper front: two Ionic columns between piers, under a small attic.
    t = AXIS + pi / 2

    def block(u, v, depth, width, z, h, tint):
        m.box(*hall(u, v), z, width, depth, h, tint, t, bottom=False)
    block(11.2, 0, 3.4, 11.0, 0, DECK, STONE)
    face = m.wall(hall(12.9, -5.5), hall(12.9, 5.5))
    face.panel(5.5, 6.9, 6.2, 6.2, VOID, .05)
    for x in (-2, 0, 2):
        face.panel(5.5 + x, 7.0, 1.2, 3.1, LAMP if x == 2 else PANE, .1)
    for v in (-4.25, 4.25):
        block(13.2, v, 1.4, 2.3, 0, 13.1, STONE)
        if detail:
            m.wall(hall(13.9, v - 1), hall(13.9, v + 1)).panel(1, 7.2, 1.3, 5.0, PALE, .03)
    for v in (-1.25, 1.25):
        m.column(*hall(13.4, v), 6.9, .4, 5.8, PALE, 12 if detail else 6, .34, cap=False)
        block(13.4, v, .95, 1.0, 12.7, .4, PALE)
    block(12.6, 0, 3.0, 11.2, 13.1, 1.3, STONE)
    block(12.6, 0, 3.9, 12.0, 14.4, .55, WORN)
    block(12.0, 0, 2.8, 9.4, 14.95, 1.7, STONE)
    block(12.0, 0, 3.2, 9.8, 16.65, .3, WORN)
    face = m.wall(hall(13.4, -4.7), hall(13.4, 4.7))
    face.panel(4.7, 15.2, 6.4, 1.15, PALE, .03)
    # Porch with paired columns and a blank sign panel.
    block(14.4, 0, 1.2, 10.4, 0, 5.2, SHADE)
    face = m.wall(hall(15.0, -3.4), hall(15.0, 3.4))
    face.arch(3.4, .9, 2.4, 3.8, VOID, .04, 8 if detail else 4)
    for v in (-4.7, 4.7):
        block(16.6, v, 3.8, 1.9, 0, 5.2, STONE)
    for v in (-2.5, -1.6, 1.6, 2.5):
        m.column(*hall(17.7, v), .9, .36, 4.0, PALE, 12 if detail else 6, .31, cap=False)
        block(17.7, v, .85, .85, 4.9, .3, PALE)
    block(16.5, 0, 4.1, 11.5, 5.2, 1.0, STONE)
    block(16.5, 0, 4.9, 12.2, 6.2, .45, WORN)
    m.wall(hall(18.55, -3.6), hall(18.55, 3.6)).panel(3.6, 5.35, 7.2, .7, "3f3a33", .05)
    for i in range(5 if detail else 2):
        q = i if detail else i * 4
        block(17.2 - q * .09, 0, 6.0 - q * .5, 7.4, 0, .18 * (q + 1), PALE)
    m.beam((*hall(12, 0), 16.9), (*hall(12, 0), MAST), .07, "e2ded2", 5, .04)


def rooftop(m):
    """Tanks, stair heads and pipework, placed by eye from an oblique photo."""
    def put(s, d, w, l, h, tint):
        x, y = south(s, d)
        m.box(x, y, DECK, w, l, h, tint, .0577, bottom=False)
    put(6.0, 4.2, 2.2, 1.6, .95, "34383a")
    put(6.2, 9.8, 2.0, 1.6, .95, "34383a")
    put(62, 10.2, 3.0, 1.8, 1.0, "3d4142")
    put(35, 10.8, 1.5, 1.5, .9, "8b867a")
    a = radians(243)
    x, y = CX + 63 * cos(a), CY + 63 * sin(a)
    m.box(x, y, DECK, 2.6, 1.7, 1.0, "3d4142", a + pi / 2, bottom=False)
    m.box(4.5, 4.0, CROWN, 3.2, 2.6, 1.0, "8b867a", bottom=False)
    m.box(-5.0, 3.4, CROWN, 1.8, 1.8, .9, "8b867a", bottom=False)
    if m.detail:
        for s in (20, 48):
            p, q = south(s, 1.2), south(s, DEPTH - 1)
            m.beam((*p, DECK + .12), (*q, DECK + .12), .07, "7c786e", 4)


def garden(m):
    """Planting and spear railing between the arcades and the footpath."""
    runs = [(south(_l * i / 16 + (.9 if not i else 0), -GARDEN), south(_l * (i + 1) / 16, -GARDEN), i) for i in range(15)]
    runs += [(arc(OUTER + GARDEN, i), arc(OUTER + GARDEN, i + 1 - (.35 if i == WEST_BAYS - 1 else 0)), i + 20)
             for i in range(WEST_BAYS)]
    for a, b, i in runs:
        w = m.wall(a, b)
        c, L = w.length / 2, w.length
        course(m, w, c, 0, L - .5, .9, .75 + .25 * (i % 3), GREEN, -1.05)
        if m.detail:
            w.box(c, 0, L, .3, .4, PALE)
            for z in (.75, 1.9):
                w.panel(c, z, L, .07, IRON, .03)
            for k in range(9):
                w.panel(L * (k + .5) / 9, .4, .06, 1.85, IRON, .03)
        else:
            w.panel(c, 0, L, .4, PALE, .15)


def build(m):
    wings(m)
    pavilion(m)
    east_wing(m)
    domed_hall(m)
    rooftop(m)
    garden(m)
