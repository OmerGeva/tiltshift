"""Royal Opera House, Mumbai. Baroque street front of 1912, restored 2016.

The street front faces -Y (east-northeast on the map) and the arcaded garden
flank faces +X. Position is a Wikidata point. The angle and street line follow
neighboring footprints. All building dimensions are estimates.
"""
from math import cos, pi, sin

from art import ashlar, clay, glass, metal, shingle, warm

F, HEAD, STAGE, BACK = -24.5, -13.5, 3.5, 15.5    # front, rear of foyer block, stage house
W, MID = 14.0, 8.5                                # half width, half width under the pediment
AISLE, NAVE, HOUSE = 10.8, 7.8, 12.6              # half widths behind the foyer block

PLACE = dict(
    name="Royal Opera House Mumbai",
    at=[72.815556, 18.956111],
    angle=106.8,
    group="attraction",
    view=[2, -7, 9, 19.65, 60, -138],
    detail=60,
    replace=[[[-W, F], [W, F], [W, STAGE], [HOUSE, STAGE], [HOUSE, BACK],
              [-HOUSE, BACK], [-HOUSE, STAGE], [-W, STAGE]]],
    lot=dict(ground=[-15, -25.7, 15, 16.5], surface="plaza"),
)

STONE = ashlar("a08462")          # Malad stone, warm brown
WHITE = "f1ede3"
TRIM = "e4dfd2"
SHADOW = "cfc8b8"
WALL = "e6e0d2"
TEAK = "7d3f28"
SHUTTER = "5e3631"
DARK = glass("38444c")
LAMP = warm("6e4a35")             # timber sash by day, lit room by night
TILE = clay("6f4b3e")
AWNING = shingle("7c3a30")
DECK = "a9a59b"
IRON = metal("24262a")

BAY = 3.4
BAYS = [BAY * i for i in range(-2, 3)]
BAND0, BAND1 = 6.7, 7.7           # stringcourse over the arcade
ENT, CORNICE = 17.5, 19.2         # entablature
TOP = 20.7                        # pavilion parapet
WING = 17.9                       # lower part of the foyer block
APEX = 23.8


def xz(m, pts, y0, y1, tint):
    """Extrude a convex elevation, drawn anticlockwise from the street."""
    for i in range(1, len(pts) - 1):
        a, b, c = pts[0], pts[i], pts[i + 1]
        m.tri(*[(x, y0, z) for x, z in (a, b, c)], tint)
        m.tri(*[(x, y1, z) for x, z in (a, c, b)], tint)
    for (a, za), (b, zb) in zip(pts, pts[1:] + pts[:1]):
        m.quad((b, y0, zb), (a, y0, za), (a, y1, za), (b, y1, zb), tint)


def balustrade(m, w, s0, s1, z, h=1.0, out=0.0, piers=2):
    n = max(1, piers - 1)
    w.box((s0 + s1) / 2, z, s1 - s0, .3, .16, WHITE, out)
    w.box((s0 + s1) / 2, z + h - .18, s1 - s0, .4, .18, WHITE, out)
    for i in range(n + 1):
        w.box(s0 + .22 + (s1 - s0 - .44) * i / n, z, .44, .46, h + .06, WHITE, out)
    if m.detail:
        k = max(2, round((s1 - s0) / .55))
        for i in range(k):
            x, y = w.xy(s0 + (s1 - s0) * (i + .5) / k, out)
            m.column(x, y, z + .16, .1, h - .34, TRIM, 4, cap=False)
    else:
        w.panel((s0 + s1) / 2, z + .1, s1 - s0, h - .2, SHADOW, out)


def sash(m, w, s, z, width, h, tint, hood=True):
    w.panel(s, z - .16, width + .5, h + .36, WHITE, .05)
    w.panel(s, z, width, h, tint, .1)
    if m.detail:
        w.panel(s, z, .08, h, TEAK, .13)
        w.panel(s, z + h * .7, width, .07, TEAK, .135)
        w.box(s, z - .3, width + .7, .3, .16, WHITE)
        if hood:
            w.box(s, z + h + .2, width + .8, .4, .2, WHITE)


def arched(m, w, s, z, width, h, tint, trim=.28, mullion=True):
    n = 10 if m.detail else 5
    w.arch(s, z, width + 2 * trim, h + trim, WHITE, .06, n)
    w.arch(s, z, width, h, tint, .12, n)
    if m.detail:
        spring = z + h - width / 2
        if mullion:
            w.panel(s, spring - .05, width, .1, TEAK, .16)
            w.panel(s, z, .09, h, TEAK, .15)
        w.box(s, z + h - .02, .3, .3, trim + .22, WHITE)


def awning(m, w, s, z, r):
    """Quarter-dome tiled hood over a street door."""
    n, rows = (10, 4) if m.detail else (6, 2)

    def at(i, j):
        t, p = pi * i / n, pi * j / (2 * rows)
        return w.pt(s - r * cos(t) * cos(p), z + 1.5 * sin(p), .12 + 1.45 * sin(t) * cos(p))
    for j in range(rows):
        for i in range(n):
            if j == rows - 1:
                m.tri(at(i, j), at(i + 1, j), at(i, j + 1), AWNING)
            else:
                m.quad(at(i, j), at(i + 1, j), at(i + 1, j + 1), at(i, j + 1), AWNING)
    for i in range(n):
        a, b = at(i, 0), at(i + 1, 0)
        m.tri(b, a, w.pt(s, z, .12), "50302a")
        if m.detail:                        # scalloped edge
            c = tuple((p + q) / 2 for p, q in zip(a, b))
            m.tri(a, (c[0], c[1], z - .22), b, AWNING)


def door(m, w, s, width=2.0, hood=True, open_=False):
    n = 10 if m.detail else 5
    w.arch(s, .15, width + .9, 6.05, TRIM, .05, n)
    w.arch(s, .15, width + .3, 5.6, SHADOW, .08, n)
    w.arch(s, .15, width, 5.4, LAMP if open_ else TEAK, .11, n)
    if m.detail:
        w.panel(s, .15, .07, 4.2, "4d281c", .15)
        w.panel(s, 4.25, width, .16, "4d281c", .15)
        for d in (-width / 4, width / 4):
            w.panel(s + d, .7, width * .32, 1.2, "8f4d32", .14)
            w.panel(s + d, 2.2, width * .32, 1.7, "8f4d32", .14)
    if hood:
        awning(m, w, s, 4.3, width / 2 + .38)


def arcade(m):
    w = m.wall((-W, F), (W, F))
    for i, x in enumerate(BAYS):
        s = W + x
        if i == 2:                          # blind centre bay, left without its crest
            w.arch(s, .15, 2.9, 6.05, TRIM, .05, 10 if m.detail else 6)
            w.arch(s, .9, 2.3, 5.0, WHITE, .09, 10 if m.detail else 6)
            w.box(s, 3.9, 2.9, .3, .24, TRIM)
            if m.detail:
                m.ellipsoid(*w.xy(s, .08), 4.75, .55, .14, .42, TRIM, 8, 4)
        else:
            door(m, w, s, open_=i in (1, 3))
    for x in (-11.25, 11.25):
        door(m, w, W + x, 2.3, open_=x > 0)
    for i in range(6):                      # piers between the arches
        s = W + BAY * (i - 2.5)
        w.box(s, 0, .56, .3, 3.7, WHITE)
        w.box(s, 3.7, .72, .46, .28, TRIM)
        if m.detail:
            m.tri(w.pt(s, 5.0, .07), w.pt(s + .85, 6.35, .07), w.pt(s - .85, 6.35, .07), SHADOW)   # spandrel
    for x in (-13.6, -8.85, 8.85, 13.6):
        w.box(W + x, 0, .7, .36, 6.7, WHITE)


def orders(m):
    """Giant pilasters, three tiers of windows and the pediment."""
    w = m.wall((-MID, F), (MID, F))
    for i in range(6):
        s = MID + BAY * (i - 2.5)
        w.box(s, BAND1, 1.12, .84, 1.7, WHITE)
        w.box(s, BAND1 + 1.7, .84, .56, 6.9, WHITE)
        if m.detail:
            w.box(s, BAND1 + 1.55, 1.24, .96, .16, TRIM)
            w.box(s, 16.3, .96, .7, .5, TRIM)
            w.box(s, 16.8, 1.12, .84, .5, TRIM)
            for d in (-.38, .38):
                x, y = w.xy(s + d, .38)
                m.ellipsoid(x, y, 16.95, .16, .16, .2, WHITE, 6, 3)
        else:
            w.box(s, 16.3, 1.1, .8, 1.0, TRIM)
        w.box(s, 17.3, 1.0, .7, .2, WHITE)
    for i, x in enumerate(BAYS):
        s = MID + x
        arched(m, w, s, 7.9, 1.55, 3.9, LAMP if i in (0, 2, 3) else SHUTTER)
        w.panel(s, 12.6, 1.6, 1.15, WHITE, .06)
        w.panel(s, 12.7, 1.1, .85, SHUTTER, .11)
        arched(m, w, s, 14.45, 1.45, 2.4, LAMP if i == 4 else SHUTTER, .24)
        # Iron balcony below, stone balusters above.
        w.box(s, 7.72, 2.15, 1.5, .12, TRIM)
        if m.detail:
            w.box(s, 12.4, 2.0, .44, .16, WHITE)
            w.box(s, 13.72, 1.9, .44, .18, WHITE)
            w.box(s, 14.3, 1.9, .5, .14, WHITE)
            for d in range(5):
                w.panel(s - .64 + d * .32, 13.9, .15, .4, WHITE, .16)
            a, b, c, d = [w.pt(s + u, 8.65, v) for u, v in ((-1.02, .1), (-1.02, .72), (1.02, .72), (1.02, .1))]
            m.rail([a, b, c, d], .04, IRON, 4)
            for k in range(8):
                p = w.xy(s - 1.02 + 2.04 * k / 7, .72)
                m.beam((*p, 7.84), (*p, 8.65), .022, IRON, 3)
        else:
            w.panel(s, 7.84, 2.04, .8, IRON, .6)


def pediment(m):
    y0, h = F - .95, MID + .5
    # Entablature with an unlettered frieze.
    m.box(0, F - .15, ENT, 2 * MID + .5, .9, 1.15, WHITE)
    m.box(0, F - .3, 18.65, 2 * h, 1.3, CORNICE - 18.65, WHITE)
    if m.detail:
        m.box(0, F - .31, 17.85, 2 * MID + .56, .9, .06, SHADOW)
        for i in range(44):
            m.box(-MID - .2 + (2 * MID + .4) * i / 43, F - .72, 18.46, .2, .3, .2, TRIM)
    m.tri((-h, F, CORNICE), (h, F, CORNICE), (0, F, APEX), TRIM)
    t = .62                                  # raking cornices
    for side in (-1, 1):
        p = [(side * h, CORNICE), (0, APEX), (0, APEX - t), (side * (h - 1.25), CORNICE)]
        xz(m, p[::-1] if side < 0 else p, y0, F + .1, WHITE)
        if m.detail:
            for i in range(17):
                u = (i + .8) / 18
                x = side * (h - 1.6) * (1 - u)
                z = CORNICE + (APEX - t - CORNICE) * u - .05
                m.box(x, F - .5, z, .2, .7, .2, TRIM)
        q = [(side * MID, F, 13), (side * MID, HEAD, 13), (side * MID, HEAD, CORNICE), (side * MID, F, CORNICE)]
        m.quad(*(q if side > 0 else q[::-1]), WALL)
        m.quad(*[(x, y, CORNICE - .01) for x, y in ((side * h, HEAD), (side * MID, HEAD), (side * MID, F), (side * h, F))][::side], TRIM)
        # Low roof behind the pediment.
        r = [(side * h, F + .1, CORNICE), (side * h, HEAD, CORNICE), (0, HEAD, APEX), (0, F + .1, APEX)]
        m.quad(*(r if side > 0 else r[::-1]), TILE)
    m.tri((h, HEAD, CORNICE), (-h, HEAD, CORNICE), (0, HEAD, APEX), WALL)
    m.quad((MID, HEAD, 13), (-MID, HEAD, 13), (-MID, HEAD, CORNICE), (MID, HEAD, CORNICE), WALL)
    if m.detail:                             # musicians in relief, as plain rounded forms
        for i in range(-6, 7):
            r = (APEX - t - CORNICE) * (1 - abs(i) * .95 / (h - 1.0))
            tall = max(.35, r * .72)
            m.ellipsoid(i * .95, F - .08, CORNICE + tall * .42, .27, .22, tall * .42, WHITE, 6, 4)
            m.ellipsoid(i * .95, F - .16, CORNICE + tall * .93, .14, .14, .16, WHITE, 5, 3)
    crown(m)


def crown(m):
    """Figure group on the apex, reduced to its outline."""
    y = F - .3
    m.box(0, y, APEX - .5, 2.1, 1.1, .95, WHITE)
    m.box(0, y, APEX + .45, 1.6, .9, .25, TRIM)
    n, r = (7, 5) if m.detail else (5, 3)
    for x, z, h in ((-.36, .7, 1.7), (.34, .7, 1.75), (-.95, .3, 1.0), (.95, .3, 1.0)):
        m.ellipsoid(x, y, APEX + z + h * .36, .3, .3, h * .4, WHITE, n, r)
        m.ellipsoid(x, y, APEX + z + h * .88, .17, .17, h * .12, WHITE, n, 3)
    for a, b in (((-.45, 1.7), (-.95, 2.6)), ((.45, 1.75), (.95, 2.65)), ((-1.05, 1.0), (-1.4, 1.5)),
                 ((1.05, 1.0), (1.4, 1.5))):
        m.beam((a[0], y, APEX + a[1]), (b[0], y, APEX + b[1]), .09, WHITE, 4)


def pavilion_face(m, w, mid, lit):
    """Two bays of an end pavilion. Lit holds the occupied openings."""
    for k, d in enumerate((-1.12, 1.12)):
        s = mid + d
        sash(m, w, s, 8.6, 1.15, 2.6, LAMP if k in lit else SHUTTER)
        arched(m, w, s, 12.55, 1.05, 1.75, LAMP if k + 2 in lit else SHUTTER, .22, False)
        w.panel(s, 14.75, 1.3, .9, TRIM, .07)
        sash(m, w, s, 15.95, 1.1, 1.3, LAMP if k + 4 in lit else SHUTTER, False)
        balustrade(m, w, s - .75, s + .75, 7.72, .72, .1) if m.detail else \
            w.panel(s, 7.72, 1.5, .72, WHITE, .1)
    # Bracketed balcony.
    w.box(mid, 11.95, 4.7, 2.3, .28, WHITE)
    for d in (-2.0, -.42, .42, 2.0) if m.detail else (-2.0, 2.0):
        w.box(mid + d, 11.5, .26, 1.8, .45, WHITE)
        w.box(mid + d, 11.05, .26, 1.0, .45, WHITE)
    a, b, c, e = [w.pt(mid + u, 12.95, v) for u, v in ((-2.28, .1), (-2.28, 1.08), (2.28, 1.08), (2.28, .1))]
    if m.detail:
        m.rail([a, b, c, e], .045, IRON, 4)
        for i in range(14):
            p = w.xy(mid - 2.28 + 4.56 * i / 13, 1.08)
            m.beam((*p, 12.23), (*p, 12.95), .024, IRON, 3)
    else:
        w.panel(mid, 12.23, 4.56, .72, IRON, 1.08)
    # Small pediment tucked under the main cornice.
    m.tri(w.pt(mid - 2.3, 17.75, .32), w.pt(mid + 2.3, 17.75, .32), w.pt(mid, 18.6, .32), TRIM)


def head(m):
    """Foyer block: brown stone over a white ground floor."""
    ring = [(-W, F), (W, F), (W, HEAD), (-W, HEAD)]
    m.prism(ring, 0, BAND0, WALL, cap=False)
    m.box(0, (F + HEAD) / 2, BAND0, 2 * W + .5, HEAD - F + .5, .45, WHITE)
    m.box(0, (F + HEAD) / 2, BAND0 + .45, 2 * W + 1.0, HEAD - F + 1.0, BAND1 - BAND0 - .45, WHITE)
    m.quad((-MID, F, BAND1), (MID, F, BAND1), (MID, F, CORNICE), (-MID, F, CORNICE), STONE)
    m.box(0, (F + HEAD) / 2, 0, 2 * W + .24, HEAD - F + .24, .6, SHADOW)
    P = 5.5
    for side in (-1, 1):
        cx, x = side * (W - P / 2), side * W
        # Tower at the street corner.
        m.box(cx, F + P / 2, BAND1, P, P, 17.6 - BAND1, STONE, top=False, bottom=False)
        m.box(cx, F + P / 2, 17.6, P + .2, P + .2, 1.0, WHITE)
        m.box(cx, F + P / 2, 18.6, P + .75, P + .75, .3, TRIM)
        m.box(cx, F + P / 2, 18.9, P + 1.1, P + 1.1, .3, WHITE)
        m.box(cx, F + P / 2, 19.2, P, P, .12, DECK)
        for w in m.walls([(cx - P / 2, F), (cx + P / 2, F), (cx + P / 2, F + P), (cx - P / 2, F + P)]):
            balustrade(m, w, 0, P, 19.25, TOP - 19.31, -.15, 3)
        # Lower wing behind it.
        a, b = F + P, HEAD
        m.box(cx, (a + b) / 2, BAND1, P, b - a, 16.3 - BAND1, STONE, top=False, bottom=False)
        m.box(cx + side * .15, (a + b) / 2, 16.3, P + .3, b - a + .3, .55, WHITE)
        m.box(cx + side * .15, (a + b) / 2, 16.85, P + .3, b - a, .1, DECK)
        flank = m.wall((x, a), (x, b)) if side > 0 else m.wall((x, b), (x, a))
        balustrade(m, flank, 0, b - a, 16.85, WING - 16.91, -.1, 3)
        back = m.wall((cx + P / 2, b), (cx - P / 2, b))
        balustrade(m, back, 0, P, 16.85, WING - 16.91, -.1, 3)
        for k, s in enumerate((1.45, 4.05)):
            sash(m, flank, s, 8.6, 1.15, 2.4, LAMP if k == 0 and side > 0 else SHUTTER)
            sash(m, flank, s, 12.6, 1.15, 2.5, LAMP if k == 1 and side < 0 else SHUTTER)
        flank.panel(2.75, 1.0, 3.6, 5.2, STONE, .04)
        flank.panel(2.75, .6, 1.3, 2.7, TEAK, .1)
        m.tri(flank.pt(1.6, 3.6, .14), flank.pt(3.9, 3.6, .14), flank.pt(2.75, 4.5, .14), WHITE)
        # Street and side faces of the tower.
        front = m.wall((cx - P / 2, F), (cx + P / 2, F))
        pavilion_face(m, front, P / 2, (0, 3) if side > 0 else (1, 4))
        wing = m.wall((x, F), (x, F + P)) if side > 0 else m.wall((x, F + P), (x, F))
        pavilion_face(m, wing, P / 2, (1, 5) if side > 0 else (2,))
        arched(m, wing, P / 2, 1.0, 2.7, 4.7, LAMP if side > 0 else DARK, .5)
        for s in (.28, P - .28):
            for q in (front, wing):
                q.box(s, BAND1, .42, .2, 17.6 - BAND1, WHITE) if s < 1 or q is front else None
        if m.detail:
            m.beam((x + side * .16, HEAD - .3, .3), (x + side * .16, HEAD - .3, 16.2), .08, WHITE, 5)
    m.quad((MID, HEAD, BAND1), (-MID, HEAD, BAND1), (-MID, HEAD, 13.2), (MID, HEAD, 13.2), WALL)


def hall(m):
    """Auditorium with its side galleries and the terrace over the veranda."""
    y, d = (HEAD + STAGE) / 2, STAGE - HEAD
    for side in (-1, 1):
        x = side * AISLE
        w = m.wall((x, HEAD), (x, STAGE)) if side > 0 else m.wall((x, STAGE), (x, HEAD))
        m.quad(w.pt(0, 0), w.pt(d, 0), w.pt(d, 13.5), w.pt(0, 13.5), WALL)
        for i in range(6):
            s = 1.7 + (d - 3.4) * i / 5
            arched(m, w, s, 7.5, 1.45, 3.7, LAMP if i in ((1, 4) if side > 0 else (2,)) else SHUTTER, .28)
            if m.detail and side > 0:        # small dark blinds in the arch heads
                awn = [w.pt(s - .72, 10.45, .2), w.pt(s - .62, 10.2, .7), w.pt(s + .62, 10.2, .7), w.pt(s + .72, 10.45, .2)]
                m.quad(awn[1], awn[2], w.pt(s + .4, 11.0, .2), w.pt(s - .4, 11.0, .2), "6a5348")
        # Lean-to roof with a deep dark eave.
        lo, hi, e, n = 13.25, 15.1, side * (AISLE + 1.1), side * NAVE
        r = [(e, HEAD, lo), (e, STAGE, lo), (n, STAGE, hi), (n, HEAD, hi)]
        m.quad(*(r if side > 0 else r[::-1]), TILE)
        u = [(e, HEAD, lo - .16), (x, HEAD, lo + .1), (x, STAGE, lo + .1), (e, STAGE, lo - .16)]
        m.quad(*(u if side > 0 else u[::-1]), "4a2c26")
        m.box(e, y, lo - .18, .12, d, .22, "4a2c26")
        # Veranda.
        v = side * (W - .3)
        m.box(side * (AISLE + W - .3) / 2, y, 0, W - .3 - AISLE, d, 7.0, WALL, top="b9afa0", bottom=False)
        p = m.wall((v, HEAD), (v, STAGE)) if side > 0 else m.wall((v, STAGE), (v, HEAD))
        balustrade(m, p, 0, d, 7.0, 1.0, -.2, 7)
        p.box(d / 2, 6.55, d, .4, .35, WHITE)
        if side > 0:
            p.panel(d / 2, 3.5, d - .3, 2.9, IRON, .05)
            for i in range(6):
                s = 1.65 + (d - 3.3) * i / 5
                p.panel(s, 4.55, 2.35, 1.7, LAMP if i in (0, 2, 3) else DARK, .09)
                p.panel(s, 1.0, 1.2, 1.7, DARK, .08)
                if m.detail:                 # pierced iron screen
                    p.panel(s, 3.6, 2.35, .75, "594b32", .09)
                    for k in range(8):
                        t = s - 1.05 + .3 * k
                        p.panel(t, 3.6, .045, .75, IRON, .12)
        elif m.detail:
            for i in range(4):
                sash(m, p, 2.2 + 4.2 * i, 3.6, 1.2, 1.8, DARK, False)
    # Raised roof over the auditorium.
    m.box(0, y, 13, 2 * NAVE, d, 3.9, WALL, top=False, bottom=False)
    for side in (-1, 1):
        r = [(side * (NAVE + .4), HEAD, 16.8), (side * (NAVE + .4), STAGE, 16.8), (0, STAGE, 18.5), (0, HEAD, 18.5)]
        m.quad(*(r if side > 0 else r[::-1]), TILE)
        m.box(side * (NAVE + .32), y, 16.66, .16, d, .2, "4a2c26")
        if m.detail:
            for i in range(4):
                m.box(side * NAVE, HEAD + 2.6 + 4 * i, 15.5, .12, 1.5, .8, DARK)
    if m.detail:
        m.beam((0, HEAD, 18.52), (0, STAGE, 18.52), .1, TILE, 4)


def stage(m):
    y, d = (STAGE + BACK) / 2, BACK - STAGE
    ring = [(-HOUSE, STAGE), (HOUSE, STAGE), (HOUSE, BACK), (-HOUSE, BACK)]
    m.prism(ring, 0, 18.6, WALL, cap=False)
    m.box(0, y, 17.1, 2 * HOUSE + .5, d + .5, .35, WHITE)
    m.cap(ring, 17.9, DECK)
    for w in m.walls(ring):                  # parapet
        w.box(w.length / 2, 18.45, w.length + .2, .5, .2, WHITE, -.1)
        m.quad(w.pt(w.length, 17.9, -.3), w.pt(0, 17.9, -.3), w.pt(0, 18.5, -.3), w.pt(w.length, 18.5, -.3), WALL)
    for side in (-1, 1):
        x = side * HOUSE
        w = m.wall((x, STAGE), (x, BACK)) if side > 0 else m.wall((x, BACK), (x, STAGE))
        w.box(d / 2, 11.6, d, .3, .25, WHITE)
        w.box(d / 2, 6.7, d, .3, .25, WHITE)
        for i, s in enumerate((2.4, 6.0, 9.6)):
            arched(m, w, s, 12.8, 1.15, 2.6, LAMP if i == 1 and side > 0 else SHUTTER, .2, False)
            sash(m, w, s, 8.2, 1.1, 1.8, LAMP if i == 2 else SHUTTER, False)
            sash(m, w, s, 3.2, 1.1, 1.8, DARK, False)
        for s in (.35, d - .35):
            w.box(s, 0, .7, .25, 17.1, WHITE)
    w = m.wall((HOUSE, BACK), (-HOUSE, BACK))
    for i in range(5):
        s = 3.0 + 4.8 * i
        sash(m, w, s, 8.2, 1.1, 1.8, LAMP if i == 3 else SHUTTER, False)
        if i in (0, 4):
            sash(m, w, s, 12.8, 1.1, 1.8, SHUTTER, False)
    w.panel(W - 1.4, .1, 3.0, 4.2, TEAK, .06)
    for x, yy, a, b, h in ((-7, 8, 2.6, 1.8, 1.2), (-3, 8, 1.8, 1.8, 1.1), (6, 11, 3.0, 2.0, 1.3)):
        m.box(x, yy, 17.9, a, b, h, metal("a3a8a6"))


def build(m):
    head(m)
    arcade(m)
    orders(m)
    pediment(m)
    hall(m)
    stage(m)
    m.light(0, F - 1.6, 3.6, 7, "ffca8c")
    m.light(11.2, F - 1.6, 3.4, 5, "ffca8c")
    m.light(W + .6, -5, 4.5, 6, "ffca8c")
