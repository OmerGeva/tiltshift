"""Gainbridge Fieldhouse, Indianapolis. Plan and heights from USGS 3DEP lidar.

Survey-frame coordinates (metres in the indy-sports pack) are written directly
and shifted by O. Heights are above the ground at the arena centre.
"""
from art import metal, glass, lit, window, brick, ashlar, standing_seam, pavers

PLACE = dict(name="Gainbridge Fieldhouse", at=[-86.15548732, 39.76398145], angle=0,
             group="arena", view=[-8, 10, 14, 17.75, 59, 132], detail=110,
             anchor=[0, 0, 46], replace=[])

O = (301, 220)
BRICK = brick("a5583f")
STONE = ashlar("d3c3a4")
TRIM = "cdbd9f"
GREEN = metal("2f5a50")
DARK = metal("2b3336")
RIB = metal("5f686e")
SIDING = standing_seam("959da1")
MEMBRANE = "d9dcda"
SLOPE = "6f7981"
ZINC = metal("bcc3c6")
PANE = glass("426873")
GLOW = window("5d7f83")
BASE = -1.6          # skirts reach below the sloping sidewalks
POD = 19.6           # top of the brick podium
SOUTH, NORTH = 140, 273.5

# Median lidar roof section, north-south: (survey y, height).
VAULT = [(140, 23.6), (157, 23.7), (161, 25.8), (165, 28.8), (169, 31.2), (173, 33.3),
         (177, 35.1), (181, 36.9), (185, 38.3), (189, 39.5), (193, 40.6), (197, 41.4),
         (201, 42.0), (205, 42.5), (209, 42.8), (213, 43.0), (217, 43.0), (221, 42.8),
         (225, 42.4), (229, 41.9), (233, 41.2), (237, 40.3), (241, 39.2), (245, 38.2),
         (249, 36.6), (253, 34.8), (257, 33.0), (261, 30.9), (265, 28.4), (269, 25.3),
         (273.5, 22.9)]
HALL = [(281, 16.4), (285, 17.2), (289, 18.4), (293, 19.3), (297, 19.8), (301, 19.75),
        (305, 19.3), (309, 18.2), (313, 16.3), (316.2, 14.9)]


def at(x, y):
    return x-O[0], y-O[1]


def height(table, y):
    for (a, p), (b, q) in zip(table, table[1:]):
        if y <= b:
            return p+(q-p)*(max(y, a)-a)/(b-a)
    return table[-1][1]


def west(y):
    return 237.4+(max(0, 171-y))*61.6/31+max(0, y-260)*28.6/13.5


def east(y):
    return 364-(max(0, 170.5-y))*65/30.5-max(0, y-260)*31/13.5


def cuts(table, a, b, extra=()):
    return sorted({a, b, *extra} | {y for y, _ in table if a < y < b})


def block(m, ring, z, top, tint, cap=None):
    m.prism([at(*p) for p in ring], z, top, tint, cap=cap)


def rect(a, b, c, d):
    return [(a, b), (c, b), (c, d), (a, d)]


def busy(*key):
    """Same occupied rooms at both scales, about one in four."""
    n = 17
    for k in key:
        n = (n*31+int(k)*47+11) % 1009
    return n % 13 < 3


def bay(m, w, s, z, wid, h, key, cols=3, rows=2):
    """A deep green steel window grid in a masonry opening."""
    w.panel(s, z, wid, h, PANE, .06)
    for i in range(cols):
        for j in range(rows):
            if busy(key, i, j):
                w.panel(s-wid/2+wid*(i+.5)/cols, z+h*(j+.08)/rows,
                        wid/cols*.86, h/rows*.84, GLOW, .1)
    if m.detail:
        for i in range(cols+1):
            w.panel(s-wid/2+wid*i/cols, z, .16 if i % 2 else .26, h, GREEN, .15)
        for j in range(rows+1):
            w.panel(s, z+(h-.14)*j/rows, wid, .16, GREEN, .17)
        w.box(s, z-.4, wid+.5, .5, .36, TRIM, .12)


def elevation(m, a, b, n, top, seed, levels, pier=1.5, base=5.6, doors=True):
    """Brick piers over a pale stone ground floor. a to b runs with the face outward."""
    w = m.wall(at(*a), at(*b))
    step = w.length/n
    w.panel(w.length/2, BASE, w.length, base-BASE, STONE, .05)
    w.box(w.length/2, base-.12, w.length, .5, .4, TRIM, .12)
    for i in range(n):
        s = (i+.5)*step
        for j, (z, h) in enumerate(levels):
            bay(m, w, s, z, step-pier-.5, h, seed*100+i*10+j)
        if doors:
            w.panel(s, .9, step*.52, 2.9, GLOW if busy(seed, i, 7) else PANE, .12)
            if m.detail:
                w.panel(s, .9, .12, 2.9, DARK, .16)
                w.box(s, 3.85, step*.56, .34, .26, DARK, .2)
    for i in range(n+1):
        s = min(max(i*step, pier/2), w.length-pier/2)
        if m.detail:
            w.box(s, base+.3, pier, .7, top-base-.35, BRICK, .25)
        else:
            w.panel(s, base+.3, pier, top-base-.35, BRICK, .5)
        if m.detail:
            w.box(s, base+.3+(top-base)*.5, pier+.12, .84, .3, TRIM, .27)
            if doors and i % 2 == 0:
                w.box(s, 4.35, .3, 1.1, .16, DARK, .5)
                m.light(*w.xy(s, 1.2), 4.0, 6.5, "ffcf94")
    w.box(w.length/2, top-.34, w.length, .8, .42, TRIM, .2)


def arena_roof(m):
    ys = cuts(VAULT, SOUTH, NORTH, (171, 174.5, 251.5, 260))
    if not m.detail:
        keep = {140, 157, 165, 171, 174.5, 181, 189, 197, 205, 213, 217, 225, 233, 241,
                251.5, 260, 273.5}
        ys = [y for y in ys if y in keep]
    for a, b in zip(ys, ys[1:]):
        p, q = height(VAULT, a), height(VAULT, b)
        tint = MEMBRANE if b <= 157 or 174.5 <= a < 251.5 else SLOPE
        m.quad((*at(west(a), a), p), (*at(east(a), a), p),
               (*at(east(b), b), q), (*at(west(b), b), q), tint)
        # Clear of the end glass the ribbed siding runs up to the eaves.
        if b <= 171 or a >= 260:
            for side in (west, east):
                u, v = (*at(side(a), a),), (*at(side(b), b),)
                if side is west:
                    m.quad((*v, POD), (*u, POD), (*u, p), (*v, q), SIDING)
                else:
                    m.quad((*u, POD), (*v, POD), (*v, q), (*u, p), SIDING)
        elif a >= 171:
            for x, s in ((237.4, -1), (364, 1)):
                e = [(*at(x, a), p-.85), (*at(x, b), q-.85), (*at(x, b), q), (*at(x, a), p)]
                i = [(*at(x-s*2.8, a), p-.85), (*at(x-s*2.8, b), q-.85)]
                if s < 0:
                    m.quad(e[1], e[0], e[3], e[2], ZINC)
                    m.quad(e[0], e[1], i[1], i[0], RIB)
                else:
                    m.quad(*e, ZINC)
                    m.quad(e[1], e[0], i[0], i[1], RIB)
    north = [at(west(NORTH), NORTH), at(east(NORTH), NORTH)]
    m.quad((*north[1], 9), (*north[0], 9), (*north[0], 22.9), (*north[1], 22.9), SIDING)
    # Eight raised standing ribs divide the roof into nine bays.
    for k in range(1, 9):
        x = 237.4+126.6*k/9
        line = [(*at(x, y), height(VAULT, y)+.1) for y in ys
                if y >= 157 and west(y) <= x <= east(y)]
        m.rail(line, .26, RIB, 4 if m.detail else 3)
    # Eave edges on the four canted sides.
    for f in (west, east):
        for part in ([y for y in ys if y <= 171], [y for y in ys if y >= 260]):
            m.rail([(*at(f(y), y), height(VAULT, y)) for y in part], .3,
                   MEMBRANE if part[0] < 171 else ZINC, 4)
    m.rail([(*north[0], 22.9), (*north[1], 22.9)], .3, ZINC, 4)


def great_window(m, x, s):
    """Recessed end glazing under a full-span, exposed green arch truss."""
    plane, edge = x-s*2.8, x-s*.3
    lo, hi = 171, 260
    ys = cuts(VAULT, lo, hi, (177, 254))
    if not m.detail:
        ys = [y for y in ys if y in (171, 177, 185, 193, 201, 209, 217, 225, 233, 241, 249,
                                     254, 260)]

    def quad(a, b, z0, z1, z2, tint, out=0.):
        u, v = at(plane+s*out, a), at(plane+s*out, b)
        if s > 0:
            m.quad((*u, z0), (*v, z0), (*v, z2), (*u, z1), tint)
        else:
            m.quad((*v, z0), (*u, z0), (*u, z1), (*v, z2), tint)

    for a, b in zip(ys, ys[1:]):
        quad(a, b, POD-.1, height(VAULT, a)-.8, height(VAULT, b)-.8,
             PANE if a >= 177 and b <= 254 else SIDING)
    # End returns close the recess behind the arch.
    for y, turn in ((lo, 1), (hi, -1)):
        u, v = at(plane, y), at(x, y)
        t = height(VAULT, y)-.1
        if turn*s > 0:
            u, v = v, u
        m.quad((*u, POD), (*v, POD), (*v, t), (*u, t), SIDING)
        m.quad((*v, POD), (*u, POD), (*u, t), (*v, t), SIDING)
    n, zstep = 26, 2.45
    width = 77/n
    for i in range(n):
        y0, y1 = 177+width*i, 177+width*(i+1)
        for j in range(9):
            z = POD+.2+zstep*j
            if z+zstep < min(height(VAULT, y0), height(VAULT, y1))-3.4 and \
                    busy(x, i, j) and (i*7+j*5) % 3 == 0:
                quad(y0+.14, y1-.14, z+.12, z+zstep-.12, z+zstep-.12, GLOW, .05)
    for i in range(0, n+1, 1 if m.detail else 4):
        y = 177+width*i
        t = height(VAULT, y)-.85
        r = .13 if i % 4 == 0 else .07
        quad(y-r, y+r, POD, t, t, GREEN, .1)
    if m.detail:
        for j in range(1, 10):
            z = POD+.2+zstep*j
            inside = [177+.25*k for k in range(309) if height(VAULT, 177+.25*k)-.9 > z]
            if len(inside) > 4:
                quad(inside[0], inside[-1], z-.07, z+.07, z+.07, GREEN, .12)
    # Truss: top and bottom chords, posts and alternating webs.
    path = [173+84.5*i/18 for i in range(19)]
    top = [(*at(edge, y), height(VAULT, y)-1.1) for y in path]
    low = [(*at(edge, y), height(VAULT, y)-3.9) for y in path]
    sides = 4 if m.detail else 3
    m.rail(top, .27, GREEN, sides)
    m.rail(low, .27, GREEN, sides)
    for i, (a, b) in enumerate(zip(top, low)):
        m.beam(a, b, .17, GREEN, sides)
        if m.detail and i < 18:
            m.beam(*((a, low[i+1]) if i < 9 else (b, top[i+1])), .13, GREEN, 3)
            if i % 3 == 0:
                m.beam(b, (*at(plane, path[i]), b[2]), .13, GREEN, 3)
    for y in (182, 197, 212, 227, 250):
        m.light(*at(edge, y), height(VAULT, y)-4.5, 9, "9f8cff")


def body(m):
    # Brick drum below the roof; its canted south walls follow the rail line.
    ring = [(237.4, 171), (299, 140), (364, 170.5), (364, 260), (333, 273.5),
            (266, 273.5), (237.4, 260)]
    block(m, ring, BASE, POD, BRICK, False)
    for a, b in zip(ring[:2], ring[1:3]):
        w = m.wall(at(*a), at(*b))
        w.panel(w.length/2, BASE, w.length, 5.4-BASE, STONE, .05)
        w.box(w.length/2, POD-.2, w.length, .5, .4, TRIM, .1)
        if m.detail:
            for z in (9.6, 14.6):
                w.panel(w.length/2, z, w.length, .24, TRIM, .06)
            for i in range(1, 6):
                w.panel(w.length*i/6, 5.4, .16, POD-5.4, "7f4534", .07)
    # Shallow street aisles east and west of the great windows.
    levels = [(6.6, 5.0), (12.6, 5.3)]
    block(m, rect(235.5, 171, 240.3, 260), BASE, POD, BRICK, "a9a59b")
    block(m, rect(361.1, 170.5, 366, 260), BASE, POD, BRICK, "a9a59b")
    elevation(m, (235.5, 235.8), (235.5, 171), 9, POD, 3, levels)
    elevation(m, (235.5, 260), (235.5, 244.6), 2, POD, 4, levels)
    elevation(m, (366, 170.5), (366, 260), 12, POD, 5, levels)
    # The masonry tower interrupts the west arch.
    x, y = at(241.3, 240.2)
    m.box(x, y, BASE, 12.4, 8.6, 43.0-BASE, BRICK, bottom=False)
    m.box(x, y, 43.0, 12.7, 8.9, .45, TRIM, bottom=False)
    m.box(x, y, 43.45, 12.0, 8.2, .45, BRICK, top="8f5a48", bottom=False)
    m.box(x, y, BASE, 12.7, 8.9, 5.6-BASE, STONE, bottom=False)
    if m.detail:
        for z in (19.4, 36.4):
            m.box(x, y, z, 12.65, 8.85, .35, TRIM)
    # Blank vertical marquee, framing only.
    x, y = at(233.7, 237.6)
    m.box(x, y, 6.6, 2.3, 1.5, 12.6, GREEN)
    m.box(x, y, 19.2, 3.0, 2.2, 1.2, DARK)
    if m.detail:
        for z in (8.2, 13, 17.8):
            m.box(*at(234.9, 237.6), z, 1.5, .3, .3, DARK)


def northwest(m):
    """Corner block, with the open upper terrace made in the renovation."""
    top, deck = 19.5, 12.9
    block(m, rect(238, 259.6, 267, 286.3), BASE, deck, BRICK, "8d8a84")
    upper = [(238, 259.6), (267, 259.6), (267, 286.3), (247.6, 286.3),
             (247.6, 268.6), (238, 268.6)]
    block(m, upper, deck, 18.9, BRICK, "a6a69f")
    block(m, rect(241, 268.6, 247.6, 283.4), deck, 19.3, glass("34464c"), DARK)
    for a, b, n, seed in (((238, 286.3), (238, 259.6), 4, 6), ((267, 286.3), (238, 286.3), 3, 7)):
        w = m.wall(at(*a), at(*b))
        step = w.length/n
        w.panel(w.length/2, BASE, w.length, 5.6-BASE, STONE, .05)
        w.box(w.length/2, 5.5, w.length, .5, .4, TRIM, .12)
        for i in range(n):
            s = step*(i+.5)
            bay(m, w, s, 6.7, step-2.2, 4.9, seed*100+i, 4, 2)
            w.panel(s, 1.2, step-2.6, 3.0, GLOW if i % 2 else PANE, .1)
            if m.detail:
                for k in (-1, 0, 1):
                    w.panel(s+k*(step-2.6)/3, 1.2, .14, 3, DARK, .14)
                w.box(s, 4.5, step-2, 1.5, .22, DARK, .7)
                m.light(*w.xy(s, 1.5), 4.3, 7, "ffd198")
            solid = (seed == 6 and i == 3) or (seed == 7 and i < 2)
            if solid:
                bay(m, w, s, 13.1, step-2.2, 4.7, seed*100+50+i, 4, 2)
            else:
                w.box(s, deck, step, .2, 1.05, DARK, -.2)
        for i in range(n+1):
            s = min(max(step*i, .8), w.length-.8)
            w.box(s, 5.8, 1.6, .7, top-6.1, BRICK, .1 if 0 < i < n else -.2)
            w.box(s, top-.35, 1.8, .9, .35, TRIM, .1 if 0 < i < n else -.2)
        a, b = (3*step, w.length) if seed == 6 else (0, 2*step)
        w.box((a+b)/2, 18.5, b-a, .5, .7, TRIM, .05)
    # Occupied glass room behind the terrace: single lit panes, both scales.
    for a, b, seed in (((241, 283.4), (241, 268.6), 8), ((247.6, 283.4), (241, 283.4), 9)):
        w = m.wall(at(*a), at(*b))
        n = round(w.length/2.1)
        for i in range(n):
            s = w.length*(i+.5)/n
            if busy(seed, i, 3):
                w.panel(s, 13.4, w.length/n*.84, 3.2, GLOW, .06)
            if m.detail:
                w.panel(w.length*i/n+.08, deck, .16, 6.2, DARK, .1)
        w.panel(w.length/2, 17.1, w.length, 2.2, DARK, .08)


def northeast(m):
    block(m, rect(334, 262, 366.4, 293.5), BASE, 10.6, BRICK, "c3c1b8")
    ring = rect(334, 262, 366.4, 293.5)
    elevation(m, ring[1], ring[2], 4, 11.5, 11, [(6.5, 3.8)])
    elevation(m, ring[2], ring[3], 4, 11.5, 12, [(6.5, 3.8)])
    for k in range(5):     # low ranks of roof units seen in overhead photography
        m.box(*at(339+3*k, 279), 10.6, 1.25, 9.5, .7, ZINC, bottom=False)


def pavilion(m):
    """North entry hall: an east-west shed with a broad arched window at each end."""
    a, b = 266, 334
    block(m, rect(a+.4, 273.5, b-.4, 288), BASE, 18.9, BRICK, "9b9e9d")
    for x0, x1 in ((273, 292), (312, 328.5)):
        block(m, rect(x0, 273.6, x1, 288.4), 18.9, 22.3, SIDING, "8f979b")
        block(m, rect(x0-.15, 273.6, x1+.15, 288.55), 22.3, 22.6, ZINC)
    if m.detail:
        for x, y, u, v in ((297, 281, 4, 5), (303, 283, 3, 3), (307, 278, 3.5, 4)):
            m.box(*at(x, y), 18.9, u, v, 1.5, ZINC, bottom=False)
            m.column(*at(x, y), 20.4, u*.32, .2, DARK, 10)
    ys = cuts(HALL, 286, 316.2)
    if not m.detail:
        ys = [y for y in ys if y not in (297,)]
    for u, v in zip(ys, ys[1:]):
        p, q = height(HALL, u), height(HALL, v)
        m.quad((*at(a-.6, u), p), (*at(b+.6, u), p), (*at(b+.6, v), q), (*at(a-.6, v), q), "b4babc")
        for x, s in ((a-.6, -1), (b+.6, 1)):
            f = [(*at(x, u), p-1.15), (*at(x, v), q-1.15), (*at(x, v), q), (*at(x, u), p)]
            back = [(*at(x-s*2.6, u), p-1.15), (*at(x-s*2.6, v), q-1.15)]
            g = [(*at(x-s*2.6, u), 5.2), (*at(x-s*2.6, v), 5.2)]
            hall = PANE
            if s < 0:
                m.quad(f[1], f[0], f[3], f[2], ZINC)
                m.quad(f[0], f[1], back[1], back[0], RIB)
                m.quad(g[1], g[0], back[0], back[1], hall)
            else:
                m.quad(*f, ZINC)
                m.quad(f[1], f[0], back[0], back[1], RIB)
                m.quad(*g, back[1], back[0], hall)
    for k in range(1, 6):
        x = a+(b-a)*k/6
        m.rail([(*at(x, y), height(HALL, y)+.04) for y in ys], .16, RIB, 3)
    # North wall to the plaza, below the eave.
    w = m.wall(at(b, 316), at(a, 316))
    m.quad(w.pt(0, BASE), w.pt(w.length, BASE), w.pt(w.length, 14.9), w.pt(0, 14.9), BRICK)
    w.box(w.length/2, 14.3, w.length+1, .8, .6, ZINC, .2)
    elevation(m, (b, 316), (a, 316), 8, 14.4, 14, [(6.6, 6.2)])
    for x, s in ((a, -1), (b, 1)):
        inner = x-s*2.0
        near, far = (inner, 314.2), (inner, 288)
        w = m.wall(at(*near), at(*far)) if s < 0 else m.wall(at(*far), at(*near))
        L = w.length
        # Doors behind the canopy.
        w.panel(L/2, 0, L, 5.3, DARK, .02)
        for i in range(12):
            q = L*(i+.5)/12
            w.panel(q, 1.25, L/12*.8, 2.7, GLOW if i % 3 != 1 else PANE, .08)
            if m.detail:
                w.panel(q, 1.25, .1, 2.7, DARK, .12)
        for i in range(0, 13, 1 if m.detail else 3):
            q = L*i/12
            y = 314.2-q if s < 0 else 288+q
            w.panel(q, 5.2, .3 if i % 3 == 0 else .15, height(HALL, y)-6.4, GREEN, .12)
        for i in range(12):
            q = L*(i+.5)/12
            y = 314.2-q if s < 0 else 288+q
            for j in range(6):
                z = 6.9+1.75*j
                if z+1.75 < min(height(HALL, y-1.1), height(HALL, y+1.1))-1.3 and \
                        (i*5+j*3+(x > 300)) % 7 < (3 if j < 3 else 1):
                    w.panel(q, z+.1, L/12*.86, 1.55, GLOW, .06)
        if m.detail:
            for z in [6.9+1.75*k for k in range(7)]:
                inside = [288+.2*k for k in range(132) if height(HALL, 288+.2*k)-1.25 > z]
                if len(inside) > 3:
                    p, q = inside[0], inside[-1]
                    mid = (p+q)/2
                    w.panel(314.2-mid if s < 0 else mid-288, z, q-p, .13, GREEN, .14)
        # Brick shoulders either side of the arch.
        c = x-s*1.0
        for y, d, t in ((315.2, 2.1, 14.0), (287.2, 1.6, 16.2)):
            m.box(*at(c, y), BASE, 2.4, d, t-BASE, BRICK, bottom=False)
            m.box(*at(c, y), BASE, 2.6, d+.2, 5.4-BASE, STONE, bottom=False)
        # Flat hung canopy with an empty sign rail.
        z = 4.55 if s < 0 else 4.95
        m.box(*at(x+s*2.2, 301.2), z, 8.0, 27, .55, GREEN, top="59676a")
        m.box(*at(x+s*4.9, 301.2), z+.75, .25, 13, 1.3, DARK)
        for y in (291, 298, 305, 312):
            m.beam((*at(x+s*5.6, y), z+.5), (*at(inner, y), z+5.2), .075, GREEN, 3)
        for y in (293, 301, 309):
            m.light(*at(x+s*2.6, y), z-.2, 7.5, "ffd6a0")
        # Low entry terrace and two steps, against the natural slope.
        out = 14 if s < 0 else 10
        for k, t in ((0, 1.3), (1, 1.12), (2, .95)):
            u, v = sorted((x-s*2, x+s*(out+k*.45)))
            block(m, rect(u, 288-k*.02, v, 315.6+k*.02), BASE, t, STONE, pavers("b7a899"))
        if m.detail:
            for y in (291, 296, 301, 306, 311):
                px = x+s*(out-.4)
                m.beam((*at(px, y), 2.2), (*at(px+s*1.7, y), 1.75), .045, ZINC, 4)
                m.beam((*at(px, y), 1.3), (*at(px, y), 2.2), .045, ZINC, 4)
                m.beam((*at(px+s*1.7, y), .6), (*at(px+s*1.7, y), 1.75), .045, ZINC, 4)
    # Twin-lantern posts at survey returns about 6.5 m high.
    for x, y in ((240, 289), (240, 301), (257, 289.5), (243, 313), (343, 306), (355, 305), (355, 313)):
        u, v = at(x, y)
        m.column(u, v, 0, .14, 6.8, DARK, 6 if m.detail else 3)
        if m.detail:
            m.box(u, v, -.5, .9, .9, 1.7, STONE, bottom=False)
            m.box(u, v, 6.1, .16, 2.6, .16, DARK)
        for d in (-1.15, 1.15) if m.detail else ():
            m.column(u, v+d, 5.35, .3, .55, lit("ffdc9e"), 6, upper=.16)
        m.light(u, v, 5.3, 9, "ffcd8a")


def build(m):
    body(m)
    arena_roof(m)
    great_window(m, 237.4, -1)
    great_window(m, 364, 1)
    northwest(m)
    northeast(m)
    pavilion(m)
