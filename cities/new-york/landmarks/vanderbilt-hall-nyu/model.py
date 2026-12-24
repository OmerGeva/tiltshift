"""Vanderbilt Hall: brick wings, copper roofs and a seven-arch courtyard screen.

Local +X runs along Washington Square South towards Sullivan Street and +Y
faces the park. Roof planes and wall lines follow the city and USGS surveys.
"""
from math import cos, sin, pi
from art import (ashlar, brick, edges, glass, lit, metal, pavers,
                 standing_seam, warm)
from details import bench, shrub

PLACE = dict(name="Vanderbilt Hall", at=[-73.9994887, 40.7305549], angle=-32.83,
             group="landmark", order=95, detail=62, view=[0, 0, 7, 18.6, 52, -122],
             anchor=[0, -5.7, 27], replace=[[0, -5, 40, 40]], clear=[[0, 14.8, 23, 22.4]],
             area=[(-29.4, -32.2), (29.4, -32.2), (29.4, 31.2), (-29.4, 31.2)])

BRICK = brick("b46a50")
STONE = ashlar("e2d8c5")
TRIM = "e9e1d0"
GRANITE = ashlar("b9b5ad")
COPPER = standing_seam("93c2a6")
SEAM = "7fae95"
DARK = glass("52636b")
IRON = metal("2e3334")
FLAT = "9b9790"

EAVE = 18.4      # cornice top on the wings and bar
RIDGE = 21.4     # edge of the flat strip along each wing
MID = -5.7       # axis of the cross bar and of the street pediments
# sill, height, width for the four storeys
FLOORS = [(1.35, 3.3, 1.75), (7.4, 2.4, 1.6), (11.3, 2.4, 1.6), (15.15, 2.2, 1.5)]


def face(m, pts, tint):
    """A planar roof polygon with its visible side up."""
    (ax, ay, _), (bx, by, _), (cx, cy, _) = pts[:3]
    if (bx-ax)*(cy-ay)-(by-ay)*(cx-ax) < 0:
        pts = pts[::-1]
    for i in range(1, len(pts)-1):
        m.tri(pts[0], pts[i], pts[i+1], tint)


def occupied(seed, bay, floor):
    return (seed*31+bay*17+floor*23+bay*bay*floor*5) % 11 in (2, 6)


def opening(m, w, s, z, width, h, seed, bay, floor, key=False):
    """A white timber sash in a stone surround."""
    on = occupied(seed, bay, floor)
    w.panel(s, z-.14, width+.34, h+.3, TRIM, .05)
    w.panel(s, z, width, h, warm("6d6a5c") if on else DARK, .09)
    if not m.detail:
        return
    for k in (-1, 1):
        w.panel(s+k*width/6, z, .055, h, TRIM, .115)
    w.panel(s, z+h/2-.05, width, .1, TRIM, .12)
    w.panel(s, z+h*.25, width, .05, TRIM, .115)
    w.panel(s, z+h*.75, width, .05, TRIM, .115)
    if key:
        w.panel(s, z+h+.14, .3, .5, STONE, .075)


def cornice(m, w, z=EAVE, ends=0.0, blocks=True):
    n = w.length
    w.box(n/2, z-.38, n+2*ends, 1.1, .38, STONE, .0)
    w.box(n/2, z-.95, n+.12, .36, .25, STONE, .0)
    if m.detail and blocks:
        c = max(1, round(n/1.15))
        for i in range(c):
            w.box((i+.5)*n/c, z-.68, .3, .72, .3, TRIM, .08, top=False)


def belts(m, w):
    for z in (6.02, 14.72):
        w.box(w.length/2, z, w.length+.08, .16, .3, STONE, .0)


def facade(m, w, bays, seed, floors=(0, 1, 2, 3)):
    belts(m, w)
    for b, s in enumerate(bays):
        for f in floors:
            z, h, width = FLOORS[f]
            opening(m, w, s, z, width, h, seed, b, f, f == 0)


def even(length, n, margin=0.0):
    return [margin+(length-2*margin)*(i+.5)/n for i in range(n)]


def lunette(m, w, s, z, r):
    n = 10 if m.detail else 5
    for rad, tint, out in ((r+.2, TRIM, .06), (r, DARK, .1)):
        for i in range(n):
            a, b = pi*i/n, pi*(i+1)/n
            m.tri(w.pt(s, z, out), w.pt(s+rad*cos(a), z+rad*sin(a), out),
                  w.pt(s+rad*cos(b), z+rad*sin(b), out), tint)
    if m.detail:
        for a in (pi/4, pi/2, 3*pi/4):
            m.beam(w.pt(s, z, .13), w.pt(s+r*cos(a), z+r*sin(a), .13), .035, TRIM, 4)


def gable(m, w, apex, out=0.0):
    """Brick tympanum, raking cornices and a half-round light."""
    n = w.length
    m.tri(w.pt(0, EAVE-.05, out), w.pt(n, EAVE-.05, out), w.pt(n/2, apex-.1, out), BRICK)
    for a, b in ((-.5, n/2), (n+.5, n/2)):
        za = EAVE-.02
        lo, hi = (a, za), (b, apex)
        if a > b:
            lo, hi = hi, lo
        # Sloping stone fascia with a soffit.
        p = [w.pt(lo[0], lo[1]-.5, out+.5), w.pt(hi[0], hi[1]-.5, out+.5),
             w.pt(hi[0], hi[1]+.04, out+.5), w.pt(lo[0], lo[1]+.04, out+.5)]
        m.quad(*p, STONE)
        q = [w.pt(lo[0], lo[1]-.5, out), w.pt(hi[0], hi[1]-.5, out)]
        m.quad(q[0], q[1], p[1], p[0], TRIM)
        if m.detail:
            for i in range(1, 7):
                t = i/7
                s, z = a+(b-a)*t, za+(apex-za)*t
                w.box(s, z-.72, .28, .4, .26, TRIM, out+.2, top=False)
    lunette(m, w, n/2, EAVE+.45, 1.05)


def wing(m, sx):
    """One street wing. sx is +1 on Sullivan and -1 on MacDougal."""
    seed = 3 if sx > 0 else 8
    X = lambda u: sx*u
    def ring(pts):
        r = [(X(u), v) for u, v in pts]
        return r if sx > 0 else r[::-1]
    body = ring([(11.6, -31), (15.7, -31), (15.7, -32.2), (29.4, -32.2),
                 (29.4, 31.2), (15.7, 31.2), (15.7, 30.3), (11.6, 30.3)])
    m.prism(body, -2, EAVE-.38, BRICK, cap=False)
    m.prism(ring([(11.6, -32.2), (15.7, -32.2), (15.7, -31), (11.6, -31)]), -2, 14.2,
            BRICK, STONE)

    def wall(a, b):
        a, b = (X(a[0]), a[1]), (X(b[0]), b[1])
        return m.wall(a, b) if sx > 0 else m.wall(b, a)

    # Street front in three parts around the shallow pedimented pavilion.
    pav = 7.2
    south = wall((29.4, -32.2), (29.4, MID-pav))
    north = wall((29.4, MID+pav), (29.4, 31.2))
    front = wall((29.85, MID-pav), (29.85, MID+pav))
    m.prism(ring([(29.35, MID-pav), (29.85, MID-pav), (29.85, MID+pav), (29.35, MID+pav)]),
            -2, EAVE-.38, BRICK, cap=False)
    facade(m, south, even(south.length, 5, .5), seed)
    facade(m, north, even(north.length, 8, .5), seed+1)
    facade(m, front, even(front.length, 4, .2), seed+2, (1, 2, 3) if sx > 0 else (0, 1, 2, 3))
    for w in (south, north, front):
        cornice(m, w)
    apex = 21.2
    gable(m, front, apex)
    back = 22.95
    e = 30.4
    for s in (-1, 1):
        face(m, [(X(e), MID, apex+.05), (X(e), MID+s*(pav+.5), EAVE), (X(back), MID, apex+.05)], COPPER)

    # Park and Third Street gables.
    for v, s in ((31.2, 1), (-32.2, -1)):
        a, b = ((29.4, v), (15.7, v)) if s > 0 else ((15.7, v), (29.4, v))
        w = wall(a, b)
        facade(m, w, even(w.length, 4, .6), seed+4+s)
        cornice(m, w, ends=.5)
        gable(m, w, RIDGE)
    w = wall((15.7, 30.3), (11.6, 30.3))
    cornice(m, w, blocks=False)
    # Blind brick panels above the end bays of the arcade.
    for z in (7.3, 11.3):
        w.panel(2.05, z, 1.7, 2.6, brick("8f4a38"), .03)
        w.panel(2.05, z-.14, 1.9, .14, STONE, .06)
    w = wall((11.6, -31), (15.7, -31))
    cornice(m, w, blocks=False)

    # Inner fronts on the courtyard and above the library roof.
    w = wall((11.6, 30.3), (11.6, 3.6))
    s = even(w.length-4.4, 6, .4)
    s = [x+4.4 for x in s] if sx > 0 else s
    facade(m, w, s, seed+6)
    cornice(m, w)
    w = wall((11.6, -15.4), (11.6, -31))
    for b, s in enumerate(even(w.length, 4, .5)):
        for f in (2, 3):
            z, h, width = FLOORS[f]
            opening(m, w, s, z, width, h, seed+7, b, f)
    cornice(m, w)

    # Copper planes: outer slope, inner slope, two hips and two gable slopes.
    o, i, r, t = 29.95, 11.05, 22.55, 18.6
    for (hip, end, flat) in ((30.8, 31.75, 23.3), (-31.5, -32.75, -24.0)):
        face(m, [(X(i), hip, EAVE), (X(15.15), hip, EAVE), (X(r), flat, RIDGE), (X(t), flat, RIDGE)], COPPER)
        face(m, [(X(15.15), hip, EAVE), (X(15.15), end, EAVE), (X(r), end, RIDGE), (X(r), flat, RIDGE)], COPPER)
    face(m, [(X(o), -32.75, EAVE), (X(o), 31.75, EAVE), (X(r), 31.75, RIDGE), (X(r), -32.75, RIDGE)], COPPER)
    face(m, [(X(i), -31.5, EAVE), (X(i), 30.8, EAVE), (X(t), 23.3, RIDGE), (X(t), -24, RIDGE)], COPPER)
    face(m, [(X(t), -24, RIDGE), (X(r), -24, RIDGE), (X(r), 23.3, RIDGE), (X(t), 23.3, RIDGE)], FLAT)
    if m.detail:
        for u, v, z in ((r, 0, RIDGE), (t, 0, RIDGE)):
            m.beam((X(u), -24, z+.04), (X(u), 23.3, z+.04), .09, SEAM, 4)
        for (hip, flat) in ((30.8, 23.3), (-31.5, -24)):
            m.beam((X(i), hip, EAVE+.04), (X(t), flat, RIDGE+.04), .08, SEAM, 4)


def plant(m, sx, a, b, bays):
    """Louvred rooftop plant between brick end walls, screened by copper."""
    mid, d = (a+b)/2, b-a
    m.box(sx*20.1, mid, 19.5, 5, d-1.2, 5.8, "7f857f", top=FLAT, bottom=False)
    for v in (a+.4, b-.4):
        m.box(sx*20.9, v, 18.6, 7.6, .8, 7.0, BRICK, bottom=False)
        m.box(sx*20.9, v, 25.6, 7.8, 1, .18, STONE)
    # Leaning copper screen towards the street, with a real back face.
    p = [(sx*25, a+.8, 20.2), (sx*25, b-.8, 20.2), (sx*24, b-.8, 23.5), (sx*24, a+.8, 23.5)]
    q = [(x-sx*.15, y, z) for x, y, z in p]
    if sx < 0:
        p, q = p[::-1], q[::-1]
    m.quad(*p, COPPER)
    m.quad(*q[::-1], "6f8f80")
    m.box(sx*23.93, mid, 23.46, .3, d-1.6, .12, SEAM)
    if m.detail:
        step = (d-1.6)/bays
        for i in range(1, bays):
            m.box(sx*20.1, a+.8+i*step, 25.3, 5.1, .35, .22, "6c716c", bottom=False)
        w = (m.wall((sx*17.6, b-.8), (sx*17.6, a+.8)) if sx > 0 else
             m.wall((sx*17.6, a+.8), (sx*17.6, b-.8)))
        for z in (22, 22.7, 23.4, 24.1):
            w.panel(w.length/2, z, w.length-.8, .3, "4f5653", .04)


def bar(m):
    n, s = 3.6, -15.4
    m.prism([(-11.6, s), (11.6, s), (11.6, n), (-11.6, n)], -2, EAVE-.38, BRICK, cap=False)
    north = m.wall((11.6, n), (-11.6, n))
    south = m.wall((-11.6, s), (11.6, s))
    belts(m, north)
    cornice(m, north)
    cornice(m, south)
    for b, u in enumerate(even(23.2, 7)):
        for f, (z, h, width) in enumerate(FLOORS):
            if b == 3 and f == 0:
                continue
            opening(m, north, u, z+(.35 if f == 0 else 0), width, h-(.35 if f == 0 else 0), 13, b, f, f == 0)
        for f in (2, 3):
            z, h, width = FLOORS[f]
            opening(m, south, u, z, width, h, 16, b, f)
    # The attic sits behind the cornice and carries the tallest copper roof.
    m.cap([(-17.5, s-.5), (17.5, s-.5), (17.5, n+.5), (-17.5, n+.5)], EAVE, FLAT)
    an, asouth = 2.7, -14.1
    m.prism([(-17.6, asouth), (17.6, asouth), (17.6, an), (-17.6, an)], EAVE, 21.35, "ded8c8", cap=False)
    for w, seed in ((m.wall((11.6, an), (-11.6, an)), 21), (m.wall((-11.6, asouth), (11.6, asouth)), 24)):
        for b, u in enumerate(even(23.2, 7)):
            w.panel(u, 19.2, 1.5, 1.5, warm("6d6a5c") if occupied(seed, b, 4) else DARK, .05)
            if m.detail:
                w.panel(u, 19.2, .06, 1.5, TRIM, .08)
                w.panel(u, 19.92, 1.5, .06, TRIM, .08)
    for v in (an+.35, asouth-.35):
        m.quad(*((-17.6, v, 21.35), (17.6, v, 21.35), (17.6, MID, 25), (-17.6, MID, 25))
               if v < MID else ((17.6, v, 21.35), (-17.6, v, 21.35), (-17.6, MID, 25), (17.6, MID, 25)), COPPER)
        m.box(0, v, 21.14, 35.2, .16, .25, STONE)
    for x in (-17.6, 17.6):
        tri = [(x, asouth-.35, 21.35), (x, an+.35, 21.35), (x, MID, 25)]
        m.tri(*(tri if x > 0 else tri[::-1]), COPPER)
    m.beam((-17.5, MID, 25.03), (17.5, MID, 25.03), .12, SEAM, 4)
    for x in (-16.4, 16.4):
        for v in (-8.4, -2.5):
            m.box(x, v, 21, 1.5, 1.8, 7.7, BRICK, bottom=False)
            m.box(x, v, 28.7, 1.8, 2.1, .25, STONE)


def door(m):
    """Stone doorcase and steps on the courtyard axis."""
    w = m.wall((11.6, 3.6), (-11.6, 3.6))
    c = 11.6
    w.box(c, .5, 3.4, .5, 4.6, STONE, .2)
    w.arch(c, 1.2, 1.7, 3.3, warm("93764c"), .5, 10 if m.detail else 5)
    w.panel(c, 1.2, 1.5, 2.2, "2c2f31", .54)
    w.box(c, 5.1, 3.9, .8, .3, TRIM, .25)
    m.tri(w.pt(c-1.95, 5.4, .55), w.pt(c+1.95, 5.4, .55), w.pt(c, 6.35, .55), STONE)
    for k in (-1, 1):
        a, b = w.pt(c+k*1.95, 5.4, .65), w.pt(c, 6.38, .65)
        m.beam(a, b, .14, TRIM, 4)
    n = 4 if m.detail else 2
    for i in range(n):
        d = .5+(n-i)*(1.6/n)
        m.box(0, 3.6+d/2, .5, 6.2+1.2*(n-i)/n, d, .7*(i+1)/n, GRANITE, bottom=False)


def screen(m, v, thick, z0, both=True):
    """Seven round openings through a brick wall, cut as real voids."""
    pitch, r, spring, top = 3.5, 1.1, 3.75, 5.75
    half = 15.7
    n = 10 if m.detail else 5
    f, b = v+thick/2, v-thick/2
    def strip(x0, x1, lo, hi):
        m.quad((x1, f, lo), (x0, f, lo), (x0, f, hi), (x1, f, hi), BRICK)
        m.quad((x0, b, lo), (x1, b, lo), (x1, b, hi), (x0, b, hi), BRICK)
    x = -half if both else -11.6
    stop = -x
    for i in range(-3, 4):
        c = i*pitch
        strip(x, c-r, z0, top)
        x = c+r
        for s in (-1, 1):
            p = [(c+s*r, b, z0), (c+s*r, f, z0), (c+s*r, f, spring), (c+s*r, b, spring)]
            m.quad(*(p if s < 0 else p[::-1]), BRICK)
        for j in range(n):
            a0, a1 = pi*j/n, pi*(j+1)/n
            (x0, h0), (x1, h1) = ((c+r*cos(a), spring+r*sin(a)) for a in (a0, a1))
            m.quad((x0, f, h0), (x1, f, h1), (x1, f, top), (x0, f, top), BRICK)
            m.quad((x1, b, h1), (x0, b, h0), (x0, b, top), (x1, b, top), BRICK)
            m.quad((x0, f, h0), (x0, b, h0), (x1, b, h1), (x1, f, h1), BRICK)
    strip(x, stop, z0, top)


def arcade(m):
    # Street and courtyard rows carry one flat roof with stone copings.
    screen(m, 30, .9, -.3)
    screen(m, 26.5, .8, .5, False)
    m.cap([(-11.6, 26), (11.6, 26), (11.6, 29.5), (-11.6, 29.5)], 5.72, "a7a196")
    m.quad((-11.6, 29.4, 5.2), (11.6, 29.4, 5.2), (11.6, 26.9, 5.2), (-11.6, 26.9, 5.2), "d8cfbf")
    m.box(0, 30.05, 5.75, 31.36, 1.1, .3, STONE)
    m.box(0, 26.5, 5.75, 23.2, 1, .42, STONE)
    front = m.wall((15.7, 30.45), (-15.7, 30.45))
    for i in range(-4, 5):
        s = 15.7-3.5*i
        front.panel(s, 4.95, .3, .45, STONE, .04)
        if abs(i) == 4:
            # Blank tablets. The commemorative lettering is left out.
            front.arch(s, 1.1, 2.3, 3.75, brick("8f4a38"), .03, 8 if m.detail else 4)
            front.arch(s, 1.35, 1.15, 2.7, STONE, .07, 8 if m.detail else 4)
    # Granite plinth and imposts on every pier, with steps through the middle.
    for k in (-1, 1):
        m.box(k*8.4, 30, -1.5, 14.56, 1.2, 2.05, GRANITE, bottom=False)
    for i in range(8):
        x = -12.25+3.5*i
        for v, d in ((30, 1.0), (26.5, .9)):
            if abs(x) < 11.6 or v > 28:
                m.box(x, v, 3.55, 1.4, d, .24, STONE)
    m.box(0, 28, -1, 23.2, 3.2, 1.5, pavers("b8aa98"), bottom=False)
    for i in range(3):
        m.box(0, 30.2-.35*i, -1.2, 2.18, 1.1, 1.05+.27*(i+1), GRANITE, bottom=False)
    if not m.detail:
        return
    for i in range(-3, 4):
        if i:
            c = 3.5*i
            for z in (.72, 1.42):
                m.box(c, 30, z, 2.2, .05, .05, IRON)
            for j in range(9):
                m.box(c-1+.25*j, 30, .55, .035, .035, .95, IRON, top=False, bottom=False)
    for k in (-1, 1):
        # Open leaves of the iron gate and two small wall lanterns.
        for j in range(5):
            m.box(k*1.12, 29.2-.22*j, .5, .04, .04, 2.2, IRON, bottom=False)
        m.box(k*1.12, 28.76, 2.6, .05, 1, .06, IRON)
        m.box(k*1.75, 30.56, 3.0, .42, .22, .2, IRON)
        m.box(k*1.75, 30.56, 2.94, .34, .16, .06, lit("ffc98a"))
        m.light(k*1.75, 30.9, 2.4, 3, "ffbd78")
    for x in (-7, 0, 7):
        m.light(x, 28.2, 4.2, 5, "ffc182")


def courtyard(m):
    m.prism([(-11.6, 3.6), (11.6, 3.6), (11.6, 26.1), (-11.6, 26.1)], -1, .5, "a89a88",
            pavers("b9aa97"))
    # Four planted beds leave cross paths and a small central court.
    for sx in (-1, 1):
        for y, d in ((22.2, 5.4), (10.2, 6.2)):
            m.box(sx*7, y, .5, 6.8, d, .22, brick("8f4a38"), top="6f8552", bottom=False)
    for x, y, h, kind in ((-7.4, 22, 6.6, "Magnolia"), (7.6, 21.6, 7.4, "Gleditsia"),
                          (-7.4, 10.6, 7, "Gleditsia"), (7.4, 10.8, 6.4, "Magnolia")):
        m.tree(x, y, .7, h, kind)
    m.light(0, 15, 3.4, 9, "ffc88f")
    m.light(0, 6.6, 3.6, 4.5, "ffc182")
    if m.detail:
        for sx in (-1, 1):
            for y in (14.5, 18.2):
                bench(m, sx*4.6, y, .5, 2.2, sx*pi/2)
            for x, y in ((4.6, 8), (9.3, 8.2), (9.6, 13), (4.7, 24), (9.7, 24.2)):
                shrub(m, sx*x, y, 1.0, .55)


def library(m):
    """Low rear block, with the notched light court found in the roof survey."""
    outer = [(-11.6, -32.2), (-4.6, -32.2), (-4.6, -26), (4.7, -26), (4.7, -32.2),
             (11.6, -32.2), (11.6, -15.4), (-11.6, -15.4)]
    m.prism(outer, -2, 10.35, BRICK, "75736f")
    m.prism([(-4.6, -32.2), (4.7, -32.2), (4.7, -26), (-4.6, -26)], -2, 6.2, BRICK, "aaa18f")
    for a, b in list(edges(outer))[:5]:
        w = m.wall(a, b)
        w.box(w.length/2, 10.35, w.length+.2, .45, .42, STONE, -.1)
    street = m.wall((-11.6, -32.2), (11.6, -32.2))
    street.box(11.65, 6.02, 23.2, .16, .3, STONE)
    for b, s in enumerate(even(23.2, 6)):
        z, h, width = FLOORS[0]
        opening(m, street, s, z, width, h, 27, b, 0, True)
    for b, s in enumerate((2, 5.1, 18.2, 21.2)):
        opening(m, street, s, 7.3, 1.6, 2.3, 29, b, 1)
    m.column(-2.2, -20.4, 10.35, 1.05, .5, "a8a7a2", 16 if m.detail else 8, cap="c8c7c1")
    if m.detail:
        m.box(8.3, -18.2, 10.35, 2.4, 1.2, .9, COPPER, bottom=False)
        for x in (-2.6, .1, 2.8):
            m.box(x, -29, 6.2, 1.5, 2.6, 1.2, "8d908c", bottom=False)
        for i in range(8):
            for s in (-1, 1):
                m.column(s*6.3, -30.8+i*.95, 10.35, .16, .35, "d6d5cf", 6)


def sullivan(m):
    """The dark entrance canopy and iron area fence on the east side."""
    w = m.wall((29.85, MID-7.2), (29.85, MID+7.2))
    w.panel(7.2, .1, 9.6, 4.7, glass("39474d"), .06)
    m.box(30.65, MID, 4.8, 1.7, 10.4, .85, metal("3c3a37"))
    m.box(30.65, MID, 5.65, 1.85, 10.6, .14, SEAM)
    for v in (-5, 5):
        m.box(30.3, MID+v, -1, .9, .7, 5.8, BRICK, bottom=False)
    for i in (1, 5):
        w.panel(2.4+1.6*i, .3, 1.35, 3.6, warm("7b6c50"), .1)
    if m.detail:
        for i in range(7):
            w.panel(2.4+1.6*i, .1, .09, 4.7, IRON, .13)
        w.panel(7.2, 3.95, 9.6, .1, IRON, .13)
        for v in (-3, 3):
            m.light(30.9, MID+v, 3.6, 4, "ffc182")
    for a, b in ((-32.2, MID-7.2), (MID+7.2, 31.2)):
        mid, d = (a+b)/2, b-a
        m.box(31.3, mid, -1, .3, d, 1.5, GRANITE, bottom=False)
        if m.detail:
            m.box(31.3, mid, 1.5, .05, d, .06, IRON)
            m.box(31.3, mid, .72, .05, d, .05, IRON)
            c = round(d/.6)
            for i in range(c+1):
                m.box(31.3, a+d*i/c, .5, .04, .04, 1.12, IRON, top=False, bottom=False)
            for i in range(round(d/3.4)):
                shrub(m, 30.4, a+1.9+3.4*i, .5, .5)


def build(m):
    for sx in (-1, 1):
        wing(m, sx)
    bar(m)
    plant(m, 1, -19.5, 16, 3)
    plant(m, -1, -10, 2, 1)
    door(m)
    arcade(m)
    courtyard(m)
    library(m)
    sullivan(m)
