"""Cirrus Logic headquarters, 800 West Sixth Street, Austin, Texas.

Six floors of zinc and glass beside Shoal Creek, joined over a passage to a
garage on West Avenue. +Y runs up West Avenue. Zero is 142.4 m, NAVD88.
"""
from art import curtain, glass, lit_stone, metal, window
from architecture import mechanical

PLACE = dict(
    name="Cirrus Logic Headquarters", at=[-97.7506362, 30.2710542], angle=-18,
    group="building", order=140, detail=67,
    view=[1, -14, 11, 18.15, 57, -42], anchor=[0, -36, 28.5],
    # Stays inside the one municipal outline, clear of every neighbour.
    replace=[[(-14, -64), (16, -66), (16, 63), (-14, 63), (-14, -2), (2, -2), (2, -14), (-14, -14)]],
    clear=[[(-20, -66), (18, -69), (18, 65), (-19, 65), (-19, -2), (2, -2), (2, -14), (-18, -14)]],
)

ZINC = "a29a8f"
SOFFIT = "8a7462"
FRAME = "bfc5c5"
SPANDREL = metal("8d999d")
ROOF = "d3d4cf"
DARK = glass("34454f")
LIT = window("66706e")
BAND = curtain("55707d")
CONCRETE = "bdb5a6"
LIME = lit_stone("cdbf9f")
STEEL = metal("4b4f51")

EAVE, NORTH = 26.1, 28.1          # lidar roof tiers
TIERS = [(17.55, 21.4, 25.15), (9.55, 13.4, 17.05), (5.75, 9.0)]
RHYTHM = [(2.25, 1.75), (.85, .95), (1.5, 1.15), (.85, 1.65), (2.25, 1.2), (1.45, .95), (.85, 1.5)]
E0, E1 = (17.4, -56.5), (18.5, 4.3)


def east(v):
    return (E0[0]+(E1[0]-E0[0])*(v-E0[1])/(E1[1]-E0[1]), v)


def tall_windows(m, wall, tier, seed, skip=(), start=.9, end=None):
    """Irregular vertical windows, usually spanning two office floors."""
    end = wall.length-.7 if end is None else end
    s, i = start, seed*3
    while True:
        width, gap = RHYTHM[i % len(RHYTHM)]
        if s+width > end:
            return
        c = s+width/2
        blocked = any(a < s+width+.25 and b > s-.25 for a, b in skip)
        if not blocked:
            low, high = tier[0], tier[-1]
            wall.panel(c, low-.1, width+.2, high-low+.2, FRAME, .07)
            for f, (a, b) in enumerate(zip(tier, tier[1:])):
                a2 = a+(.33 if f else 0)
                b2 = b-(.33 if f < len(tier)-2 else 0)
                on = (i*7+f*5+seed*11+i*i) % 11 < 2
                wall.panel(c, a2, width, b2-a2, LIT if on else DARK, .13)
                if m.detail and width > 2:
                    wall.panel(c-width*.17, a2, .09, b2-a2, FRAME, .18)
            if len(tier) > 2:
                wall.panel(c, tier[1]-.28, width, .56, SPANDREL, .13)
        s += width+gap
        i += 1


def seams(m, wall, z, top, a=0, b=None):
    """Shadow lines at every other course of the horizontal zinc cladding."""
    if m.detail:
        b = wall.length if b is None else b
        for j in range(1, int((top-z)/1.1)):
            wall.panel((a+b)/2, z+1.1*j, b-a, .06, "8c857b", .035)


def curtain_bay(m, wall, a, b, floors, out, seed):
    """Aluminium framed glass with an individual tint for each occupied bay."""
    n = max(2, round((b-a)/1.5))
    step = (b-a)/n
    wall.panel((a+b)/2, floors[0], b-a, floors[-1]-floors[0], SPANDREL, out+.02)
    for f, (z, t) in enumerate(zip(floors, floors[1:])):
        for i in range(n):
            on = (i//2*3+f*4+seed) % 7 < 2
            wall.panel(a+step*(i+.5), z+.55, step-.1, t-z-.8, LIT if on else DARK, out+.08)
        if m.detail:
            wall.panel((a+b)/2, z+1.25, b-a, .07, FRAME, out+.13)


def railing(m, path, z):
    if m.detail:
        for h in (.45, 1.02):
            m.rail([(*p, z+h) for p in path], .035, "aeb5b5", 4)
        for a, b in zip(path, path[1:]):
            w = m.wall(a, b)
            n = max(1, round(w.length/2.2))
            for i in range(n+1):
                m.beam(w.pt(w.length*i/n, z), w.pt(w.length*i/n, z+1.02), .035, "aeb5b5", 4)


def offices(m):
    # The west side steps with the creek. The bridge joins the upper floors.
    west = [(-14.3, -12.3), (-14.3, -28.7), (-16.6, -28.7), (-16.6, -38), (-18.4, -38),
            (-18.4, -52.2), (-20.2, -52.2), (-21.4, -65.3)]
    corner = [(19, -69.1), (19, -60.8), (13.7, -60.8), (13.7, -56.5)]
    top = corner+[E0, east(-4.5), (2.8, -4.5), (2.8, -12.3)]+west
    m.prism(top, 9.3, EAVE-.35, ZINC, cap=False)
    m.cap(top, 9.3, SOFFIT)
    m.cap(top, EAVE-.35, ROOF)
    for w in m.walls(top):
        w.box(w.length/2, EAVE-.35, w.length, .35, .35, ZINC, -.175)
    # A level lower, the south-east corner is open for two floors.
    q = -69.1+16*3.8/40.4
    lower = [(3, q), (3, -58), (13.7, -58), (13.7, -56.5), E0, east(-12.3)]+west
    m.prism(lower, 5.2, 9.3, ZINC, cap=False)
    m.cap(lower, 5.2, SOFFIT)

    walls = m.walls(top)
    south, end = walls[-1], walls[0]
    L = south.length
    for t, tier in enumerate(TIERS[:2]):
        skip = [(L-11.6, L-3.5)] if t == 0 else [(0, 6.1)]
        tall_windows(m, south, tier, t+1, skip, start=.8)
    tall_windows(m, m.wall(west[-1], (3, q)), TIERS[2], 5, start=5, end=23)
    seams(m, south, 9.3, EAVE)
    # Two projecting glass bays on Sixth Street, one wrapping the creek corner.
    for a, b, z, h, floors, seed in ((L-11.5, L-3.6, 17.4, 8, (17.4, 21.4, 25.4), 2),
                                     (0, 6, 9.4, 7.9, (9.4, 13.4, 17.3), 0)):
        south.box((a+b)/2, z, b-a, .95, h, SPANDREL, .475)
        curtain_bay(m, south, a, b, floors, .95, seed)
    side = walls[-2]
    side.box(side.length-2.5, 9.4, 5, .8, 7.9, SPANDREL, .4)
    curtain_bay(m, side, side.length-5, side.length, (9.4, 13.4, 17.3), .8, 3)
    # The narrow West Avenue end is entirely glass below a thin eave.
    curtain_bay(m, end, .15, end.length-.15, (9.4, 13.4, 17.4, 21.4, 25.4), .06, 1)
    end.box(end.length/2, EAVE-.25, end.length+.8, 1.0, .25, STEEL, .5)
    for z in (13.3, 17.3, 21.3):
        m.box(15.5, -58.65, z, 3.2, 4.2, .22, STEEL)
        railing(m, [(17.05, -60.7), (17.05, -56.6)], z+.22)

    # Long east elevation, including the bridge and the office beyond it.
    m.box(17.0, -.1, -2.2, 2.9, 8.8, EAVE+2.2, ZINC, top=ROOF)
    flank = m.wall(E0, E1)
    for t, tier in enumerate(TIERS[:2]):
        tall_windows(m, flank, tier, t+2)
    seams(m, flank, 9.3, EAVE)
    for a, b in ((0, 44.2), (52, flank.length)):
        tall_windows(m, flank, TIERS[2], 4, start=a+.7, end=b-.5)

    # Creek elevation and the three terraces cut into it.
    for i, w in enumerate(m.walls(west)[:-1]):
        if w.length > 4:
            for t, tier in enumerate(TIERS):
                corner_bay = i == len(west)-2 and t == 1
                tall_windows(m, w, tier, i+t+1, start=.6,
                             end=w.length-(5.2 if corner_bay else .5))
            seams(m, w, 5.2, EAVE)
    m.box(-15.5, -20.6, 5.2, 2.4, 16.2, 12.3, ZINC, top=ROOF)
    bay = m.wall((-16.7, -12.5), (-16.7, -28.7))
    for tier, seed in ((TIERS[1], 3), (TIERS[2], 6)):
        tall_windows(m, bay, tier, seed)
    for z in (9.2, 13.2, 17.2):
        deck = [(-16.5, -37.9), (-16.5, -28.8), (-18.9, -28.8), (-19.6, -37.9)]
        m.prism(deck, z, z+.35, STEEL, "a29484")
        m.cap(deck, z, SOFFIT)
        rail = m.wall(deck[2], deck[3])
        rail.panel(rail.length/2, z+.35, rail.length, 1.05, glass("7d98a0"), .02)
    # Courtyard sides of the passage.
    for a, b in (((2.8, -12.3), (-14.3, -12.3)),):
        w = m.wall(a, b)
        for t, tier in enumerate(TIERS):
            tall_windows(m, w, tier, t+4)


def ground(m):
    # Limestone plinth, recessed shops and the open colonnade.
    plinth = [(18.2, -67.9), (18.2, -61.5), (17.0, -56), (17.9, -12.5), (-13.8, -12.5),
              (-13.8, -28), (-17.8, -38), (-20.8, -64.2)]
    m.prism(plinth, -4.6, 1.1, LIME, "aaa79c")
    shops = [(12.4, -62.2), (12.4, -52), (17.3, -52), east(-12.4), (-12.6, -12.4), (-12.6, -34),
             (-15.4, -38), (-16.6, -59.7)]
    m.prism(shops, 1.1, 5.2, ZINC, cap=False)
    for i in (0, 4, 6, 7):
        w = m.walls(shops)[i]
        curtain_bay(m, w, .2, w.length-.2, (1.1, 5.2), .05, i)
    w = m.wall((17.3, -52), east(-12.4))
    tall_windows(m, w, (1.7, 4.9), 2)
    # Glazed mezzanine tucked below the corner.
    mezz = [(3, -66.9), (12.9, -67.2), (12.9, -58), (3, -58)]
    m.prism(mezz, 4.9, 9.3, SPANDREL, cap=False)
    m.cap(mezz, 4.9, SOFFIT)
    for w in m.walls(mezz)[:2]:
        w.panel(w.length/2, 5.7, w.length-.2, 3.1, BAND, .07)
        if m.detail:
            for j in range(1, round(w.length/1.6)):
                w.panel(j*1.6, 5.7, .08, 3.1, FRAME, .12)
    n = 12 if m.detail else 6
    for x, y, h in ((17.6, -67.5, 9.3), (9.5, -66.7, 4.9), (2.5, -66.1, 4.9), (-4.5, -65.5, 5.2),
                    (-11.5, -64.8, 5.2), (-18.6, -63.6, 5.2), (-18.4, -56.2, 5.2),
                    (-17.0, -49, 5.2), (-16.8, -42, 5.2)):
        m.column(x, y, -4 if x < -16 else -2, .5, h+(4 if x < -16 else 2), CONCRETE, n, cap=False)
    # Entry steps and the raised walk along West Avenue.
    for i in range(4 if m.detail else 1):
        m.box(18.5+.35*i, -60.2, -1.6, .8+.35*i, 5.4, 2.4-.38*i, "bab5a8", bottom=False)
    m.box(19.3, -33.5, -2, 2.2, 38, 2.8, LIME, top="bab5a8", bottom=False)
    railing(m, [(20.2, -52.3), (20.2, -14.6)], .8)

    # Restaurant deck above the bank, under pale stretched canopies.
    deck = [(-26, -55), (-20.3, -55), (-17.8, -38), (-15.8, -27), (-24, -27), (-26.5, -40)]
    m.prism(deck, .65, 1.1, STEEL, "9d8b77")
    m.cap(deck, .65, "68645e")
    railing(m, [deck[1], deck[0], deck[5], deck[4], deck[3]], 1.1)
    for x, y in ((-24.6, -52), (-24.9, -40), (-23, -29)):
        m.column(x, y, -5.8, .42, 6.45, CONCRETE, n, cap=False)
    for k, (y, shift) in enumerate(((-49.4, 0), (-41.6, .1), (-33.6, 1.6))):
        x0, x1 = -26+shift, (-19.1, -18.9, -17.1)[k]
        a, b = y-3.75, y+3.75
        for (u, zu), (v, zv) in (((x0, 5.0), ((x0+x1)/2, 5.75)), (((x0+x1)/2, 5.75), (x1, 5.25))):
            m.quad((u, a, zu), (v, a, zv), (v, b, zv), (u, b, zu), "e6e2d6")
        for q in (a+.2, b-.2):
            m.beam((x0+.2, q, 1.1), (x0+.2, q, 5.0), .08, "d0d1cc", 5)
        if m.detail:
            m.light((x0+x1)/2, y, 4.5, 4.2, "ffb975", True)
    m.light(8, -64, 4.4, 7, "ffd49b")
    m.light(17, -8.4, 7.5, 6, "ffd49b")


def garage(m):
    body = [(15.5, -4.5), (15.5, 34.2), (13.3, 34.2), (13.3, 39.4), (15.5, 39.4), (15.5, 65.5),
            (-14.2, 65.5), (-14.2, -4.5)]
    m.prism(body, -4, NORTH-.4, CONCRETE, ROOF)
    for w in m.walls(body):
        w.box(w.length/2, NORTH-.4, w.length, .35, .4, ZINC, -.175)
    walls = m.walls(body)
    # Glass top floors over pale panels with narrow vertical openings.
    south, back, north = walls[7], walls[6], walls[5]
    curtain_bay(m, back, .5, back.length-.5, (18.2, 22.8, 27.3), .05, 2)
    curtain_bay(m, south, .3, 9, (22.8, 27.3), .05, 3)
    for w, a, b, z, top in ((south, .6, 16.6, 1, 22), (north, .8, 29, 2, 26.6)):
        c = round((b-a)/2.9)
        for i in range(c):
            s = a+(b-a)*(i+.5)/c
            for j in range(3):
                h = (top-z)/3
                w.panel(s+(.55 if j % 2 else -.4), z+h*j+.3, .8, h-.6, DARK, .08)
    # Lower terrace of the garage, with open parking levels facing the creek.
    ledge = [(-14.2, -1.7), (-14.2, 65.5), (-19.6, 65.5), (-19.6, -1.7)]
    m.prism(ledge, -5, 16.2, CONCRETE, "b6ab98")
    m.box(-19.25, 31.9, 16.2, .7, 67.2, 1.3, CONCRETE, bottom=False)
    for y in (-1.45, 36.2, 65.25):
        m.box(-16.5, y, 16.2, 4.7, .5, 1.3, CONCRETE, bottom=False)
    creek = m.walls(ledge)[2]
    for j in range(6):
        z = .1+2.75*j
        for k in range(8):
            s = creek.length*(k+.5)/8
            creek.panel(s, z, creek.length/8-.7, 1.45, "3b3d3c", .06)
            if m.detail:
                creek.panel(s, z+.62, creek.length/8-.7, .07, "aeb0aa", .1)

    # Corrugated, perforated zinc hung in front of the West Avenue decks.
    mesh = [(15.5, 4.3), (19.1, 4.3), (19.1, 34.2), (15.5, 34.2)]
    skin = metal("7f7f7b")
    m.prism(mesh, 4.8, 24.4, skin, "9b9a94")
    m.cap(mesh, 4.8, "615e59")
    street = m.walls(mesh)[1]
    for j in range(1, 7):
        street.panel(street.length/2, 4.8+2.8*j, street.length, .3, "9d9b94", .05)
    for i in range(1, 20 if m.detail else 0):
        street.panel(street.length*i/20, 4.8, .07, 19.6, "a4a49f", .09)
    for s, z, w, h in ((6, 21.6, 6.1, .8), (9.2, 14.6, .9, 5.4), (20, 21.6, 6.1, .8), (24.5, 10, .9, 5.4)):
        street.panel(s, z, w, h, "2d3235", .13)
    railing(m, [(19, 4.5), (19, 34)], 24.4)
    drive = m.wall((15.5, 4.3), (15.5, 34.2))
    for s in (6.2, 22.5):
        drive.panel(s, .3, 9.5, 4.1, "25282a", .06)
        m.light(17.2, 4.3+s, 4.1, 4, "ffd296")
    for y in (12, 20, 33.4):
        m.box(18.3, y, -1.5, .8, .8, 6.3, CONCRETE, top=False, bottom=False)
    # Northern bay, and the recess that separates it from the screen.
    m.prism([(15.5, 39.4), (18.4, 39.4), (18.4, 59.4), (15.5, 59.4)], -1.5, 27.1, ZINC, ROOF)
    face = m.wall((18.4, 39.4), (18.4, 59.4))
    for t, tier in enumerate([(18.2, 22.1, 26), (10, 14, 17.6), (3, 6, 9.2)]):
        tall_windows(m, face, tier, t+3)
    seams(m, face, 1, 27)


def roofs(m):
    # Horizontal sunshade along West Avenue, just above the office parapet.
    a, b = -19.5, 34.2
    mid, long = (a+b)/2, b-a
    slats = 9 if m.detail else 5
    for i in range(slats):
        x = 15.9+4.0*i/(slats-1)
        m.box(x, mid, 26.92, .24 if m.detail else .42, long, .16, STEEL)
    ribs = 16 if m.detail else 6
    for i in range(ribs+1):
        m.box(17.9, a+.1+(long-.2)*i/ribs, 26.62, 4.4, .16, .3, STEEL)
    for y in (-15, -5, 10, 20, 30):
        m.box(15.75, y, 25.7, .22, .22, 1.0, STEEL)
    # Lidar heights for the stair, plant rooms and rooftop screens.
    m.box(14.4, -2.4, 25.7, 3.8, 8.2, 3.2, "c7c6bf")
    m.box(-6, 5, NORTH-.4, 6, 8, 2.25, "bcbcb5")
    mechanical(m, .2, 51.2, NORTH-.4, 6.2, 20.6, 2.15, "a8aaa6", "c5c7c2")
    mechanical(m, -8.5, -30, EAVE-.35, 4.4, 15.5, 2.3, "a8aaa6", "c5c7c2")
    mechanical(m, 1.4, -32.4, EAVE-.35, 6.4, 5.6, 2.3, "b3b4af", "c5c7c2")
    m.box(-5.8, -46.4, EAVE-.35, .5, 17, 2.2, "b5b6b0")
    m.box(-.6, -38.6, EAVE-.35, 2.4, 2.4, 1.9, "a4a7a5")


def build(m):
    offices(m)
    ground(m)
    garage(m)
    roofs(m)
