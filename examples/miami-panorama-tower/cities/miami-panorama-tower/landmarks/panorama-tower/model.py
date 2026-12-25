"""Panorama Tower, 1100 Brickell Bay Drive, Miami.

+X runs up the long axis (about 13 degrees east of north). Brickell Bay Drive is on -Y.
"""
from math import hypot
from art import (clear_glass, curtain, glass, lit, metal, pavers, rectangle,
                 warm, water)

# Podium roof edge from the survey, counterclockwise from the south-east tip.
CURVE = [(-37.6, -68.2), (-28.2, -62.4), (-19.8, -53.9), (-11.2, -44.8),
         (-2.6, -35.8), (3.2, -30.4), (8, -25.8)]
REST = [(20.2, -16.6), (22.8, -17), (33.4, -10.4), (35, -7.8), (43.9, -6.8), (44.8, 4),
        (44.8, 20), (43.7, 29.3), (26, 29.3), (26, 31.4), (-20.8, 31.4), (-20.8, 34),
        (-43.3, 34)]
TIP = (-43.3, -69.2)
PODIUM = [TIP] + CURVE + REST

PLACE = dict(name="Panorama Tower", at=[-80.190392417, 25.763106163], angle=76.74,
             group="tower", view=[0, -6, 126, 17.05, 60, -52], detail=60,
             replace=[PODIUM],
             lot=dict(ground=[(-44.4, -70.6), (-37.2, -69.6), (-27.5, -63.6), (-1.7, -36.9),
                              (8.7, -26.6), (20.4, -17.6), (23, -17.9),
                              (34.1, -11.1), (35.6, -8.6), (44.8, -7.6), (46, 4), (46, 20.4), (44.8, 30.5),
                              (27, 30.5), (27, 32.6), (-19.6, 32.6), (-19.6, 35.2), (-44.4, 35.2)],
                      surface="plaza"))

DECK, RIM, ROOF = 56.2, 57.3, 251.8
STEP = 2.93
LOW = [60.06 + STEP*i for i in range(28)]
HIGH = [148.93 + STEP*i for i in range(32)]
FLOORS = LOW + HIGH

WHITE = "e3e3df"
SLAB = "e6e7e4"
STUCCO = "a9a6a2"
GREY = "8e8f91"
DARK = glass("26333f")
SKIN = curtain("3d6488")
RAIL = clear_glass("a6d3de")
LOUVRE = metal("989da0")
SLOT = "4b5158"
ROOFING = "d3d4d0"
KIT = metal("a7acae")
BLUE = lit("3f7cf0")
RED = lit("ff4a38")

BODY = [(-30, -15), (20.5, -15), (33.4, -8.4), (33.4, 12.9), (30.8, 15.4), (-30, 15.4),
        (-32.5, 12.9), (-32.5, -12.6)]
EDGE = [(-30.6, -16.5), (24, -16.5), (35, -11.2), (35, 13.8), (31.8, 17.1), (-30.8, 17.1),
        (-34.4, 13.6), (-34.4, -12.6)]
# Balcony plates: wall end, outer edge, wall end. The outer edge sits on survey returns.
BAYS = [[(a, -15), (a+.9, -16.8), (b-.9, -16.8), (b, -15)]
        for a, b in ((-28.4, -19.4), (-15.2, -1.9), (2.5, 15.3))]
BAYS += [[(b, 15.4), (b-.9, 17.4), (a+.9, 17.4), (a, 15.4)]
         for a, b in ((-28.4, -19.4), (-15.2, -1.9), (2.5, 15.3), (19.7, 28.3))]
BAYS += [[(19.6, -15), (22.8, -17), (31.6, -12.7), (33.4, -9.2)],
         [(33.4, -6.8), (35.4, -5.9), (35.4, 5.7), (33.4, 6.6)],
         [(-32.5, 8.7), (-34.3, 7.8), (-34.3, -5.4), (-32.5, -6.3)]]


def balcony(m, bay, z):
    """One floor plate with its glass guard. The far copy keeps the edge and the top."""
    a, b, c, d = bay
    low = z-.3
    for p, q in ((a, b), (b, c), (c, d)) if m.detail else ((b, c),):
        m.quad((*p, low), (*q, low), (*q, z), (*p, z), SLAB)
    m.quad(*[(*p, z) for p in bay], SLAB)
    if m.detail:
        m.quad((*b, z), (*c, z), (*c, z+1.05), (*b, z+1.05), RAIL)


def ring_slab(m, ring, z, top, tint, cap=None):
    m.prism(ring, z, top, tint, cap=cap)


def shaft(m):
    m.prism(BODY, 43.4, 250.3, SKIN, cap=False)
    # Pale piers between the balcony stacks, on both broad faces.
    for x in (-17.3, .3, 17.5):
        m.box(x, 15.8, DECK, 4.2, 1.1, 185.2, STUCCO, top=False, bottom=False)
        m.box(x, -15.4, DECK, 4.2, 1.1, 185.2, STUCCO, top=False, bottom=False)
    for z in FLOORS:
        for bay in BAYS:
            balcony(m, bay, z)
    for z in (44.5, 47.4, 50.3, 53.2):
        balcony(m, BAYS[7], z)
    # The open plant floor halfway up reads as two white lines.
    ring_slab(m, scale_out(BODY, 1.95), 141.55, 142.2, SLAB)
    m.prism(scale_out(BODY, .3), 142.2, 145.3, SLOT, cap=False)
    ring_slab(m, scale_out(BODY, 1.95), 145.3, 146, SLAB)
    # Solid panels crown the middle of each broad face. The corners stay glass.
    for y in (16.1, -15.6):
        m.box(0, y, 241.3, 40.2, 1.9, 9, STUCCO, top=False)
    if m.detail:
        corners(m)
        for bay in BAYS:
            (x, y), (u, v) = [tuple((p+q)/2 for p, q in zip(bay[i], bay[j]))
                              for i, j in ((0, 3), (1, 2))]
            for lo, hi in ((DECK, 141.5), (146, 240.7)):
                for a, b in (((x, y), (u, v)), ((u, v), (x, y))):
                    m.quad((*a, lo), (*b, lo), (*b, hi), (*a, hi), "c3c9c8")


def scale_out(ring, d):
    """Offset a convex counterclockwise ring outward by d metres."""
    out = []
    n = len(ring)
    for i in range(n):
        (a, b), (c, e), (f, g) = ring[i-1], ring[i], ring[(i+1) % n]
        l1, l2 = hypot(c-a, e-b), hypot(f-c, g-e)
        n1, n2 = ((e-b)/l1, (a-c)/l1), ((g-e)/l2, (c-f)/l2)
        k = d/(1+n1[0]*n2[0]+n1[1]*n2[1])
        out.append((c+k*(n1[0]+n2[0]), e+k*(n1[1]+n2[1])))
    return out


def corners(m):
    """White floor lines and mullions on the glazed corners."""
    runs = [((-28.4, 15.4), (-30, 15.4), (-32.5, 12.9), (-32.5, 8.7)),
            ((-32.5, -6.3), (-32.5, -12.6), (-30, -15), (-28.4, -15)),
            ((33.4, 6.6), (33.4, 12.9), (30.8, 15.4), (28.3, 15.4))]
    for run in runs:
        for a, b in zip(run, run[1:]):
            face = m.wall(a, b)
            s = face.length/2
            for z in FLOORS:
                face.panel(s, z-.3, face.length, .3, SLAB, .08)
            for lo, hi in ((DECK, 141.5), (146, 250.3)):
                face.panel(0, lo, .22, hi-lo, SLAB, .12)
                if face.length > 3:
                    face.panel(s, lo, .16, hi-lo, SLAB, .12)


def roof(m):
    wells = [([(-30.8, -12.6), (-18.3, -12.6), (-18.3, 13.4), (-30.8, 13.4)], 248.1),
             (rectangle(-7.9, 8, 15.9, 11), 244.4), (rectangle(9.2, 8, 15.7, 11), 244.4),
             (rectangle(-7.9, -6, 15.9, 13.8), 246), (rectangle(9.2, -6, 15.7, 13.8), 246),
             ([(19.8, -13.2), (24, -13.2), (31.2, -9.7), (31.2, 13.4), (19.8, 13.4)], 248.1)]
    m.sides(EDGE, 250.3, EDGE, ROOF, WHITE)
    m.cap(EDGE, 250.3, STUCCO, [BODY])
    m.cap(EDGE, ROOF, ROOFING, [w for w, _ in wells])
    for well, z in wells:
        if m.detail:
            back = well[::-1]
            m.sides(back, z, back, ROOF, "c0c2bf")
        m.cap(well, z, "b9bcba")
    m.box(.8, 0, 246, 12.4, 10, 6, WHITE, top=ROOFING, bottom=False)
    m.box(-19.2, -8, 248, 3.2, 12, 3.9, WHITE, bottom=False)
    for x, y, d in ((-28, -4, 13), (28.4, -1.1, 12)):
        m.box(x, y, 248, 5.4, d, 3.3, KIT, bottom=False)
        if m.detail:
            for i in range(5):
                for u in (-1.3, 1.3):
                    t = y+(i-2)*(d-.8)/5
                    m.cap([(x+u+1.05*p, t+1.05*q) for p, q in
                           ((1, 0), (.7, .7), (0, 1), (-.7, .7), (-1, 0), (-.7, -.7), (0, -1), (.7, -.7))],
                          251.36, SLOT)
    for x in (-8.6, 6.8):
        m.box(x, 9.4, 244.4, 10.2, 2.7, 4.1, KIT, bottom=False)
    m.column(8.9, -9, 246, 3.8, 2.6, "c9ccc8", 12 if m.detail else 8, cap=KIT)
    # Lattice mast, with the survey's highest return at its tip.
    legs = rectangle(17.8, 1.4, 2.3, 2.3)
    for i, a in enumerate(legs):
        b = legs[(i+1) % 4]
        m.wire((*a, ROOF), (*a, 259.2), .11, KIT)
        for z in (254.3, 256.7, 259.2):
            m.wire((*a, z), (*b, z), .07, KIT)
            if m.detail:
                m.wire((*a, z-2.4), (*b, z), .05, KIT)
    m.beam((17.8, 1.4, 258.9), (17.8, 1.4, 260.8), .12, KIT, 4)
    m.box(17.8, 1.4, 259.3, .5, .5, .5, RED)
    # The night-time blue edge sits on the glazed crown corners.
    for x, y in ((-33.6, -12), (-33.6, 13), (34.2, 13.2), (34.2, -10.8)):
        m.box(x, y, ROOF, .45, .45, .7, RED)
    for a, b in (((-20.2, 15.4), (-30, 15.4)), ((-30, 15.4), (-32.5, 12.9)), ((-32.5, 12.9), (-32.5, -12.6)),
                 ((-32.5, -12.6), (-30, -15)), ((-30, -15), (-20.2, -15)), ((20.4, -15), (33.4, -8.4)),
                 ((33.4, -8.4), (33.4, 12.9)), ((33.4, 12.9), (30.8, 15.4)), ((30.8, 15.4), (20.2, 15.4))):
        face = m.wall(a, b)
        face.panel(face.length/2, 246.6, face.length, .8, BLUE, .15)
        face.panel(face.length/2, 241.3, face.length, .5, SLAB, .15)


def screen(m, a, b, ends=1.2, garage=True):
    """Parking louvres under three storeys of office windows, inside a white frame."""
    face = m.wall(a, b)
    s, w = face.length/2, face.length-2*ends
    if garage:
        face.panel(s, 9.2, w, 33.2, LOUVRE, .1)
        for i in range(11):
            face.panel(s, 11.2+3*i, w, .62 if m.detail else .9, SLOT, .16)
    face.panel(s, 43.4, w, 11.9, GREY, .1)
    n = max(1, round(w/8))
    for j in range(3):
        for i in range(n):
            t = ends+(i+.5)*w/n
            on = (i*7+j*5+int(abs(a[0])))%11 < 2
            if m.detail or on:
                face.panel(t, 44.4+3.9*j, w/n-.7, 2.5, warm("8e8d80") if on else DARK, .2)
        if not m.detail:
            face.panel(s, 44.4+3.9*j, w-.7, 2.5, DARK, .15)
    n = max(1, round(w/6))
    for i in range(n):
        face.panel(ends+(i+.5)*w/n, .5, w/n-1, 6.6,
                   warm("9a9382") if (i*5+int(abs(a[1])))%7 < 2 else DARK, .12)


def podium(m):
    # The hotel front is recessed behind its balconies. Their edge follows the curve.
    wall = [(x-1.05, y+1.1) for x, y in CURVE]
    body = [TIP] + wall + [(8, -25.4), (20.2, -16.6), (20.2, -14.9), (33.4, -8.2)] + REST[3:]
    m.prism(body, 0, 55.5, WHITE, cap=False)
    m.sides(PODIUM, 55.5, PODIUM, DECK, WHITE)
    m.cap(PODIUM, DECK, pavers("d2cbbd"))
    ring = PODIUM[1:]+PODIUM[:1]
    for a, b in zip(PODIUM, ring):
        if b in ((22.8, -17), (33.4, -10.4), (35, -7.8)):
            continue  # The tower itself meets the street here.
        face = m.wall(a, b)
        if a in CURVE[:-1]:
            face.panel(face.length/2, DECK, face.length, 1.1, RAIL, 0)
        else:
            face.box(face.length/2, DECK, face.length, .35, RIM-DECK, WHITE, -.18)
    screen(m, (43.9, -1.5), (44.8, 4), .1)
    screen(m, (44.8, 4), (44.8, 20), .1)
    screen(m, (44.8, 20), (43.7, 29.3))
    screen(m, (26, 31.4), (-20.8, 31.4))
    screen(m, (-20.8, 34), (-43.3, 34))
    screen(m, (-43.3, 34), (-43.3, -69.2), 2)
    screen(m, (8, -25.8), (20.2, -16.6), 1.4)
    for k, (a, b) in enumerate(zip(wall, wall[1:])):
        face = m.wall(a, b)
        s, w = face.length/2, face.length
        face.panel(s, .5, w-.7, 6.6, warm("a3977f") if k in (1, 4) else DARK, .1)
        face.panel(s, 8.3, w, 47.2, DARK, .1)
        n = 3
        for i in range(17):
            z = 8.6+2.8*i
            for j in range(n):
                if (k*13+i*7+j*11+i*j) % 17 < 3:
                    face.panel((j+.5)*w/n, z+.1, w/n-1.1, 2.2, warm("8d8776"), .2)
            p, q = CURVE[k], CURVE[k+1]
            m.quad((*p, z-.28), (*q, z-.28), (*q, z), (*p, z), SLAB)
            if m.detail or i % 3 == 0:
                m.quad((*p, z), (*q, z), (*b, z), (*a, z), SLAB)
            if m.detail:
                m.quad((*p, z), (*q, z), (*q, z+1.02), (*p, z+1.02), RAIL)
        if m.detail:
            for j in range(n):
                face.panel(j*w/n, 8.3, .7, 47.2, WHITE, .25)
    # The tower's blank street corner, with its balconies resuming above.
    corner = [(20.2, -14.9), (20.2, -16.6), (22.8, -17), (33.4, -10.4), (35, -7.8), (33.4, -8.2)]
    for a, b in zip(corner[1:4], corner[2:5]):
        m.quad((*a, 0), (*b, 0), (*b, 43.4), (*a, 43.4), "c9c8c4")
    m.cap(corner, 43.4, SLAB)
    face = m.wall((20.2, -14.9), (33.4, -8.2))
    face.panel(face.length/2, 43.4, face.length, 12.1, SKIN, .06)
    # A thin curved canopy covers the drop-off at the tower's street corner.
    canopy = [(14.6, -20.8), (18.6, -21.2), (25.6, -20.6), (32.8, -17.2), (36, -14), (38, -8.6),
              (35, -7.8), (33.4, -10.4), (22.8, -17), (20.2, -16.6)]
    m.prism(canopy, 8.9, 9.6, SLAB, bottom=True)
    for x, y in ((25.2, -19.6), (32.2, -16.4), (36.6, -9.9)):
        m.column(x, y, 0, .38, 8.9, WHITE, 8, cap=False)
    m.light(29, -14.8, 7.4, 11, "ffd19a")
    m.light(-14, -47, 5.5, 13, "ffd19a")


def terrace(m):
    pools = [[(-37.4, -40.4), (-34, -40.4), (-21.6, -29.4), (-19.8, -24), (-21.4, -19.4), (-28.4, -19.2),
              (-32.6, -17), (-37.4, -17)],
             [(-14.4, 18.7), (-1.4, 18.7), (-1.4, 26.1), (-14.4, 26.1)]]
    for pool in pools:
        m.prism(scale_out(pool, .55), DECK, DECK+.18, "eceae3")
        m.cap(pool, DECK+.27, water("3aa6c4"))
    m.box(-34.7, -49.6, DECK, 15.4, 5.4, 3, WHITE, angle=.964, bottom=False)
    palms = [(-41, 30), (-34, 31), (-26, 31), (-18, 28), (4, 28), (12, 28), (22, 26), (32, 26), (41, 25),
             (41, 14), (41, 3), (-39, -9), (-18, -38), (-24, -46), (-27, -55), (-39, -61), (-8, -31), (3, -24)]
    for i, (x, y) in enumerate(palms):
        m.tree(x, y, DECK, 5.2+(i*3) % 4*.5, "palm")
    if m.detail:
        for i in range(12):
            x, y = -13+i*2.1, -34.2+i*.62
            if i > 1:
                m.box(x-6, y-3.6, DECK, .8, 1.9, .42, "f1efe9", angle=.75, bottom=False)
        for i in range(7):
            m.box(-13+i*1.9, 28.6, DECK, .8, 1.9, .42, "f1efe9", bottom=False)
    m.light(-28, -30, 58, 10, "8fdcff")
    m.light(-8, 22, 58, 7, "8fdcff")


def build(m):
    podium(m)
    shaft(m)
    roof(m)
    terrace(m)
