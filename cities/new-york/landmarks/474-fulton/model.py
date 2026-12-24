"""Four-storey shop building at Fulton Street and Elm Place.

X runs east along the Fulton front, Y points at the street. Levels are above
the sidewalk at mid-block. The three roof tiers and their curbs follow the
city's roof planes and 2017 laser returns. Window rhythm is judged by eye.
"""
from art import glass, metal, warm, window

WEST, EAST, FRONT, SHOP, SOUTH = -17.45, 21.5, 10.7, 11.25, -9.95
SITE = [(-21.6, -9.6), (21.2, -9.6), (21.2, 11.0), (-21.6, 11.0)]

PLACE = dict(name="474 Fulton Street", at=[-73.9838780, 40.6898368], angle=-27.53,
             group="building", order=160, detail=96,
             view=[0, 3, 7.5, 19.75, 52, 218], anchor=[0, 2, 21.5], replace=[SITE])

WALL = "929499"
DEEP = "74777d"
BAND = "c3c8cb"
TRIM = "a9adb1"
WHITE = "e9ebea"
BLACK = "2e3136"
TAN = "cdb999"
PALE = "d5d6d2"
UNIT = metal("d3d6d5")
DARK = glass("3a4b57")
ROOM = window("56636b")


def tier(m, ring, inner, z, deck, top, tint, roof, coping):
    """Walls, a flat deck and a real parapet, each surface drawn once."""
    m.sides(ring, z, ring, top, tint)
    m.sides(inner[::-1], deck, inner[::-1], top, DEEP)
    m.cap(ring, top, coping, [inner[::-1]])
    m.cap(inner, deck, roof)


def block(m, x0, x1, y0, y1, z, top, tint, cap=None):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, tint, top=cap, bottom=False)


def ribbon(m, w, bays, z, h, occupied):
    """Groups of four panes in a pale band. The same rooms are lit far away."""
    step = w.length/bays
    w.panel(w.length/2, z, w.length-.9, h, BAND, .06)
    for i in range(bays):
        s = (i+.5)*step
        if not m.detail:
            w.panel(s, z+.1, 4.24, h-.2, DARK, .14)
        for j in range(4):
            u = s+(j-1.5)*1.08
            lamp = (i, j) in occupied
            if m.detail or lamp:
                w.panel(u, z+.1, .94, h-.2, ROOM if lamp else DARK, .14 if m.detail else .22)
            if m.detail and not lamp and (i*3+j) % 5 == 1:
                w.panel(u, z+h*.52, .94, h*.48-.1, "8d9a9b", .19)
        if m.detail:
            for j in range(5):
                w.box(s+(j-2)*1.08, z, .13, .2, h, WHITE, .1)
            for j in (-1, 1):
                w.panel(s+j*step*.5, z+.02, .05, h-.04, TRIM, .1)


def upper(m):
    front = [(WEST, -3.7), (EAST, -3.7), (EAST, FRONT), (WEST, FRONT)]
    inside = [(WEST+.35, -3.7), (EAST-.35, -3.7), (EAST-.35, FRONT-.35), (WEST+.35, FRONT-.35)]
    # The south side is open to the taller rear tier, so it has no parapet.
    m.sides(front, -1, front, 15.7, WALL)
    path = [inside[1], inside[2], inside[3], inside[0]]
    for a, b in zip(path, path[1:]):
        m.quad((*b, 14.45), (*a, 14.45), (*a, 15.7), (*b, 15.7), DEEP)
    block(m, WEST-.06, EAST+.06, FRONT-.38, FRONT+.1, 15.7, 15.82, TRIM)
    for x in (WEST+.17, EAST-.17):
        block(m, x-.23, x+.23, -3.5, FRONT-.38, 15.7, 15.82, TRIM)
    # Three old party walls still divide the roof into separate decks.
    for a, b, tint in ((WEST+.35, 7.5, TAN), (7.5, 14.3, PALE), (14.3, EAST-.35, "dedcd1")):
        m.cap([(a, -3.7), (b, -3.7), (b, FRONT-.35), (a, FRONT-.35)], 14.45, tint)
    for x in (7.5, 14.3):
        block(m, x-.18, x+.18, -3.5, FRONT-.35, 14.45, 15.02, "aeb0ae")

    fulton = m.wall((EAST, FRONT), (WEST, FRONT))
    ribbon(m, fulton, 7, 10.0, 2.1, {(0, 2), (2, 1), (3, 3), (5, 0), (5, 1)})
    ribbon(m, fulton, 7, 6.45, 1.55, {(1, 0), (2, 2), (4, 1), (6, 2)})
    elm = m.wall((WEST, FRONT), (WEST, -3.5))
    ribbon(m, elm, 2, 10.0, 2.1, {(1, 1)})
    ribbon(m, elm, 2, 6.75, 1.25, {(0, 3)})
    for w in (fulton, elm):
        w.box(w.length/2, 12.12, w.length, .34, .22, DEEP, .1)
        w.box(w.length/2, 14.55, w.length, .26, .2, DEEP, .08)
        if m.detail:
            w.box(w.length/2, 9.8, w.length, .24, .18, DEEP, .08)
            w.box(w.length/2, 8.02, w.length, .26, .2, DEEP, .08)


def rear(m):
    ring = [(-17.85, SOUTH), (21.85, SOUTH), (21.85, -4), (21.35, -4), (21.35, .5), (16.9, .5),
            (16.9, -3.5), (14.6, -3.5), (14.6, -2.1), (4.75, -2.1), (4.75, -3.5), (-17.85, -3.5)]
    inner = [(-17.55, SOUTH+.3), (21.55, SOUTH+.3), (21.55, -4.3), (21.05, -4.3), (21.05, .2),
             (17.2, .2), (17.2, -3.8), (14.3, -3.8), (14.3, -2.4), (5.05, -2.4), (5.05, -3.8),
             (-17.55, -3.8)]
    tier(m, ring, inner, -1, 16.75, 17.15, WALL, "b7b8b7", TRIM)
    # Air handlers behind the Fulton roof. The large one feeds a sloping duct.
    block(m, -13.4, -9.1, -9.45, -7.1, 16.75, 20.15, UNIT, "e1e2df")
    block(m, -9.1, -7.1, -9.3, -7.2, 16.75, 18.35, metal("aeb5b8"))
    block(m, -11.9, -9.3, -6.8, -4.8, 16.75, 18.4, UNIT, "dfe1de")
    a, b = -16.4, -13.4
    m.quad((a, -9.1, 17.9), (b, -9.1, 17.9), (b, -7.5, 17.9), (a, -7.5, 17.9), "a7aeb0")
    m.quad((a, -9.1, 17.9), (b, -9.1, 19.8), (b, -7.5, 19.8), (a, -7.5, 17.9), "b9c0c1")
    m.tri((a, -9.1, 17.9), (b, -9.1, 17.9), (b, -9.1, 19.8), "9da5a8")
    m.tri((b, -7.5, 17.9), (a, -7.5, 17.9), (b, -7.5, 19.8), "9da5a8")
    block(m, 9.6, 12.4, -9.2, -7.9, 16.75, 18.8, UNIT)
    block(m, 12.6, 14.2, -3.7, -2.5, 16.75, 18.2, "a4a7aa")
    block(m, 18.6, 20.5, -3.8, -2.4, 16.75, 18.4, "a4a7aa")
    if m.detail:
        for x in (-16, -14.6):
            for y in (-8.8, -7.8):
                block(m, x-.07, x+.07, y-.07, y+.07, 16.75, 17.92, "7f888c")
        for x in (-12.3, -10.2):
            m.column(x, -8.28, 20.15, .72, .2, "596267", 12)
        for x in (-11.25, -9.95):
            m.column(x, -5.8, 18.4, .47, .16, "596267", 10)
        for i in range(5):
            block(m, -13.0+i*.78, -12.5+i*.78, -7.11, -7.05, 17.6, 19.3, "8f999d")


def roof(m):
    # Two ranks of condensers and their pipe rack, from the 2024 overhead view.
    for y in (4.0, .6):
        if m.detail:
            block(m, -13.1, -6.7, y-.62, y-.5, 14.45, 14.72, "5d6467")
            block(m, -13.1, -6.7, y+.5, y+.62, 14.45, 14.72, "5d6467")
        for i in range(4):
            x = -12.35+i*1.63
            block(m, x-.62, x+.62, y-.72, y+.72, 14.72, 15.95, UNIT, "e7e8e4")
            if m.detail:
                m.column(x, y, 15.95, .43, .09, "596267", 10)
    block(m, -13.4, -5.2, 6.35, 6.7, 15.05, 15.3, metal("8f989b"))
    if m.detail:
        for x in (-13, -9.3, -5.6):
            block(m, x-.06, x+.06, 6.4, 6.64, 14.45, 15.05, "6e777b")
        m.beam((-9.2, 1.6, 14.95), (-9.2, 6.4, 15.12), .08, "7d868a", 4)
        for x, y in ((-15.4, 8.2), (-2.6, 6.6), (.8, 2.2), (4.4, 3.4), (-1.6, 1.5), (17.7, 4.2)):
            m.column(x, y, 14.45, .17, .65, "eceae2", 8)
    block(m, 8.9, 11.2, 4.1, 5.8, 14.45, 15.75, UNIT, "e1e2df")
    block(m, 10.6, 13.6, .2, 1.8, 14.45, 16.85, metal("c3c9ca"), "dfe1de")
    block(m, 17.6, 20.1, 7.3, 8.7, 14.45, 16.25, UNIT, "e1e2df")
    block(m, 5.7, 7.2, 9.0, 10.0, 14.45, 16.3, "9ca1a3")
    if m.detail:
        for x in (11.35, 12.85):
            m.column(x, 1, 16.85, .5, .14, "596267", 10)
        m.column(10.05, 4.95, 15.75, .5, .12, "596267", 10)


def wing(m):
    """One tall shop floor along Elm Place behind a screen parapet."""
    x0, x1 = -21.85, WEST+.1
    ring = [(x0, -10.05), (x1, -10.05), (x1, SHOP), (x0, SHOP)]
    inner = [(x0+.3, -9.75), (x1-.1, -9.75), (x1-.1, SHOP-.3), (x0+.3, SHOP-.3)]
    tier(m, ring, inner, -1, 4.55, 6.4, "565b61", "777d80", TRIM)
    block(m, x0+.3, x1-.1, -9.75, -3.6, 4.55, 5.8, "878c8e")
    block(m, -18.55, -17.85, -9.2, -4.1, 5.8, 9.5, "9a9ea2")
    # Exposed cross beams between the roof and the top of the screen.
    for y in (9.0, 6.75, 4.4, 2.1, -.1):
        block(m, x0+.3, x1-.1, y-.2, y+.2, 5.45, 5.8, "9da2a4")
    elm = m.wall((x0, SHOP), (x0, -10.05))
    fulton = m.wall((x1, SHOP), (x0, SHOP))
    shops(m, elm, 5, "a9b1b6", "565b61", {0, 1, 3})
    shops(m, fulton, 1, "a9b1b6", "565b61", {0})


def shops(m, w, n, pier, base, bright, start=0, end=None):
    """Glazed bays. Only the marked shops show an inner light after closing."""
    end = w.length if end is None else end
    step = (end-start)/n
    for i in range(n):
        s = start+(i+.5)*step
        w.panel(s, .45, step-.62, 3.2, glass("40535f"), .07)
        if i in bright:
            w.panel(s-step*.16, 1.0, step*.3, 1.9, warm("566067"), .14)
        if m.detail:
            w.panel(s, .02, step-.62, .4, base, .09)
            for j in (-1, 0, 1):
                w.box(s+j*(step-.62)/3.1, .45, .08, .14, 3.2, "8d969a", .1)
            w.box(s, 2.9, step-.62, .13, .09, "8d969a", .1)
    for i in range(n+1):
        s = min(max(start+i*step, start+.27), end-.27)
        w.box(s, -.8, .54, .3, 4.6, pier, .13)


def storefronts(m):
    """Three shopfront bands. Their sign faces are intentionally blank."""
    front = m.wall((EAST, FRONT), (WEST+.1, FRONT))
    length = front.length
    for a, b, band, pier, bays, bright in (
            (0, 13.9, WHITE, WHITE, 3, {0, 2}),
            (13.9, 25.0, BLACK, "464b50", 2, {1}),
            (25.0, length, "85898e", "a9b1b6", 3, {0, 2})):
        shops(m, front, bays, pier, "6b7074", bright, a, b)
        front.box((a+b)/2, 3.75, b-a, SHOP-FRONT, 2.65, band, (SHOP-FRONT)/2)
        if m.detail:
            for z in (4.62, 5.5) if band == WHITE else ():
                front.panel((a+b)/2, z, b-a-.1, .035, "bfc5c6", SHOP-FRONT+.04)
    front.panel(19.45, 3.8, 11.0, .42, "6f8f9c", SHOP-FRONT+.05)
    front.panel(7.4, 4.35, 5.7, 1.5, "66727d", SHOP-FRONT+.07)
    for s in (6.9, 19.4, 31.5):
        m.light(*front.xy(s, 1.3), 3.3, 4.4, "ffd6a0")


def build(m):
    upper(m)
    rear(m)
    roof(m)
    wing(m)
    storefronts(m)
