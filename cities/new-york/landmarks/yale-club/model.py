"""A limestone, brick and terra-cotta clubhouse beneath a deep copper cornice."""
from art import (ashlar, brick, glass, metal, rectangle, standing_seam, warm,
                 window)

PLACE = dict(name="Yale Club", at=[-73.97752339, 40.75402757], angle=-28.9,
             group="landmark", detail=84, replace=[[0, 0, 9, 9]],
             view=[1, -3, 54, 17.9, 43, -5], anchor=[1, -3, 102])

# Street walls and party walls, measured. The rear steps down around a court.
W, E, S, N = -14.1, 14.1, -16.9, 16.95
COURT, BACK = -4.8, -1.1
TOWER = [(W, S), (E, S), (E, N), (8.6, N), (8.6, 15), (COURT, 15), (COURT, BACK), (W, BACK)]
LOFT = [(W+.02, S+.7), (E-.7, S+.7), (E-.7, N-.02), (8.62, N-.02), (8.62, 14.98),
        (COURT+.02, 14.98), (COURT+.02, BACK-.02), (W+.02, BACK-.02)]

ORDER, BASE, SHAFT, LOGGIA, FRIEZE, ROOF = 12.5, 24.4, 28.1, 69.6, 80.4, 86.1

STONE = ashlar("cfc4ae")
SMOOTH = "d0c5af"
TRIM = "ddd2bd"
TAN = brick("b39d7e")
QUOIN = "a58f71"
PARTY = brick("8f7762")
TERRA = "d2c4a6"
COPPER = metal("79aa92")
SOFFIT = "4b6257"
GREEN = "3c6a5b"
PANE = glass("4a5c61")
IRON = "35534a"


def streets(m):
    """Wall, bay count and first bay edge for 44th Street and Vanderbilt."""
    for k, (w, n, edge) in enumerate(((m.wall((W, S), (E, S)), 6, 2.1),
                                      (m.wall((E, S), (E, N)), 7, 2.2))):
        step = (w.length-2*edge)/n
        yield k, w, n, edge, step, [edge+step*(i+.5) for i in range(n)]


def pane(k, i, j):
    """The same few rooms stay on at either level of detail."""
    v = (i*37+j*61+k*83+i*j*17) % 29
    return window("e8bd82") if v in (3, 11) else warm("cfa877") if v in (7, 19) else PANE


def sash(m, w, s, z, wide, high, paint, out=.05, hood=False):
    if m.detail:
        w.panel(s, z-.14, wide+.34, high+.42, TRIM, out-.025)
    w.panel(s, z, wide, high, paint, out)
    if m.detail:
        w.panel(s, z+high*.48, wide, .09, GREEN, out+.025)
        w.panel(s, z, .06, high, GREEN, out+.03)
        w.box(s, z-.24, wide+.5, .26, .15, TRIM, .13)
        if hood:
            w.box(s, z+high+.3, wide+.85, .42, .24, TRIM, .2)


def balcony(m, w, s, z, wide, deep=.75):
    w.box(s, z-.18, wide, deep, .18, TRIM, deep/2)
    if not m.detail:
        w.panel(s, z, wide, .9, IRON, deep)
        return
    w.box(s, z+.88, wide, .07, .08, IRON, deep-.05)
    for i in range(max(5, round(wide/.42))+1):
        w.panel(s-wide/2+.04+(wide-.08)*i/max(5, round(wide/.42)), z, .055, .9, IRON, deep-.03)


def street_base(m, k, w, n, edge, step, mids):
    mid = w.length/2
    # Rusticated ground and lounge floors, then a tall Tuscan order.
    w.box(mid, -2.5, w.length+.1, .22, 3.3, "8d877c", .06)
    for i, s in enumerate(mids):
        on = i in ((3, 4) if k == 0 else (1, 2, 5))
        paint = warm("d9b384") if on else PANE
        w.arch(s, 5.75, 2.42, 5.0, TRIM, .05, 12 if m.detail else 5)
        w.arch(s, 6.0, 1.95, 4.5, paint, .1, 12 if m.detail else 5)
        if m.detail:
            w.panel(s, 6, .13, 4.3, GREEN, .13)
            for z in (7.25, 8.4, 9.5):
                w.panel(s, z, 1.95, .1, GREEN, .125)
            w.box(s, 5.62, 2.2, .5, .42, IRON, .25, top="5d7d45")
            w.box(s, 10.5, .5, .25, .75, TRIM, .12)
        # Third, fourth and fifth floors all have a different opening.
        for z, high, wide in ((13.4, 2.8, 1.75), (17.0, 2.25, 1.5), (20.15, .72, 1.5)):
            sash(m, w, s, z, wide, high, pane(k, i+2, round(z)))
        balcony(m, w, s, 16.95, 2.3)
        if m.detail:
            w.box(s, 12.6, 2.2, .3, .12, TRIM, .2)
            w.box(s, 13.22, 2.2, .3, .14, TRIM, .2)
            for d in range(6):
                w.panel(s-.85+.34*d, 12.7, .17, .54, TRIM, .26)
            w.panel(s, 22.35, .6, .42, "474c49", .07)
    for i in range(n+1):
        s = edge+step*i
        w.box(s, 12.55, 1.24, .42, 8.55, SMOOTH, .15)
        w.box(s, 21.1, 1.5, .6, .42, TRIM, .2)
        if m.detail:
            w.box(s, 12.5, 1.5, .56, .55, TRIM, .2)
    w.box(mid, 11.65, w.length+.4, .6, .85, TRIM, .1)
    w.box(mid, 21.52, w.length+.3, .42, .24, TRIM, .1)
    w.box(mid, 23.35, w.length+1.1, 1.0, .45, TRIM, .32)
    w.box(mid, 23.8, w.length+1.8, 1.5, .6, SMOOTH, .45, top="aaa694")
    if m.detail:
        for i in range(round(w.length/.62)):
            w.box((i+.5)*w.length/round(w.length/.62), 23.05, .3, .34, .3, TRIM, .17)


def shaft(m, k, w, n, edge, step, mids):
    mid = w.length/2
    for s in (.85, w.length-.85):
        w.panel(s, BASE, 1.7, LOGGIA-BASE, QUOIN, .035)
        if m.detail:
            for i in range(46):
                w.panel(s, BASE+.48+i*.97, 1.7, .11, "7d6b55", .06)
    for i, s in enumerate(mids):
        sash(m, w, s, 24.95, 1.4, 2.15, pane(k, i, 30), hood=True)
        for j in range(13):
            sash(m, w, s, SHAFT+.75+j*3.17, 1.3, 1.72, pane(k, i, j))
    level = SHAFT+.6+11*3.17
    balcony(m, w, mid, level, step*(3 if n == 7 else 2)-1.2, .95)
    for s in (mids[1], mids[-2]):
        balcony(m, w, s, level, 2.1, .95)
    if m.detail and k:
        # Plain shields, with no emblem.
        for s in (mids[1]+step/2, mids[4]+step/2):
            w.box(s, 29.0, .95, .3, 1.2, TRIM, .15)
            w.box(s, 28.55, .55, .26, .45, TRIM, .13)
    w.box(mid, LOGGIA-.35, w.length+.75, .8, .65, TRIM, .12)


def loggia(m, k, w, n, edge, step, mids):
    mid = w.length/2
    back = -.7
    for s in (edge/2-.12, w.length-edge/2+.12):
        w.box(s, LOGGIA, edge-.24, .72, FRIEZE-LOGGIA, TERRA, -.36)
    for i, s in enumerate(mids):
        sash(m, w, s, 70.55, 1.15, 1.35, pane(k, i, 21), back+.06)
        on = (i+k) % 3 == 1
        w.arch(s, 73.3, 2.05, 5.0, TRIM, back+.05, 12 if m.detail else 5)
        w.arch(s, 73.45, 1.62, 4.55, warm("dcae74") if on else PANE, back+.1,
               12 if m.detail else 5)
        if m.detail:
            w.panel(s, 73.45, .1, 4.4, GREEN, back+.13)
            for z in (74.7, 75.9, 77.0):
                w.panel(s, z, 1.62, .09, GREEN, back+.125)
            balcony(m, w, s, 73.3, 2.0, .3)
    for i in range(n+1):
        x, y = w.xy(edge+step*i, -.34)
        m.column(x, y, 70.3, .47, 9.0, TERRA, 12 if m.detail else 5, .4, cap=False)
        w.box(edge+step*i, LOGGIA, 1.2, .72, .7, TRIM, -.35)
        w.box(edge+step*i, 79.75, 1.2, .74, .65, TRIM, -.33)
        if m.detail:
            m.column(x, y, 79.0, .43, .75, TRIM, 10, .62, cap=False)
    w.box(mid, FRIEZE, w.length, .8, 3.0, TERRA, -.4)
    w.box(mid, 81.35, w.length+.4, .3, .22, TRIM, .08)
    if m.detail:
        count = round(w.length/.7)
        for i in range(count):
            w.box((i+.5)*w.length/count, 82.55, .36, .34, .4, TRIM, .16)


def cornice(m):
    # One mitred copper eave, open at the two party walls.
    def ring(d):
        return [(W, S-d), (E+d, S-d), (E+d, N), (E-1, N), (E-1, S+1), (W, S+1)]
    m.prism(ring(.45), 83.0, 83.75, TRIM, cap=False)
    m.prism(ring(.8), 83.75, 84.35, SOFFIT, cap=False, bottom=True)
    m.prism(ring(2.1), 84.95, 85.45, COPPER, cap=False, bottom=True)
    m.prism(ring(2.1), 85.45, 86.0, COPPER, cap="8fae9b", roof=ring(2.35))
    m.prism(ring(.8), 84.35, 84.95, SOFFIT, cap=False)
    if not m.detail:
        return
    for a, b, first in (((W, S), (E+2.1, S), .5), ((E, S-2.1), (E, N), .5)):
        w = m.wall(a, b)
        count = round((w.length-1)/.98)
        for i in range(count+1):
            s = first+(w.length-1)*i/count
            w.box(s, 84.4, .34, 1.25, .55, SOFFIT, 1.35)
            w.box(s, 86, .42, .16, .34, COPPER, 2.2)


def rear(m):
    """Court windows and the plain walls next to the west and north lots."""
    west = m.wall((COURT, 15), (COURT, BACK))
    north = m.wall((COURT, BACK), (W, BACK))
    for k, w, spots in ((2, west, (1.6, 4.9, 9.2, 13.6)), (3, north, (1.8, 4.7, 7.5))):
        for i, s in enumerate(spots):
            for j in range(15):
                small = k == 2 and i == 2
                w.panel(s, 34.8+j*3.17, .7 if small else 1.15, 1.6, pane(k, i, j), .05)
                if m.detail:
                    w.panel(s, 34.62+j*3.17, 1.4, .16, TRIM, .06)
    if m.detail:
        for j in range(14):
            z = 36.3+j*3.17
            west.box(11.4, z, 2.2, .8, .1, "3e423f", .45)
            west.box(11.4, z+.9, 2.2, .06, .06, "3e423f", .82)


def roof(m):
    pale, plant = "aaa496", standing_seam("6f8f78")
    # Terrace-level kitchen and the main plant block west of the dining room.
    m.box(-8.1, -13.45, ROOF, 11.9, 3.7, 3.5, "8ba08c", top="a1a39a")
    m.prism([(W+.05, -11.6), (-3.2, -11.6), (-3.2, BACK-.05), (W+.05, BACK-.05)],
            ROOF, 96.7, TERRA, pale)
    m.box(2.75, -6.4, ROOF, 11.9, 10.4, 9.2, plant, top=pale)
    m.box(1.75, 2.95, ROOF, 13.1, 8.1, 5.2, "8d9788", top="a59d8f")
    m.box(1.85, 11, ROOF, 13.2, 7.9, 10.6, TERRA, top=pale)
    m.box(11.0, 13.2, ROOF, 4.9, 7.4, 4.1, "71897a", top="9da29a")
    front = m.wall((W+.05, -11.6), (-3.2, -11.6))
    for i in range(3):
        front.arch(2.4+3*i, 91.2, 1.4, 3.6, "8f9282", .06, 8 if m.detail else 4)
    side = m.wall((8.45, 7.05), (8.45, 14.95))
    for s in (2.2, 5.6):
        side.arch(s, 91.9, 1.4, 3.5, PANE, .06, 8 if m.detail else 4)

    # Dining room, glazed toward Vanderbilt below a sloping seamed roof.
    y0, y1, x0, x1 = -11.6, 9.4, 8.7, 13.0
    m.box((x0+x1)/2, (y0+y1)/2, ROOF, x1-x0, y1-y0, 2.55, "49695a", top=False, bottom=False)
    awning = standing_seam("c9bda6")
    a, b, c, d = (x0, y0, 91.7), (x1+.3, y0, 88.8), (x1+.3, y1, 88.8), (x0, y1, 91.7)
    m.quad(a, b, c, d, awning)
    m.tri((x0, y0, 88.6), (x1+.3, y0, 88.8), a, "718a7b")
    m.tri((x1+.3, y1, 88.8), (x0, y1, 88.6), d, "718a7b")
    dine = m.wall((x1, y0), (x1, y1))
    for i in range(7):
        dine.panel(1.5+3*i, ROOF+.35, 2.3, 1.85, warm("d8a767") if i in (1, 2, 5) else PANE, .05)

    # The bare white terrace frame seen in the 2024 overhead photograph.
    white = "e7e9e3"
    xs = [-1.9+3.72*i for i in range(5)]
    for x in xs:
        m.box(x, -15.6, ROOF, .2, .2, 2.75, white)
        m.beam((x, -15.6, 88.85), (x, -11.65, 89.6), .09, white, 4)
    for y, z in ((-15.6, 88.85), (-13.6, 89.23), (-11.75, 89.58)):
        m.beam((xs[0], y, z), (xs[-1], y, z), .09, white, 4)
    if m.detail:
        for i in range(12):
            x = xs[0]+(i+.5)*(xs[-1]-xs[0])/12
            m.beam((x, -15.6, 88.85), (x, -11.7, 89.59), .04, white, 4)

    # Two-fan cooling tower on dunnage, and the smaller roof houses.
    m.box(1.6, -6.6, 95.9, 4.3, 7.6, .35, "535b5d")
    m.box(1.6, -6.6, 96.25, 4.0, 7.2, 4.4, "7e898b", top="b9bfbd")
    for y in (-8.4, -4.8):
        m.column(1.6, y, 100.65, 1.45, .5, "9ea7a7", 16 if m.detail else 8, cap="333c40")
        if m.detail:
            for t in range(3):
                m.box(1.6, y, 101.17+t*.012, 2.5, .24, .05, "a7afaf", t*1.047)
            m.column(1.6, y, 101.2, .28, .2, "a7afaf", 8)
    m.box(-4.7, -5, 95.3, 2.9, 6.6, 3.7, "a19d8f", top="b5afa2")
    m.box(-9.4, -9.4, 96.7, 3.2, 2.4, 1.5, "b9bdb6")
    m.column(-10.2, -4, 96.7, .65, 1.2, "c9cac4", 12 if m.detail else 5)
    if not m.detail:
        return
    for i in range(12):
        z = 96.6+i*.33
        for w in m.walls(rectangle(1.6, -6.6, 4.0, 7.2)):
            w.panel(w.length/2, z, w.length-.3, .1, "414b4e", .04)
    for x, y, z, r, h in ((4.6, 3.8, 91.3, .32, 1.1), (-2.2, 1.6, 91.3, .25, .8),
                          (1, 12, 96.7, .3, 1.0), (5.7, -3.4, 95.3, .3, .9)):
        m.column(x, y, z, r, h, "c2c3bd", 10)
    m.box(-11.9, -13.3, 89.6, 2.0, 1.7, 1.0, "aeb3ae")
    m.box(-8.6, -13.3, 89.6, 3.2, 1.3, .9, "959d99")
    # Parapets and plant-room guard rail.
    for ring, z in (([(W+.05, -11.6), (-3.2, -11.6), (-3.2, BACK-.05), (W+.05, BACK-.05)], 96.7),
                    (rectangle(1.85, 11, 13.2, 7.9), 96.7)):
        for w in m.walls(ring):
            w.box(w.length/2, z, w.length, .24, .45, TRIM, -.12)
    # Black terrace railing, just inside the copper cresting.
    path = [(W+.2, S-1.35), (E+1.35, S-1.35), (E+1.35, N-.2)]
    for p, q in zip(path, path[1:]):
        w = m.wall(p, q)
        w.box(w.length/2, 87.02, w.length, .06, .06, "30383a")
        count = round(w.length/.9)
        for i in range(count+1):
            w.panel(w.length*i/count, 86, .055, 1.05, "30383a", 0)
    for i in range(8):
        x, y = (13.65, -9+2.6*i)
        m.box(x, y, 86.1, .55, .55, .5, "343c40")
        m.column(x, y, 86.6, .34, .85, "557047", 6, .1)


def entrances(m):
    van = m.wall((E, S), (E, N))
    mid = van.length/2
    step = (van.length-4.4)/7
    van.panel(mid, .1, 3.0, 3.6, warm("c99a62"), .1)
    van.box(mid, 3.55, 5.2, 2.8, .75, "27344f", 1.4, top="985f45")
    for i in (-3, -2, -1, 1, 2):
        van.panel(mid+i*step, 1.8, 1.45, 1.5, TRIM, .06)
        van.panel(mid+i*step, 1.93, 1.2, 1.24, PANE, .09)
    van.panel(mid+3*step, .1, 1.9, 3.4, "31473f", .07)
    # A dark, unlettered shop band fills most of the side-street frontage.
    side = m.wall((W, S), (E, S))
    side.box(side.length/2, .05, 23.8, .3, 4.25, "2f3331", .12)
    for i in range(7):
        on = i in (2, 5)
        side.panel(3.85+i*3.4, .55, 2.75, 2.55, warm("d7b68a") if on else PANE, .3)
    if not m.detail:
        return
    for i in range(8):
        side.box(2.2+i*3.4, .05, .3, .2, 3.4, "4a5751", .3)
    side.box(side.length/2, 4.2, 24, .6, .16, "444a47", .3)
    for s in (-2.1, 2.1):
        m.beam(van.pt(mid+s, 4.3, 2.4), van.pt(mid+s, 6.9, .15), .04, "343836", 4)
    x, y = van.xy(mid, .22)
    m.ellipsoid(x, y, 11.7, .32, .62, 1.0, TRIM, 8, 5)
    m.light(*van.xy(mid, 2.2), 3.3, 6, "ffc98d")


def build(m):
    # Low rear wing and service yard complete the measured lot.
    m.prism([(W+.03, BACK-1), (COURT+.5, BACK-1), (COURT+.5, 9.4), (W+.03, 9.4)],
            -2.5, 33, PARTY, "8f8b82")
    m.prism([(W+.03, 9), (COURT+.5, 9), (COURT+.5, 15.1), (W+.03, 15.1)],
            -2.5, 11, PARTY, "77766f")
    # Dressed skins face the streets. Brown brick closes the party walls.
    for i, (a, b) in enumerate(zip(TOWER, TOWER[1:]+TOWER[:1])):
        w = m.wall(a, b)
        def skin(low, high, paint):
            m.quad(w.pt(0, low, 0), w.pt(w.length, low, 0),
                   w.pt(w.length, high, 0), w.pt(0, high, 0), paint)
        if i > 1:
            skin(-2.5, ROOF, PARTY)
        else:
            skin(-2.5, BASE, STONE)
            skin(BASE, LOGGIA, TAN)
    m.sides(LOFT, LOGGIA, LOFT, FRIEZE, TERRA)
    m.cap(TOWER, ROOF, "84877f")
    for args in streets(m):
        street_base(m, *args)
        shaft(m, *args)
        loggia(m, *args)
    cornice(m)
    entrances(m)
    rear(m)
    roof(m)
