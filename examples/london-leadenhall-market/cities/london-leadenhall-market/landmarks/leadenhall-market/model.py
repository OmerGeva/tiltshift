"""Leadenhall Market, City of London. Horace Jones, 1881.

The origin is under the lantern of the octagonal crossing. +Y runs up the
market from Gracechurch Street, +X towards Lime Street Passage. Entrances and
avenue axes follow the open lane ends in OS OpenMap Local. Heights, bays and
roof divisions are estimates.
"""
from math import cos, hypot, pi, sin, tau

from art import (ashlar, brass, brick, circle, clear_glass, edges, glass, metal,
                 setts, shingle, standing_seam, warm)

H = 3.3                         # half width of the avenues
P = 8.0                         # centre of the crossing to a flat side
EAVE, RIDGE = 8.7, 11.8         # avenue roofs
FRONT, BACK = -56.4, -48.0      # Gracechurch Street pavilions, on the OS street line
PLINTH = FRONT-.5              # steps, column bases and plinths
SOUTH, EAST = 28.2, 28.0        # Lime Street Passage and Leadenhall Place ends

# Shop ranges, counterclockwise. The crossing cuts a corner from each.
NORTH_WEST = [(-8.3, BACK), (-H, BACK), (-H, -P), (-P, -H), (-8.3, -H)]
SOUTH_WEST = [(H, BACK), (8.5, BACK), (8.5, -H), (P, -H), (H, -P)]
SOUTH_ROW = [(8.5, -8.6), (SOUTH, -8.6), (SOUTH, -H), (8.5, -H)]
ISLAND = [(P, H), (23.8, H), (23.8, 24.3), (7.7, 24.3), (H, P)]
NORTH_EAST = [(-8.6, H), (-P, H), (-H, P), (1.7, EAST), (-4.6, EAST), (-8.6, 13)]
OUTER_ROW = [(SOUTH, H), (32, H), (32, EAST), (SOUTH, EAST)]

SIDE = 8.7                      # outer face of the narrow pavilions

OUTLINE = [(-SIDE, PLINTH), (SIDE, PLINTH), (SIDE, BACK), (8.5, BACK), (8.5, -8.6), (SOUTH, -8.6),
           (SOUTH, H), (32, H), (32, EAST), (-4.6, EAST), (-8.6, 13), (-8.6, -H), (-8.3, BACK),
           (-SIDE, BACK)]
LOT = [(-9.5, FRONT-1), (9.5, FRONT-1), (9.5, -9.6), (29.2, -9.6), (29.2, 2.3), (33, 2.3),
       (33, 28.3), (-5.3, 28.3), (-9.6, 13.2), (-9.6, -4), (-9.3, BACK+1), (-9.5, BACK+1)]

PLACE = dict(name="Leadenhall Market", at=[-0.0834711, 51.5128], angle=-108,
             group="attraction", view=[2, -23, 7, 18.35, 50, 98], detail=70,
             replace=[OUTLINE], lot=dict(ground=LOT, surface="plaza"))

BRICK = brick("a0503f")
STONE = ashlar("e0d6c0")
WORN = ashlar("c6bba4")
SLATE = shingle("59606a")
SLATE2 = shingle("656a71")
LEAD = "bfc3c4"
CREAM = "ead9a8"
MAROON = "7a2430"
DEEP = "571a25"
GREEN = "21534b"
GOLD = brass("d0a13f")
IRON = metal("2f5a5c")
LOUVRE = glass("a9b2a4")
SKY = clear_glass("c9dfda")
RIB = "e6dfc3"
PANE = glass("3d4a50")
SHOP = warm("6a5a42")
ROOM = warm("5d5a50")
COBBLE = setts("8d867b")


def occupied(*key):
    n = 17
    for k in key:
        n = (n*31+int(round(k*7))+5) % 1009
    return n % 100


def slab(w, points, back, front, tint):
    """An upright shaped panel. Points (along, up) run round it from bottom left."""
    m = w.model
    s0 = sum(p[0] for p in points)/len(points)
    base = points[0][1]
    for (a, b), (c, d) in edges(points):
        m.tri(w.pt(s0, base, front), w.pt(a, b, front), w.pt(c, d, front), tint)
        m.tri(w.pt(s0, base, back), w.pt(c, d, back), w.pt(a, b, back), tint)
        m.quad(w.pt(a, b, front), w.pt(a, b, back), w.pt(c, d, back), w.pt(c, d, front), tint)


def gable(s, z, half, height):
    """A shaped gable: shoulders, scrolls and a small pediment."""
    right = [(half, 0), (half, .16), (.8*half, .24), (.68*half, .42), (.6*half, .66),
             (.48*half, .7), (.48*half, .8)]
    return ([(s-half, z)] + [(s+x, z+y*height) for x, y in right] + [(s, z+height)] +
            [(s-x, z+y*height) for x, y in right[::-1][:-1]])


def finial(m, x, y, z, h=1.1):
    m.column(x, y, z, .24, h*.45, WORN, 6, upper=.34)
    m.column(x, y, z+h*.45, .3, h*.55, WORN, 6, upper=0)


def strip(m, a, b, r, tint):
    """A lead flashing or roof rib. A filtered line carries it at a distance."""
    if m.detail:
        m.beam(a, b, r, tint, 3)
    else:
        m.wire(a, b, r, tint)


def lantern(m, x, y, z, drop):
    """A hanging market lamp, warm at night."""
    if m.detail:
        m.wire((x, y, z+.9), (x, y, z+drop), .03, DEEP)
        m.column(x, y, z, .16, .6, warm("f2c878"), 6, upper=.34)
        m.column(x, y, z+.6, .4, .3, DEEP, 6, upper=.05)
    m.light(x, y, z, 6.5, "ffc27a")


def hip(m, q, z, h, tint, inset=None):
    """Hipped slates over any four-sided plot. The long sides are q0-q1 and q2-q3."""
    a, b, c, d = q
    if hypot(b[0]-a[0], b[1]-a[1]) < hypot(c[0]-b[0], c[1]-b[1]):
        a, b, c, d = b, c, d, a
    near = ((a[0]+d[0])/2, (a[1]+d[1])/2)
    far = ((b[0]+c[0])/2, (b[1]+c[1])/2)
    length = hypot(far[0]-near[0], far[1]-near[1])
    half = min(hypot(a[0]-d[0], a[1]-d[1])/2, length*.42) if inset is None else inset
    t = half/length
    r0 = (near[0]+(far[0]-near[0])*t, near[1]+(far[1]-near[1])*t, z+h)
    r1 = (far[0]+(near[0]-far[0])*t, far[1]+(near[1]-far[1])*t, z+h)
    a, b, c, d = [(*p, z) for p in (a, b, c, d)]
    m.quad(a, b, r1, r0, tint)
    m.quad(c, d, r0, r1, tint)
    m.tri(b, c, r1, tint)
    m.tri(d, a, r0, tint)
    # Pale lead flashings draw the pattern of small roofs from above.
    for p, e in ((r0, r1), (a, r0), (d, r0), (b, r1), (c, r1)):
        if hypot(p[0]-e[0], p[1]-e[1]) > .3:
            strip(m, p, e, .1, LEAD)


def body(m, ring):
    m.prism(ring, 0, EAVE+.25, BRICK, cap=SLATE)


def arcade(m, a, b, seed):
    """Shops under a blank fascia, sash windows above, iron piers between."""
    w = m.wall(a, b)
    n = max(1, round(w.length/3.9))
    step = w.length/n
    w.panel(w.length/2, 0, w.length, .75, DEEP, .05)
    w.panel(w.length/2, .75, w.length, 3.0, GREEN, .05)
    w.box(w.length/2, 3.75, w.length, .34, .75, MAROON, .14)
    w.panel(w.length/2, 4.5, w.length, 3.4, CREAM, .05)
    w.box(w.length/2, 7.9, w.length, .5, .8, MAROON, .2)
    if m.detail:
        w.panel(w.length/2, 4.36, w.length, .08, GOLD, .33)
        w.panel(w.length/2, 8.48, w.length, .1, GOLD, .47)
    for i in range(n):
        s = (i+.5)*step
        open_ = occupied(seed, i) < 62
        up = occupied(seed+3, i) < 24
        w.panel(s, .8, step-.95, 2.75, SHOP if open_ else PANE, .09)
        if m.detail:
            w.panel(s, 2.75, step-.95, .1, GREEN, .12)
            for t in (-.17, .17):
                w.panel(s+t*step, .8, .09, 2.75, GREEN, .12)
        for t in (-.24, .24):
            if m.detail or up:
                w.panel(s+t*step, 5.05, 1.15, 2.2, ROOM if up else PANE, .1)
            if m.detail:
                w.panel(s+t*step, 6.1, 1.15, .07, CREAM, .13)
                w.panel(s+t*step, 4.86, 1.4, .14, MAROON, .14)
        if not m.detail and not up:
            w.panel(s, 5.05, step*.48+1.15, 2.2, PANE, .1)
    for i in range(n+1):
        s = min(max(i*step, .22), w.length-.22)
        if m.detail:
            w.panel(s, 0, .5, 1.2, MAROON, .2)
            w.box(s, 0, .42, .3, 7.9, CREAM, .1)
            w.panel(s, 6.9, .44, .5, GOLD, .27)
        elif i % 2 == 0:
            w.panel(s, 0, .5, 7.9, CREAM, .22)


def avenue(m, a, b, half, spacing=1.35, ridge=RIDGE):
    """A vaulted roof of louvres and glass, open to the walk below."""
    w = m.wall(a, b)
    L = w.length
    k = half/H
    rise = ridge-EAVE
    form = [(-half-.15, EAVE), (-2.25*k, EAVE+.62*rise), (0, ridge),
            (2.25*k, EAVE+.62*rise), (half+.15, EAVE)]
    # Positive depth is on the right of the walk.
    for i, ((u, z), (v, y)) in enumerate(zip(form, form[1:])):
        m.quad(w.pt(L, z, u), w.pt(L, y, v), w.pt(0, y, v), w.pt(0, z, u),
               SKY if i in (1, 2) else LOUVRE)
        if i in (0, 3):
            c = .12 if u < 0 else -.12   # a real gap between the two faces
            m.quad(w.pt(0, z, u+c), w.pt(0, y, v+c), w.pt(L, y, v+c), w.pt(L, z, u+c), RIB)
    n = max(2, round(L/(spacing if m.detail else spacing*1.5)))
    for i in range(n+1):
        for (u, z), (v, y) in zip(form, form[1:]):
            strip(m, w.pt(i*L/n, z, u), w.pt(i*L/n, y, v), .1, RIB)
    m.beam(w.pt(0, ridge, 0), w.pt(L, ridge, 0), .15, LEAD, 4)
    for u in (1, 3):
        strip(m, w.pt(0, form[u][1], form[u][0]), w.pt(L, form[u][1], form[u][0]), .12, LEAD)
    lamps = max(1, round(L/9))
    for i in range(lamps):
        lantern(m, *w.xy((i+.5)*L/lamps), 5.4, 5.2)


def portal(m, a, b, top=3.5):
    """An iron screen with a carved stone pediment. The fascia stays blank."""
    w = m.wall(a, b)
    L = w.length
    for s in (.3, L-.3):
        w.box(s, 0, .85, .85, 1.5, MAROON, -.1)
        m.column(*w.xy(s, -.1), 1.5, .32, 5.4, CREAM, 10 if m.detail else 6)
        w.box(s, 6.9, .85, .8, .5, GOLD, -.1)
        w.box(s, 7.4, .95, .9, 1.4, STONE, -.1)
    w.box(L/2, 7.4, L-.9, .5, .55, MAROON, -.1)
    w.box(L/2, 7.95, L-.4, .62, 1.0, STONE, -.1)
    w.box(L/2, 8.95, L+.9, .95, .28, WORN, -.1)
    slab(w, gable(L/2, 9.23, L*.44, top), -.35, .25, STONE)
    if m.detail:
        slab(w, [(L/2-1.2, 9.6), (L/2+1.2, 9.6), (L/2+.9, 10.7), (L/2, 11.3), (L/2-.9, 10.7)],
             .2, .36, WORN)
    finial(m, *w.xy(L/2, -.05), 9.2+top)
    for s in (.3, L-.3) if m.detail else ():
        finial(m, *w.xy(s, -.05), 9.23, 1.2)


def crossing(m):
    r = P/cos(pi/8)
    ring = circle(0, 0, r, 8, pi/8)
    inner = circle(0, 0, r-.45, 8, pi/8)
    for i, (a, b) in enumerate(edges(ring)):
        w = m.wall(a, b)
        # Deep drum above the avenue arches.
        for z, h, tint in ((8.7, .8, MAROON), (9.5, 2.5, STONE), (12, .5, CREAM)):
            m.quad(w.pt(0, z), w.pt(w.length, z), w.pt(w.length, z+h), w.pt(0, z+h), tint)
        v = m.wall(inner[(i+1) % 8], inner[i])
        m.quad(v.pt(0, 8.7), v.pt(v.length, 8.7), v.pt(v.length, 12.5), v.pt(0, 12.5), MAROON)
        w.panel(w.length/2, 9.75, w.length-1.2, 2.0, LOUVRE, .06)
        if m.detail:
            for t in range(1, 5):
                w.panel(.6+(w.length-1.2)*t/5, 9.75, .12, 2.0, CREAM, .1)
        # Giant cast-iron columns at each corner.
        x, y = circle(0, 0, r-.75, 8, pi/8)[i]
        if m.detail:
            m.column(x, y, 0, .6, 1.6, DEEP, 8)
        m.column(x, y, 1.6 if m.detail else 0, .4, 5.7 if m.detail else 7.3, CREAM, 10 if m.detail else 6, upper=.34, cap=False)
        m.column(x, y, 7.3, .38, .8, GOLD, 8 if m.detail else 6, upper=.62)
    m.sides(circle(0, 0, r+.35, 8, pi/8), 12.3, circle(0, 0, r+.35, 8, pi/8), 12.6, LEAD)
    # A glazed skirt, then slate up to the lantern.
    low, mid, up = (circle(0, 0, q, 8, pi/8) for q in (r+.35, r*.74, 1.75))
    m.sides(low, 12.6, mid, 14.05, SKY)
    m.sides(mid, 14.05, up, 17.1, SLATE)
    for a, b, c in zip(low, mid, up):
        strip(m, (*a, 12.6), (*b, 14.05), .12, LEAD)
        strip(m, (*b, 14.05), (*c, 17.1), .12, LEAD)
    for (a, b), (c, d) in zip(edges(low), edges(mid)):
        strip(m, (*c, 14.05), (*d, 14.05), .11, LEAD)
        if m.detail:
            for t in (.2, .4, .6, .8):
                m.beam((*[p+(q-p)*t for p, q in zip(a, b)], 12.62),
                       (*[p+(q-p)*t for p, q in zip(c, d)], 14.07), .06, RIB, 3)
    # Louvred lantern under a crown of iron spears.
    m.column(0, 0, 17.0, 1.7, 1.75, STONE, 8, upper=1.55, phase=pi/8)
    if m.detail:
        for i in range(8):
            a = tau*i/8
            x, y = 1.55*cos(a), 1.55*sin(a)
            m.box(x, y, 17.25, .1, .75, 1.2, PANE, a, bottom=False)
    m.column(0, 0, 18.75, 1.85, .22, LEAD, 8, phase=pi/8)
    crown = circle(0, 0, 1.68, 8, pi/8)
    for x, y in crown:
        m.beam((x, y, 18.9), (x, y, 21.0), .07 if m.detail else .1, IRON, 4, r2=.03)
        if m.detail:
            m.column(x, y, 20.55, .15, .45, GOLD, 4, upper=0)
    for z in ((19.15, 19.85) if m.detail else (19.6,)):
        m.edge(crown, z, .07, IRON, 3)
    lantern(m, 0, 0, 6.4, 9)
    m.light(0, 0, 13.3, 9, "ffcf90")


def roofs(m):
    z = EAVE+.25
    # Long, plain slates flank the main avenue.
    for x0, x1 in ((-8.3, -H-.15), (H+.15, 8.5)):
        cut = -28
        hip(m, [(x0, BACK), (x1, BACK), (x1, cut), (x0, cut)], z, 2.1, SLATE)
        hip(m, [(x0, cut), (x1, cut), (x1, -P-.6), (x0, -P-.6)], z, 2.1, SLATE2)
    # One small roof for each pair of units on the cross avenue.
    for i in range(4):
        x = 8.6+i*4.9
        hip(m, [(x, -8.6), (x+4.9, -8.6), (x+4.9, -H-.15), (x, -H-.15)], z, 2.0,
            SLATE2 if i % 2 else SLATE)
    hip(m, [(9, H+.15), (15.6, H+.15), (15.6, 13.2), (5.4, 13.2)], z, 3.1, SLATE)
    hip(m, [(16.8, H+.15), (23.65, H+.15), (23.65, 13.2), (16.8, 13.2)], z, 2.9, SLATE2)
    hip(m, [(6, 14.4), (13.6, 14.4), (13.6, 24.2), (7.9, 24.2)], z, 2.7, SLATE2)
    hip(m, [(14.2, 14.4), (23.65, 14.4), (23.65, 24.2), (14.2, 24.2)], z, 3.1, SLATE)
    m.box(16.2, 8.2, z, .9, 9.2, .5, LOUVRE)
    m.box(14.8, 13.8, z, 15.5, .8, .45, LOUVRE)
    for i in range(3):
        y0, y1 = 9+i*6.2, 9+(i+1)*6.2
        def left(y): return -8.5 if y < 13 else -8.6+(y-13)*4/15
        def right(y): return -H-.1+(y-P)*.25
        hip(m, [(left(y0), y0), (right(y0), y0), (right(y1), y1), (left(y1), y1)], z, 1.9,
            SLATE if i % 2 else SLATE2)
    hip(m, [(SOUTH+.1, H), (32, H), (32, 15.8), (SOUTH+.1, 15.8)], z, 1.7, SLATE)
    hip(m, [(SOUTH+.1, 15.8), (32, 15.8), (32, EAST), (SOUTH+.1, EAST)], z, 1.7, SLATE2)
    if m.detail:
        # Plant and stacks kept low between the ridges.
        m.box(11.2, 13.8, z+.4, 1.6, .7, .9, metal("8b9092"))
        m.box(19.5, 13.8, z+.4, 2.2, .7, .7, metal("9a9c98"))
    for x, y in ((-8, -20), (8.2, -34), (23, 13.8), (-8.1, 14.5)):
        m.box(x, y, z-.4, .8, 1.5, 3.1, BRICK)
        m.box(x, y, z+2.7, 1.0, 1.7, .25, STONE)


def outside(m, a, b, seed):
    """Red brick and Portland stone where a range meets the street."""
    w = m.wall(a, b)
    L = w.length
    w.box(L/2, 0, L, .24, .8, WORN)
    w.box(L/2, 4.1, L, .3, .45, STONE)
    w.box(L/2, 8.2, L+.1, .6, .75, STONE)
    n = max(1, round(L/2.8))
    for i in range(n):
        s = (i+.5)*L/n
        if m.detail:
            w.panel(s, 4.75, 1.65, 3.0, STONE, .06)
        w.panel(s, 5.0, 1.15, 2.4, ROOM if occupied(seed, i) < 30 else PANE, .11)
        w.panel(s, .95, 1.9, 2.8, GREEN, .06)
        w.panel(s, 1.2, 1.6, 2.3, SHOP if occupied(seed+9, i) < 50 else PANE, .11)
        if m.detail:
            w.panel(s, 6.15, 1.15, .08, CREAM, .14)
            w.panel(s, 5.0, .07, 2.4, CREAM, .14)


def pavilion(m, side):
    """One of the pair of narrow gabled houses on Gracechurch Street."""
    x0, x1 = sorted((side*3.75, side*SIDE))
    c, width = (x0+x1)/2, x1-x0
    ring = [(x0, FRONT), (x1, FRONT), (x1, BACK), (x0, BACK)]
    m.prism(ring, 0, 15.2, BRICK, cap=SLATE)
    a, b, d, e = ring
    # Steep slates run back from the gable.
    z, top = 15.2, 18.6
    g0, g1 = (c, FRONT+.3, top), (c, BACK, top)
    m.quad((*b, z), (*d, z), g1, g0, SLATE)
    m.quad((*e, z), (*a, z), g0, g1, SLATE)
    m.tri((*d, z), (*e, z), g1, BRICK)
    m.beam(g0, g1, .13, LEAD, 3)
    w = m.wall((x0, FRONT), (x1, FRONT))
    slab(w, gable(width/2, 15.2, width/2-.35, 4.6), -.4, .12, STONE)
    if m.detail:
        slab(w, gable(width/2, 15.6, width/2-1.1, 3.2), .1, .2, BRICK)
    w.panel(width/2, 15.75, 1.3, 1.7, PANE, .24)
    finial(m, *w.xy(width/2, -.1), 19.8, 1)
    for zz, h, out in ((0, .7, .3), (3.9, .8, .4), (7.75, .35, .3), (11.35, .35, .3), (14.8, .5, .6)):
        w.box(width/2, zz, width+(.2 if zz else 0), out, h, STONE if zz else DEEP, .02)
    # Shop, then three storeys of paired sashes.
    w.panel(width/2, .75, width-1.5, 3.0, GREEN, .06)
    w.panel(width/2, .95, width-1.9, 2.7, SHOP, .11)
    if m.detail:
        for t in (-.17, .17):
            w.panel(width/2+t*width, .95, .12, 2.7, GREEN, .15)
    for f, zz in enumerate((4.95, 8.45, 12.0)):
        for i, t in enumerate((-1.55, 0, 1.55)):
            on = occupied(f+side, i, 2) < 28
            w.panel(width/2+t, zz-.15, 1.3, 2.65, STONE, .06)
            w.panel(width/2+t, zz, .95, 2.3, ROOM if on else PANE, .11)
            if m.detail:
                w.panel(width/2+t, zz+1.1, .95, .08, CREAM, .14)
                w.panel(width/2+t, zz, .07, 2.3, CREAM, .14)
    for s in (.3, width-.3):
        w.box(s, .7, .55, .3, 14.1, STONE, .08)
    # A slim corner turret with a lead cap.
    x = side*(SIDE-.45)
    m.column(x, FRONT+.35, 15.3, .8, 3.4, STONE, 8)
    if m.detail:
        m.column(x, FRONT+.35, 18.7, .98, .25, WORN, 8)
    m.dome(x, FRONT+.35, 18.95, .82, 1.15, standing_seam("7d8a8b"), 8, 3 if m.detail else 2)
    m.beam((x, FRONT+.35, 20.0), (x, FRONT+.35, 21.0), .08, IRON, 4, r2=.03)
    # Side windows rise above the lower neighbours.
    v = m.wall((x1, FRONT), (x1, BACK)) if side > 0 else m.wall((x0, BACK), (x0, FRONT))
    for s in (2.2, 5.2):
        v.panel(s, 12, 1.1, 2.1, PANE, .06)
    m.box(c-side*1.6, BACK+.8-1.6, 15.3, 1.0, 1.4, 5.0, BRICK)
    m.box(c-side*1.6, BACK+.8-1.6, 20.3, 1.2, 1.6, .25, STONE)


def entrance(m):
    """The recessed double-height arch and wide shaped gable."""
    y = FRONT+.9
    w = m.wall((-3.75, y), (3.75, y))
    c, r = w.length/2, 3.0
    spring = 5.6
    n = 12 if m.detail else 8
    arc = [(c-r*cos(pi*i/n), spring+r*.86*sin(pi*i/n)) for i in range(n+1)]
    for out, flip in ((0, False), (-.7, True)):
        for (s, z), (t, q) in zip(arc, arc[1:]):
            p = [w.pt(s, z, out), w.pt(t, q, out), w.pt(t, 9, out), w.pt(s, 9, out)]
            m.quad(*(p[::-1] if flip else p), STONE)
    for (s, z), (t, q) in zip(arc, arc[1:]):
        m.quad(w.pt(s, z, 0), w.pt(s, z, -.7), w.pt(t, q, -.7), w.pt(t, q, 0), CREAM)
    for s in (.375, w.length-.375):
        w.box(s, 0, .75, .7, 9, STONE, -.35)
        m.column(*w.xy(s, .2), 0, .42, 1.4, MAROON, 8)
        m.column(*w.xy(s, .2), 1.4, .28, 5.0, CREAM, 8 if m.detail else 6)
        m.column(*w.xy(s, .2), 6.4, .28, .6, GOLD, 8 if m.detail else 6, upper=.48)
    # Upper room with a run of windows, above a blank fascia.
    m.box(0, y+1.6, 9, 7.5, 3.2, 4.1, BRICK, top=SLATE)
    w.box(c, 9, w.length, .35, .9, STONE, .1)
    w.panel(c, 9.15, w.length-1, .6, WORN, .3)
    for i in range(5):
        s = c+(i-2)*1.4
        w.panel(s, 10.1, 1.2, 2.5, STONE, .05)
        w.panel(s, 10.25, .9, 2.15, ROOM if i in (1, 4) else PANE, .1)
        if m.detail:
            w.panel(s, 11.3, .9, .07, CREAM, .13)
    w.box(c, 12.85, w.length, .6, .4, STONE, .1)
    slab(w, gable(c, 13.25, 3.7, 4.6), -.5, .15, STONE)
    if m.detail:
        slab(w, gable(c, 13.6, 2.5, 3.0), .12, .3, WORN)
    finial(m, *w.xy(c, -.15), 17.85, 1.2)


def ground(m):
    def flag(points):
        m.cap(points, .05, COBBLE)
    # Stone step across the front, under the plinths and columns.
    m.box(0, FRONT-.25, 0, 2*SIDE, .5, .12, WORN, bottom=False)
    flag([(-H, FRONT+.2), (H, FRONT+.2), (H, -P), (-H, -P)])
    flag(circle(0, 0, P/cos(pi/8), 8, pi/8))
    flag([(P, -H), (SOUTH, -H), (SOUTH, H), (P, H)])
    flag([(-H, P), (H, P), (8.4, EAST), (1.7, EAST)])
    flag([(23.8, H), (SOUTH, H), (SOUTH, EAST), (23.8, EAST)])
    flag([(7.7, 24.3), (23.8, 24.3), (23.8, EAST), (8.4, EAST)])


def build(m):
    ground(m)
    for ring in (NORTH_WEST, SOUTH_WEST, SOUTH_ROW, ISLAND, NORTH_EAST, OUTER_ROW):
        body(m, ring)
    # The link needs an outer wall. Everything else already has a range behind it.
    m.box(16.1, EAST-.15, 0, 15.4, .3, EAVE+.25, BRICK)

    faces = [((-H, BACK), (-H, -P)), ((H, -P), (H, BACK)),
             ((-H, -P), (-P, -H)), ((P, -H), (H, -P)), ((H, P), (P, H)), ((-P, H), (-H, P)),
             ((SOUTH, -H), (P, -H)), ((P, H), (23.8, H)), ((7.7, 24.3), (H, P)),
             ((-H, P), (1.7, EAST)), ((23.8, H), (23.8, 24.3)), ((23.8, 24.3), (7.7, 24.3)),
             ((SOUTH, EAST), (SOUTH, H)), ((8.4, EAST-.3), (23.8, EAST-.3))]
    for i, (a, b) in enumerate(faces):
        arcade(m, a, b, i*5)

    avenue(m, (0, BACK-4), (0, -P), H)
    avenue(m, (P, 0), (SOUTH-.3, 0), H)
    avenue(m, (.0, P), (5.05, EAST-.3), H)
    avenue(m, (26, H+.2), (26, EAST), 2.2, ridge=11)
    avenue(m, (8.2, 26.15), (23.7, 26.15), 1.85, ridge=10.7)
    roofs(m)
    crossing(m)

    portal(m, (-8.75, 3.6), (-8.75, -3.6))
    portal(m, (SOUTH, -3.5), (SOUTH, 3.5))
    portal(m, (8.7, EAST), (1.4, EAST))
    outside(m, (SOUTH, -8.6), (SOUTH, -3.9), 4)
    outside(m, (1.2, EAST), (-4.6, EAST), 8)
    outside(m, (32, EAST), (8.9, EAST), 13)
    outside(m, (32, H), (32, EAST), 21)
    outside(m, (SOUTH+.7, H), (32, H), 25)
    for side in (-1, 1):
        pavilion(m, side)
    entrance(m)
    m.light(0, FRONT-.3, 4.5, 9, "ffc98a")
    m.light(-9.6, 0, 4.5, 7, "ffc98a")
    m.light(SOUTH+.8, 0, 4.5, 7, "ffc98a")
    m.light(5, EAST+.8, 4.5, 7, "ffc98a")
