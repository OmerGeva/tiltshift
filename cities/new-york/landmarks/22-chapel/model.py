"""Pleated white tower, a long terrace wing and a dark sidewalk podium."""
from math import hypot
from art import brick, circle, glass, metal, rectangle, warm, window

# Survey corners turned onto the Chapel Street axis.
SITE = [(-40.23, -11.80), (17.81, -11.83), (17.81, -15.23), (44.75, -15.19),
        (31.55, 13.70), (-40.38, 13.70)]

PLACE = dict(name="22 Chapel Street", at=[-73.9857052, 40.697026], angle=-2.67,
             group="tower", detail=84, view=[6, 0, 34, 18.35, 58, -42],
             anchor=[21, 0, 75], replace=[SITE])

WHITE, SHADE, JOINT = "ece9e1", "d8d5cd", "cbc9c2"
PAVER, DARK = "cdc5b7", "4b4d50"
PANE, FRAME = glass("4c5f70"), metal("3a4149")
ROOMS = (window("d9b483"), warm("a99878"), window("c7ae8c"))

LOW, BASE, STOREY = 5.2, 9.0, 3.07


def level(n):
    """Floor level. The podium holds floors one and two."""
    return BASE + (n-3)*STOREY


ROOF, TOP = level(21), 74.07      # permit height 211 ft and survey roof 243 ft
EAST = [(34.2, -13.1), (36.1, -9.6), (36.5, -3.8), (36.1, .2), (33.6, 5.4), (31.9, 9.6)]
CROWN = [(21.6, -11.2), (32.6, -11.2), (34.1, -8.4), (34.3, -3.7), (33.9, -.5),
         (31.6, 4.4), (30.6, 7.2), (15.6, 7.2), (16.2, -2.7)]


def pleats(flip, out=.9):
    """Tower outline with folded bays that reverse between groups of floors."""
    ring = [(15.6, 9.6), (16.2, -2.7), (20.7, -13.1)]
    for (a, b), (c, d) in zip(EAST, EAST[1:]):
        k = out/hypot(c-a, d-b)
        nx, ny = (d-b)*k, (a-c)*k
        ring += [(a, b), (a+nx, b+ny)] if flip else [(a, b), (c+nx, d+ny)]
    return ring + [EAST[-1]]


def occupied(face, floor, bay):
    return (face*37 + floor*floor*11 + floor*5 + bay*23 + bay*bay*7) % 13 < 2


def opening(m, w, s, z, width, height, face, floor, bay):
    on = occupied(face, floor, bay)
    w.panel(s, z, width, height, ROOMS[(floor+bay) % 3] if on else PANE, .05)
    if m.detail:
        w.panel(s, z+height, width+.12, .14, FRAME, .075)
        w.panel(s, z-.11, width+.12, .11, SHADE, .09)
        if width > 1.5:
            w.panel(s-width*.16, z, .09, height, FRAME, .08)


def rows(m, w, face, first, last, bays):
    """Repeat irregular wide windows and slits. Bays give position and width."""
    for f in range(first, last+1):
        for k, (s, width) in enumerate(bays):
            x = s + (.28 if (f//3+k) % 2 else 0)
            if width/2 < x < w.length-width/2:
                opening(m, w, x, level(f)+.72, width, 1.78, face, f, k)
        if m.detail and f > first:
            w.panel(w.length/2, level(f)-.03, w.length, .09, JOINT, .06)


def parapet(m, ring, z, h, floor=PAVER, t=.42):
    """Thin raised rim with an inner face, a coping and a recessed deck."""
    n = len(ring)
    inner = []
    for i in range(n):
        (a, b), (c, d), (e, f) = ring[i-1], ring[i], ring[(i+1) % n]
        p, q = hypot(c-a, d-b), hypot(e-c, f-d)
        u, v = ((c-a)/p, (d-b)/p), ((e-c)/q, (f-d)/q)
        k = t/max(.35, 1+u[0]*v[0]+u[1]*v[1])
        inner.append((c-(u[1]+v[1])*k, d+(u[0]+v[0])*k))
    m.sides(ring, z, ring, z+h, WHITE)
    m.sides(inner[::-1], z, inner[::-1], z+h, SHADE)
    for i in range(n):
        j = (i+1) % n
        m.quad((*ring[i], z+h), (*ring[j], z+h), (*inner[j], z+h), (*inner[i], z+h), "f4f1e9")
    m.cap(inner, z+.02, floor)


def condensers(m, x, y, z, nx, ny, dx=1.9, dy=1.7):
    for i in range(nx):
        for j in range(ny):
            a, b = x+i*dx, y+j*dy
            m.box(a, b, z, 1.35, .85, 1.15, metal("c9cccb"), bottom=False)
            if m.detail:
                for s in (-.33, .33):
                    m.cap(circle(a+s, b, .27, 8), z+1.18, "4e565c")


def podium(m):
    m.prism(SITE, -3, LOW, brick("55565a"), PAVER)
    walls = m.walls(SITE)
    # Flatbush Avenue and Chapel Street shopfronts between dark brick piers.
    for i, n in ((3, 7), (4, 15)):
        w = walls[i]
        step = w.length/n
        for k in range(n):
            on = (k*5+i) % 7 < 2
            w.panel(step*(k+.5), .45, step*.72, 3.35, warm("a78a68") if on else glass("52616b"), .06)
            if m.detail:
                for s in (.32, .5, .68):
                    w.panel(step*(k+s), .45, .09, 3.35, FRAME, .1)
                w.panel(step*(k+.5), 3.05, step*.72, .1, FRAME, .11)
        w.panel(w.length/2, LOW-.4, w.length, .4, metal("6b6b6b"), .09)
    s = walls[4].length*.34
    walls[4].box(s, 3.65, 6.5, 2.1, .32, metal("3f4347"), 1.05)
    # Low planted edges of the second-floor terrace.
    for a, b, width, depth in ((10, 12.8, 38, .9), (-25, 12.8, 24, .9)):
        m.box(a, b, LOW, width, depth, .75, DARK, top="6e7d55", bottom=False)
    m.box(-3.6, -7.2, LOW, 23, 8.2, .12, "77736d", bottom=False)
    for k in range(4):
        m.column(-27.6+2.4*k, -4.8, LOW, .92, .55, "a89579", 12 if m.detail else 8, cap="77805c")
    if m.detail:
        for a in range(5):
            for b in range(2):
                m.box(-12.4+4.4*a, -5.2-3.7*b, LOW+.12, 1.6, .75, .16, "b0ada5", bottom=False)
        for a, b in ((39.4, -8.6), (40.2, -10.8), (39.6, -13), (37.7, -13.6)):
            m.column(a, b, LOW, .62, .55, "a89579", 10, cap="6f7d52")


def second(m, ring, inset, bay):
    """The recessed terrace floor below the white upper walls."""
    m.prism(inset, LOW, BASE, glass("566671"), cap=False)
    m.cap(ring[::-1], BASE-.02, SHADE)  # underside of the overhang
    for w in m.walls(ring):
        n = max(1, round(w.length/bay))
        for k in range(n):
            s = .4+(w.length-.8)*k/n
            m.box(*w.xy(s, -.42), LOW, .75, .75, BASE-LOW-.02, WHITE, w.angle, top=False, bottom=False)


def wing(m):
    x0, x1, y0, y1 = -32.2, 6.7, -2.3, 7.6
    top = level(13)
    # Shallow jogs in the south face line up with the long roof parapet.
    ring = [(x0, y0), (-16.4, y0), (-16.4, y0-.75), (-8.6, y0-.75), (-8.6, y0+.15),
            (-3.6, y0+.15), (-3.6, y0-.75), (3, y0-.75), (3, y0), (x1, y0), (x1, y1), (x0, y1)]
    second(m, rectangle((x0+x1)/2, 2.65, x1-x0, 9.9), rectangle((x0+x1)/2, 2.65, x1-x0-2.6, 7.3), 6.5)
    m.prism(ring, BASE, top, WHITE, cap=False)
    parapet(m, ring, top, 1.15)
    w = m.walls(ring)
    south = {0: ((1.6, .7), (4, 1.7), (6.5, .7), (9, 1.7), (11.6, .7), (14, 1.7)),
             2: ((1.5, 1.7), (3.8, .7), (6, 1.7)), 4: ((2.3, 1.7),),
             6: ((1.5, 1.7), (3.4, .7), (5, 1.4)), 8: ((1.7, 1.5),)}
    for i, bays in south.items():
        rows(m, w[i], i, 3, 12, bays)
    rows(m, w[11], 11, 3, 12, ((4.8, .8),))
    # Open gallery on Chapel Street: pale translucent guards below dark glazing.
    n, a, b = w[10], 1.2, w[10].length-3
    bays = 12
    step = (b-a)/bays
    for f in range(3, 13):
        z = level(f)
        n.panel((a+b)/2, z+1.65, b-a, 1.12, PANE, .05)
        n.panel((a+b)/2, z+.24, b-a, 1.38, "d3dad8", .13)
        for k in range(bays):
            if occupied(10, f, k):
                n.panel(a+step*(k+.5), z+1.65, step*.82, 1.12, ROOMS[k % 3], .075)
        if m.detail:
            for k in range(1, bays*2):
                n.panel(a+step*k/2, z+.24, .06, 1.38, "aeb8b7", .15)
    for k in range(bays+1):
        n.panel(a+step*k, BASE, .2, top-BASE, WHITE, .18)
    # Condensers in the western well, pergola seats on the common roof.
    m.box(-22.3, 2.5, top, .35, 9, 1.9, WHITE, bottom=False)
    m.box(-27.2, 6.05, top, 9.4, 2.1, 1.7, WHITE, top=PAVER, bottom=False)
    condensers(m, -30.8, -.9, top+.02, 5, 3, 1.85, 2)
    if m.detail:
        for k in range(3):
            m.box(-3.6+1.15*k, 2.2, top, .4, 6.2, .55, "b9a98f", bottom=False)
        for a, b in ((-17, 5.9), (-13.7, 5.9), (-11.2, 5.9), (-8.6, 5.9), (1.6, 5.7), (.9, .1)):
            m.box(a, b, top, 1.3, .8, .7, "55575a", bottom=False)
            m.box(a, b-1, top, .7, .6, .45, "7a6f61", bottom=False)


def tower(m):
    a, b = pleats(False), pleats(True)
    core = [(17, 8.2), (17.4, -2.6), (21.5, -11.8), (33.4, -11.8), (34.8, -9),
            (35.1, -3.8), (34.8, -.2), (32.4, 4.9), (31, 8.2)]
    base = [(15.6, 9.6), (16.2, -2.7), (20.7, -13.1)] + EAST
    second(m, base, core, 5.6)
    tiers = ((a, 3, 7), (b, 8, 13), (a, 14, 18))
    for g, (ring, first, last) in enumerate(tiers):
        lo, hi = level(first), level(last+1)
        m.prism(ring, lo, hi, WHITE, cap=False)
        if g:
            m.cap(ring[::-1], lo-.01, SHADE)
        if last < 18:
            m.cap(ring, hi-.03, "e2dfd7")
        w = m.walls(ring)
        rows(m, w[2], 22, first, last,
             ((1.5, .65), (3.5, 1.4), (6, .65), (8, .65), (10.1, 1.5), (12.2, .65)))
        for k in range(5):
            # Tier A folds outward at its north edge and tier B at its south edge.
            i = 3+2*k + (1 if ring is b else 0)
            face = w[i]
            wide = min(2.45, face.length-1)
            s = face.length*(.46 if (k+g) % 2 else .54)
            rows(m, face, 30+k, first, last, ((s, wide),) if face.length < 5 else
                 ((s-1.1, wide), (s+1.55, .65)))
        rows(m, w[-1], 40, first, last,
             ((1.6, 1.6), (4.1, .65), (6.4, 1.6), (8.8, .65), (11.2, 1.6), (14, .65)))
    main = level(19)
    parapet(m, a, main, .95)
    # Western shoulders step down toward the wing.
    mid = [(6.7, -2.8), (15.75, -2.8), (15.75, 7), (6.7, 7)]
    m.prism(mid, LOW, level(17), WHITE, cap=False)
    parapet(m, mid, level(17), 1.1)
    w = m.walls(mid)
    rows(m, w[0], 50, 3, 16, ((2, 1.4),))
    rows(m, w[2], 52, 3, 16, ((1.6, .8), (4, 1.6), (6.8, 1.6)))
    rows(m, w[3], 53, 13, 16, ((2.5, 1.6), (5.6, .65), (7.8, 1.6)))
    wedge = [(10.8, -2.75), (13.9, -11.6), (20.05, -11.6), (16.2, -2.75)]
    m.prism(wedge, LOW, level(18), WHITE, cap=False)
    parapet(m, wedge, level(18), 1)
    w = m.walls(wedge)
    rows(m, w[0], 60, 3, 17, ((2.4, 1.5), (5, .65), (7.4, 1.5)))
    rows(m, w[1], 61, 3, 17, ((1.4, .65), (3.5, 1.6)))
    # Two-storey crown behind a narrow perimeter terrace.
    m.prism(CROWN, main, ROOF-.9, WHITE, cap=False)
    parapet(m, CROWN, ROOF-.9, .9)
    for i, w in enumerate(m.walls(CROWN)):
        if i < 7 and w.length > 2.6:
            count = max(1, round(w.length/3))
            rows(m, w, 70+i, 19, 19, [(w.length*(k+.5)/count, 1.45) for k in range(count)])
            for k in range(count):
                opening(m, w, w.length*(k+.5)/count, level(20)+.45, 1.45, 1.6, 80+i, 20, k)
    # Tall elevator bulkhead, cooling plant and condenser rows.
    deck = ROOF-.88
    m.box(21.2, 1.1, deck, 9.6, 5.5, TOP-deck-.45, WHITE, top=False, bottom=False)
    parapet(m, rectangle(21.2, 1.1, 9.6, 5.5), TOP-.45, .45)
    m.box(25.2, -4.9, deck, 7.4, 5.8, 3.3, SHADE, top=PAVER, bottom=False)
    m.box(25.8, -5.4, deck+3.3, 4.3, 2.4, 1.9, metal("8d989b"), bottom=False)
    for s in (-1, 1):
        m.column(25.8+s, -5.4, deck+5.2, .78, .22, "3e474c", 12 if m.detail else 8)
    m.column(27.6, -3.1, deck+3.3, .5, 2.7, metal("aeb5b5"), 10 if m.detail else 6)
    condensers(m, 23.2, -9.6, deck, 4, 1, 1.75)
    condensers(m, 31.2, -8.2, deck, 1, 4, 1, 1.75)
    if m.detail:
        for z in range(3):
            m.box(21.2, 1.1, deck+2.6+2.6*z, 9.64, 5.54, .07, JOINT, top=False, bottom=False)
        m.rail([(27.2, 5.4, deck+2.1), (30, 5.4, deck+.1)], .09, metal("6d7679"), 4)
        for a, b in ((9, 4.8), (9.4, .2), (12.9, -.6)):
            m.box(a, b, level(17), 2, .9, .65, "5b5c5e", bottom=False)


def build(m):
    podium(m)
    wing(m)
    tower(m)
