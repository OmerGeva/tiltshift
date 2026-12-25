"""Vizcayne North, 244 Biscayne Boulevard, Miami. The tower without its shared podium."""
from art import circle, glass, metal, warm

PLACE = dict(name="Vizcayne North", at=[-80.188657091, 25.776983884], angle=1.5,
             group="tower", view=[0, 0, 84, 17.55, 60, -142], detail=65,
             replace=[[-20.7, -14.5, 20.7, 14.4]])

WHITE, SHADE, ROOF = "eceeeb", "cfd4d4", "c3c5c1"
STONE, DARKSTONE = "5b3a36", "432b2a"
PANE, DEEP, CROWN = glass("4d7f8d"), glass("35525e"), glass("6fa3ab")
RAIL, FRAME, AWNING = glass("7fb4bd"), metal("dce3e2"), "a5322f"
# One merged tone for slab edge and guard in the overview.
DISTANT = "b5cfd1"
ROOM = warm("7a7462")

# Slab levels: a podium stage, 3 m storeys to the second setback, then taller ones.
LOW = [5.2+3.8*i for i in range(6)]
MID = [28+3*i for i in range(31)]
TOP = [121+3.14*i for i in range(10)]
FLOORS = LOW+MID+TOP
STEP1, STEP2, MAIN, CROWN_TOP, FIN, PEAK = 86, 121, 152.4, 159.5, 167, 168.8




DECK = 28.2  # The shared podium on the live map hides the other three sides below this.
STAGE1 = [(-20.7, -14.5), (-7.4, -14.5), (-7.4, -10.5), (7.3, -10.5), (7.3, -14.5), (20.7, -14.5),
          (20.7, 14.4), (7.3, 14.4), (7.3, 10.6), (-7.4, 10.6), (-7.4, 14.4), (-20.7, 14.4)]
STAGE2 = [(-20.1, -11.5), (-17.4, -11.5), (-17.4, -12.9), (-14, -12.9), (-14, -14.4), (-7.4, -14.4),
          (-7.4, -10.5), (7.3, -10.5), (7.3, -14.4), (14, -14.4), (14, -12.9), (17.4, -12.9),
          (17.4, -11.5), (20.4, -11.5), (20.4, 11.5), (17.4, 11.5), (17.4, 12.9), (14, 12.9),
          (14, 14.3), (7.3, 14.3), (7.3, 10.6), (-7.4, 10.6), (-7.4, 14.3), (-14, 14.3),
          (-14, 12.9), (-17.4, 12.9), (-17.4, 11.5), (-20.1, 11.5)]
STAGE3 = [(-19.6, -8.7), (-17, -8.7), (-17, -9.9), (-7.4, -9.9), (7.3, -9.9), (17, -9.9), (17, -8.7), (20.4, -8.7),
          (20.4, 9), (17, 9), (17, 13.1), (7.3, 13.1), (7.3, 10.6), (-7.4, 10.6),
          (-7.4, 13.1), (-17, 13.1), (-17, 10.6), (-19.6, 10.6)]


def occupied(face, bay, floor):
    n = (face*7919+bay*104729+floor*1299709) & 0xffffff
    n = (n ^ (n >> 7))*2654435761 & 0xffffffff
    return (n >> 13) % 100 < 13


def windows(m, w, key, bays, z0, z1):
    """Glass in vertical runs, cut into storeys by white spandrels."""
    levels = [(i, z) for i, z in enumerate(FLOORS) if z0-.1 <= z < z1-1.6]
    for b, (s, width) in enumerate(bays):
        w.panel(s, z0, width, z1-z0, PANE, .05)
        for i, z in levels:
            if occupied(key, b, i):
                w.panel(s, z+.75, width, 1.7, ROOM, .09)
        if m.detail and width > 1.4:
            w.panel(s, z0, .09, z1-z0, FRAME, .13)
    lo, hi = min(s-t/2 for s, t in bays)-.1, max(s+t/2 for s, t in bays)+.1
    for _, z in levels:
        low = max(z0, z-.62)
        w.panel((lo+hi)/2, low, hi-lo, z+.72-low, WHITE, .17)


def balcony(m, w, s, z, width, depth, ends=False):
    """Slab, glazed guard and, close up, its soffit."""
    a, b = s-width/2, s+width/2
    if m.detail or depth > 1:
        m.quad(w.pt(a, z, depth), w.pt(b, z, depth), w.pt(b, z, 0), w.pt(a, z, 0), SHADE)
    if not m.detail:
        w.panel(s, z-.22, width, 1.1, DISTANT, depth)
        return
    w.panel(s, z-.22, width, .27, WHITE, depth)
    w.panel(s, z+.05, width, 1.0, RAIL, depth)
    if m.detail:
        m.quad(w.pt(a, z-.22, 0), w.pt(b, z-.22, 0), w.pt(b, z-.22, depth), w.pt(a, z-.22, depth), SHADE)
    if ends and depth > .8:
        for p, q, u in ((0, depth, a), (depth, 0, b)):
            m.quad(w.pt(u, z-.22, p), w.pt(u, z-.22, q), w.pt(u, z+1.05, q), w.pt(u, z+1.05, p), RAIL)


def stacks(m, w, key, spans, z0, z1, depth, ends=False):
    """Balconies over a dark run of doors, with a few rooms lit behind."""
    for b, (s, width) in enumerate(spans):
        w.panel(s, z0, width, z1-z0, DEEP, .04)
        for i, z in enumerate(FLOORS):
            if z0-.1 <= z < z1-.9:
                if occupied(key+40, b, i):
                    w.panel(s-width*.2, z+.1, width*.42, 2.3, ROOM, .1)
                balcony(m, w, s, z, width, depth, ends)


def parapet(m, ring, z, h=1.0):
    if m.detail:
        for w in m.walls(ring):
            w.box(w.length/2, z, w.length, .3, h, WHITE, -.15)


def stage(m, ring, z0, z1):
    m.prism(ring, z0, z1, WHITE, cap=ROOF)
    parapet(m, ring, z1)


def long_side(m, w, key, z0, z1, flip):
    """One 13 m shoulder: window, balcony slot, two more windows."""
    at = (lambda s: w.length-s) if flip else (lambda s: s)
    windows(m, w, key, [(at(1.75), 1.9)], z0, z1)
    windows(m, w, key+1, [(at(7.6), 2.0), (at(10.9), 1.8)], z0, z1)
    stacks(m, w, key, [(at(4.7), 2.5)], z0, z1, .75, True)


def bay(m, side, z0, z1, reach):
    """Bowed balconies on the narrow end."""
    x = 20.7 if side > 0 else -20.7
    plan = [(x, -4.4), (x+side*(reach-1.5), -4.1), (x+side*reach, -2.2),
            (x+side*reach, 2.2), (x+side*(reach-1.5), 4.1), (x, 4.4)]
    if not m.detail:
        plan = [plan[0], plan[2], plan[3], plan[5]]
    if side < 0:
        plan.reverse()
    face = m.wall((x, -4.4*side), (x, 4.4*side))
    face.panel(4.4, z0, 8.4, z1-z0, DEEP, .05)
    for u in (1.1, 7.7):
        face.panel(u, z0, 1.3, z1-z0, WHITE, .1)
    front = [m.wall(a, b) for a, b in zip(plan, plan[1:])]
    for i, z in enumerate(FLOORS):
        if not z0-.1 <= z < z1-.9:
            continue
        if occupied(60+side, 0, i):
            face.panel(3.1, z+.1, 2.4, 2.3, ROOM, .14)
        m.cap(plan, z, SHADE)
        if m.detail:
            m.cap(plan[::-1], z-.22, SHADE)
        for w in front:
            if not m.detail:
                w.panel(w.length/2, z-.22, w.length, 1.1, DISTANT, 0)
                continue
            w.panel(w.length/2, z-.22, w.length, .27, WHITE, 0)
            w.panel(w.length/2, z+.05, w.length, 1.0, RAIL, 0)


def tower(m):
    stage(m, STAGE1, 0, STEP1)
    stage(m, STAGE2, STEP1, STEP2)
    stage(m, STAGE3, STEP2, MAIN)
    first, second, third = m.walls(STAGE1), m.walls(STAGE2), m.walls(STAGE3)
    # Shoulders beside the recessed centre on both long fronts.
    for key, i, flip in ((1, 0, False), (4, 4, True), (7, 6, False), (10, 10, True)):
        long_side(m, first[i], key, 5.2, STEP1, flip)
    for key, i, flip in ((1, 4, False), (4, 8, True), (7, 18, False), (10, 22, True)):
        at = (lambda s, w=second[i]: w.length-s) if flip else (lambda s: s)
        windows(m, second[i], key, [(at(4.8), 2.0)], STEP1, STEP2)
        stacks(m, second[i], key, [(at(1.8), 2.6)], STEP1, STEP2, .75, True)
    for key, i in ((13, 2), (14, 10), (15, 16), (16, 24)):
        windows(m, second[i], key, [(1.7, 2.0)], STEP1, STEP2)
    for key, i in ((1, 2), (4, 4), (7, 10), (10, 14)):
        w = third[i]
        windows(m, w, key, [(w.length*.17, 1.9), (w.length*.83, 1.9)], STEP2, MAIN)
        stacks(m, w, key, [(w.length*.5, 3.6)], STEP2, MAIN, .9, True)
    # Narrow ends: a broad corner window and a slim one, either side of the bay.
    for key, side in ((20, 1), (24, -1)):
        w = first[5 if side > 0 else 11]
        windows(m, w, key, [(3.1, 3.3), (7.6, .95), (w.length-7.6, .95), (w.length-3.1, 3.3)], 5.2, STEP1)
        w = second[13 if side > 0 else 27]
        windows(m, w, key, [(2.6, 2.1), (w.length-2.6, 2.1)], STEP1, STEP2)
        w = third[7 if side > 0 else 17]
        stacks(m, w, key, [(2.6, 3.8), (w.length-2.6, 3.8)], STEP2, MAIN, 1.0, True)
        bay(m, side, DECK, STEP1, 3.1)
        bay(m, side, STEP1, STEP2, 1.9)
    # Broad terraces wrap the corners just above the first setback.
    for sx in (-1, 1):
        for sy in (-1, 1):
            corner = [(sx*14, sy*11.5), (sx*20.7, sy*11.5), (sx*20.7, sy*14.4), (sx*14, sy*14.4)]
            if sx*sy < 0:
                corner.reverse()
            for z in (88, 91, 94):
                m.prism(corner, z-.25, z, WHITE, cap=SHADE, bottom=m.detail)
                if z < 94:
                    for w in m.walls(corner):
                        w.panel(w.length/2, z, w.length, 1.05, RAIL, 0)


def centre(m):
    """Paired balconies filling the recess on each long front."""
    south = m.wall((-7.4, -10.5), (7.3, -10.5))
    north = m.wall((7.3, 10.6), (-7.4, 10.6))
    high = m.wall((-7.4, -9.9), (7.3, -9.9))
    pair = [(3.65, 6.9), (11.05, 6.9)]
    stacks(m, south, 30, pair, 5.2, 76, 3.6)
    stacks(m, south, 31, pair, 76, STEP2, 1.9)
    stacks(m, high, 32, pair, STEP2, 149.3, 2.5, True)
    stacks(m, north, 34, pair, 16.6, 107, 3.6)
    stacks(m, north, 35, pair, 107, MAIN, 2.0)
    # The rib between the pairs reads as one continuous white line.
    for w, z0, z1, d in ((south, 5.2, 76, 3.75), (south, 76, STEP2, 2.05), (high, STEP2, 150, 2.65),
                         (north, 16.6, 107, 3.75), (north, 107, MAIN, 2.15)):
        w.box(7.35, z0, .5, d, z1-z0, WHITE, d/2)


def glazed(m, ring, z0, z1, floors):
    """Teal curtain wall with a white frame."""
    m.sides(ring, z0, ring, z1, CROWN)
    for w in m.walls(ring):
        n = max(1, round(w.length/(1.6 if m.detail else 5.2)))
        for i in range(n+1):
            w.panel(min(max(w.length*i/n, .1), w.length-.1), z0, .2, z1-z0, FRAME, .06)
        for i in range(floors+1):
            if m.detail or i % 3 == 0 or i == floors:
                w.panel(w.length/2, min(z0+(z1-z0)*i/floors, z1-.28), w.length, .28, FRAME, .09)


def crown(m):
    block = [(-8.9, -10.3), (9, -10.3), (9, 10.7), (-8.9, 10.7)]
    glazed(m, block, MAIN, CROWN_TOP, 2)
    m.cap(block, CROWN_TOP-.6 if m.detail else CROWN_TOP, ROOF)
    parapet(m, block, CROWN_TOP-.6, .6)
    # A slim glazed blade runs the length of the tower and shows at both ends.
    blade = [(-19.9, -3.7), (19.9, -3.7), (21.2, -2.2), (21.2, 2.2),
             (19.9, 3.7), (-19.9, 3.7), (-21.2, 2.2), (-21.2, -2.2)]
    inner = [(-19.6, -3), (19.6, -3), (20.4, -1.9), (20.4, 1.9),
             (19.6, 3), (-19.6, 3), (-20.4, 1.9), (-20.4, -1.9)]
    glazed(m, blade, STEP2, FIN, 15)
    m.cap(blade, FIN, FRAME, holes=[inner[::-1]])
    m.sides(inner[::-1], 162, inner[::-1], FIN, SHADE)
    m.cap(inner, 162, ROOF)
    # Raised plant screen across the middle, with the lift core inside.
    for y0, y1 in ((-7.2, -3.7), (3.7, 7.2)):
        m.box(.1, (y0+y1)/2, CROWN_TOP-.6, 10.2, y1-y0, FIN-CROWN_TOP+.6, WHITE, top=ROOF, bottom=False)
    m.box(.1, 0, 162, 7.6, 9.1, PEAK-162, WHITE, top=ROOF, bottom=False)
    for x in (-10.4, 10.7):
        m.box(x, 5.9, MAIN, 3.6, 4.2, 165.5-MAIN, WHITE, top=ROOF, bottom=False)
    for x in (-13.5, 14):
        m.box(x, 0, 162, 5.5, 3.4, 1.6, metal("9ba3a4"), bottom=False)
    if m.detail:
        for x in (-1.5, 1.7):
            for y in (-2.1, 2.1):
                m.cap(circle(x, y, 1.15, 12), PEAK+.04, "555d60")
        for x, y in ((-4.5, -8.8), (4.5, -8.8), (-4.5, 9), (4.5, 9)):
            m.box(x, y, CROWN_TOP-.6, 3, 1.5, 1.2, metal("a8afae"), bottom=False)
        for x, y in ((-13, 7.8), (13.5, 7), (-13, -7), (13.5, -7)):
            m.box(x, y, MAIN, 2.4, 1.6, 1.3, metal("a8afae"), bottom=False)


def portal(m, w, s, width, height, depth):
    """Dark red stone entry frame with a blank fascia."""
    w.box(s, 0, width, depth, height, STONE, depth/2, top=DARKSTONE)
    n = 3
    for i in range(n):
        u = s+(i-1)*width*.3
        w.panel(u, .3, width*.2, 7.6, DEEP, depth+.05)
        w.panel(u, .3, width*.2, 3, warm("8d7652"), depth+.09)
        w.panel(u, height-5, width*.2, 2.9, DEEP, depth+.05)
        if m.detail:
            w.panel(u, 3.3, width*.2, .22, FRAME, depth+.12)
            w.panel(u, .3, .1, 7.6, FRAME, depth+.12)
    if m.detail:
        for i in range(6):
            w.box(s+(i-2.5)*width*.15, height-1.8, .28, .25, 1.2, FRAME, depth+.13)


def street(m):
    walls = m.walls(STAGE1)
    portal(m, m.wall((7.3, 10.6), (-7.4, 10.6)), 7.35, 14.6, 16.2, 4.3)
    # Shops under canvas awnings face Northeast 3rd Street.
    for w in (walls[6], walls[10]):
        for i, s in enumerate((2.6, 6.7, 10.8)):
            w.panel(s, .4, 3.4, 3.1, DEEP, .06)
            if i % 2 == 0:
                w.panel(s, .4, 3.4, 2.4, warm("8a7a5c"), .1)
            m.quad(w.pt(s-1.8, 3.4, 1.15), w.pt(s+1.8, 3.4, 1.15),
                   w.pt(s+1.8, 4.4, .08), w.pt(s-1.8, 4.4, .08), AWNING)
            if m.detail:
                w.panel(s, 3.1, 3.6, .3, AWNING, 1.15)
                w.panel(s, .4, .1, 3.1, FRAME, .14)
        # Louvred plant floor at the level of the podium roof.
        for s in (4.2, w.length-4.2):
            w.panel(s, 25.1, 5, 1.8, "68777b", .21)
    m.light(0, 16.4, 3, 9, "ffd49a")


def build(m):
    tower(m)
    centre(m)
    crown(m)
    street(m)
