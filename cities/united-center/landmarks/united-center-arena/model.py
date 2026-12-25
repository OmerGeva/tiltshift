"""Closed arena under a shallow bowstring roof, with the 2017 east addition.

Metres east and north of the roof centre. Outline steps, roof curvature,
arches, canopies and flagpole tips come from the local lidar survey.
"""
from math import hypot, sqrt
from art import curtain, glass, leaf, metal, warm, window

PLACE = dict(name="United Center", at=[-87.67417469, 41.88066688], angle=0,
             group="arena", view=[20, -2, 12, 17.35, 56, -28], detail=100,
             anchor=[0, 0, 45], replace=[])

PRECAST = "c0af97"
JOINT = "9f907c"
FOOT = "8e8982"
SILVER = metal("cfd4d6")
STEEL = metal("9aa3a9")
DRUM = metal("8396a6")
MEMBRANE = "e3e5e3"
TERRACE = "8d8c87"
PANE = glass("35536b")
STAIR = glass("7fa6bd")
SLATE = metal("62686d")
SEDUM = leaf("858c55")
FRAME = metal("b9bfc2")

# One quadrant of the roof edge. The ends are nearly semicircular.
QUARTER = [(82, 0), (81.6, 12), (80, 20), (77.5, 27), (72.5, 36), (67.5, 43),
           (60, 50), (52, 55.5), (44, 59), (27, 62.1)]
RIM = (QUARTER + [(-x, y) for x, y in QUARTER[::-1]]
       + [(-x, -y) for x, y in QUARTER[1:]] + [(x, -y) for x, y in QUARTER[:0:-1]])
RIM_TOP = 33.7


def inset(ring, d):
    """Move every edge of a counterclockwise outline inwards by d."""
    out = []
    for i, p in enumerate(ring):
        a, b = ring[i-1], ring[(i+1) % len(ring)]
        ux, uy = p[0]-a[0], p[1]-a[1]
        vx, vy = b[0]-p[0], b[1]-p[1]
        n, k = hypot(ux, uy), hypot(vx, vy)
        ux, uy, vx, vy = ux/n, uy/n, vx/k, vy/k
        c = 1+ux*vx+uy*vy
        out.append((p[0]-d*(uy+vy)/c, p[1]+d*(ux+vx)/c))
    return out


def parapet(m, ring, d, floor, top, tint):
    inner = inset(ring, d)
    m.cap(ring, top, tint, [inner[::-1]])
    m.sides(inner[::-1], floor, inner[::-1], top, tint)
    return inner


def end_roof(u, v):
    return 42-.00155*u*u-.00228*v*v


def mid_roof(v):
    return 42.1-.00228*v*v


def strip(m, path, half, drop, tint, across):
    """A continuous raised rib: path of (x, y, top), box in section."""
    ax, ay = across
    for (x, y, z), (u, v, w) in zip(path, path[1:]):
        a, b = (x-ax*half, y-ay*half), (x+ax*half, y+ay*half)
        c, d = (u+ax*half, v+ay*half), (u-ax*half, v-ay*half)
        m.quad((*a, z), (*b, z), (*c, w), (*d, w), tint)
        m.quad((*b, z-drop), (*c, w-drop), (*c, w), (*b, z), STEEL)
        m.quad((*d, w-drop), (*a, z-drop), (*a, z), (*d, w), STEEL)


def roof(m):
    m.sides(RIM, 25.3, RIM, RIM_TOP, DRUM)
    inner = parapet(m, RIM, .9, 28, RIM_TOP, SILVER)
    # Both ends share one paraboloid, sampled along the survey's long axis.
    quarter = [(x, max(0, y)) for x, y in inner[:10]]
    quarter[0] = (quarter[0][0], 0)
    quarter[-1] = (27, 61.2)
    line = [(x, -y) for x, y in quarter[:0:-1]] + quarter
    n = 6 if m.detail else 3
    for side in (-1, 1):
        for (e, v), (f, w) in zip(line, line[1:]):
            for i in range(n):
                q = []
                for edge, y, t in ((e, v, i/n), (e, v, (i+1)/n),
                                   (f, w, (i+1)/n), (f, w, i/n)):
                    x = 27+(edge-27)*t
                    q.append((side*x, y, end_roof(x, y)))
                if side < 0:
                    q = [q[1], q[0], q[3], q[2]]
                # The outermost strips close to a point at the arch.
                if e <= 27.01:
                    m.tri(q[0], q[2], q[3], MEMBRANE)
                elif f <= 27.01:
                    m.tri(q[0], q[1], q[2], MEMBRANE)
                else:
                    m.quad(*q, MEMBRANE)
    vs = [61.6*(j/8-1) for j in range(17)]
    for v, w in zip(vs, vs[1:]):
        m.quad((-27, v, mid_roof(v)), (27, v, mid_roof(v)),
               (27, w, mid_roof(w)), (-27, w, mid_roof(w)), "eceeec")
        if m.detail:
            m.wire((-26, w, mid_roof(w)+.06), (26, w, mid_roof(w)+.06), .05, "c9cecf")
    # The two arches rise 1.45 m above the middle vault.
    for u in (-27, 27):
        strip(m, [(u, v, mid_roof(v)+1.45) for v in vs], .85, 3.1, SILVER, (1, 0))
    # Paired tie beams run from each arch to its end bay.
    for side in (-1, 1):
        for v in (-12, 12):
            us = [28, 41, 54, 67, 82]
            path = [(side*u, v, max(34.1, end_roof(u, v)+1.55)) for u in us]
            strip(m, path, 1.1, 2.2, SILVER, (0, -side))


def turn(s, u, v):
    return s*u, s*v


def entrance(m, s):
    """Either long frontage. The second is a half turn of the first."""
    def ring(a, b, c, d):
        return [turn(s, *p) for p in ((a, b), (c, b), (c, d), (a, d))]
    centre = ring(-27, 61.6, 27, 62.6)
    m.prism(centre, 25, 34.2, PRECAST)
    m.prism(ring(-48, 53, 48, 62.6), 7.4, 31, PRECAST, TERRACE)
    m.prism(ring(-48, 53, 48, 62.6), -1.5, 7.4, FOOT, cap=False)
    for a, b in ((-64.5, -48), (48, 65.5)):
        m.prism(ring(a, 53, b, 62.6), 7.4, 26.3, PRECAST, TERRACE)
        m.prism(ring(a, 53, b, 62.6), -1.5, 7.4, FOOT, cap=False)
    w = m.wall(turn(s, 27, 62.6), turn(s, -27, 62.6))
    for g, middle in enumerate((12.3, 41.7)):
        for j in range(4):
            x = middle+(j-1.5)*4.1
            w.panel(x, 8.9, 2.95, 16.3, PANE, .06)
            w.panel(x, 26.5, 2.2, 2.2, glass("6f93aa"), .06)
            for k in range(8):
                if (j*5+k*3+g*4+(s > 0)*2) % 11 < 2:
                    w.panel(x+(.72 if k % 2 else -.72), 9+k*2.04, 1.3, 1.8,
                            window("6f7f86"), .1)
            if m.detail:
                for k in range(1, 8):
                    w.panel(x, 8.86+k*2.04, 2.95, .13, STEEL, .14)
                w.panel(x, 8.9, .13, 16.3, STEEL, .16)
                for a, b in ((-1, 1), (1, -1)):
                    m.beam(w.pt(x+a, 26.6, .12), w.pt(x+b, 28.6, .12), .07, SILVER, 3)
        # Pale standing pipes divide each window group.
        for j in (-1, 0, 1):
            x = middle+j*4.1
            m.beam(w.pt(x, 7.2, .5), w.pt(x, 31.6, .5), .4, SILVER, 6 if m.detail else 4)
    # Ribbed metal pylons cover the ends of the two roof arches.
    for x in (0, 54):
        w.box(x, 28.7, 3, 2.2, 6.6, SILVER, .2)
        if m.detail:
            for k in range(6):
                w.box(x, 29.4+k*.95, 3.25, .22, .34, STEEL, 1.38)
    if m.detail:
        wide = m.wall(turn(s, 65.5, 62.6), turn(s, -64.5, 62.6))
        for z in (11.2, 14.9, 18.6, 22.3):
            wide.panel(9, z, 17, .13, JOINT, .04)
            wide.panel(121, z, 17, .13, JOINT, .04)
            wide.panel(28, z, 20, .13, JOINT, .04)
            wide.panel(103, z, 20, .13, JOINT, .04)
            w.panel(27, z, 11.4, .13, JOINT, .04)
        for z in (26, 29.6):
            w.panel(27, z, 11.4, .13, JOINT, .04)
        w.panel(27, 32.6, 50, .16, JOINT, .04)
    # Bowed canopy, 6.9 m high, with doors and glazed ticket hall below.
    bow = [turn(s, u, 62.6+4.6*sqrt(max(0, 1-(u/27.5)**2))**1.3)
           for u in (27, 23, 17, 9, 0, -9, -17, -23, -27)]
    m.prism(bow, 5.1, 6.9, SILVER, "b8bcbc", bottom=True)
    if m.detail:
        for a, b in zip(bow, bow[1:]):
            m.beam((*a, 5.75), (*b, 5.75), .1, STEEL, 4)
            m.beam((*a, 6.3), (*b, 6.3), .1, STEEL, 4)
    for j in range(7):
        x = 4.2+j*7.6
        lamp = j not in (0, 6)
        w.panel(x, .05, 5.7, 4.3, warm("8d9a9c") if lamp else PANE, .07)
        if m.detail:
            for k in range(-2, 3):
                w.panel(x+k*1.3, .05, .16, 4.3, STEEL, .12)
            w.panel(x, 2.7, 5.7, .18, STEEL, .14)
    for x in (12, 27, 42):
        m.light(*w.xy(x, 4), 4.8, 9, "ffd295")
    # Flagpole tips measured 16 m above grade on both frontages.
    for x in (12, 42):
        m.beam(w.pt(x, 6.7, 3.3), w.pt(x, 16, 3.3), .13, SILVER, 5)
        a, b, c = (w.pt(x+.15, z, 3.3) for z in (13.3, 14.4, 15.5))
        e, f, g = (w.pt(x+3.2, z, 3.3) for z in (13.1, 14.2, 15.3))
        for low, high, p, q, tint in ((a, b, e, f, "b8433f"), (b, c, f, g, "e9e4da")):
            m.quad(low, p, q, high, tint)
            m.quad(p, low, high, q, tint)
        # The blue corner stands just clear of both faces.
        for d in (3.26, 3.34):
            q = [w.pt(x+u, z, d) for u, z in ((.1, 14.45), (1.4, 14.38), (1.4, 15.46), (.1, 15.54))]
            m.quad(*(q if d > 3.3 else q[::-1]), "41597f")


def body(m):
    outline = [(-71.5, -54.5), (76.5, -54.5), (76.5, -49.5), (80.5, -49.5),
               (80.5, 48), (76.5, 48), (76.5, 54.5), (-75.5, 54.5),
               (-75.5, 48), (-79, 48), (-79, 13.5), (-77.5, 13.5),
               (-77.5, -49.5), (-71.5, -49.5)]
    m.prism(outline, -2.6, 7.4, FOOT, cap=False)
    m.prism(outline, 7.4, 28.2, PRECAST, cap=False)
    m.cap(parapet(m, outline, .8, 25.4, 28.2, PRECAST), 25.5, TERRACE)
    # End bays meet the paired roof beams.
    for a, b, low in ((-83.8, -77, -2.6), (76, 83, 0)):
        m.prism([(a, -14), (b, -14), (b, 13.5), (a, 13.5)], low, 34, PRECAST, TERRACE)
    for w, floor in ((m.wall((-83.8, 13.5), (-83.8, -14)), 9),
                     (m.wall((83, -14), (83, 13.5)), 22.4)):
        for x, wide in ((5, 1.9), (13.75, 6.2), (22.5, 1.9)):
            w.panel(x, floor, wide, 31-floor, PANE, .06)
            for k in range(round((31-floor)/2.7)):
                if (k*3+round(x)) % 7 < 2:
                    w.panel(x, floor+.3+k*2.7, min(wide, 1.6), 2, window("7c878a"), .1)
            if m.detail:
                for k in range(1, round((31-floor)/2.7)+1):
                    w.panel(x, floor+k*2.7-.16, wide, .16, SILVER, .14)
                if wide > 3:
                    for k in (-1, 1):
                        w.panel(x+k, floor, .15, 31-floor, SILVER, .16)
    # Glazed stairs sit in the re-entrant corners beside each frontage.
    for a, b in (((66, -54.5), (76.5, -54.5)), ((-71.5, -54.5), (-64.5, -54.5)),
                 ((76.5, 54.5), (65.5, 54.5)), ((-64.5, 54.5), (-75.5, 54.5))):
        w = m.wall(a, b)
        w.panel(w.length/2, 3.6, 4.6, 22.8, STAIR, .06)
        if m.detail:
            for k in range(1, 9):
                w.panel(w.length/2, 3.6+k*2.53, 4.6, .16, SILVER, .12)
            w.panel(w.length/2, 3.6, .16, 22.8, SILVER, .14)
    dock = m.wall((-77.5, -14), (-77.5, -49.5))
    for j in range(4):
        dock.panel(6+j*8, -1.4, 5, 5, "5a5f62", .06)
    if m.detail:
        for w in m.walls(outline):
            for z in (11.2, 14.9, 18.6, 22.3, 26):
                if w.length > 30 and abs(w.sn) > .9:
                    w.panel(w.length/2, z, w.length, .13, JOINT, .035)
    # Open steel and equipment on the four corner terraces.
    for x, y in ((-68, -47), (71, -46), (71, 46), (-69, 46)):
        m.box(x, y, 25.5, 4.6, 3.6, 2.3, STEEL, bottom=False)
        if m.detail:
            q = 1 if x > 0 else -1
            p = 1 if y > 0 else -1
            m.beam((x+q*3.5, y, 27.9), (x-q*12, y+p*7, 27.9), .2, SILVER, 4)


def addition(m):
    """Low atrium link and a kinked office wing with glazed ends."""
    link = [(78, -27.5), (106, -27.5), (100, 8), (101.5, 44.5), (78, 44.5)]
    m.prism(link, -1, 21.4, curtain("55707f"), cap=False)
    parapet(m, link, .7, 21, 21.5, FRAME)
    m.cap(inset(link, .7), 21.05, SEDUM)
    for y in (-12.5, 22):
        m.box(90, y, 21, 12, 8, 3.1, FRAME, top=glass("6d8896"))
    if m.detail:
        for i in (0, 3):
            w = m.wall(link[i], link[i+1])
            for k in range(1, 7):
                w.panel(w.length*k/7, 0, .2, 21, STEEL, .06)
            for z in (5.4, 10.8, 16.2):
                w.panel(w.length/2, z, w.length, .24, STEEL, .09)

    wing = [(106.3, -35.2), (137, -35.2), (134.8, -6.5), (132.3, -6.5),
            (132.2, 8), (137, 63.7), (102.7, 59), (98.9, 8)]
    ground = inset(wing, 1.1)
    m.prism(ground, -1, 6, curtain("63777d"), cap=False)
    m.prism(wing, 6, 27.3, SLATE, cap=False)
    floor = parapet(m, wing, .9, 26, 27.3, FRAME)
    m.cap(floor, 26.1, SEDUM)
    under = [(x, y, 6) for x, y in wing]
    for i in (1, 2, 3, 4, 5):          # Soffit, fanned from a reflex-safe corner.
        m.tri(under[7], under[i+1], under[i], "8a8e90")
    m.tri(under[7], under[1], under[0], "8a8e90")
    for i, w in enumerate(m.walls(wing)):
        if i in (0, 5):
            # Both short ends are full-height glass in a broad metal frame.
            w.panel(w.length/2, 7.2, w.length-2.4, 18.6, curtain("4d6b80"), .06)
            if m.detail:
                n = round(w.length/3.1)
                for k in range(1, n):
                    w.panel(1.2+(w.length-2.4)*k/n, 7.2, .12, 18.6, STEEL, .1)
                for z in (11.8, 16.5, 21.2):
                    w.panel(w.length/2, z, w.length-2.4, .16, STEEL, .12)
            w.panel(w.length/2, 25.8, w.length, 1.5, FRAME, .1)
            for x in (.6, w.length-.6):
                w.panel(x, 6, 1.2, 19.8, FRAME, .1)
        elif w.length > 10:
            for z in (8, 12.9, 17.8):
                w.panel(w.length/2, z, w.length-2.2, 2.7, curtain("48606f"), .06)
            if m.detail:
                for z in (7, 11.8, 16.7, 21.6, 24.2):
                    w.panel(w.length/2, z, w.length, .14, STEEL, .09)
                n = round(w.length/4)
                for k in range(1, n):
                    w.panel(w.length*k/n, 6.1, .18, 15.4, STEEL, .11)
    # A bent plant screen follows the wing, 30.8 m above grade.
    plant = [(112.5, -27.5), (124.5, -27.5), (121.8, 8), (123.4, 43.5),
             (109.5, 43.5), (107.4, 8)]
    m.prism(plant, 26.1, 30.8, FRAME, cap=False)
    deck = parapet(m, plant, .5, 28.3, 30.8, SILVER)
    m.cap(deck, 28.4, "91979a")
    if m.detail:
        for w in m.walls(plant):
            for z in (27.2, 28.4, 29.6):
                w.panel(w.length/2, z, w.length, .13, STEEL, .05)
        for y in (-20, -9, 2, 14, 25, 36):
            m.column(115.2, y, 28.4, 1.5, 1.2, STEEL, 10, cap="60686c")
    for y in (-37.5, 64.5):
        m.light(120, y, 4.5, 8, "ffd8a4")


def build(m):
    body(m)
    roof(m)
    for s in (-1, 1):
        entrance(m, s)
    addition(m)
