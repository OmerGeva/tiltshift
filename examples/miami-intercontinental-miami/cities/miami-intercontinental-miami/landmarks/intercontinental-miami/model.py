"""InterContinental Miami, 100 Chopin Plaza. A folded travertine tower on its bayfront deck.

Plan points are metres on the Florida East grid, moved to the tower and turned
to true north by PLACE. Heights are above the street at 1.4 m NAVD88.
"""
from math import cos, hypot, radians, sin
from art import ashlar, edges, glass, leaf, metal, rectangle, shingle, warm, water


def at(*points):
    """Survey grid to model. The tower sits at the origin."""
    return [(x+11, y) for x, y in points]


# Three long window walls, each followed by a folded blank corner.
TOWER = at((-19.85, 21.85), (-35.85, -8.4), (-30.75, -11.05), (-27.65, -15.9), (-27.65, -21.6),
           (6.85, -20.2), (6.4, -14.5), (9.15, -9.55), (13.9, -6.55), (-4.25, 22.55), (-9.15, 19.5), (-15, 19.3))
WINDOW_WALLS = dict(west=0, south=4, northeast=8)
DECK = at((-119.8, -61.5), (27, -60), (32.6, -53.5), (32.6, 3), (25.2, 3), (25.2, 15.8), (2, 15.2), (-25, 14),
          (-34.6, 14), (-36, 9.6), (-41.9, 10.6), (-43.7, 14.4), (-51.9, -5), (-58.4, 5.2), (-64.4, -3.7),
          (-73.5, 13.8), (-75, 8), (-84.6, 8), (-88, 3), (-122, 2))
PAVILION = at((-72.5, 30.2), (-79.7, 17), (-73.5, 13.8), (-64.4, -3.7), (-58.4, 5.2), (-51.9, -5),
              (-43.7, 14.4), (-37.8, 19), (-46, 31))
PYLONS = [at((-44, 14.4), (-41.9, 10.6), (-35.6, 9.4), (-34.4, 14.4), (-37.8, 19)),
          at((-83.7, 11), (-82.2, 7.4), (-75.2, 7.6), (-73.6, 14.2), (-79.7, 17))]
BAY_BLOCK = at((25.2, 2.8), (29.4, 2.8), (32.2, 4.4), (32, 15.8), (30, 18.5), (25.2, 16.9))
OUTLINE = at((-119.8, -61.5), (27, -60), (32.6, -53.5), (32.6, 15.8), (30, 18.5), (25.2, 16.9), (2, 15.2),
             (-4.25, 22.55), (-9.15, 19.5), (-15, 19.3), (-19.85, 21.85), (-24, 14), (-34.6, 14.4),
             (-37.8, 19), (-46, 31), (-72.5, 30.2), (-79.7, 17), (-84.6, 8), (-88, 3), (-122, 2))
GROUND = at((-120, -62.5), (27.5, -61), (33.6, -54), (33.6, 17), (31, 27.3), (1, 27.3), (-4, 24),
            (-20.5, 23.3), (-24.5, 20.5), (-37.5, 20.5), (-45.5, 32), (-73.2, 31.2), (-81, 17.5), (-85.6, 9), (-88.6, 4), (-122.2, 3))

PLACE = dict(name="InterContinental Miami", at=[-80.18548266, 25.77241961], angle=-.352,
             group="attraction", view=[-12, -4, 43, 17.7, 58, 205], detail=60,
             replace=[OUTLINE], lot=dict(ground=GROUND, surface="plaza"))

TRAVERTINE = ashlar("cdb497")
PALE = ashlar("dcc8ad")
SHADE = ashlar("a68e74")
PANE = glass("55686f")
DARK = glass("2f3a40")
VOID = "38332e"
ROOF = "cfc8bb"
PAVING = "c3b19b"
STEEL = metal("a9aca9")
TILE = shingle("c0714c")
GRASS = "7f9660"

ROOM, STOREY, BAY = 23.42, 2.615, 4.1   # centre of the first spandrel, floor and window pitch
DECK_TOP, PARAPET, ROOF_TOP = 18.35, 109.35, 108.15
ROOMS = [(ROOM+STOREY*k+.5, ROOM+STOREY*(k+1)-.5) for k in range(27)]
GRAND = (94.5, 99.7)      # tall suites below the plant floor
PLANT = (101.3, 104.25)   # open louvres, north-facing walls only


def openings(name, bay):
    """Window heights in one bay, from the bottom up."""
    rows = [(19.5, 22.85)] + ROOMS + [GRAND]
    if name != "south":
        rows.append(PLANT)
    if (name, bay) in {("west", 0), ("west", 1), ("northeast", 6), ("northeast", 7)}:
        rows = [(10.8, 13.6), (14.6, 17.5)] + rows   # below the deck, at the north prow
    return rows


def occupied(wall, bay, row):
    n = (wall*37+bay*bay*11+row*row*7+bay*row*5+row*3) % 41
    return n in (2, 9, 17, 28, 36)


def tower(m):
    walls = m.walls(TOWER)
    fronts = set(WINDOW_WALLS.values())
    for i, w in enumerate(walls):
        if i not in fronts or not m.detail:
            w.panel(w.length/2, 0, w.length, PARAPET, TRAVERTINE, 0)
    for j, (name, i) in enumerate(WINDOW_WALLS.items()):
        w = walls[i]
        first = (w.length-7*BAY)/2
        half = 1.38
        if m.detail:   # stone piers in front of recessed glass
            stops = [0] + [first+BAY*b+q for b in range(8) for q in (-half, half)] + [w.length]
            for a, b in zip(stops[::2], stops[1::2]):
                w.panel((a+b)/2, 0, b-a, PARAPET, TRAVERTINE, 0)
        for b in range(8):
            s, floor = first+BAY*b, 0
            rows = openings(name, b)
            for r, (low, high) in enumerate(rows):
                plant = (low, high) == PLANT
                tint = VOID if plant else warm("9a8a72") if occupied(j, b, r) else PANE
                if not m.detail:
                    w.panel(s, low, 2*half, high-low, tint, .06)
                    continue
                deep = -1.1 if plant else -.3
                w.panel(s, floor, 2*half, low-floor, TRAVERTINE, 0)
                w.panel(s, low, 2*half, high-low, tint, deep)
                m.quad(w.pt(s-half, low), w.pt(s+half, low), w.pt(s+half, low, deep), w.pt(s-half, low, deep), PALE)
                m.quad(w.pt(s-half, low), w.pt(s-half, low, deep), w.pt(s-half, high, deep), w.pt(s-half, high), SHADE)
                m.quad(w.pt(s+half, low, deep), w.pt(s+half, low), w.pt(s+half, high), w.pt(s+half, high, deep), SHADE)
                m.quad(w.pt(s-half, high, deep), w.pt(s+half, high, deep), w.pt(s+half, high), w.pt(s-half, high), SHADE)
                if high-low > 3 and not plant:
                    w.panel(s, (low+high)/2-.07, 2*half, .14, STEEL, deep+.05)
                floor = high
            if m.detail:
                w.panel(s, floor, 2*half, PARAPET-floor, TRAVERTINE, 0)
        if name != "south":   # blank sign field, no lettering
            w.panel(w.length/2, 105.35, w.length-4.6, 2.55, PALE, .1)
    roof(m)


def roof(m):
    """Parapet, sunken cooling yard along the bay side and the lift house."""
    inner = [(x*.975, y*.975) for x, y in TOWER]
    for (a, b), (c, d) in zip(edges(TOWER), edges(inner)):
        m.quad((*a, PARAPET), (*b, PARAPET), (*d, PARAPET), (*c, PARAPET), PALE)
        m.quad((*d, ROOF_TOP), (*c, ROOF_TOP), (*c, PARAPET), (*d, PARAPET), TRAVERTINE)
    yard = at((-11, 11.8), (-7, 5.2), (-2.3, -1.8), (5.2, -9.4), (7.7, -2.9), (-5.4, 15.5), (-11, 15.5))
    m.cap(inner, ROOF_TOP, ROOF, [yard])
    m.cap(yard, 100.6, "766f67")
    for a, b in edges(yard):
        m.quad((*b, 100.6), (*a, 100.6), (*a, ROOF_TOP), (*b, ROOF_TOP), SHADE)
    turn = radians(-58)
    ux, uy = cos(turn), sin(turn)
    for k, (x, y) in enumerate(at((-4.8, 11.6), (-.7, 4.5), (3.2, -2.2))):
        m.box(x, y, 100.6, 5.3, 5.5, 5, "8d908b", turn, bottom=False)
        m.column(x, y, 105.6, 2, .45, STEEL, 12 if m.detail else 6, cap="4b4f4e")
        if m.detail:
            m.box(x, y, 106.08, 3.7, .28, .06, "b9b5ab", turn+.4, bottom=False)
            m.box(x, y, 106.08, .28, 3.7, .06, "b9b5ab", turn+.4, bottom=False)
        if k < 2:   # walls between the three wells
            m.box(x+ux*4.05-uy*.5, y+uy*4.05+ux*.5, 100.6, .7, 8.4, 7.6, ROOF, turn, bottom=False)
    x, y = at((-10.4, 6.4))[0]
    m.box(x, y, ROOF_TOP, 8.4, 4.6, 3.3, PALE, turn, ROOF, False)
    m.beam((x-2, y+3, 111.4), (x-2, y+3, 113.85), .09, STEEL, 4)
    x, y = at((-15.2, -1.7))[0]
    m.box(x, y, ROOF_TOP, 4.4, 2.5, 1.6, STEEL, radians(-27), bottom=False)
    a, b = at((-19.3, -2), (-13.7, -5.2))
    m.box((a[0]+b[0])/2, (a[1]+b[1])/2, ROOF_TOP, hypot(a[0]-b[0], a[1]-b[1]), .35, 3.4, PALE, radians(-29.7), bottom=False)
    if m.detail:
        for x, y, w, d, h in ((-18.7, -6.7, 2.3, 2, 1.1), (-16.2, -6.5, 1.5, 1, 1.3), (-9, -7.7, 1, .6, .9),
                              (-4, -3, 1.4, 1, 1.4), (-2.7, -6.3, 1.1, 1.1, 1.6), (-5.2, -.6, 1.3, 1, 1.2)):
            m.box(x+11, y, ROOF_TOP, w, d, h, STEEL, radians(-27), bottom=False)


def deck(m):
    m.cap(DECK, DECK_TOP, PAVING)
    walls = m.walls(DECK)
    for i, w in enumerate(walls):
        w.panel(w.length/2, 0, w.length, DECK_TOP+.65, TRAVERTINE, 0)
        if i in (0, 1, 2, 5, 17, 18):
            w.box(w.length/2, DECK_TOP, w.length, .45, .7, PALE, -.24)
    # Bay front: a glazed promenade floor and a long open terrace under the deck.
    bay = walls[2]
    span = bay.length-4
    bay.panel(bay.length/2, 12.3, span, 4.1, DARK, .06)
    bay.panel(bay.length/2, .5, span, 6.3, DARK, .06)
    for k in range(8):
        s = 2+span*k/7
        bay.box(s, 0, 1.1, .7, 16.4, TRAVERTINE, .3)
    bay.box(bay.length/2, 6.8, bay.length-1, .9, 5.5, TRAVERTINE, .3)
    bay.box(bay.length/2, 16.4, bay.length-1, .9, 1.1, PALE, .3)
    for k in (1, 4, 5):
        bay.panel(2+span*(k+.5)/7, 1, 3.4, 3.4, warm("b08c5e"), .1)
    # Park side, between the tower and the bay block.
    north = walls[5]
    north.panel(11, 12.3, 19, 4.1, DARK, .06)
    if m.detail:
        for k in range(5):
            north.box(1.7+k*4.65, 12.3, .8, .5, 4.1, TRAVERTINE, .2)
        for k in range(3):
            north.panel(5+k*6, 5, 3.6, 2.8, DARK, .06)
    m.prism(BAY_BLOCK, 0, 20.45, TRAVERTINE, PALE)
    # Raised garden toward the park, west service canopy.
    m.prism(at((2, 15.2), (30.8, 18.4), (30.6, 26.6), (2, 26.6)), 0, 2.3, TRAVERTINE, GRASS)
    m.prism(at((-34.4, 14), (-24.2, 14), (-21.5, 19.4), (-34.4, 19.4)), 0, 7.2, TRAVERTINE, GRASS)


def garden(m):
    """What stands on the deck: event lawn, pool terrace and the tiled bay wing."""
    z = DECK_TOP+.06
    m.cap(at((-113, -56.5), (-38.5, -56.5), (-38.5, -21.5), (-113, -21.5)), z, GRASS)
    x, y = at((17, -42))[0]
    m.box(x, y, z, 10.4, 20, .1, PALE, bottom=False)
    m.box(x, y, z+.1, 8.4, 17.6, .06, water("4aa9bd"), bottom=False)
    x, y = at((29.7, -39))[0]
    m.box(x, y, DECK_TOP, 5.6, 25.6, 3.5, "e2d2b8", top=False, bottom=False)
    eaves, ridge = rectangle(x, y, 7, 27, 0), rectangle(x, y, .5, 23, 0)
    m.prism(eaves, DECK_TOP+3.4, DECK_TOP+5.6, TILE, roof=ridge)
    x, y = at((28.4, -23))[0]
    m.column(x, y, DECK_TOP, 3.9, 3.7, "e2d2b8", 8, cap=False, phase=.3927)
    m.column(x, y, DECK_TOP+3.6, 4.7, 2.7, TILE, 8, .3, phase=.3927)
    if m.detail:
        for w in m.walls(rectangle(*at((29.7, -39))[0], 5.6, 25.6))[1::2]:
            w.row(8, DECK_TOP+.6, 2.2, 2, lambda i: warm("b99768") if i in (1, 4, 5) else PANE, .8)
        for w in m.walls([(x+3.9*cos(radians(22.5+45*k)), y+3.9*sin(radians(22.5+45*k))) for k in range(8)]):
            w.panel(w.length/2, DECK_TOP+.6, 2.1, 2.3, PANE)
        for k in range(7):
            for px in (10.9, 23):
                m.box(px+11, -49+k*2.3, z, 1.9, .7, .35, "eee9dd", bottom=False)
    for px, py, w, d in ((-31, -25, 6, 5), (-22, -29.5, 8, 2.6), (-11.5, -29.5, 9, 2.6)):
        m.box(px+11, py, DECK_TOP, w, d, .9, leaf("5e7a4a"), bottom=False)
    for px, py, h in ((-32, -50, 9.5), (-29, -46.5, 7.8), (-10, -34.5, 8), (-5.5, -33.5, 8.4), (-8, -51, 8.2),
                      (0, -36, 7.2), (-36, -20, 5), (3, -52.5, 6), (-92, -50, 5)):
        m.tree(px+11, py, DECK_TOP, h, "palm")
    for px, py, h in ((-110, -8, 10.5), (-105, -11, 8), (-114, -12, 7.5)):
        m.tree(px+11, py, DECK_TOP, h)
    # The three-sided skylight over the lobby.
    base = at((-70.6, -18), (-45.2, -17), (-58.4, 5.2))
    peak = (*at((-58, -10.2))[0], 23.3)
    for a, b in edges(base):
        m.tri((*a, 18.5), (*b, 18.5), peak, glass("56665f"))
        m.beam((*a, 18.5), peak, .3, PALE, 4)
        if m.detail:
            m.beam((*a, 18.55), (*b, 18.55), .25, PALE, 4)
            for k in range(1, 6):
                t = k/6
                foot = [p+(q-p)*t for p, q in zip(a, b)]
                near, u = (a, t*2) if t <= .5 else (b, (1-t)*2)
                tip = [p+(q-p)*min(u, .97) for p, q in zip((*near, 18.5), peak)]
                m.beam((*foot, 18.52), tip, .09, STEEL, 3)


def pavilion(m):
    """The entrance hall and drive between its two stone pylons."""
    m.cap(PAVILION, 14.3, "83948a")
    walls = m.walls(PAVILION)
    for i, w in enumerate(walls):
        if i in (2, 3, 4, 5):   # these walls face the higher deck
            continue
        w.panel(w.length/2, 6, w.length, 8.6, TRAVERTINE, 0)
        w.box(w.length/2, 14.2, w.length, .7, .5, PALE, -.3)
        if i == 6:
            w.panel(w.length/2, 0, w.length, 6, TRAVERTINE, 0)
            continue
        w.panel(w.length/2, 0, w.length, 6, DARK, -3.2)
        m.quad(w.pt(0, 6, -3.2), w.pt(w.length, 6, -3.2), w.pt(w.length, 6), w.pt(0, 6), SHADE)
        n = max(2, round(w.length/6))
        for k in range(n+1):
            w.box(.6+(w.length-1.2)*k/n, 0, 1.1, 1.1, 6, TRAVERTINE, -.6)
        for k in range(1, n, 2):
            w.panel((w.length-1.2)*(k+.5)/n+.6, .3, 2.6, 3.3, warm("c79a61"), -3.1)
        if i in (0, 7, 8):
            w.panel(w.length/2, 8.2, w.length*.55, 2.4, DARK, .06)
    n = walls[8]
    for s in (7, 19):
        m.light(*n.xy(s, -.5), 4.6, 9, "ffc98a")
    for ring in PYLONS:
        m.prism(ring, 0, 20.45, TRAVERTINE, PALE)


def build(m):
    tower(m)
    deck(m)
    garden(m)
    pavilion(m)
