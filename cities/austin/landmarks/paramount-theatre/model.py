"""Paramount Theatre · Austin, Texas.

+X runs from Congress Avenue to the alley, +Y toward 8th Street. Roof levels
and wall lines come from classified 2017 lidar in this frame.
"""
from math import cos, sin, pi

from art import (
    ashlar, brass, brick, ceramic, glass, lit, lit_stone, metal, washed, window,
)
from architecture import mechanical

PLACE = {'name': 'Paramount Theatre',
 'at': [-97.74189317, 30.26934574],
 'angle': -17.27,
 'group': 'building',
 'order': 18,
 'view': [-23, 4.4, 10.4, 19.86, 48, 132.27],
 'detail': 67,
 'replace': [[0.39, -0.24, 3, 3]],
 'frame': 711,
 'anchor': [-23.7, 4.4, 22.5]}

BASE = -3.4
MEMBRANE = "c9c7be"
DARK = glass("3a4248")
ROOM = window("4b4238")
STONE = ashlar("ddd2ba")
WHITE = "ece7da"
IRON = metal("37413f")
GOLD = lit("ffc65c")
RED = washed("cf3b30")


def block(m, x0, x1, y0, y1, z, top, paint, roof=MEMBRANE):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, paint, top=roof, bottom=False)


def coping(m, x0, x1, y0, y1, z, h, paint, t=.34, sides="nsew"):
    """Parapet strips that stand above a recessed roof."""
    if "s" in sides: block(m, x0, x1, y0, y0+t, z, z+h, paint, paint)
    if "n" in sides: block(m, x0, x1, y1-t, y1, z, z+h, paint, paint)
    if "w" in sides: block(m, x0, x0+t, y0+t, y1-t, z, z+h, paint, paint)
    if "e" in sides: block(m, x1-t, x1, y0+t, y1-t, z, z+h, paint, paint)


def street(m, x, y0, y1):
    """West wall, measured from its north end. Positive depth is the sidewalk."""
    return m.wall((x, y1), (x, y0))


def theatre(m):
    red = brick("8b4a3f")
    side = brick("a8624e")
    trim = "e9e2d0"
    tile = ceramic("4b6e50")
    s, n = -7., 15.7
    # Front house. Only the strip facing the avenue is tiled. The roof is flat.
    block(m, -22.1, -11.5, s, n, BASE, 13.9, red, False)
    block(m, -20.1, -15.9, s, n, 13.9, 17.4, red)
    block(m, -15.9, -11.5, s, n, 13.9, 16.6, red)
    block(m, -15.9, -11.9, 1.2, 12, 16.6, 17.4, side)
    m.quad((-22.95, n-.8, 13.95), (-22.95, s+.8, 13.95),
           (-20.1, s+.8, 17.4), (-20.1, n-.8, 17.4), tile)
    block(m, -20.3, -19.9, s+.8, n-.8, 17.35, 17.62, trim, trim)
    for y0, y1 in ((s, s+.8), (n-.8, n)):
        block(m, -22.1, -20.1, y0, y1, 13.9, 17.2, red, trim)
        block(m, -20.9, -19.5, y0-.05, y1+.05, 17.2, 18.1, red, trim)
    # Slightly crowned auditorium between low parapets, then the stagehouse.
    crown = [(-4.9, 14.6), (-1.5, 15.65), (5, 16.1), (11.5, 15.75), (15.6, 14.6)]
    a, b = -11.5, 16.6
    m.quad((a, -4.9, BASE), (b, -4.9, BASE), (b, -4.9, 14.6), (a, -4.9, 14.6), side)
    m.quad((b, 15.6, BASE), (a, 15.6, BASE), (a, 15.6, 14.6), (b, 15.6, 14.6), side)
    for (u, p), (v, q) in zip(crown, crown[1:]):
        m.quad((a, u, p), (b, u, p), (b, v, q), (a, v, q), MEMBRANE)
    coping(m, a, b, -4.9, 15.6, 14.4, 1.42, side, sides="ns")
    block(m, 16.6, 27, -5, 15.6, BASE, 17.9, side)
    coping(m, 16.6, 27, -5, 15.6, 17.9, .6, side)
    block(m, 19.9, 25.3, -.1, 5.2, 17.9, 20.65, "d6d1c4")
    # Narrow service court south of the hall.
    block(m, -11.5, 9.5, -7, -4.9, BASE, 4.4, side, "a29c91")
    block(m, 9.5, 27, -7, -5, BASE, 8.6, side, "a29c91")
    if m.detail:
        block(m, -4.6, 15.4, 5.2, 5.6, 15.95, 16.3, "76756f", "76756f")
        for x, y, w, d in ((-13.6, -3.3, 1.8, 1.5), (-13.8, 13.8, 1.5, 1.2), (-18.4, 9.1, 1.1, 1.1)):
            m.box(x, y, 16.6 if x > -15.9 else 17.4, w, d, .75, metal("8f9490"), bottom=False)
        for y in (8.1, 11.2):
            m.box(21.6, y, 17.9, 1.7, 1.4, .8, metal("8f9490"), bottom=False)

    w = street(m, -22.1, s, n)
    mid = w.length/2
    # Limestone ground floor. The middle three pairs of doors stay busy at night.
    w.panel(mid, -1, w.length, 5.1, STONE, .05)
    for k in range(6):
        w.panel(mid-3.95+k*1.58, -.6, 1.44, 3.5, ROOM if k in (0, 2, 3, 5) else DARK, .1)
    for d, wide, pane in ((-9.7, 1.75, DARK), (-7.0, 2.3, ROOM), (7.0, 2.3, DARK), (9.7, 1.75, DARK)):
        w.panel(mid+d, -.6 if wide < 2 else .5, wide, 3.5 if wide < 2 else 2.2, pane, .1)
    if m.detail:
        for k in range(17):
            z = 5.1+k*.36
            w.panel(mid, z, w.length, .085, brick("b0705a"), .035)
        # Limestone lozenges in the brick frieze, left clear of the three arches.
        for d in (-10.2, -9.1, -8, -6.9, -2.13, 2.13, 6.9, 8, 9.1, 10.2):
            for j, z in enumerate((12.2, 12.75)):
                u = mid+d+(.27 if j else -.27)
                c = [w.pt(u-.13, z, .06), w.pt(u, z-.13, .06), w.pt(u+.13, z, .06), w.pt(u, z+.13, .06)]
                m.quad(*c, trim)
        for u in (.5, w.length-.5):
            w.panel(u, 4.6, .2, 8.6, trim, .19)
    for d in (-9.45, -8.25, -7.05, -4.25, 4.25, 7.05, 8.25, 9.45):
        w.panel(mid+d, 4.85, .92, 1.5, trim, .07)
        w.panel(mid+d, 4.97, .7, 1.26, ROOM if d in (-8.25, 7.05) else DARK, .11)
    for d in (-8.1, 8.1):
        w.panel(mid+d, 9.55, .92, 1.6, trim, .07)
        w.panel(mid+d, 9.72, .68, 1.3, DARK, .11)
    w.box(mid, 11.22, w.length+.08, .22, .55, trim, .1)
    for i, d in enumerate((-4.25, 0, 4.25)):
        u = mid+d
        # One tall white window per bay. The arch above it is solid stone.
        w.panel(u, 7.1, 2.8, 4.12, trim, .09)
        for j in (-1, 0, 1):
            w.panel(u+j*.86, 7.2, .7, 2.05, ROOM if (i+j) % 3 else DARK, .14)
            w.panel(u+j*.86, 9.85, .7, 1.12, ROOM if (i+j) % 3 == 1 else DARK, .14)
        w.arch(u, 11.25, 3.36, 1.98, trim, .25, 10 if m.detail else 6)
        w.arch(u, 11.77, 2.56, 1.2, "cfc6b1", .3, 8 if m.detail else 4)
        w.box(u, 6.72, 3.05, .95, .34, trim, .5)
        if m.detail:
            w.box(u, 9.42, 2.3, .22, .2, trim, .2)
            w.box(u, 9.62, .5, .2, .2, trim, .2)
            w.box(u, 12.86, .42, .22, .52, trim, .33)
            for e in (-.85, .85):
                w.box(u+e, 6.12, .3, .55, .6, trim, .28)
            for z in (7.2, 7.86):
                w.panel(u, z, 3, .07, IRON, .95)
            for j in range(13):
                w.panel(u-1.47+j*.245, 7.06, .055, .84, IRON, .94)
    w.box(mid, 13.28, w.length+.5, .95, .3, trim, .4)
    w.box(mid, 13.58, w.length+.9, 1.3, .42, trim, .5)
    if m.detail:
        for j in range(24):
            w.box(.45+j*(w.length-.9)/23, 12.98, .3, .72, .3, trim, .37)

    # White canopy. Its roof is unlit. Lamps line the lower edge.
    w.box(mid, 3.35, w.length, 3.65, .82, WHITE, 1.88, "bdbab0")
    if m.detail:
        for z in (3.55, 3.8):
            w.panel(mid, z, w.length, .06, "b9b4a6", 3.74)
        for j in range(46):
            u = .5+j*(w.length-1)/45
            if abs(u-mid) > 5.8:
                w.panel(u, 3.34, .15, .13, GOLD, 3.77)
    for d in (-11.1, -5.75, 5.75, 11.1):
        w.box(mid+d, 2.85, .62, .62, 1.9, WHITE, 3.72)
        if m.detail:
            w.box(mid+d, 4.62, .84, .84, .16, WHITE, 3.72)
    w.box(mid, 3.2, 10.9, .7, 1.72, metal("22604e"), 3.62)
    w.panel(mid, 3.42, 10.4, 1.28, lit_stone("fff0cf"), 4.01)
    for z in (3.24, 4.75):
        w.panel(mid, z, 10.8, .11, GOLD, 4.01)
    if m.detail:
        for z in (3.82, 4.24):
            w.panel(mid, z, 10.2, .035, "8d8677", 4.04)
    # Red crest over the reader board, with its blank medallion.
    outline = [(-4.1, 4.92), (-2.8, 5.2), (-1.6, 5.75), (-.75, 6.4),
               (.75, 6.4), (1.6, 5.75), (2.8, 5.2), (4.1, 4.92)]
    for k, ((u, z), (v, q)) in enumerate(zip(outline, outline[1:])):
        for out, flip in ((3.95, 0), (3.6, 1)):
            c = [w.pt(mid+u, 4.92, out), w.pt(mid+v, 4.92, out), w.pt(mid+v, q, out), w.pt(mid+u, z, out)]
            m.quad(*(c[::-1] if flip else c), RED)
        if m.detail and k != 3:
            m.beam(w.pt(mid+u, z, 3.97), w.pt(mid+v, q, 3.97), .06, GOLD, 4)
            m.beam(w.pt(mid+(u+v)*.24, 4.98, 3.98), w.pt(mid+(u+v)/2, (z+q)/2-.06, 3.98), .055, GOLD, 4)
    r = 10 if m.detail else 6
    for k in range(r):
        p, q = 2*pi*k/r, 2*pi*(k+1)/r
        m.tri(w.pt(mid, 5.72, 4.03), w.pt(mid+.58*cos(p), 5.72+.74*sin(p), 4.03),
              w.pt(mid+.58*cos(q), 5.72+.74*sin(q), 4.03), trim)
    blade(m, w.xy(mid)[1])
    for d in (-6.8, 0, 6.8):
        m.light(-24.6, 4.35+d, 2.95, 3.4, "ffb369", False)


def blade(m, y):
    """The 48 ft sign stands edge-on to the wall, with broad north and south faces."""
    green = metal("1f6b50")
    x, half, t = -23.7, .91, .24
    m.box(x, y, 7.6, 2*half, 2*t, 12.6, green)
    for sign in (-1, 1):
        # A wall running west sees south. Reverse it for the north face.
        g = m.wall((x-sign*-2, y+sign*t), (x+sign*-2, y+sign*t))
        for u in (2-half+.08, 2+half-.08):
            g.panel(u, 7.6, .16, 12.1, GOLD, .03)
        g.panel(2, 7.6, 1.8, .16, GOLD, .035)
        # Swelling scrolls at the shoulder and the foot.
        for e in (-1, 1):
            g.box(2+e*1.06, 17.1, .32, .3, 2.5, GOLD, -.1)
            g.box(2+e*.98, 7.75, .2, .3, 1., GOLD, -.1)
        # Alternating rays make the fan. Its silhouette is shared by both scales.
        rays = 13
        for k in range(rays):
            p, q = pi*(k/rays*1.16-.08), pi*((k+1)/rays*1.16-.08)
            c = (p+q)/2
            def at(angle, f, out=.02):
                return g.pt(2+1.83*f*cos(angle), 19.55+2.65*f*sin(angle), out)
            m.tri(at(p, 0), at(p, .93), at(q, .93), RED)
            if m.detail:
                e = (q-p)*.24
                m.quad(at(c-e, .38, .05), at(c-e, 1, .05), at(c+e, 1, .05), at(c+e, .38, .05), GOLD)
            elif not k % 2:
                m.tri(at(c, .3, .05), at(p, 1, .05), at(q, 1, .05), GOLD)
        for k in range(6):
            p, q = pi*k/6, pi*(k+1)/6
            m.tri(g.pt(2, 19.75, .08), g.pt(2+.72*cos(p), 19.75+.62*sin(p), .08),
                  g.pt(2+.72*cos(q), 19.75+.62*sin(q), .08), lit_stone("fff0d4"))
    # Close the narrow rim between the two fan faces.
    rim = [(x+1.7*cos(pi*(k/13*1.16-.08)), 19.55+2.46*sin(pi*(k/13*1.16-.08))) for k in range(14)]
    for (a, c), (b, d) in zip(rim, rim[1:]):
        m.quad((a, y-t, c), (a, y+t, c), (b, y+t, d), (b, y-t, d), RED)
    # Red steel frame back to the parapet and the bracket under the sign.
    steel = metal("9c4038")
    for e in (-1, 1):
        m.beam((-22.85, y, 17.8), (-22.2, y+e*2.3, 14.1), .09, steel, 4)
    m.beam((-22.85, y, 17.2), (-20.3, y, 17.45), .09, steel, 4)
    m.beam((-22.9, y, 8.3), (-22.1, y, 7.9), .11, steel, 4)
    m.beam((-22.9, y, 11.1), (-22.1, y, 11.1), .11, steel, 4)


def state(m):
    """White Art Deco front, unequal parapets and the sloping hall behind."""
    black = "33373a"
    s, j, n = 15.75, 22.6, 29.8
    block(m, -21.6, -19.4, s, j, BASE, 7, WHITE)
    block(m, -19.4, -13, s, j, BASE, 10.15, WHITE)
    block(m, -21.9, -13, j, n, BASE, 9.7, WHITE)
    coping(m, -21.9, -13, j, n, 9.7, 1.6, WHITE, .4, "nws")
    wall = "c8bfae"
    x0, x1, h, k = -13, 19.2, 12.3, 10.7
    for a, b, p, q in (((x0, s), (x1, s), h, k), ((x1, s), (x1, n), k, k),
                       ((x1, n), (x0, n), k, h), ((x0, n), (x0, s), h, h)):
        m.quad((*a, BASE), (*b, BASE), (*b, q), (*a, p), wall)
    m.quad((x0, s, h), (x1, s, k), (x1, n, k), (x0, n, h), MEMBRANE)
    block(m, x1, 26, s, n, BASE, 11.2, wall)
    for y0, y1 in ((18.8, 21.4), (25, 27.4)):
        block(m, 20.4, 25.1, y0, y1, 11.2, 13.3, metal("a9aca6"))
    # South bay with its deep dark entrance, then the taller sign bay.
    w = street(m, -21.6, s, j)
    w.panel(3.4, -.4, 4.7, 4.75, DARK, .06)
    w.panel(3.4, 5.15, 2.8, .85, DARK, .06)
    v = street(m, -21.9, j, n)
    for k in range(4):
        v.panel(1.35+k*1.5, -.4, 1.34, 3.4, ROOM if k in (1, 2) else DARK, .06)
    v.box(3.6, 3.65, 6.9, 3.5, 1.15, RED, 1.8, "a9a79e")
    v.panel(3.6, 3.87, 6.4, .7, lit_stone("fff0cf"), 3.58)
    for z in ((5.9, 6.9, 7.9, 8.9) if m.detail else (6.4, 8.4)):
        for u in (.72, 6.48):
            v.panel(u, z, 1.44, .28 if m.detail else .5, black, .05)
    if m.detail:
        for z in (.1, .55, 1.):
            w.panel(.5, z, .95, .2, black, .05)
            w.panel(6.35, z, .95, .2, black, .05)
        for u in (2.1, 5.1):
            v.panel(u, 6.6, .9, 1.7, DARK, .06)
    # Blank red blade and roof mast seen in the lidar profile.
    orange = washed("cb4c32")
    v.box(3.6, 5.05, .5, 2., 8.5, orange, 1.3)
    v.box(3.6, 5.6, .62, 1.3, 7.3, metal("31404a"), 1.3)
    v.box(3.6, 13.55, .56, 1.2, .35, GOLD, 1.2)
    m.column(-21.2, 26.2, 9.7, .09, 8.8, IRON, 5, .05)
    m.light(-24.4, 26.2, 3.2, 2.6, "ffb369", False)


def corner(m):
    """Low 8th Street corner as surveyed in 2017."""
    wall = "c9bca6"
    s, n = 29.8, 43.1
    block(m, -22.2, 26.3, s, n, BASE, 6.1, wall)
    coping(m, -22.2, 26.3, s, n, 6.1, .6, wall, sides="nwe")
    w = street(m, -22.2, s, n)
    for k in range(4):
        w.panel(1.9+k*3.17, .1, 2.6, 3.3, ROOM if k == 1 else DARK, .06)
    w.box(w.length/2, 5.35, w.length, .3, .4, STONE, .12)
    w.box(3.6, 3.75, 6.8, 2.6, .3, IRON, 1.3)
    north = m.wall((26.3, n), (-22.2, n))
    for k in range(11):
        north.panel(2.4+k*4.37, .7, 2.9, 2.7, ROOM if k in (3, 8) else DARK, .06)


def veranda(m, x0, x1, y0, y1, z, posts, vertical=True):
    """Sidewalk deck on slim iron posts. The outer rail is open."""
    block(m, x0, x1, y0, y1, z-.28, z, IRON, "9d968a")
    m.quad((x0, y1, z-.28), (x1, y1, z-.28), (x1, y0, z-.28), (x0, y0, z-.28), IRON)
    a, b = ((x0+.15, y0+.15), (x0+.15, y1-.15)) if vertical else ((x0+.15, y0+.15), (x1-.15, y0+.15))
    for i in range(posts):
        f = i/(posts-1)
        p = (a[0]+(b[0]-a[0])*f, a[1]+(b[1]-a[1])*f)
        m.column(*p, -1.4, .11, z+1.15, IRON, 5, cap=False)
        if m.detail:
            m.column(*p, z, .07, .95, IRON, 4)
    m.beam((*a, z+.95), (*b, z+.95), .055, IRON, 4)
    if m.detail:
        m.beam((*a, z+.5), (*b, z+.5), .04, IRON, 4)


def shops(m):
    """Two narrow historic fronts. The 2017 roofs are crowded with equipment."""
    tan, pale = brick("c39a75"), brick("b98a6c")
    for s, n, top, paint in ((-14.7, -7, 8.4, tan), (-26.9, -14.7, 8.2, pale)):
        block(m, -22.1, 10.5, s, n, BASE, top, paint, "a9a69d")
        block(m, 10.5, 26.6, s, n, BASE, 9.4, paint, "b5b2a8")
        coping(m, -22.1, 10.5, s, n, top, .55, paint, .4, "w")
        w = street(m, -22.1, s, n)
        count = 5 if n == -7 else 7
        step = w.length/count
        for i in range(count):
            u = step*(i+.5)
            w.panel(u, -.7, step*.72, 3.4, ROOM if i in (1, 5) else DARK, .06)
            if n == -7:
                w.arch(u, 4.55, 1.08, 2.45, STONE, .06, 6 if m.detail else 3)
                w.arch(u, 4.6, .8, 2.2, metal("6b7265"), .1, 6 if m.detail else 3)
            else:
                w.panel(u, 4.6, 1.05, 2.1, STONE, .06)
                w.panel(u, 4.7, .82, 1.85, ROOM if i in (2, 3) else DARK, .1)
            if m.detail and n == -7:
                w.box(step*i+.1, 7.3, .24, .3, 1.45, paint, .12)
        w.box(w.length/2, 7.55, w.length, .4, .3, STONE, .16)
    veranda(m, -25.8, -22.1, -14.5, -7.4, 3.8, 4)
    veranda(m, -25.8, -22.1, -26.7, -14.8, 3.4, 5)
    unit, grille = metal("9ba09c"), "535d60"
    # Large cooling tower beside the alley. Its fan is visible in the air photo.
    block(m, 17, 22, -14.4, -9.4, 9.4, 13.5, unit)
    m.column(19.5, -11.9, 13.5, 1.75, .3, grille, 14 if m.detail else 7)
    for x0, x1, y0, y1, z, top in (
            (-12.6, -7.6, -19, -15.4, 8.2, 11.3), (10.6, 15.4, -19.2, -17, 9.4, 11.1),
            (22.4, 25.8, -18.8, -16.8, 9.4, 11.6), (0, 8.6, -25.1, -23.6, 8.2, 11.4),
            (-19.8, -17, -12.6, -9.6, 8.4, 10.5), (-4.6, -2, -22.6, -19.6, 8.2, 10.2)):
        block(m, x0, x1, y0, y1, z, top, unit)
        if m.detail:
            m.column((x0+x1)/2, (y0+y1)/2, top, min(x1-x0, y1-y0)*.36, .16, grille, 9)


def hotel(m):
    """Stephen F. Austin Hotel. Brick slab, limestone base and iron veranda."""
    wall = brick("c8ac90")
    s, n, a, b, top = -42.7, -26.9, -21.9, 26.5, 50.2
    block(m, a, b, s, n, BASE, 7.6, STONE, False)
    block(m, a, b, s, n, 7.6, top, wall)
    coping(m, a, b, s, n, top, 1, wall)
    block(m, -12.8, -5, n, -24.2, 8.2, 49.9, wall)
    walls = m.walls([(a, s), (b, s), (b, n), (a, n)])
    for f, w in enumerate(walls):
        long = f in (0, 2)
        count = 16 if long else 5
        step = (w.length-1.4)/count
        size = 1.18
        w.box(w.length/2, 7.4, w.length+.3, .35, .45, STONE, .12)
        w.box(w.length/2, 46.1, w.length+.1, .22, .34, STONE, .08)
        w.box(w.length/2, 50.75, w.length+.7, .5, .5, STONE, .18)
        for i in range(count):
            u = .7+step*(i+.5)
            x = w.xy(u)[0]
            if f != 2:
                w.panel(u, -.6, step*.68, 3.4, ROOM if (i*5+f) % 4 == 1 else DARK, .06)
                w.arch(u, 3.75, step*.56, 3.2, ROOM if (i*3+f) % 5 == 2 else DARK, .06,
                       6 if m.detail else 3)
            if f == 2 and -13.6 < x < -4.2:
                continue
            for j in range(13):
                z = 8.55+j*3.2
                if f == 2 and z < 9:
                    continue
                on = (i*7+j*5+i*j*3+f*11) % 17 < 4
                w.panel(u, z, size, 1.85, ROOM if on else DARK, .05)
                if m.detail:
                    w.panel(u, z-.16, size+.2, .16, STONE, .07)
    veranda(m, -25.8, a, -46, n, 3.5, 6)
    veranda(m, a, 17.6, -46, s, 3.5, 11, False)
    unit = metal("959b98")
    # Rooftop plant. The small upper box is the highest surveyed roof.
    mechanical(m, 12.45, -32.7, top, 14.3, 10.5, 4.8, "c9c1b1", "d8d4c9", vents=0)
    block(m, 14.8, 17.2, -33.2, -28.2, 55, 56.2, unit)
    block(m, -7, -2.4, -37.2, -33.4, top, 51.6, unit, "5b6263")


def build(m):
    theatre(m)
    state(m)
    corner(m)
    shops(m)
    hotel(m)
