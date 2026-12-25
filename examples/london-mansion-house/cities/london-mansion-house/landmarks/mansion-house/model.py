"""Mansion House, City of London. George Dance the Elder, 1739 to 1753.

The origin is the middle of the surveyed block. The portico faces Bank junction
on the negative Y side, Walbrook is on +X and Mansion House Place on -X.
Position and block size follow OS OpenMap Local. Heights are estimates.
"""
from math import cos, pi, sin

from art import ashlar, brass, brick, glass, leaf, metal, shingle, warm

PLACE = dict(
    name="Mansion House",
    at=[-0.0895189, 51.5129604],
    angle=160.6,
    group="attraction",
    view=[0, -2, 9, 18.5, 57, 144],
    detail=70,
    replace=[[[-15.3, -28.5], [-8.7, -28.5], [-8.7, -33.1], [8.7, -33.1], [8.7, -28.5],
              [15.3, -28.5], [15.6, 31.2], [-15.6, 31.2]]],
    lot=dict(ground=[[-16.7, -33.9], [16.7, -33.9], [18.3, -29.5], [18.3, 32], [-16.7, 32]],
             surface="plaza"),
)

STONE = ashlar("d3c8b4")
PLAIN = "d9cfbc"
BASE = ashlar("c3b8a5")
TRIM = "e2d9c7"
DEEP = "a59b8a"
JOINT = "978d7d"
BLANK = "c6bba7"
BRICK = brick("cbb68d")
SASH = "f1eee6"
PANE = glass("3a4650")
LAMP = warm("3a4650")             # the same glass by day, lit at night
SLATE = shingle("555b64")
LEAD = "92969a"
DECK = "7d7e7e"
POT = "b5623f"
STACK = "cfc2a6"
BLUE = "2f5fae"
GOLD = brass("d8a748")
WOOD = "3f2c22"
UNIT = "c9ccca"

W = 15.0                          # half width of the recessed wall plane
P = .45                           # projection of the pilastered zones
FRONT, BACK, STEP = -28.2, 31.0, -33.0
FLOOR, CAPS, FRIEZE, CORNICE = 4.4, 16.5, 17.9, 18.7
ATTIC, RAIL = 22.9, 24.3
ZONES = [(-23.2, -13.3), (-9.7, 11.9), (15.7, BACK)]
GREAT = [-18.25, 19.9]            # centres of the great arched windows
MID = [-9.7 + 2.7 * (i + .5) for i in range(8)]
ORDER = [1.52, 4.56, 7.6]


def plan(o, notch=False):
    """The outline offset by o. Notches keep the cornice off the great windows."""
    side = [(W + o, FRONT - o)]
    for i, (a, b) in enumerate(ZONES):
        end = b + o
        side += [(W + o, a - o), (W + P + o, a - o)]
        if notch and i != 1:
            c = GREAT[i // 2]
            side += [(W + P + o, c - 1.95), (W + P, c - 1.95), (W + P, c + 1.95), (W + P + o, c + 1.95)]
        side.append((W + P + o, end))
        if i < 2:
            side.append((W + o, end))
    return side + [(-x, y) for x, y in reversed(side)]


def slab(m, w, s, z, width, depth, h, tint, out=0., top=None):
    """A block fixed to a wall. Its hidden back is left out."""
    a, b, back, face = s - width / 2, s + width / 2, out - depth / 2, out + depth / 2
    m.quad(w.pt(a, z, face), w.pt(b, z, face), w.pt(b, z + h, face), w.pt(a, z + h, face), tint)
    m.quad(w.pt(a, z, back), w.pt(a, z, face), w.pt(a, z + h, face), w.pt(a, z + h, back), tint)
    m.quad(w.pt(b, z, face), w.pt(b, z, back), w.pt(b, z + h, back), w.pt(b, z + h, face), tint)
    if top is not False:
        m.quad(w.pt(a, z + h, face), w.pt(b, z + h, face), w.pt(b, z + h, back), w.pt(a, z + h, back), tint)
    if m.detail and z > 5:
        m.quad(w.pt(a, z, back), w.pt(b, z, back), w.pt(b, z, face), w.pt(a, z, face), tint)


def sash(m, w, s, z, width, h, lit=False, out=0.):
    w.panel(s, z - .1, width + .24, h + .2, SASH, out + .05)
    w.panel(s, z, width, h, LAMP if lit else PANE, out + .09)
    if m.detail:
        w.panel(s, z + h / 2 - .04, width, .08, SASH, out + .13)
        for k in (-1, 1):
            w.panel(s + k * width / 6, z, .05, h, SASH, out + .12)
        slab(m, w, s, z - .28, width + .5, .32, .17, TRIM, out + .1)


def hood(m, w, s, z, width, curved, out=0.):
    """An alternating triangular or segmental pediment over a window."""
    if not m.detail:
        w.panel(s, z, width, .45, TRIM, out + .3)
        return
    slab(m, w, s, z, width, .5, .2, TRIM, out + .18)
    n = 6 if curved else 2
    pts = [(-1 + 2 * i / n, (1 - (-1 + 2 * i / n) ** 2) if curved else 1 - abs(-1 + 2 * i / n))
           for i in range(n + 1)]
    q = [(s + a * width / 2, z + .2 + .48 * b) for a, b in pts]
    for (a, za), (b, zb) in zip(q, q[1:]):
        m.quad(w.pt(a, z + .2, out + .36), w.pt(b, z + .2, out + .36),
               w.pt(b, zb, out + .36), w.pt(a, za, out + .36), BLANK)
        m.quad(w.pt(a, za, out + .43), w.pt(b, zb, out + .43),
               w.pt(b, zb, out), w.pt(a, za, out), TRIM)


def storeys(m, w, s, i, lit=(), out=0.):
    """One bay with both main floors."""
    sash(m, w, s, 5.6, 1.35, 2.95, "low" in lit, out)
    hood(m, w, s, 9.0, 2.05, i % 2 == 0, out)
    sash(m, w, s, 11.75, 1.35, 2.7, "high" in lit, out)


def pilaster(m, w, s, out=0., width=1.05):
    if m.detail:
        slab(m, w, s, FLOOR, width + .24, .62, .55, TRIM, out + .08)
    slab(m, w, s, FLOOR, width, .44, CAPS - FLOOR - 1.2, PLAIN, out + .08, False)
    if m.detail:
        slab(m, w, s, 15.3, width + .06, .52, .5, TRIM, out + .1)
        slab(m, w, s, 15.8, width + .24, .7, .45, TRIM, out + .1)
        for k in (-1, 0, 1):
            slab(m, w, s + k * width * .36, 15.36, .2, .12, .6, DEEP, out + .4)
        slab(m, w, s, 16.25, width + .36, .8, .25, TRIM, out + .1)
    else:
        slab(m, w, s, 15.3, width + .22, .66, 1.2, TRIM, out + .1)


def basement_arch(m, w, s, out=0., width=1.35, h=2.35, z=.85, lit=False):
    n = 8 if m.detail else 3
    if m.detail:
        w.arch(s, z - .05, width + .3, h + .2, DEEP, out + .05, n)
    w.arch(s, z, width, h, LAMP if lit else PANE, out + .09, n)
    if m.detail:
        for k in (-1, 0, 1):
            w.panel(s + k * width * .27, z, .07, h - .3 * abs(k) - .05, BLUE, out + .14)
        for u in (.02, .5):
            w.panel(s, z + h * u, width, .07, BLUE, out + .15)


def great_window(m, w, s, lit):
    """The tall round-headed window that breaks through the entablature."""
    n = 14 if m.detail else 6
    spring, r = 19.25, 1.68
    big, out = r + .62, .0
    rim = [(s + big * cos(pi * i / n), spring + big * sin(pi * i / n)) for i in range(n + 1)]
    slab(m, w, s, CORNICE - .6, 2 * big, .7, spring - CORNICE + .6, PLAIN, -.35)
    for (a, za), (b, zb) in zip(rim, rim[1:]):
        m.tri(w.pt(s, spring, out), w.pt(a, za, out), w.pt(b, zb, out), TRIM)
        m.quad(w.pt(a, za, out), w.pt(a, za, -.75), w.pt(b, zb, -.75), w.pt(b, zb, out), TRIM)
    w.arch(s, 11.2, 2 * r, spring + r - 11.2, LAMP if lit else PANE, .06, n)
    # Leading at both levels keeps the lit window from reading as one slab.
    for z in ((12.6, 14.2, 15.8, 17.4, 19.0) if m.detail else (13.8, 16.4, 19.0)):
        w.panel(s, z, 2 * r, .16, DEEP, .1)
    for k in (-.62, .62):
        w.panel(s + k * r, 11.2, .14, spring + r * .74 - 11.2, DEEP, .11)
    if m.detail:
        w.panel(s, 11.2, .08, spring + r - 11.3, DEEP, .11)
    slab(m, w, s, 10.75, 3.8, .5, .35, TRIM, .1)
    # Venetian window on the principal floor.
    w.panel(s, 5.35, 3.75, 3.1, TRIM, .05)
    if m.detail:
        w.arch(s, 5.6, 1.6, 4.0, SASH, .08, n)
    w.arch(s, 5.65, 1.4, 3.8, PANE, .12, n)
    for k in (-1, 1):
        w.panel(s + k * 1.42, 5.65, .62, 2.55, PANE, .1)
        slab(m, w, s + k * 1.4, 8.4, 1.1, .5, .28, TRIM, .12)
    if m.detail:
        for z in (6.5, 7.4, 8.3):
            w.panel(s, z, 1.4, .06, SASH, .15)
        w.panel(s, 5.65, .06, 3.75, SASH, .15)
    # Half-round basement light with radiating bars.
    r = 1.75
    pts = [(s + r * cos(pi * i / n), 1.0 + r * sin(pi * i / n)) for i in range(n + 1)]
    for (a, za), (b, zb) in zip(pts, pts[1:]):
        m.tri(w.pt(s, 1.0, .2), w.pt(a, za, .2), w.pt(b, zb, .2), PANE)
    if m.detail:
        m.rail([w.pt(a, z, .24) for a, z in pts], .06, BLUE, 3)
        for i in range(2, n - 1, 2):
            m.beam(w.pt(s, 1.0, .24), w.pt(*pts[i], .24), .035, BLUE, 3)


def niche(m, w, s, out=0.):
    n = 8 if m.detail else 4
    w.arch(s, 5.6, 1.9, 3.7, TRIM, out + .04, n)
    w.arch(s, 5.75, 1.45, 3.3, DEEP, out + .08, n)
    w.panel(s, 11.75, 1.7, 2.8, TRIM, out + .04)
    w.panel(s, 11.95, 1.35, 2.4, BLANK, out + .08)


def blind(m, w, s):
    w.panel(s, 5.6, 1.5, 2.9, BLANK, .05)
    hood(m, w, s, 9.0, 2.05, False)
    w.panel(s, 11.75, 1.5, 2.7, BLANK, .05)


def balustrade(m, a, b, z, piers, h=RAIL - ATTIC):
    w = m.wall(a, b)
    L = w.length
    if m.detail:
        w.box(L / 2, z, L, .42, .22, TRIM)
    w.box(L / 2, z + h - .24, L, .46, .24, TRIM)
    for i in range(piers + 1):
        if m.detail or i % 2 == 0:
            w.box(.35 + (L - .7) * i / piers, z, .7, .56, h + .1, PLAIN)
    if m.detail:
        n = int(L / .5)
        for i in range(n):
            w.box(L * (i + .5) / n, z + .22, .2, .2, h - .46, TRIM, 0, False)
    else:
        w.panel(L / 2, z + .22, L, h - .46, BLANK, 0)
        m.wall(b, a).panel(L / 2, z + .22, L, h - .46, BLANK, 0)


def stack(m, x, y, z, w, d, h, tint=STACK):
    m.box(x, y, z, w, d, h, tint, bottom=False)
    m.box(x, y, z + h, w + .25, d + .25, .2, TRIM)
    n = max(2, int(max(w, d) / .55))
    if m.detail:
        for i in range(n):
            t = ((i + .5) / n - .5)
            m.column(x + (t * w if w > d else 0), y + (t * d if d >= w else 0), z + h + .2, .17, .6, POT, 6, .13)
    else:
        m.box(x, y, z + h + .2, w * .8, d * .8, .55, POT, bottom=False)


def hip(m, x0, y0, x1, y1, z, top, inset, tint):
    y = (y0 + y1) / 2
    a, b = (x0 + inset, y, top), (x1 - inset, y, top)
    c = [(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)]
    m.quad(c[0], c[1], b, a, tint)
    m.quad(c[2], c[3], a, b, tint)
    m.tri(c[1], c[2], b, tint)
    m.tri(c[3], c[0], a, tint)


def shell(m):
    m.prism(plan(.18), 0, FLOOR - .3, BASE, cap=False)
    m.prism(plan(.3), FLOOR - .3, FLOOR, TRIM)
    # The back wall is plain yellow brick above the ground storey.
    ring = plan(0)
    for a, b in zip(ring, ring[1:] + ring[:1]):
        back = a[1] == b[1] == BACK and abs(a[0] - b[0]) > 5
        m.quad((*a, FLOOR), (*b, FLOOR), (*b, CAPS), (*a, CAPS), BRICK if back else STONE)
    m.prism(plan(.14, True), CAPS, FRIEZE, PLAIN, cap=False, bottom=True)
    if m.detail:
        m.prism(plan(.55, True), FRIEZE, FRIEZE + .3, TRIM, cap=False, bottom=True)
    m.prism(plan(.95, True), FRIEZE + .3, CORNICE, TRIM, bottom=True)
    if m.detail:
        ring = plan(0)
        for w in m.walls(plan(.14, True)):
            if w.length < 2.5 or abs(w.length - 3.9) < .01:      # keep the great windows clear
                continue
            n = int(w.length / .85)
            for i in range(n):
                slab(m, w, w.length * (i + .5) / n, FRIEZE - .02, .3, .6, .3, TRIM, .4)
            w.panel(w.length / 2, 17.05, w.length, .07, DEEP, .03)
        for w in m.walls(plan(.18)):
            if w.length > .5:
                for k in range(1, 8):
                    w.panel(w.length / 2, .52 * k - .03, w.length, .07, JOINT, .025)
    # Attic storey behind the cornice.
    attic = plan(-.5)
    m.prism(attic, CORNICE, ATTIC - .25, STONE, cap=False)
    m.sides(plan(-.25), ATTIC - .25, plan(-.25), ATTIC, TRIM)
    m.cap(plan(-.25), ATTIC, DECK, [[(-5.6, 7.4), (5.6, 7.4), (5.6, -5.4), (-5.6, -5.4)]])


def sides(m):
    for east in (False, True):
        def wall(x):
            return m.wall((-x, BACK), (-x, FRONT)) if east else m.wall((x, FRONT), (x, BACK))

        def at(y):
            return BACK - y if east else y - FRONT

        inner, outer, top = wall(W), wall(W + P), wall(W - .5)
        high = wall(W + P - .5)
        for y in (-27.35,):
            pilaster(m, inner, at(y))
        niche(m, inner, at(-25.2))
        for y in (-11.5, 13.8):
            blind(m, inner, at(y))
        for i, c in enumerate(GREAT):
            great_window(m, outer, at(c), lit=(i == 1))
            for k in (-3.95, -2.6, 2.6, 3.95):
                pilaster(m, outer, at(c + k), width=.95)
        niche(m, outer, at(26.4))
        for y in (28.95, 30.25):
            pilaster(m, outer, at(y), width=.95)
        glow = ({1: ("low",), 2: ("low", "high"), 6: ("high",)} if not east else
                {0: ("high",), 4: ("low",), 5: ("low",)})
        for i, y in enumerate(MID):
            storeys(m, outer, at(y), i, glow.get(i, ()))
            sash(m, high, at(y), 19.55, 1.25, 1.65, lit=(i == (5 if east else 3)))
            if not (not east and i in (1, 2)):
                basement_arch(m, outer, at(y), .18, lit=(east and i == 6))
        for y in (-25.2, -11.5, 13.8):
            top.panel(at(y), 19.6, 1.35, 1.6, BLANK, .05)
        high.panel(at(26.4), 19.6, 1.35, 1.6, BLANK, .05)
        # Bracketed course between the main floors.
        slab(m, outer, at(1.1), 10.75, 21.6, .5, .26, TRIM, .1)
        for y, w in ((-11.5, inner), (13.8, inner), (-25.1, inner), (26.4, outer)):
            slab(m, w, at(y), 10.75, 3.3, .4, .26, TRIM, .1)
        if m.detail:
            for i in range(44):
                slab(m, outer, at(-9.4 + 21 * i / 43), 10.52, .2, .3, .23, TRIM, .12)
        x = -(W + P - .5) if east else W + P - .5
        g = 1 if x > 0 else -1
        # Balustrade over the middle, solid stepped parapets over the ends.
        ends = ((x, -9.8), (x, 12.0))
        balustrade(m, *(ends if g > 0 else ends[::-1]), ATTIC, 8)
        balustrade(m, *(((x - g * .4, FRONT + .8), (x - g * .4, -23.4))[::g]), ATTIC, 2)
        m.box(x - g * .3, -18.25, ATTIC, .6, 10.2, 1.55, PLAIN)
        m.box(x - g * .3, 21.4, ATTIC, .6, 18.6, 1.4, PLAIN)
        m.box(x - g * .3, 19.9, ATTIC + 1.4, .7, 9.6, .7, PLAIN)
        m.box(x - g * .5, -11.5, ATTIC, .5, 3.4, 1.4, PLAIN)
        if m.detail:
            for c in GREAT:
                for k in range(7):
                    slab(m, high, at(c - .9 + .3 * k), ATTIC + .4, .14, .1, .7, DEEP, .03)
    # South parapet.
    m.box(0, BACK - .8, ATTIC, 29.2, .6, 1.4, PLAIN)


def front(m):
    w = m.wall((-W, FRONT), (W, FRONT))
    top = m.wall((-W, FRONT + .5), (W, FRONT + .5))
    bays = [-13.0, -9.6, -6.08, -3.04, 0, 3.04, 6.08, 9.6, 13.0]
    lit = {1: ("low",), 3: ("low", "high"), 5: ("low",), 8: ("high",)}
    for i, x in enumerate(bays):
        if i == 4:
            slab(m, w, W, FLOOR, 2.3, .4, 4.4, TRIM, .1)
            w.panel(W, FLOOR, 1.6, 3.9, WOOD, .33)
            hood(m, w, W, 9.0, 2.5, False, .12)
            sash(m, w, W, 11.75, 1.35, 2.7)
        else:
            storeys(m, w, x + W, i, lit.get(i, ()))
        if abs(x) > 8:
            basement_arch(m, w, x + W, .18, h=2.2)
            slab(m, w, x + W, FLOOR, 1.5, .5, .45, TRIM, .35)
            if m.detail:
                slab(m, w, x + W, FLOOR + .45, 1.4, .42, .35, leaf("4f6b3c"), .35)
        if abs(x) > 5:
            sash(m, top, x + W, 19.55, 1.25, 1.65, lit=(i == 7))
        slab(m, w, x + W, 10.75, 2.0, .4, .26, TRIM, .1)
    for x in (-14.45, -11.3, *(-v for v in ORDER), *ORDER, 11.3, 14.45):
        pilaster(m, w, x + W)
    balustrade(m, (-14.4, FRONT + .8), (14.4, FRONT + .8), ATTIC, 9)

    # Portico on its rusticated podium.
    y0 = STEP
    mid = (y0 + FRONT) / 2
    m.box(0, mid, 0, 17.2, FRONT - y0, FLOOR - .3, BASE, top=False, bottom=False)
    m.box(0, mid - .1, FLOOR - .3, 17.4, FRONT - y0, .3, TRIM)
    p = m.wall((-8.6, y0), (8.6, y0))
    for i, x in enumerate(bays[2:7]):
        if i == 2:
            p.arch(x + 8.6, 0, 1.8, 3.2, DEEP, .05, 8)
            p.arch(x + 8.6, 0, 1.45, 3.0, WOOD, .09, 8)
        else:
            basement_arch(m, p, x + 8.6, width=1.5, lit=(i == 3))
    if m.detail:
        for k in range(1, 8):
            p.panel(8.6, .52 * k - .03, 17.2, .07, JOINT, .02)
    n = 14 if m.detail else 6
    y = y0 + 1.0
    for x in (*(-v for v in ORDER[::-1]), *ORDER):
        m.box(x, y, FLOOR, 1.55, 1.55, .28, TRIM, bottom=False)
        if m.detail:
            m.column(x, y, FLOOR + .28, .74, .3, TRIM, n, .66)
        m.column(x, y, FLOOR + (.58 if m.detail else .28), .61, 10.65 if m.detail else 10.95, PLAIN, n, .53, cap=False)
        m.column(x, y, 15.23, .54, .92, TRIM, n, .8, cap=False)
        m.box(x, y, 16.15, 1.5, 1.5, .35, TRIM)
        if m.detail:
            for i in range(8):
                a = pi * i / 4
                m.box(x + .6 * cos(a), y + .6 * sin(a), 15.3, .16, .22, .55, DEEP, a)
            for i in range(14):                      # shaded flutes
                a = pi * (2 * i + 1) / 14
                u, v = cos(a), sin(a)
                r1, r2, t = .605, .525, .035
                m.quad((x + r1 * u + t * v, y + r1 * v - t * u, 5.2), (x + r1 * u - t * v, y + r1 * v + t * u, 5.2),
                       (x + r2 * u - t * v, y + r2 * v + t * u, 15.1), (x + r2 * u + t * v, y + r2 * v - t * u, 15.1), DEEP)
    m.box(0, mid + .25, CAPS, 16.9, FRONT - y0 - .1, FRIEZE - CAPS, PLAIN, top=False)
    m.box(0, mid + .15, FRIEZE, 17.7, FRONT - y0 + .5, .3, TRIM, top=False)
    m.box(0, mid + .05, FRIEZE + .3, 18.7, FRONT - y0 + 1.0, .5, TRIM)
    if m.detail:
        for i in range(21):
            m.box(-8.3 + .83 * i, y0 + .1, FRIEZE - .02, .32, .55, .3, TRIM)
    # Pediment: recessed field, raking cornice, slate behind.
    h, half, yf, yb = 4.05, 9.35, y0 - .45, FRONT + .5
    z = CORNICE
    m.tri((-half + 1, y0 + .35, z), (half - 1, y0 + .35, z), (0, y0 + .35, z + h - .45), BLANK)
    for g in (-1, 1):
        a, b = (g * half, z), (0, z + h)
        c, d = (g * (half - 1.7), z), (0, z + h - .75)
        q = [a, c, d, b] if g < 0 else [c, a, b, d]
        m.quad(*[(u, yf, v) for u, v in q], TRIM)
        q = [c, d] if g < 0 else [d, c]
        m.quad((q[1][0], yf, q[1][1]), (q[0][0], yf, q[0][1]), (q[0][0], y0 + .35, q[0][1]), (q[1][0], y0 + .35, q[1][1]), DEEP)
        r = [(a[0], yf, a[1]), (b[0], yf, b[1]), (b[0], yb, b[1]), (a[0], yb, a[1])]
        m.quad(*(r if g > 0 else r[::-1]), SLATE)
        if m.detail:
            for i in range(1, 11):
                t = i / 11
                m.box(g * (half - 1.5) * (1 - t), yf + .35, z + .02 + (h - .75) * t - .22, .26, .5, .26, TRIM)
    m.box(0, yf + .75, z + h - .15, 1.3, 1.3, .65, TRIM)
    if m.detail:        # a loose, original massing of the carved field
        for x, up, a, tall in ((-6.0, .42, .5, .22), (-4.7, .55, -.4, .3), (-3.5, .8, .5, .42),
                               (-2.2, .85, -.2, .7), (-1.1, 1.0, .25, .85), (0, 1.35, 0, 1.2),
                               (1.2, .95, -.3, .8), (2.4, .85, .3, .6), (3.6, .75, -.5, .42),
                               (4.8, .52, .4, .3), (6.0, .4, -.5, .2)):
            m.beam((x - .5 * a, y0 + .22, z + up - tall * .7), (x + .5 * a, y0 + .22, z + up + tall * .7), .3, PLAIN, 6, .22)
            m.ellipsoid(x + .7 * a, y0 + .12, z + up + tall * .7 + .24, .2, .2, .22, TRIM, 6, 4)
            m.beam((x, y0 + .1, z + up + tall * .3), (x + .8, y0 + .1, z + up * .6), .12, TRIM, 4)


def steps(m):
    """Two flights rising along the front to the portico."""
    for g in (-1, 1):
        run, y, d = 4.0, -31.6, 2.2
        n = 12 if m.detail else 5
        for i in range(n):
            x = 8.6 + run * (i + .5) / n
            m.box(g * x, y, 0, run / n, d, (FLOOR - .1) * (1 - i / n), PLAIN if m.detail else TRIM, bottom=False)
        for yy in (y - d / 2 - .15,):
            a, b = (g * 8.6, yy), (g * 12.4, yy)
            for dy in (-.17, .17):
                q = [(a[0], yy + dy, 0), (b[0], yy + dy, 0), (b[0], yy + dy, 1.0), (a[0], yy + dy, FLOOR)]
                m.quad(*(q if (g > 0) == (dy < 0) else q[::-1]), BASE)
            for lift, r in ((.12, .17), (1.05, .15)):
                m.beam((a[0], yy, FLOOR + lift), (b[0], yy, 1.0 + lift), r, TRIM, 4)
            for i in range(12 if m.detail else 0):
                t = (i + .5) / 12
                m.box(g * (8.6 + 3.8 * t), yy, FLOOR - 3.4 * t + .1, .15, .18, .9, TRIM, bottom=False)
        # Lamp pier.
        x, yy = g * 12.9, y - .95
        m.box(x, yy, 0, 1.2, 1.2, 3.0, BASE, top=False, bottom=False)
        m.box(x, yy, 3.0, 1.45, 1.45, .25, TRIM)
        k = 6
        m.column(x, yy, 3.25, .34, .6, GOLD, k, .2)
        m.column(x, yy, 3.85, .28, .95, warm("cdbf94"), k, .5, cap=False)
        m.column(x, yy, 4.8, .58, .32, GOLD, k, .1)
        if m.detail:
            for i in range(k):
                a = pi * i / 3
                m.beam((x + .29 * cos(a), yy + .29 * sin(a), 3.85), (x + .51 * cos(a), yy + .51 * sin(a), 4.8), .035, GOLD, 3)
            m.light(x, yy, 4.3, 5, "ffc27a")
        # Blue iron gate between the pier and the corner.
        a, b = (g * 13.5, yy), (g * 15.9, yy)
        for z in (.25, 1.9, 2.25):
            m.beam((*a, z), (*b, z), .05, BLUE, 4)
        m.beam((*b, .25), (g * 15.9, FRONT - .3, .25), .05, BLUE, 4)
        m.beam((*b, 2.1), (g * 15.9, FRONT - .3, 2.1), .05, BLUE, 4)
        for i in range(9 if m.detail else 0):
            m.box(g * (13.6 + 2.2 * i / (8 if m.detail else 2)), yy, .1, .08, .08, 2.3, BLUE, bottom=False)
        for i in range(10 if m.detail else 0):
            m.box(g * 15.9, yy + 3.9 * i / (9 if m.detail else 2), .1, .08, .08, 2.2, BLUE, bottom=False)


def porch(m):
    """The Walbrook entrance, with its long canopy toward the junction."""
    x = W + P + .18
    y = (MID[1] + MID[2]) / 2
    m.box(x + 1.1, y, 3.5, 2.2, 5.0, .5, TRIM)
    m.box(x + 1.1, y, 4.0, 2.4, 5.2, .22, PLAIN)
    for s in (-1, 1):
        for d in (-.35, .35):
            m.column(x + 1.85, y + s * 2.0 + d, .1, .2, 3.4, PLAIN, 8 if m.detail else 5, .17, cap=False)
    w = m.wall((x, y - 2), (x, y + 2))
    w.panel(2, 0, 2.2, 3.2, WOOD, .06)
    w.panel(2, 2.45, 1.9, .6, LAMP, .1)
    a, b = FRONT + .3, y - 2.6
    m.box(x + .95, (a + b) / 2, 3.42, 1.9, b - a, .12, metal("8d9290"))
    if m.detail:
        for i in range(7):
            yy = a + .3 + (b - a - .6) * i / 6
            m.beam((x, yy, 4.05), (x + 1.7, yy, 3.55), .035, metal("4c5152"), 3)


def roof(m):
    z = ATTIC
    # Ballroom roof behind the portico, with its cross gable.
    hip(m, -12.9, -25.2, 12.9, -10.6, z, z + 3.3, 6.2, SLATE)
    m.box(0, -17.9, z + 2.6, 4.4, 3.2, 1.0, LEAD, bottom=False)
    # Slate mansard round the open court.
    outer = [(-11.4, -9.2), (11.4, -9.2), (11.4, 11.4), (-11.4, 11.4)]
    upper = [(-10.5, -8.3), (10.5, -8.3), (10.5, 10.5), (-10.5, 10.5)]
    hole = [(-5.6, 7.4), (5.6, 7.4), (5.6, -5.4), (-5.6, -5.4)]
    m.sides(outer, z, upper, z + 2.9, SLATE)
    m.cap(upper, z + 2.9, LEAD, [hole])
    m.sides(hole, 18.8, hole, z + 2.9, SLATE)
    m.cap(hole[::-1], 18.8, DECK)
    ring = hole
    for k, w in enumerate(m.walls(ring)):
        n = 4
        for i in range(n):
            s = w.length * (i + .5) / n
            if m.detail:
                slab(m, w, s, 23.1, 1.3, .5, 1.7, SASH, .15)
            else:
                w.panel(s, 23.1, 1.3, 1.7, SASH, .4)
            w.panel(s, 23.3, .9, 1.25, LAMP if (k, i) in ((0, 1), (3, 2)) else PANE, .44)
        slab(m, w, w.length / 2, 22.0, w.length, .7, .3, PLAIN, .3)
    m.box(1.2, -3.4, 18.8, 4.6, 3.6, 5.6, "d2cfc4", bottom=False)
    # Egyptian Hall, a low broad roof behind the south parapet.
    hip(m, -13.9, 12.6, 13.9, 29.6, z + .1, z + 2.5, 7, LEAD)
    m.box(-4.5, 14.8, z + .3, 3.0, 3.0, 1.5, SLATE, bottom=False)
    # Chimney stacks.
    stack(m, 10.9, -8.9, z, 1.3, 3.0, 5.0)
    stack(m, 10.9, 10.6, z, 1.3, 3.2, 5.0)
    stack(m, -10.8, -8.2, z, 1.3, 2.8, 4.9, "bda578")
    stack(m, -11.0, 11.4, z, 1.3, 2.8, 4.4, "bda578")
    stack(m, -8.6, -25.4, z, 2.6, 1.1, 3.2)
    stack(m, 8.6, -25.4, z, 2.6, 1.1, 3.2)
    # Plant.
    for x, y, a, b, h in ((-4.6, 11.95, 2.2, 1.0, 1.7), (.2, 11.95, 3.0, 1.0, 1.9), (5.2, 11.95, 2.2, 1.0, 1.6),
                          (-12.6, -3, .9, 2.4, 1.1), (4.4, -26.1, 2.4, .9, .9), (11.7, -26, 1.6, 1.1, 1.0),
                          (-12.2, -26, 1.8, 1.0, .9), (5.5, 9.0, 3.2, 1.1, .5)):
        base = z + 2.9 if (x, y) == (5.5, 9.0) else z
        m.box(x, y, base, a, b, h, UNIT, bottom=False)
    # Flagpole over the centre of the front, with a plain flag.
    m.column(0, -26.1, z, .1, 10.6, "e8e6df", 6, .06)
    for a, b in ((0, 1), (1, 0)):
        p = [(.08, -26.1, 31.9), (2.3, -25.75, 31.75), (2.3, -25.75, 33.05), (.08, -26.1, 33.2)]
        m.quad(*(p if a else p[::-1]), "c8352f")


def build(m):
    shell(m)
    front(m)
    sides(m)
    steps(m)
    porch(m)
    roof(m)
