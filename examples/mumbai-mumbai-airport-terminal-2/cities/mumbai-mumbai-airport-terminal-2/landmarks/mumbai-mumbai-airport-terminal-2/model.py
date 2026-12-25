"""Mumbai airport Terminal 2: a pod-studded canopy on an X of four concourses.

Plan points are metres from 72.8745 E, 19.0990 N and shift to PLACE through P().
Levels count from the apron: 16 departures, 29.6 concourse roof, 36.8 main roof.
"""
from math import atan2, cos, hypot, pi, sin, tau
from art import (ashlar, curtain, edges, floodlit, glass, metal, pavers, washed)


def P(points):
    return [(x+45, y+235) for x, y in points]


def inset(ring, d):
    """Move every edge of a counterclockwise ring inward by d metres."""
    out = []
    for i, (x, y) in enumerate(ring):
        (a, b), (c, e) = ring[i-1], ring[(i+1) % len(ring)]
        ux, uy, vx, vy = x-a, y-b, c-x, e-y
        k, q = hypot(ux, uy), hypot(vx, vy)
        n, o = (-uy/k, ux/k), (-vy/q, vx/q)
        t = d/max(.35, 1+n[0]*o[0]+n[1]*o[1])
        out.append((x+t*(n[0]+o[0]), y+t*(n[1]+o[1])))
    return out


# Airside edge, from the northwest arm south, around both piers, to the northeast arm.
OUT = P([(-189, 8), (-140, -75), (-125, -101), (-98, -145), (-84, -180), (-79, -215),
         (-80, -245), (-90, -285), (-112, -328), (-141, -366), (-248, -465), (-318, -526),
         (-360, -553), (-367, -564), (-358, -572), (-276, -572), (-258, -565), (-250, -550),
         (-247, -520), (-236, -500), (-212, -478), (-118, -390), (-92, -368), (-60, -352),
         (-28, -343), (6, -340), (40, -343), (74, -351), (108, -364), (145, -385),
         (228, -445), (246, -419), (187, -376), (157, -354), (135, -334), (112, -306),
         (96, -274), (88, -242), (87, -215), (91, -180), (103, -145), (131, -101),
         (195, 12), (258, 107)])
# Landside edge, back from the northeast arm around the glazed slot.
IN = P([(243, 117), (175, 23), (111, -90), (82, -134), (68, -174), (64, -215), (65, -245),
        (70, -270), (69, -290), (58, -306), (38, -316), (3, -319), (-32, -316), (-52, -306),
        (-63, -290), (-64, -270), (-59, -245), (-57, -215), (-62, -174), (-77, -134),
        (-106, -90), (-170, 21)])
NORTH = P([(164, 24), (160, 52), (144, 80), (112, 95), (-113, 95), (-145, 80), (-161, 52), (-165, 26)])
SITE = OUT + IN[:1] + NORTH

PLACE = dict(name="Mumbai Airport Terminal 2", at=[72.8740722, 19.096877], angle=0,
             group="attraction", view=[0, 60, 18, 15.55, 54, 152], detail=150,
             anchor=[45, 200, 46], replace=[SITE],
             lot=dict(ground=inset(SITE, -1.3), surface="plaza"))

# Main roof: published 34 by 64 m grid and 330 by 260 m overall size.
CX, CY = 44.5, 200
PODS = [(CX+34*(i-(n-1)/2), CY+96-64*r) for r, n in enumerate((9, 9, 7, 3)) for i in range(n)]
HULL = [(112, 84), (118, 40), (22, -84), (-22, -84), (-118, 40), (-112, 84)]

CANOPY = floodlit("e9dfcc")
WHITE = metal("e6e7e0")
SLATE = metal("6f8189")
BEIGE = washed("cfc3ab")
FASCIA = washed("e3dbc9")
JALI = metal("b3a58e")
SEAM = "857d70"
STONE = ashlar("b9ae9b")
PANE = glass("4c6873")
LIVE = curtain("6b8e97")
DARK = "4b5054"
ROAD = "62656a"


def canopy(s):
    """Rounded triangle around the pods. s=1 gives the published overall size."""
    ring = []
    for i in range(48):
        a = tau*(i+.5)/48
        u, v = 47*cos(a), 46*sin(a)
        x, y = max(HULL, key=lambda p: p[0]*cos(a)/47+p[1]*sin(a)/46)
        ring.append((CX+x+u*s, CY+y+v*s))
    return ring


def loop(m, low, z, high, top, paint):
    m.sides(low, z, high, top, paint)


def main_roof(m):
    profile = [(.64, 31.9), (.88, 32.3), (.975, 33.4), (1, 34.7), (.97, 36.1), (.88, 36.8)]
    if not m.detail:
        profile = [profile[i] for i in (0, 1, 3, 5)]
    rings = [(canopy(s), z) for s, z in profile]
    m.cap(rings[0][0][::-1], 31.9, CANOPY)
    for i, ((a, z), (b, h)) in enumerate(zip(rings, rings[1:])):
        loop(m, a, z, b, h, CANOPY if z < 33 else WHITE)
    m.cap(rings[-1][0], 36.8, WHITE)

    n = 12 if m.detail else 8
    for x, y in PODS:
        def ring(k):
            # A diamond with softened corners.
            pts = []
            for i in range(n):
                a = tau*i/n
                c, s = cos(a), sin(a)
                r = k/(abs(c)**1.35+abs(s)**1.35)**(1/1.35)
                pts.append((x+12*r*c, y+13.5*r*s))
            return pts
        a, b = ring(1), ring(.17)
        if m.detail:
            mid = ring(.56)
            m.sides(a, 36.7, mid, 39, SLATE)
            m.sides(mid, 39, b, 41.4, SLATE)
        else:
            m.sides(a, 36.7, b, 41.4, SLATE)
        m.box(x, y, 41.3, 3, 3, .7, WHITE, pi/4, bottom=False)

    # Coffer skylights sit in a staggered field between the rows of pods.
    for gap, half in enumerate((8, 8, 6)):
        for j in range(5):
            y = CY+96-64*gap-16-8*j
            odd = j % 2
            reach = half*17-(j*7 if gap else 0) - (10 if gap == 2 else 0)
            for i in range(-9, 10):
                x = CX+17*i+(8.5 if odd else 0)
                if abs(x-CX) > reach or (not m.detail and (j in (1, 3) or i % 2)):
                    continue
                ring = [(x+2.7, y), (x, y+3.1), (x-2.7, y), (x, y-3.1)]
                m.cap(ring, 37.1, PANE)
    if m.detail:
        for gap in range(3):
            for dy in (-14, -50):
                y = CY+96-64*gap+dy
                m.box(CX, y, 36.8, 2*(150-gap*36-(dy < -20)*(8+gap*8)), .55, .1, SEAM, bottom=False)


def headhouse(m):
    flank = P([(-157, 12), (-99, -90), (-71, -134), (-57, -172), (62, -172), (76, -134), (104, -90), (161, 12)])
    base = flank + P([(150, 55), (128, 79), (-129, 79), (-151, 55)])
    m.prism(base, 0, 15.1, STONE, cap=False)
    m.prism(inset(base, -.7), 15.1, 16.4, FASCIA, cap=pavers("bdb5a8"), bottom=m.detail)
    m.sides(flank, 16.4, flank, 32.2, LIVE)
    # Arrivals below the departures deck.
    wall = m.wall(*P([(128, 79), (-129, 79)]))
    bays = 32
    for i in range(bays):
        s = wall.length*(i+.5)/bays
        if m.detail or i % 2 == 0:
            wall.panel(s, 1, 6.6 if m.detail else 14.6, 6, PANE, .1)
            wall.panel(s, 8.6, 6.6 if m.detail else 14.6, 5, LIVE if i % 5 in (0, 2) else PANE, .1)
        if m.detail:
            wall.box(s+wall.length/bays/2, 0, 1.1, 1, 15.1, STONE, .4, False)
    # Departures carriageways and passenger islands on the deck.
    for y, w, d, paint in [(71, 244, 8, ROAD), (43, 280, 11, ROAD), (28, 294, 7, ROAD)]:
        m.box(CX, y+235, 16.4, w, d, .08, paint, bottom=False)
    # Cable-net glass across the check-in hall.
    front = m.wall(flank[-1], flank[0])
    for z in (21.6, 26.9):
        front.box(front.length/2, z, front.length, .35, .3, DARK, .2)
    if m.detail:
        for i in range(37):
            front.box(front.length*i/36, 16.4, .28, .45, 15.6, DARK, .2, False)
        for i in range(8):
            front.box(front.length*(i+.5)/8, 16.4, 9, 3.4, 4.2, metal("9c835f"), 1.7)
            front.panel(front.length*(i+.5)/8, 16.6, 6.6, 3.3, LIVE, 3.5)
        for a, b in edges(flank):
            if a != flank[-1]:
                w = m.wall(a, b)
                for z in (21.6, 26.9):
                    w.box(w.length/2, z, w.length, .3, .3, DARK, .15)
    # The open colonnade holding the northern canopy.
    for x, y in PODS[:9]:
        m.box(x, y, 16.4, 9, 9, 1.4, STONE, bottom=False)
        profile = [(3.3, 17.8), (3.1, 23.2), (4, 26.4), (6.4, 29), (10.2, 30.9), (15, 31.95)]
        if m.detail:
            m.lathe(x, y, profile, CANOPY, 12)
            # Crossing ribs suggest the pierced lattice of the capitals.
            for i in range(0, 12, 2):
                for turn in (-1, 1):
                    pts = [(x+(r+.12)*cos(tau*(i+turn*j*.5)/12), y+(r+.12)*sin(tau*(i+turn*j*.5)/12), z-.1)
                           for j, (r, z) in enumerate(profile[1:])]
                    for a, b in zip(pts, pts[1:]):
                        m.wire(a, b, .13, "a8977d")
        else:
            m.lathe(x, y, [profile[i] for i in (0, 2, 5)], CANOPY, 6)


def concourse(m):
    ring = OUT + IN
    body = inset(ring, 2)
    m.prism(ring, 27.7, 29.6, FASCIA, cap=BEIGE, bottom=m.detail)
    count = len(ring)
    for i, (a, b) in enumerate(edges(body)):
        w = m.wall(a, b)
        air = i < len(OUT)-1 or i == count-1
        if not air and not (i == len(OUT)-1 or i == len(OUT)):
            # Concealed inner walls beside the glazed slot.
            w.panel(w.length/2, 0, w.length, 27.7, PANE, 0)
            continue
        w.panel(w.length/2, 0, w.length, 5, DARK, 0)
        w.panel(w.length/2, 5, w.length, 4, STONE, 0)
        w.panel(w.length/2, 9, w.length, 18.7, LIVE, 0)
        if m.detail:
            w.box(w.length/2, 8.6, w.length, 1.2, .7, FASCIA, .5)
            w.box(w.length/2, 15.7, w.length, .8, .8, FASCIA, .3)
        else:
            w.panel(w.length/2, 8.6, w.length, .7, FASCIA, .5)
            w.panel(w.length/2, 15.7, w.length, .8, FASCIA, .5)
        # Perforated sunscreens are grouped so rooms still show between them.
        bays = max(1, round(w.length/8.5))
        for j in range(bays):
            s = w.length*(j+.5)/bays
            step = w.length/bays
            if (j+i) % 3:
                w.panel(s, 21.4, step*.9, 5.9, JALI, .55)
            if m.detail:
                m.box(*w.xy(s-step/2, .6), 5, .4, 1.3, 22.7, FASCIA, w.angle, False, False)
                if (j*5+i) % 4 == 0:
                    w.panel(s, .4, step*.6, 3.7, PANE, .06)

    # Glazed slot, then the raised white retail roof between the arms.
    slot = IN[3:20][::-1]
    m.cap(slot, 28, glass("647f88"))
    annex = inset(slot, 5.2)
    m.prism(annex, 27.5, 30.6, WHITE)
    for y in (-190, -222, -254, -286):
        m.box(48, y+235, 30.6, 105 if y > -280 else 98, .8, .16, SEAM, bottom=False)
    for x in (-22, 3, 28):
        m.box(x+45, 235-203, 30.6, 17 if x != 3 else 11, 7, 1.1, metal("a9aaa4"), top=WHITE, bottom=False)
    if m.detail:
        for r in range(3):
            for i in range(7-r):
                m.box(48+13*(i-(6-r)/2), 235-264-13*r, 30.6, 2, 2, .5, PANE, pi/4, bottom=False)
        for a, b in edges(slot):
            if a[1] < 60:
                m.wire((*a, 28.7), (*b, 28.7), .2, DARK)

    # Expansion joints cross the beige roofs.
    west = list(zip(OUT[:8], [IN[-1], IN[-2], IN[-2], IN[-3], IN[-4], IN[-5], IN[-6], IN[-8]]))
    east = list(zip(OUT[:33:-1], [IN[0], IN[1], IN[2], IN[3], IN[4], IN[5], IN[6], IN[7], IN[8], IN[9]]))
    south = [(OUT[8], IN[14]), (OUT[24], IN[12]), (OUT[25], IN[11]), (OUT[26], IN[10]), (OUT[34], IN[8])]
    piers = [(OUT[9], OUT[21]), (OUT[10], OUT[20]), (OUT[11], OUT[19]), (OUT[32], OUT[29])]
    if m.detail:
        def joint(a, b):
            m.box((a[0]+b[0])/2, (a[1]+b[1])/2, 29.6, hypot(b[0]-a[0], b[1]-a[1])-.8, .55, .1,
                  SEAM, atan2(b[1]-a[1], b[0]-a[0]), bottom=False)
        for a, b in west+east+south+piers:
            joint(a, b)
        for (a, b), (c, d), parts in [(piers[0], piers[1], 5), ((OUT[32], OUT[29]), (OUT[31], OUT[30]), 4),
                                     (east[0], east[1], 5), (east[1], east[2], 6), (west[0], west[1], 5)]:
            for k in range(1, parts):
                t = k/parts
                joint(tuple(p+(q-p)*t for p, q in zip(a, c)), tuple(p+(q-p)*t for p, q in zip(b, d)))
    # Low ridge lights run down both southern piers.
    for a, b in [P([(-135, -384), (-290, -527)]), P([(158, -376), (229, -426)])]:
        m.box((a[0]+b[0])/2, (a[1]+b[1])/2, 29.6, hypot(b[0]-a[0], b[1]-a[1]), 2.6, 1, PANE,
              atan2(b[1]-a[1], b[0]-a[0]), top=metal("8f9a9c"), bottom=False)


# Fixed links: first group follows individual footprint records, second is estimated.
LINKS = [((-78, -220), (-129, -206)), ((86, -217), (147, -243)), ((131, -101), (172, -147)),
         ((207, 31), (256, 0)), ((158, -357), (221, -346)), ((214, -402), (276, -393)),
         ((242, -430), (268, -424)), ((236, -439), (259, -455)), ((228, -444), (225, -477)),
         ((191, -418), (191, -492)), ((134, -378), (133, -437)), ((80, -354), (70, -391)),
         ((-246, -462), (-289, -416)), ((-278, -571), (-277, -635)), ((-306, -571), (-342, -624)),
         ((-340, -571), (-389, -613)), ((-362, -569), (-428, -580)),
         ((-155, -50), (-203, -80)), ((246, 88), (295, 58)), ((168, -36), (215, -74)),
         ((-112, -329), (-155, -284)), ((-184, -406), (-228, -362)), ((-306, -515), (-350, -470)),
         ((-116, -389), (-68, -411)), ((-168, -437), (-128, -474)), ((-250, -548), (-203, -562)),
         ((-262, -567), (-230, -613))]


def bridges(m):
    for i, (a, b) in enumerate(LINKS):
        a, b = P([a, b])
        length = hypot(b[0]-a[0], b[1]-a[1])
        t = atan2(b[1]-a[1], b[0]-a[0])
        c, s = cos(t), sin(t)
        m.box((a[0]+b[0])/2-c*.8, (a[1]+b[1])/2-s*.8, 5, length+1.6, 4.2, 3.8, washed("c9c8c2"), t,
              top=metal("d6d5cd"), bottom=m.detail)
        m.column(*b, 0, 3.4, 9.3, metal("b9bbb8"), 8 if m.detail else 4)
        if m.detail:
            for side in (-1, 1):
                w = m.wall(a, b) if side == 1 else m.wall(b, a)
                w.panel(w.length/2, 6.4, w.length-5, 1.5, PANE, 2.16)
            for k in (.35, .7):
                m.box(a[0]+(b[0]-a[0])*k, a[1]+(b[1]-a[1])*k, 0, .9, 2.6, 5, DARK, t, top=False, bottom=False)
            # Short docking arms are estimated and stay clear of aircraft lanes.
            for bend in ((-.75, .75) if length > 45 else (.5,)):
                u, v = cos(t+bend), sin(t+bend)
                m.box(b[0]+u*10.5, b[1]+v*10.5, 4.4, 15, 3.1, 3, washed("bfc3c4"), t+bend)
                m.box(b[0]+u*17, b[1]+v*17, 0, 1.2, 2.2, 4.4, DARK, t+bend, top=False, bottom=False)


def build(m):
    concourse(m)
    headhouse(m)
    main_roof(m)
    bridges(m)
