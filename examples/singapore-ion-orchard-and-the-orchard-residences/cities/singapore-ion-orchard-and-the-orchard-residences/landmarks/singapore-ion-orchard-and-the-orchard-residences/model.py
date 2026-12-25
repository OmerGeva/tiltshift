"""ION Orchard and The Orchard Residences. Metres, Orchard Road on the -Y side.

+X runs along the frontage towards Paterson Road. The origin is the plaza
entrance under the canopy. Plan dimensions are estimates (see source.json).
"""
from math import cos, hypot, pi, sin, tau
from art import (along, clear_glass, display, edges, glass, metal, mirror,
                 pavers, turf, warm, water)

# Skin control points: x, y, top edge. Counterclockwise from Wisma Atria.
SKIN = [(-74, 11, 38), (-59, 1, 38.5), (-45, -3, 44), (-35, 4, 42), (-29, 14, 40),
        (-5, 18, 39.5), (12, 14, 40), (19, 3, 42.5), (26, -9, 45.5), (36, -13.5, 46.5),
        (47, -8, 45), (52.5, 8, 42), (54, 30, 38.5), (53, 52, 38), (50, 68, 41),
        (40, 76, 41), (10, 79, 38.5), (-30, 79, 38), (-66, 78, 38), (-74, 70, 38),
        (-74, 40, 38)]
BASE, DECK = 9, 36.5
# Bulge of the skin from its foot to its lip.
PROFILE = [(0, 0), (.14, 1.5), (.3, 2.5), (.46, 3), (.62, 2.9), (.8, 1.8), (.93, .2), (1, -1.8)]


def spline(points, each):
    out = []
    n = len(points)
    for i in range(n):
        a, b, c, d = (points[(i+j) % n] for j in (-1, 0, 1, 2))
        for k in range(each):
            t = k/each
            out.append(tuple(.5*(2*q+(r-p)*t+(2*p-5*q+4*r-s)*t*t+(3*q-p-3*r+s)*t**3)
                             for p, q, r, s in zip(a, b, c, d)))
    return out


def grow(ring, amount):
    """Offset along the outward normal of a counterclockwise ring."""
    out = []
    for i, p in enumerate(ring):
        a, b = ring[i-1], ring[(i+1) % len(ring)]
        dx, dy = b[0]-a[0], b[1]-a[1]
        d = hypot(dx, dy)
        out.append((p[0]+amount*dy/d, p[1]-amount*dx/d))
    return out


def pick(*key):
    """A stable value from 0 to 1 for a facade cell."""
    v = 17
    for k in key:
        v = (v*7919 + k*104729 + 1301) % 1000003
        v = (v*v + 12289) % 1000003
    return v/1000003


OUTLINE = spline(SKIN, 4)
PLAN = [p[:2] for p in OUTLINE]
PLACE = dict(name="ION Orchard and The Orchard Residences", at=[103.832, 1.30444], angle=152,
             group="attraction", view=[0, 25, 92, 17.25, 60, 172], detail=100,
             replace=[[tuple(round(c, 2) for c in p) for p in PLAN[::2]]],
             lot=dict(ground=[(-75, -19), (-40, -26), (30, -26), (50, -17), (55, 2), (55, 72), (45, 80), (-75, 80)],
                      surface="plaza"))

BRONZE = [metal(c) for c in ("77716d", "827c77", "6b6663", "8d8782")]
PANE = [glass(c) for c in ("3f4b52", "4d5b63", "35414a")]
SILVER = mirror("a9b4ba")
STEEL = metal("b4b9bb")
DARK = glass("252c31")
RIM = metal("9a9c9b")


def skin(m):
    rings = []
    for v, out in PROFILE if m.detail else PROFILE[:6]+PROFILE[7:]:
        flat = grow(PLAN, out)
        rings.append([(x, y, BASE+(p[2]-BASE)*v) for (x, y), p in zip(flat, OUTLINE)])
    n = len(PLAN)
    for j, (low, high) in enumerate(zip(rings, rings[1:])):
        for i in range(n):
            k = (i+1) % n
            x, y = low[i][:2]
            chance = pick(i, j)
            if 22 < x < 33 and y < 0 and 1 <= j <= 3:
                paint = display("5d6f7c")
            elif j < 3:
                paint = warm("8d8069") if chance < .09 else SILVER if chance > .86 else PANE[int(chance*30) % 3]
            elif j == 3 and chance < .4:
                paint = PANE[i % 3]
            else:
                paint = BRONZE[int(chance*40) % 4]
            m.quad(low[i], low[k], high[k], high[i], paint)
            if m.detail and j and (i+j) % 2 == 0:
                m.wire(low[i], high[k], .045, "4d4b49")
    lip = rings[-1]
    foot = rings[0]
    inner = grow(PLAN, -4.5)
    for i in range(n):
        k = (i+1) % n
        # Parapet seen from the garden, then the soffit over the pavement.
        m.quad((*lip[k][:2], DECK), (*lip[i][:2], DECK), lip[i], lip[k], BRONZE[2])
        if m.detail:
            m.quad((*inner[i], BASE), (*inner[k], BASE), foot[k], foot[i], "4b4947")
    m.cap([p[:2] for p in lip], DECK, turf("66804f"))

    # Recessed shopfronts. Some bays glow, in the same places at both scales.
    shops = inner[::2]
    m.prism(shops, 0, BASE, DARK, cap=False)
    for i, (a, b) in enumerate(edges(shops)):
        wall = m.wall(a, b)
        if wall.length < 3:
            continue
        if a[1] < 25 and pick(i, 91) < .5:
            wall.panel(wall.length/2, .5, wall.length*.62, 4.6, warm("d0a970"), .08)
        if m.detail:
            wall.box(0, 0, .35, .3, BASE, RIM)
            wall.panel(wall.length/2, 6.1, wall.length*.86, 1.1, metal("55514e"), .1)
    for y in range(6, 73, 11):
        m.column(51.6, y, 0, .6, BASE, STEEL, 8 if m.detail else 3, cap=False)


def seed(m):
    """The faceted glass volume between the two skin wings."""
    cols, rows = 26, 6
    def at(i, j):
        v = j/rows
        shift = .5*(j % 2)
        t = pi*(1.03+(i+shift)/cols*.94)
        k = 1+.16*sin(pi*(.12+.8*v))
        return (-7+27.5*k*cos(t), 17+16*k*sin(t), 7.2+27*v)
    for j in range(rows):
        for i in range(cols):
            a, b, c, d = at(i, j), at(i+1, j), at(i+1, j+1), at(i, j+1)
            pair = ((a, b, d), (b, c, d)) if j % 2 == 0 else ((a, b, c), (a, c, d))
            for s, face in enumerate(pair):
                r = pick(i, j, s, 5)
                m.tri(*face, warm("a7a27e") if r < .12 else SILVER if r > .84 else PANE[int(r*40) % 3])
                if m.detail:
                    m.wire(face[0], face[2], .05, "8d9293")
    # Close the gap between the top of the glass and the garden wall.
    head = [at(i, rows)[:2] for i in range(cols+1)]
    m.cap(head+[(24, 21), (-37, 21)], 34.2, metal("6d6865"))
    foot = [at(i, 0) for i in range(cols+1)]
    for i, (a, b) in enumerate(zip(foot, foot[1:])):
        c, d = ((-7+(p[0]+7)*.8, 17+(p[1]-17)*.8) for p in (a, b))
        if m.detail:
            m.quad((*c, 7.2), (*d, 7.2), b, a, "3d3b3a")
        m.quad((*c, 0), (*d, 0), (*d, 7.2), (*c, 7.2),
               warm("d9b47c") if i % 4 == 1 else DARK)


# Canopy stations: x, front y, front z, back y, back z.
CANOPY = [(-49, -4, 42, 0, 43.5), (-41, -12, 38.5, 2, 42.5), (-31, -18, 34, 9, 39),
          (-20, -21, 31, 15, 37), (-9, -23, 31.8, 17, 36.6), (1, -25, 30.6, 17, 36.6),
          (11, -27, 31.2, 14, 37), (20, -28, 32.4, 3, 37), (28, -26.5, 33.6, -11, 36.5),
          (34, -23, 34.4, -20, 35.2)]


def roof_point(x, v):
    for a, b in zip(CANOPY, CANOPY[1:]):
        if x <= b[0]:
            break
    t = (x-a[0])/(b[0]-a[0])
    _, y0, z0, y1, z1 = along(a, b, t)
    return x, y0+(y1-y0)*v, z0+(z1-z0)*v+1.7*sin(pi*v)


def canopy(m):
    nx, ny = (27, 7) if m.detail else (13, 3)
    grid = [[roof_point(-49+83*i/nx, j/ny) for j in range(ny+1)] for i in range(nx+1)]
    # Fritted and clear panes alternate. They read as solid from above.
    sheet, frit = glass("747d80"), glass("848b8c")
    for i in range(nx):
        for j in range(ny):
            m.quad(grid[i][j], grid[i+1][j], grid[i+1][j+1], grid[i][j+1],
                   frit if (i+j) % 2 else sheet)
            if m.detail:
                m.wire(grid[i][j], grid[i][j+1], .09, "8f9494")
                m.wire(grid[i][j], grid[i+1][j], .09, "8f9494")
                m.wire(grid[i][j], grid[i+1][j+1], .06, "8f9494")
    front = [row[0] for row in grid]
    m.rail(front, .42, RIM, 4 if m.detail else 3)
    if m.detail:
        m.rail([row[-1] for row in grid], .3, RIM, 3)

    for x, y in ((-10, -13), (14, -15)):
        n = 12 if m.detail else 6
        if m.detail:
            m.column(x, y, 0, 1.45, 4.2, STEEL, n, 1.55, cap=False)
        z = 4.2 if m.detail else 0
        m.column(x, y, z, 1.55, 20-z, STEEL, n, 1.05, cap=False)
        for dx, v in ((-8.5, .12), (8.5, .12), (-6.5, .7), (6.5, .7)):
            top = roof_point(x+dx, v)
            fork = along((x, y, 19.6), top, .58)
            m.beam((x, y, 19.6), fork, .85, STEEL, 7 if m.detail else 3, .55)
            for ex, ev in (((-3.4, 0), (3.2, .06), (0, .16)) if m.detail else ((0, 0),)):
                end = roof_point(x+dx+ex, max(0, v+ev-.04))
                end = (*end[:2], end[2]-.6)
                m.beam(fork, end, .46, STEEL, 5 if m.detail else 3, .28)
    for x, y in ((-36, -7), (-46, -2.5)):
        m.column(x, y, 0, 1.05, roof_point(x, .4)[2]-.5, STEEL, 10 if m.detail else 5, .9, cap=False)
    for x in (-24, 2, 22):
        m.light(x, -10, 7, 13, "ffd39b")


def station_dome(m):
    n, rows = (20, 5) if m.detail else (10, 2)
    def at(i, j):
        a, t = tau*i/n, pi*j/rows/2
        k = 1+.1*sin(pi*j/rows)
        return 2+8.2*cos(a)*cos(t)*k, -20.5+5.2*sin(a)*cos(t)*k, 5.2*sin(t)
    m.cap([at(i, 0)[:2] for i in range(n)], .1, "8b8a84")
    for j in range(rows):
        for i in range(n):
            a, b, c, d = at(i, j), at(i+1, j), at(i+1, j+1), at(i, j+1)
            if j < rows-1:
                m.quad(a, b, c, d, clear_glass("9fb8b5"))
            else:
                m.tri(a, b, c, clear_glass("9fb8b5"))
            if m.detail:
                m.wire(a, d, .07, "c4c9c8")
                m.wire(a, b, .05, "c4c9c8")
    m.light(2, -20.5, 2.5, 7, "ffe2b0")


def oval(x, y, a, b, n=28):
    """Rounded slab plan with a full, gently curved face."""
    e = .72
    def power(v):
        return abs(v)**e*(1 if v > 0 else -1)
    return [(x+a*power(cos(tau*(i+.5)/n)), y+b*power(sin(tau*(i+.5)/n))) for i in range(n)]


FLOORS = 47
STOREY = 3.55


def inside(p, slab):
    x, y, a, b = slab
    return abs((p[0]-x)/a)**2.78 + abs((p[1]-y)/b)**2.78 < .93


def tower(m):
    front, rear = (18.5, 38, 22, 10.5), (13.5, 50, 21.5, 10.5)
    for s, (slab, other, floors) in enumerate(((front, rear, FLOORS), (rear, front, FLOORS-3))):
        ring = oval(*slab)
        top = DECK+floors*STOREY
        m.prism(ring, DECK, top, glass("61747f"), cap="8b8f8f")
        open_edges = [i for i in range(len(ring))
                      if not inside(along(ring[i], ring[(i+1) % len(ring)], .5), other)]
        outer = grow(ring, .55)
        for f in range(1, floors+1):
            z = DECK+f*STOREY
            if not m.detail and f % 3:
                continue
            # Distant bands are fewer and deeper, so the face keeps its tone.
            low = z-(.42 if m.detail else .9)
            for i in open_edges:
                k = (i+1) % len(ring)
                m.quad((*outer[i], low), (*outer[k], low), (*outer[k], z), (*outer[i], z),
                       metal("b7bfc2") if m.detail else "76838b")
                if m.detail:
                    m.quad((*outer[i], z), (*outer[k], z), (*ring[k], z), (*ring[i], z), "9ba2a5")
        for i in open_edges:
            wall = m.wall(ring[i], ring[(i+1) % len(ring)])
            middle = s == 0 and abs(ring[i][0]-slab[0]) < 11 and ring[i][1] < slab[1]
            if middle:
                # Stacked balcony recesses on the Orchard Road face.
                wall.panel(wall.length/2, DECK+STOREY, wall.length*.66, (floors-2)*STOREY, DARK, .06)
            if m.detail:
                wall.panel(0, DECK, .16, floors*STOREY, metal("89969d"), .09)
            for f in range(1, floors-1):
                if pick(i, f, s, 33) < .065:
                    wall.panel(wall.length/2, DECK+f*STOREY+.3, wall.length*.6, 2.35, warm("9b927d"), .12)

        # The front screen sweeps up to the 218 m high point on the Paterson Road side.
        def crown(x):
            return (209.3+8.7*max(0, min(1, (x-slab[0]+slab[2])/(2*slab[2])))**1.25) if s == 0 else top+2.6
        for i, (a, b) in enumerate(edges(ring)):
            za, zb = crown(a[0]), crown(b[0])
            m.quad((*a, top), (*b, top), (*b, zb), (*a, za), glass("7e929d"))
            m.quad((*b, top), (*a, top), (*a, za), (*b, zb), "7b8588")
            if m.detail:
                m.beam((*a, za-.12), (*b, zb-.12), .12, STEEL, 3)
                for t in (0, .5):
                    x, y, h = along((*a, za), (*b, zb), t)
                    m.wire((x, y, top), (x, y, h), .09, "c4cbce")
    roof = DECK+FLOORS*STOREY
    m.box(18.5, 38, roof, 20, 8, 4.4, metal("a3a8a8"))
    m.box(11, 38, roof+4.4, 4, 4, 1.5, metal("8c9292"))
    m.beam((22, 38, roof+4.6), (31, 36, roof+6.2), .28, STEEL, 4)
    m.box(8, 53, DECK+(FLOORS-3)*STOREY, 12, 6, 2, metal("959b9b"))


def garden(m):
    z = DECK+.12
    pool = [(-12, 29), (-3, 25), (-1, 34), (-6, 43), (-14, 46), (-24, 43), (-29, 35), (-24, 28)]
    m.cap([p[:2] for p in spline([(*p, 0) for p in pool], 3 if m.detail else 1)], z+.1, water("49b8cb"))
    m.ellipsoid(-15, 41, z-1.6, 6, 4, 4.2, glass("536f80"), 12 if m.detail else 6, 6 if m.detail else 4)
    m.box(-47, 38, DECK, 15, 25, .14, pavers("b8ab95"), bottom=False)
    m.box(-22, 62, DECK, 34, 9, 3.6, "b9b6ab", bottom=False)
    m.box(-22, 62, DECK+3.6, 36, 10.5, .4, metal("8d918d"))
    m.box(-55, 62, DECK, 18, 24, .16, "6e8b63", bottom=False)
    m.box(-55, 62, DECK+.16, 10, 21, .06, "a4634c", bottom=False)
    if m.detail:
        for y in (55.5, 62, 68.5):
            m.box(-55, y, DECK+.22, 10, .12, .03, "ede8da", bottom=False)
    spots = [(-60, 14), (-51, 11), (-46, 18), (-40, 14), (-38, 24), (-33, 21), (-25, 22), (-6, 21),
             (3, 22), (8, 21), (20, 17), (28, 13), (29, 4), (36, 2), (43, 9), (46, 20), (45, 31),
             (47, 43), (45, 56), (38, 65), (24, 68), (10, 69), (-1, 52), (-62, 28), (-66, 44)]
    for i, (x, y) in enumerate(spots):
        m.tree(x, y, DECK, 7+i*7 % 5, "palm" if i in (6, 7) else "")


def plaza(m):
    for i in range(15):
        x = -44+i*6.1
        m.quad((x, -26, .07), (x+1.7, -26, .07), (x+1.7, -9, .07), (x, -9, .07), pavers("77736d"))


def build(m):
    skin(m)
    seed(m)
    canopy(m)
    station_dome(m)
    tower(m)
    garden(m)
    if m.detail:
        plaza(m)
