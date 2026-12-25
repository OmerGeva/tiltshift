"""Iowa Memorial Union · University of Iowa, Iowa City.

Coordinates inside build() are the site survey's own east and north metres,
with Z in metres above 200 m elevation. place() then moves everything to the
anchor. This keeps each number directly comparable with the lidar returns.
"""
from math import hypot
from art import (Wall, ashlar, brick, curtain, edges, glass, masonry, metal,
                 pavers, standing_seam, warm)

AX, AY, GROUND = 48., 230., -2.05
PLACE = dict(name="Iowa Memorial Union", at=[-91.539+AX/83289.0428780355, 41.661+AY/111066.70542762357],
             angle=0, group="attraction", view=[4, 2, 6, 18.2, 54, -36], detail=62,
             anchor=[0, 0, 24], replace=[])

BRICK = brick("a4553f")
OLD = brick("96503d")
STONE = ashlar("d9ceb6")
TRIM = "ddd3bd"
ROOF = "62686b"
GRAVEL = "6f7270"
COPPER = standing_seam("8fb0a2")
SEAM = metal("7d9f92")
STEEL = metal("59636a")
DARK = [glass("3f5361"), glass("4a606d"), glass("364954")]
LIT = [warm("7c786a"), warm("71736d")]


def pane(i, j, k):
    """The same scattered occupied rooms at both detail levels."""
    n = (i*7919+j*104729+k*1299709+(i*j+3)*(k+5)*31) % 97
    return LIT[n % 2] if n < 21 else DARK[n % 3]


def inset(ring, d):
    """Miter each corner of a counterclockwise ring inward."""
    out = []
    n = len(ring)
    for i in range(n):
        (ax, ay), (bx, by), (cx, cy) = ring[i-1], ring[i], ring[(i+1) % n]
        u = hypot(bx-ax, by-ay)
        v = hypot(cx-bx, cy-by)
        p = (-(by-ay)/u, (bx-ax)/u)
        q = (-(cy-by)/v, (cx-bx)/v)
        k = 1+p[0]*q[0]+p[1]*q[1]
        out.append((bx+d*(p[0]+q[0])/k, by+d*(p[1]+q[1])/k))
    return out


def rect(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def block(m, ring, base, roof, top, skin, deck=ROOF, coping=TRIM, thick=.42):
    """Walls, a real parapet and a flat roof behind it."""
    m.sides(ring, base, ring, top, skin)
    if top-roof < .06:
        m.cap(ring, top, deck)
        return
    inner = inset(ring, thick)
    for (a, b), (c, d) in zip(edges(ring), edges(inner)):
        m.quad((*a, top), (*b, top), (*d, top), (*c, top), coping)
        m.quad((*d, roof), (*c, roof), (*c, top), (*d, top), skin)
    m.cap(inner, roof, deck)


def slab(m, x0, y0, x1, y1, z, top, paint, cap=None):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, paint, top=cap)


def opening(w, s, z, width, h, tint, lights=1, sill=True):
    """Limestone surround, dark pane and slim mullions."""
    if w.model.detail:
        w.panel(s, z-.15, width+.34, h+.3, TRIM, .05)
    w.panel(s, z, width, h, tint, .10)
    if w.model.detail:
        for i in range(1, lights):
            w.panel(s-width/2+width*i/lights, z, .09, h, "e4e2d8", .135)
        w.panel(s, z+h*.62, width, .08, "e4e2d8", .135)
        if sill:
            w.box(s, z-.2, width+.42, .2, .13, TRIM, .1)


def rows(w, seed, count, floors, z, rise, width, h, lights=2, start=0., stop=None, skip=()):
    stop = w.length if stop is None else stop
    for j in range(floors):
        for i in range(count):
            if i not in skip:
                opening(w, start+(stop-start)*(i+.5)/count, z+j*rise, width, h, pane(i, j, seed), lights)


def band(w, seed, start, stop, z=2.0, top=5.05, pitch=1.95):
    """The continuous limestone and glass strip under the brick storeys."""
    c, length = (start+stop)/2, stop-start
    w.box(c, z, length, .16, top-z, STONE, .08)
    n = max(1, round(length/pitch))
    for i in range(n):
        w.panel(start+length*(i+.5)/n, z+.28, length/n*.58, top-z-.6, pane(i, 5, seed), .20)
    if w.model.detail:
        w.box(c, z-.14, length, .34, .16, TRIM, .12)
        w.box(c, top, length, .3, .14, TRIM, .1)


def railing(m, path, z, h=1.05):
    for a, b in zip(path, path[1:]):
        w = Wall(m, a, b)
        for k in (.5, 1.):
            w.box(w.length/2, z+h*k-.05, w.length, .06, .06, STEEL)
        n = max(1, round(w.length/2.2))
        for i in range(n):
            w.box(w.length*i/n, z, .07, .07, h, STEEL)


def hotel(m):
    """1965 river wing and south bar, three brick storeys over a glazed floor."""
    plan = [(-1.5, 185.6), (56.4, 185.6), (56.4, 191.5), (38.9, 191.5), (38.9, 202.7), (18.9, 202.7),
            (18.9, 210), (28.5, 230.5), (28.1, 239.7), (17.5, 244.1), (1.9, 214.4), (1.9, 202.9), (-1.5, 202.9)]
    block(m, plan, -4.5, 15.42, 15.88, BRICK, GRAVEL)
    w = m.walls(plan)
    rows(w[0], 1, 12, 3, 5.95, 3.4, 1.55, 1.85, stop=46.6)
    band(w[0], 2, .4, 46.7)
    rows(w[12], 3, 3, 3, 5.95, 3.4, 2.2, 1.85)
    rows(w[10], 4, 3, 3, 5.95, 3.4, 1.55, 1.85)
    rows(w[9], 5, 9, 3, 5.95, 3.4, 1.55, 1.85)
    rows(w[6], 6, 5, 2, 9.35, 3.4, 1.55, 1.85)
    # Lower north end that meets the 1925 sun porch.
    cap = [(17.5, 244.1), (28.1, 239.7), (33, 237.5), (27.3, 251.7), (20.3, 251.7)]
    block(m, cap, -4, 12.17, 12.6, BRICK, GRAVEL)
    c = m.walls(cap)
    rows(c[4], 7, 2, 2, 5.95, 3.4, 1.55, 1.85)
    rows(c[3], 8, 2, 2, 5.95, 3.4, 1.4, 1.85)
    # Glazed ground floor facing the terrace, below a projecting slab.
    for k, (wall, a, b) in enumerate(((w[9], .2, w[9].length-.1), (c[4], .1, c[4].length-.1))):
        mid, length = (a+b)/2, b-a
        wall.box(mid, 4.22, length, 1.35, .4, STONE, .67)
        n = round(length/3.5)
        for i in range(n):
            s = a+length*(i+.5)/n
            wall.panel(s, 1.15, length/n*.88, 2.85, pane(i, 8, 11+k), .1)
            if m.detail:
                for t in (-.29, 0, .29):
                    wall.panel(s+t*length/n, 1.15, .08, 2.85, "e4e2d8", .14)
                wall.panel(s, 3.15, length/n*.88, .08, "e4e2d8", .15)
                wall.box(a+length*i/n, .87, .32, .32, 3.4, STONE, 1.05)
        for i in range(0, n, 2):
            m.light(*wall.xy(a+length*(i+.5)/n, 1.6), 3.9, 5, "ffc983")
    w[12].box(8.6, 4.22, 17.2, 1.1, .4, STONE, .55)
    # Rooftop stair, lift and stage enclosures.
    for ring, top in ((rect(8.1, 195.7, 18.9, 202.8), 20.37),
                      ([(24.2, 232.7), (30, 230.1), (31.5, 228.8), (40.2, 228.8), (40.2, 237.3), (33, 237.5), (28.1, 239.7)], 20.09)):
        block(m, ring, 5.6, top-.12, top, BRICK, ROOF, thick=.3)
    p = m.walls(rect(8.1, 195.7, 18.9, 202.8))
    opening(p[3], 2.2, 17.9, 2.3, 1.2, DARK[0], 2)
    stage = rect(38.7, 191.2, 64.6, 202.5)
    block(m, stage, 5, 20.29, 20.42, BRICK, ROOF, thick=.35)
    # Exhaust units that make the highest surveyed points.
    m.column(59.2, 194.9, 20.25, .85, 1.3, metal("aeb5b5"), 10 if m.detail else 6)
    slab(m, 32.9, 233.4, 34.3, 234.6, 19.9, 21.45, metal("aeb5b5"))
    slab(m, 39.3, 234, 40.1, 235, 19.9, 21.6, metal("aeb5b5"))
    slab(m, 38.75, 196.6, 39.3, 197.5, 20.2, 21.43, OLD)
    s = m.walls(stage)
    rows(s[0], 9, 6, 1, 17.7, 1, 1.7, .8, 3, 3, 23)
    opening(s[1], 7.6, 17.7, 1.8, .8, DARK[1], 3)


def south_entry(m):
    """Limestone stair bay and its glazed porch, as surveyed before demolition."""
    for x0, y0, x1, y1 in ((45.6, 184.7, 56.9, 185.5), (45.6, 185.5, 46.5, 191.2), (56.05, 185.5, 56.9, 191.2)):
        slab(m, x0, y0, x1, y1, -3, 16.7, STONE, TRIM)
    w = m.wall((45.6, 184.7), (56.9, 184.7))
    for j in range(4):
        w.panel(5.65, 3.7+j*2.85, 3.1, 2.25, pane(j, 2, 21), .06)
        w.panel(5.65, 5.95+j*2.85, 3.1, .6, "4b5658", .06)
        if m.detail:
            for t in (-1.55, -.52, .52, 1.55):
                w.box(5.65+t, 3.7+j*2.85, .13, .24, 2.85, TRIM, .1)
    if m.detail:
        for s in (.02, 3.3, 8., 11.28):
            w.panel(s if 1 < s < 11 else abs(s-.15), 3.2, .07, 12.9, "b9ad94", .025)
    # Porch: blank stone fascia on piers, with three glass pyramids.
    slab(m, 45.0, 177.4, 57.2, 184.7, 1.65, 2.45, STONE, "b9b3a4")
    v = m.wall((45, 177.4), (57.2, 177.4))
    e = m.wall((57.2, 177.4), (57.2, 184.7))
    h = m.wall((45, 184.7), (45, 177.4))
    for wall, n in ((v, 4), (e, 2), (h, 2)):
        for i in range(n+1):
            wall.box(.45+(wall.length-.9)*i/n, -2.5, .8, .8, 4.15, STONE, -.45)
    slab(m, 45.8, 178.4, 56.4, 184.7, -2.5, 1.65, curtain("647b82"))
    for i in range(3):
        x0, x1, y0, y1 = 45.55+i*3.7, 49.2+i*3.7, 177.8, 181.6
        a, b, c, d = [(*p, 2.52) for p in rect(x0, y0, x1, y1)]
        t = ((x0+x1)/2, (y0+y1)/2, 3.72)
        for p, q in ((a, b), (b, c), (c, d), (d, a)):
            m.tri(p, q, t, glass("7fa29e"))
            if m.detail:
                m.beam(p, t, .055, "b6cbc5", 4)
                m.beam(p, q, .06, "b6cbc5", 4)
    m.light(51, 176, 1.4, 6, "ffc983")


def south_east(m):
    """1955 and 1965 meeting-room block on the Jefferson and Madison corner."""
    plan = rect(56.9, 185, 95.6, 216.8)
    block(m, plan, -3, 12.12, 12.64, BRICK)
    s, e = m.walls(plan)[:2]
    rows(s, 31, 6, 2, 6.15, 3.45, 3.9, 1.85, 4, .5, 38.3)
    band(s, 32, .3, s.length)
    # Two pairs of wide rooms flank a tall stair window.
    for a, b, k in ((.6, 13.4, 33), (18.2, 31., 34)):
        rows(e, k, 2, 2, 6.15, 3.45, 4.1, 1.85, 4, a, b)
    e.panel(15.8, 1.2, 2.3, 10.4, STONE, .06)
    for j in range(3):
        e.panel(15.8, 1.7+3.4*j, 1.35, 2.65, pane(j, 3, 35), .11)
    band(e, 36, 0, 14.2)
    band(e, 37, 17.4, 23.4)
    if m.detail:
        # Raised planter bed beside the corner, blank and unlettered.
        slab(m, 60, 183.1, 94, 184.7, -2.5, -.05, STONE, "5c7f48")
        slab(m, 96, 185.5, 97.4, 198, -1.6, .35, STONE, "5c7f48")


def middle(m):
    """Ballroom, courts and service roofs. Mostly visible from above."""
    slab(m, 18.7, 202.5, 32.1, 231, -2, 5.63, BRICK, ROOF)
    block(m, rect(31.9, 202.4, 38.9, 229), -2, 8.93, 9.25, BRICK)
    block(m, [(33, 237.4), (50.9, 237.4), (50.9, 243.9), (37.5, 243.9), (33, 251.7), (27.3, 251.7)],
          -2, 8.89, 9.4, BRICK)
    slab(m, 38.8, 202.4, 50.9, 237.4, -2, 12.58, BRICK, ROOF)
    slab(m, 50.8, 202.4, 70.1, 243.8, -2, 13.61, BRICK, GRAVEL)
    slab(m, 64.5, 201.3, 84.6, 213, 11, 13.61, BRICK, GRAVEL)
    slab(m, 70, 237.3, 78.5, 243.9, -2, 12.36, BRICK, ROOF)
    # Long louvred plant room with a shallow single slope.
    a, b, c, d = rect(70, 212.9, 77.8, 237.4)
    m.quad((*a, 14.5), (*b, 15.7), (*c, 15.7), (*d, 14.5), STEEL)
    m.quad((*a, 11), (*b, 11), (*b, 15.7), (*a, 14.5), metal("8d9393"))
    m.quad((*c, 11), (*d, 11), (*d, 14.5), (*c, 15.7), metal("8d9393"))
    m.quad((*b, 11), (*c, 11), (*c, 15.7), (*b, 15.7), metal("8d9393"))
    m.quad((*d, 11), (*a, 11), (*a, 14.5), (*d, 14.5), metal("8d9393"))
    if m.detail:
        for i in range(12):
            slab(m, 77.8, 213.6+i*1.95, 77.9, 215+i*1.95, 14.4, 15.4, "5e696c")
        for x, y, z, w, h in ((22.5, 208.5, 5.63, 2.1, 2.1), (28.2, 214.5, 5.63, 1.6, 1.2), (35.3, 220, 8.93, 1.7, 1.3),
                              (73, 207, 13.61, 1.5, 1.1), (66, 233, 13.61, 1.4, .9), (39.5, 240.6, 8.89, 1.5, 1.3),
                              (45.2, 240.6, 8.89, 1.5, 1.7)):
            slab(m, x-w/2, y-w/2, x+w/2, y+w/2, z, z+h, metal("aeb5b5"))


def main_lounge(m):
    """1925 hall: a low copper roof over a faceted, arcaded sun porch."""
    porch = [(26.9, 251.4), (74, 251.4), (74, 278.7), (32.3, 278.7), (26.9, 265.3)]
    block(m, porch, -3.5, 5.52, 5.74, OLD, ROOF, thick=.55)
    block(m, rect(47, 278.6, 58.4, 283.4), -3, 5.2, 5.42, OLD, ROOF)
    west, north, facet = Wall(m, porch[4], porch[0]), Wall(m, porch[2], porch[3]), Wall(m, porch[3], porch[4])
    for k, (w, n, a, b) in enumerate(((west, 5, .9, 13.), (facet, 5, .9, 13.5), (north, 4, .9, 15.2), (north, 4, 27.3, 40.8))):
        for i in range(n):
            s = a+(b-a)*(i+.5)/n
            if m.detail:
                w.arch(s, 1.0, 2.02, 3.55, TRIM, .05, 8)
            w.arch(s, 1.15, 1.66, 3.2, pane(i, 1, 41+k), .10, 8 if m.detail else 4)
            if m.detail:
                w.panel(s, 1.15, .08, 3.15, "e4e2d8", .14)
                w.panel(s, 3.38, 1.6, .09, "e4e2d8", .14)
                w.box(s, 4.36, .34, .2, .42, TRIM, .1)
        w.box((a+b)/2, 4.92, b-a+1.7, .3, .26, STONE, .12)
        for s in (a-.45, b+.45):
            w.box(s, -3, .86, .2, 7.92, STONE, .1)
    n = m.wall((58.4, 283.4), (47, 283.4))
    rows(n, 46, 3, 1, 1.3, 1, 1.7, 2.6, 2)
    # Brick clerestory, blocking course and semi-octagonal copper roof.
    hall = [(73.9, 243.9), (73.9, 271.9), (36.8, 271.9), (33, 263.3), (33, 252.1), (37.6, 243.9)]
    m.sides(hall, 5, hall, 8.08, OLD)
    eave = inset(hall, .42)
    for (a, b), (c, d) in zip(edges(hall), edges(eave)):
        m.quad((*a, 8.08), (*b, 8.08), (*d, 8.08), (*c, 8.08), TRIM)
        m.quad((*d, 7.5), (*c, 7.5), (*c, 8.08), (*d, 8.08), TRIM)
    p, q = (40.3, 257.6, 11.9), (73.5, 257.6, 11.9)
    e = [(*v, 7.56) for v in eave]
    m.quad(e[1], e[2], p, q, COPPER)
    m.tri(e[2], e[3], p, COPPER)
    m.tri(e[3], e[4], p, COPPER)
    m.tri(e[4], e[5], p, COPPER)
    m.quad(e[5], e[0], q, p, COPPER)
    if m.detail:
        for v in e[2:]:
            m.beam(v, p, .09, SEAM, 4)
        m.beam(p, q, .11, SEAM, 5)
        for w in m.walls(hall)[1:4]:
            w.box(w.length/2, 7.4, w.length, .22, .24, TRIM, .1)
    # Four dark roof panels noted in the overhead view, flush on the slope.
    for x in (49.2, 57.4):
        for side in (-1, 1):
            z = [11.99-.3127*t for t in (.9, 7.1)]
            y = [257.6+side*t for t in (.9, 7.1)]
            pts = [(x, y[0], z[0]), (x+5, y[0], z[0]), (x+5, y[1], z[1]), (x, y[1], z[1])]
            m.quad(*pts[::side], "4c5759")
    # Cross gable and flat connection to the taller east range.
    slab(m, 73.8, 243.8, 78.6, 278.6, -3, 12.34, OLD, ROOF)
    y0, y1, x0, x1, yc = 250.7, 264.5, 73.7, 79.4, 257.6
    m.tri((x0, y1, 12.3), (x0, y0, 12.3), (x0, yc, 15.0), OLD)
    m.quad((x0, y0, 12.36), (x1, y0, 12.36), (x1, yc, 15.0), (x0, yc, 15.0), COPPER)
    m.quad((x1, y1, 12.36), (x0, y1, 12.36), (x0, yc, 15.0), (x1, yc, 15.0), COPPER)
    m.beam((x0, y0, 12.4), (x0, yc, 15.0), .17, TRIM, 4)
    m.beam((x0, yc, 15.0), (x0, y1, 12.4), .17, TRIM, 4)


def east_range(m):
    """1927 classical front on Madison Street."""
    plan = rect(78.4, 235.9, 95.9, 278)
    m.sides(plan, -3, plan, 14, OLD)
    ledge = rect(77.9, 235.7, 96.6, 278.7)
    m.prism(ledge, 13.95, 14.47, STONE, TRIM)
    attic = rect(79.2, 235.8, 95.8, 277.9)
    block(m, attic, 14.4, 14.98, 15.7, STONE, SEAM, thick=.45)
    roof = rect(80.8, 237.9, 94.0, 275.9)
    m.sides(roof, 14.9, roof, 16.35, SEAM)
    a, b, c, d = [(*p, 16.35) for p in roof]
    p, q = (87.4, 244.4, 19.88), (87.4, 269.4, 19.88)
    m.tri(a, b, p, COPPER)
    m.quad(b, c, q, p, COPPER)
    m.tri(c, d, q, COPPER)
    m.quad(d, a, p, q, COPPER)
    if m.detail:
        for u, v in ((a, p), (b, p), (c, q), (d, q), (p, q)):
            m.beam(u, v, .1, SEAM, 4)
    for y in (244.3, 270.3):
        slab(m, 87.0, y-.45, 88.1, y+.45, 18, 20.7, OLD, TRIM)
    east, north = m.wall((95.9, 235.9), (95.9, 278)), m.wall((95.9, 278), (78.4, 278))
    for k, (w, n) in enumerate(((east, 11), (north, 4))):
        L, step = w.length, (w.length-1.6)/n
        w.box(L/2, -3, L+.5, .28, 3.7, STONE, .12)
        w.box(L/2, 4.75, L+.6, .42, .5, STONE, .18)
        w.box(L/2, 12.75, L+.5, .5, 1.2, STONE, .2)
        for i in range(n+1):
            w.box(.8+step*i, 5.25, .74, .42, 7.5, STONE, .2)
            if m.detail:
                w.box(.8+step*i, 5.25, .98, .56, .4, TRIM, .25)
                w.box(.8+step*i, 12.35, .98, .56, .4, TRIM, .25)
        for i in range(n):
            s = .8+step*(i+.5)
            door = k == 0 and i in (5,)
            if not door:
                opening(w, s, 1.55, 1.45, 2.35, pane(i, 0, 51+k), 2)
            opening(w, s, 5.85, 1.7, 2.75, pane(i, 1, 51+k), 2)
            opening(w, s, 9.45, 1.7, 2.35, pane(i, 2, 51+k), 2)
            if m.detail:
                w.panel(s, 8.75, 1.75, .42, STONE, .07)
                w.box(s, 3.98, .36, .2, .5, TRIM, .1)
        if m.detail:
            # Horizontal joints of the banded brick base and small cornice blocks.
            for z in (1.35, 2.2, 3.05, 3.9):
                w.panel(L/2, z, L, .07, "71382d", .035)
            for i in range(round(L/1.15)):
                w.box((i+.5)*L/round(L/1.15), 13.66, .36, .5, .29, TRIM, .42)
    # Limestone portal with three plain openings and a sheltered landing.
    s = 21.05
    east.box(s, -2, 5.1, .5, 6.75, STONE, .25)
    for i in (-1, 0, 1):
        east.panel(s+i*1.25, .95, .85, 2.75, DARK[1] if i else LIT[0], .54)
    slab(m, 95.9, 254.2, 98.5, 259.6, -2.5, .8, STONE, "cbc2ae")
    for y in (254.0, 259.4):
        slab(m, 95.9, y, 98.7, y+.45, -2.5, 1.95, STONE, TRIM)
    if m.detail:
        for i in range(4):
            slab(m, 98.5+i*.32, 254.45, 98.82+i*.32, 259.4, -2.5, .54-i*.26, STONE)


def glass_entry(m):
    """The 2006 east infill: stone blade, canopy and bowed curtain wall."""
    slab(m, 77.7, 218.5, 95.5, 235.9, -2.5, 14.22, OLD, ROOF)
    slab(m, 77.7, 216.7, 90.1, 218.6, 11.5, 12.86, BRICK, ROOF)
    slab(m, 90, 216.8, 96.9, 218.5, -3, 15.53, STONE, TRIM)
    bow = [(95.4, 218.5), (97.7, 218.7), (98.3, 220.7), (98.5, 223.5), (98.3, 226.6), (97.7, 229.8),
           (96.8, 233), (95.6, 235.6)]
    outer = [(95.3, 218.5), (97.9, 218.5), (98.6, 220.6), (98.8, 223.5), (98.6, 226.7), (98., 229.9),
             (97.1, 233.2), (95.7, 235.7)]
    m.prism(bow, 5.0, 12.65, curtain("6d8f9c"), cap=False)
    m.prism(outer, 12.65, 13.05, metal("d6d5cc"), "c7c6be", bottom=True)
    m.prism(outer, 4.4, 4.82, metal("d6d5cc"), "c7c6be", bottom=True)
    slab(m, 95.3, 207.6, 98.2, 218.6, 4.4, 4.82, metal("d6d5cc"), "c7c6be")
    w = m.wall((95.5, 218.5), (95.5, 235.9))
    w.panel(8.7, .75, 16.6, 3.6, glass("40545f"), .06)
    # Occupied lobby bays, kept small beside the dark ground-floor glazing.
    for s in (3, 9.8, 14.):
        w.panel(s, .85, 1.6, 2.7, LIT[0], .1)
    south = m.wall((95.6, 208.6), (95.6, 216.8))
    south.panel(4.1, .9, 7.3, 3.4, glass("40545f"), .25)
    south.panel(4.1, 1.0, 1.9, 2.4, LIT[0], .29)
    slab(m, 95.6, 208.4, 97.3, 235.4, -2.5, .72, STONE, "cbc2ae")
    if m.detail:
        for a, b in zip(bow, bow[1:]):
            for z in (5.0, 7.55, 10.1, 12.55):
                m.beam((*a, z), (*b, z), .07, STEEL, 4)
            m.beam((*a, 5), (*a, 12.65), .08, STEEL, 4)
        for i in range(4):
            slab(m, 97.3+i*.34, 209.2, 97.64+i*.34, 216.6, -2.5, .5-i*.22, STONE)
        for i in range(1, 9):
            w.box(i*1.93, .75, .1, .16, 3.6, STEEL, .1)
        for i in range(5):
            south.box(.45+i*1.82, .9, .1, .16, 3.4, STEEL, .3)
        railing(m, [(97.2, 219.2), (97.2, 235.2)], .72)
    for y in (221, 226.5, 232):
        m.column(97, y, .7, .23, 3.7, STONE, 8 if m.detail else 5, cap=False)
    m.light(98.4, 213, 3.9, 6, "ffd092")
    m.light(98.4, 227, 3.9, 6, "ffd092")


def terrace(m):
    """River terrace, retaining wall and the single-storey service corner."""
    edge = [(32.6, 279.2), (24, 279.4), (19.6, 278), (16.6, 273.6), (14.5, 268), (13.4, 261), (12.9, 253),
            (12.4, 246), (10.2, 238.4), (5.6, 233.6), (-.6, 229.3), (-8, 224), (-16.5, 220), (-22.6, 215.8)]
    floor = edge+[(-22, 213.6), (2.2, 213.6), (18.5, 243), (28, 251), (30, 272)]
    m.prism(floor, -5, .89, BRICK, pavers("cbc4b5"))
    for a, b in zip(edge, edge[1:]):
        w = Wall(m, b, a)
        w.box(w.length/2, .88, w.length, .38, .27, STONE, -.15)
    # Ramp continuing down along the edge of the loading yard.
    path = [(-22.6, 215.8), (-27, 210.5), (-28.5, 205), (-28.7, 196), (-28.7, 185.5)]
    inner = [(-21.4, 214), (-25, 209.3), (-26.6, 204.6), (-26.8, 196), (-26.8, 185.5)]
    level = [.89, .45, -.6, -1.1, -1.75]
    for i in range(4):
        a, b, c, d = path[i], path[i+1], inner[i+1], inner[i]
        z0, z1 = level[i], level[i+1]
        m.quad((*a, z0), (*b, z1), (*c, z1), (*d, z0), pavers("c4beb0"))
        m.quad((*b, -5), (*a, -5), (*a, z0+.3), (*b, z1+.3), BRICK)
        m.quad((*d, -5), (*c, -5), (*c, z1+.3), (*d, z0+.3), BRICK)
    slab(m, -21.8, 205.3, -7.6, 213.8, -5, 1.0, BRICK, "9a9b96")
    block(m, rect(-7.7, 200.6, 2, 214.8), -5, 5.18, 5.6, BRICK)
    s = m.wall((-7.7, 214.8), (-7.7, 200.6))
    s.box(7.1, 4.7, 14.7, .3, .3, STONE, .12)
    slab(m, -6.4, 185.8, -1.4, 200.7, -5, 1.2, BRICK, "9a9b96")
    if m.detail:
        railing(m, edge[1:], 1.12, .85)
        for i in range(3):
            slab(m, -20.6+i*4.3, 205.2, -17.4+i*4.3, 205.32, -3.4, .1, metal("8e9695"))
    # Slim terrace lamps. The lit heads are visible at both scales.
    for x, y in ((17, 268), (15.4, 252), (7.4, 233), (-6.4, 222.6)):
        m.box(x, y, .89, .12, .12, 3.7, STEEL)
        m.light(x, y, 4.7, 7, "ffc27a", True)


def planting(m):
    """Surveyed canopies immediately around the walls."""
    m.tree(-.5, 260.5, -2.2, 12.6, "Quercus")
    for x, y in ((13.5, 176), (24.5, 176), (36.5, 176), (64, 176), (75, 176), (88.5, 176)):
        m.tree(x, y, -1.3, 3.8, "Malus")


def place(m):
    """Move survey coordinates to the anchor once every part is built."""
    def move(p):
        return p[0]-AX, p[1]-AY, p[2]-GROUND
    m.faces = [(move(a), move(b), move(c), tint) for a, b, c, tint in m.faces]
    m.lights = [(*move(v[:3]), *v[3:]) for v in m.lights]
    m.trees = [(*move(v[:3]), *v[3:]) for v in m.trees]


def build(m):
    for part in (terrace, middle, hotel, south_entry, south_east, main_lounge,
                 east_range, glass_entry, planting):
        part(m)
    place(m)
