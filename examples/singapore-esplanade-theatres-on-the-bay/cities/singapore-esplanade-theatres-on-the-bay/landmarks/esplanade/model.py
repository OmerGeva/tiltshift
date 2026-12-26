"""Esplanade – Theatres on the Bay, 1 Esplanade Drive, Singapore.

Two shaded shells over a rose stone mall, a slate foyer and the bay stage.
The model frame looks down with the bay at lower right. Every size is a rounded
estimate. The Wikidata point is taken as the midpoint between the two halls.
"""
from math import atan2, cos, hypot, pi, sin, tau
from art import (along, ashlar, circle, edges, glass, metal, pavers, standing_seam,
                 warm)

SHADE = "cfc8b5"
SHADE2 = metal("b9b29f")
SHELL = glass("45605f")
SOFT = "a9a999"
RIM = "dedcd4"
DULL = metal("8f9a92")
TEAL = glass("6f9a98")
DARK = glass("33434a")
ROSE = ashlar("b98f7f")
BAND = ashlar("d3b7a6")
SLATE = standing_seam("6d7780")
SLATE2 = standing_seam("7d8790")
TERRACE = pavers("cbbfae")
PLAZA = pavers("c4b5a3")
LAWN = "6f8f54"
SAIL = "e6e6e2"
WARM = warm("ffcb8c")

EAVE, CREST, DECK = 15.5, 40., 12.5

# x, y, half length, half width, axis, cells along, cells across
HALLS = [(-24, 48, 56, 34.5, -.48, 36, 26), (24, -48, 50, 34.5, 1.2, 32, 26)]

MALL = [(107, 26), (108, 31), (127, 51), (84, 87), (78, 79), (69, 84), (62, 86), (55, 87),
        (48, 86), (41, 84), (34, 81), (29, 76), (24, 71), (21, 64), (19, 57), (18, 50),
        (19, 43), (21, 36), (24, 29), (29, 24), (34, 19), (39, 17), (34, -6), (60, -14),
        (84, -10), (74, 14), (80, 12), (85, 11), (91, 12), (83, 19), (77, 21), (74, 24),
        (71, 27), (70, 31), (69, 35), (70, 39), (71, 43), (74, 46), (77, 49), (81, 50),
        (85, 51), (89, 50), (93, 49), (96, 46), (99, 43), (100, 39), (101, 32)]
STAGE = (131, -13)


def plan(hall, a, k=1., out=0.):
    """A rounded rectangle, slightly broader at its first end."""
    x, y, l, w, turn, *_ = hall
    c, s = cos(a), sin(a)
    r = (abs(c/l)**2.5+abs(s/w)**2.5)**-.4
    u, v = c*(r*k+out), s*(r*k+out)
    v *= 1-.13*u/l
    return x+u*cos(turn)-v*sin(turn), y+u*sin(turn)+v*cos(turn), u/l


def rim(hall, k=1., out=0., n=32):
    return [plan(hall, tau*i/n, k, out)[:2] for i in range(n)]


def skin(hall, u, v):
    # A square net wrapped over the shell, with no pole at its top.
    x, y = u*(1-v*v/2)**.5, v*(1-u*u/2)**.5
    r = min(1, hypot(x, y))
    px, py, t = plan(hall, atan2(y, x), sin(r*pi/2)**.92)
    return px, py, EAVE+(CREST-EAVE)*max(0, cos(r*pi/2))**.82*(1-.09*t)


def cell(hall, i, j, nu, nv):
    return [skin(hall, 2*a/nu-1, 2*b/nv-1) for a, b in
            ((i, j), (i+1, j), (i+1, j+1), (i, j+1))]


def normal(q):
    p, r = [q[2][k]-q[0][k] for k in range(3)], [q[3][k]-q[1][k] for k in range(3)]
    n = (p[1]*r[2]-p[2]*r[1], p[2]*r[0]-p[0]*r[2], p[0]*r[1]-p[1]*r[0])
    d = hypot(*n) or 1
    return [v/d for v in n]


def move(p, n, d):
    return tuple(a+b*d for a, b in zip(p, n))


def shell(m, hall, h):
    *_, nu, nv = hall
    for i in range(nu//2):
        for j in range(nv//2):
            q = cell(hall, i, j, nu//2, nv//2)
            if m.detail:
                n = normal(q)
                m.quad(*[move(p, n, -.35) for p in q], SHELL)
            else:
                m.tri(q[0], q[1], q[2], SOFT)
                m.tri(q[0], q[2], q[3], DULL)
    for i in range(nu):
        for j in range(nv):
            q = cell(hall, i, j, nu, nv)
            n = normal(q)
            low = min(p[2] for p in q)
            # Few rooms show through. The same panes glow at both scales.
            if low < 27 and (i*17+j*29+h*7+i*j) % 23 == 0:
                m.quad(*[move(p, n, .12) for p in q], WARM)
            if not m.detail:
                continue
            # Each folded shade hangs from its two higher edges and opens below.
            top = max(range(4), key=lambda k: q[k][2])
            a, b, c, d = (q[(top+k) % 4] for k in range(4))
            tip = move(tuple(b[k]*.23+d[k]*.23+c[k]*.44+a[k]*.1 for k in range(3)), n,
                       .5+.95*(1-n[2]))
            m.tri(a, b, tip, SHADE)
            m.tri(d, a, tip, SHADE2)


def band(m, low, z, high, top, paint):
    for (a, b), (c, d) in zip(edges(low), edges(high)):
        m.quad((*a, z), (*b, z), (*d, top), (*c, top), paint)


def hall(m, h):
    hall = HALLS[h]
    n = 48 if m.detail else 32
    inner, outer = rim(hall, 1, -.4, n), rim(hall, 1, 1.9, n)
    band(m, rim(hall, .95, 0, n), 13.5, outer, EAVE-.7, RIM)
    band(m, outer, EAVE-.7, outer, EAVE-.1, RIM)
    band(m, outer, EAVE-.1, inner, EAVE+.5, RIM)
    shell(m, hall, h)
    foot, head = rim(hall, .87, 0, 48), rim(hall, .94, 0, 48)
    for i, ((a, b), (c, d)) in enumerate(zip(edges(foot), edges(head))):
        m.quad((*a, 0), (*b, 0), (*d, 13.6), (*c, 13.6), TEAL)
        if (i*11+h*5) % 7 < 2:
            # A single lit bay on one foyer floor.
            z = 1+4.2*((i+h) % 3)
            t = [along(a, c, k/13.6) for k in (z, z+2.7)]
            s = [along(b, d, k/13.6) for k in (z, z+2.7)]
            x, y = (b[1]-a[1])/6, (a[0]-b[0])/6
            f = .22/max(.1, hypot(x, y))
            x, y = x*f, y*f
            m.quad((t[0][0]+x, t[0][1]+y, z), (s[0][0]+x, s[0][1]+y, z),
                   (s[1][0]+x, s[1][1]+y, z+2.7), (t[1][0]+x, t[1][1]+y, z+2.7), WARM)
    # Paired raking struts stand under the open side of each rim.
    first, last = ((.27, 1.22) if h == 0 else (.42, 1.02))
    count = 13 if h == 0 else 11
    for i in range(count):
        a = tau*(first+(last-first)*i/(count-1))
        p = plan(hall, a, 1, -1.5)[:2]
        m.beam((*p, 0), (*p, 6), .55, RIM, 5 if m.detail else 3)
        for s in (-1, 1):
            q = plan(hall, a+s*.085, 1, .3)[:2]
            m.beam((*p, 5.8), (*q, EAVE-.8), .42, RIM, 5 if m.detail else 3)


def foyer(m):
    """A fan of slate folds rising into the gap between the halls."""
    arc = [(-46, 20), (-43.5, 8), (-41, -4), (-37, -16), (-31.5, -27), (-24, -38), (-13, -51)]
    inner = [(-22, 23), (-11, 16), (0, 9), (9, 2), (12, -8), (10, -18), (4, -30)]
    for i in range(6):
        a, b, c, d = arc[i], arc[i+1], inner[i+1], inner[i]
        lift = .55*(i % 3)
        z, top = 8.6+lift, 12.4+lift
        m.quad((*a, z), (*b, z), (*c, top), (*d, top), (SLATE, SLATE2)[i % 2])
        m.quad((*a, z-.6), (*b, z-.6), (*b, z), (*a, z), RIM)
        for p, q in ((a, d), (c, b)):
            m.quad((*p, z-.7 if p is a else top-.7), (*q, top-.7 if q is d else z-.7),
                   (*q, top if q is d else z), (*p, z if p is a else top), RIM)
        k, l = along(a, d, .13), along(b, c, .13)
        m.quad((*k, 0), (*l, 0), (*l, z), (*k, z), DARK)
        wall = m.wall(k, l)
        for j in range(4):
            if (i*3+j*5) % 4 == 0:
                wall.panel(wall.length*(j+.5)/4, .5, wall.length*.2, 4.4, WARM, .1)
            if m.detail:
                wall.panel(wall.length*j/4, .2, .28, z-.5, RIM, .13)


def mall(m):
    # The upper foyer meets the terrace between the two halls.
    m.prism([(-2, 13), (4, -30), (30, -14), (36, -8), (42, 18), (30, 24)], 0, 12.3, DARK, TERRACE)
    m.prism(MALL, 0, DECK, ROSE, TERRACE)
    for i, (a, b) in enumerate(edges(MALL)):
        w = m.wall(a, b)
        if 17 < i < 22:
            continue  # inside the shells
        yard = 28 <= i or i == 27
        m.quad(w.pt(0, DECK-1.1, .12), w.pt(w.length, DECK-1.1, .12),
               w.pt(w.length, DECK+.9, .12), w.pt(0, DECK+.9, .12), BAND)
        m.quad(w.pt(w.length, DECK, -.35), w.pt(0, DECK, -.35),
               w.pt(0, DECK+.9, -.35), w.pt(w.length, DECK+.9, -.35), BAND)
        m.quad(w.pt(0, DECK+.9, .12), w.pt(w.length, DECK+.9, .12),
               w.pt(w.length, DECK+.9, -.35), w.pt(0, DECK+.9, -.35), BAND)
        bays = max(1, round(w.length/(4.4 if yard else 4)))
        step = w.length/bays
        for floor in range(3):
            z = 1+3.7*floor
            if not m.detail:
                w.panel(w.length/2, z, w.length*.86, 2.1, DARK, .08)
            for j in range(bays):
                on = (i*13+j*7+floor*5+i*j) % 11 < (3 if yard or floor == 0 else 2)
                if on:
                    w.panel(step*(j+.5), z, step*.55, 2.1, WARM, .14)
                elif m.detail:
                    w.panel(step*(j+.5), z, step*.55, 2.1, DARK, .1)
    # Raised studio drum and pavilion, with plain rose stone walls.
    n = 32 if m.detail else 16
    for x, y, r, top, cap in ((47, 56, 16.5, 17.2, "b9b6ae"), (68, -28, 25, 11, "8f8a83")):
        m.prism(circle(x, y, r, n), 0 if r > 20 else DECK, top, ROSE, cap)
        m.prism(circle(x, y, r+.35, n), top-.9, top+.5, BAND, cap)
    # Slate lens over the library side of the quay.
    ring = circle(66, -28, 21, n)
    m.prism(circle(66, -28, 19.5, n), 11.5, 14, DARK, cap=False)
    m.prism(ring, 14, 14.6, RIM, cap=False, bottom=True)
    for a, b in edges(ring):
        m.tri((*a, 14.6), (*b, 14.6), (66, -28, 16.4), SLATE)
    for i, (a, b) in enumerate(edges(circle(68, -28, 25, 16))):
        w = m.wall(a, b)
        if b[0] < 52:
            continue
        for z in (1.4, 6):
            w.panel(w.length/2, z, w.length*.7, 2.4,
                    WARM if (i*5+int(z)) % 6 == 0 else DARK, .45)
    # Sloping porch along Raffles Avenue.
    k = 9 if m.detail else 6
    arcs = [[(55+r*cos(pi*(.27+.48*i/k)), 50+r*sin(pi*(.27+.48*i/k))) for i in range(k+1)]
            for r in (37.2, 49)]
    for i in range(k):
        a, b, c, d = arcs[0][i], arcs[0][i+1], arcs[1][i+1], arcs[1][i]
        m.quad((*d, 5.6), (*c, 5.6), (*b, 8.4), (*a, 8.4), SLATE)
        m.quad((*d, 5), (*c, 5), (*c, 5.6), (*d, 5.6), RIM)
        m.quad((*a, 7.8), (*b, 7.8), (*c, 5), (*d, 5), RIM)
        m.beam((*along(a, d, .88), 0), (*along(a, d, .88), 5.3), .22, RIM, 4)
    # Pergola on the northern block and compact plant enclosures.
    a = atan2(51-87, 127-84)
    m.box(101.5, 64, DECK+3, 52, 7, .45, "b98472", a)
    if m.detail:
        for i in range(9):
            for s in (-2.8, 2.8):
                t = -24+6*i
                m.box(101.5+t*cos(a)-s*sin(a), 64+t*sin(a)+s*cos(a), DECK, .5, .5, 3,
                      BAND, a, bottom=False)
        for x, y in ((41, 60), (52, 57)):
            m.box(x, y, 17.4, 4, 2.6, 1.3, metal("c8c8c2"), a, bottom=False)
    for i, (x, y) in enumerate(((80, 74), (83, 69), (86, 64))):
        m.box(x, y, DECK, 7, 3.6, 2.4, metal("a9adac"), a, bottom=False)
    # Roof garden between the halls and the courtyard.
    m.prism(circle(55, 21, 12, 16), DECK, DECK+.4, LAWN)
    m.prism(circle(54, 21, 4.5, 12), DECK+.4, DECK+.8, "91a66a")
    for x, y, h in ((47, 25, 6), (60, 28, 6.5), (63, 16, 5.5), (50, 13, 6), (58, 9, 5), (69, 2, 5)):
        m.tree(x, y, DECK+.4, h)


def bay_stage(m):
    x, y = STAGE
    m.prism(circle(x, y, 27, 32 if m.detail else 20), 0, .8, pavers("b9b1a6"))
    n = 28 if m.detail else 16
    for r, z in ((21, 1.5), (17.5, .85)):
        pts = [(x+r*cos(tau*(.22+.36*i/n)), y+r*sin(tau*(.22+.36*i/n))) for i in range(n+1)]
        ins = [(x+(r-3.5)*cos(tau*(.22+.36*i/n)), y+(r-3.5)*sin(tau*(.22+.36*i/n)))
               for i in range(n+1)]
        for a, b, c, d in zip(pts, pts[1:], ins[1:], ins):
            m.quad((*d, z+.5), (*a, z+.5), (*b, z+.5), (*c, z+.5), BAND)
            m.quad((*c, .8), (*d, .8), (*d, z+.5), (*c, z+.5), BAND)
            m.quad((*a, .8), (*b, .8), (*b, z+.5), (*a, z+.5), BAND)

    # Two stretched white sails, a broad landward fan and a low stage shell.
    def sail(start, end, back, front, high, dip, tipz, nu, nv):
        def at(i, j):
            t, s = i/nu, j/nv
            a = start+(end-start)*t
            r = back+(front-back)*s
            wave = abs(sin(4*pi*t))
            z = high+(tipz-high)*s-dip*sin(pi*s)-1.6*wave*(1-s)
            return x+4+(r-1.2*wave*(1-s))*cos(a), y-3+r*sin(a), z
        for i in range(nu):
            for j in range(nv):
                q = at(i, j), at(i+1, j), at(i+1, j+1), at(i, j+1)
                m.quad(*q, SAIL)
                m.quad(*q[::-1], SAIL)
        return [at(round(nu*k/4), 0) for k in range(5)]

    fine = m.detail
    tops = sail(1.15, 3.5, 27, 7, 10.5, 2.3, 13, 16 if fine else 8, 4 if fine else 3)
    sail(3.5, 4.75, 21, 5, 5, .8, 8.5, 8 if fine else 4, 3 if fine else 2)
    for p in tops:
        a = atan2(p[1]-y, p[0]-x)
        foot = (p[0]+1.5*cos(a), p[1]+1.5*sin(a), 0)
        tip = (p[0]+3*cos(a), p[1]+3*sin(a), 19)
        m.beam(foot, tip, .38, SAIL, 5 if fine else 3, .14)
        m.wire(tip, p, .06, metal("cccccc"))
    m.beam((x+15, y-13, .8), (x+20, y-17, 25), 1.1, SAIL, 6 if fine else 4, .15)
    m.light(x+3, y-3, 6, 13, "ffd9a6")


BUILT = [(-41.0, -4.0), (-37.0, -16.0), (-31.5, -27.0), (-24.0, -38.0), (-12.9, -51.2), (-15.1,
         -63.6), (-14.6, -70.6), (-12.2, -77.6), (-7.4, -83.9), (-0.8, -88.8), (14.8,
         -94.9), (22.9, -95.7), (30.6, -94.3), (37.2, -90.7), (42.3, -85.9), (46.2,
         -80.6), (51.3, -69.9), (57.0, -50.6), (68.0, -53.0), (77.6, -51.1), (83.9,
         -47.3), (87.3, -43.9), (91.9, -35.3), (92.9, -25.5), (91.1, -18.4), (87.3,
         -12.1), (83.3, -8.2), (74.0, 14.0), (85.0, 11.0), (91.0, 12.0), (83.0, 19.0),
         (77.0, 21.0), (71.0, 27.0), (69.0, 35.0), (71.0, 43.0), (77.0, 49.0), (85.0,
         51.0), (93.0, 49.0), (99.0, 43.0), (101.0, 32.0), (107.0, 26.0), (108.0, 31.0),
         (127.0, 51.0), (84.0, 87.0), (78.0, 79.0), (69.0, 84.0), (55.0, 87.0), (41.0,
         84.0), (34.0, 81.0), (24.0, 71.0), (18.3, 54.6), (4.7, 67.8), (-23.1, 85.1),
         (-35.6, 89.6), (-43.2, 90.8), (-51.5, 90.1), (-59.6, 86.7), (-66.3, 80.5),
         (-74.9, 64.0), (-76.1, 54.9), (-74.3, 46.4), (-70.1, 39.2), (-59.2, 29.4),
         (-46.5, 22.2)]
GROUND = [(-70.6, 38.8), (-59.6, 28.9), (-49.1, 23.0), (-47.0, 20.6), (-41.6, -4.0), (-37.5,
          -16.4), (-31.9, -27.4), (-24.5, -38.3), (-14.2, -51.1), (-14.0, -53.8), (-15.7,
          -63.6), (-15.2, -70.8), (-12.7, -78.0), (-7.9, -84.4), (-1.2, -89.3), (14.6,
          -95.4), (23.1, -96.3), (30.9, -94.8), (37.6, -91.2), (42.8, -86.3), (46.7,
          -80.8), (51.8, -70.1), (55.7, -57.2), (57.3, -54.4), (61.5, -52.5), (68.0,
          -53.6), (77.6, -51.7), (84.2, -47.8), (87.8, -44.2), (93.4, -32.8), (95.9,
          -30.4), (103.6, -29.1), (106.9, -29.5), (116.7, -37.8), (123.6, -40.6), (131.0,
          -41.6), (138.3, -40.6), (145.3, -37.8), (151.2, -33.2), (155.8, -27.3), (158.6,
          -20.4), (159.6, -13.0), (158.6, -5.6), (155.8, 1.3), (151.2, 7.2), (145.3,
          11.8), (138.4, 14.6), (131.0, 15.6), (122.2, 14.4), (119.0, 15.0), (116.5,
          17.0), (110.6, 26.9), (110.1, 30.7), (111.4, 33.7), (127.9, 51.0), (83.9,
          87.9), (80.4, 83.4), (76.5, 81.8), (73.4, 82.3), (69.3, 84.5), (55.0, 87.6),
          (40.7, 84.5), (33.7, 81.5), (23.5, 71.3), (20.2, 63.3), (17.5, 61.5), (14.7,
          61.2), (11.1, 62.6), (5.0, 68.3), (-22.9, 85.6), (-35.7, 90.2), (-43.2, 91.4),
          (-51.6, 90.6), (-59.9, 87.2), (-66.7, 80.9), (-75.4, 64.2), (-76.7, 54.9),
          (-74.8, 46.2)]
PLACE = dict(name="Esplanade – Theatres on the Bay", at=[103.85527778, 1.28972222], angle=-48,
             group="attraction", view=[22, 4, 12, 17.6, 57, -38], detail=95,
             replace=[BUILT, circle(*STAGE, 26, 20)],
             lot=dict(surface="plaza", ground=GROUND))


def build(m):
    m.cap(PLACE["lot"]["ground"], .06, PLAZA)
    for k in (0, 1):
        hall(m, k)
    foyer(m)
    mall(m)
    bay_stage(m)
    for x, y, h in ((112, 22, 7), (104, -4, 7), (100, 8, 6.5)):
        m.tree(x, y, .1, h)
    for x, y, r in ((99, 5, 12), (85, 35, 11), (80, 40, 8)):
        m.light(x, y, 4, r, "ffc78c")
