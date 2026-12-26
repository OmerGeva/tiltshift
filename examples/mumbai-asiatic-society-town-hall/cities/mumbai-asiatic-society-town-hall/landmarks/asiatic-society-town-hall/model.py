"""Asiatic Society of Mumbai Town Hall, 1833. Original simplified geometry.

Local +X runs south along Shahid Bhagat Singh Marg and -Y faces west to the
street and Horniman Circle. Plan envelope is approximate. Heights are estimates
from the 30 entrance steps and Doric proportions.
"""
from math import cos, pi, sin, tau

from art import (Wall, ashlar, clay, edges, glass, metal, rectangle, warm)

FRONT, FACE = -14.4, -18.6             # main wall, portico column line face
PLAN = [(-40, FRONT), (40, FRONT), (40, 18), (33, 18), (33, 23), (22, 23), (22, 18),
        (13.2, 18), (13.2, 14.8), (-17.5, 14.8), (-17.5, 18), (-40, 18)]
MASK = [(-40, FRONT), (-33, FRONT), (-33, FACE), (-20.8, FACE), (-20.8, FRONT), (-13.4, FRONT),
        (-13.4, FACE), (13.4, FACE), (13.4, FRONT), (20.8, FRONT), (20.8, FACE), (33, FACE),
        (33, FRONT)] + PLAN[1:]

PLACE = dict(
    name="Asiatic Society of Mumbai Town Hall",
    at=[72.8361833, 18.9318385],
    angle=-98.85,
    group="attraction",
    view=[0, -8, 7, 18.75, 63, 112],
    detail=60,
    replace=[[list(p) for p in MASK]],
    lot=dict(ground=[[-41, -19.6], [-15.6, -19.6], [-15.6, -29], [41, -29], [41, 19],
                     [34, 19], [34, 24], [21, 24], [21, 19], [-41, 19]], surface="plaza"),
)

WHITE = "efede6"
WALL = "e6e3da"
BASE = ashlar("e2dfd5")
TRIM = "f5f3ec"
SHADE = "cbc8bf"
STEP, RISER = ashlar("c2bfb5"), ashlar("a19e94")
TILE = clay("80584a")
DECK = "a9a69d"
IRON = metal("25282a")
SHUTTER = "aaa395"
CANOPY = "bdb5a6"
DARK = glass("353e42")
LAMP = warm("353e42")
VOID = "4b4a46"
GREEN = "667a48"

FLOOR = 4.8                            # 30 risers of 16 cm
COLUMN = 11.7
FRIEZE, CORNICE, TOP = 12.55, 13.6, 14.05
APEX = 17.0
CENTRAL = [3.4*(i-3.5) for i in range(8)]
WING = 26.9
ENDS = [3.3*(i-1.5) for i in range(4)]
SIDE = 14.8                            # outer face of the stair


def grow(ring, d):
    """Offset a counterclockwise right-angled ring outward."""
    out = []
    for i, (x, y) in enumerate(ring):
        (a, b), (c, e) = ring[i-1], ring[(i+1) % len(ring)]
        ux, uy = (x > a)-(x < a), (y > b)-(y < b)
        vx, vy = (c > x)-(c < x), (e > y)-(e < y)
        out.append((x+d*(uy+vy), y-d*(ux+vx)))
    return out


def column(m, x, y):
    """Fluted Doric shaft on the floor, with a round echinus and square abacus."""
    n = 32 if m.detail else 8
    rows = [(FLOOR, .62), (FLOOR+2.4, .6), (COLUMN-.62, .49)] if m.detail else [(FLOOR, .6), (COLUMN-.6, .49)]

    def ring(r):
        return [(x+r*(1 if i % 2 or not m.detail else .9)*cos(tau*i/n),
                 y+r*(1 if i % 2 or not m.detail else .9)*sin(tau*i/n)) for i in range(n)]
    for (z, r), (top, q) in zip(rows, rows[1:]):
        m.sides(ring(r), z, ring(q), top, TRIM)
    m.column(x, y, COLUMN-.62, .5, .37, TRIM, 12 if m.detail else 6, upper=.74, cap=False)
    m.box(x, y, COLUMN-.25, 1.56, 1.56, .25, TRIM, top=False)


def arcade(m, a, b, top, arches, width, spring, depth=.7, tint=BASE):
    """A wall from the ground with real round openings and reveals."""
    w = Wall(m, a, b)
    n = 10 if m.detail else 4
    at = 0
    for s in arches:
        left, right = s-width/2, s+width/2
        if left > at:
            w.panel((at+left)/2, 0, left-at, top, tint, 0)
        arc = [(s-width/2*cos(pi*i/n), spring+width/2*sin(pi*i/n)) for i in range(n+1)]
        for (s1, z1), (s2, z2) in zip(arc, arc[1:]):
            m.quad(w.pt(s1, z1), w.pt(s2, z2), w.pt(s2, top), w.pt(s1, top), tint)
        path = [(left, 0)]+arc+[(right, 0)]
        for (s1, z1), (s2, z2) in zip(path, path[1:]):
            m.quad(w.pt(s1, z1), w.pt(s1, z1, -depth), w.pt(s2, z2, -depth), w.pt(s2, z2), SHADE)
        at = right
    if at < w.length:
        w.panel((at+w.length)/2, 0, w.length-at, top, tint, 0)


def opening(m, w, s, z=FLOOR+.05, width=1.5, high=3.0, lit=False, hood=True, awning=True):
    """Tall louvred window, small moulded head and projecting sun canopy."""
    pane = LAMP if lit else DARK
    w.panel(s, z, width, high, pane, .04)
    if m.detail:
        for side in (-1, 1):
            w.panel(s+side*(width/2-.21), z, .42, high-.55, SHUTTER, .08)
        w.panel(s, z+high-.6, width, .1, TRIM, .1)
        w.panel(s, z, .08, high, TRIM, .1)
        if hood:
            w.box(s, z+high+.75, width+.95, .34, .2, TRIM, .17)
    elif not lit:
        w.panel(s, z, width*.6, high-.55, SHUTTER, .08)
    if awning:
        t, b, h = z+high+.3, z+high-.45, width/2+.22
        for f in (-1, 1) if m.detail else ():
            p = [w.pt(s+f*h, t, .03), w.pt(s+f*h, b, 1.05), w.pt(s+f*h, b-.3, 1.05), w.pt(s+f*h, b-.3, .03)]
            m.quad(*(p if f < 0 else p[::-1]), CANOPY)
        m.quad(w.pt(s-h, b, 1.05), w.pt(s+h, b, 1.05), w.pt(s+h, t, .03), w.pt(s-h, t, .03), CANOPY)
        if m.detail:
            w.panel(s, b-.3, 2*h, .3, TRIM, 1.05)


def lower(m, w, s, lit=False):
    """Segment-headed basement opening in the rusticated wall."""
    w.arch(s, 1.15, 1.45, 2.45, LAMP if lit else DARK, .04, 8 if m.detail else 4)
    if m.detail:
        w.panel(s, 1.15, .09, 2.3, SHUTTER, .08)
        w.box(s, .98, 1.8, .24, .17, TRIM, .12)


def railing(m, path, step=.42):
    if not m.detail:
        for a, b in zip(path, path[1:]):
            m.beam((*a[:2], a[2]+.95), (*b[:2], b[2]+.95), .07, IRON, 3)
        return
    for h, r in ((.98, .055), (.12, .035)):
        for a, b in zip(path, path[1:]):
            m.beam((*a[:2], a[2]+h), (*b[:2], b[2]+h), r, IRON, 4)
    for a, b in zip(path, path[1:]):
        length = sum((q-p)**2 for p, q in zip(a, b))**.5
        n = max(1, round(length/step))
        for i in range(n+1):
            p = [q+(r-q)*i/n for q, r in zip(a, b)]
            m.beam((p[0], p[1], p[2]+.1), (p[0], p[1], p[2]+.98), .027, IRON, 3)


def entablature(m, x0, x1, triglyphs):
    """Architrave, frieze and cornice of a projecting portico."""
    x, w = (x0+x1)/2, x1-x0
    y, d = (FACE+FRONT)/2, FRONT-FACE
    m.box(x, y, COLUMN, w, d, FRIEZE-COLUMN, TRIM, top=False)
    m.box(x, y+.06, FRIEZE, w-.12, d-.12, CORNICE-FRIEZE, WHITE, top=False, bottom=False)
    m.box(x, y-.33, CORNICE, w+1.3, d+.66, TOP-CORNICE, TRIM)
    if m.detail:
        m.box(x, y-.12, FRIEZE-.1, w+.16, d+.16, .1, TRIM, bottom=True)
        m.box(x, y-.12, CORNICE-.16, w+.5, d+.4, .16, SHADE, top=False)
        front = Wall(m, (x0, FACE+.12), (x1, FACE+.12))
        for i in range(triglyphs):
            s = .45+(w-.9)*i/(triglyphs-1)
            for j in (-1, 0, 1):
                front.box(s+.17*j, FRIEZE, .11, .1, CORNICE-FRIEZE-.16, TRIM, .05, False)


def portico_floor(m, x0, x1):
    m.quad((x0, FACE, FLOOR), (x1, FACE, FLOOR), (x1, FRONT, FLOOR), (x0, FRONT, FLOOR), STEP)


def body(m):
    m.prism(PLAN, 0, FLOOR, BASE, cap=False)
    main = [PLAN[0], PLAN[1], PLAN[2]]+PLAN[7:]          # full height, without the rear annexe
    m.sides(main, FLOOR, main, CORNICE, WALL)
    m.prism(grow(PLAN, .16), 0, .55, BASE, cap=TRIM)
    # String course and cornice are complete rings with a solid underside.
    for z0, z1, d, path in ((FLOOR-.22, FLOOR+.04, .16, main), (CORNICE, TOP, .55, main)):
        o = grow(path, d)
        m.sides(o, z0, o, z1, TRIM)
        m.cap(o, z1, TRIM, [path])
        for (p, q), (r, s) in zip(edges(o), edges(path)):
            m.quad((*q, z0), (*p, z0), (*r, z0), (*s, z0), SHADE)
    # Blocking course, with the end pavilions stepped up above it.
    inner = grow(main, -.6)
    m.sides(main, TOP, main, 14.85, WHITE)
    m.cap(main, 14.85, TRIM, [inner])
    for (p, q) in edges(inner):
        m.quad((*q, 14.3), (*p, 14.3), (*p, 14.85), (*q, 14.85), SHADE)
    m.cap(inner, 14.3, DECK)
    # Rear annexe.
    annexe = [(22, 18), (33, 18), (33, 23), (22, 23)]
    m.prism(annexe, FLOOR, 9.4, WALL, cap=DECK)
    o = grow(annexe, .25)
    m.prism(o, 9.4, 9.75, TRIM, cap=DECK, bottom=True)


def hip(m, x0, x1, y0, y1, z, top):
    """Low clay-tiled roof hidden behind the parapet from the street."""
    r = min(x1-x0, y1-y0)/2
    m.box((x0+x1)/2, (y0+y1)/2, 14.3, x1-x0-.5, y1-y0-.5, z-14.3, SHADE, top=False, bottom=False)
    a, b, c, d = (x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)
    if x1-x0 > y1-y0:
        y = (y0+y1)/2
        p, q = (x0+r, y, top), (x1-r, y, top)
        m.quad(a, b, q, p, TILE)
        m.quad(c, d, p, q, TILE)
        m.tri(b, c, q, TILE)
        m.tri(d, a, p, TILE)
    else:
        x = (x0+x1)/2
        p, q = (x, y0+r, top), (x, y1-r, top)
        m.quad(b, c, q, p, TILE)
        m.quad(d, a, p, q, TILE)
        m.tri(a, b, p, TILE)
        m.tri(c, d, q, TILE)
    if m.detail:
        m.beam(p, q, .13, CANOPY, 4)
        for e, f in ((a, p), (d, p if x1-x0 > y1-y0 else q), (b, q if x1-x0 > y1-y0 else p), (c, q)):
            m.beam(e, f, .1, CANOPY, 4)


def pediment(m):
    half, y, back = 14.05, FACE-.66, -8.6
    # Low attic shoulders seen behind the sloping cornice.
    m.box(0, (FRONT+back)/2, 14.3, 26, back-FRONT, 1.15, WHITE, top=DECK)
    m.tri((-half+.6, FACE+.1, TOP), (half-.6, FACE+.1, TOP), (0, FACE+.1, APEX-.5), TRIM)
    lift = .5
    for s in (-1, 1):
        e0, e1 = (s*half, y, TOP), (s*half, back, TOP)
        r0, r1 = (0, y, APEX-lift), (0, back, APEX-lift)
        up = lambda p: (p[0], p[1], p[2]+lift)
        faces = [(up(e0), up(r0), up(r1), up(e1)), (e0, r0, up(r0), up(e0)),
                 (e1, e0, up(e0), up(e1)), (r0, e0, (s*half, FACE+.1, TOP), (0, FACE+.1, APEX-lift))]
        tints = (DECK, TRIM, TRIM, SHADE)
        for f, tint in zip(faces, tints):
            m.quad(*(f if s < 0 else f[::-1]), tint)
        # the raised outer moulding
        if m.detail:
            m.beam((s*half, y-.02, TOP+lift), (0, y-.02, APEX), .1, TRIM, 4)
    m.tri((half, back, TOP+lift), (-half, back, TOP+lift), (0, back, APEX), WHITE)
    m.quad((half, back, TOP), (-half, back, TOP), (-half, back, TOP+lift), (half, back, TOP+lift), WHITE)
    if m.detail:                               # blank framed centre panel
        w = Wall(m, (-13, FACE+.1), (13, FACE+.1))
        for x in (-7, 7):
            w.panel(13+x, TOP, .07, 1.05, SHADE, .03)


def flagpole(m):
    y = -15.6
    m.box(0, y, APEX-.25, .7, .7, .5, TRIM)
    m.column(0, y, APEX+.2, .11, 5.8, TRIM, 8 if m.detail else 4, upper=.065)
    m.box(0, y, 23.0, .3, .3, .1, TRIM)
    if m.detail:
        for x in (-2.3, 2.3):
            for dy in (-2, 2.4):
                m.wire((0, y, APEX+1.9), (x, y+dy, APEX-.48), .018, IRON)


def stairs(m):
    n = 30 if m.detail else 10
    top, run = FACE-.5, 9.3
    for i in range(n):
        y0, y1 = top-run*(i+1)/n, top-run*i/n
        z = FLOOR*(n-i-1)/n
        rise = FLOOR/n
        m.quad((-SIDE+.4, y1, z), (SIDE-.4, y1, z), (SIDE-.4, y1, z+rise), (-SIDE+.4, y1, z+rise), RISER)
        if i < n-1:
            m.quad((-SIDE+.4, y0, z), (SIDE-.4, y0, z), (SIDE-.4, y1, z), (-SIDE+.4, y1, z), STEP)
    # Landing reaches past the colonnade at both ends.
    m.quad((-SIDE, top, FLOOR), (SIDE, top, FLOOR), (SIDE, FRONT, FLOOR), (-SIDE, FRONT, FLOOR), STEP)
    foot = top-run
    for s in (-1, 1):
        a, b = ((SIDE, top), (SIDE, FRONT)) if s > 0 else ((-SIDE, FRONT), (-SIDE, top))
        at = 3.05 if s > 0 else 1.65
        arcade(m, a, b, FLOOR, [at], 1.9, 2.1, 1.2)
        w = Wall(m, a, b)
        w.panel(at, 0, 1.9, 3.05, VOID, -1.2)
        x0, x1 = (SIDE-.4, SIDE) if s > 0 else (-SIDE, -SIDE+.4)
        for x, out in ((x0, -1), (x1, 1)):
            f = [(x, foot, 0), (x, top, 0), (x, top, FLOOR+.18), (x, foot, .45)]
            m.quad(*(f if out > 0 else f[::-1]), BASE)
        m.quad((x0, foot, .45), (x1, foot, .45), (x1, top, FLOOR+.18), (x0, top, FLOOR+.18), TRIM)
        m.quad((x0, foot, 0), (x1, foot, 0), (x1, foot, .45), (x0, foot, .45), TRIM)
        x = s*(SIDE-.2)
        m.box(x, foot-.25, 0, .7, .6, 1.55, TRIM)
        railing(m, [(x, foot, .45), (x, top, FLOOR+.1), (x, FRONT+.1, FLOOR)])


def pavilion(m, x):
    x0, x1 = x-6.1, x+6.1
    arcade(m, (x0, FACE), (x1, FACE), FLOOR, [2.8, 6.1, 9.4], 2.05, 2.3)
    arcade(m, (x1, FACE), (x1, FRONT), FLOOR, [2.1], 2.05, 2.3)
    arcade(m, (x0, FRONT), (x0, FACE), FLOOR, [2.1], 2.05, 2.3)
    portico_floor(m, x0, x1)
    m.quad((x0, FRONT, FLOOR-.3), (x1, FRONT, FLOOR-.3), (x1, FACE, FLOOR-.3), (x0, FACE, FLOOR-.3), SHADE)
    m.box(x, FACE-.05, FLOOR-.24, 12.5, .3, .28, TRIM)
    for c in ENDS:
        column(m, x+c, FACE+.85)
    entablature(m, x0+.2, x1-.2, 10)
    m.box(x, (FACE+FRONT)/2+.25, TOP, 12, FRONT-FACE+.3, 1.2, WHITE, top=DECK)
    railing(m, [(x0+.15, FRONT, FLOOR), (x0+.15, FACE+.12, FLOOR), (x1-.15, FACE+.12, FLOOR), (x1-.15, FRONT, FLOOR)])


def windows(m):
    front = Wall(m, (-40, FRONT), (40, FRONT))
    lit = {-38, -23.6, -10.2, 0, 3.4, 18.6, 30.2}
    xs = [3.4*i for i in range(-3, 4)]
    for s in (-1, 1):
        xs += [s*v for v in (15.6, 18.6, 23.6, 26.9, 30.2, 35, 38)]
    for x in xs:
        x = round(x, 2)
        door = abs(x) < 12
        opening(m, front, x+40, high=3.3 if door else 3.0, lit=x in lit)
        if not door:
            lower(m, front, x+40, x in (-26.9, 35))
        elif m.detail:                         # sunk panel above each portico door
            front.panel(x+40, FLOOR+5, 2.3, 1.15, SHADE, .025)
    if m.detail:
        for x in (-33.4, -20.2, 20.2, 33.4):   # rainwater pipes at the pavilions
            front.box(x+40, .6, .16, .16, CORNICE-.6, TRIM, .12, False)
    for k, (a, b, n) in enumerate((((40, FRONT), (40, 18), 8), ((-40, 18), (-40, FRONT), 8),
                                   ((13.2, 14.8), (-17.5, 14.8), 8), ((-17.5, 18), (-40, 18), 6),
                                   ((22, 18), (13.2, 18), 2), ((40, 18), (33, 18), 2))):
        w = Wall(m, a, b)
        for i in range(n):
            s = w.length*(i+.5)/n
            opening(m, w, s, lit=(i*5+k*3) % 7 == 1, awning=k < 2)
            lower(m, w, s, (i*3+k) % 8 == 2)
    w = Wall(m, (33, 23), (22, 23))
    for s in (2, 5.5, 9):
        opening(m, w, s, awning=False, lit=s == 5.5)
        lower(m, w, s)


def grounds(m):
    """South front garden behind its railing. The north forecourt is a drive."""
    x0, x1 = 16.2, 40.4
    m.box((x0+x1)/2, -23.6, .02, x1-x0, 8, .07, GREEN, bottom=False)
    m.box((x0+x1)/2, -27.8, 0, x1-x0, .3, .4, TRIM, bottom=False)
    railing(m, [(x0, -27.8, .4), (x1, -27.8, .4)], .8)
    for x, y, h in ((19, -25, 12), (24.6, -25.6, 13), (30.5, -24.8, 14.5), (36, -25.4, 12.5)):
        m.tree(x, y, 0, h, "palm")


def build(m):
    body(m)
    hip(m, -15.6, 12.2, -8.4, 13.4, 14.75, 16.5)
    hip(m, -38.6, -17.6, -12.8, 16.4, 14.75, 16.3)
    hip(m, 14.4, 38.6, -12.8, 16.4, 14.75, 16.3)
    for x in (-WING, WING):
        pavilion(m, x)
    for x in CENTRAL:
        column(m, x, FACE+.85)
    entablature(m, -13.0, 13.0, 22)
    pediment(m)
    flagpole(m)
    stairs(m)
    windows(m)
    grounds(m)
    for x in (-8.5, 0, 8.5):
        m.light(x, FACE+2.2, FLOOR+3.4, 6, "ffc98f")
