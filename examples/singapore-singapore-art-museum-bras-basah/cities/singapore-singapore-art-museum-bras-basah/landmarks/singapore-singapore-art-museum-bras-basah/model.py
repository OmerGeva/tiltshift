"""Former Saint Joseph's Institution, 71 Bras Basah Road. Street on negative Y."""
from math import cos, sin, pi, hypot, tau
from art import ashlar, circle, clay, edges, glass, metal, setts, turf, washed, window

EAVE = 10.6
FLOOR = 5.4

# Right half of the main footprint, counterclockwise from the forecourt.
SWEEP = [(14+13*sin(pi/2*i/7), -20.5+14*cos(pi/2*i/7)) for i in range(8)]
OUTER = [(41.5, -20.5), (41.5, -14), (40.7, -8), (39, -3), (37, 1.5), (34, 5)]
RIGHT = [(14, 4.8), *SWEEP, *OUTER, (26.5, 5), (26.5, 30.5)]


def mirror(ring):
    return [(-x, y) for x, y in reversed(ring)]


MAIN = RIGHT + mirror(RIGHT)
CLASSROOM = [(-45.8, 18.2), (-31.2, 18.2), (-31.2, 57.4), (-45.8, 57.4)]
CHAPEL = [(-5.8, 30.5), (5.2, 30.5), (5.2, 57.2), (-5.8, 57.2)]

PLACE = dict(name="Former Saint Joseph's Institution", at=[103.85092, 1.29723], angle=-40,
             group="attraction", view=[0, 8, 7, 18.15, 56, 18], detail=120,
             replace=[MAIN, [(-4.5, -1.7), (4.5, -1.7), (4.5, 4.8), (-4.5, 4.8)], CLASSROOM, CHAPEL],
             lot=dict(ground=[-47.5, -24, 43.5, 59], surface="plaza"))

WHITE = washed("f1ede3")
TRIM = washed("fbf8f0")
BASE = ashlar("d9d5ca")
SHADE = glass("36453f")
PANE = glass("3f6a62")
TILE = clay("b0664a")
RIDGE = clay("98553d")
SLATE = metal("7b8992")
DRUM = washed("f0ded4")
IRON = metal("bfc4c2")
BRONZE = metal("4a3b30")
LAMP = window("56645a")


def shine(k, rate=5):
    # Integer hash, so occupied rooms scatter instead of forming runs.
    k = (k*2654435761) % 2**32
    return (k ^ k >> 15) % 97 < 97/rate


def slope(m, *p, tint=TILE):
    """Upward-facing roof polygon."""
    a, b, c = p[:3]
    if (b[0]-a[0])*(c[1]-a[1]) < (b[1]-a[1])*(c[0]-a[0]):
        p = p[::-1]
    for i in range(1, len(p)-1):
        m.tri(p[0], p[i], p[i+1], tint)


def hip(m, x0, y0, x1, y1, z, top, inset, along_x=True):
    """Hipped roof with its ridge on the longer axis."""
    a, b, c, d = [(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)]
    if along_x:
        y = (y0+y1)/2
        p, q = (x0+inset, y, top), (x1-inset, y, top)
        faces = [(a, b, q, p), (b, c, q), (c, d, p, q), (d, a, p)]
    else:
        x = (x0+x1)/2
        p, q = (x, y0+inset, top), (x, y1-inset, top)
        faces = [(a, b, p), (b, c, q, p), (c, d, q), (d, a, p, q)]
    for f in faces:
        slope(m, *f)
    m.box((x0+x1)/2, (y0+y1)/2, z-.22, x1-x0, y1-y0, .22, TRIM, top=False)
    if m.detail:
        m.beam(p, q, .16, RIDGE, 4)
        for u, v in ((a, p), (d if along_x else b, p), (b if along_x else d, q), (c, q)):
            m.beam(u, v, .13, RIDGE, 4)


def opening(m, w, s, z, width, h, paint, trim=True, out=.06):
    if not m.detail:
        w.arch(s, z, width, h, paint, out, 3)
        return
    w.arch(s, z, width, h, paint, out, 6)
    if trim:
        r, k, mid = width/2, .17, z+h-width/2
        path = [(s+r*cos(pi*i/6), mid+r*sin(pi*i/6), s+(r+k)*cos(pi*i/6), mid+(r+k)*sin(pi*i/6))
                for i in range(7)]
        for a, b in zip(path, path[1:]):
            m.quad(w.pt(a[0], a[1], out+.05), w.pt(a[2], a[3], out+.05),
                   w.pt(b[2], b[3], out+.05), w.pt(b[0], b[1], out+.05), TRIM)


def arcade(m, a, b, n, seed, fine=True):
    """Wide ground arches below paired upper lights, one pilaster per bay."""
    w = m.wall(a, b)
    step = w.length/n
    for i in range(n):
        s, k = (i+.5)*step, seed+i
        wide = min(1.75, step*.62)
        opening(m, w, s, .35, wide, 3.7, LAMP if shine(k, 4) else SHADE, fine)
        pair = min(.82, step*.29)
        for j in (-1, 1):
            opening(m, w, s+j*step*.19, 6.95, pair, 2.35, LAMP if shine(k*2+j+9, 7) else PANE, False)
        if m.detail and fine:
            w.box(s, 6.95, .16, .2, 1.95, TRIM, .12)
            w.box(s, 6.02, step*.66, .1, .72, TRIM, .06)
    if m.detail:
        for i in range(n+1):
            s = min(max(i*step, .24), w.length-.24)
            w.box(s, .35, .46, .2, 9.7, TRIM, .08)
            if fine:
                w.box(s, 9.4, .56, .34, .6, TRIM, .1)
    for z, h, d in ((0, .35, .3), (5.05, .32, .42), (10.05, .3, .5)) if m.detail else ((5.05, .32, .42),):
        w.box(w.length/2, z, w.length, d, h, BASE if z == 0 else TRIM, d/2-.02)


def cross(m, x, y, z, h):
    r = .07 if h < 2 else .1
    m.beam((x, y, z), (x, y, z+h), r, IRON, 4)
    m.beam((x-h*.27, y, z+h*.68), (x+h*.27, y, z+h*.68), r, IRON, 4)
    if m.detail:
        ring = [(x+h*.15*cos(tau*i/10), y, z+h*.68+h*.15*sin(tau*i/10)) for i in range(10)]
        m.rail(ring, r*.7, IRON, 4, True)


def pediment(m, x, y, z, width, rise, depth):
    """Segmental crown with a blank tympanum. Its face looks down the Y axis."""
    n = 14 if m.detail else 8
    R = (width*width/4+rise*rise)/(2*rise)
    def curve(half, up, base):
        r = (half*half+up*up)/(2*up)
        return [(x-half+2*half*i/n, base+(max(0, r*r-(2*half*i/n-half)**2))**.5-(r-up)) for i in range(n+1)]
    crown = curve(width/2, rise, z)
    inner = curve(width/2-.5, rise-.42, z)
    f, b = y, y+depth
    for (a, c), (d, e) in zip(crown, crown[1:]):
        m.quad((a, f, c), (a, f, z), (d, f, z), (d, f, e), TRIM)
        m.quad((d, b, e), (d, b, z), (a, b, z), (a, b, c), WHITE)
        m.quad((a, f, c), (d, f, e), (d, b, e), (a, b, c), TRIM)
    if m.detail:
        # Proud rolled moulding round the curve, recessed-looking plain field.
        m.rail([(a, f-.08, c-.14) for a, c in crown], .17, TRIM, 5)
        m.rail([(a, f-.05, c) for a, c in inner], .09, BASE, 4)


def porch(m):
    m.box(0, 1.55, 0, 9, 6.5, 11.1, WHITE, bottom=False)
    faces = [((-4.5, -1.7), (4.5, -1.7), 3.7), ((4.5, -1.7), (4.5, 4.8), 3.3), ((-4.5, 4.8), (-4.5, -1.7), 3.3)]
    for i, (a, b, width) in enumerate(faces):
        w = m.wall(a, b)
        c = w.length/2
        opening(m, w, c, 0, width, 4.7, LAMP if i == 0 else SHADE)
        opening(m, w, c, 6.45, width, 3.6, PANE)
        for z, h, d in ((5.05, .36, .5), (10.55, .55, .7)):
            w.box(c, z, w.length+d*.9, d, h, TRIM, d/2-.02)
        if m.detail:
            for e in (.45, 1.2, w.length-1.2, w.length-.45):
                w.box(e, 0, .56, .3, .75, BASE, .13)
                w.box(e, .75, .46, .22, 4.2, TRIM, .1)
                w.box(e, 5.45, .56, .3, .8, TRIM, .13)
                w.box(e, 6.25, .46, .22, 3.4, TRIM, .1)
                w.box(e, 9.65, .62, .4, .75, TRIM, .16)
            for j in range(-4, 5):
                w.box(c+j*width/9, 6.05, .09, .09, .62, TRIM, .16)
            w.box(c, 6.64, width, .16, .12, TRIM, .16)
            for j in (-1, 1):
                w.box(c+j*width*.24, 6.8, .06, .06, 2.7, metal("7d9a92"), .08)
    pediment(m, 0, -1.95, 11.1, 9.3, 2.75, .9)
    cross(m, 0, -1.5, 13.8, 1.75)
    # Low tiled roof running back from the crown to the main slope.
    slope(m, (-4.7, -1.05, 11.1), (0, -1.05, 12.9), (0, 9, 12.9), (-4.7, 6, 11.1))
    slope(m, (4.7, -1.05, 11.1), (4.7, 6, 11.1), (0, 9, 12.9), (0, -1.05, 12.9))
    # Pedestal and a plain abstract grouping where the 1913 bronze stands.
    m.box(0, -1.95, 5.3, 1.3, .9, 1.55, TRIM)
    m.column(0, -1.95, 6.85, .42, 1.65, BRONZE, 6, .2)
    if m.detail:
        m.ellipsoid(0, -1.95, 8.65, .17, .17, .2, BRONZE, 6, 4)
        for x in (-.44, .44):
            m.column(x, -2, 6.85, .2, 1, BRONZE, 5, .11)


def wing(m, side):
    """Tiled roof that follows the sweep of one wing."""
    e, top = EAVE+.02, 14.3
    inner = [(14, 5), *SWEEP]
    outer = [(34, 5), (36.6, 2.4), (38.3, -1), (39.6, -4.5), (40.6, -7.8), (41.1, -11), (41.4, -14), (41.5, -17), (41.5, -20.5)]
    mid = [((a+c)/2, (b+d)/2) for (a, b), (c, d) in zip(inner, outer)]
    mid[-1] = (34.25, -15.2)
    def push(p, c, d=.7):
        k = 1+d/hypot(p[0]-c[0], p[1]-c[1])
        return c[0]+(p[0]-c[0])*k, c[1]+(p[1]-c[1])*k
    inner = [push(p, c) for p, c in zip(inner, mid)]
    outer = [push(p, c) for p, c in zip(outer, mid)]
    inner[-1], outer[-1] = (26.4, -21.1), (42.2, -21.1)
    def at(p, z):
        return side*p[0], p[1], z
    if not m.detail:
        keep = [0, 1, 2, 4, 6, 8]
        inner, outer, mid = ([q[i] for i in keep] for q in (inner, outer, mid))
    for i in range(len(mid)-1):
        slope(m, at(inner[i], e), at(inner[i+1], e), at(mid[i+1], top), at(mid[i], top))
        slope(m, at(outer[i], e), at(outer[i+1], e), at(mid[i+1], top), at(mid[i], top))
        for q in (inner, outer):
            u, v = at(q[i], e), at(q[i+1], e)
            if (side > 0) == (q is outer):
                u, v = v, u
            m.quad((u[0], u[1], e-.24), (v[0], v[1], e-.24), v, u, TRIM)
            m.quad(v, (v[0], v[1], e-.24), (u[0], u[1], e-.24), u, TRIM)
    slope(m, at(inner[-1], e), at(outer[-1], e), at(mid[-1], top))
    m.box(side*34.3, -21.05, e-.24, 15.8, .14, .24, TRIM)
    north = (24, 11.5)
    slope(m, at(outer[0], e), at(mid[0], top), at(north, top))
    slope(m, at(outer[0], e), at((26, 5.6), e), at(north, top))
    slope(m, at(inner[0], e), at(mid[0], top), at(north, top))
    if m.detail:
        m.rail([at(p, top) for p in mid], .16, RIDGE, 4)
        for p in (inner[-1], outer[-1]):
            m.beam(at(p, e), at(mid[-1], top), .13, RIDGE, 4)
        m.beam(at(inner[1], e), at(mid[1], top), .13, RIDGE, 4)


def frontispiece(m, side):
    """Pedimented centrepiece on the street end of a wing."""
    x = side*34.25
    m.box(x, -20.75, 0, 7.4, 1.1, 10.9, WHITE, bottom=False)
    w = m.wall((x-3.7, -21.3), (x+3.7, -21.3))
    opening(m, w, 3.7, .35, 2.3, 4.1, SHADE)
    opening(m, w, 3.7, 6.5, 2.1, 3.2, LAMP if side > 0 else PANE)
    for z, h, d in ((5.05, .34, .45), (10.4, .5, .55)):
        w.box(3.7, z, 7.4+d, d, h, TRIM, d/2-.02)
    if m.detail:
        for e in (.4, 1.45, 5.95, 7):
            w.box(e, 0, .62, .4, .8, BASE, .16)
            w.box(e, .8, .46, .28, 4.1, TRIM, .12)
            w.box(e, 5.5, .46, .28, 4, TRIM, .12)
            w.box(e, 9.5, .62, .4, .7, TRIM, .16)
        w.box(3.7, 5.6, 2.4, .2, .75, TRIM, .12)
    pediment(m, x, -21.45, 10.9, 6.8, 2.2, .8)
    for j in (-1, 1):
        w2 = m.wall((x+j*5.35-1.4, -20.5), (x+j*5.35+1.4, -20.5))
        opening(m, w2, 1.4, .8, 1.15, 3, SHADE)
        opening(m, w2, 1.4, 6.9, 1.1, 2.4, PANE)


def dormer(m, x, y, z, face=-1):
    """Small tiled gable set in the main slope."""
    f, b = y, y-face*3.4
    lo, hi = min(f, b), max(f, b)
    m.box(x, (lo+hi)/2, z, 1.9, hi-lo, 1.35, WHITE, top=False, bottom=False)
    a, c, t = (x-.95, f, z+1.35), (x+.95, f, z+1.35), (x, f, z+2.05)
    m.tri(*((a, c, t) if face < 0 else (c, a, t)), WHITE)
    g = f+face*.45
    for j in (-1, 1):
        slope(m, (x+j*1.45, g, z+1.12), (x, g, z+2.2), (x, b, z+2.2), (x+j*1.45, b, z+1.12))
    if m.detail:
        q = f+face*.04
        for j in (-1, 1):
            s = [(x+j*.42-.34, q, z+.3), (x+j*.42+.34, q, z+.3), (x+j*.42+.34, q, z+1.25), (x+j*.42-.34, q, z+1.25)]
            m.quad(*(s if face < 0 else s[::-1]), SHADE)


def cupola(m):
    x, y, n = 0, 12.6, 20
    m.column(x, y, 11.5, 4.3, 4.6, DRUM, n, cap=False)
    m.column(x, y, 16.1, 4.55, .35, TRIM, n)
    ring = circle(x, y, 4.05, n)
    m.prism(ring, 16.45, 19.6, DRUM, cap=False)
    for i, (a, b) in enumerate(edges(ring)):
        w = m.wall(a, b)
        if i % 2 == 0:
            opening(m, w, w.length/2, 16.75, .98, 2.35, LAMP if i in (4, 14) else SHADE, False, .03)
            if m.detail:
                w.box(w.length/2, 16.75, .98, .12, .55, TRIM, .07)
        elif m.detail:
            w.box(w.length/2, 16.45, .5, .16, 2.75, TRIM, .06)
            w.box(w.length/2, 18.9, .66, .26, .4, TRIM, .08)
    m.lathe(x, y, [(4.05, 19.45), (4.5, 19.7), (4.5, 20.05), (4.2, 20.1)], TRIM, n)
    m.dome(x, y, 20.05, 4.2, 3.75, SLATE, 20 if m.detail else 14, 6 if m.detail else 4)
    m.column(x, y, 23.75, .3, .35, IRON, 6)
    cross(m, x, y, 24, 2.5)
    if m.detail:
        for a in (-pi/2, pi/2):
            m.box(x+4.3*cos(a), y+4.3*sin(a), 14.6, 1.2, .12, .8, SHADE)


def classroom(m):
    """Three-storey classroom range on the Waterloo Street side."""
    top = 12.6
    m.prism(CLASSROOM, 0, top, WHITE, cap=False)
    for f, (a, b) in enumerate(edges(CLASSROOM)):
        w = m.wall(a, b)
        n = 11 if w.length > 20 else 4
        step = w.length/n
        for i in range(n):
            for k, z in enumerate((.4, 4.7, 8.8)):
                lit = shine(f*61+i*3+k+200, 6)
                opening(m, w, (i+.5)*step, z, 2.05, 3.25 if k else 3.5, LAMP if lit else (PANE if k else SHADE), k == 0)
                if k and m.detail:
                    w.box((i+.5)*step, z, 2.1, .14, .75, TRIM, .1)
        for z in (4.2, 8.3):
            w.box(w.length/2, z, w.length+.3, .32, .28, TRIM, .13)
        if m.detail:
            for i in range(0, n+1, 1 if n < 5 else 2):
                w.box(min(max(i*step, .25), w.length-.25), 0, .45, .26, top-.4, TRIM, .1)
    hip(m, -46.6, 17.4, -30.4, 58.2, top, 16.6, 7.6, False)


def chapel(m):
    """Hall below, chapel above, on the axis behind the dome."""
    m.prism(CHAPEL, 0, 10.4, WHITE)
    for f, (a, b) in enumerate(edges(CHAPEL)):
        if f == 0:
            continue
        w = m.wall(a, b)
        n = 7 if w.length > 20 else 3
        step = w.length/n
        for i in range(n):
            s = (i+.5)*step
            opening(m, w, s, .2, 2.5, 4.2, LAMP if shine(f*13+i+300, 5) else PANE)
            for j in (-1, 1):
                opening(m, w, s+j*.72, 6.5, .95, 2.5, LAMP if shine(f*31+i*2+j+400, 6) else SHADE, False)
            if m.detail:
                w.box(s, 10.75, step-.5, .12, .5, BASE, -.15)
                w.box(s+step/2-.1, 0, .4, .22, 10.2, TRIM, .08)
        w.box(w.length/2, 5.2, w.length+.3, .34, .3, TRIM, .14)
        w.box(w.length/2, 10.2, w.length+.5, .5, .4, TRIM, .2)
        w.box(w.length/2, 11.2, w.length, .34, .2, TRIM, -.15)
    hip(m, -4.9, 29, 4.3, 56.3, 10.7, 13.1, 4, False)


def forecourt(m):
    arc = [(14+11.6*sin(pi/2*i/7), -20.5+12.6*cos(pi/2*i/7)) for i in range(8)]
    yard = [(12.8, 3.6), *arc, (25.6, -22.8)]
    m.prism([*yard, *mirror(yard)], .02, .07, setts("a5a19a"))
    lawn = [(9.8*cos(pi+pi*i/14), -22.1-8.2*sin(pi+pi*i/14)) for i in range(15)][::-1]
    m.prism(lawn, .05, .14, TRIM, cap=turf("6c9a4b"))
    # Blank panel on the lawn. No lettering.
    m.box(5.6, -20.6, .14, 6, .28, 1.45, metal("a9a79f"))
    m.beam((-12.2, -17.6, 0), (-12.2, -17.6, 9.6), .06, IRON, 5)
    for z, paint in ((8.5, "d33a3a"), (7.8, "f4f2ec")):
        for q in (((-12.1, -17.6), (-10.1, -17.6)), ((-10.1, -17.6), (-12.1, -17.6))):
            (a, b), (c, d) = q
            m.quad((a, b, z), (c, d, z), (c, d, z+.7), (a, b, z+.7), paint)


def build(m):
    m.prism(MAIN, 0, EAVE, WHITE, cap=False)
    porch(m)
    # Main front, both sides of the porch.
    arcade(m, (-14, 4.8), (-4.5, 4.8), 3, 2)
    arcade(m, (4.5, 4.8), (14, 4.8), 3, 5)
    # Short returns, then the sweeping quadrants.
    arcade(m, (14, 4.8), (14, -6.5), 3, 9)
    arcade(m, (-14, -6.5), (-14, 4.8), 3, 13)
    for i, (a, b) in enumerate(zip(SWEEP, SWEEP[1:])):
        arcade(m, a, b, 1, 17+i)
        arcade(m, (-b[0], b[1]), (-a[0], a[1]), 1, 29+i)
    for i, (a, b) in enumerate(zip(OUTER, OUTER[1:])):
        arcade(m, a, b, 2, 41+2*i, False)
        arcade(m, (-b[0], b[1]), (-a[0], a[1]), 2, 57+2*i, False)
    arcade(m, (26.5, 5), (26.5, 30.5), 8, 71, False)
    arcade(m, (-26.5, 30.5), (-26.5, 5), 8, 82, False)
    arcade(m, (26.5, 30.5), (5.2, 30.5), 7, 93, False)
    arcade(m, (-5.8, 30.5), (-26.5, 30.5), 7, 104, False)
    hip(m, -27.2, 4.1, 27.2, 19, EAVE+.02, 14.6, 5)
    hip(m, -27.2, 17.8, 27.2, 31.2, EAVE+.02, 14.1, 5)
    for side in (-1, 1):
        wing(m, side)
        frontispiece(m, side)
        dormer(m, side*7.4, 6.1, 11.45)
        dormer(m, side*13, 29.2, 11.45, 1)
    cupola(m)
    classroom(m)
    chapel(m)
    forecourt(m)
