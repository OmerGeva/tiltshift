"""Homewood, a five-part Federal country house of 1801-03 on the Johns Hopkins campus.

Local +X runs along the ridge line of the five parts toward the family wing and
-Y faces the carriage drive. Plan extents and roof heights are lidar measurements,
heights are above 75.5 m survey elevation. Openings and trim are estimates.
"""
from math import cos, sin, pi
from art import brick, ashlar, glass, window, standing_seam

PLACE = dict(name="Homewood Museum", at=[-76.6189557, 39.3297516], angle=37.2,
             group="attraction", view=[0, -2, 3.5, 19.75, 57, -60], detail=52,
             anchor=[0, -2.5, 11.5],
             area=[(-20.5, -4.6), (-9, -4.6), (-9, -10.5), (-3.2, -10.5), (-3.2, -16),
                   (3.2, -16), (3.2, -10.5), (9, -10.5), (9, -4.6), (20.5, -4.6),
                   (20.5, 7.3), (-20.5, 7.3)],
             replace=[])

BRICK = brick("a5604a")
BASE = brick("8e5646")
WHITE = "eeeade"
TRIM = "e3ddcd"
STONE = ashlar("dcd5c5")
ROOF = standing_seam("7f9195")
DECK = standing_seam("a0a5a0")
LEAD = "9aa5a5"
SHUT = "29312f"
PANE = glass("40515a")
ROOM = window("53605f")
IRON = "2b2e2f"
FOOT = -.7          # walls continue below grade where the lawn falls away


def ring(x0, x1, y0, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def sash(m, w, s, z, wide, high, on=False, shutters=True, lintel=True, cols=3, rows=4):
    """White frame, dark or occupied pane, leaf shutters and a splayed stone head."""
    w.panel(s, z-.07, wide+.18, high+.14, WHITE, .035)
    w.panel(s, z, wide, high, ROOM if on else PANE, .06)
    if shutters:
        leaf = wide*.52
        for k in (-1, 1):
            x = s+k*(wide/2+.1+leaf/2)
            if m.detail:
                w.box(x, z-.04, leaf, .07, high+.08, SHUT, .045)
                for j in range(1, 6):
                    w.panel(x, z+high*j/6, leaf*.78, .035, "46514e", .085)
            else:
                w.panel(x, z-.04, leaf, high+.08, SHUT, .06)
    if lintel:
        z1 = z+high+.07
        a, b = wide/2+.1, wide/2+.24
        m.quad(w.pt(s-a, z1, .05), w.pt(s+a, z1, .05), w.pt(s+b, z1+.32, .05),
               w.pt(s-b, z1+.32, .05), TRIM)
        if m.detail:
            w.box(s, z1, .2, .1, .4, WHITE, .05)
    if m.detail:
        w.box(s, z-.19, wide+.32, .16, .12, TRIM, .06)
        for i in range(1, cols):
            w.panel(s-wide/2+wide*i/cols, z, .035, high, WHITE, .075)
        for j in range(1, rows):
            w.panel(s, z+high*j/rows-.0175, wide, .06 if j*2 == rows else .035, WHITE, .08)


def tablet(m, w, s, z, wide, high):
    w.panel(s, z, wide, high, TRIM, .04)


def arched(m, w, s, z, wide, high, tint, frame=.14, bars=True):
    n = 10 if m.detail else 6
    w.arch(s, z, wide+2*frame, high+frame, WHITE, .04, n)
    w.arch(s, z, wide, high, tint, .065, n)
    if m.detail and bars:
        spring = z+high-wide/2
        w.panel(s, spring-.03, wide, .06, WHITE, .085)
        for k in (-1, 1):
            w.panel(s+k*wide/6, z, .035, high-wide/2, WHITE, .08)
        for j in (1, 2, 3):
            w.panel(s, z+(spring-z)*j/4, wide, .035, WHITE, .085)
        for t in (.25, .5, .75):
            m.beam(w.pt(s, spring, .09), w.pt(s+wide*.48*cos(pi*t), spring+wide*.48*sin(pi*t), .09),
                   .018, WHITE, 3)


def cornice(m, x0, x1, y0, y1, wall, z, top, over=.35):
    """One profile per level, ending exactly under the measured eave."""
    g = lambda d: ring(x0+over-d, x1-over+d, y0+over-d, y1-over+d)
    mid = z+(top-z)*.55
    m.prism(g(.09), z, mid, WHITE, cap=False, bottom=True)
    m.prism(g(over-.02), mid, top, WHITE, cap=False, bottom=True)
    if m.detail:                       # tooth course under the overhang
        for w in m.walls(g(.09)):
            n = int(w.length/.42)
            for i in range(n):
                w.box((i+.5)*w.length/n, mid-.13, .17, .12, .12, TRIM, .06)


def dormer(m, w, s, back=2.95, on=False):
    """Round-headed attic dormer with a level barrel roof running into the slope."""
    r, spring, foot = .58, 7.74, 6.95
    n = 10 if m.detail else 6
    prof = [(s+r, foot), (s+r, spring)]
    prof += [(s+r*cos(pi*i/n), spring+r*sin(pi*i/n)) for i in range(1, n)]
    prof += [(s-r, spring), (s-r, foot)]
    for (a, z), (b, y) in zip(prof, prof[1:]):
        m.quad(w.pt(a, z, 0), w.pt(a, z, -back), w.pt(b, y, -back), w.pt(b, y, 0), LEAD)
    w.arch(s, foot, 2*r, spring+r-foot, WHITE, 0, n)
    w.arch(s, foot+.24, .8, .83, ROOM if on else PANE, .03, n)
    if m.detail:
        for i in range(n):
            a, b = pi*i/n, pi*(i+1)/n
            m.beam(w.pt(s+r*cos(a), spring+r*sin(a), .02), w.pt(s+r*cos(b), spring+r*sin(b), .02),
                   .045, WHITE, 4)
        w.panel(s, foot+.24, .035, .8, WHITE, .045)
        w.panel(s, spring-.08, .8, .035, WHITE, .05)


def chimney(m, x, y, z, w, d, top):
    m.box(x, y, z, w, d, top-.22-z, BASE, top=False, bottom=False)
    m.box(x, y, top-.22, w+.14, d+.14, .22, BASE)
    m.box(x, y, top-.01, w*.62, d*.5, .02, "332e2b", bottom=False)


def gable(m, half, eave, ridge, front, side_back, ridge_back, tint, s=1):
    """Two slopes that end along the main roof. s=-1 mirrors toward +Y."""
    a, b = (-half, front, eave), (half, front, eave)
    c, d = (half, side_back, eave), (-half, side_back, eave)
    p, q = (0, front, ridge), (0, ridge_back, ridge)
    if s > 0:
        m.quad(b, c, q, p, tint)
        m.quad(d, a, p, q, tint)
    else:
        m.quad(c, b, p, q, tint)
        m.quad(a, d, q, p, tint)


def shaft(m, x, y, z, top, r=.24):
    n = 14 if m.detail else 8
    m.box(x, y, z, .66, .66, .14, WHITE, bottom=False)
    if m.detail:
        m.column(x, y, z+.14, .3, .1, WHITE, n)
        m.column(x, y, top-.3, r*1.12, .14, WHITE, n)
    m.column(x, y, z+.14, r, top-.3-z, WHITE, n, upper=r*.84, cap=False)
    m.box(x, y, top-.16, .6, .6, .16, WHITE)


def railing(m, a, b, high, tint, step, r=.03, post=.018):
    """Sloping or level guard. Coarse level keeps the handrail and end posts."""
    up = lambda p, h: (p[0], p[1], p[2]+h)
    m.beam(up(a, high), up(b, high), r, tint, 4)
    m.beam(up(a, .12), up(b, .12), r*.7, tint, 4)
    size = sum((q-p)**2 for p, q in zip(a, b))**.5
    n = max(1, round(size/step)) if m.detail else 1
    for i in range(n+1):
        p = tuple(u+(v-u)*i/n for u, v in zip(a, b))
        m.beam(p, up(p, high), post if 0 < i < n else post*1.6, tint, 4)


def main_block(m):
    x, y0, y1 = 9., -10.45, 5.5            # measured eave rectangle
    body = ring(-x+.35, x-.35, y0+.35, y1-.35)
    m.prism(body, FOOT, 1.5, BASE, cap=False)
    m.prism(body, 1.5, 6.45, BRICK, cap=False)
    m.prism(ring(-x+.3, x-.3, y0+.3, y1-.3), 1.5, 1.7, TRIM)
    cornice(m, -x, x, y0, y1, None, 6.35, 6.9)
    # Steep outer hips, then the almost level upper deck.
    outer, deck = ring(-x, x, y0, y1), ring(-x+4.5, x-4.5, y0+4.5, y1-4.5)
    m.sides(outer, 6.9, deck, 8.95, ROOF)
    m.prism(deck, 8.95, 9.13, DECK, roof=ring(-1.6, 1.6, -4.0, -1.0))
    for cx in (-3., 3.):
        for cy in (-5.6, .7):
            chimney(m, cx, cy, 8.5, .72, .95, 10.65)

    south, east, north, west = m.walls(body)
    mid = south.length/2
    for k, s in enumerate((-7.15, -4.65, 4.65, 7.15)):
        sash(m, south, mid+s, 2.3, 1.08, 2.45, on=k == 1)
        tablet(m, south, mid+s, 5.55, 1.1, .4)
        sash(m, south, mid+s, .3, 1.0, .72, shutters=False, lintel=False, rows=2)
        sash(m, north, mid+s, 2.3, 1.08, 2.45, on=k == 2)
        sash(m, north, mid+s, .3, 1.0, .72, shutters=False, lintel=False, rows=2)
    # The flanks show two tall windows forward of each hyphen, one behind it.
    for w, flip in ((east, 1), (west, -1)):
        for j, y in enumerate((-8.3, -5.2, 4.25)):
            s = y-body[0][1] if flip > 0 else body[2][1]-y
            narrow = y > 0
            sash(m, w, s, 2.3, .62 if narrow else 1.08, 2.45, on=flip > 0 and j == 0)
            if not narrow:
                tablet(m, w, s, 5.55, 1.1, .4)
    # Eight attic dormers stand just inside the measured eave.
    i = .42
    face = ring(-x+i, x-i, y0+i, y1-i)
    s, e, n, w = m.walls(face)
    for k in (-1, 1):
        dormer(m, s, s.length/2+k*4.3, on=k > 0)
        dormer(m, n, n.length/2+k*4.3)
        dormer(m, e, -3.0+k*3.6-face[0][1], on=k > 0)
        dormer(m, w, face[2][1]-(-3.0+k*3.6))


def south_portico(m):
    front, back = -12.95, -10.1
    # Brick podium, stone deck and full-width marble stair.
    m.box(0, -11.5, FOOT, 5.9, 2.8, 1.45-FOOT, BASE, top=False, bottom=False)
    m.box(0, -11.5, 1.45, 6.05, 2.95, .2, STONE)
    for i in range(8):
        y = -12.975-i*.365
        m.box(0, y-.1825, FOOT, 5.3, .365, 1.45-i*.183-FOOT, STONE, bottom=False)
    for k in (-1, 1):
        x = k*2.72
        w = m.wall((k*2.95, back if k < 0 else -12.9), (k*2.95, -12.9 if k < 0 else back))
        sash(m, w, 1.4, .3, 1.1, .72, shutters=False, lintel=False, rows=2)
        railing(m, (k*2.85, back, 1.65), (k*2.85, -12.75, 1.65), .95, IRON, .16)
        railing(m, (x, -12.95, 1.6), (x*1.06, -15.85, .16), .95, IRON, .18)
    for x in (-2.6, -.95, .95, 2.6):
        shaft(m, x, -12.45, 1.65, 6.05)
    for x in (-2.6, 2.6):
        m.box(x, -10.18, 1.65, .5, .16, 4.4, WHITE, bottom=False)
    # Entablature and pediment. The soffit closes the porch ceiling.
    m.prism(ring(-2.9, 2.9, -12.75, -10.1), 6.05, 6.6, WHITE, cap=False, bottom=True)
    m.prism(ring(-3.05, 3.05, front, -10.1), 6.6, 6.88, WHITE, cap=False, bottom=True)
    m.tri((-3.05, -12.72, 6.88), (3.05, -12.72, 6.88), (0, -12.72, 7.98), WHITE)
    m.quad((-3.05, front, 6.88), (3.05, front, 6.88), (3.05, -12.72, 6.88), (-3.05, -12.72, 6.88), TRIM)
    gable(m, 3.08, 6.92, 8.07, front, -10.4, -7.9, ROOF)
    for k in (-1, 1):                       # raking cornice
        p, q = (k*3.05, 6.86), (0, 8.01)
        f = [(p[0], front, p[1]-.0), (q[0], front, q[1]), (q[0], front, q[1]-.26), (p[0]-k*.62, front, p[1])]
        m.quad(*(f if k < 0 else f)[::(-1 if k < 0 else 1)], TRIM)
        g = [(a, -12.72, c) for a, _, c in f]
        m.quad(*((f[3], f[2], g[2], g[3]) if k < 0 else (f[2], f[3], g[3], g[2])), WHITE)
    if m.detail:
        w = m.wall((-3, -12.72), (3, -12.72))
        for i in range(12):
            a, b = 2*pi*i/12, 2*pi*(i+1)/12
            m.tri(w.pt(3, 7.38, .04), w.pt(3+.23*cos(a), 7.38+.23*sin(a), .04),
                  w.pt(3+.23*cos(b), 7.38+.23*sin(b), .04), PANE)
        for i in range(16):
            m.box(-2.8+i*5.6/15, -12.82, 6.47, .16, .13, .12, TRIM)
    # Painted entrance wall, round-headed centre door and sidelights.
    w = m.wall((-2.95, back), (2.95, back))
    w.panel(2.95, 1.65, 5.3, 4.4, WHITE, .03)
    w.arch(2.95, 1.65, 1.62, 3.45, TRIM, .05, 12 if m.detail else 6)
    w.arch(2.95, 1.65, 1.2, 3.2, ROOM, .07, 12 if m.detail else 6)
    w.box(2.95, 1.65, 1.2, .08, 2.45, "5b4636", .1)
    for k in (-1, 1):
        w.panel(2.95+k*1.75, 2.45, .5, 2.2, PANE, .06)
        if m.detail:
            for j in range(1, 5):
                w.panel(2.95+k*1.75, 2.45+j*.44, .5, .035, WHITE, .08)
            for z in (1.8, 2.95):
                w.panel(2.95+k*.28, z, .4, .95, "765d49", .15)
    m.light(0, -11.6, 5.3, 5.5, "ffc98d")


def north_porch(m):
    # Flat-roofed porch, set below the smaller brick pediment in the main roof.
    m.prism(ring(-3.55, 3.55, 5.1, 8.4), FOOT, 1.45, WHITE, cap=False)
    m.prism(ring(-3.65, 3.65, 5.1, 8.5), 1.45, 1.65, STONE, bottom=True)
    for i in range(7):
        y = 8.5+i*.34
        m.box(0, y+.17, FOOT, 2.3, .34, 1.45-i*.2-FOOT, STONE, bottom=False)
    for k in (-1, 1):
        x = k*1.3
        lo, hi = x-.13, x+.13
        a = [(lo, 8.5), (hi, 8.5), (hi, 10.9), (lo, 10.9)]
        z = (1.65, 1.65, .3, .3)
        m.quad(*[(*p, h) for p, h in zip(a, z)], WHITE)
        for i in range(4):
            j = (i+1) % 4
            m.quad((*a[i], FOOT), (*a[j], FOOT), (*a[j], z[j]), (*a[i], z[i]), WHITE)
        railing(m, (x, 8.5, 1.6), (x, 10.75, .36), .85, WHITE, .26, .07, .05)
        railing(m, (x, 8.3, 1.65), (k*3.4, 8.3, 1.65), .85, WHITE, .26, .07, .05)
        railing(m, (k*3.4, 5.3, 1.65), (k*3.4, 8.3, 1.65), .85, WHITE, .26, .07, .05)
        m.box(x, 10.85, FOOT, .34, .34, 1.35-FOOT, WHITE, bottom=False)
        for c in (1.45, 3.3):
            shaft(m, k*c, 8.05, 1.65, 5.6, .21)
    m.prism(ring(-3.55, 3.55, 5.1, 8.4), 5.6, 6.0, WHITE, cap=False, bottom=True)
    m.prism(ring(-3.75, 3.75, 5.1, 8.62), 6.0, 6.35, WHITE, cap="cfd1ca", bottom=True)
    if m.detail:
        w = m.wall((3.55, 8.4), (-3.55, 8.4))
        for i in range(17):
            w.box(.2+i*6.7/16, 5.88, .17, .12, .12, TRIM, .06)
    gable(m, 3.2, 7.0, 8.13, 5.55, 5.3, 2.8, ROOF, -1)
    m.tri((3.0, 5.35, 6.9), (-3.0, 5.35, 6.9), (0, 5.35, 7.98), BRICK)
    for k in (-1, 1):
        f = [(k*3.2, 5.55, 6.96), (0, 5.55, 8.09), (0, 5.55, 7.8), (k*2.4, 5.55, 6.96)]
        m.quad(*(f if k < 0 else f[::-1]), WHITE)
        g = [(a, 5.35, c) for a, _, c in f]
        m.quad(*((f[2], f[3], g[3], g[2]) if k < 0 else (f[3], f[2], g[2], g[3])), WHITE)
    w = m.wall((3, 5.35), (-3, 5.35))
    n = 10 if m.detail else 6
    for i in range(n):
        a, b = pi*i/n, pi*(i+1)/n
        m.tri(w.pt(3, 7.02, .05), w.pt(3+.58*cos(a), 7.02+.58*sin(a), .05),
              w.pt(3+.58*cos(b), 7.02+.58*sin(b), .05), PANE)
    w = m.wall((3.2, 5.15), (-3.2, 5.15))
    w.panel(3.2, 1.65, 6.4, 3.95, WHITE, .03)
    # Broad semicircular fan across door and sidelights.
    w.panel(3.2, 1.65, 2.5, 2.2, TRIM, .05)
    for i in range(n):
        a, b = pi*i/n, pi*(i+1)/n
        for r, tint, o in ((1.25, TRIM, .05), (1.08, ROOM, .075)):
            m.tri(w.pt(3.2, 3.88, o), w.pt(3.2+r*cos(a), 3.88+r*sin(a), o),
                  w.pt(3.2+r*cos(b), 3.88+r*sin(b), o), tint)
        if m.detail and i:
            m.beam(w.pt(3.2, 3.88, .09), w.pt(3.2+1.08*cos(a), 3.88+1.08*sin(a), .09), .018, WHITE, 3)
    w.panel(3.2, 1.65, 1.1, 2.12, SHUT, .08)
    for k in (-1, 1):
        w.panel(3.2+k*.9, 2.2, .32, 1.55, PANE, .08)
    m.light(0, 7, 5.0, 4.5, "ffc98d")


def wing(m, k):
    cx, y0, y1 = k*16.82, -4.5, 7.2         # measured eave rectangle, 7.1 by 11.7 m
    x0, x1 = cx-3.55, cx+3.55
    body = ring(x0+.3, x1-.3, y0+.3, y1-.3)
    m.prism(body, FOOT, .95, BASE, cap=False)
    m.prism(body, .95, 5.3, BRICK, cap=False)
    m.prism(ring(x0+.25, x1-.25, y0+.25, y1-.25), .95, 1.12, TRIM)
    cornice(m, x0, x1, y0, y1, None, 5.22, 5.68, .3)
    a, b = (cx, y0+3.55, 7.15), (cx, y1-3.55, 7.15)
    p = [(*q, 5.68) for q in ring(x0, x1, y0, y1)]
    m.tri(p[0], p[1], a, ROOF)
    m.quad(p[1], p[2], b, a, ROOF)
    m.tri(p[2], p[3], b, ROOF)
    m.quad(p[3], p[0], a, b, ROOF)
    chimney(m, k*16.45, -.15, 6.5, 1.3, .72, 8.72)
    south, east, north, west = m.walls(body)
    for j, s in enumerate((-1.45, 1.45)):
        sash(m, south, 3.25+s, 1.75, .92, 1.75, on=k > 0 and j == 0)
        tablet(m, south, 3.25+s, 4.25, .95, .4)
        tablet(m, north, 3.25+s, 4.25, .95, .4)
        if k < 0 and j == 1:                # service door on the kitchen wing
            north.panel(3.25+s, .95, 1.1, 2.2, WHITE, .04)
            north.panel(3.25+s, 1.0, .84, 2.02, SHUT, .06)
            north.box(3.25+s, FOOT, 1.6, 1.1, .92-FOOT, STONE, .55)
        else:
            sash(m, north, 3.25+s, 1.75, .92, 1.75)
    outer = east if k > 0 else west
    for j, t in enumerate((.18, .5, .82)):
        sash(m, outer, outer.length*t, 1.75, .92, 1.75, on=k < 0 and j == 1)
        tablet(m, outer, outer.length*t, 4.25, .95, .4)


def hyphen(m, k):
    a, b = sorted((k*8.6, k*13.62))
    y0, y1, eave, ridge = -3.3, 3.4, 3.65, 5.2
    f, r = y0+.25, y1-.25
    for w in (m.wall((a, f), (b, f)), m.wall((b, r), (a, r))):
        n = w.length
        m.quad(w.pt(0, FOOT), w.pt(n, FOOT), w.pt(n, .95), w.pt(0, .95), BASE)
        m.quad(w.pt(0, .95), w.pt(n, .95), w.pt(n, 3.4), w.pt(0, 3.4), BRICK)
        w.panel(n/2, .95, n, .17, TRIM, .05)
        w.box(n/2, 3.35, n, .32, .29, WHITE, .09)
    m.quad((a, y0, eave), (b, y0, eave), (b, .05, ridge), (a, .05, ridge), ROOF)
    m.quad((b, y1, eave), (a, y1, eave), (a, .05, ridge), (b, .05, ridge), ROOF)
    south = m.wall((a, f), (b, f))
    c = (8.65+13.57)/2-8.6 if k > 0 else 13.62-(8.65+13.57)/2
    arched(m, south, c, .95, .95, 2.25, SHUT, bars=False)
    if m.detail:
        for j in range(12):
            south.panel(c, 1.05+j*.14, .8, .03, "46514e", .08)
    south.box(c, FOOT, 1.35, .9, .92-FOOT, STONE, .45)
    for s in (-1.6, 1.6):
        south.panel(c+s, 1.5, 1.28, 1.08, WHITE, .038)
        for e in (-.49, .49):
            south.panel(c+s+e, 1.58, .2, .92, PANE, .06)
        arched(m, south, c+s, 1.55, .66, 1.42, ROOM if k > 0 and s > 0 else PANE, .1)
        if m.detail:
            south.box(c+s, 1.38, 1.42, .16, .12, TRIM, .06)
    north = m.wall((b, r), (a, r))
    for s in (-1.15, 1.15):
        sash(m, north, north.length/2+s, 1.55, .85, 1.35, lintel=False)


def build(m):
    main_block(m)
    south_portico(m)
    north_porch(m)
    for k in (-1, 1):
        wing(m, k)
        hyphen(m, k)
