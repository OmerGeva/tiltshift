"""Malay Heritage Centre, the former Istana Kampong Gelam at 85 Sultan Gate.

The front porch faces negative Y, toward Sultan Gate. The stepped roof outline
follows one machine-inferred Open Buildings record, squared and centered. Walls
sit an estimated eave depth inside it. All heights are estimates.
"""
from math import cos, pi, radians, sin, tan

from art import clay, glass, metal, pavers, rectangle, warm, washed

PLACE = dict(
    name="Malay Heritage Centre",
    at=[103.85986605, 1.3028898],
    angle=33.55,
    group="attraction",
    view=[0, -1.5, 4.5, 20.25, 62, -64],
    detail=60,
    replace=[[[-3.9, -19.14], [3.9, -19.14], [3.9, -14], [8.73, -14], [8.73, -5], [11.05, -5],
              [11.05, 6.7], [8.73, 6.7], [8.73, 16.33], [3.5, 16.33], [3.5, 19.7], [-3.5, 19.7],
              [-3.5, 16.33], [-8.73, 16.33], [-8.73, 6.7], [-11.05, 6.7], [-11.05, -5],
              [-8.73, -5], [-8.73, -14], [-3.9, -14]]],
    lot=dict(ground=[[-5, -20.6], [5, -20.6], [5, -15.2], [9.9, -15.2], [9.9, -6.2], [12.2, -6.2],
                     [12.2, 7.9], [9.9, 7.9], [9.9, 16.8], [4.6, 16.8], [4.6, 20.6], [-4.6, 20.6],
                     [-4.6, 16.8], [-9.9, 16.8], [-9.9, 7.9], [-12.2, 7.9], [-12.2, -6.2],
                     [-9.9, -6.2], [-9.9, -15.2], [-5, -15.2]], surface="plaza"),
)

WALL = washed("efcb57")
SHADE = "cfa843"
TRIM = "f5f2ea"
PLINTH = "303136"
WOOD = "3c312d"
SLAT = "584841"
EAVE = "2e2a2b"
TILE = clay("cf6539")
RIDGE = "b9583a"
LAMP = warm("46535a")          # the same glass by day, lit at night
PANE = glass("38444b")
PAVE = pavers("b9b2a5")

INSET = .85                    # estimated eave depth
SOFFIT, FASCIA, TOP = 7.65, 7.82, 8.1
PITCH = tan(radians(25))
BAND = 3.55                    # underside of the string course
UP = 4.18                      # sill of the tall upper windows
HX, S, N = 8.73, -14, 16.33    # body roof
WX, WS, WN = 11.05, -5, 6.7    # cross-wing roof
PX, PS = 3.9, -19.14           # front porch roof

BX, BS, BN = HX - INSET, S + INSET, N - INSET
CX, CS, CN = WX - INSET, WS + INSET, WN - INSET
QX, QS = PX - INSET, PS + INSET
RX, RN = 3.4, 19.6             # rear porch, estimated


def plan(e=0, porch=True):
    """Wall outline, pushed out by e. Counterclockwise from the front."""
    x, s, n, cx, cs, cn = BX + e, BS - e, BN + e, CX + e, CS - e, CN + e
    front = [(-QX - e, s), (-QX - e, QS - e), (QX + e, QS - e), (QX + e, s)] if porch else []
    return front + [(x, s), (x, cs), (cx, cs), (cx, cn), (x, cn), (x, n), (-x, n),
                    (-x, cn), (-cx, cn), (-cx, cs), (-x, cs), (-x, s)]


def shutters(m, w, s, z, width, h, leaves):
    w.panel(s, z, width, h, WOOD, .09)
    if not m.detail:
        return
    leaf = width / leaves
    for i in range(leaves):
        c = s - width / 2 + leaf * (i + .5)
        for j in range(4):
            w.panel(c, z + h * (.56 + .1 * j), leaf * .7, .07, SLAT, .11)
        w.panel(c, z + h * .1, leaf * .66, h * .36, "4a3d38", .11)
        if i:
            w.panel(c - leaf / 2, z, .03, h, "211b19", .115)


def opened(m, w, s, z, width, h, leaves, lit, rail):
    """Glazed casements behind folded-back shutters."""
    w.panel(s, z, width, h, LAMP if lit else PANE, .09)
    for i in range(1, leaves):
        w.panel(s - width / 2 + width * i / leaves, z, .09, h, WOOD, .11)
    w.panel(s, z + h - .1, width, .1, WOOD, .11)
    for side in (-1, 1):
        w.box(s + side * (width / 2 + .02), z, .07, .5, h, WOOD, out=.3)
    if m.detail and rail:
        w.panel(s, z + .85, width, .06, WOOD, .14)
        n = round(width / .18)
        for i in range(n):
            w.panel(s - width / 2 + width * (i + .5) / n, z, .03, .85, WOOD, .13)


def upper(m, w, s, width=1.25, state=0, leaves=2):
    h = 2.45
    w.panel(s, UP, width + .56, h + .3, TRIM, .045)
    if m.detail:
        w.panel(s, UP, width + .3, h + .15, "d9d5ca", .06)
        w.panel(s, UP, width + .2, h + .1, TRIM, .07)
    if state:
        opened(m, w, s, UP, width, h, leaves, state == 1, True)
    else:
        shutters(m, w, s, UP, width, h, leaves)


def lower(m, w, s, width=1.2, state=0, leaves=2, door=False):
    z, h = (.42, 2.05) if door else (1.0, 1.5)
    top = z + h
    if state:
        opened(m, w, s, z, width, h, leaves, state == 1, False)
    else:
        shutters(m, w, s, z, width, h, leaves)
    # Label mould with short returns, and a sill.
    e = width / 2 + .22
    w.box(s, top + .16, 2 * e + .2, .16, .2, TRIM, out=.03)
    for side in (-1, 1):
        w.panel(s + side * e, top - .24, .2, .42, TRIM, .08)
    if m.detail:
        for side in (-1, 1):
            w.box(s + side * (e + .07), top - .34, .32, .2, .12, TRIM, out=.03)
        if door:
            for i in range(2):
                w.box(s, 0, width + .3, .55 + .5 * (1 - i), .2 * (i + 1), "a89f90", out=.1)
    if not door:
        w.box(s, z - .15, width + .4, .22, .14, TRIM, out=.04)


def arcade(m, a, b, centers, half, spring, thick=.5):
    """An open arched wall from ground to string course, seen from both sides."""
    n = 10 if m.detail else 6
    w = m.wall(a, b)
    ends = [0] + [e for s in centers for e in (s - half, s + half)] + [w.length]
    for out, flip in ((0, False), (-thick, True)):
        def face(pts, tint):
            q = [w.pt(s, z, out) for s, z in pts]
            m.quad(*(q[::-1] if flip else q), tint)
        tint = SHADE if flip else WALL
        for u, v in zip(ends[::2], ends[1::2]):
            face([(u, 0), (v, 0), (v, BAND), (u, BAND)], tint)
        for s in centers:
            arc = [(s + half * cos(pi * i / n), spring + half * sin(pi * i / n)) for i in range(n + 1)]
            for (u, z), (v, y) in zip(arc, arc[1:]):
                face([(v, y), (u, z), (u, BAND), (v, BAND)], tint)
    for s in centers:
        arc = [(s + half * cos(pi * i / n), spring + half * sin(pi * i / n)) for i in range(n + 1)]
        for (u, z), (v, y) in zip(arc, arc[1:]):
            m.quad(w.pt(u, z), w.pt(v, y), w.pt(v, y, -thick), w.pt(u, z, -thick), SHADE)
        for i in range(n):
            t0, t1 = pi * i / n, pi * (i + 1) / n
            r = half + .24
            m.quad(w.pt(s + half * cos(t0), spring + half * sin(t0), .07),
                   w.pt(s + r * cos(t0), spring + r * sin(t0), .07),
                   w.pt(s + r * cos(t1), spring + r * sin(t1), .07),
                   w.pt(s + half * cos(t1), spring + half * sin(t1), .07), TRIM)
        m.quad(w.pt(s - half, 0), w.pt(s - half, 0, -thick), w.pt(s - half, spring, -thick),
               w.pt(s - half, spring), SHADE)
        m.quad(w.pt(s + half, 0, -thick), w.pt(s + half, 0), w.pt(s + half, spring),
               w.pt(s + half, spring, -thick), SHADE)
    # Dark foot, white base and impost wrap each pier.
    for u, v in zip(ends[::2], ends[1::2]):
        for z, h, grow, tint in ((0, .42, .1, PLINTH), (.42, .34, .08, TRIM), (spring - .2, .2, .09, TRIM)):
            w.box((u + v) / 2, z, v - u + 2 * grow, thick + 2 * grow, h, tint, out=-thick / 2)


def walls(m):
    body, full = plan(porch=False), plan()
    m.prism(body, 0, BAND, WALL, cap=False)
    m.prism(plan(.07, False), 0, .5, PLINTH)
    m.prism(full, BAND, SOFFIT, WALL, cap=False)
    # String course, frieze line and cornice run around every corner.
    m.prism(plan(.09), BAND, 3.95, TRIM, bottom=True)
    m.prism(plan(.2), 3.95, 4.12, TRIM, bottom=True)
    m.prism(plan(.08), 7.1, 7.22, TRIM, bottom=True)
    m.prism(plan(.16), 7.46, SOFFIT, TRIM, bottom=True)

    # Front, either side of the porch.
    w = m.wall((-BX, BS), (BX, BS))
    for x, a, b in ((-5.35, 1, 2), (5.35, 2, 1)):
        upper(m, w, BX + x, 2.7, a, 4)
        lower(m, w, BX + x, 2.7, b, 4)
    for x, tint in ((-1.85, PANE), (0, LAMP), (1.85, PANE)):
        w.panel(BX + x, .5, 1.05, 2.2, tint, .08)
        if m.detail:
            w.panel(BX + x, .5, .07, 2.2, WOOD, .1)
            w.panel(BX + x, 2.62, 1.2, .1, TRIM, .1)
    # Porch room above the arches.
    w = m.wall((-QX, QS), (QX, QS))
    for x, state in ((-1.8, 1), (0, 1), (1.8, 2)):
        upper(m, w, QX + x, 1.05, state)
    for side in (-1, 1):
        def wall(x, a, b):
            return m.wall((side * x, a if side > 0 else b), (side * x, b if side > 0 else a))

        def at(w, y, a, b):
            return y - a if side > 0 else b - y

        w = wall(QX, QS, BS)
        upper(m, w, w.length / 2, 2.4, 1 if side < 0 else 0, 4)
        # Front block: a broad opening, then a narrow one.
        w = wall(BX, BS, CS)
        for y, wide, leaves, a, b in ((-10.3, 2.6, 4, 2, 0), (-6.3, 1.25, 2, 1 if side > 0 else 0, 0)):
            upper(m, w, at(w, y, BS, CS), wide, a, leaves)
            lower(m, w, at(w, y, BS, CS), wide, b, leaves)
        # Cross-wing: three bays with a central side door.
        w = wall(CX, CS, CN)
        for i, y in enumerate((-2.3, .85, 4.0)):
            upper(m, w, at(w, y, CS, CN), 1.35, int(i == (0 if side < 0 else 2)))
            lower(m, w, at(w, y, CS, CN), 1.3, int(i == 2 and side < 0), door=i == 1)
        for y, a, b in ((CS, side * BX, side * CX), (CN, side * CX, side * BX)):
            w = m.wall((a, y), (b, y)) if side > 0 else m.wall((b, y), (a, y))
            upper(m, w, w.length / 2, 1.0)
            lower(m, w, w.length / 2, 1.0, door=y == CN)
        # Rear block: three even bays.
        w = wall(BX, CN, BN)
        for i, y in enumerate((7.7, 10.7, 13.7)):
            upper(m, w, at(w, y, CN, BN), 1.35, int((i + side) % 3 == 1))
            lower(m, w, at(w, y, CN, BN), 1.3, int(i == 0 and side > 0))
    w = m.wall((BX, BN), (-BX, BN))
    for x, state in ((-6, 1), (-1.25, 0), (1.25, 0), (6, 0)):
        upper(m, w, BX + x, 1.35, state)
    for x, state in ((-6, 0), (6, 1)):
        lower(m, w, BX + x, 1.4, state)
    for x in (-1.9, 1.9):
        lower(m, w, BX + x, 1.1)
    w.panel(BX, .42, 1.2, 2.3, WOOD, .09)


def porches(m):
    m.box(0, (QS + BS) / 2, 0, 2 * QX - .1, BS - QS - .1, .12, "8f8a80", bottom=False)
    m.quad((-QX, QS, BAND), (-QX, BS, BAND), (QX, BS, BAND), (QX, QS, BAND), "e8e1cf")
    arcade(m, (-QX, QS), (QX, QS), [QX - 1.85, QX, QX + 1.85], .55, 2.35)
    for a, b in (((QX, QS), (QX, BS)), ((-QX, BS), (-QX, QS))):
        arcade(m, a, b, [(BS - QS) / 2], 1.2, 2.0)
    m.light(0, (QS + BS) / 2, 3, 4.5, "ffc987")

    # Rear porch: broader arches below a parapeted terrace.
    m.box(0, (BN + RN) / 2, 0, 2 * RX - .1, RN - BN - .1, .15, "8f8a80", bottom=False)
    m.quad((-RX, BN, BAND), (-RX, RN, BAND), (RX, RN, BAND), (RX, BN, BAND), "e8e1cf")
    arcade(m, (RX, RN), (-RX, RN), [RX - 2.05, RX, RX + 2.05], .72, 2.2)
    for a, b in (((RX, BN), (RX, RN)), ((-RX, RN), (-RX, BN))):
        arcade(m, a, b, [(RN - BN) / 2], 1.2, 2.0)
    mid, deep = (BN + RN) / 2 + .1, RN - BN - .1
    m.box(0, mid, BAND, 2 * RX + .18, deep + .1, .4, TRIM)
    m.box(0, mid, 3.95, 2 * RX + .4, deep + .3, .17, TRIM, top="a7a39a")
    for x, y, a, b in ((0, RN - .12, 2 * RX, .24), (-RX + .12, mid - .12, .24, deep - .24),
                       (RX - .12, mid - .12, .24, deep - .24)):
        m.box(x, y, 4.12, a, b, .85, TRIM, bottom=False)
        m.box(x, y, 4.97, a + .16, b + .16, .13, TRIM)
    if m.detail:                       # plain framed panel, no lettering
        w = m.wall((RX, RN), (-RX, RN))
        w.panel(RX, 4.3, 5.7, .5, "dedacf", .02)
        w.panel(RX, 4.35, 5.6, .4, TRIM, .035)
    m.light(0, mid, 3, 4, "ffc987")


def roofs(m):
    outline = plan(INSET)
    m.sides(plan(), SOFFIT, outline, FASCIA, EAVE)
    m.sides(outline, FASCIA, outline, TOP, EAVE)
    high = TOP + PITCH * HX
    a, b = (0, S + HX, high), (0, N - HX, high)
    sw, se, ne, nw = [(x, y, TOP) for x, y in ((-HX, S), (HX, S), (HX, N), (-HX, N))]
    m.tri(sw, se, a, TILE)
    m.tri(ne, nw, b, TILE)
    m.quad(se, ne, b, a, TILE)
    m.quad(nw, sw, a, b, TILE)
    lines = [(a, b), (sw, a), (se, a), (ne, b), (nw, b)]
    # Equal pitches, so each lower ridge dies into the main slope between two valleys.
    half, mid = (WN - WS) / 2, (WN + WS) / 2
    z = TOP + PITCH * half
    for side in (-1, 1):
        p, q = (side * WX, WS, TOP), (side * WX, WN, TOP)
        r, s = (side * HX, WS, TOP), (side * HX, WN, TOP)
        tip, end = (side * (WX - half), mid, z), (side * (HX - half), mid, z)
        for face in ((p, q, tip), (r, p, tip, end), (q, s, end, tip)):
            face = face if side > 0 else face[::-1]
            (m.tri if len(face) == 3 else m.quad)(*face, TILE)
        lines += [(p, tip), (q, tip), (tip, end)]
    z = TOP + PITCH * PX
    p, q, r, s = (-PX, PS, TOP), (PX, PS, TOP), (PX, S, TOP), (-PX, S, TOP)
    tip, end = (0, PS + PX, z), (0, S + PX, z)
    m.tri(p, q, tip, TILE)
    m.quad(q, r, end, tip, TILE)
    m.quad(s, p, tip, end, TILE)
    lines += [(p, tip), (q, tip), (tip, end)]
    for u, v in lines:
        m.beam(u, v, .11, RIDGE, 5 if m.detail else 3)
    for x, y, h in (a, b):             # slim lightning rods on the ridge
        m.beam((x, y, h), (x, y, h + .8), .025, metal("55575a"), 3)


def fittings(m):
    m.cap([tuple(p) for p in PLACE["lot"]["ground"]], .03, PAVE)
    for x, y in ((-BX - .1, CS - .12), (BX + .1, CS - .12), (-QX - .12, BS - .1), (QX + .12, BS - .1),
                 (-BX - .1, CN + .12), (BX + .1, CN + .12)):
        if m.detail:
            m.beam((x, y, .1), (x, y, 7.6), .07, TRIM, 5)
    # Low dark lanterns stand before the front piers.
    for x in (-2.8, -.93, .93, 2.8):
        m.column(x, QS - 1, .03, .15, .7, "26272a", 6, upper=.13)
        if m.detail:
            m.column(x, QS - 1, .73, .17, .1, "26272a", 6, upper=.05)
        m.light(x, QS - 1, .5, 1.5, "ffc987")
    for x, y in ((-5.3, BS - .5), (5.3, BS - .5), (-CX - .5, .9), (CX + .5, .9),
                 (-BX - .5, 10.7), (BX + .5, 10.7)):
        m.light(x, y, 1.6, 2.6, "ffc27a")


def build(m):
    walls(m)
    porches(m)
    roofs(m)
    fittings(m)
