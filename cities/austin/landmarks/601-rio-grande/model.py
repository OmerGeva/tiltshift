"""601 Rio Grande · painted brick corner with a rooftop pool, Austin, Texas."""
from art import brick, glass, metal, rectangle, water, window
from architecture import mechanical
from details import planter

PLACE = dict(name="601 Rio Grande", at=[-97.7492134, 30.2701567], angle=-17.75,
             group="building", view=[0, -1, 5.6, 20.1, 59, 50], detail=60,
             anchor=[0, -2, 15.2], replace=[[0, 0, 3, 3]],
             clear=[[-11.6, -12.2, 3.6, 13]])

CHARCOAL = brick("62646a")
BASE = brick("565960")
TRIM = "4b4e55"
WHITE = "efede7"
ROOF = "dedcd5"
TIMBER = "5a4639"
IRON = metal("2c2e33")
OAK = "8a6446"
PANE = glass("4d626e")
LIT = window("6b5a48")
DECK = 9.25


def ring(x0, x1, y0, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def parapet(m, plan, z, top, paint, thick=.24):
    """Four upstands around an open roof. The outside faces belong to the wall below."""
    for w in m.walls(plan):
        w.box(w.length/2, z, w.length, thick, top-z, paint, -thick/2)


def pane(m, w, s, z, width, h, on=False, frame=OAK, bars=0):
    w.panel(s, z, width, h, frame, .05)
    w.panel(s, z+.09, width-.18, h-.18, LIT if on else PANE, .085)
    if m.detail:
        for i in range(bars):
            w.panel(s+width*((i+1)/(bars+1)-.5), z, .09, h, frame, .12)
        w.box(s, z-.1, width+.12, .16, .1, TRIM, .08)


def striped(m, w, s, z, width, h):
    """Ground-floor showroom window, framed by black and white blinds."""
    w.panel(s, z, width, h, IRON, .06)
    top = .74
    if m.detail:
        n = 2*round(width/.36)+1
        step = (width-.24)/n
        for i in range(n):
            w.panel(s-width/2+.12+step*(i+.5), z+h-top-.1, step, top,
                    "e8e6e0" if i % 2 == 0 else "26272b", .1)
    else:
        w.panel(s, z+h-top-.1, width-.24, top, "8b8a88", .1)
    for i in (-1, 1):
        w.panel(s+i*width/4, z+.12, width/2-.24, h-top-.3, PANE, .1)


def canopy(m, w, s, z, width, depth):
    w.box(s, z, width, depth, .28, IRON, depth/2)
    if m.detail:
        for i in range(max(2, round(width/2.6))):
            u = s+width*((i+.5)/max(2, round(width/2.6))-.5)
            m.light(*w.pt(u, z-.15, depth*.6), 2.6, "ffc78c", True)


def build(m):
    sw, se, ne, nw = (-9.42, -18.93), (9.4, -19.22), (9.23, 18.95), (-8.76, 19.24)
    west_at = lambda y: -9.42+.66*(y+18.93)/38.17

    # Charcoal ground floor, with the old two-storey corner block above it.
    m.prism([sw, se, ne, nw], -1.3, 4.3, BASE, cap=False)
    m.prism([sw, se, (9.23, 13.4), (west_at(13.4), 13.4)], 4.3, DECK, CHARCOAL, "765f4d")

    south, west = m.wall(sw, se), m.wall(nw, sw)
    L, W = south.length, west.length
    brick_end = 22.0             # distance south of the alley corner
    for z, h, out in ((4.32, .2, .12), (8.45, .13, .1), (8.98, .28, .2)):
        south.box(L/2, z, L+.2, .22, h, TRIM, out-.08)
        west.box((brick_end+W)/2, z, W-brick_end, .22, h, TRIM, out-.08)
    # The pale coping reads clearly around the sixth-street deck.
    south.box(L/2, 9.26, L, .34, .13, WHITE, 0)
    west.box((32.8+W)/2, 9.26, W-32.8, .34, .13, WHITE, 0)
    south.box(L*.5, 9.39, L-.7, .12, .7, TIMBER, -.55)
    west.box(35.5, 9.39, 5.3, .12, .8, TIMBER, -.55)

    # Sixth Street: 3-1-3-1-1-3-1 upper glazing.
    for s, width, bars, on in ((2.72, 3.62, 2, False), (5.76, .86, 0, True), (8.58, 3.46, 2, False),
                               (11.2, .86, 0, False), (12.74, .88, 0, False),
                               (15.5, 3.34, 2, False), (18.04, .82, 0, False)):
        pane(m, south, s, 5.12, width, 2.72, on, bars=bars)
    south.panel(8.0, 5.22, .98, 2.5, LIT, .1)
    striped(m, south, 3.45, .5, 4.95, 2.95)
    south.panel(9.35, .25, 4.1, 3.2, IRON, .06)
    for s, width, on in ((7.95, .92, False), (9.35, 1.62, True), (10.77, .92, False)):
        south.panel(s, .38, width, 2.86, LIT if on else PANE, .1)
    south.panel(12.3, .7, .95, 2.75, IRON, .06)
    south.panel(12.3, .8, .77, 2.55, PANE, .1)
    south.panel(15.75, .7, 4.35, 2.75, IRON, .06)
    for i in range(4):
        south.panel(14.22+1.02*i, .82, .9, 2.51, LIT if i == 2 else PANE, .1)
    canopy(m, south, 10.2, 3.5, 5.7, 1.45)
    # Entry terrace and its low ramp wall.
    south.box(12.6, -.75, 11.6, 1.5, 1.0, "77736c", .76, top="a39e95")
    south.box(12.9, -.75, 11.0, .2, 1.4, BASE, 1.52)

    # Rio Grande side, from the painted corner north to the alley.
    pane(m, west, W-3.3, 5.12, 3.5, 2.72, bars=2)
    pane(m, west, W-6.05, 5.12, .92, 2.72, True)
    striped(m, west, W-4.0, .5, 5.2, 2.95)
    west.panel(20.2, -.05, 3.3, 3.45, IRON, .05)
    west.panel(20.9, -.05, 1.5, 2.85, "693f31", .09)
    west.panel(19.0, -.05, .82, 2.85, "d5d2ca", .09)
    canopy(m, west, 22.65, 3.55, 9.2, 1.5)

    # Tall stucco pod. The north end is a solid lift housing.
    pod = [(-9.23, -13.55), (-4.55, -13.55), (-4.55, .95), (-9.0, .95)]
    m.prism(pod, DECK, 12.4, WHITE, ROOF)
    parapet(m, [(-9.23, -13.55), (-4.55, -13.55), (-4.55, -2.5), (-9.06, -2.5)], 12.4, 13.42, WHITE)
    m.prism([(-9.06, -2.5), (-4.55, -2.5), (-4.55, .95), (-9.0, .95)], 12.4, 13.65, WHITE, ROOF)
    west.box((18.28+brick_end)/2, 4.3, brick_end-18.28, .2, DECK-4.3, WHITE, .03)

    # Weathered boards and ribbon windows between the two white blocks.
    timber = [(west_at(.95), .95), (-4.65, .95), (-4.65, 13.4), (west_at(13.4), 13.4)]
    m.prism(timber, DECK, 12.1, TIMBER, "b9ad9b")
    lo, hi = 5.84, 18.28
    west.box((lo+hi)/2, 4.32, hi-lo, .12, 7.75, TIMBER, .06)
    if m.detail:
        for i in range(15):
            west.panel((lo+hi)/2, 4.75+i*.5, hi-lo, .055, "3b302b" if i % 3 else "80644e", .15)
    west.box(12.4, 4.65, 7.6, .16, 2.05, WHITE, .16)
    for i in range(5):
        west.panel(9.88+1.26*i, 5.02, 1.18, 1.3, LIT if i == 3 else glass("598289"), .27)
    west.box(12.2, 7.02, 9.2, 1.1, .16, IRON, .65)
    for i in range(4):
        west.panel(7.85+3.02*i, 10.0, 2.3, 1.22, IRON, .16)
        west.panel(7.85+3.02*i, 10.1, 2.12, 1.02, LIT if i == 1 else glass("82949a"), .2)
    m.box(-5.65, 7.1, 12.1, 1.75, 12, .07, "4a4541")

    # Alley block, full width, with a real parapet around its plant.
    alley = [(west_at(13.4), 13.4), (9.23, 13.4), ne, nw]
    m.prism(alley, 4.3, 12.45, WHITE, ROOF)
    parapet(m, alley, 12.45, 13.72, WHITE, .3)
    north = m.wall(ne, nw)
    north.panel(4.1, .55, 2.6, 2.75, IRON, .05)
    north.panel(11.7, .5, 1.1, 2.25, "8b8e90", .05)
    for x, y, w, d, h in ((-6.4, 16.8, 2.1, 1.7, 1.28), (-2.7, 15.4, 1.5, 1.2, 1.4),
                          (.7, 17.2, 1.2, 1.2, .8), (4.6, 15.2, 2.0, 1.2, .95), (6.8, 16.9, 1.8, 1.6, 1.22)):
        mechanical(m, x, y, 12.45, w, d, h, "a3a7a6", vents=1)
    if m.detail:
        for x in (-4.6, 2.5, 8.1):
            m.column(x, 17.6, 12.45, .19, .95, metal("b7bbbc"), 8)
        m.beam((-5.2, 14.5, 12.78), (6.4, 14.5, 12.78), .13, metal("aeb3b5"), 5)

    # Lounge wing. Its thin roof runs beyond the enclosed rooms at Sixth Street.
    m.prism(ring(4.45, 9.22, -15.1, 13.4), DECK, 12.12, WHITE, cap=False)
    m.prism(ring(4.2, 9.3, -18.35, 13.4), 12.12, 12.4, IRON, ROOF, bottom=True)
    for x in (4.45, 9.02):
        m.box(x, -18.0, DECK, .16, .16, 2.87, IRON)
    lounge = m.wall((4.45, 13.4), (4.45, -15.1))
    for i in range(9):
        lounge.panel(1.7+3.13*i, 9.35, 2.72, 2.45, LIT if i in (2, 7) else glass("40494e"), .04)
    # Cabana slats in front of the rooms.
    for x in (2.95, 4.1):
        m.box(x, -1.4, 12.02, .12, 28.6, .14, IRON)
    for i in range(10):
        m.box(2.95, -15.5+3.13*i, DECK, .12, .12, 2.77, IRON)
    if m.detail:
        for i in range(48):
            m.box(3.52, -15.4+.595*i, 12.08, 1.2, .09, .1, IRON)
    else:
        for i in range(12):
            m.box(3.52, -14.5+2.38*i, 12.08, 1.2, .5, .1, IRON)

    # Pool terrace, artificial lawn and an open arched frame over the water.
    m.box(-3.15, -16.45, DECK, 11.0, 4.3, .05, "4f7d4b")
    m.box(-.4, 3.1, DECK, 4.6, 11.9, .09, "cbc4b5")
    m.box(.38, 2.95, DECK+.09, 2.35, 10.0, .04, water("3d9798"))
    arch = ((-2.6, 13.4), (-1.1, 14.18), (.35, 14.62), (1.75, 14.18), (2.85, 13.4))
    white = metal("d9dcda")
    for j in range(9 if m.detail else 5):
        y = -2.1+10.1*j/(8 if m.detail else 4)
        for (a, za), (b, zb) in zip(arch, arch[1:]):
            m.beam((a, y, za), (b, y, zb), .055, white, 4)
        if j % (4 if m.detail else 2) == 0:
            for x in (arch[0][0], arch[-1][0]):
                m.box(x, y, DECK, .13, .13, 4.18, white)
    for x, z in arch if m.detail else (arch[0], arch[2], arch[4]):
        m.beam((x, -2.1, z), (x, 8.0, z), .055, white, 4)
    m.box(-.7, 11.0, DECK, 2.2, 1.0, 1.1, "8c3f38", top="e5e1d9")
    if m.detail:
        for x, y in ((1.75, 9.6), (1.6, -3.4), (-1.1, -3.4)):
            planter(m, x, y, DECK, .48)
        for i in range(6):
            m.box(2.15, -1.2+1.55*i, DECK+.09, .72, 1.25, .34, "ece9e1")
        for y in (-7.2, -10.4):
            for x in (-2.8, .4):
                m.box(x, y, DECK, 1.5, .75, .45, "393b40")
                m.box(x, y+1.15, DECK, .7, .7, .4, "b79872")
        # Small pools of deck light, kept inside the parapets.
        for x, y in ((-3.8, -16), (.8, -9), (.4, 9.8)):
            m.light(x, y, DECK+2.2, 3.4, "ffc58a", True)
        # Blank blades show where the tenants hang signs.
        south.box(13.45, 4.72, .16, .85, 2.1, "e7e4dc", .55)
        south.box(1.75, 4.05, 2.5, .24, .95, "55575d", .2)
        for s in (7.4+1.25*i for i in range(9)):
            south.box(s, .65, .05, .05, .55, IRON, 1.52)
        south.box(12.4, 1.18, 10.1, .06, .06, IRON, 1.52)
