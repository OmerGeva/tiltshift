"""The Westin Austin Downtown, 310 East Fifth Street. Original interpretation.

X follows Fifth Street towards Trinity, Y runs up San Jacinto Boulevard.
Roof tiers and outer faces come from the 2017 laser survey. The facade
composition is drawn by eye and simplified. Hotel lettering is omitted.
"""
from art import clear_glass, curtain, glass, lit, metal, pavers, warm, water, window
from details import planter

PLACE = dict(name="The Westin Austin Downtown", at=[-97.7403286, 30.266638], angle=-17.8,
             group="building", view=[-3, -4, 33, 18.2, 57, 52], detail=60,
             replace=[[0, 0, 4, 4]], anchor=[-8, -4, 71])

W, E, S, N = -20.6, 21.4, -19.9, 19.2      # outer faces
X, Y = -.8, .3                            # inner corner of the L-shaped tower
BASE, ROOMS, DECK = 5.4, 15.5, 61.03      # podium, first guest floor, pool deck
FLOORS = 15
RISE = (DECK-ROOMS)/FLOORS
LOW, HIGH = 65.3, 69.1                    # the two upper roofs

SILVER, CHARCOAL = "aeb4b8", metal("3c424b")
MID, CONCRETE, ROOF = metal("858b90"), "85847f", "bdbbb4"
CLAY, FRAME = "a9573d", metal("aab3b9")
PANE = glass("41618a")
ROOMLIGHT = (window("4b6482"), warm("526a84"))
SHEET = curtain("56789a")


def pane(face, column, floor):
    """The same scattered rooms are occupied at either level of detail."""
    k = (face*53 + column*37 + floor*floor*11 + floor*column*7 + floor*29) % 41
    return ROOMLIGHT[k % 2] if k < 9 else PANE


def rect(a, b, c, d):
    return [(a, c), (b, c), (b, d), (a, d)]


def shell(m, ring, z, top, paints):
    for w, tint in zip(m.walls(ring), paints):
        if tint:
            w.panel(w.length/2, z, w.length, top-z, tint, 0)


def parapet(m, a, b, z, h, tint):
    """A thin upstand kept inside the outer face."""
    w = m.wall(a, b)
    w.box(w.length/2, z, w.length, .3, h, tint, -.15)


def rooms(m, w, face, column, s, floors, *, double=True):
    for i in floors:
        z = ROOMS+i*RISE+.5
        for j, d in enumerate((-1.18, 1.18) if double else (0,)):
            w.panel(s+d, z, 1.94, 2.12, pane(face, column+j, i), .06)
            if m.detail:
                w.panel(s+d, z-.1, 2.06, .1, FRAME, .09)


def strips(w, marks, tint):
    """Staggered vertical metal bands, two to four storeys tall."""
    for s, floor, count in marks:
        w.panel(s, ROOMS+floor*RISE, .52, count*RISE, tint, .045)


def mullions(m, w, a, b, z, top, across, rise):
    if not m.detail:
        return
    n = max(1, round((b-a)/across))
    for i in range(n+1):
        w.panel(a+.05+(b-a-.1)*i/n, z, .09, top-z, FRAME, .11)
    for i in range(1, round((top-z)/rise)):
        w.panel((a+b)/2, z+i*rise, b-a, .13, FRAME, .125)


def south(m):
    w = m.wall((W, S), (E, S))
    # Glazed corner, lower ballroom front and the inverted L of glass.
    for a, b, z, top in ((0, 3.1, ROOMS, DECK), (0, 16.7, BASE, ROOMS),
                         (12.2, 16.7, ROOMS, DECK-RISE*.55),
                         (16.7, 23.2, DECK-2.55*RISE, DECK-RISE*.55)):
        w.panel((a+b)/2, z, b-a, top-z, SHEET, .05)
        mullions(m, w, a, b, z, top, 1.55, RISE if z >= ROOMS else 3.35)
    rooms(m, w, 0, 0, 8.4, range(FLOORS))
    rooms(m, w, 0, 2, 20.1, range(FLOORS-3))
    rooms(m, w, 0, 4, 28.2, range(FLOORS))
    rooms(m, w, 0, 6, 34.8, range(FLOORS), double=False)
    strips(w, ((5.6, 1, 3), (11.2, 4, 2), (5.6, 10, 3), (22.7, 0, 3), (25.4, 5, 3),
               (31, 8, 3), (36.7, 1, 3), (39.6, 10, 3), (41.2, 4, 3), (25.4, 11, 2)), CHARCOAL)
    strips(w, ((11.2, 0, 2), (5.6, 6, 3), (17.2, 1, 4), (22.7, 8, 3), (31, 2, 3),
               (36.7, 6, 3), (39.6, 0, 3), (31, 13, 2), (40.5, 7, 2), (17.2, 8, 2)), MID)
    if m.detail:
        for i in range(FLOORS+1):
            for a, b in ((3.1, 12.2), (23.2, E-W)):
                w.panel((a+b)/2, ROOMS+i*RISE-.05, b-a, .06, MID, .052)
    # Tall meeting-room bays, louvres above.
    for s in (20.1, 28.2):
        w.panel(s, 6, 4.5, 7.2, SHEET, .05)
        w.panel(s, 13.2, 4.5, 1.05, MID, .05)
        mullions(m, w, s-2.25, s+2.25, 6, 13.2, 1.5, 2.4)
    # Lobby frontage and the clear canopy over the kerb.
    for i in range(7):
        s = 12.9+i*2.95
        w.panel(s, .15, 2.8, 4.35, warm("77706a") if i in (1, 3, 4) else PANE, .06)
        if m.detail:
            w.panel(s, 3.15, 2.8, .1, FRAME, .09)
            w.panel(s-1.44, .15, .1, 4.35, FRAME, .1)
    w.panel(37.2, .1, 6, 4.2, CHARCOAL, .06)
    if m.detail:
        for i in range(6):
            w.panel(37.2, .6+i*.62, 5.8, .1, MID, .09)
    w.box(24.8, 4.72, 15.8, .24, .34, FRAME, 3.4)
    w.box(24.8, 4.72, 15.8, .24, .34, FRAME, .2)
    a, b = w.xy(16.9, 3.3), w.xy(32.7, 3.3)
    c, d = w.xy(32.7, .3), w.xy(16.9, .3)
    m.quad((*a, 5.12), (*b, 5.12), (*c, 5.12), (*d, 5.12), clear_glass("a8cfc9"))
    for i in range(7 if m.detail else 3):
        s = 17+15.6*i/(6 if m.detail else 2)
        w.box(s, 4.76, .15, 3.1, .27, FRAME, 1.8)
    for s in (20.5, 24.8, 29.1):
        m.light(*w.pt(s, 4.4, 1.8), 5, "ffd09a", m.detail)


def west(m):
    w = m.wall((W, N), (W, S))
    full = w.length
    w.panel(2.75, -1, 5.5, HIGH+1.5, CONCRETE, .04)
    w.panel(full-1.55, ROOMS, 3.1, DECK-ROOMS, SHEET, .05)
    mullions(m, w, full-3.1, full, ROOMS, DECK, 1.55, RISE)
    w.panel((14.2+full)/2, BASE, full-14.2, ROOMS-BASE, SHEET, .05)
    mullions(m, w, 14.2, full, BASE, ROOMS, 1.65, 3.35)
    # Dark returns where the ribbed wall meets both sheets of glass.
    w.panel(full-2.85, ROOMS, .5, DECK-ROOMS, CHARCOAL, .13)
    w.panel((14.2+full-2.6)/2, ROOMS-.5, full-16.8, .5, CHARCOAL, .13)
    for k, s in enumerate((10, 19, 28)):
        rooms(m, w, 1, k*2, s, range(FLOORS+1))
    strips(w, ((7.2, 0, 3), (12.8, 3, 2), (7.2, 7, 3), (16.2, 4, 3), (21.8, 0, 2),
               (16.2, 11, 3), (25.2, 6, 3), (30.8, 2, 3), (33.2, 8, 3), (12.8, 11, 3),
               (30.8, 12, 3), (21.8, 8, 2)), MID)
    # Service bay with stacked louvres north of the restaurant.
    for s in (8.7, 11.3):
        for z, h, tint in ((3.4, 2.4, MID), (5.9, 2.5, PANE), (8.5, .8, MID),
                           (10.2, 2.8, PANE), (13.1, .9, MID)):
            w.panel(s, z, 1.7, h, tint, .06)
    if m.detail:
        for i in range(1, 9):
            w.panel(2.75, i*7.7, 5.5, .06, "7b7a75", .055)


def restaurant(m):
    """Terracotta street base with an open corner under the glass."""
    c, d = -17.2, -16.6
    m.quad((W, S, BASE), (W, d, BASE), (c, d, BASE), (c, S, BASE), "b87546")
    m.quad((W, S, .17), (c, S, .17), (c, d, .17), (W, d, .17), pavers("c6c2ba"))
    m.column(W+1, S+1, -1, .36, BASE+1, "777a7b", 12 if m.detail else 6)
    for a, b, door in (((c, d), (c, S), True), ((W, d), (c, d), True)):
        w = m.wall(a, b)
        w.panel(w.length/2, -1, w.length, BASE+1, "a6673e", 0)
        w.panel(w.length/2, .1, 1.9, 3.7, warm("827260"), .06)
    m.light(W+1.9, S+1.8, 4.7, 5, "ffc684", m.detail)
    runs = ((m.wall((c, S), (-9.3, S)), (1.7, 4.2, 6.7)),
            (m.wall((W, 4.9), (W, d)), (2, 5.6, 9.2, 12.8, 16.4, 19.6)))
    for k, (w, openings) in enumerate(runs):
        w.panel(w.length/2, -1, w.length, BASE+1, CLAY, .12)
        w.box(w.length/2, BASE-.16, w.length, .34, .22, CHARCOAL, .1)
        for i, s in enumerate(openings):
            w.panel(s, .3, 1.75, 3.7, warm("7a6958") if (i+k) % 3 == 1 else PANE, .17)
            if m.detail:
                w.panel(s, 2.9, 1.75, .09, CHARCOAL, .2)
                w.panel(s, .3, .09, 3.7, CHARCOAL, .2)
                w.box(s+1.25, 2.2, .13, .16, 1.05, lit("ffe1b0"), .23)
        if m.detail:
            for i in range(1, 7):
                w.panel(w.length/2, i*.72, w.length, .035, "84422f", .135)
    w = runs[1][0]
    # Street awnings and a planted edge to the terrace.
    for s in (3.8, 11, 18):
        w.box(s, 3.95, 4.4, 1.5, .24, CHARCOAL, .8)
    if m.detail:
        for i in range(6):
            w.box(2+i*3.4, 0, 2.5, .55, .75, "666b6c", 2)
            w.box(2+i*3.4, .75, 2.3, .4, .4, "66894c", 2)
    m.box(-18.9, S-.1, BASE-.42, 3.8, 1.6, .28, CHARCOAL)


def rear(m):
    """Plain concrete backs and the lower block along the alley."""
    m.prism(rect(X, E, Y, 19.3), -1, 17.75, CONCRETE, ROOF)
    parapet(m, (E, Y), (E, 19.3), 17.75, 1.65, CONCRETE)
    parapet(m, (E, 19.3), (X, 19.3), 17.75, 1.65, CONCRETE)
    north = m.wall((X, N), (W, N))
    north.panel(13.6, 20.5, 1.1, 46.5, PANE, .05)
    inner = m.wall((E, Y), (X, Y))
    side = m.wall((X, Y), (X, N))
    end = m.wall((E, S), (E, Y))
    for i in range(1, FLOORS):
        z = ROOMS+i*RISE+.5
        for k, s in enumerate((3.2, 7.4, 11.6, 15.8)):
            inner.panel(s, z, 1.75, 2, pane(2, k, i), .05)
        for k, s in enumerate((6.5, 11, 15.5)):
            side.panel(s, z, 1.75, 2, pane(3, k, i), .05)
        end.panel(10.1, z, 1.75, 2, pane(4, 0, i), .05)
    strips(end, ((3.1, 2, 3), (8.5, 6, 3), (16.7, 9, 3), (12, 0, 3)), CHARCOAL)
    strips(end, ((5.7, 8, 3), (14.2, 4, 3), (18.3, 1, 3)), MID)
    if m.detail:
        for w in (north, inner, side):
            for i in range(3, 9):
                w.panel(w.length/2, i*7.7, w.length, .06, "7b7a75", .035)
        alley = m.wall((E, 19.3), (X, 19.3))
        for s in (4.5, 15):
            alley.panel(s, .1, 3.8, 3.7, CHARCOAL, .05)


def crown(m):
    # Pool terrace, opened exactly where the water sits.
    pool = rect(5, 12.4, -17.8, -14.4)
    deck = [(W, S), (E, S), (E, -7.7), (-3.3, -7.7), (-3.3, -14.9), (-10.4, -14.9),
            (-10.4, -11.9), (W, -11.9)]
    m.cap(deck, DECK, pavers("c4b9a7"), [pool[::-1]])
    m.cap(pool, DECK-.12, water("50b9ca"))
    for a, b in zip(pool, pool[1:]+pool[:1]):
        w = m.wall(a, b)
        w.box(w.length/2, DECK, w.length+.4, .34, .09, "e7e4da", .17)
    # Lounge pavilion, lower roofs and the taller plant block.
    volumes = ((rect(-3.3, E, -7.7, Y), LOW, (SHEET, SILVER, CONCRETE, None)),
               (rect(-10.4, X, 1.5, N), LOW, (None, CONCRETE, CONCRETE, None)),
               (rect(-10.4, -3.3, -14.9, -9.7), LOW, (SILVER, SILVER, None, None)),
               (rect(W, -10.4, -11.9, N), HIGH, (SHEET, SILVER, CONCRETE, CHARCOAL)),
               (rect(-10.4, -3.3, -9.7, 1.5), HIGH, (SILVER, SILVER, SILVER, None)))
    for ring, top, paints in volumes:
        shell(m, ring, DECK, top, paints)
        m.cap(ring, top, ROOF)
    m.quad((-3.3, Y, LOW), (X, Y, LOW), (X, 1.5, LOW), (-3.3, 1.5, LOW), ROOF)
    front = m.wall((-3.3, -7.7), (E, -7.7))
    mullions(m, front, 0, front.length, DECK, LOW, 2.05, 2.8)
    # The roof and west wall reach past the lounge as an open frame.
    m.box((W-10.4)/2, -13.4, HIGH-.7, 10.2, 3, .7, CHARCOAL, top=ROOF)
    m.box(W+.2, -13.4, DECK, .4, 3, HIGH-.7-DECK, CHARCOAL, top=False)
    for a, b, z, h, tint in (((W, N), (W, -14.9), HIGH, .5, CHARCOAL),
                             ((W, -14.9), (-10.4, -14.9), HIGH, .3, CHARCOAL),
                             ((-10.4, N), (W, N), HIGH, .5, CONCRETE),
                             ((X, N), (-10.4, N), LOW, .5, CONCRETE),
                             ((X, 1.5), (X, N), LOW, .5, CONCRETE),
                             ((E, Y), (X, Y), LOW, .5, CONCRETE),
                             ((-3.3, -7.7), (E, -7.7), LOW, .5, SILVER),
                             ((E, -7.7), (E, Y), LOW, .5, SILVER)):
        parapet(m, a, b, z, h, tint)
    # Glass guards, with a solid return beside the planted east end.
    south_edge = m.wall((W, S), (17, S))
    south_edge.panel(18.8, DECK, 37.6, 1.15, clear_glass("a9ced0"), -.12)
    m.wall((W, -14.9), (W, S)).panel(2.5, DECK, 5, 1.15, clear_glass("a9ced0"), -.12)
    south_edge.box(18.8, DECK, 37.6, .24, .14, SILVER, -.12)
    parapet(m, (17, S), (E, S), DECK, 1.5, SILVER)
    parapet(m, (E, S), (E, -7.7), DECK, 1.5, SILVER)
    # Shade cabanas follow the back of the terrace.
    for i in range(5):
        x = 2+i*3.35
        m.box(x, -9.7, DECK+2.2, 2.7, 1.9, .16, "eee9dd")
        if m.detail:
            for sx in (-1.22, 1.22):
                for sy in (-.82, .82):
                    m.box(x+sx, -9.7+sy, DECK, .1, .1, 2.2, MID, top=False, bottom=False)
            m.box(x, -9.5, DECK, 2.1, 1, .45, "d9d5cb")
    for x in (3, 12, 19):
        m.light(x, -12.4, DECK+1.2, 5.5, "ffc98d")
    m.light(-15.5, -14, HIGH-1.4, 5, "ffcf98")
    for y in (-18.2, -15.6, -13):
        if m.detail:
            planter(m, 19.4, y, DECK, .72, "77736b", "5d8650")
        else:
            m.box(19.4, y, DECK, 1.1, 1.1, 1.6, "5d8650")
    if m.detail:
        for i in range(6):
            m.box(5.4+i*1.35, -12.8, DECK, .65, 1.8, .34, "f0ede4")
        for x, y, z, w, d in ((-15.6, 10.5, HIGH, 1.5, 1.2), (-15.2, -4.1, HIGH, 1.8, 1.4),
                              (-7, -4.6, HIGH, 1.3, 1.3), (-5.6, 13.2, LOW, 1.4, 1.4),
                              (-6.4, 6.2, LOW, 1.2, 1), (8.4, -3.6, LOW, 1.4, 1.2)):
            m.box(x, y, z, w, d, .72, "aaa9a3", top="8b8d8c")


def build(m):
    # Main tower. The ground-level corner is recessed below the glass.
    ring = [(W, S), (E, S), (E, Y), (X, Y), (X, N), (W, N)]
    shell(m, ring, BASE, DECK, (SILVER, SILVER, CONCRETE, CONCRETE, CONCRETE, CHARCOAL))
    shell(m, [(-17.2, S), (E, S), (E, Y), (X, Y), (X, N), (W, N), (W, -16.6), (-17.2, -16.6)],
          -1, BASE, (SILVER, SILVER, None, None, CONCRETE, CHARCOAL, None, None))
    south(m)
    west(m)
    restaurant(m)
    rear(m)
    crown(m)
