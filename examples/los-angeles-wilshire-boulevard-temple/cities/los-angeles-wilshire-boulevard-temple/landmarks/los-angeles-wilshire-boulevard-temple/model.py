"""Wilshire Boulevard Temple, 1929, with its Assembly Hall and school wings.

The origin is under the crown of the dome. Wilshire Boulevard is on the
negative Y side and Hobart Boulevard on the negative X side. Outlines, roofs
and the dome curve follow the 2023 federal lidar. Openings are estimates.
"""
from math import cos, hypot, pi, sin, tau

from art import (ashlar, circle, clay, edges, glass, metal, rectangle,
                 standing_seam, warm, window)

PLACE = dict(
    name="Wilshire Boulevard Temple",
    at=[-118.30497315, 34.06214613],
    angle=0,
    group="attraction",
    view=[5, 9, 14, 18.5, 60, 38],
    detail=80,
    replace=[[(-14.3, -28.3), (14.3, -28.3), (14.3, -15.4), (20.4, -10), (20.4, 11.7), (18.3, 11.7),
              (18.3, 26), (22.1, 26), (22.1, 50.3), (-9.6, 50.3), (-9.6, 47.1), (-20.2, 47.1),
              (-20.2, 29.9), (-18.3, 29.9),
              (-18.3, 11.7), (-20.4, 11.7), (-20.4, -10), (-14.3, -15.4)],
             [(-20.2, 47.1), (-9.6, 47.1), (-9.6, 50.3), (22, 50.3), (22, 61.6), (9.9, 61.6), (9.9, 69.9), (-20.2, 69.9)],
             [(22.2, 27.4), (31.7, 27.4), (31.7, 38.1), (51.8, 38.1), (51.8, 27.4), (65.2, 27.4),
              (65.2, 57), (64.7, 57), (64.7, 82.7), (22, 82.7)]],
    lot=dict(ground=[(-22, -31), (15.6, -31), (15.6, -16.2), (21.6, -10.8), (21.6, 12.7),
                     (19.7, 12.7), (19.7, 25), (24, 26.2), (66.3, 26.2), (66.3, 83.7), (21, 83.7), (21, 62.7),
                     (11, 62.7), (11, 71), (-22, 71)], surface="plaza"),
)

WALL = "cdb799"
SHADE = "bda688"
TRIM = "ae9574"
DARKTRIM = "8c765c"
CARVED = ashlar("b89e7b")
MARBLE = ashlar("ebe7dd")
STRIPE = "8d9499"
GRANITE = "474a50"
DECK = "d2cec4"
TILE = standing_seam("8b7a69")
CLAY = clay("a9705a")
COPPER = metal("90a189")
RIB = metal("a9b79f")
DOOR = "6b4632"
PANE = glass("3c4350")
STAIN = [glass("4a4f86"), glass("74506f"), glass("3f6688")]
GLOW = [window("4a4f86"), window("74506f"), window("3f6688")]
LAMP = warm("3c4350")

FRONT = -28.3
PARAPET = 10.55
BASE = [(-14.3, FRONT), (14.3, FRONT), (14.3, -15.4), (20.4, -10), (20.4, 11.7),
        (-20.4, 11.7), (-20.4, -10), (-14.3, -15.4)]
OCT = [(-9.3, -16.85), (9.3, -16.85), (16.85, -9.3), (16.85, 9.3),
       (9.3, 16.85), (-9.3, 16.85), (-16.85, 9.3), (-16.85, -9.3)]
DOORS = (-4.9, 0, 4.9)


def inset(ring, d):
    """Move each side of a counterclockwise outline inward by d."""
    out = []
    for i, p in enumerate(ring):
        a, b = ring[i-1], ring[(i+1) % len(ring)]
        u, v = (p[0]-a[0], p[1]-a[1]), (b[0]-p[0], b[1]-p[1])
        k, l = hypot(*u), hypot(*v)
        n, q = (-u[1]/k, u[0]/k), (-v[1]/l, v[0]/l)
        s = d/(1+n[0]*q[0]+n[1]*q[1])
        out.append((p[0]+s*(n[0]+q[0]), p[1]+s*(n[1]+q[1])))
    return out


def coping(m, ring, deck, top, thick=.45, tint=TRIM):
    """The parapet's top and inner faces, with the roof behind it."""
    inner = inset(ring, thick)
    m.cap(ring, top, tint, [inner[::-1]])
    m.sides(inner[::-1], deck, inner[::-1], top, SHADE)
    m.cap(inner, deck, DECK)


def block(m, ring, z, deck, top, tint=WALL):
    m.sides(ring, z, ring, top, tint)
    coping(m, ring, deck, top)


def arc(w, s, spring, r, tint, thick, out, n, depth=0):
    """A flat arch band around an opening, with a proud outer edge."""
    def at(i, q, o):
        a = pi*i/n
        return w.pt(s+q*cos(a), spring+q*sin(a), o)
    for i in range(n):
        w.model.quad(at(i, r, out), at(i, r+thick, out), at(i+1, r+thick, out), at(i+1, r, out), tint)
        if depth:
            w.model.quad(at(i, r+thick, out-depth), at(i+1, r+thick, out-depth),
                         at(i+1, r+thick, out), at(i, r+thick, out), tint)


def arched(m, w, s, z, width, h, tint, trim=.14):
    n = 8 if m.detail else 4
    if m.detail:
        w.arch(s, z-trim*.5, width+2*trim, h+trim*1.5, TRIM, .04, n)
    w.arch(s, z, width, h, tint, .08, n)


def stripes(m, w, top=8.3, gaps=()):
    """Inlaid marble courses over the dark granite foot."""
    w.panel(w.length/2, 0, w.length, 1.35, GRANITE, .05)
    zs = [2.3+i*.86 for i in range(8)] if m.detail else [3.2+i*2.3 for i in range(3)]
    for z in zs:
        if z > top:
            continue
        at = 0
        for a, b in [*gaps, (w.length, w.length)]:
            if a-at > .3:
                w.panel((at+a)/2, z, a-at, .15, STRIPE, .03)
            at = b


def frieze(m, w, start=0, stop=None):
    """Square inlaid frames along the parapet."""
    stop = w.length if stop is None else stop
    w.panel((start+stop)/2, 8.62, stop-start, .2, TRIM, .07)
    if not m.detail:
        return
    n = max(1, round((stop-start)/1.65))
    for i in range(n):
        s = start+(stop-start)*(i+.5)/n
        w.panel(s, 9.05, 1.1, 1.1, STRIPE, .03)
        w.panel(s, 9.17, .86, .86, WALL, .05)
        w.panel(s, 9.45, .3, .3, TRIM, .07)


def gable(m, a, b, depth, z, eave, ridge):
    """A gabled arm. Its front runs from a to b and the body goes back."""
    w = m.wall(a, b)
    L, c, o, t = w.length, w.length/2, .28, .32
    slope = (ridge-eave)/c
    low = eave-slope*o
    p = w.pt
    m.quad(p(0, z), p(L, z), p(L, eave), p(0, eave), WALL)
    m.tri(p(0, eave), p(L, eave), p(c, ridge), WALL)
    m.quad(p(L, z), p(L, z, -depth), p(L, eave, -depth), p(L, eave), WALL)
    m.quad(p(0, z, -depth), p(0, z), p(0, eave), p(0, eave, -depth), WALL)
    up = .12
    m.quad(p(c, ridge+up, o), p(L+o, low+up, o), p(L+o, low+up, -depth), p(c, ridge+up, -depth), TILE)
    m.quad(p(-o, low+up, o), p(c, ridge+up, o), p(c, ridge+up, -depth), p(-o, low+up, -depth), TILE)
    for lo, hi, out, tint in ((up-t, up, o, DARKTRIM), (-.95, -.75, .03, STRIPE)):
        e = o if out == o else 0
        zl = low if e else eave
        m.quad(p(c, ridge+lo, out), p(L+e, zl+lo, out), p(L+e, zl+hi, out), p(c, ridge+hi, out), tint)
        m.quad(p(-e, zl+lo, out), p(c, ridge+lo, out), p(c, ridge+hi, out), p(-e, zl+hi, out), tint)
    m.quad(p(L+o, low+up-t, o), p(L+o, low+up-t, -depth), p(L+o, low+up, -depth), p(L+o, low+up, o), DARKTRIM)
    m.quad(p(-o, low+up-t, -depth), p(-o, low+up-t, o), p(-o, low+up, o), p(-o, low+up, -depth), DARKTRIM)
    if m.detail:                              # undersides of the overhang
        m.quad(p(c, ridge+up-t, 0), p(L+o, low+up-t, 0), p(L+o, low+up-t, o), p(c, ridge+up-t, o), DARKTRIM)
        m.quad(p(-o, low+up-t, 0), p(c, ridge+up-t, 0), p(c, ridge+up-t, o), p(-o, low+up-t, o), DARKTRIM)
    return w


def disc(w, s, z, r, tint, out, n, phase=0.):
    c = w.pt(s, z, out)
    for i in range(n):
        a, b = phase+tau*i/n, phase+tau*(i+1)/n
        w.model.tri(c, w.pt(s+r*cos(a), z+r*sin(a), out), w.pt(s+r*cos(b), z+r*sin(b), out), tint)


def rose(m, w, s, z):
    """A cast-stone wheel, 25 feet across, with 25 stained panels."""
    n = 36 if m.detail else 12
    disc(w, s, z, 3.35, TRIM, .04, n)
    rings = [(3.35, 3.81, .26, CARVED)] + ([(1.9, 2.05, .1, CARVED), (.86, 1.02, .1, CARVED)] if m.detail else [])
    for r, q, out, tint in rings:
        def at(i, k, o):
            a = tau*i/n
            return w.pt(s+k*cos(a), z+k*sin(a), o)
        for i in range(n):
            m.quad(at(i, r, out), at(i, q, out), at(i+1, q, out), at(i+1, r, out), tint)
            if q > 3:
                m.quad(at(i, q, 0), at(i+1, q, 0), at(i+1, q, out), at(i, q, out), tint)
                m.quad(at(i, r, out), at(i+1, r, out), at(i+1, r, .04), at(i, r, .04), DARKTRIM)
    disc(w, s, z, .84, GLOW[2], .08, 12 if m.detail else 6)
    for i in range(12):
        a = tau*i/12
        light = GLOW if i % 3 != 1 else STAIN
        disc(w, s+2.68*cos(a), z+2.68*sin(a), .47, light[i % 3], .09, 8 if m.detail else 4, a)
        b, c = a-.18, a+.18
        light = GLOW if i % 4 in (0, 1) else STAIN
        m.quad(*[w.pt(s+r*cos(t), z+r*sin(t), .09) for r, t in ((1.12, b), (1.8, b), (1.8, c), (1.12, c))],
               light[(i+1) % 3])


def triple(m, w):
    """Three tall stained windows between carved piers, over a gabled door."""
    c, n = w.length/2, 10 if m.detail else 5
    for i in (-1, 0, 1):
        s = c+i*2.42
        w.arch(s, 11.2, 1.75, 6.25, GLOW[0] if i == 0 else STAIN[2], .06, n)
        arc(w, s, 16.575, .875, CARVED, .33, .2, n, .2)
        if m.detail:
            for z in (12.5, 13.8, 15.1, 16.4):
                w.panel(s, z, 1.75, .07, DARKTRIM, .09)
            for u in (-.3, .3):
                w.panel(s+u, 11.2, .05, 5.9, DARKTRIM, .09)
    for i in range(4):
        s = c+(i-1.5)*2.42
        w.box(s, 11.2, .64, .4, 5.0, CARVED, .02)
        w.box(s, 16.2, .82, .52, .38, TRIM, .02)
    w.box(c, 10.75, 8.4, .5, .42, TRIM, .02)
    # Street door in a steep marble gable.
    w.panel(c, 1.0, 1.9, 3.5, DOOR, .1)
    arc(w, c, 4.7, .95, MARBLE, .4, .16, n)
    disc(w, c, 4.7, .95, MARBLE, .07, 12 if m.detail else 6)
    w.panel(c-1.22, .3, .5, 4.4, CARVED, .14)
    w.panel(c+1.22, .3, .5, 4.4, CARVED, .14)
    m.tri(w.pt(c-1.75, 5.9, .12), w.pt(c+1.75, 5.9, .12), w.pt(c, 8.2, .12), MARBLE)
    w.box(c, 0, 3.3, 1.2, .3, MARBLE, .5)
    if m.detail:
        w.box(c, 5.72, 3.7, .3, .16, TRIM, .1)
        for u in (-1, 1):
            arched(m, w, c+u*3.9, 2.7, .55, 1.7, LAMP if u > 0 else PANE)


def turret(m, x, y, z, base, top, r):
    """An arcaded octagonal lantern under a small stone dome."""
    if base > z:
        m.box(x, y, z, 2.7*r, 2.7*r, base-z-.4, WALL, bottom=False)
        m.box(x, y, base-.4, 2.3*r, 2.3*r, .4, TRIM, bottom=False)
    n, turn = 8, pi/8
    crown = top-r*.95
    m.column(x, y, base, r, crown-.28-base, SHADE, n, cap=False, phase=turn)
    m.column(x, y, crown-.28, r*1.13, .28, TRIM, n, phase=turn)
    m.dome(x, y, crown, r*.94, r*.95, CARVED, 12 if m.detail else 6, 4 if m.detail else 2)
    for w in m.walls(circle(x, y, r, n, turn)):
        h = crown-.45-base
        if m.detail:
            w.arch(w.length/2, base+.22, w.length*.6, h-.25, PANE, .03, 6)
        else:
            w.panel(w.length/2, base+.22, w.length*.56, h-.35, PANE, .03)


def portal(m):
    """Three deep arches, with the doors set back in the shade."""
    y, back, half, spring, floor, top = FRONT, FRONT+1.3, 1.62, 5.0, .75, 8.1
    n = 14 if m.detail else 6
    span = 7.4
    for a, b in zip([-span]+[x+half for x in DOORS], [x-half for x in DOORS]+[span]):
        m.quad((a, y, 0), (b, y, 0), (b, y, top), (a, y, top), CARVED)
    m.quad((span, back, floor), (-span, back, floor), (-span, y, floor), (span, y, floor), DECK)
    m.quad((-span, back, floor), (span, back, floor), (span, back, top), (-span, back, top), SHADE)
    w = m.wall((-span, back), (span, back))
    face = m.wall((-span, y), (span, y))
    for k, x in enumerate(DOORS):
        curve = [(x+half*cos(pi*i/n), spring+half*sin(pi*i/n)) for i in range(n+1)]
        for (a, za), (b, zb) in zip(curve, curve[1:]):
            m.quad((b, y, zb), (a, y, za), (a, y, top), (b, y, top), MARBLE)
            m.quad((a, y, za), (b, y, zb), (b, back, zb), (a, back, za), TRIM)
        m.quad((x-half, y, floor), (x-half, back, floor), (x-half, back, spring), (x-half, y, spring), TRIM)
        m.quad((x+half, back, floor), (x+half, y, floor), (x+half, y, spring), (x+half, back, spring), TRIM)
        s = x+span
        w.panel(s, floor, 2.5, 3.7, DOOR, .05)
        w.panel(s, 4.55, 3.1, .3, MARBLE, .08)
        disc(w, s, 5.0, 1.35, MARBLE, .05, n)
        w.arch(s, 4.95, 1.5, 1.05, LAMP if k == 1 else PANE, .09, 8 if m.detail else 4)
        arc(face, s, spring, half, CARVED, .3, .1, n, .1)
        if m.detail:
            w.panel(s, floor, .07, 3.7, DARKTRIM, .08)
            for u in (-.62, .62):
                for z in (1.1, 2.3, 3.4):
                    w.panel(s+u, z, .8, .85, "7b5440", .08)
            for u in (-1, 1):
                m.column(x+u*(half+.18), y-.12, floor, .15, spring-floor, CARVED, 6, cap=False)
    for x in (-7.35, -2.45, 2.45, 7.35):
        m.box(x, y-.06, 0, .5, .5, 11.05, TRIM, bottom=False)
    for x in DOORS:                           # blank marble panels
        face.panel(x+span, 8.5, 4.3, 2.15, STRIPE, .04)
        face.panel(x+span, 8.64, 4.02, 1.87, MARBLE, .07)
    m.box(0, y-.05, 8.12, 14.9, .34, .28, TRIM)
    for i in range(5 if m.detail else 2):     # front steps
        d = (.42*(4-i)+.42) if m.detail else (2.1, .9)[i]
        h = .15 if m.detail else .375
        m.box(0, y-d/2, i*h, 15.4, d, h, MARBLE, bottom=False)


def base(m):
    # Leave the street front of the entrance open, from the floor to the soffit.
    for i, (a, b) in enumerate(edges(BASE)):
        w = m.wall(a, b)
        if i == 0:
            m.quad((-14.3, FRONT, 0), (-7.4, FRONT, 0), (-7.4, FRONT, PARAPET), (-14.3, FRONT, PARAPET), WALL)
            m.quad((7.4, FRONT, 0), (14.3, FRONT, 0), (14.3, FRONT, PARAPET), (7.4, FRONT, PARAPET), WALL)
            m.quad((-7.4, FRONT, 8.1), (7.4, FRONT, 8.1), (7.4, FRONT, PARAPET), (-7.4, FRONT, PARAPET), WALL)
            stripes(m, w, gaps=[(6.65, 21.95)])
            for s in (0, 21.95):
                frieze(m, w, s+.2, s+6.45)
            continue
        m.quad((*a, 0), (*b, 0), (*b, PARAPET), (*a, PARAPET), WALL)
        if i == 4:
            continue
        stripes(m, w)
        frieze(m, w)
        c = w.length/2
        if i in (1, 7):                       # sides of the vestibule
            for k, (s, z, h) in enumerate([(-3.6, 5.5, 1.7), (-.42, 5.0, 1.7), (.42, 5.0, 1.7), (3.6, 4.6, 2.3)]):
                arched(m, w, c+s*(1 if i == 7 else -1), z, .56, h, LAMP if k == 1 else PANE)
        if i in (2, 6):                       # diagonal walls
            for k, s in enumerate((-.5, .5)):
                arched(m, w, c+s, 2.6, .62, 1.75, LAMP if k == (i == 2) else PANE)
    coping(m, BASE, 10.3, PARAPET)
    m.box(0, FRONT+.25, PARAPET-.1, 15.2, .5, .85, TRIM, bottom=False)


def middle(m):
    m.prism(OCT, 9.5, 24.0, WALL, cap=False)
    m.prism(inset(OCT, -.3), 24.0, 24.3, TRIM, cap=DECK, bottom=m.detail)
    for z, h, out, tint in ((20.25, .3, .2, TRIM), (19.6, .2, .03, STRIPE), (23.25, .2, .03, STRIPE)):
        for i, (a, b) in enumerate(edges(OCT)):
            w = m.wall(a, b)
            if out > .1:
                if m.detail:
                    w.box(w.length/2, z, w.length+.16, .4, h, tint)
                else:
                    w.panel(w.length/2, z, w.length, h, tint, .05)
            elif i % 2 or z > 23:
                w.panel(w.length/2, z, w.length, h, tint, out)
    for i, (a, b) in enumerate(edges(OCT)):
        if i % 2:                             # paired lights on the four diagonals
            w = m.wall(a, b)
            for k, (s, z, h) in enumerate([(-.47, 11.8, 2.9), (.47, 11.8, 2.9), (-.47, 15.3, 3.1), (.47, 15.3, 3.1)]):
                arched(m, w, w.length/2+s, z, .6, h, LAMP if k == (i*3) % 4 else PANE)

    w = gable(m, (-7.8, -23.3), (7.8, -23.3), 7, 9.8, 19.5, 22.5)
    rose(m, w, 7.8, 15.35)
    for a, b in (((-20.55, 7.5), (-20.55, -7.5)), ((20.55, -7.5), (20.55, 7.5))):
        w = gable(m, a, b, 4.6, 0, 20.1, 22.4)
        c = w.length/2
        stripes(m, w, gaps=[(c-1.9, c+1.9)])
        frieze(m, w)
        triple(m, w)
    gable(m, (7.3, 24.3), (-7.3, 24.3), 8, 12, 19.4, 22)
    m.box(-.1, 25.8, 12, 14.2, 3.4, 3.9, WALL, top=DECK, bottom=False)


def drum(m):
    """The round upper stage: panels, merlons and 28 pinnacles."""
    n = 28
    def ring(r):
        return circle(0, 0, r, n, pi/n)
    m.prism(ring(16.4), 24.3, 25.0, SHADE, cap=TRIM)
    m.prism(ring(16.1), 25.0, 28.8, WALL, cap=DECK)
    if m.detail:
        m.sides(ring(16.25), 28.5, ring(16.25), 28.85, TRIM)
        m.cap(ring(16.25), 28.85, TRIM, [ring(15.6)[::-1]])
    m.sides(ring(14.95), 28.8, ring(14.95), 31.6, WALL)
    m.cap(ring(15.05), 31.6, TRIM, [ring(14.3)[::-1]])
    m.sides(ring(15.05), 31.3, ring(15.05), 31.6, TRIM)
    m.sides(ring(14.3)[::-1], 30.4, ring(14.3)[::-1], 31.6, SHADE)
    for w in m.walls(ring(16.1)):
        c = w.length/2
        w.panel(c, 25.45, 2.55, 2.6, STRIPE, .04)
        w.panel(c, 25.6, 2.25, 2.3, WALL, .07)
        if m.detail:
            w.panel(c, 26.6, .3, .3, STRIPE, .1)
            for k in range(5):
                w.box(c+(k-2)*.6, 28.85, .44, .26, 1.0, WALL, -.22)
                w.panel(c+(k-2)*.6, 29.85, .2, .22, WALL, -.09)
        else:
            w.panel(c, 28.85, w.length*.86, .95, WALL, -.09)
            m.quad(w.pt(w.length*.93, 28.85, -.1), w.pt(w.length*.07, 28.85, -.1),
                   w.pt(w.length*.07, 29.8, -.1), w.pt(w.length*.93, 29.8, -.1), SHADE)
    for i in range(n):
        a = pi/n+tau*i/n
        def post(r, z, w, d, h, tint, cap=None):
            m.box(r*cos(a), r*sin(a), z, d, w, h, tint, a, cap, False)
        post(16.05, 24.9, .72, .6, 4.5, TRIM)
        if m.detail:
            post(15.95, 29.4, .62, .62, 1.0, WALL, False)
            post(15.95, 30.4, .78, .78, .16, TRIM)
            post(15.95, 30.56, .5, .5, 1.45, WALL, False)
            post(15.95, 32.01, .62, .62, .27, TRIM)
        else:
            post(15.95, 29.4, .6, .6, 2.88, TRIM)


# Radius and height of the copper shell, read from the point cloud.
SHELL = [(14.15, 30.65), (13.6, 31.25), (12.98, 32.15), (12.32, 33.25), (11.57, 34.2), (10.68, 35.25), (9.71, 36.25),
         (8.54, 37.3), (7.16, 38.35), (5.49, 39.35), (3.42, 40.25), (2.4, 40.6)]


def dome(m):
    m.cap(circle(0, 0, 14.4, 28, pi/28), 30.6, COPPER)
    shell = SHELL if m.detail else SHELL[::3]+SHELL[-1:]
    m.lathe(0, 0, shell, COPPER, 56 if m.detail else 28)
    m.column(0, 0, 40.45, 2.55, .5, RIB, 28 if m.detail else 10)
    m.column(0, 0, 40.95, 2.1, .45, COPPER, 28 if m.detail else 10, upper=1.2)
    for i in range(28):
        a = pi/28+tau*i/28
        if m.detail:
            for (r, z), (q, t) in zip(SHELL, SHELL[1:]):
                e = [(k*cos(a)-u*sin(a), k*sin(a)+u*cos(a), h+.09)
                     for k, u, h in ((r, -.09, z), (r, .09, z), (q, .09, t), (q, -.09, t))]
                m.quad(*e, RIB)
                for j, f in ((0, 3), (2, 1)):
                    g, h = e[j], e[f]
                    m.quad(*((g, h, (*h[:2], h[2]-.16), (*g[:2], g[2]-.16)) if j == 0 else
                             (g, h, (*h[:2], h[2]-.16), (*g[:2], g[2]-.16))), RIB)


def rear(m):
    """Low wings behind the sanctuary, then the Assembly Hall."""
    block(m, [(-18.3, 11.5), (-6, 11.5), (-6, 29.95), (-18.3, 29.95)], 0, 8.7, 10.1)
    block(m, [(6, 11.5), (18.3, 11.5), (18.3, 29.95), (6, 29.95)], 0, 8.7, 9.6)
    block(m, [(-10.6, 14), (12.3, 14), (12.3, 29.95), (-10.6, 29.95)], 8, 12.95, 13.35)
    block(m, [(-17.1, 26), (-10.3, 26), (-10.3, 29.95), (-17.1, 29.95)], 8, 12.95, 13.35)
    turret(m, 12.2, 23.9, 9, 15.6, 19.0, 1.05)

    link = m.wall((-18.3, 29.95), (-18.3, 11.7))
    stripes(m, link, 4.6)
    link.panel(link.length/2, 5.1, link.length, .16, TRIM, .05)
    for i in range(6):
        s = 1.7+i*2.95
        for u in (-.48, .48):
            arched(m, link, s+u, 2.0, .7, 2.0, LAMP if (i, u > 0) in ((1, True), (4, False)) else PANE)
            link.panel(s+u, 6.1, .76, 1.6, LAMP if (i, u > 0) == (3, True) else PANE, .06)
    court = m.wall((18.3, 12.2), (18.3, 25.8))
    for i in range(4):
        for z in (2.2, 5.8):
            court.panel(2+i*3.4, z, 1.5, 1.8, LAMP if (i, z) in ((1, 5.8), (3, 2.2)) else PANE, .06)

    west, east = -20.2, 18.7
    block(m, [(west, 29.9), (11.7, 29.9), (11.7, 47.1), (west, 47.1)], 0, 17.0, 17.65)
    block(m, [(11.7, 29.9), (east, 29.9), (east, 47.1), (11.7, 47.1)], 0, 15.55, 15.9)
    hall = m.wall((west, 47.1), (west, 29.9))
    stripes(m, hall, 4.6)
    c = hall.length/2
    for z in (5.2, 15.6):
        hall.panel(c, z, hall.length, .2, TRIM if z < 9 else STRIPE, .05)
    for i in (-1, 0, 1):
        hall.panel(c+i*1.6, 8.0, 1.35, 4.8, LAMP if i == 1 else PANE, .07)
        if m.detail:
            for z in (9.2, 10.4, 11.6):
                hall.panel(c+i*1.6, z, 1.35, .08, TRIM, .1)
    hall.box(c, 7.6, 5.3, .35, .3, TRIM)
    hall.box(c, 12.85, 5.3, .35, .3, TRIM)
    for i in range(5):
        arched(m, hall, c+(i-2)*2.9, 1.9, 1.3, 2.6, LAMP if i == 3 else PANE)
    for w, dark in ((m.wall((east, 30), (east, 47)), 1), (m.wall((18.7, 47.1), (west, 47.1)), 2)):
        k = int(w.length//3.8)
        for i in range(k):
            w.panel(w.length*(i+.5)/k, 11, 1.4, 2.1, LAMP if i % 5 == dark else PANE, .06)
    for y in (31.0, 46.0):
        turret(m, -19.05, y, 17.0, 18.1, 21.45, .95)

    # Air handling plant and ducts, as they appear from above.
    m.box(-7.4, 38.4, 17, 1.7, 10.8, 1.15, metal("c3c7c8"), bottom=False)
    m.box(-3.4, 38.3, 17, 6.2, 2.2, 1.1, metal("b4b9ba"), bottom=False)
    m.box(-6.2, 33.2, 17, 3.2, 2, 1.3, metal("a9afb1"), bottom=False)
    m.box(-6.8, 43.4, 17, 3.8, 1.9, 1.3, metal("a9afb1"), bottom=False)
    m.box(7.6, 38.3, 17, 5, .9, .7, metal("c3c7c8"), bottom=False)
    for y in (34.5, 42.4):
        m.box(14.7, y, 15.55, 1.5, 1.7, 1.9, metal("b4b9ba"), bottom=False)


def school(m):
    """The attached classroom wings, kept plain. Courts between them stay open."""
    def wing(ring, h, top, z=0):
        if m.detail:
            block(m, ring, z, h, top)
        else:
            m.prism(ring, z, top, WALL, cap=DECK)

    def windows(a, b, floors, step, lit):
        w = m.wall(a, b)
        n = max(1, round(w.length/step))
        for j, z in enumerate(floors):
            if not m.detail:
                w.panel(w.length/2, z+.3, w.length*.9, 1.1, PANE, .04)
            for i in range(n):
                on = (i*3+j*5) % 11 == lit
                if m.detail or on:
                    w.panel(w.length*(i+.5)/n, z, 1.7, 1.7, LAMP if on else PANE, .07)

    wing([(18.6, 26), (22.1, 26), (22.1, 50.3), (18.6, 50.3)], 8.7, 9.0)
    wing([(-20.2, 47), (-9.6, 47), (-9.6, 50.3), (22, 50.3), (22, 61.6), (9.9, 61.6), (9.9, 69.9), (-20.2, 69.9)], 8.6, 9.0)
    m.box(-2.8, 57.5, 8.6, 7.4, 8.4, 3.2, WALL, top=DECK, bottom=False)
    wing([(22.1, 38.1), (27.2, 38.1), (27.2, 55), (22.1, 55)], 12.8, 13.1)
    wing([(27.2, 38.1), (55.3, 38.1), (55.3, 54.6), (27.2, 54.6)], 9.7, 10.2)
    wing([(22, 55), (25.4, 55), (25.4, 60.8), (53.3, 60.8), (53.3, 56.9), (64.7, 56.9), (64.7, 82.7), (22, 82.7)], 9.7, 10.1)
    wing([(22.1, 27.4), (31.7, 27.4), (31.7, 38.2), (22.1, 38.2)], 5.8, 6.1)
    wing([(51.8, 27.4), (55.3, 27.4), (55.3, 38.2), (51.8, 38.2)], 6.7, 6.9)
    # The 1929 range on Harvard Boulevard, under a red tile roof.
    x0, x1, x, y0, y1 = 55.3, 65.1, 60.2, 27.4, 57
    m.box(x, (y0+y1)/2, 0, x1-x0, y1-y0, 10.5, WALL, top=False, bottom=False)
    m.quad((x1+.25, y0, 10.45), (x1+.25, y1, 10.45), (x, y1, 12.1), (x, y0, 12.1), CLAY)
    m.quad((x0-.25, y1, 10.45), (x0-.25, y0, 10.45), (x, y0, 12.1), (x, y1, 12.1), CLAY)
    m.tri((x0, y0, 10.5), (x1, y0, 10.5), (x, y0, 12.1), WALL)
    m.tri((x1, y1, 10.5), (x0, y1, 10.5), (x, y1, 12.1), WALL)
    windows((-20.2, 69.9), (-20.2, 47.1), (1.9, 5.5), 3.2, 4)
    windows((9.9, 69.9), (-20.2, 69.9), (1.9, 5.5), 3.4, 7)
    windows((x1, y0), (x1, y1), (2.2, 6.4), 3.3, 5)
    windows((64.7, 57.2), (64.7, 82.7), (2.0, 5.9), 3.4, 2)
    windows((64.7, 82.7), (22, 82.7), (2.0, 5.9), 3.6, 9)
    windows((31.7, 38.1), (51.8, 38.1), (2.0, 5.9), 3.4, 3)


def garden(m):
    bed = [(-20.8, -30.2), (-15, -30.2), (-15, -15.6), (-20.8, -10.6)]
    m.prism(bed, 0, .1, "a99f8c", cap="7f9468")
    if m.detail:
        m.tree(-17.6, -25.6, .1, 4.6)
        m.tree(-18.2, -18.6, .1, 5)


def build(m):
    base(m)
    portal(m)
    middle(m)
    for x in (-9.7, 9.7):
        turret(m, x, -26.75, 10.2, 13.1, 17.6, 1.12)
    drum(m)
    dome(m)
    rear(m)
    school(m)
    garden(m)
    for x in (-7.35, 7.35):
        m.light(x, FRONT-.5, 3.4, 5, "ffc98d")
