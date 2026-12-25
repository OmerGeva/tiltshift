"""Union Station, 401 South Jackson Street, Seattle.

The Jackson Street front faces negative Y, 4th Avenue is on positive X.
Heights are metres above the 13.5 m NAVD88 forecourt.
"""
from math import cos, pi, sin
from art import (ashlar, brick, glass, metal, pavers, rectangle, shingle,
                 standing_seam, warm, washed)

MAIN = [(-22.2, -29.2), (-13, -29.2), (-13, -31.4), (13, -31.4), (13, -29.2), (22.2, -29.2),
        (22.2, 28.5), (12, 28.5), (12, 29.3), (-12, 29.3), (-12, 28.5), (-22.2, 28.5)]
ANNEX = [-19.3, 29.3, 22.2, 41]

PLACE = dict(name="Union Station", at=[-122.32853696, 47.5986619], angle=180,
             group="attraction", view=[0, -8, 7, 18.05, 58, 146], anchor=[0, -20, 25], detail=70,
             replace=[MAIN, ANNEX])

BRICK = brick("8f5143")
SHADE = brick("6d3b32")
STONE = ashlar("d8cfba")
TRIM = ashlar("e6dfcd")
PLINTH = ashlar("c6bca8")
GREEN = metal("2e5a4c")
DARK = glass("34444a")
WOOD = metal("4a3229")
TILE = shingle("99523e")
ROOF = standing_seam("50565a")
FLAT = "85867f"
UNIT = metal("a6aaa7")

# The upper stone band sits lower than the brick coping, both with level shoulders.
COPING = [(-12.9, 20.2), (-8.3, 20.2), (0, 23.6), (8.3, 20.2), (12.9, 20.2)]


def offset(path, out, loop=False):
    """Move a right-angled path outwards. Its left side is the building."""
    n = len(path)
    points = []
    for i, (x, y) in enumerate(path):
        near = []
        for a, b in ((i-1, i), (i, i+1)):
            if loop or (a >= 0 and b < n):
                (x0, y0), (x1, y1) = path[a % n], path[b % n]
                k = abs(x1-x0)+abs(y1-y0)
                near.append(((y1-y0)/k, (x0-x1)/k))
        points.append((x+out*sum(p[0] for p in near), y+out*sum(p[1] for p in near)))
    return points


def band(m, path, z, h, out, tint, under=True):
    """A stone course around an open run of walls."""
    edge = offset(path, out)
    for a, b, c, d in zip(path, path[1:], edge, edge[1:]):
        m.quad((*c, z), (*d, z), (*d, z+h), (*c, z+h), tint)
        m.quad((*c, z+h), (*d, z+h), (*b, z+h), (*a, z+h), tint)
        if under:
            m.quad((*d, z), (*c, z), (*a, z), (*b, z), tint)
    for a, c, flip in ((path[0], edge[0], 0), (path[-1], edge[-1], 1)):
        q = [(*a, z), (*c, z), (*c, z+h), (*a, z+h)]
        m.quad(*(q[::-1] if flip else q), tint)


def slab(m, top, low, y0, y1, tint):
    """Extrude a facade profile in Y. Each line runs along positive X."""
    for (x0, a), (x1, b), (_, c), (_, d) in zip(top, top[1:], low, low[1:]):
        m.quad((x0, y0, c), (x1, y0, d), (x1, y0, b), (x0, y0, a), tint)
        m.quad((x0, y0, a), (x1, y0, b), (x1, y1, b), (x0, y1, a), tint)
        m.quad((x1, y1, d), (x0, y1, c), (x0, y1, a), (x1, y1, b), tint)
        m.quad((x0, y1, c), (x1, y1, d), (x1, y0, d), (x0, y0, c), tint)
    for i, flip in ((0, 0), (-1, 1)):
        (x, a), (_, c) = top[i], low[i]
        q = [(x, y1, c), (x, y0, c), (x, y0, a), (x, y1, a)]
        m.quad(*(q[::-1] if flip else q), tint)


def down(line, d):
    return [(x, z-d) for x, z in line]


def opening(m, w, s, z, width, h, seed, panes=2, sill=True):
    """Green timber sashes. Occupied rooms keep their light at both distances."""
    w.panel(s, z, width, h, GREEN, .07)
    cell = (width-.2)/panes
    on = seed % 7 in (1, 4) and seed % 5 != 2
    for i in range(panes):
        x = s-width/2+.1+cell*(i+.5)
        light = on and (seed+i) % 3 != 0
        tint = warm("a89772" if seed % 2 else "978c78") if light else DARK
        if m.detail:
            w.panel(x, z+.12, cell-.14, h-.24, tint, .11)
        elif i == 0 or light:
            # Dark panes merge into one sheet beneath the lit ones.
            if not light:
                w.panel(s, z+.12, width-.3, h-.24, DARK, .11)
            else:
                w.panel(x, z+.12, cell-.14, h-.24, tint, .16)
    if m.detail:
        w.panel(s, z+h*.55, width-.12, .1, GREEN, .15)
        if sill:
            w.box(s, z-.24, width+.4, .4, .24, TRIM, .12)


def rustic(m, w, a, b, z0=1.7, z1=8.8):
    """Recessed brick courses on the pavilions."""
    if m.detail:
        z = z0
        while z < z1:
            w.panel((a+b)/2, z, b-a, .085, SHADE, .045)
            z += .62


def flanks(m):
    """The two office wings along 4th Avenue and the bus tunnel plaza."""
    for side in (0, 1):
        w = m.wall((22.2, -29.2), (22.2, 28.5)) if side == 0 else m.wall((-22.2, 28.5), (-22.2, -29.2))
        L = w.length
        rustic(m, w, .1, 9.4)
        rustic(m, w, L-9.4, L-.1)
        spots = [4.9]+[9.8+(L-19.6)*(i+.5)/8 for i in range(8)]+[L-4.9]
        for i, s in enumerate(spots):
            wide = 2.5 if i in (0, 9) else 2.05
            for f, (z, h) in enumerate(((1.65, 2.95), (6.35, 2.2), (11.75, 1.95))):
                seed = i*11+f*17+side*23+i*f
                if side == 0 and i == 7 and f == 0:
                    w.panel(s, .1, 2.15, 4.5, GREEN, .19)
                    if m.detail:
                        w.panel(s, 3.45, 1.7, .85, DARK, .23)
                        w.box(s, 4.6, 2.6, .5, .3, GREEN, .2)
                    continue
                opening(m, w, s, z, wide, h, seed, sill=f < 2)


def fronts(m):
    for x, f0 in ((17.6, 3), (-17.6, 8)):
        w = m.wall((-22.2, -29.2), (22.2, -29.2))
        s = x+22.2
        rustic(m, w, s-4.5, s+4.5)
        for f, (z, h) in enumerate(((1.65, 2.95), (6.35, 2.2), (11.75, 1.95))):
            opening(m, w, s, z, 3, h, f0+f*13, sill=f < 2)
        # Above the annex roof on the south.
        w = m.wall((22.2, 28.5), (-22.2, 28.5))
        s = 22.2-x
        rustic(m, w, s-4.5, s+4.5, 6.05)
        inner = 3.3 if x > 0 else -3.3
        for f, (z, h) in enumerate(((6.35, 2.2), (11.75, 1.95))):
            opening(m, w, s-.2*inner, z, 2.6, h, f0+31+f*9, sill=f < 1)
            opening(m, w, s+inner, z, 1.1, h, f0+18+f*5, panes=1, sill=f < 1)


def entrance(m):
    w = m.wall((-13, -31.4), (13, -31.4))
    for side in (-1, 1):
        s = 13+side*11
        w.box(s, 0, 3.8, .7, 9.2, BRICK, 0)
        p = m.wall((s-13-1.9, -31.75), (s-13+1.9, -31.75))
        rustic(m, p, 0, 3.8)
        opening(m, p, 1.9, 6.35, 1.15, 2.3, 10+side*3, panes=1)
        opening(m, p, 1.9, 1.75, .8, 1.75, 5, panes=1, sill=False)
    for i, x in enumerate((-4.6, 0, 4.6)):
        s = x+13
        opening(m, w, s, 6.35, 2.75, 2.3, [15, 8, 4][i])
        w.panel(s, .05, 3.1, 4, WOOD, .16)
        for j in range(4 if m.detail else 1):
            u = s-1.08+j*.72 if m.detail else s
            wide = .5 if m.detail else 2.6
            w.panel(u, 1.1, wide, 1.7, DARK, .2)
            w.panel(u, 3.1, wide, .65, warm("a68b60"), .2)
        if m.detail:
            w.box(s, 4.05, .7, .7, .75, TRIM, .2)
    # The canopy tips up to the street. Its sign letters are left out.
    y0, y1 = -31.4, -36.5
    for a, b, t in ((y0, y1, .42),):
        low, high = 4.72, 5.0
        ring = [(-9.35, b), (9.35, b), (9.35, a), (-9.35, a)]
        z = [high, high, low, low]
        lower = [(*p, q) for p, q in zip(ring, z)]
        upper = [(*p, q+t) for p, q in zip(ring, z)]
        m.quad(*upper, metal("6e7568"))
        m.quad(*lower[::-1], metal("3b6052"))
        for i in range(4):
            k = (i+1) % 4
            m.quad(lower[i], lower[k], upper[k], upper[i], GREEN)
    for x in (-6.9, -2.3, 2.3, 6.9):
        m.wire((x, -31.5, 8.4), (x, -35.4, 5.4), .055, GREEN)
        # Curved steel knees, simplified to two chords.
        path = [(-31.45, 2.2), (-31.9, 3.75), (-33.2, 4.5), (-35.1, 4.85)]
        for (ya, za), (yb, zb) in zip(path, path[1:]):
            m.beam((x, ya, za), (x, yb, zb), .14, GREEN, 4)
        if m.detail:
            m.box(x, -31.52, 8.15, .5, .25, .5, GREEN)
    if m.detail:
        for i in range(24):
            m.box(-9.1+i*18.2/23, -36.53, 5.03, .1, .08, .1, warm("ffe0a4"))
    for x in (-4.6, 0, 4.6):
        m.light(x, -33.4, 1.6, 3.3, "ffd194")


def stonework(m):
    # The south arch interrupts these courses.
    run = [(-8.6, 29.3)]+MAIN[9:]+MAIN[:9]+[(8.6, 29.3)]
    band(m, run, 9.05, 1.55, .12, STONE)
    band(m, run, 10.55, .65, .85, TRIM)
    if m.detail:
        band(m, run, 9.05, .2, .22, TRIM)
        for a, b in zip(run, run[1:]):
            w = m.wall(a, b)
            n = max(1, round(w.length/1.05))
            for i in range(n):
                w.box(w.length*(i+.5)/n, 10.27, .42, .58, .28, TRIM, .4)
    # Plinth, with gaps for the three doors and the 4th Avenue entrance.
    band(m, [(6.5, -31.4), (13, -31.4), (13, -29.2), (22.2, -29.2), (22.2, 10.45)], 0, 1.3, .11, PLINTH, False)
    band(m, [(22.2, 12.65), (22.2, 28.5)], 0, 1.3, .11, PLINTH, False)
    band(m, [(-22.2, 28.5), (-22.2, -29.2), (-13, -29.2), (-13, -31.4), (-6.5, -31.4)], 0, 1.3, .11, PLINTH, False)
    for side in (-1, 1):
        p = [(12.9, -29.2), (22.2, -29.2), (22.2, 28.5), (12, 28.5)]
        if side < 0:
            p = [(-x, y) for x, y in p[::-1]]
        band(m, p, 14.25, 1, .4, TRIM)
        band(m, p, 11.2, .5, .14, TRIM, False)
        if m.detail:
            band(m, p, 14.95, .3, .55, TRIM)
            # Carved cresting on the end pavilions, reduced to small blocks.
            w = m.wall((22.2, -29.2), (22.2, 28.5)) if side > 0 else m.wall((-22.2, 28.5), (-22.2, -29.2))
            for i in range(12):
                for s in (.5+i*.78, w.length-.5-i*.78):
                    w.box(s, 14.5, .42, .3, .4, STONE, .42)


def balustrade(m):
    y = -31.2
    runs = [((-12.9, -29.3), (-12.9, y)), ((-12.9, y), (12.9, y)), ((12.9, y), (12.9, -29.3))]
    for a, b in runs:
        w = m.wall(a, b)
        L = w.length
        w.box(L/2, 11.2, L+.3, .42, .5, STONE)
        w.box(L/2, 12.68, L+.4, .5, .32, TRIM)
        if L < 5:
            w.box(L/2, 11.7, L, .3, .98, STONE)
            continue
        solid = [(0, 1.1), (2.9, .9), (7.4, .9), (12.9, .9), (18.4, .9), (22.9, .9), (L, 1.1)]
        for s, k in solid:
            w.box(s, 11.7, k, .42, .98, STONE)
        for (s0, k0), (s1, k1) in zip(solid, solid[1:]):
            a0, b0 = s0+k0/2, s1-k1/2
            if m.detail:
                n = max(3, round((b0-a0)/.42))
                for i in range(n):
                    w.box(a0+(b0-a0)*(i+.5)/n, 11.7, .2, .2, .98, TRIM)
            else:
                w.box((a0+b0)/2, 11.7, b0-a0, .2, .98, ashlar("aea591"))


def front_block(m):
    """The clock gable, its deep raking cornice and brick coping."""
    base = [(x, 11.2) for x, _ in COPING]
    slab(m, COPING, base, -29.2, -28.6, BRICK)
    back = [(x, min(z, 23.3)) for x, z in COPING]
    slab(m, back, [(x, 15) for x, _ in COPING], -19.1, -18.5, BRICK)
    for x in (-12.6, 12.6):
        m.box(x, -23.85, 11.2, .6, 9.5, 9, BRICK)
    m.quad((-12.3, -28.6, 18.35), (0, -28.6, 23.2), (0, -19.1, 23.2), (-12.3, -19.1, 18.35), ROOF)
    m.quad((0, -28.6, 23.2), (12.3, -28.6, 18.35), (12.3, -19.1, 18.35), (0, -19.1, 23.2), ROOF)
    # Pale coping over the brick.
    slab(m, [(x, z+.14) for x, z in COPING], COPING, -29.32, -28.5, TRIM)
    def rake(edge, top):
        return [(-edge, top), (-8.3, top), (0, top+3.2), (8.3, top), (edge, top)]
    slab(m, rake(13.05, 17.7), rake(13.05, 15.55), -29.4, -29.2, STONE)
    slab(m, rake(13.95, 18.3), rake(13.95, 17.6), -30.25, -29.2, TRIM)
    for x, s in ((13, 1), (-13, -1)):
        p = [(s*12.9, -29.2), (s*12.9, -18.5)]
        p = p if s > 0 else p[::-1]
        band(m, p, 15.55, 2.1, .15, STONE)
        band(m, p, 17.6, .7, 1.05, TRIM)
        if m.detail:
            for i in range(9):
                m.box(s*13.3, -28.6+i*1.15, 17.3, .65, .4, .3, TRIM)
    w = m.wall((-12.9, -29.2), (12.9, -29.2))
    if m.detail:
        slab(m, rake(13.1, 15.75), rake(13.1, 15.5), -29.52, -29.2, TRIM)
        for i in range(23):
            x = -12.65+i*1.15
            z = 17.3+max(0, 3.2*(1-abs(x)/8.3))
            m.box(x, -29.68, z, .45, .55, .3, TRIM)
        for x in (-8.2, -2.75, 2.75, 8.2):
            w.panel(x+12.9, 11.2, .16, 4.2 if abs(x) > 5 else 6.2, SHADE, .05)
    for i, x in enumerate((-10.6, -5.4, 0, 5.4, 10.6)):
        w.panel(x+12.9, 12.65, 2.6 if abs(x) < 9 else 1.7, 1.05, DARK, .1)
    # A generic pale clock face at the head of the gable.
    c, z, r = 12.9, 16.25, 1.38
    n = 32 if m.detail else 14
    def disk(radius, out, tint):
        for i in range(n):
            a, b = 2*pi*i/n, 2*pi*(i+1)/n
            m.tri(w.pt(c, z, out), w.pt(c+radius*cos(a), z+radius*sin(a), out),
                  w.pt(c+radius*cos(b), z+radius*sin(b), out), tint)
    disk(1.62, .12, TRIM)
    disk(r, .17, washed("f3ead2"))
    disk(.72, .22, metal("6b7472"))
    if m.detail:
        for i in range(12):
            a = 2*pi*i/12
            m.beam(w.pt(c+.9*sin(a), z+.9*cos(a), .22), w.pt(c+1.24*sin(a), z+1.24*cos(a), .22), .04, WOOD, 4)
    for a, k in ((.88, .75), (5.35, 1.12)):
        m.beam(w.pt(c, z, .3), w.pt(c+k*sin(a), z+k*cos(a), .3), .055, metal("25302e"), 4)
    m.column(0, -28.9, 23.6, .1, 7.1, metal("6d6f6c"), 6, .06)
    if m.detail:
        m.column(0, -28.9, 30.7, .15, .2, metal("b9a876"), 6)


def roofs(m):
    # Hall roof between the wing valleys.
    for s in (-1, 1):
        a, b = (s*12.05, -18.5, 15.05), (s*12.05, 28.9, 15.05)
        c, d = (0, 28.9, 20.1), (0, -18.5, 20.1)
        m.quad(*((a, b, c, d) if s > 0 else (d, c, b, a)), ROOF)
        # Tiled street slope and hips. The slope toward the hall is grey.
        o0, o1 = (s*22.6, -29.5, 15.25), (s*22.6, 28.9, 15.25)
        r0, r1 = (s*17.1, -24, 17.1), (s*17.1, 23.2, 17.1)
        i0, i1 = (s*12.05, -29.5, 15.05), (s*12.05, 28.9, 15.05)
        for face, tint in (((o0, o1, r1, r0), TILE), ((r0, r1, i1, i0), ROOF)):
            m.quad(*(face if s > 0 else face[::-1]), tint)
        for face in ((i0, o0, r0), (o1, i1, r1)):
            m.tri(*(face if s > 0 else face[::-1]), TILE)
        if m.detail:
            for p, q in ((r0, r1), (r0, o0), (r1, o1)):
                m.beam(p, q, .13, TILE, 5)
    # Rooftop plant in the valleys, from the lidar.
    for x, y, w, d, top in ((11.6, 1.9, 3, 5.6, 17.2), (11.6, -5.9, 3, 6, 18.2), (11.6, -13.6, 3, 6, 18.4),
                            (-12.3, -5.8, 2.9, 6, 18.2), (-12.3, -13.7, 2.9, 6.4, 18.2)):
        m.box(x, y, 14.95, w, d, top-14.95, UNIT, bottom=False)
        if m.detail:
            for i in (-1, 0, 1):
                m.column(x, y+i*d*.3, top, .68, .16, metal("626a69"), 10)
                m.box(x, y+i*d*.3, 15.8, w+.06, d*.22, top-16.1, metal("7f8785"), top=False, bottom=False)


def south_hall(m):
    """The track-side gable with the great semicircular window."""
    top = [(-12, 15.35), (-10.9, 15.35), (0, 20.35), (10.9, 15.35), (12, 15.35)]
    slab(m, top, [(x, 11.2) for x, _ in top], 28.7, 29.3, BRICK)
    slab(m, [(x, z+.14) for x, z in top], top, 28.6, 29.42, TRIM)
    slab(m, down(top, .85), down(top, 1.35), 29.3, 30.15, TRIM)
    slab(m, down(top, 1.35), down(top, 1.95), 29.3, 29.45, STONE)
    w = m.wall((12, 29.3), (-12, 29.3))
    n = 20 if m.detail else 10
    w.arch(12, 5.6, 15.4, 8.5, SHADE, .05, n)
    w.arch(12, 5.6, 12.8, 7.2, GREEN, .1, n)
    w.arch(12, 5.6, 12.2, 6.9, DARK, .14, n)
    # A few warm lights deep in the public hall, behind a dark window wall.
    for x, z in ((-4.5, 7.7), (-1.2, 7.7), (2.1, 7.7), (4.5, 9), (-2.2, 10.3), (1.1, 10.3)):
        w.panel(12+x, z, .72, .9, warm("b79c6a"), .18)
    for x in (-2.7, 2.7):
        w.panel(12+x, 5.6, .42, 6.05, GREEN, .22)
    if m.detail:
        for x in (-4.9, -3.8, -1.62, -.54, .54, 1.62, 3.8, 4.9):
            w.panel(12+x, 5.6, .07, .75+(6.1**2-x*x)**.5, GREEN, .21)
        for z in (7.4, 8.7, 10):
            h = z-6.4
            w.panel(12, z, 2*(6.1**2-h*h)**.5, .07, GREEN, .21)
        # Voussoir joints in the brick arch.
        for i in range(1, 16):
            a = pi*i/16
            p, q = [w.pt(12+r*cos(a), 6.4+r*sin(a), .06) for r in (6.6, 7.6)]
            m.beam(p, q, .035, BRICK, 3)
        for x in (-1.2, 1.2):
            m.beam(w.pt(12+x, 16, .15), w.pt(12+x, 12.6, .3), .05, metal("b9beb8"), 4)


def annex(m):
    """The low concourse behind the hall, with its arcade on 4th Avenue."""
    x0, y0, x1, y1 = ANNEX
    cx, cy, w, d = (x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0
    m.box(cx, cy, 0, w, d, 5.55, ashlar("ddd6c6"), top=FLAT, bottom=False)
    path = [(x0, y0), (x0, y1), (x1, y1), (x1, y0)][::-1]
    band(m, path, 4.95, .6, .22, TRIM)
    for x, y, a, b in ((cx, y1-.15, w, .3), (x0+.15, cy, .3, d), (x1-.15, cy, .3, d)):
        m.box(x, y, 5.55, a, b, .35, TRIM)
    # A glazed ridge along the foot of the hall and a small hipped roof.
    for ya, yb, za, zb in ((32.7, 31.6, 5.6, 7.5), (31.6, 30.5, 7.5, 5.6)):
        m.quad((-12.2, yb, zb), (-12.2, ya, za), (10.2, ya, za), (10.2, yb, zb), glass("58727a"))
    for x, k in ((-12.2, 1), (10.2, -1)):
        q = [(x, 30.5, 5.6), (x, 31.6, 7.5), (x, 32.7, 5.6)]
        m.tri(*(q if k < 0 else q[::-1]), GREEN)
    m.prism(rectangle(16, 31.3, 6.8, 3.6), 5.55, 7.5, standing_seam("6a5b4c"),
            roof=rectangle(16, 31.3, 3.8, .7))
    m.box(9.5, 37.9, 5.55, 1.4, 1.1, 2, UNIT)
    if m.detail:
        for i in range(15):
            x = -11.4+i*1.48
            m.beam((x, 32.73, 5.64), (x, 31.6, 7.54), .045, metal("9fa9a4"), 4)
    w = m.wall((x1, y0), (x1, y1))
    for i, s in enumerate((3.05, 8.65)):
        w.panel(s, .05, 4.7, 2.35, glass("2c3334"), .08)
        w.panel(s, 2.4, 4.7, .35, TRIM, .12)
        w.arch(s, 2.75, 4.5, 2.25, DARK, .1, 10 if m.detail else 6)
        if m.detail:
            for j in range(-3, 4):
                w.panel(s+j*.62, 2.75, .06, max(.3, (2.25**2-(j*.62)**2)**.5-.05), GREEN, .15)
            w.panel(s, 3.7, 3.9, .06, GREEN, .15)
        w.panel(s-.6, .3, .75, 1.75, warm("8f7f64"), .13)
    for s in (.32, 5.85, 11.35):
        w.box(s, 0, .62, .4, 2.75, BRICK, .1)
        w.box(s, 0, .72, .5, .7, PLINTH, .12)
    m.light(x1+1, 35, 3, 5, "ffcf94")
    # The planted south side is not documented; plain piers mark its bays.
    if m.detail:
        w = m.wall((x1, y1), (x0, y1))
        for i in range(8):
            w.box(.4+i*(w.length-.8)/7, 0, .7, .3, 4.95, TRIM, .05)


def forecourt(m):
    """Flat checkered court between the doors and Jackson Street."""
    m.box(0, -38.95, 0, 45, 15.9, .04, "a9978c", bottom=False)
    m.box(0, -30.3, 0, 45, 2.1, .035, "a9978c", bottom=False)
    if m.detail:
        # Brick squares inside pale concrete bands.
        tones = pavers("a77f73"), pavers("b0978a")
        for i in range(13):
            for j in range(5):
                x, y = -20.4+i*3.4, -45.2+j*3.1
                m.quad((x-1.5, y-1.36, .07), (x+1.5, y-1.36, .07), (x+1.5, y+1.36, .07), (x-1.5, y+1.36, .07),
                       tones[(i+j) % 2])
    # Low 4th Avenue parapet with green railings.
    m.box(22.25, -38.2, 0, .35, 16, .5, PLINTH, bottom=False)
    for i in range(6):
        m.box(22.25, -30.7-i*3.02, 0, .75, .75, 1.35, PLINTH, bottom=False)
    for i in range(5):
        y = -32.2-i*3.02
        for z in (.7, 1.12):
            m.box(22.25, y, z, .07, 2.3, .07, GREEN)
        if m.detail:
            for j in range(8):
                m.box(22.25, y-1.05+j*.3, .5, .05, .05, .65, GREEN, top=False, bottom=False)
    # Three street flags in plain colors, with no emblems.
    for x, tint in ((-3, "a9474a"), (-.3, "2f7d57"), (2.5, "48699a")):
        m.column(x, -46.3, 0, .11, 13.7, metal("555b5a"), 6, .06)
        if m.detail:
            m.column(x, -46.3, 13.7, .15, .2, metal("c8a95c"), 6)
        for i in range(3):
            # One rippled cloth, visible from both sides.
            a, b = [(x+.08+k*.62, -46.3+.13*sin(k*2.1), 11.95-.13*k) for k in (i, i+1)]
            q = [a, b, (b[0], b[1], b[2]+1.4), (a[0], a[1], a[2]+1.4)]
            m.quad(*q, tint)
            m.quad(*q[::-1], tint)
    if m.detail:
        for x in (-11.5, -7.7, -3.8, 0, 3.8, 7.7, 11.5):
            m.column(x, -39, .04, .13, 1.05, GREEN, 8, .11)


def build(m):
    m.prism(MAIN, 0, 11.2, BRICK, cap=STONE)
    for s in (-1, 1):
        m.prism([(s*12, -29.2), (s*22.2, -29.2), (s*22.2, 28.5), (s*12, 28.5)][::s], 11.2, 14.9, BRICK, cap=False)
    stonework(m)
    flanks(m)
    fronts(m)
    entrance(m)
    balustrade(m)
    front_block(m)
    roofs(m)
    south_hall(m)
    annex(m)
    forecourt(m)
