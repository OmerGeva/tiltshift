"""Gardiner Building (Chart House), Long Wharf. Three brick warehouse stores under one slate gable.

+X runs along the ridge towards the harbor. The long front (-Y) faces the wharf road.
"""
from art import brick, glass, lit, metal, rectangle, shingle, warm, window

PLACE = dict(name="Gardiner Building", at=[-71.049500, 42.360161], angle=12.79,
             group="building", view=[0, 0, 5, 19.35, 58, 38], detail=36,
             replace=[[0, 0, 25.4, 11.6]])

WALL = brick("a86657")
CHIMNEY = brick("95665a")
SLATE = shingle("837b7b")
SLATE_NORTH = shingle("77737a")
GRANITE = "cfc8ba"
SHUTTER = "7f9e90"
DOOR = "4c5550"
FRAME = "efe9dc"
LOUVER = metal("4b4f52")
PANE = glass("3f515a")
ROOMS = (warm("6a5b48"), window("5f5a4e"))
CANOPY = "2b3032"

W, E = -12.72, 12.72       # gable walls
S, N = -5.52, 5.76         # long walls
RIDGE, TOP, EAVE = .22, 12.62, 8.44
BAYS = [1.55, 4.3, 7.05, 9.85, 12.72, 15.55, 18.35, 21.1, 23.9]
SILL2, SILL3 = 3.5, 6.2


def slope(y):
    """Height of the slate surface."""
    if y < RIDGE:
        return TOP+(y-RIDGE)*(TOP-EAVE)/(RIDGE-S)
    return TOP-(y-RIDGE)*(TOP-EAVE)/(N-RIDGE)


def opening(w, s, z, h=1.42, wide=.92, room=None, louver=False, shutters=True):
    """A six-over-six sash, granite lintel and sill, and plain hinged shutters."""
    pane = LOUVER if louver else PANE if room is None else ROOMS[room]
    if not w.model.detail:
        w.panel(s, z, wide, h, pane, .05)
        w.panel(s, z+h, wide+.3, .22, GRANITE, .05)
        if shutters:
            for i in (-1, 1):
                w.panel(s+i*(wide*.5+.24), z, .44, h, SHUTTER, .05)
        return
    w.panel(s, z, wide, h, SHUTTER if louver else FRAME, .03)
    w.panel(s, z+.07, wide-.14, h-.14, pane, .05)
    w.box(s, z+h, wide+.34, .1, .23, GRANITE, .04)
    w.box(s, z-.13, wide+.2, .16, .13, GRANITE, .07)
    if louver:
        for i in range(6):
            w.panel(s, z+.16+i*.2, wide-.12, .07, SHUTTER, .07)
    else:
        w.panel(s, z+h*.5-.035, wide-.1, .07, FRAME, .075)
        for i in (-1, 1):
            w.panel(s+i*(wide-.14)/6, z+.07, .03, h-.14, FRAME, .065)
        for q in (.27, .73):
            w.panel(s, z+h*q-.015, wide-.14, .03, FRAME, .065)
    if shutters:
        for i in (-1, 1):
            w.box(s+i*(wide*.5+.24), z-.02, .44, .06, h+.04, SHUTTER, .045)


def door(w, s, wide=1.7, h=2.25, tint=DOOR, z=.12, glazed=False):
    w.panel(s, z, wide, h, tint, .05)
    w.panel(s, z+h, wide+.36, .27, GRANITE, .07)
    if glazed:
        for i in (-1, 1):
            w.panel(s+i*wide*.24, z+h*.45, wide*.36, h*.46, PANE, .07)
    if w.model.detail:
        for i in (-1, 1):
            w.box(s+i*(wide*.5+.07), z, .14, .1, h, GRANITE if tint == DOOR else FRAME, .04)
        w.panel(s, z, .04, h, "38403d" if tint == DOOR else "c9c5ba", .075)
        if glazed:
            for i in (-1, 1):
                for q in (.6, .75):
                    w.panel(s+i*wide*.24, z+h*q, wide*.36, .035, tint, .08)


def south(m, w):
    lit2, lit3 = {1: 0, 4: 0, 5: 1, 7: 0}, {2: 1, 6: 0}
    for i, s in enumerate(BAYS):
        opening(w, s, SILL2, room=lit2.get(i), louver=i == 0)
        opening(w, s, SILL3, room=lit3.get(i))
    # Each store has a broad central door, a narrow side door and one window.
    for store in range(3):
        a, b, c = BAYS[store*3:store*3+3]
        door(w, b, 1.75)
        if store < 2:
            door(w, a, 1.05)
            opening(w, c, .85, 1.5, 1, room=0 if store == 1 else None, shutters=False)
        else:
            opening(w, a, .85, 1.5, 1, room=0, shutters=False)
            door(w, c, 1.05)


def north(m, w):
    """Walks from the harbor end back towards the hotel."""
    lit1, lit2, lit3 = {0: 0, 5: 0}, {3: 1, 2: 0}, {1: 0, 7: 1}
    for i, s in enumerate(BAYS):
        west, middle = i > 5, i % 3 == 1
        if middle:
            door(w, s, 1.75)
            door(w, s, 1.6, 2.05, FRAME, 3.0, True)
        else:
            opening(w, s, .85, room=lit1.get(i))
            if not west:
                opening(w, s, SILL2, room=lit2.get(i))
        if middle or not west:
            opening(w, s, SILL3, room=lit3.get(i))


def roof(m):
    lip, under = .16, .16
    a, b = S-lip, N+lip
    x0, x1 = W-.1, E+.1
    za, zb = slope(a), slope(b)
    m.quad((x0, a, za), (x1, a, za), (x1, RIDGE, TOP), (x0, RIDGE, TOP), SLATE)
    m.quad((x1, b, zb), (x0, b, zb), (x0, RIDGE, TOP), (x1, RIDGE, TOP), SLATE_NORTH)
    # Slate edges, visible on the gables and along both gutters.
    m.quad((x0, a, za-under), (x1, a, za-under), (x1, a, za), (x0, a, za), "5e5d60")
    m.quad((x1, b, zb-under), (x0, b, zb-under), (x0, b, zb), (x1, b, zb), "5e5d60")
    for x, sign in ((x0, -1), (x1, 1)):
        for y, z in ((a, za), (b, zb)):
            p = [(x, y, z-under), (x, RIDGE, TOP-under), (x, RIDGE, TOP), (x, y, z)]
            m.quad(*(p if (y < RIDGE) == (sign > 0) else p[::-1]), "5e5d60")
    # Undersides of the projecting eaves.
    m.quad((x0, S, slope(S)-under), (x1, S, slope(S)-under), (x1, a, za-under), (x0, a, za-under), "7d5547")
    m.quad((x1, N, slope(N)-under), (x0, N, slope(N)-under), (x0, b, zb-under), (x1, b, zb-under), "7d5547")

    def vent(x, xx, y, yy):
        p = [(x, y), (xx, y), (xx, yy), (x, yy)]
        m.quad(*[(*q, slope(q[1])+.1) for q in p], LOUVER)
        if m.detail:
            for i in range(1, 6):
                v = y+(yy-y)*i/6
                m.quad((x, v-.025, slope(v-.025)+.2), (xx, v-.025, slope(v-.025)+.2),
                       (xx, v+.025, slope(v+.025)+.2), (x, v+.025, slope(v+.025)+.2), "83898a")
    vent(-11.9, -4.5, -5.1, -3.9)
    vent(-12.1, -4.5, .75, 1.73)

    # Three brick chimneys with corbelled caps. The outer pair rise from the gables.
    for x, y in ((-12.1, -2.85), (4.6, -2.7), (12.2, -2.65)):
        m.box(x, y, 9.5, 1.04, 1.1, 3.14, CHIMNEY, top=False, bottom=False)
        m.box(x, y, 12.64, 1.18, 1.24, .22, "8b5a4b", top="55504e")
        if m.detail:
            m.box(x, y, 12.44, 1.11, 1.17, .1, "8b5a4b")
    if m.detail:
        # Snow guard over the two harbor stores, ridge roll and small pipes.
        for h in (.16, .3):
            m.beam((-3.8, -5.25, slope(-5.25)+h), (12.5, -5.25, slope(-5.25)+h), .025, "4b4f52", 4)
        for i in range(9):
            x = -3.7+i*2.02
            m.beam((x, -5.25, slope(-5.25)), (x, -5.25, slope(-5.25)+.32), .03, "4b4f52", 4)
        m.beam((x0, RIDGE, TOP-.03), (x1, RIDGE, TOP-.03), .07, "6f6b6e", 5)
        m.column(-7.2, 1.35, slope(1.35), .13, .5, "4b4f52", 7)
        m.column(2.0, 3.2, slope(3.2), .07, .5, "4b4f52", 6)


def entry(m):
    """The low gabled porch on the hotel side."""
    x0, x1, y0, y1, mid = -16.5, W, -3.45, -1.0, -2.22
    for a, b in (((x1, y1), (x0, y1)), ((x0, y0), (x1, y0))):
        m.quad((*a, 0), (*b, 0), (*b, 2.92), (*a, 2.92), WALL)
    front = m.wall((x0, y1), (x0, y0))
    front.panel(front.length*.5, 0, front.length, 2.92, WALL, 0)
    m.tri((x0, y1, 2.92), (x0, y0, 2.92), (x0, mid, 3.7), WALL)
    front.panel(front.length*.5, .1, 1.5, 2.2, DOOR, .05)
    for i in (-1, 1):
        front.panel(front.length*.5+i*.36, 1.05, .5, 1.05, PANE if i < 0 else ROOMS[0], .07)
    e = .14
    x = x0-e
    m.quad((x, y0-e, 2.84), (x1, y0-e, 2.84), (x1, mid, 3.77), (x, mid, 3.77), "777d7d")
    m.quad((x1, y1+e, 2.84), (x, y1+e, 2.84), (x, mid, 3.77), (x1, mid, 3.77), "6d7374")


def terrace(m):
    """Entrance canopy and a row of dark parasols beside the wharf road."""
    x0, x1, y0, z = 7.4, 9.5, -8.7, 2.5
    ring = [(x0, z), (x1, z), (x1, z+.35), ((x0+x1)*.5+.55, z+.82), ((x0+x1)*.5-.55, z+.82), (x0, z+.35)]
    for (a, h), (b, k) in list(zip(ring, ring[1:]+ring[:1]))[1:]:
        m.quad((b, y0, k), (a, y0, h), (a, S, h), (b, S, k), CANOPY)
    for i in range(1, len(ring)-1):
        m.tri(*[(p[0], y0, p[1]) for p in (ring[0], ring[i], ring[i+1])], CANOPY)
    for x in (x0+.08, x1-.08):
        m.box(x, y0+.1, 0, .09, .09, z, "3b4041", top=False, bottom=False)
    for i in range(7):
        x, y = -10.6+i*2.65, -7.75-.12*(i % 2)
        m.column(x, y, 2.05, 1.22, .55, "343b40", 8, .06, cap=False)
        if m.detail:
            m.column(x, y, 0, .04, 2.1, "8d8068", 5, cap=False)
            m.column(x, y, .7, .45, .05, "8d6b50", 8)
            for q in (-1, 1):
                m.box(x+q*.78, y, .02, .42, .44, .45, "4a4f50")
    if m.detail:
        m.box((x0+x1)*.5, S-.12, 2.2, .3, .16, .16, lit("ffd49a"))
    m.light((x0+x1)*.5, -7.2, 2.2, 4.6, "ffb968")


def build(m):
    front, east, back, west = walls = m.walls(rectangle(0, (S+N)*.5, E-W, N-S))
    for w in walls:
        w.panel(w.length*.5, 0, w.length, slope(S)-.12, WALL, 0)
    z = slope(S)-.12
    for w in (east, west):
        a, b = w.a, w.b
        m.tri((*a, z), (*b, z), (a[0], RIDGE, TOP-.12), WALL)
    south(m, front)
    north(m, back)

    # West gable. The north half has paired windows, the south one a vent.
    for s, room in ((1.75, None), (3.95, 0)):
        opening(west, s, SILL2, room=room)
    opening(west, 9.55, SILL2, louver=True)
    opening(west, 5.55, 8.85, 1.35)
    door(west, 4.75, 1.15)
    # The harbor gable faces a narrow passage, so its few openings are estimates.
    opening(east, 5.7, 8.85, 1.35)
    for s, room in ((2.6, None), (8.6, 1)):
        opening(east, s, SILL2, room=room)

    roof(m)
    entry(m)
    terrace(m)
    if m.detail:
        for w in (front, back):
            m.box(*w.xy(w.length*.5, .06), slope(S)-.42, w.length, .12, .26, "8b5a4b", w.angle)
            for s in (8.45, 17.0):
                w.box(s, .1, .1, .1, 7.95, metal("5d5a56"), .07)
            # Star-shaped tie plates, reduced to small iron diamonds.
            for s in (3, 11.3, 14.1, 19.7, 22.5):
                p = [w.pt(s+a, 3.02+b, .06) for a, b in ((0, -.13), (.13, 0), (0, .13), (-.13, 0))]
                m.quad(*p, "4b4240")
