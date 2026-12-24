"""Five attached storefronts, 408 to 422 Congress Avenue · Austin, Texas.

Local +X runs toward Congress and +Y toward Fifth Street. The row shares one
municipal outline, but each party wall and roof keeps its own height.
"""
from math import cos, pi, sin
from art import (ashlar, brick, clear_glass, edges, glass, metal,
                 rectangle, standing_seam, warm, window)

PLACE = {'name': '408–422 Congress',
 'at': [-97.7437015, 30.2669058],
 'angle': -18.4,
 'group': 'building',
 'view': [10, 0, 5, 19.0, 42, 213],
 'detail': 60,
 'replace': [[0, 0, 3, 3]],
 'anchor': [18, 7, 19]}

DARK = glass("33414a")
FRAME = metal("3d4346")
STEEL = metal("2f3336")
STONE = ashlar("d9c7a6")
TAN = brick("b39a80")
PANEL = brick("6b372f")


def block(m, x0, x1, y0, y1, z, west, east, paint, roof):
    """A box whose flat roof falls gently from one end to the other."""
    a, b, c, d = (x0, y0), (x1, y0), (x1, y1), (x0, y1)
    m.quad((*a, z), (*b, z), (*b, east), (*a, west), paint)
    m.quad((*b, z), (*c, z), (*c, east), (*b, east), paint)
    m.quad((*c, z), (*d, z), (*d, west), (*c, east), paint)
    m.quad((*d, z), (*a, z), (*a, west), (*d, west), paint)
    m.quad((*a, west), (*b, east), (*c, east), (*d, west), roof)


def plate(w, pts, back, front, paint):
    """Convex profile in the wall plane, pushed out to a shallow relief."""
    face = [w.pt(s, z, front) for s, z in pts]
    for i in range(1, len(face)-1):
        w.model.tri(face[0], face[i], face[i+1], paint)
    for (a, b), (c, d) in edges(pts):
        w.model.quad(w.pt(a, b, back), w.pt(c, d, back),
                     w.pt(c, d, front), w.pt(a, b, front), paint)


def ring(w, s, z, inner, outer, paint, out, n=10):
    """Voussoirs above the springing line z."""
    def at(r, i):
        t = pi*i/n
        return w.pt(s+r*cos(t), z+r*sin(t), out)
    for i in range(n):
        tint = paint[i % len(paint)] if isinstance(paint, list) else paint
        w.model.quad(at(inner, i), at(outer, i), at(outer, i+1), at(inner, i+1), tint)


def rail(m, path, z, h=1.05):
    """Dark pipe guard around a roof terrace."""
    for a, b in zip(path, path[1:]):
        for k in ((1,) if not m.detail else (.35, .68, 1)):
            m.beam((*a, z+h*k), (*b, z+h*k), .035 if k < 1 else .05, STEEL, 4)
        n = max(1, round(((a[0]-b[0])**2+(a[1]-b[1])**2)**.5/2.2))
        for i in range(n+1):
            x, y = (p+(q-p)*i/n for p, q in zip(a, b))
            m.beam((x, y, z), (x, y, z+h), .04, STEEL, 4)


def units(m, places, z, size=(.95, .95, .95)):
    """Small condensers. Only their boxes matter from the street or above."""
    if not m.detail:
        return
    for x, y in places:
        m.box(x, y, z, *size, "a5a9a8", top="70777a", bottom=False)


def robertson(m):
    """416: banded red brick, three arched bays and a castellated skyline."""
    red, deep = brick("a4513f"), brick("8c4032")
    block(m, -25.2, 24.45, -.4, 13.6, -2, 14.6, 15.4, TAN, "a9adac")
    w = m.wall((24.45, -.4), (24.45, 13.6))
    m.box(24.3, 6.6, 4.35, .9, 14, 11.35, red, top="b7aa95")
    w = m.wall((24.75, -.4), (24.75, 13.6))
    w.box(7, -2, 14, .62, 6.35, STONE, -.31)
    centres, piers = (2.72, 7, 11.28), (.54, 4.86, 9.14, 13.46)
    for i, s in enumerate(centres):
        # Broad stone arch at the pavement with a recessed shopfront.
        w.panel(s, -.05, 3.22, 2.68, warm("4c4a42") if i == 1 else DARK, .05)
        for a, b in ((-1.61, -1.1), (-1.1, 0), (0, 1.1), (1.1, 1.61)):
            za, zb = (2.63+.92*(1-(t/1.61)**2)**.5 if abs(t) < 1.61 else 2.63 for t in (a, b))
            m.quad(w.pt(s+a, 2.63, .05), w.pt(s+b, 2.63, .05),
                   w.pt(s+b, zb, .05), w.pt(s+a, za, .05), DARK)
        if m.detail:
            for d in (-.54, .54):
                w.panel(s+d, -.05, .1, 3.35, FRAME, .09)
            w.panel(s, 2.42, 3.2, .13, FRAME, .1)
            w.panel(s, -.05, 3.2, .42, "8d7a63", .09)
        # Second floor: tripartite sash below small transom lights.
        for j in range(3):
            lit = (i, j) in ((0, 1), (2, 0))
            w.panel(s+(j-1)*1.07, 5.02, .96, 2.18, window("5a5b54") if lit else DARK, .06)
            if m.detail:
                w.panel(s+(j-1)*1.07, 7.38, .96, .68, glass("4f4a3f"), .06)
                w.panel(s+(j-1)*1.07, 6.05, .96, .07, "eee3cd", .09)
        for d in (-1.6, -.535, .535, 1.6):
            w.panel(s+d, 4.95, .13, 3.2, "eee3cd", .1)
        w.panel(s, 7.2, 3.3, .17, "eee3cd", .11)
        w.panel(s, 8.1, 3.5, .3, STONE, .14)
        w.panel(s, 4.72, 3.5, .26, STONE, .15)
        # Third floor arch, its deep brick voussoirs and carved keystone.
        lit = i == 1
        w.arch(s, 9.15, 3.02, 3.62, window("6b6655") if lit else DARK, .06, 12 if m.detail else 6)
        ring(w, s, 11.26, 1.5, 1.68, "eee3cd", .1, 12 if m.detail else 6)
        ring(w, s, 11.26, 1.68, 2.02, deep, .12, 12 if m.detail else 6)
        plate(w, [(s-.3, 12.82), (s+.3, 12.82), (s+.5, 13.78), (s-.5, 13.78)], 0, .19, STONE)
        for d in (-.5, .5):
            w.panel(s+d, 9.15, .12, 3.4, "eee3cd", .1)
        w.panel(s, 11.06, 3, .13, "eee3cd", .11)
        w.panel(s, 8.88, 3.4, .27, STONE, .15)
        if m.detail:
            w.panel(s, 10.1, 3, .07, "eee3cd", .09)
            for d in (-1.78, 1.78):
                w.panel(s+d, 10.5, .42, .8, STONE, .14)
        # Raking stone eyebrow, interrupting the checkered parapet.
        for sign in (-1, 1):
            pts = [(s+sign*2.13, 12.93), (s+sign*2.13, 13.3), (s, 15.22), (s, 14.8)]
            plate(w, pts if sign > 0 else pts[::-1], 0, .36, "a99c86")
        w.box(s, 14.95, .62, .7, .92, STONE, .02)
        if m.detail:
            for side in (-1, 1):
                for r in range(5):
                    for c in range(5):
                        x = .85+c*.27
                        z = 14.02+r*.27
                        if (r+c) % 2 or z < 15.3-(x-.12)*.9:
                            continue
                        w.panel(s+side*x, z, .27, .27, "dccfb4", .05)
                w.box(s+side*1.15, 15.7, .42, .8, .27, STONE, -.1)
    w.box(7, 15.55, 14, .75, .19, STONE, -.08)
    w.box(7, 4.2, 14.1, .85, .24, STONE, -.12)
    for i, s in enumerate(piers):
        top = 16.75 if i in (1, 2) else 15.95
        w.box(s, 4.4, .96, .58, top-4.4, red, .02)
        for z, h in ((5.5, .35), (6.95, .35), (8.4, .42), (10.7, .5), (12.75, .44), (14.35, .5)):
            if m.detail or z in (8.4, 12.75):
                w.box(s, z, 1.02, .64, h, STONE, .03)
        w.box(s, top, 1.16, .84, .2, STONE, 0)
        x, y = w.xy(s, 0)
        m.prism(rectangle(x, y, .84, 1.16), top+.2, top+.75, STONE, cap=False,
                roof=rectangle(x, y, .1, .12))
    # Glazed roof lantern above the central stair.
    m.box(0, 6.6, 15, 10.4, 5, .55, "d6d8d3", top=False, bottom=False)
    lo, hi = 15.55, 17.45
    for y, tint in ((4.1, glass("9db7b8")), (9.1, glass("54705f"))):
        a, b = ((-5.2, y, lo), (5.2, y, lo)) if y < 6 else ((5.2, y, lo), (-5.2, y, lo))
        c, d = (b[0], 6.6, hi), (a[0], 6.6, hi)
        m.quad(a, b, c, d, tint)
        if m.detail:
            for i in range(11):
                x = -5.2+i*1.04
                m.beam((x, y, lo+.03), (x, 6.6, hi+.03), .045, "dfe3df", 4)
    m.tri((5.2, 4.1, lo), (5.2, 9.1, lo), (5.2, 6.6, hi), "ccd0cc")
    m.tri((-5.2, 9.1, lo), (-5.2, 4.1, lo), (-5.2, 6.6, hi), "ccd0cc")
    units(m, [(-16.5+i*1.35, 9.6) for i in range(6)]+[(-12+i*1.4, 4.2) for i in range(2)], 14.75)
    units(m, [(9+i*1.3, y) for i in range(3) for y in (5.2, 9.7)], 15.15)
    m.box(-20.2, 7.4, 14.6, 1.5, 2.2, 1.5, "b9bdba")
    m.box(15.6, 5.2, 15.1, 1.7, 2.2, 1.7, "b9bdba")
    for y in (-.25, 13.45):
        m.box(-.6, y, 14.4, 49.2, .3, 1.25, TAN, top="c6c3bb")
    m.box(-25.05, 6.6, 14.4, .3, 13.4, .85, TAN, top="c6c3bb")
    alley = m.wall((-25.2, 13.6), (-25.2, -.4))
    for i in range(4):
        for j in range(3):
            alley.panel(2+i*3.35, 1.5+j*4.5, 1.3, 2.2,
                        window("5c5e58") if (i, j) in ((1, 1), (3, 2)) else DARK, .05)


def kreisle(m):
    """412: two brick storeys, patterned upper wall and a covered roof lounge."""
    brown, trim = brick("7d4238"), "a9806c"
    block(m, -24.5, 24.45, -14.6, -.4, -2, 10.55, 11.3, TAN, "a7aaa7")
    w = m.wall((24.7, -14.6), (24.7, -.4))
    w.box(7.1, -2, 14.18, .5, 13.75, brown, -.25)
    # Shallow, softly stepped pediment.
    plate(w, [(4.2, 11.75), (10, 11.75), (9.2, 12.05), (8, 12.4), (6.2, 12.4), (5, 12.05)], -.4, .02, brown)
    m.box(24.45, -7.5, 12.35, .58, 2.1, .12, trim)
    w.box(7.1, 10.62, 14.2, .8, .26, trim, .02)
    w.box(7.1, 4.32, 14.2, .7, .26, trim, .02)
    for i in range(4):
        s = 2.05+i*3.36
        w.panel(s, -.12, 3.02, 3.5, warm("4d4940") if i == 2 else DARK, .06)
        if m.detail:
            for d in (-.76, .76):
                w.panel(s+d, -.12, .08, 3.5, FRAME, .1)
            w.panel(s, 2.68, 3.02, .12, FRAME, .1)
            w.panel(s, -.12, 3.02, .4, "4a3630", .11)
    # Two groups of narrow, wide and narrow sash.
    for g, start in enumerate((.95, 7.55)):
        for k, (s, width) in enumerate(((.75, 1.15), (2.85, 2.3), (4.95, 1.15))):
            lit = (g, k) in ((0, 2), (1, 1))
            w.panel(start+s, 5.55, width, 2.9, window("5c574b") if lit else DARK, .06)
            w.panel(start+s, 5.3, width+.35, .22, trim, .15)
            if m.detail:
                w.panel(start+s, 7.55, width, .09, "c9bba8", .1)
                n = 2 if width < 2 else 4
                for j in range(1, n):
                    w.panel(start+s+width*(j/n-.5), 5.55, .055, 2.9, "c9bba8", .1)
                w.panel(start+s, 4.75, width, .32, PANEL, .1)
        if m.detail:
            # Raised diagonal bricks make a row of open diamonds.
            for i in range(8):
                a = start+.3+i*.64
                for z0, z1 in ((9.15, 9.95), (9.95, 9.15)):
                    m.beam(w.pt(a, z0, .04), w.pt(a+.64, z1, .04), .05, trim, 4)
            w.panel(start+2.87, 8.98, 5.3, .09, trim, .09)
            w.panel(start+2.87, 10.04, 5.3, .09, trim, .09)
    # Flat metal sidewalk canopy near the north shopfront.
    w.box(10.2, 3.5, 7.2, 1.9, .2, metal("7d8588"), .95)
    if m.detail:
        for s in (7.2, 10.2, 13.2):
            m.beam(w.pt(s, 3.65, 1.75), w.pt(s, 5.05, .05), .035, STEEL, 4)
    m.box(0, -14.45, 10.4, 49, .3, 1.15, TAN, top="c6c3bb")
    # Roof lounge toward the alley: vinyl sides, tents and dark glazed panels.
    m.box(-16.5, -7.5, 10.6, 15.8, 13.7, .12, "8b7762")
    lounge = rectangle(-16.5, -7.5, 15.6, 13.5)
    m.sides(lounge, 10.7, lounge, 12, TAN)
    for f in m.walls(lounge):
        n = max(2, round(f.length/2.6))
        f.panel(f.length/2, 12, f.length, 2, clear_glass("c8cbb9"), .02)
        for i in range(n+1):
            f.box(f.length*i/n, 10.7, .13, .13, 3.35, STEEL)
    m.box(-19.3, -10.4, 14, 9.8, 7.6, .13, glass("4b5358"))
    if m.detail:
        for i in range(7):
            m.box(-24.1+i*1.6, -10.4, 14.13, .1, 7.6, .07, "c8ccca", bottom=False)
        m.box(-19.3, -10.4, 14.15, 9.8, .22, .09, "eceeea", bottom=False)
    for x, y, a, b in ((-21.55, -3.65, 5.3, 5.7), (-16.25, -3.65, 5.3, 5.7),
                       (-11.5, -8.35, 5.4, 5.8), (-11.5, -12.05, 5.4, 4.2)):
        base = rectangle(x, y, a, b)
        m.sides(base, 13.95, rectangle(x, y, a*.45, b*.45), 14.8, "f0efe9")
        m.sides(rectangle(x, y, a*.45, b*.45), 14.8, rectangle(x, y, .16, .16), 15.85, "f0efe9")
    m.box(-11.2, -3.05, 13.85, 4.9, 4.3, .16, "8e9593")
    m.light(-16, -7, 13.2, 8, "ffc27d")
    # Plant, stair and the timber walk across the open roof.
    m.box(14.5, -3.9, 11.1, 3.7, 2.7, 4.6, "a3a8a7", top="7d8486")
    m.box(11.6, -2.9, 11.1, 2, 3.1, 3.1, "5b4c43")
    m.box(9.6, -8, 11, 1.9, 7, 2, "b9bcb8")
    if m.detail:
        m.beam((-7.5, -7.9, 11.25), (10.6, -5.9, 11.25), .3, "927251", 4)
        for x, y in ((-6.6, -3), (-6.6, -5.6), (-6.4, -11.8), (5.4, -8.7), (6, -11.9), (12.2, -7.6)):
            m.box(x, y, 10.85, 1.9, 1.8, 1.45, "a3a8a7", top="70777a", bottom=False)
    side = m.wall((-24.5, -.4), (-24.5, -14.6))
    for i in range(4):
        for j in range(2):
            side.panel(2.1+i*3.3, 1.4+j*4.6, 1.3, 2.1,
                       window("5b5a50") if (i, j) == (2, 1) else DARK, .05)


def telephone(m):
    """410: granite arches below five narrow limestone arches."""
    granite, buff = ashlar("aaa69d"), ashlar("dcc497")
    block(m, -24, .2, -21.65, -14.6, -2, 4.6, 5.2, TAN, "d9d8d1")
    block(m, .2, 24.35, -21.65, -14.6, -2, 9.05, 9.8, TAN, "e4e3dd")
    m.box(-9.8, -19.1, 4.8, 16.2, 2.1, 2.1, "8a7c69", top="73695c")
    w = m.wall((24.75, -21.65), (24.75, -14.6))
    c = w.length/2
    w.box(c, -2, w.length, .55, 6.55, granite, -.275)
    w.box(c, 4.55, w.length, .55, 5.75, buff, -.275)
    n = 12 if m.detail else 6
    for i, s in enumerate((c-1.63, c+1.63)):
        w.arch(s, -.3, 2.3, 3.55, warm("5a4a38") if i else DARK, .05, n)
        ring(w, s, 2.1, 1.15, 1.5, granite, .13, n)
        ring(w, s, 2.1, 1.5, 1.64, buff, .19, n)
        if m.detail:
            w.panel(s, 1.95, 2.3, .16, "3c2c25", .1)
            for d in (-.4, .4):
                w.panel(s+d, -.3, .08, 2.3, "3c2c25", .1)
            if not i:
                w.panel(s, -.3, 2.25, .95, "cdbd9e", .11)
    w.box(c, 4.4, w.length, .8, .34, buff, .02)
    pitch = 1.05
    for i in range(5):
        s = c+(i-2)*pitch
        w.arch(s, 4.98, .72, 2.72, window("635f52") if i == 3 else DARK, .05, 8 if m.detail else 4)
        ring(w, s, 7.34, .36, .56, buff, .15, 8 if m.detail else 4)
        if m.detail:
            w.panel(s, 6.12, .72, .07, "4c3d33", .09)
            w.panel(s, 7.27, .72, .07, "4c3d33", .09)
    for i in range(6 if m.detail else 0):
        s = c+(i-2.5)*pitch
        m.column(*w.xy(s, .13), 4.9, .095, 2.1, "918e88", 7)
        w.box(s, 7, .3, .3, .3, buff, .13)
    for z, h, d in ((8.35, .13, .7), (8.95, .17, .8), (9.75, .24, .98)):
        w.box(c, z, w.length, d, h, buff, .02)
    # Stepped name parapet, deliberately without its lettering.
    w.box(c, 9.95, w.length, .5, .55, buff, -.22)
    w.box(c, 10.5, 3.9, .5, .52, buff, -.22)
    w.box(c, 11.02, 4.1, .62, .14, buff, -.2)
    for s in (.35, w.length-.35):
        w.box(s, 10.5, .7, .55, .4, buff, -.2)
    m.box(12, -21.5, 8.7, 24, .28, 1.35, TAN, top="d8d5cc")
    units(m, [(4, -19.7), (6.2, -19.4)], 9.2, (1.6, 1.4, 1.1))
    m.box(11, -18.4, 9.3, 1.6, 4.2, 1, "a9aba4")


def terrace(m):
    """408: a low shop with a red-roofed bar built over its front half."""
    old, cream, red = brick("a58d74"), "d9c598", standing_seam("a92f30")
    block(m, -24, 1, -28.3, -21.65, -2, 3.7, 4.05, old, "cfcdc4")
    block(m, 1, 25.05, -28.3, -21.65, -2, 5.15, 5.35, old, "c4c0b5")
    w = m.wall((25.35, -28.3), (25.35, -21.65))
    c = w.length/2
    w.box(c, -2, w.length, .6, 7.75, brick("81453a"), -.3)
    for i in range(3):
        s = 1.55+i*1.78
        w.panel(s, -.35, 1.6, 3.2, warm("59503f") if i == 1 else DARK, .05)
        if m.detail:
            w.panel(s, 2.05, 1.6, .1, FRAME, .09)
    w.panel(c, 3.55, 5.6, 1.35, "b7aaa0", .06)
    w.box(c, 5.6, w.length+.1, .75, .22, "a8998a", 0)
    # Cream pavilion in two overlapping volumes. Roof rises toward Congress.
    for x0, x1, y0, y1, a, b in ((8.4, 16.2, -27.9, -22, 7.8, 8.9), (4.4, 8.4, -25.1, -22, 7.3, 7.8)):
        block(m, x0, x1, y0, y1, 5.2, a, b, cream, cream)
        z, e = .05, .28
        m.quad((x0-e, y0-e, a+z), (x1+e, y0-e, b+z), (x1+e, y1, b+z), (x0-e, y1, a+z), red)
        m.quad((x0-e, y0-e, a-.22), (x1+e, y0-e, b-.22), (x1+e, y0-e, b+z), (x0-e, y0-e, a+z), "9f2b2d")
        m.quad((x1+e, y0-e, b-.22), (x1+e, y1, b-.22), (x1+e, y1, b+z), (x1+e, y0-e, b+z), "9f2b2d")
    s = m.wall((8.4, -27.9), (16.2, -27.9))
    s.panel(6, 5.3, 1, 2.1, STEEL, .05)
    f = m.wall((16.2, -27.9), (16.2, -22))
    f.panel(2.95, 5.4, 3.8, 2.3, warm("685a43"), .05)
    # Slatted shade over the street terrace.
    for x in (17, 24.4):
        for y in (-27.8, -22.2):
            m.box(x, y, 5.3, .16, .16, 2.75, "d9dad4")
        m.box(x, -25, 7.95, .16, 5.9, .2, "d9dad4")
    if m.detail:
        for i in range(11):
            m.box(20.7, -27.7+i*.54, 8.15, 7.8, .22, .07, "e6e6e0")
    else:
        m.box(20.7, -25, 8.15, 7.8, 3, .07, "e6e6e0")
    rail(m, [(1.2, -28.1), (8.1, -28.1)], 5.25)
    rail(m, [(16.5, -28.1), (25, -28.1), (25, -21.9)], 5.5)
    rail(m, [(-18.7, -28.1), (.9, -28.1)], 3.95)
    # Separate red-roofed room at the alley.
    block(m, -23.9, -19.2, -26.8, -21.8, 3.6, 6, 6.6, cream, red)
    units(m, [(-12.5, -26.6), (-7, -26.4), (-5.2, -26.6)], 3.95, (1.8, 1.6, 1.2))
    units(m, [(10.2, -28.05+.95)], 8.2, (1.8, .9, .7))
    m.light(20.6, -25, 7.5, 6, "ffbd78", True)


def corner(m):
    """422 and 101 W 5th: a stucco overhang, steel roof frame and low annex."""
    stucco, reveal, shade = "d9d6cd", "f0eee7", "b7b2a8"
    low = [(-4, 13.65), (22.7, 13.65), (22.7, 27.7), (-4, 27.7)]
    lip = [(-4, 13.65), (23.75, 13.65), (23.75, 28.85), (-4, 28.85)]
    m.prism(low, -2, 3.35, "c9c5bb", cap=False)
    m.sides(low, 3.35, lip, 4.3, shade)
    m.prism(lip, 4.3, 7.9, stucco, cap="8f8d86")
    # Window bands sit within a white tray, divided by deep fins.
    east = m.wall((23.75, 13.65), (23.75, 28.85))
    north = m.wall((23.75, 28.85), (-4, 28.85))
    for w, start, end, count, lit in ((east, 1.1, 11.8, 4, (2,)), (north, 3.1, 25, 5, (1, 4))):
        step = (end-start)/count
        w.box((start+end)/2, 6.95, end-start+.3, .42, .22, reveal, .2)
        w.box((start+end)/2, 4.72, end-start+.3, .42, .2, reveal, .2)
        w.panel((start+end)/2, 4.9, end-start, 2.06, shade, .04)
        for i in range(count+1):
            w.box(start+step*i, 4.9, .17, .42, 2.05, reveal, .2)
        for i in range(count):
            wide = min(step-.7, 2.7)
            w.panel(start+step*(i+.5), 5.12, wide, 1.62, window("56564f") if i in lit else DARK, .09)
            if m.detail:
                for d in (0,) if wide < 2.2 else (-wide/6, wide/6):
                    w.panel(start+step*(i+.5)+d, 5.12, .07, 1.62, FRAME, .13)
    # Closed shopfronts are blank, pale panels over a dark curb.
    e, n = m.wall(low[1], low[2]), m.wall(low[2], low[3])
    for w, xs, width in ((e, (1.9, 4.9, 7.9, 10.9), 2.75), (n, (2, 5, 8, 11, 23.8), 2.75)):
        for s in xs:
            w.panel(s, .35, width, 2.55, "bdb9ae", .05)
            if m.detail:
                w.panel(s, .05, width, .33, "55524c", .06)
                for d in (-.46, .46):
                    w.panel(s+d, .35, .05, 2.55, "a5a197", .07)
    for s, width in ((16.4, 4.2), (20.7, 1.1)):
        n.panel(s, .3, width, 2.55, "39322e", .05)
    n.panel(15.6, .5, 1.1, 2.1, warm("6b5a43"), .08)
    # Blank blade boxes at the corner.
    m.box(24.75, 27.8, 5.1, 1.7, .5, 1.15, "f0eee7")
    m.box(24.45, 26.6, 6.5, 1.2, .5, 1.7, "b9764f")
    # Enclosed roof floor with a dark cap, plus the taller service vent.
    room = [(3.4, 14), (12.6, 14), (12.6, 28.3), (-4, 28.3), (-4, 22), (3.4, 22)]
    m.prism(room, 7.9, 11.05, "e2e0d9", cap="5f6061")
    m.prism([(x+(.25 if x > 3.4 else -.25 if x < 0 else 0), y+(.25 if y > 28 else 0)) for x, y in room],
            11.05, 11.32, "3f4244", cap="616364")
    m.box(-.3, 18.1, 7.9, 7.2, 7.6, 1.5, "8e8b83", top="747672")
    m.box(1.4, 24.7, 11.3, 2.6, 2.6, .6, "4b4e50")
    m.prism(rectangle(1.4, 24.7, 3, 3), 11.9, 12.95, "3f4244", cap=False, roof=rectangle(1.4, 24.7, .3, .3))
    units(m, [(6.2, 17.2), (8.2, 17.2), (10.2, 19.2), (5.4, 23.2)], 11.3, (1.2, 1.2, .8))
    m.wall((12.6, 14), (12.6, 28.3)).panel(8.5, 7.95, 6, 2.5, glass("3a464c"), .05)
    # Open steel frame above the Congress terrace.
    m.box(18, 15.4, 10.75, 10.6, 3.1, .18, "777b7a")
    for x in (13, 18.1, 23.2):
        for y in (14, 17.1, 21.7, 28.2):
            m.box(x, y, 7.9, .17, .17, 3.6, STEEL)
        m.box(x, 21.1, 11.45, .17, 14.3, .2, STEEL)
    for y in (17.1, 21.7, 28.2):
        m.box(18.1, y, 11.45, 10.4, .17, .2, STEEL)
    m.box(18.1, 20.5, 11.65, 10.5, .8, .22, "dfe0dc")
    if m.detail:
        for i in range(1, 8):
            m.box(18.1, 20.9+i*.93, 11.5, 10.3, .07, .09, STEEL)
        for x in (15.55, 20.65):
            m.box(x, 22.7, 11.5, .07, 11, .1, STEEL)
    rail(m, [(23.5, 13.9), (23.5, 28.6), (12.9, 28.6)], 7.9)
    m.light(18, 23, 10.6, 7, "ffc98d")
    # Fifth Street annex: one open roof terrace below plain rear rooms.
    m.prism(rectangle(-14.12, 20.95, 20.24, 14.6), -1, 6.3, "cdc9bf", cap="8a8074")
    tan = brick("a8907a")
    m.box(-14.6, 15.9, 6.3, 19.2, 4.5, 3.75, tan, top="8b8d89")
    m.box(-7.3, 21, 6.3, 6.5, 5.8, 3.95, tan, top="858883")
    a = m.wall((-4, 28.25), (-24.24, 28.25))
    a.box(10.1, 6.05, 20.2, .35, .32, "aaa69c", 0)
    for s, w0, tint in ((3.6, 4.2, "bbb6ab"), (7.6, 1.5, "332f2d"), (10.4, 1.7, "332f2d"),
                        (14, 3.6, "bbb6ab"), (18.3, 1.6, "332f2d")):
        a.panel(s, 1, w0, 2.7, tint, .05)
    rail(m, [(-4.2, 28.05), (-24.05, 28.05), (-24.05, 18.4)], 6.3)
    # Two pale shade sails at the alley corner.
    m.tri((-23.8, 27.4, 9.7), (-23.9, 22.6, 10.3), (-20, 26.6, 10.1), "e2e6e2")
    m.tri((-23.9, 22.3, 10.4), (-23.9, 18.6, 9.9), (-18.9, 20.7, 10.2), "e2e6e2")
    for x, y, h in ((-23.8, 27.4, 9.7), (-20, 26.6, 10.1), (-23.9, 22.45, 10.4), (-18.9, 20.7, 10.2)):
        m.beam((x, y, 6.3), (x, y, h), .06, STEEL, 4)
    for x in (-9.5, -12.8, -16.1):
        m.column(x, 26.4, 6.3, .045, 2.5, STEEL, 5)
        m.column(x, 26.4, 8.35, 1.25, .55, "d59b34", 8, upper=0)
        if m.detail:
            m.column(x, 26.4, 7, .55, .06, "6d5442", 8)


def build(m):
    corner(m)
    robertson(m)
    kreisle(m)
    telephone(m)
    terrace(m)
