"""Brick and glass infill house closing the Lawrence Street row at Clarendon.

Local +y faces Lawrence Street, -x faces Clarendon. The surveyed outline is
the roof edge. Airborne returns show the walls set back beneath its canopies.
"""
from art import brick, glass, metal, warm, window, ashlar

PLACE = dict(name="27A Lawrence Street", group="building", angle=19.93,
             at=[-71.0727978, 42.3460589], view=[0, 0, 5.2, 20.65, 60, 112],
             replace=[[.1, 0, 5.7, 12.5]], detail=60)

W, E, S, N = -2.1, 3.0, -5.95, 5.35       # wall planes
NOTCH = (1.46, -5.6)                      # rear corner step in the survey
ROOF = 11.05
BRICK = brick("b4634a")
STONE = ashlar("cfc8ba")
CREAM = metal("d9cfbb")
FRAME = metal("34383b")
WHITE = "e9e8e2"
DARK = glass("435561")
SKY = glass("6b8796")
ROOM = warm("4c5a60")
LAMP = window("5a5f5c")
PANEL = "dcdcd2"


def canopy(m, inner, outer, low=10.55, edge=10.86, top=ROOF):
    """A cantilever with a rising soffit. Paths run counterclockwise."""
    pairs = list(zip(inner, outer))
    for (a, p), (b, q) in zip(pairs, pairs[1:]):
        m.quad((*p, edge), (*q, edge), (*q, top), (*p, top), CREAM)
        m.quad((*a, low), (*b, low), (*q, edge), (*p, edge), CREAM)
    a, p = pairs[0]
    b, q = pairs[-1]
    m.quad((*a, low), (*p, edge), (*p, top), (*a, top), CREAM)
    m.quad((*q, edge), (*b, low), (*b, top), (*q, top), CREAM)


def glazing(m, w, a, b, z, top, paints, rows=(), out=.05):
    """Panes in a dark frame. Rows are transom heights."""
    s, width = (a+b)/2, b-a
    n = len(paints)
    w.panel(s, z, width, top-z, FRAME, out)
    cuts = [z, *rows, top] if m.detail else [z, top]
    for i, paint in enumerate(paints):
        c = a + width*(i+.5)/n
        for lo, hi in zip(cuts, cuts[1:]):
            w.panel(c, lo+.07, width/n-.13, hi-lo-.14, paint, out+.035)


def build(m):
    # Shell. The narrow entry strip steps back from Lawrence Street.
    body = [(W, S), (NOTCH[0], S), NOTCH, (E, NOTCH[1]), (E, 5.0), (1.2, 5.0), (1.2, N), (W, N)]
    m.prism(body, -.35, ROOF, BRICK, cap=False)
    m.cap([(-3.05, -6.85), (NOTCH[0], -6.85), NOTCH, (E, NOTCH[1]), (E, 5.0), (1.2, 5.0),
           (1.2, 6.3), (-3.05, 6.3), (-3.05, 1.9), (W, 1.9), (W, -1.9), (-3.05, -1.9)], ROOF, WHITE)
    canopy(m, [(1.2, N), (W, N), (W, 1.9)],
           [(1.2, 6.3), (-3.05, 6.3), (-3.05, 1.9)])
    canopy(m, [(W, -1.9), (W, S), (NOTCH[0], S)],
           [(-3.05, -1.9), (-3.05, -6.85), (NOTCH[0], -6.85)])

    # Raised brick parapets: Clarendon centre, party wall and rear corner.
    m.box(W+.17, -.15, 10.9, .38, 3.5, .72, BRICK, top=CREAM, bottom=False)
    m.box(E-.14, -.3, 10.9, .3, 10.55, .56, BRICK, top=CREAM, bottom=False)
    m.box(2.1, NOTCH[1]+.13, 10.9, 1.45, .3, .7, BRICK, top=CREAM, bottom=False)

    west = m.wall((W, N), (W, S))
    north = m.wall((1.2, N), (W, N))
    entry = m.wall((E, 5.0), (1.2, 5.0))
    south = m.wall((W, S), (NOTCH[0], S))
    rear = m.wall(NOTCH, (E, NOTCH[1]))

    # Corner room below the north canopy, wrapping both streets.
    glazing(m, west, 0, 3.3, 7.95, 10.6, [SKY, SKY, DARK], [8.75])
    glazing(m, north, 1.15, 3.3, 7.95, 10.6, [DARK, SKY], [8.75])
    glazing(m, north, 1.15, 2.05, 4.35, 7.6, [DARK], [5.3])
    glazing(m, west, 2.15, 3.3, 5.05, 7.0, [ROOM])
    west.panel(2.72, 7.08, 1.15, .82, PANEL, .055)
    # Barred bedroom windows with planters above low basement grilles.
    for w, s in ((west, 2.72), (north, 1.6)):
        glazing(m, w, s-.52, s+.52, 1.65, 3.55, [DARK])
        w.panel(s, .5, 1.0, .42, FRAME, .11)
        if m.detail:
            for k in range(-2, 3):
                w.box(s+k*.19, 1.72, .035, .04, 1.76, FRAME, .13)
            w.box(s, 1.42, 1.12, .32, .26, FRAME, .2)
            w.box(s, 1.62, 1.02, .4, .24, "5f8a4d", .22)
    # Granite base steps with the pavement.
    for w in (west, north):
        w.box(w.length/2, -.35, w.length+.12, .12, .72, STONE, .03)

    # Single upper window and its small canopy.
    glazing(m, west, 3.95, 4.8, 8.15, 10.6, [DARK])
    west.box(4.38, 10.62, 1.12, .92, .26, CREAM, .47)

    # Projecting bay. Its measured roof is below the third floor.
    bs, bw, depth = 5.95, 2.4, .9
    west.box(bs, 4.35, bw, depth, 3.22, CREAM, depth/2)
    x = W-depth
    face = m.wall((x, N-bs+bw/2), (x, N-bs-bw/2))
    glazing(m, face, .16, bw-.16, 4.72, 7.3, [DARK, ROOM], out=.03)
    side = m.wall((W, N-bs+bw/2), (x, N-bs+bw/2))
    glazing(m, side, .12, depth-.1, 4.72, 7.3, [SKY], [5.6], out=.03)

    # Double-height living room wraps the garden corner.
    glazing(m, west, 7.45, 11.3, 7.8, 10.6, [SKY, DARK, SKY], [8.6])
    glazing(m, west, 7.45, 11.3, 4.55, 7.45, [DARK, ROOM, DARK])
    glazing(m, south, 0, 3.45, 7.8, 10.6, [SKY, SKY, DARK], [8.6])
    glazing(m, south, 0, 3.45, 3.95, 7.45, [ROOM, DARK, DARK], [6.3])
    west.panel(9.375, 7.45, 3.85, .35, CREAM, .07)
    south.panel(1.725, 7.45, 3.45, .35, CREAM, .07)
    glazing(m, south, .9, 3.35, .15, 3.05, [DARK, LAMP], [2.4])

    # Entry strip: door, pale full-height screens and a lower canopy.
    entry.panel(.9, .1, 1.62, 3.4, STONE, .04)
    entry.panel(.9, .28, 1.08, 2.62, "473a32", .09)
    entry.box(.9, -.35, 1.7, .5, .55, STONE, .2)
    entry.panel(.9, 3.72, 1.5, 4.0, FRAME, .04)
    entry.panel(.9, 3.8, 1.36, 3.84, PANEL, .08)
    entry.box(.9, 7.8, 1.8, 1.28, .24, CREAM, .6)
    glazing(m, entry, .14, 1.66, 8.08, 10.75, [glass("b8c2c0")])

    # Rear corner and the living-room deck.
    glazing(m, rear, .3, 1.25, 8.2, 10.2, [DARK])
    m.box(1.6, -6.75, 3.62, 2.7, 1.6, .22, CREAM)
    rail = [(.3, -5.98), (.3, -7.5), (2.9, -7.5), (2.9, -5.65)]
    if m.detail:
        for z in (4.2, 4.5, 4.8, 5.1):
            m.rail([(*p, z) for p in rail], .025, FRAME, 3)
        for x, y in (rail[1], (1.6, -7.5), rail[2]):
            m.box(x, y, 3.84, .06, .06, 1.27, FRAME, bottom=False)
    else:
        m.rail([(*p, 5.06) for p in rail], .05, FRAME, 3)
    for x in (.45, 2.75):
        m.box(x, -7.4, -.35, .12, .12, 3.98, FRAME, top=False, bottom=False)

    # Rows of roof panels, hatch and air handler.
    for y, a, b in ((3.35, -1.1, 1.6), (2.1, -1.1, 1.6), (.95, -.9, .95),
                    (-.1, -.9, .95), (-1.15, -.9, .95), (-3.05, -1.1, 1.6)):
        lo, hi, d = ROOF+.07, ROOF+.33, .42
        panel = metal("3d4650")
        m.quad((a, y-d, lo), (b, y-d, lo), (b, y+d, hi), (a, y+d, hi), panel)
        m.quad((b, y+d, ROOF), (a, y+d, ROOF), (a, y+d, hi), (b, y+d, hi), CREAM)
        if m.detail:
            n = 3 if b > 1 else 2
            for k in range(1, n):
                x = a+(b-a)*k/n
                m.quad((x-.02, y-d, lo+.015), (x+.02, y-d, lo+.015),
                       (x+.02, y+d, hi+.015), (x-.02, y+d, hi+.015), CREAM)
    m.box(1.95, -.6, ROOF, 1.0, 1.0, .45, CREAM, top=glass("7f929b"), bottom=False)
    m.box(2.3, -2.0, ROOF, .75, .85, 1.4, metal("aeb4b4"), bottom=False)
    if m.detail:
        m.column(2.3, -2.0, ROOF+1.4, .27, .03, FRAME, 10)
