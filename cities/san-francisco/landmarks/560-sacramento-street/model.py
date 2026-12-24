"""560 Sacramento Street, also 215 Leidesdorff and 555-565 Commercial.

An L-shaped, through-block loft of 1909. Metres, +X east, +Y north.
Outline from the city survey, heights and the inner party wall from lidar.
See source.json.
"""
from math import hypot
from art import edges, glass, lit, metal, warm, window

# The survey joins this building to 558 Sacramento, the separate corner
# building. INNER is the party wall between them, read from the lidar.
SW, SE, INNER, EAST = (-6.60, -19.50), (.07, -18.22), (-2.90, -1.00), (9.74, 1.05)
NE, NW, W1, W2 = (7.10, 19.65), (-13.14, 16.02), (-10.95, -2.55), (-9.26, -2.47)
PLAN = [SW, SE, INNER, EAST, NE, NW, W1, W2, (-7.11, -16.49)]

PLACE = dict(name="560 Sacramento Street", at=[-122.402391, 37.7940981], angle=0,
             group="building", order=96, view=[-1, 5, 7, 20.42, 40, 204], detail=62,
             # Only this building's share of the joined survey shell.
             buildingCut=[[(-10.93, -2.31), (10.4, 1.16), (7.5, 20.2), (-13.16, 16.5)],
                          [(-6.52, -19.95), (.17, -18.8), (-2.9, -1.0), (-3.0, -.6),
                           (-9.49, -.8), (-7.08, -16.49)],
                          [(-10.94, -2.62), (-9.23, -2.54), (-9.0, -1.5), (-10.94, -1.8)]])

CREAM = "e9dec6"
SIDE = "cdc3ae"
RED = "7d3630"
IRON = metal("33312f")
SASH = "2d2f30"
PLINTH = "3a3836"
COPING = "74332d"
ROOF = "b9b8b1"
CURB = "cbc8bf"
UNIT = metal("a9adab")
DARK = glass("46565e")
BLIND = glass("5d6a6c")
ROOM = window("8a7c5e")
SHOP = warm("8d7a58")

TOP = 17.25                     # parapet
DECK = 16.5                     # main roof
SHOPS = 4.85                    # head of the storefront
ROWS = [(6.15, 2.15), (9.65, 2.15), (13.45, 1.95)]
DEEP = .32                      # window reveal


def inset(ring, d):
    """Offset a counterclockwise ring inwards by d."""
    out = []
    for i, (x, y) in enumerate(ring):
        a, b = ring[i-1], ring[(i+1) % len(ring)]
        n = []
        for p, q in ((a, (x, y)), ((x, y), b)):
            u, v = q[0]-p[0], q[1]-p[1]
            k = hypot(u, v)
            n.append((-v/k, u/k))
        s = 1+n[0][0]*n[1][0]+n[0][1]*n[1][1]
        out.append((x+d*(n[0][0]+n[1][0])/s, y+d*(n[0][1]+n[1][1])/s))
    return out


def pane(row, col, salt):
    k = (row*5+col*3+salt) % 11
    return ROOM if k in (0, 4) else BLIND if k == 7 else DARK


def block(m, ring, z, tops, tint, cap):
    """A low roof volume with its own height at each corner."""
    for i in range(4):
        j = (i+1) % 4
        m.quad((*ring[i], z), (*ring[j], z), (*ring[j], tops[j]), (*ring[i], tops[i]), tint)
    m.quad(*[(*p, h) for p, h in zip(ring, tops)], cap)


def upper(m, w, centres, width, salt):
    """Three floors of recessed sash windows in a stucco wall."""
    L = w.length
    if not m.detail:
        w.panel(L/2, SHOPS, L, TOP-SHOPS, CREAM, 0)
        for r, (z, h) in enumerate(ROWS):
            for c, s in enumerate(centres):
                w.panel(s, z, width+.12, h, pane(r, c, salt), .05)
        return
    # Solid bands between the window rows, then the piers beside each opening.
    z0 = SHOPS
    for z, h in ROWS:
        w.panel(L/2, z0, L, z-z0, CREAM, 0)
        s0 = 0
        for s in [*centres, None]:
            s1 = L if s is None else s-width/2
            w.panel((s0+s1)/2, z, s1-s0, h, CREAM, 0)
            s0 = s1+width
        z0 = z+h
    w.panel(L/2, z0, L, TOP-z0, CREAM, 0)
    for r, (z, h) in enumerate(ROWS):
        for c, s in enumerate(centres):
            a, b = s-width/2, s+width/2
            for q, p in ((a, (0, -DEEP)), (b, (-DEEP, 0))):
                m.quad(w.pt(q, z, p[0]), w.pt(q, z, p[1]), w.pt(q, z+h, p[1]),
                       w.pt(q, z+h, p[0]), RED)
            m.quad(w.pt(a, z+h, -DEEP), w.pt(b, z+h, -DEEP), w.pt(b, z+h, 0), w.pt(a, z+h, 0), RED)
            m.quad(w.pt(a, z, 0), w.pt(b, z, 0), w.pt(b, z, -DEEP), w.pt(a, z, -DEEP), PLINTH)
            w.panel(s, z, width, h, SASH, -DEEP)
            pairs = 2 if width > 1.6 else 1
            pw = (width-.1*(pairs+1))/pairs
            for i in range(pairs):
                t = a+.1+pw/2+i*(pw+.1)
                w.panel(t, z+.1, pw, h*.5-.13, pane(r, c, salt), -DEEP+.05)
                w.panel(t, z+h*.5+.05, pw, h*.5-.15, pane(r, c, salt), -DEEP+.05)
            w.box(s, z-.16, width+.24, .22, .16, PLINTH, .06)


def trims(m, w):
    """Belt over the shops, string courses, dentils and the red coping line."""
    L = w.length
    w.box(L/2, SHOPS, L, .3, .24, IRON, .08)
    w.box(L/2, SHOPS+.24, L, .2, .2, RED, .05)
    w.box(L/2, 12.2, L, .16, .16, CREAM, .06)
    w.box(L/2, 12.72, L, .26, .18, RED, .1)
    w.box(L/2, TOP-.62, L, .44, .5, COPING, .16)
    if m.detail:
        n = round(L/.52)
        for i in range(n):
            w.box((i+.5)*L/n, 12.42, .25, .14, .28, RED, .06)
        w.box(L/2, 9.0, L, .1, .1, RED, .04)
        w.box(L/2, TOP-.86, L, .2, .22, RED, .08)


def shops(m, w, stops, lights, doors=()):
    """Cast-iron piers, tall black sash and a low basement light in each bay."""
    L = w.length
    back = -.38
    w.panel(L/2, -1.2, L, SHOPS+1.2, SASH, back)
    for c, (a, b) in enumerate(zip(stops, stops[1:])):
        s, wd = (a+b)/2, b-a-.42
        tint = SHOP if c in lights else DARK
        if c in doors:
            w.panel(s, 0, wd, SHOPS, RED, back+.04)
            w.arch(s, .1, wd*.56, 3.35, tint, back+.1, 8 if m.detail else 4)
            continue
        if not m.detail:
            w.panel(s, .35, wd, 4.2, tint, back+.06)
            continue
        w.panel(s, .3, wd, .8, BLIND, back+.06)
        w.panel(s, 1.2, wd, .34, IRON, back+.1)
        for i in range(2):
            t = s+(i-.5)*wd/2
            w.panel(t, 1.68, wd/2-.09, 1.88, tint, back+.06)
            w.panel(t, 3.68, wd/2-.09, .94, tint, back+.06)
    for i, s in enumerate(stops):
        end = i in (0, len(stops)-1)
        t = min(max(s, .3), L-.3) if end else s
        wd = .6 if end else .42
        w.box(t, .75, wd, .5, SHOPS-.75, RED, -.18)
        w.box(t, -1.2, wd+.1, .56, 1.95, PLINTH, -.18)
        if m.detail:
            w.box(t, SHOPS-.34, wd+.12, .58, .2, IRON, -.18)


def escape(m, w, s, width):
    """Three black balconies joined by ladders, with a drop ladder below."""
    floors = [z-.45 for z, _ in ROWS]
    deep = 1.0
    for z in floors:
        w.box(s, z, width, deep, .09, IRON, deep/2)
        a, b = s-width/2, s+width/2
        if not m.detail:
            w.panel(s, z+.1, width, .12, IRON, deep)
            continue
        path = [w.pt(a, z, .05), w.pt(a, z, deep), w.pt(b, z, deep), w.pt(b, z, .05)]
        for up in (.5, .95):
            for p, q in zip(path, path[1:]):
                m.wire((p[0], p[1], z+up), (q[0], q[1], z+up), .022, IRON)
        n = round(width/.32)
        for i in range(n+1):
            t = a+width*i/n
            m.wire(w.pt(t, z, deep), w.pt(t, z+.95, deep), .012, IRON)
        for t in (a+.1, b-.1):
            m.beam(w.pt(t, z-.7, .02), w.pt(t, z, deep*.8), .035, IRON, 3)
    if m.detail:
        for i, (z, up) in enumerate(zip(floors, floors[1:]+[TOP+.5])):
            d = .3 if i % 2 else -.3
            for k in (-.2, .2):
                m.wire(w.pt(s-d+k, z, .72), w.pt(s+d+k, up, .72), .025, IRON)
            for j in range(1, 10):
                t = j/10
                q = s-d+2*d*t
                m.wire(w.pt(q-.2, z+(up-z)*t, .72), w.pt(q+.2, z+(up-z)*t, .72), .014, IRON)


def build(m):
    # Plain party walls. The three street fronts are drawn separately.
    streets = {(SW, SE), (EAST, NE), (NE, NW)}
    for a, b in edges(PLAN):
        if (a, b) not in streets:
            m.quad((*a, -1.2), (*b, -1.2), (*b, TOP), (*a, TOP), SIDE)
    inner = inset(PLAN, .34)
    m.cap(PLAN, TOP, CURB, [inner[::-1]])
    m.sides(inner[::-1], DECK, inner[::-1], TOP, SIDE)
    m.cap(inner, DECK, ROOF)

    sac, leid, comm = m.wall(SW, SE), m.wall(EAST, NE), m.wall(NE, NW)
    bays = lambda w, n: [w.length*i/n for i in range(n+1)]
    mid = lambda w, n: [w.length*(i+.5)/n for i in range(n)]
    for w, n, width, salt, lights, doors in (
            (comm, 6, 1.75, 0, (1, 4), ()), (leid, 6, 1.3, 3, (3,), (0,)),
            (sac, 3, 1.3, 8, (1,), (2,))):
        shops(m, w, bays(w, n), lights, doors)
        upper(m, w, mid(w, n), width, salt)
        trims(m, w)
    escape(m, comm, comm.length*1.5/6, 2.5)
    escape(m, comm, comm.length*4.5/6, 3.3)

    # The long monitor across the L, higher on its south side, and the
    # elevator tower that breaks through it.
    block(m, [(-5.0, -.86), (7.95, 1.25), (7.6, 5.25), (-5.45, 3.2)], DECK,
          [18.75, 18.35, 18.0, 18.0], CURB, metal("a7a9a5"))
    m.box(1.6, 1.98, DECK, 3.45, 3.0, 22.2-DECK, SIDE, .16, CURB)
    m.box(.95, 4.62, DECK, 2.2, 1.5, 2.15, SIDE, .16, CURB)
    # Air handlers and ducts on the west half of the north wing.
    m.box(-9.35, 8.95, DECK+.35, 2.3, 2.4, 2.65, UNIT, .16)
    m.box(-7.5, 9.55, DECK+.35, 1.4, 1.4, 2.0, UNIT, .16)
    m.box(-7.9, 6.1, DECK, 1.9, 1.3, 1.6, metal("9a6e58"), .16)
    if m.detail:
        m.box(1.6, 1.98, 22.2, 3.7, 3.25, .16, metal("8f938f"), .16)
        m.box(-5.9, 9.3, DECK+.6, 1.9, .8, 1.1, UNIT, .16)
        m.box(-9.9, 6.4, DECK, .55, 2.6, 1.3, UNIT, .16)
        m.box(-8.9, 1.85, DECK, 2.7, .8, 1.35, UNIT, .16)
        m.box(-7.75, -.9, DECK, .85, 4.7, 1.45, UNIT, .2)
        m.box(-7.35, -4.7, DECK, 1.2, 2.1, 1.6, UNIT, .16)
        m.box(-6.75, -9.75, DECK, .75, 1.3, 1.0, UNIT, .16)
        m.box(-7.6, 3.9, DECK, 1.7, 1.4, .42, CURB, .16, glass("7f959c"))
        m.box(-5.3, -2.7, DECK, .9, 1.6, .45, CURB, .16, glass("7f959c"))
        for x, y in ((3.6, 16.9), (5.35, 16.4)):
            m.box(x, y, DECK, .8, .7, .75, UNIT, .16)
        for x, y in ((-4.6, 12.5), (-.8, 9.2), (-4.4, -13.2)):
            m.column(x, y, DECK, .14, .8, metal("7d807d"), 6)
        # Drainpipes beside the fire escapes, and the lamp at the arch.
        for t in (comm.length*2.03/6, .22, comm.length-.2):
            m.beam(comm.pt(t, .4, .14), comm.pt(t, TOP-.9, .14), .07, IRON, 4)
        q = leid.length/12
        leid.box(q, 4.0, .3, .3, .42, lit("ffd596"), .12)
        m.light(*leid.pt(q, 3.7, .7), 3.2, "ffc27a")
