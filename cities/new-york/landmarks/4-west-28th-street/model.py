"""Four West 28th Street: an 1862 row house refaced as Queen Anne shops and flats.

Local +Y faces West 28th Street, +X faces Fifth Avenue. Front elevation
positions run from the Fifth Avenue corner, as seen from the street.
"""
from math import cos, pi, sin

from art import brick, clay, glass, metal, warm, window

PLACE = dict(name="4 West 28th Street", at=[-73.9880279, 40.7447505],
             angle=-29.01, group="building", view=[0, 10, 9, 20.5, 50, 168],
             detail=52, replace=[[-.02, 0, 7.2, 28]])

WEST, EAST, FRONT, REAR = -3.91, 3.87, 14.4, -14.66
COURT, WING = .55, -6.2             # light court edge, back of the full-width block
WIDTH = EAST - WEST
# Lidar roof profile: raised cornice deck, then a gentle fall to the rear.
ROOF = [(FRONT, 17.8), (13.1, 17.6), (12.7, 17.0), (3, 16.4), (WING, 16.5)]

RED = brick("a2464b")
SIDE = brick("8d6a5b")
STONE = "abb6ac"
HOOD = "717a70"
GREEN = "2f4f45"
FRAME = "34383a"
TAN = clay("a8906f")
SILVER = "d3d2cb"
DARK = glass("42525a")
BLIND = glass("8b918d")


def roof_at(y):
    for (a, h), (b, k) in zip(ROOF, ROOF[1:]):
        if b <= y <= a:
            return h + (k - h) * (a - y) / (a - b)
    return ROOF[-1][1]


def shell(m):
    """The front block, one owner for every outside face."""
    m.quad((EAST, FRONT, 0), (WEST, FRONT, 0), (WEST, FRONT, ROOF[0][1]),
           (EAST, FRONT, ROOF[0][1]), RED)
    m.quad((WEST, WING, 0), (EAST, WING, 0), (EAST, WING, 16.5), (WEST, WING, 16.5), SIDE)
    for (a, h), (b, k) in zip(ROOF, ROOF[1:]):
        m.quad((WEST, a, h), (WEST, b, k), (EAST, b, k), (EAST, a, h), SILVER)
        m.quad((WEST, a, 0), (WEST, b, 0), (WEST, b, k), (WEST, a, h), SIDE)
        m.quad((EAST, b, 0), (EAST, a, 0), (EAST, a, h), (EAST, b, k), SIDE)


def block(m, x0, x1, y0, y1, z0, z1, tint, top=None):
    m.box((x0+x1)/2, (y0+y1)/2, z0, x1-x0, y1-y0, z1-z0, tint, top=top, bottom=False)


def sash(m, w, s, z, wide, high, pane, transom=False):
    """Dark sash set behind the stone surround."""
    w.panel(s, z, wide, high, FRAME, .03)
    if m.detail:
        meeting = z + high * (.41 if transom else .49)
        w.panel(s, z+.09, wide-.18, meeting-z-.13, pane, .06)
        upper = z + high*.79 if transom else z+high-.09
        w.panel(s, meeting+.04, wide-.18, upper-meeting-.04, pane, .06)
        if transom:
            w.panel(s, upper+.08, wide-.18, z+high-.09-upper-.08, DARK, .06)
    else:
        w.panel(s, z+.09, wide-.18, high-.18, pane, .07)


def teeth(w, edge, side, z, top, wide=.15, course=.4):
    """Alternating long quoins growing out of a plain stone strip."""
    n = int((top-z)/course)
    step = (top-z)/n
    for i in range(0, n, 2):
        w.box(edge+side*wide/2, z+i*step, wide, .12, step, STONE, .06)


def surround(m, w, left, right, z, top, jamb=.19):
    for edge, side in ((left, -1), (right, 1)):
        w.box(edge+side*jamb/2, z, jamb, .12, top-z, STONE, .06)
        if m.detail:
            teeth(w, edge+side*jamb, side, z, top-.1)
    w.box((left+right)/2, top, right-left+2*jamb, .12, .42, STONE, .06)
    w.box((left+right)/2, top+.42, right-left+2*jamb+.24, .3, .16, HOOD, .15)


def upper_front(m, w):
    # Corner quoins from the shop cornice to the frieze.
    for edge, side in ((0, 1), (WIDTH, -1)):
        w.box(edge+side*.11, 7.45, .22, .12, 9.23, STONE, .06)
        if m.detail:
            teeth(w, edge+side*.22, side, 7.45, 14.2)
            teeth(w, edge+side*.22, side, 14.45, 16.6)

    # Paired bay, linked through floors three and four by carved panels.
    surround(m, w, 1.4, 3.98, 7.45, 13.3)
    w.box(2.69, 7.45, .28, .12, 5.85, STONE, .06)
    for s, low, high in ((1.975, BLIND, DARK), (3.405, window("d1b57f"), BLIND)):
        sash(m, w, s, 7.55, 1.15, 2.42, low, True)
        sash(m, w, s, 11.2, 1.15, 2.1, high)
        w.box(s, 9.97, 1.15, .1, 1.1, STONE, .05)
        w.panel(s, 10.24, 1.02, .55, TAN, .13)
        if m.detail:                            # simplified relief, not a copy
            for d in (-.31, 0, .31):
                m.beam(w.pt(s+d, 10.51, .12), w.pt(s+d, 10.51, .2), .13, clay("c0aa88"), 7)
    w.box(2.69, 11.03, 2.58, .24, .13, HOOD, .12)
    w.box(2.69, 9.93, 2.58, .2, .1, HOOD, .1)

    # Single bay, with a half bowl beneath its fourth-floor window.
    surround(m, w, 5.22, 6.36, 7.45, 9.97)
    sash(m, w, 5.79, 7.55, 1.14, 2.42, BLIND, True)
    surround(m, w, 5.22, 6.36, 11.25, 13.3)
    sash(m, w, 5.79, 11.2, 1.14, 2.1, window("d9bd89"))
    n = 10 if m.detail else 5
    profile = ((.3, 10.72, .12), (.72, 10.9, .3), (.92, 11.16, .42), (.98, 11.27, .46))
    for (r, z, d), (q, y, e) in zip(profile, profile[1:]):
        for i in range(n):
            a, b = pi*i/n, pi*(i+1)/n
            m.quad(w.pt(5.79-r*cos(a), z, d*sin(a)), w.pt(5.79-r*cos(b), z, d*sin(b)),
                   w.pt(5.79-q*cos(b), y, e*sin(b)), w.pt(5.79-q*cos(a), y, e*sin(a)), TAN)
    for i in range(n):
        a, b = pi*i/n, pi*(i+1)/n
        m.tri(w.pt(5.79, 11.27), w.pt(5.79-.98*cos(a), 11.27, .46*sin(a)),
              w.pt(5.79-.98*cos(b), 11.27, .46*sin(b)), TAN)

    # Three separate windows on the top floor share a continuous sill.
    w.box(WIDTH/2, 14.24, WIDTH, .26, .17, HOOD, .13)
    for s, pane in ((1.72, DARK), (3.6, window("c9b183")), (5.79, DARK)):
        surround(m, w, s-.46, s+.46, 14.41, 16.0, .18)
        sash(m, w, s, 14.41, .92, 1.59, pane)

    # Frieze, dentils, brackets and deep green cornice.
    w.box(WIDTH/2, 16.68, WIDTH, .2, .11, HOOD, .1)
    w.box(WIDTH/2, 16.79, WIDTH, .1, .42, STONE, .05)
    w.box(WIDTH/2, 17.21, WIDTH, .22, .58, GREEN, .11)
    w.box(WIDTH/2, 17.79, WIDTH, .72, .17, GREEN, .36)
    w.box(WIDTH/2, 17.96, WIDTH, .96, .19, "3d6153", .38, "566a60")
    if m.detail:
        for i in range(30):
            w.box(.13+i*(WIDTH-.26)/29, 17.27, .13, .1, .15, GREEN, .27)
        for i in range(12):
            w.box(.25+i*(WIDTH-.5)/11, 17.5, .19, .4, .29, "3d6153", .42)
        for s, z in ((3.62, 11.24), (5.72, 7.6), (5.79, 11.24), (3.63, 14.41)):
            w.box(s, z, .62, .46, .4, "d6d7d0", .3)
            w.panel(s, z+.05, .5, .3, "8d9491", .54)


def shopfront(m, w):
    # Pale two-story base, projecting a little from the brick.
    b = m.wall(w.xy(0, .16), w.xy(WIDTH, .16))
    block(m, WEST, EAST, FRONT, FRONT+.16, 0, 7.3, STONE)
    b.box(WIDTH/2, 7.27, WIDTH, .34, .18, HOOD, .02)

    # Second-floor show window in a dark frame with rounded upper corners.
    x0, x1, z0, z1, r = .42, 7.3, 4.42, 6.82, .42
    ring = [(x0, z0), (x1, z0)]
    ring += [(x1-r+r*cos(a), z1-r+r*sin(a)) for a in (0, pi/6, pi/3, pi/2)]
    ring += [(x0+r+r*cos(a), z1-r+r*sin(a)) for a in (pi/2, 2*pi/3, 5*pi/6, pi)]
    mid = b.pt((x0+x1)/2, (z0+z1)/2, .05)
    for p, q in zip(ring, ring[1:]+ring[:1]):
        m.tri(mid, b.pt(*p, .05), b.pt(*q, .05), GREEN)
    b.box((x0+x1)/2, 4.29, x1-x0+.2, .24, .14, GREEN, .1)
    b.panel(1.2, 4.6, 1.2, 1.55, window("c9b48b"), .09)
    b.panel(2.86, 4.55, 1.42, 2.05, DARK, .09)
    b.panel(4.36, 4.55, 1.42, 2.05, DARK, .09)
    b.panel(6.3, 4.6, 1.45, 1.6, DARK, .09)
    for s in (2.0, 5.3):
        b.box(s, 4.43, .17, .16, 2.38, GREEN, .08)
    if m.detail:
        for s in (1.2, 6.3):
            b.panel(s, 4.6, .06, 1.58, FRAME, .12)
            b.panel(s, 6.27, 1.2, .3, "3d6153", .09)
        for s in (1.0, 3.85, 6.55):               # small facade floodlights
            b.box(s, 6.98, .26, .28, .15, "555b58", .2)

    # Glazed shop, separate flats entrance and simple pediment.
    b.panel(2.75, .02, 4.7, 3.5, "25292b", .05)
    b.panel(6.32, .02, 2.1, 3.42, "1f2325", .05)
    for s, wide, z, high, pane in (
            (.88, .66, .3, 2.25, DARK), (1.62, .66, .3, 2.25, warm("a97c4b")),
            (1.25, 1.45, 2.72, .6, DARK),
            (2.88, 1.3, .62, 1.95, warm("b28552")), (4.3, 1.3, .62, 1.95, DARK),
            (2.88, 1.3, 2.72, .6, DARK), (4.3, 1.3, 2.72, .6, DARK),
            (6.32, .95, .9, 1.35, DARK), (6.32, 1.15, 2.65, .5, warm("c39861"))):
        b.panel(s, z, wide, high, pane, .09)
    if m.detail:
        b.box(3.58, .02, 2.95, .16, .4, "303537", .12)
        for s in (2.12, 3.58, 5.05):
            b.box(s, .02, .1, .14, 3.4, "3b4143", .1)
        b.box(2.75, 2.58, 4.6, .14, .1, "3b4143", .1)
        for s in (5.45, 7.2):
            b.box(s, .02, .32, .16, 3.42, "191c1e", .12)
    a, c, e = (5.17, 3.44), (7.47, 3.44), (6.32, 4.06)
    m.tri(b.pt(*a, .26), b.pt(*c, .26), b.pt(*e, .26), STONE)
    for p, q in ((a, c), (c, e), (e, a)):
        m.quad(b.pt(*p, .02), b.pt(*q, .02), b.pt(*q, .26), b.pt(*p, .26), HOOD)
    if m.detail:
        m.beam(b.pt(*a, .28), b.pt(*e, .28), .06, HOOD, 4)
        m.beam(b.pt(*c, .28), b.pt(*e, .28), .06, HOOD, 4)
        b.box(6.32, 3.5, .34, .12, .6, "c8c6b8", .32)
    m.light(*b.pt(3.4, 2.4, .9), 3.2, "ffbd7c")


def back(m):
    """Lidar rear wing, two-story court roof and one-story yard addition."""
    block(m, COURT, EAST, -12.9, WING, 0, 16.5, SIDE, SILVER)
    block(m, WEST, COURT, -12.9, WING, 0, 7.2, SIDE, "8e8d87")
    block(m, WEST, EAST, REAR, -12.9, 0, 3.35, SIDE, "8e8d87")
    block(m, -3.0, -1.75, -12.3, -9.7, 7.2, 9.1, metal("a4a9a7"))
    rear = m.wall((COURT, -12.9), (EAST, -12.9))
    court = m.wall((COURT, WING), (COURT, -12.9))
    inner = m.wall((WEST, WING), (COURT, WING))
    lights = {(1, 0), (2, 3), (0, 4)}
    for floor, z in enumerate((8.05, 11.2, 14.1)):
        for i, (w, s) in enumerate(((rear, .85), (rear, 2.45), (court, 1.7),
                                    (court, 4.8), (inner, 1.25), (inner, 3.1))):
            w.panel(s, z, .95, 1.65, FRAME, .03)
            pane = window("cdb27e") if (floor, i) in lights else DARK
            w.panel(s, z+.08, .8, 1.49, pane, .07)
            if m.detail:
                w.box(s, z-.12, 1.15, .18, .12, "a89c8d", .09)
    if m.detail:
        # Open rear escape indicated by the lidar returns outside the wall.
        iron = metal("3b3d3d")
        for z in (7.75, 10.9, 13.0):
            rear.box(1.66, z, 3.05, .95, .07, iron, .5)
            m.rail([rear.pt(.14, z+.85, .02), rear.pt(.14, z+.85, .95),
                    rear.pt(3.18, z+.85, .95), rear.pt(3.18, z+.85, .02)], .025, iron, 3)
            for s in (.14, 1.15, 2.17, 3.18):
                m.beam(rear.pt(s, z, .95), rear.pt(s, z+.85, .95), .02, iron, 3)
        for a, c in ((7.8, 10.9), (10.95, 13.0)):
            for d in (.42, .8):
                m.beam(rear.pt(.5, a, d), rear.pt(2.7, c, d), .04, iron, 3)


def rooftop(m):
    # West party-wall coping follows the roof fall.
    cope = [(12.9, 17.68), (3, 17.12), (WING, 16.92)]
    x0, x1 = WEST, WEST+.3
    for (a, h), (b, k) in zip(cope, cope[1:]):
        m.quad((x0, a, h), (x0, b, k), (x1, b, k), (x1, a, h), "8f7767")
        m.quad((x1, b, roof_at(b)), (x1, a, roof_at(a)), (x1, a, h), (x1, b, k), SIDE)
        m.quad((x0, a, roof_at(a)), (x0, b, roof_at(b)), (x0, b, k), (x0, a, h), SIDE)
    m.quad((x0, WING, 16.5), (x1, WING, 16.5), (x1, WING, 16.92), (x0, WING, 16.92), SIDE)

    # Two brick chimneys on the west party wall.
    for x, y, d, z, top in ((-3.52, 13.45, .8, 17.55, 19.75), (-3.2, 6.9, .95, 16.5, 18.3)):
        m.box(x, y, z, .62, d, top-.2-z, SIDE, bottom=False)
        m.box(x, y, top-.2, .76, d+.14, .2, "9b8371")
        if m.detail:
            for t in (-.2, .2):
                m.box(x, y+t, top-.05, .24, .26, .07, "3b3432", bottom=False)

    # Sloping stair bulkhead, higher at its rear door.
    x0, x1, y0, y1 = -3.2, -1.7, .6, 4.5
    lo, hi = 17.6, 18.8
    base = 16.3
    pale = "c9c7bd"
    m.quad((x1, y1, base), (x0, y1, base), (x0, y1, lo), (x1, y1, lo), pale)
    m.quad((x0, y0, base), (x1, y0, base), (x1, y0, hi), (x0, y0, hi), pale)
    m.quad((x0, y1, base), (x0, y0, base), (x0, y0, hi), (x0, y1, lo), pale)
    m.quad((x1, y0, base), (x1, y1, base), (x1, y1, lo), (x1, y0, hi), pale)
    m.quad((x0, y0, hi), (x1, y0, hi), (x1, y1, lo), (x0, y1, lo), pale)
    def slope(x, y):
        return (x, y, lo+(hi-lo)*(y1-y)/(y1-y0)+.04)
    m.quad(slope(x0+.16, y0+.16), slope(x1-.16, y0+.16), slope(x1-.16, y1-.16),
           slope(x0+.16, y1-.16), "77766f")
    if m.detail:
        m.wall((x0, y0), (x1, y0)).panel(.75, 16.55, .82, 1.95, "585b59", .04)
        # Membrane seams and one small vent, kept below the skyline.
        for y in (-3.4, -.4, 6.0, 9.3):
            z = roof_at(y)+.025
            m.quad((-1.4, y-.035, z), (EAST-.15, y-.035, z), (EAST-.15, y+.035, z),
                   (-1.4, y+.035, z), "bcbbb4")
        m.column(.6, -2, 16.4, .14, .6, metal("8f9491"), 8)


def build(m):
    front = m.wall((EAST, FRONT), (WEST, FRONT))
    shell(m)
    upper_front(m, front)
    shopfront(m, front)
    back(m)
    rooftop(m)
