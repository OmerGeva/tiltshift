"""Kirkpatrick Chapel, a brownstone Gothic chapel. The porch end looks south
(-y), a crossing gable stands behind the nave and two-storey wings close the rear.
Ridges, eaves and plan extents come from USGS lidar returns; see source.json."""
from math import cos, sin, pi, sqrt
from random import Random
from art import ashlar, shingle, standing_seam, brick, glass, metal, warm

PLACE = dict(name="Kirkpatrick Chapel", group="civic", at=[-74.4458481, 40.4989270], angle=21.94,
             view=[0, -1, 6.5, 19.75, 60, -52], detail=75, replace=[])

STONE = ashlar("a08172")
TRIM = "b09080"
WEATHERED = "7d6358"
TONES = ("5d504e", "5d504e", "6f5b54", "846a5e", "bb9681")
SLATE = shingle("89918e")
HUNG = shingle("77837f")
RIDGE = "505a59"
GREEN = "3f5f58"
DOOR = "35594f"
IRON = metal("3c4446")
PANE = glass("3d5054")
AMBER = glass("8a6a48")
GLOW = warm("5c6a5c")
DATUM = -.29                     # survey datum 20.6 m against 20.89 m ground at the origin
BASE = -1.6                      # stone runs below the sloping lawn

NAVE, AISLE, CROSS = 4.0, 7.65, 7.95      # half widths
FRONT, REAR = -17.8, 17.5                # outside faces
C0, C1 = 1.4, 9.7                        # crossing gable, south and north faces
MID = (C0+C1)/2
RIDGE_Z, SLOPE = 15.5, 1.13


def fan(m, points, tint):
    """Fill a star-shaped outline around its mean point."""
    n = len(points)
    c = tuple(sum(p[i] for p in points)/n for i in range(3))
    for i in range(n):
        m.tri(c, points[i], points[(i+1) % n], tint)


def slab(w, outline, back, front, tint, edge=None):
    """Extrude an (s, z) outline between two depths of a wall."""
    fan(w.model, [w.pt(s, z, front) for s, z in outline], tint)
    fan(w.model, [w.pt(s, z, back) for s, z in outline[::-1]], tint)
    for (s, z), (t, y) in zip(outline, outline[1:]+outline[:1]):
        w.model.quad(w.pt(s, z, back), w.pt(t, y, back),
                     w.pt(t, y, front), w.pt(s, z, front), edge or tint)


def pointed(s, z, width, h, n):
    """A two-centred arch, listed counterclockwise from the left sill."""
    rise, r = width*sqrt(3)/2, width
    spring = z+h-rise
    right = [(s-width/2+r*cos(pi/3*i/n), spring+r*sin(pi/3*i/n)) for i in range(n+1)]
    left = [(2*s-a, b) for a, b in right[-2::-1]]
    return [(s-width/2, z), (s+width/2, z)]+right+left


def lancet(w, s, z, width, h, pane=PANE, frame=.2, bar=True):
    d = w.model.detail
    n = 4 if d else 2
    fan(w.model, [w.pt(a, b, .07) for a, b in
                  pointed(s, z-frame*.6, width+2*frame, h+frame*1.7, n)], TRIM)
    fan(w.model, [w.pt(a, b, .11) for a, b in pointed(s, z, width, h, n)], pane)
    if d:
        w.box(s, z-.2, width+.4, .22, .16, TRIM, .1)
        if bar:
            w.panel(s, z+h*.42, width, .09, GREEN, .14)


def pair(w, s, z, width, h, gap, pane=PANE):
    for k in (-1, 1):
        lancet(w, s+k*gap/2, z, width, h, pane)


def buttress(w, s, width=.72, top=5.7, deep=.85):
    m = w.model
    outline = [(0, BASE), (deep+.12, BASE), (deep+.12, 1.35), (deep, 1.65), (deep, top*.6),
               (deep*.6, top*.6+.55), (deep*.6, top-.75), (0, top)]
    a, b = s-width/2, s+width/2
    for i, ((o, z), (q, y)) in enumerate(zip(outline[1:], outline[2:])):
        m.quad(w.pt(a, z, o), w.pt(b, z, o), w.pt(b, y, q), w.pt(a, y, q),
               TRIM if i in (1, 3, 5) else STONE)
    for t, turn in ((a, 1), (b, -1)):
        fan(m, [w.pt(t, z, o) for o, z in outline[::-turn]], STONE)


def blocks(w, seed, count, low, roof):
    """Scattered dark and pale stones give the walls their mottled look."""
    if not w.model.detail:
        return
    rng, used = Random(seed), set()
    for _ in range(count):
        col, row = rng.randrange(int(w.length/.8)), rng.randrange(int(low/.45), 34)
        s, z = .5+col*.8, row*.45
        if (col, row) in used or z+.45 > roof(s-.35) or z+.45 > roof(s+.35) or s+.4 > w.length:
            continue
        used.add((col, row))
        w.panel(s, z, .7, .38, rng.choice(TONES), .03)


def coping(w, a, b, back=-.55, front=.12, thick=.24):
    (s, z), (t, y) = a, b
    slab(w, [(s, z), (t, y), (t, y+thick), (s, z+thick)], back, front, TRIM)


def finial(m, x, y, z, h):
    """A blunt stone fleuron: stem, four buds and a tip."""
    m.column(x, y, z, h*.11, h*.45, WEATHERED, 6, h*.07)
    m.box(x, y, z+h*.42, h*.55, h*.17, h*.17, WEATHERED)
    m.box(x, y, z+h*.42, h*.17, h*.55, h*.17, WEATHERED)
    m.column(x, y, z+h*.59, h*.12, h*.41, WEATHERED, 6, h*.03)


def pitched(m, axis, lo, hi, centre, half, peak, slope, under=.16):
    """Two slate planes with a visible edge at each eave."""
    def at(along, across, z):
        return (centre+across, along, z) if axis == "y" else (along, centre+across, z)
    drop = peak-half*slope
    for k in (-1, 1):
        ring = [at(lo, k*half, drop), at(hi, k*half, drop), at(hi, 0, peak), at(lo, 0, peak)]
        edge = [at(hi, k*half, drop), at(lo, k*half, drop),
                at(lo, k*half, drop-under), at(hi, k*half, drop-under)]
        if (k > 0) != (axis == "y"):
            ring, edge = ring[::-1], edge[::-1]
        m.quad(*ring, SLATE)
        m.quad(*edge, GREEN)
    if m.detail:
        m.beam(at(lo, 0, peak+.02), at(hi, 0, peak+.02), .11, RIDGE, 5)


def leanto(m, k, y0, y1, inner, zi, outer, zo):
    ring = [(k*inner, y0, zi), (k*outer, y0, zo), (k*outer, y1, zo), (k*inner, y1, zi)]
    lip = [(k*outer, y0, zo-.24), (k*outer, y1, zo-.24), (k*outer, y1, zo), (k*outer, y0, zo)]
    soffit = [(k*outer, y0, zo-.24), (k*(AISLE-.05), y0, zo-.24),
              (k*(AISLE-.05), y1, zo-.24), (k*outer, y1, zo-.24)]
    for quad, tint in ((ring, SLATE), (lip, IRON), (soffit, WEATHERED)):
        m.quad(*(quad if k > 0 else quad[::-1]), tint)


def side(m, k, y0, y1, x):
    """Outward wall on the east (k=1) or west, with s measured from the south."""
    w = m.wall((x, y0), (x, y1)) if k > 0 else m.wall((-x, y1), (-x, y0))
    return w, (lambda y: y-y0) if k > 0 else (lambda y: y1-y)


def plinth(w, a, b):
    w.box((a+b)/2, 1.35, b-a, .3, .24, TRIM, .02)


def nave(m):
    pitched(m, "y", FRONT+.4, REAR-.4, 0, 4.18, RIDGE_Z, SLOPE)
    bay = (C0-FRONT-.5)/4
    for k in (-1, 1):
        # Slate-hung clerestory with four groups of small timber lights.
        w, at = side(m, k, FRONT+.5, C0+.5, NAVE)
        m.quad(w.pt(0, 8.4), w.pt(w.length, 8.4), w.pt(w.length, 10.9), w.pt(0, 10.9), HUNG)
        if m.detail:
            w.box(w.length/2, 10.62, w.length, .1, .2, GREEN, .05)
            w.box(w.length/2, 8.86, w.length, .1, .13, GREEN, .05)
        for i in range(4):
            s = at(FRONT+.55+bay*(i+.5))
            w.panel(s, 8.97, 2.66, 1.66, GREEN, .05)
            on = (k, i) in ((-1, 1), (1, 2))
            for j in range(4):
                fan(m, [w.pt(a, z, .09) for a, z in pointed(s+(j-1.5)*.64, 9.07, .44, 1.42,
                                                           3 if m.detail else 1)],
                    GLOW if on and j in (1, 2) else AMBER)
        # Aisle, four pairs of lancets between weathered buttresses.
        leanto(m, k, FRONT+.4, C0+.02, 3.95, 8.88, 7.95, 6.76)
        w, at = side(m, k, FRONT+.5, C0, AISLE)
        m.quad(w.pt(0, BASE), w.pt(w.length, BASE), w.pt(w.length, 6.7), w.pt(0, 6.7), STONE)
        blocks(w, 11+k, 210, .3, lambda s: 6.4)
        plinth(w, 0, w.length)
        for i in range(4):
            y = FRONT+.55+bay*(i+.5)
            pair(w, at(y), 2.45, .82, 3.05, 1.28, GLOW if (k, i) in ((-1, 2), (1, 0)) else PANE)
            if i:
                buttress(w, at(y-bay/2))
        buttress(w, at(FRONT+.95), .82, 5.9)
        if m.detail:
            for i in range(26):
                w.box(w.length*(i+.5)/26, 6.24, .2, .22, .25, TRIM, .1)
            x = k*(AISLE+.12)
            m.beam((x, C0-.2, .3), (x, C0-.2, 6.6), .07, IRON, 5)


def front(m):
    w = m.wall((-7.95, FRONT), (7.95, FRONT))
    c = w.length/2
    half = [(7.95, BASE), (7.95, 7.05), (4.3, 9.1), (4.3, 11.25), (0, 16.0)]
    slab(w, [(c-x, z) for x, z in half[:1]]+[(c+x, z) for x, z in half]
         + [(c-x, z) for x, z in half[-2:0:-1]], -.5, 0, STONE)

    def roof(s):
        x = abs(s-c)
        return 15.6-x*1.105 if x < 4.2 else 9-(x-4.3)*.56
    blocks(w, 5, 430, .3, roof)
    for k in (-1, 1):
        a, b = (c+k*4.45, 11.0), (c, 16.0)
        coping(w, *((a, b) if k < 0 else (b, a)))
        a, b = (c+k*8.05, 6.99), (c+k*4.3, 9.1)
        coping(w, *((a, b) if k < 0 else (b, a)))
        w.box(c+k*4.33, 10.55, .5, .8, .78, TRIM, -.2)
        w.box(c+k*7.85, 6.6, .5, .8, .72, TRIM, -.2)
        buttress(w, c+k*4.55, .7, 9.0, .62)
        buttress(w, c+k*7.45, .8, 5.9)
        lancet(w, c+k*6.0, 2.35, 1.05, 3.3)
        plinth(w, c+min(k*4, k*7.95), c+max(k*4, k*7.95))
    # The great front window: plain leaded glass with a few tinted panes.
    lancet(w, c, 6.35, 2.7, 6.3, GLOW, .38, False)
    if m.detail:
        for x in (-.68, 0, .68):
            w.panel(c+x, 6.35, .07, 5.0 if x else 5.7, GREEN, .15)
        for z in (7.5, 8.7, 9.9):
            w.panel(c, z, 2.7, .07, GREEN, .16)
        fan(m, [w.pt(c+.42*cos(pi*i/6), 11.05+.42*sin(pi*i/6), .19) for i in range(12)],
            glass("5b91a3"))
        for x, z, tint in ((-.35, 9.3, "8d4540"), (.38, 8.2, "576f8d"),
                           (-1, 7.9, "576f8d"), (.95, 9.25, "4c7462"), (.35, 6.8, "8d4540")):
            w.panel(c+x, z, .4, .5, glass(tint), .13)
    lancet(w, c, 13.35, .42, .85, glass("26292b"), .12, False)
    finial(m, 0, FRONT+.2, 16.1, 1.6)


def arcade(m, a, b, holes, top, thick=.5):
    """A real wall with pointed openings: both faces and the reveals."""
    w = m.wall(a, b)
    n = 6 if m.detail else 3
    cuts = [0]
    for s, z, width, h in holes:
        arch = pointed(s, z, width, h, n)[2:]
        cuts += [s-width/2, s+width/2]
        for out, flip in ((0, False), (-thick, True)):
            tint = STONE
            for (p, q), (r, t) in zip(arch, arch[1:]):
                face = [w.pt(r, t, out), w.pt(p, q, out), w.pt(p, top, out), w.pt(r, top, out)]
                m.quad(*(face[::-1] if flip else face), tint)
            low = [w.pt(s-width/2, BASE, out), w.pt(s+width/2, BASE, out),
                   w.pt(s+width/2, z, out), w.pt(s-width/2, z, out)]
            m.quad(*(low[::-1] if flip else low), tint)
        loop = pointed(s, z, width, h, n)
        for (p, q), (r, t) in zip(loop, loop[1:]+loop[:1]):
            m.quad(w.pt(p, q, 0), w.pt(r, t, 0), w.pt(r, t, -thick), w.pt(p, q, -thick), TRIM)
        if m.detail:
            wide = pointed(s, z-.1, width+.4, h+.34, n)[2:]
            for (p, q), (r, t), (e, f), (g, i) in zip(arch, arch[1:], wide, wide[1:]):
                m.quad(w.pt(p, q, .05), w.pt(e, f, .05), w.pt(g, i, .05), w.pt(r, t, .05), TRIM)
    cuts.append(w.length)
    for p, q in zip(cuts[::2], cuts[1::2]):
        face = [w.pt(p, BASE), w.pt(q, BASE), w.pt(q, top), w.pt(p, top)]
        m.quad(*face, STONE)
        m.quad(*[w.pt(s, z, -thick) for s, z in ((q, BASE), (p, BASE), (p, top), (q, top))], STONE)
    return w


def porch(m):
    x, y, top, floor = 3.95, -20.25, 5.45, .85
    c = x
    face = arcade(m, (-x, y), (x, y), [(c-2.72, 1.55, 1.25, 2.95), (c, floor, 1.95, 3.65),
                                      (c+2.72, 1.55, 1.25, 2.95)], top)
    sides = [arcade(m, (x, y), (x, FRONT), [(1.32, floor, 1.3, 3.5)], top),
             arcade(m, (-x, FRONT), (-x, y), [(-FRONT+y+2*2.45-1.32, floor, 1.3, 3.5)], top)]
    m.box(0, (y+FRONT)/2, floor-.3, 2*x-.9, FRONT-y-.4, .3, TRIM)
    # Deck and ceiling sit between the balustrades.
    m.box(0, (y+FRONT)/2, top-.1, 2*x, FRONT-y, .2, TRIM, top=standing_seam("99a09b"))
    inner = m.wall((-x, FRONT), (x, FRONT))
    lancet(inner, c, floor, 1.8, 3.4, DOOR, .22, False)
    if m.detail:
        inner.panel(c, floor, .07, 3.0, "233d37", .15)
        for k in (-1, 1):
            inner.panel(c+k*.45, floor+.3, .5, 1.1, "2c4b43", .14)
    m.light(0, FRONT-1.2, 4.3, 4.5, "ffc083")
    # Pierced parapet, reduced to rails and little posts.
    for w in [face]+sides:
        w.box(w.length/2, top, w.length, .34, .17, TRIM, -.12)
        w.box(w.length/2, top+.56, w.length, .34, .15, TRIM, -.12)
        if m.detail:
            n = round(w.length/.42)
            for i in range(n+1):
                w.box(w.length*i/n, top+.17, .15, .2, .39, TRIM, -.12)
        else:
            w.panel(w.length/2, top+.17, w.length, .39, WEATHERED, -.1)
    for s in (0, c-1.62, c+1.62, 2*c):
        corner = s in (0, 2*c)
        buttress(face, min(max(s, .3), 2*c-.3), .62 if corner else .46, 5.2 if corner else 4.7, .5)
        px, py = face.xy(s, -.14)
        m.box(px, py, 4.7, .55, .55, 1.5, STONE, top=TRIM)
        finial(m, px, py, 6.2, .85)
    for k, w in zip((0, 1), sides):
        s = .3 if k == 0 else w.length-.3
        buttress(w, s, .6, 5.2, .45)
    # Blank panels stand where the dedication stones are.
    for k in (-1, 1):
        face.panel(c+k*.98, top-.02, .9, .6, TRIM, .09)
    # Steep gable over the middle arch.
    for k in (-1, 1):
        a, b = (c+k*1.42, 3.05), (c, 6.3)
        slab(face, [(a[0]-.13, a[1]), (a[0]+.13, a[1]), (b[0]+.13, b[1]), (b[0]-.13, b[1])],
             0, .28, TRIM)
    m.tri(face.pt(c-.55, 4.75, .12), face.pt(c+.55, 4.75, .12), face.pt(c, 6.05, .12), TRIM)
    finial(m, *face.xy(c, .12), 6.25, .8)
    for i in range(3):
        m.box(0, y-.95+.32*i, BASE, 2.5, .33 if i < 2 else .4, .22+.21*i-BASE, TRIM, bottom=False)
        for k in (-1, 1):
            m.box(k*(x+.95-.32*i), y+1.32, BASE, .33, 1.45, .22+.21*i-BASE, TRIM, bottom=False)
    if m.detail:
        for k in (-1, 1):
            for yy in (y+.52, y+2.12):
                m.beam((k*(x+1.15), yy, 1.05), (k*(x+.1), yy, 1.75), .035, IRON, 4)
                m.beam((k*(x+1.15), yy, 0), (k*(x+1.15), yy, 1.05), .035, IRON, 4)


def crossing(m):
    half = (C1-C0)/2
    pitched(m, "x", -CROSS+.4, CROSS-.4, MID, half+.12, RIDGE_Z-.02, 1.1)
    # Return walls above the lower roofs.
    for a, b in (((-CROSS+.4, C0), (CROSS-.4, C0)), ((CROSS-.4, C1), (-CROSS+.4, C1))):
        w = m.wall(a, b)
        for lo, hi in ((0, CROSS-.4-3.9), (w.length-CROSS+.4+3.9, w.length)):
            m.quad(w.pt(lo, BASE), w.pt(hi, BASE), w.pt(hi, 10.84), w.pt(lo, 10.84), STONE)
    for k in (-1, 1):
        w, at = side(m, k, C0, C1, CROSS)
        c = w.length/2
        slab(w, [(0, BASE), (2*c, BASE), (2*c, 11.0), (c, 15.75), (0, 11.0)], -.45, 0, STONE)
        blocks(w, 31+k, 300, .3, lambda s: 15.2-abs(s-c)*1.14)
        coping(w, (-.15, 10.83), (c, 15.75), -.5)
        coping(w, (c, 15.75), (2*c+.15, 10.83), -.5)
        for s in (.12, 2*c-.12):
            w.box(s, 10.4, .5, .75, .75, TRIM, -.18)
        south, north = at(MID-1.85), at(MID+1.85)
        plinth(w, 0, north-1.12)
        plinth(w, north+1.12, 2*c)
        pair(w, south, 2.3, .72, 2.7, 1.12)
        lancet(w, north, 1.0, 1.65, 3.75, DOOR, .3, False)
        lancet(w, north, 3.3, 1.5, 1.38, GLOW if k < 0 else PANE, .02, False)
        for s, on in ((south, k > 0), (north, False)):
            pair(w, s, 6.1, .56, 1.75, .98, GLOW if on else PANE)
            pair(w, s, 9.35, .56, 1.7, .98)
        lancet(w, c, 13.1, .32, .8, glass("26292b"), .1, False)
        # Small brick stack immediately behind the gable cross.
        m.box(k*(CROSS-.95), MID, 14.9, .75, .7, 1.45, brick("a35d49"), top=WEATHERED)
        finial(m, k*(CROSS-.12), MID, 15.9, 1.2)
        y = MID+1.85
        for i in range(4):
            m.box(k*(CROSS+1.35-.36*i), y, BASE, .37, 2.1, .3+.22*i-BASE, TRIM, bottom=False)
        if m.detail:
            w.panel(north, 1.0, .06, 2.3, "233d37", .15)
            for yy in (y-1, y+1):
                m.beam((k*(CROSS+1.5), yy, 1.15), (k*(CROSS+.1), yy, 1.95), .035, IRON, 4)
                m.beam((k*(CROSS+1.5), yy, 0), (k*(CROSS+1.5), yy, 1.15), .035, IRON, 4)


def rear(m):
    for k in (-1, 1):
        w, at = side(m, k, C1-.3, REAR-.5, NAVE)
        m.quad(w.pt(0, 9.2), w.pt(w.length, 9.2), w.pt(w.length, 10.9), w.pt(0, 10.9), HUNG)
        leanto(m, k, C1-.02, REAR+.12, 3.95, 9.72, 7.95, 8.5)
        w, at = side(m, k, C1, REAR, AISLE)
        m.quad(w.pt(0, BASE), w.pt(w.length, BASE), w.pt(w.length, 8.4), w.pt(0, 8.4), STONE)
        blocks(w, 51+k, 130, .3, lambda s: 7.9)
        plinth(w, 0, w.length)
        for i, y in enumerate((C1+1.95, C1+5.4)):
            pair(w, at(y), 2.3, .72, 2.55, 1.1, GLOW if (k, i) == (1, 1) else PANE)
            pair(w, at(y), 6.0, .56, 1.65, 1.0)
        buttress(w, at(REAR-.45), .72, 4.9)
        if m.detail:
            for i in range(11):
                w.box(w.length*(i+.5)/11, 7.98, .2, .22, .25, TRIM, .1)
    # North end: the wings recede slightly behind the nave gable.
    w = m.wall((AISLE, REAR), (-AISLE, REAR))
    c = w.length/2
    for lo, hi, a, b in ((0, c-4.2, 8.57, 9.62), (c+4.2, 2*c, 9.62, 8.57)):
        m.quad(w.pt(lo, BASE), w.pt(hi, BASE), w.pt(hi, b), w.pt(lo, a), STONE)
    blocks(w, 71, 90, .3, lambda s: 7.9)
    for k in (-1, 1):
        lancet(w, c+k*5.95, 2.3, .8, 2.65)
        buttress(w, c+k*(AISLE-.4), .72, 4.9)
    end = m.wall((4.3, REAR+.2), (-4.3, REAR+.2))
    c = 4.3
    slab(end, [(0, BASE), (2*c, BASE), (2*c, 11.25), (c, 16.0), (0, 11.25)], -.7, 0, STONE)
    blocks(end, 81, 230, .3, lambda s: 15.5-abs(s-c)*1.12)
    coping(end, (-.15, 11.05), (c, 16.0), -.7)
    coping(end, (c, 16.0), (2*c+.15, 11.05), -.7)
    for s in (.05, 2*c-.05):
        end.box(s, 10.6, .5, .9, .75, TRIM, -.25)
    plinth(end, 0, c-1.1)
    plinth(end, c+1.1, 2*c)
    lancet(end, c, 6.5, 2.1, 6.2, PANE, .3, False)
    if m.detail:
        for x in (-.35, .35):
            end.panel(c+x, 6.5, .08, 5.0, GREEN, .15)
        for z in (7.7, 8.9, 10.1):
            end.panel(c, z, 2.1, .07, GREEN, .16)
    lancet(end, c, 1.0, 1.6, 3.9, DOOR, .3, False)
    for i in range(4):
        m.box(0, REAR+1.55-.36*i, BASE, 2.3, .37, .3+.22*i-BASE, TRIM, bottom=False)


def build(m):
    nave(m)
    front(m)
    porch(m)
    crossing(m)
    rear(m)
    # Heights above were measured from the survey datum; seat them on the map.
    m.faces = [tuple((x, y, z+DATUM) for x, y, z in f[:3])+f[3:] for f in m.faces]
    m.lights = [(x, y, z+DATUM, *rest) for x, y, z, *rest in m.lights]
