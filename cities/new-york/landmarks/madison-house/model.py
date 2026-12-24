"""Madison House: white ribs, terraced bays and two opposed sloping crown walls."""
from art import glass, lit, metal, rectangle, window
from details import shrub

PLACE = dict(name="Madison House", at=[-73.98494954, 40.74573956], angle=-28.596,
             group="tower", order=156, detail=84, view=[-14, -8, 128, 16.95, 55, -62],
             anchor=[-14, -8, 245.4], replace=[[-5.55, 2.46, 9, 9]])

RIB = "e9e5e0"
FOLD = "c9c4c0"
FIN = "dcdcda"
PANE = glass("547f8e")
CROWN = glass("36566c")
BELT = "8c999c"
LOUVER = "d3cdc8"
SLOT = "686b70"
GRANITE = "3a3e43"
LINING = "a89f92"
DECK = "8f9292"
LOW, FLOOR = 45.7, 3.6          # first homes, typical storey
DECK_Z = 229.5                  # open plant deck behind the crown


def level(n):
    return LOW + FLOOR * n


def occupied(tag, bay, floor):
    n = tag * 131 + bay * 37 + floor * 59 + bay * floor * 7 + floor * floor * 3
    return (n * 2654435761 >> 9) % 100 < 16


def face(m, tag, a, b, z, ta, tb, ribs=(), step=1.7, inner=None, skin=PANE, joined=False):
    """One curtain-wall plane. Its top slopes from ta to tb.

    ribs holds (position, width) of the white piers. Each gap between piers is
    divided by thin fins. inner is a deck level that exposes the parapet's back.
    A joined face continues the previous plane, which already owns the shared fin.
    """
    w = m.wall(a, b)
    size = w.length

    def top(s):
        return ta + (tb - ta) * s / size

    m.quad(w.pt(0, z), w.pt(size, z), w.pt(size, tb), w.pt(0, ta), skin)

    def strip(s, width, out, tint, rise=0., returns=False):
        l, r = max(0, s - width / 2), min(size, s + width / 2)
        m.quad(w.pt(l, z, out), w.pt(r, z, out),
               w.pt(r, top(r) + rise, out), w.pt(l, top(l) + rise, out), tint)
        if returns:
            m.quad(w.pt(l, z), w.pt(l, z, out), w.pt(l, top(l) + rise, out),
                   w.pt(l, top(l) + rise), tint)
            m.quad(w.pt(r, z, out), w.pt(r, z), w.pt(r, top(r) + rise),
                   w.pt(r, top(r) + rise, out), tint)
            m.quad(w.pt(l, top(l) + rise, out), w.pt(r, top(r) + rise, out),
                   w.pt(r, top(r) + rise), w.pt(l, top(l) + rise), tint)
            m.quad(w.pt(r, top(r)), w.pt(l, top(l)), w.pt(l, top(l) + rise),
                   w.pt(r, top(r) + rise), tint)

    for s, width in ribs:
        strip(s, width, .42, RIB, .3, True)
        if m.detail and width > .9:
            for k in ((-.17, .17) if width > 1.5 else (.12,)):
                strip(s + k * width, .13, .47, FOLD)

    stops = [0.] + [q for s, d in ribs for q in (max(0, s - d / 2), min(size, s + d / 2))] + [size]
    bay = 0
    for l, r in zip(stops[::2], stops[1::2]):
        if r - l < .5:
            continue
        n = max(1, round((r - l) / step))
        pitch = (r - l) / n
        for i in range(n):
            if m.detail and (i or (l == 0 and not joined)):
                strip(l + i * pitch + (.08 if not i else 0), .15, .24, FIN)
            for f in range(50):
                h = level(f)
                if h < z - .1 or h + FLOOR > min(top(l), top(r)) or h > 224:
                    continue
                if occupied(tag, bay, f):
                    w.panel(l + (i + .5) * pitch, h + .62, pitch - .3, 2.7,
                            window("56747d"), .06)
            bay += 1
        if m.detail and r == size:
            strip(size - .08, .15, .24, FIN)

    if m.detail:
        for f in range(1, 56):
            h = level(f)
            if z + .5 < h < min(ta, tb) - .6:
                w.panel(size / 2, h - .1, size, .62, BELT, .1)
    if inner is not None:
        d = -.35
        m.quad(w.pt(size, inner, d), w.pt(0, inner, d), w.pt(0, ta, d), w.pt(size, tb, d), LINING)
        m.quad(w.pt(0, ta), w.pt(size, tb), w.pt(size, tb, d), w.pt(0, ta, d), FIN)


def tower(m):
    z = LOW
    # Lower bays, counterclockwise from the south projection.
    face(m, 1, (-13.4, -27.6), (-5.5, -27.6), z, 232.4, 236.5, [(.7, 1.4), (4, 1), (7.1, 1.6)],
         inner=DECK_Z)
    face(m, 2, (-5.5, -27.6), (-5.5, -18.5), z, 236.5, 234.2, [(1, 2), (8.1, 1.9)],
         inner=DECK_Z)
    face(m, 3, (-5.5, -18.5), (-3.1, -18.5), z, 236.5, 236.5)
    # The matching east and west bays step down in opposite directions.
    for tag, x, core, y, s in ((4, -3.1, -5.5, -18.5, 1), (20, -25.8, -20.5, -.3, -1)):
        end = 9 if s > 0 else -25.8
        y1, y2 = y + s * 14, y + s * 20.3
        face(m, tag, (x, y), (x, y1), z, 236.5, 230.7, [(4.2, 1), (8.8, 1.8), (13.4, 1.2)],
             step=2, inner=DECK_Z)
        face(m, tag+1, (x, y1), (x, y2), z, 225.8, 225.8, joined=True)
        face(m, tag+2, (x, y2), (x, end), z, 215.9, 215.9, joined=True)
        face(m, tag+3, (core, y), (core, y1), DECK_Z, 245.36 if s > 0 else 245, 240.4,
             [(3, 1.2), (7.5, 1.9), (13, 1)], inner=DECK_Z, skin=CROWN)
        face(m, tag+4, (core, y1), (core, y2), 224.7, 240.4, 238.2, [(4.8, .8)],
             inner=DECK_Z, skin=CROWN, joined=True)
        far = abs(end - y2)
        face(m, tag+5, (core, y2), (core, end), level(47), 238.2, 235.8,
             [(1.2, 1.1), (far-.7, 1.4)], inner=DECK_Z, joined=True)
        # Exposed ends of each terrace and the blade-like crown wall.
        for v, lo, hi in ((y1, 224.7, 230.7), (y2, level(47), 225.8)):
            p, q = ((x, v), (core, v))
            m.quad((*p, lo), (*q, lo), (*q, hi), (*p, hi), PANE)
        q = core - s * .35
        lo, hi = 229.5, 245.36 if s > 0 else 245
        m.quad((q, y, lo), (core, y, lo), (core, y, hi), (q, y, hi), RIB)
        for a, b, h in ((y, y1, DECK_Z), (y1, y2, 224.7), (y2, end, level(47))):
            ring = [(core, a), (x, a), (x, b), (core, b)]
            m.cap(ring, h, DECK)
    face(m, 10, (-3.1, 9), (-5.5, 9), z, 215.9, 215.9)

    # North front, with the high recessed terrace above a projecting glass bay.
    face(m, 11, (-5.5, 9), (-6.8, 9), z, 235.8, 235.6, [(.65, 1.3)], inner=DECK_Z)
    face(m, 12, (-6.8, 10.4), (-14.2, 10.4), z, 219.6, 219.6)
    for x, a, b in ((-6.8, 9, 10.4), (-14.2, 10.4, 9)):
        m.quad((x, a, z), (x, b, z), (x, b, 219.6), (x, a, 219.6), PANE)
    m.cap([(-14.2, 9), (-6.8, 9), (-6.8, 10.4), (-14.2, 10.4)], 218.5, DECK)
    face(m, 13, (-6.8, 9), (-14.2, 9), 218.5, 235.6, 234.8, inner=DECK_Z, skin=CROWN)
    if m.detail:
        m.wall((-6.8, 9), (-14.2, 9)).panel(3.7, 218.6, 6.6, 6.2, "2a3a45", .3)
    face(m, 14, (-14.2, 9), (-17.7, 9), z, 234.8, 234.4, [(.65, 1.3)], inner=DECK_Z)
    face(m, 15, (-17.7, 9), (-17.7, -.3), z, 234.4, 235.4, [(.6, 1.2), (5.2, 1)],
         inner=DECK_Z)
    face(m, 16, (-17.7, -.3), (-20.5, -.3), z, 235.4, 235.8, [(.7, 1.4)], inner=DECK_Z)
    face(m, 17, (-20.5, -.3), (-25.8, -.3), z, 236.5, 236.5, [(4.7, 1.2)], inner=DECK_Z)
    face(m, 18, (-25.8, -25.8), (-20.5, -25.8), z, 215.9, 215.9)
    face(m, 19, (-20.5, -25.8), (-13.4, -25.8), z, 235.8, 232.4, [(.7, 1.4), (5.2, 1.1)],
         inner=DECK_Z)
    face(m, 30, (-13.4, -25.8), (-13.4, -27.6), z, 232.4, 232.4)


def roof(m):
    """The open deck, plant room, three round tanks and cooling fans."""
    m.cap([(-20.5, -25.8), (-13.4, -25.8), (-13.4, -27.6), (-5.5, -27.6), (-5.5, 9),
           (-17.7, 9), (-17.7, -.3), (-20.5, -.3)], DECK_Z, DECK)
    m.box(-13.2, -6.5, DECK_Z, 7.2, 14.5, 9.2, "c3bcae", top="dcdad3", bottom=False)
    n = 14 if m.detail else 7
    for x, y in ((-15.3, 5.9), (-11.7, 3.4), (-8.1, 5.9)):
        m.column(x, y, DECK_Z, 1.75, 4.1, "8b6a52", n, cap=False)
        m.column(x, y, DECK_Z+4.1, 1.95, 1, "c09a72", n, .1)
    banks = [(-13, -20.2, 12, 2.5, 9, 2), (-13, -23.7, 12, 2.5, 9, 2),
             (-7.5, -11.5, 2.3, 7.4, 2, 5)]
    for x, y, w, d, nx, ny in banks:
        m.box(x, y, DECK_Z, w, d, 2.5, "e6e8e6", bottom=False)
        if m.detail:
            for i in range(nx):
                for j in range(ny):
                    m.column(x+w*((i+.5)/nx-.5), y+d*((j+.5)/ny-.5), DECK_Z+2.5,
                             .43, .1, "444c52", 7)
    if m.detail:
        m.box(-14.5, -5, DECK_Z+9.2, 1.2, 9, .8, metal("b9c0c2"), bottom=False)
        m.box(-11.5, -9.5, DECK_Z+9.2, 1.8, 3, 1, "a7abaa", bottom=False)
        m.column(-15.8, -1.8, DECK_Z+9.2, .4, 1.8, metal("c5cccd"), 8)


def louvers(m):
    """Unoccupied levels below 150 feet, behind irregular metal blades."""
    plan = [(-25.8, -25.8), (-13.4, -25.8), (-13.4, -27.6), (-5.5, -27.6), (-5.5, -18.5),
            (-3.1, -18.5), (-3.1, 9), (-6.8, 9), (-6.8, 10.4), (-14.2, 10.4),
            (-14.2, 9), (-17.7, 9), (-17.7, -.3), (-25.8, -.3)]
    m.prism(plan, 8.7, LOW, SLOT if m.detail else "aaa6a4", cap=False)
    m.prism(plan, -3.4, 8.7, GRANITE, cap=False)
    tiers = 6
    h = (LOW - 8.7) / tiers
    for i, w in enumerate(m.walls(plan)):
        if not m.detail:
            continue
        n = max(2, round(w.length / .8))
        step = w.length / n
        for j in range(n):
            wide = j % 4 == 0
            w.panel((j+.5)*step, 8.7, step*(.64 if wide else .47), LOW-8.7,
                    RIB if wide else LOUVER, .28 if wide else .16)
            # Blank panels close different portions of the slots by storey.
            if i in (0, 2, 3):
                for k in range(tiers):
                    q = .16 + .13*((j*5+k*3+i) % 5)
                    w.panel((j+.98)*step, 8.7+(k+1)*h-q*h, step*.5, q*h, FOLD, .1)
        for k in range(tiers+1):
            w.panel(w.length/2, 8.7+k*h-.09, w.length, .18, "8c8987", .31)


def portal(m):
    """White 30th Street frame, open above the lounge and roofed at the entry."""
    white = "e4dfda"
    south = -31.1
    for x in (-25.55, -3.55):
        m.box(x, -28.45, -3.4, .7, 5.3, 12.3, white, bottom=False)
    m.box(-14.55, south+.55, 8.9, 22.7, 1.1, 1, white)
    m.box(-19.55, -27.9, 9.05, 11.3, 4.2, .5, white)
    front = m.wall((-25.9, south), (-3.2, south))
    glow = lit("fff0d8")
    front.panel(front.length/2, 9.2, 21.9, .2, glow, .04)
    for s in (.42, front.length-.42):
        front.panel(s, .3, .2, 9.1, glow, .04)
    m.box(-14.55, -28.6, -3.4, 21.3, 4.9, 3.5, "b9b6b0", bottom=False)

    # Two glass rooms project from the dark stone wall.
    for x, y, w, d in ((-19.9, -26.8, 7, 2), (-9.1, -28.3, 7.2, 1.4)):
        m.box(x, y, .1, w, d, 8.4, glass("49616c"), bottom=False)
        wall = m.wall((x-w/2, y-d/2), (x+w/2, y-d/2))
        wall.panel(w/2, .6, w*.62, 3, window("9c7b52"), .05)
        if m.detail:
            for k in range(5):
                wall.panel(.06+(w-.12)*k/4, .1, .09, 8.4, "252b30", .1)
            for z in (3.8, 8.35):
                wall.panel(w/2, z, w, .13, "252b30", .11)
    if m.detail:
        door = m.wall((-22, -27.8), (-17.8, -27.8))
        for s in (0, 2.1, 4.2):
            door.panel(s, .1, .16, 3.2, metal("d5d0c4"), .2)
        door.panel(2.1, 3.2, 4.36, .3, metal("d5d0c4"), .21)
        for i, (x, w, h) in enumerate([(-24.2, 1.7, 1.5), (-15, 1.9, 1.5), (-13, 2, 1),
                                       (-10.9, 2.1, 1.2), (-8.7, 2.2, .95), (-6.4, 2.3, 1.15)]):
            m.box(x, -30.1, 0, w, 1.2, h, "2f343a", bottom=False)
            m.box(x, -30.1, h, w-.3, .85, .32, "5f8a50", bottom=False)
        for x in (-22, -18.6, -15.4):
            m.light(x, -29, 8.7, 3.4, "ffe2b4")
    m.light(-9, -29.6, 3, 5, "ffcf94")


def podium(m):
    """Lower street wings and the planted court, set between older neighbors."""
    tile = "cbc8c2"
    # The Madison Avenue wing is only one storefront wide.
    wings = [([(-3.1, -2.1), (26.1, -2.2), (26.1, 3.7), (-3.1, 4)], (1,), 10.6),
             ([(-3.1, 19.2), (26.1, 18.7), (25.7, 28), (-3.1, 27.95)], (1, 2), 11.4)]
    for plan, fronts, top in wings:
        m.prism(plan, -3.4, top-.7, tile, cap=False)
        m.cap(plan, top-.7, "a3a6a5")
        for i, w in enumerate(m.walls(plan)):
            m.quad(w.pt(0, top-.7), w.pt(w.length, top-.7), w.pt(w.length, top), w.pt(0, top), tile)
            m.quad(w.pt(w.length, top-.7, -.3), w.pt(0, top-.7, -.3),
                   w.pt(0, top, -.3), w.pt(w.length, top, -.3), tile)
            m.quad(w.pt(0, top), w.pt(w.length, top), w.pt(w.length, top, -.3),
                   w.pt(0, top, -.3), RIB)
            if i not in fronts:
                continue
            n = max(1, round(w.length/4.7))
            step = w.length/n
            for j in range(n):
                s = (j+.5)*step
                w.panel(s, .35, step-.7, 5.3, window("8f8264") if j % 3 == 1 else PANE, .07)
                w.panel(s, 6.7, step-.7, 2.9, PANE, .07)
                if m.detail:
                    w.panel(s, .35, .11, 9.25, "343a3e", .13)
                    w.box(j*step+.18, 0, .36, .3, top, RIB, .1)
            if m.detail:
                w.panel(w.length/2, 5.75, w.length, .85, metal("aaa59d"), .2)
    if m.detail:
        m.box(4, 25.5, 10.7, 2.2, 3, 1.5, "b9bcba", bottom=False)
        m.box(3, 1, 9.9, 2, 1.7, 1.2, "b0b3b2", bottom=False)

    # The northwest court stays open to the sky above its 31st Street wall.
    court = [(-17.7, 9), (-3.1, 9), (-3.1, 27.95), (-17.7, 27.9)]
    m.prism(court, -3.4, 5.2, tile, cap="7f8c74")
    w = m.wall((-3.1, 27.95), (-17.7, 27.9))
    w.box(w.length/2, 5.2, w.length, .3, 1.2, RIB, -.15)
    for j in range(3):
        w.panel(2.5+4.8*j, .3, 3.6, 3.9, PANE if j != 1 else metal("77797a"), .07)
    m.quad((-13.4, 12, 5.27), (-8.2, 12, 5.27), (-6.6, 26.6, 5.27), (-12.4, 26.6, 5.27), "d2cabb")
    if m.detail:
        for x, y, r in ((-16.1, 13, 1.1), (-15.7, 17, 1.3), (-15.6, 21.5, 1.2), (-15.2, 25.5, 1.1),
                        (-5.2, 13.8, 1.1), (-4.9, 18, 1.2), (-4.7, 22.4, 1.1)):
            shrub(m, x, y, 5.2, r)
        for x, y, h in ((-15.4, 19.3, 5.5), (-5, 20.3, 5), (-14.8, 23.8, 4.6)):
            m.tree(x, y, 5.2, h)


def build(m):
    podium(m)
    louvers(m)
    portal(m)
    tower(m)
    roof(m)
