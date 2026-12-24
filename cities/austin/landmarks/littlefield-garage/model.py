"""Littlefield Garage · 508 Brazos Street, Austin, Texas.

Local +X faces Brazos Street and +Y faces East Sixth Street. The separate
garage at 112 East Fifth Street begins at the party wall, y = -27.9.
"""
from art import brick, glass, lit, metal, rectangle, warm
from architecture import mechanical

PLACE = dict(
    name='Littlefield Garage',
    at=[-97.7419682, 30.2674482],
    angle=-18.1,
    group='building',
    order=78,
    detail=66,
    # Only this garage's part of a municipal outline shared with its neighbour.
    buildingCut=[[0, 1, 51.8, 57.8]],
    view=[3, 3, 10, 18.95, 56, -122],
    anchor=[4, 3, 27.6],
)

W, E, S, N = -24.5, 24.5, -27.9, 27.4
FRONT, CORNER = 25.65, 28.65         # projecting brick on Brazos and Sixth
DECKS = [8.5, 11.5, 14.5, 17.5, 20.5]
BAND, LEDGE = 7.7, 20.9              # top of the arcade, top of the brick frame

BUFF = brick("b99b72")
TRIM = "cdb58f"
CONCRETE = "b9b2a3"
SPANDREL = "bfc0b8"
MESH = "d6d8d2"
VOID = "34373a"
DECK = "aa9c80"
GRAVEL = "4b4e50"
PARTY = "a59a90"
DARK = glass("2c363c")
SHOP = warm("4a4238")
STEEL = metal("353b3e")


def slope(m, x0, x1, y0, y1, z0, z1, base):
    """One parking plate, level across X and falling evenly along Y."""
    a, b, c, d = (x0, y0), (x1, y0), (x1, y1), (x0, y1)
    m.quad((*a, z0), (*b, z0), (*c, z1), (*d, z1), DECK)
    for p, q, u, v in ((a, b, z0, z0), (b, c, z0, z1), (c, d, z1, z1), (d, a, z1, z0)):
        # Street and alley edges are thin slabs above an open parking level.
        open_edge = p[0] == q[0] in (W, E) or p[1] == q[1] == N
        lo, hi = (u-.5, v-.5) if open_edge else (base, base)
        m.quad((*p, lo), (*q, hi), (*q, v), (*p, u), CONCRETE)


def curb(m, x, y0, y1, z0, z1, rise=.95, t=.24):
    """A parapet that follows a sloping deck edge along Y."""
    l, r = x-t/2, x+t/2
    m.quad((r, y0, z0), (r, y1, z1), (r, y1, z1+rise), (r, y0, z0+rise), CONCRETE)
    m.quad((l, y1, z1), (l, y0, z0), (l, y0, z0+rise), (l, y1, z1+rise), CONCRETE)
    m.quad((l, y0, z0+rise), (r, y0, z0+rise), (r, y1, z1+rise), (l, y1, z1+rise), TRIM)


def arch(m, w, s, width, top, fill, *, spring=3.0, rise=1.45, depth=.85, base=-1.3):
    """A low segmental arch cut through the brick, with a real reveal."""
    n = 8 if m.detail else 4
    def pt(i):
        t = i/n
        return s+width*(t-.5), spring+rise*(1-(2*t-1)**2)
    for i in range(n):
        (a, u), (b, v) = pt(i), pt(i+1)
        m.quad(w.pt(a, u), w.pt(b, v), w.pt(b, top), w.pt(a, top), BUFF)
        m.quad(w.pt(a, u, -depth), w.pt(b, v, -depth), w.pt(b, v), w.pt(a, u), TRIM)
        if m.detail:
            m.quad(w.pt(a, u, .07), w.pt(b, v, .07), w.pt(b, v+.36, .07), w.pt(a, u+.36, .07), TRIM)
        m.quad(w.pt(a, base, -depth), w.pt(b, base, -depth),
               w.pt(b, v, -depth), w.pt(a, u, -depth), fill)
    for q, r in ((-depth, 0), (0, -depth)):
        side = -1 if q else 1
        u = s+side*width/2
        m.quad(w.pt(u, base, q), w.pt(u, base, r), w.pt(u, spring, r), w.pt(u, spring, q), BUFF)


def shopfront(m, w, s, width, depth=.85):
    if not m.detail:
        return
    for j in range(5):
        w.box(s+(j/4-.5)*(width-.12), -.5, .1, .1, 3.45, STEEL, -depth+.07)
    w.box(s, 2.72, width-.1, .1, .13, STEEL, -depth+.08)


def elevation(m, a, b, widths, top, fills, seed, pier=1.02):
    """Giant brick piers, arches below, screened parking decks above."""
    w = m.wall(a, b)
    s = 0
    edges = [0]
    for i, (width, fill) in enumerate(zip(widths, fills)):
        c = s+width/2
        clear = width-pier
        arch(m, w, c, clear, BAND, fill)
        if fill in (DARK, SHOP):
            shopfront(m, w, c, clear)
        elif m.detail:
            w.panel(c, 2.72, clear*.62, .17, lit("ffd49a"), -.8)
        for j, z in enumerate(DECKS):
            if z+1.2 > top:
                continue
            # A pale guard at each deck leaves a dark slot below the next slab.
            w.box(c, z-.35, clear, .26, 1.5, SPANDREL, -.42)
            if (i*5+j*3+seed) % 7 in (0, 3):
                w.panel(c+clear*(.21 if (i+j) % 2 else -.2), z+2.0, 1.15, .24, lit("f7d8a4"), -.8)
        if m.detail:
            bars = round(clear/.52)
            for j in range(1, bars):
                u = s+pier/2+clear*j/bars
                m.wire(w.pt(u, BAND+.25, -.16), w.pt(u, top-.35, -.16), .037, MESH)
            for z in (BAND+.32, 11.05, 14.05, 17.05, top-.42):
                w.box(c, z, clear, .09, .1, MESH, -.13)
        s += width
        edges.append(s)
    for u in edges:
        t = max(pier/2, min(w.length-pier/2, u))
        w.box(t, -1.3, pier, .98, top+1.3, BUFF, -.35, top=TRIM)
    w.box(w.length/2, BAND-.05, w.length, .2, .26, TRIM, .05)
    w.box(w.length/2, top-.4, w.length, .95, .42, BUFF, -.37, top=TRIM)
    return w


def build(m):
    # A dark interior sits behind the open decks. The ramps form its lid.
    for a, b, z in (((E-.86, S), (E-.86, -10), 23.5), ((13.5, N-.86), (W+.86, N-.86), 23.5),
                    ((W+.86, N-.86), (W+.86, -10), 21.9), ((W+.86, -10), (W+.86, S), 23.7)):
        w = m.wall(a, b)
        w.panel(w.length/2, -1.4, w.length, z+1.4, VOID, 0)
    # The clipped survey neighbour needs a plain face on the shared line.
    m.box(.1, S-.1, -1.3, 50.2, .16, 30.32, PARTY)
    m.prism(rectangle(19.2, 8.9, 11.1, 37.78), -1.4, 20.6, VOID, cap=False)

    # Measured top decks: two pairs of ramps meet at opposite step walls.
    slope(m, W, -5, S, -10, 23.9, 24.75, 20.6)
    slope(m, W, -5, -10, N, 22, 24.1, 20.6)
    slope(m, -5, 13.9, S, 8, 23.93, 22.05, 20.6)
    slope(m, -5, 13.9, 8, N, 24.72, 23.9, 20.6)
    slope(m, 13.9, E, S, -11, 23.93, 23.93, 20.6)
    m.box(-14.75, -10, 22, 19.5, .28, 4, CONCRETE, top=TRIM)
    m.box(4.45, 8, 22, 18.9, .28, 3.9, CONCRETE, top=TRIM)
    curb(m, -5, -17.2, -10.14, 24.41, 24.75, 1.05)
    curb(m, -5, -9.86, -4.4, 23.1, 22.75, 1.7)
    curb(m, -5, 2.2, 14.6, 22.7, 24.45, 1.25)
    curb(m, W+.12, S, -10.14, 23.9, 24.75)
    curb(m, W+.12, -9.86, 23.3, 22, 23.87)
    curb(m, E-.12, S, -11, 23.93, 23.93)
    m.box(-3.3, N-.12, 23.5, 34.4, .24, 1.72, BUFF, top=TRIM)
    m.box(0, S+.12, 23.4, 48.5, .24, 1.5, CONCRETE, top=TRIM)

    # The occupied top floor is set back above the projecting corner frame.
    top = [(13.9, -11), (E, -11), (E, N+.1), (13.9, N+.1)]
    m.prism(top, 20.6, 24.52, BUFF, GRAVEL)
    for x, y, w, d in ((E-.13, 8.25, .26, 38.5), (13.9, 8.25, .26, 38.5),
                       (19.2, N-.03, 10.34, .26), (19.2, -10.87, 10.34, .26)):
        m.box(x, y, 24.52, w, d, .72, TRIM, bottom=False)
    lights = {2, 7, 11}
    for wall, n, k in ((m.wall((E, -11), (E, N+.1)), 12, 0),
                       (m.wall((E, N+.1), (13.9, N+.1)), 4, 12)):
        for i in range(n):
            u = wall.length*(i+.5)/n
            wall.panel(u, 21.65, 2.15, 1.75, SHOP if i+k in lights or i+k == 14 else DARK, .06)
            if m.detail:
                wall.panel(u, 21.65, .09, 1.75, STEEL, .11)
                wall.box(u, 21.49, 2.4, .2, .14, TRIM, .07)

    # Brazos Street. The southern entrance bay is narrower than the others.
    south = elevation(m, (E, S), (E, -10), [5.1, 6.4, 6.4], 23.75,
                      [VOID, VOID, VOID], 1)
    elevation(m, (FRONT, -10), (FRONT, CORNER), [38.65/6]*6, LEDGE,
              [BUFF, VOID, DARK, SHOP, DARK, DARK], 3)
    m.box(25.05, 9.325, 20.62, 1.2, 38.65, .28, BUFF, top=TRIM, bottom=False)
    m.box(25.05, -9.86, -1.3, 1.1, .28, 22, BUFF)
    # East Sixth Street, first the corner frame and then the longer deck front.
    elevation(m, (FRONT, CORNER), (13, CORNER), [6.325, 6.325], LEDGE, [SHOP, DARK], 5)
    m.box(19.3, 28.05, 20.62, 12.6, 1.2, .28, BUFF, top=TRIM, bottom=False)
    m.box(13.14, 28, -1.3, .28, 1.2, 22, BUFF)
    elevation(m, (13, N), (W, N), [6.25]*6, 23.75, [DARK, BUFF, VOID, BUFF, BUFF, DARK], 2)

    m.box(13.45, N-.42, 20.62, .9, .84, 4.6, BUFF, top=TRIM)

    # A one-storey frontage reaches the municipal outline on Sixth Street.
    shops = m.wall((8.2, 29.35), (-17.8, 29.35))
    for i, fill in enumerate((DARK, SHOP, DARK, DARK)):
        arch(m, shops, 3.25+6.5*i, 5.5, 5.55, fill, spring=2.85, rise=1.2, depth=.7)
        shopfront(m, shops, 3.25+6.5*i, 5.5, .7)
    for i in range(5):
        shops.box(max(.5, min(25.5, 6.5*i)), -1.3, 1, .84, 6.85, BUFF, -.29, top=TRIM)
    for x in (8.06, -17.66):
        m.box(x, 28.4, -1.3, .28, 1.75, 6.85, BUFF, top=TRIM)
    m.quad((-17.8, N, 5.55), (8.2, N, 5.55), (8.2, 29.35, 5.55), (-17.8, 29.35, 5.55), GRAVEL)
    shops.box(13, 5.38, 26, .22, .3, TRIM, .06)

    # The alley side is plain concrete with open parking slots.
    alley = m.wall((W, N), (W, S))
    for z in [2.6, 5.5]+DECKS:
        alley.box(alley.length/2, z-.4, alley.length, .3, 1.35, CONCRETE, -.16)
    for i in range(10):
        alley.box(.4+i*(alley.length-.8)/9, -1.3, .75, .8, 22.4, CONCRETE, -.42)
    if m.detail:
        for z in DECKS:
            for h in (1.2, 1.42):
                m.wire(alley.pt(0, z+h, -.1), alley.pt(alley.length, z+h, -.1), .025, STEEL)

    # Stair heads, rooftop units and the pale patch visible from above.
    m.box(-22.5, 25.3, 22, 4, 4.1, 4.68, BUFF, top="a9adab")
    m.box(17.55, -13.2, 23.93, 2.9, 4.6, 2.6, CONCRETE, top="b7bdbd")
    m.box(-18.6, 25.3, 23.8, 2, 2, 1.4, "d5d5cf")
    m.box(-22.4, 21.6, 23.6, 2.6, 1.7, 1.3, "d5d5cf")
    for i, (x, y, w, d, h) in enumerate(((18.6, 23, 5.2, 1.3, .8), (18.6, 20.3, 5, 1.2, .9),
            (18.8, 16.9, 4, 2.7, 1.45), (18.5, 13.4, 4.8, 1.4, .9), (19.3, 10.8, 3.8, 1.2, .8),
            (17.1, 8.5, 2.6, 2.5, 1.4), (18.4, 5.6, 3.7, 1.3, .8), (18.6, 2.5, 4.8, 1.2, .8),
            (18.7, -4.2, 4.5, 1.2, .8), (18.7, -6.8, 4.6, 1.2, .8))):
        if m.detail:
            mechanical(m, x, y, 24.52, w, d, h, "9ea3a2", vents=2 if d > 2 else 3)
        else:
            m.box(x, y, 24.52, w, d, h, "9ea3a2", bottom=False)
    m.quad((6.4, 21.4, 24.2), (13.5, 21.4, 24.2), (13.5, 26.9, 23.97), (6.4, 26.9, 23.97), "a4abae")
    if m.detail:
        for x, y, z in ((-5, -18, 24.42), (-5, 15.6, 24.45), (-5, 1.4, 23.0), (11.4, -14.8, 23.4)):
            m.box(x, y, z, 7.4, .5, .07, "d9cdb7", bottom=False)
        # Blank sign: its shape is recognizable without marks or lettering.
        x, y = E+1.05, S+5.1
        m.box(x, y, 8.05, 1.9, .28, .85, "d8cba4")
        m.box(x-.3, y, 6.05, .5, .22, 2, "9c8a62")
        for side in (-1, 1):
            face = m.wall((x-.85, y+side*.2), (x+.85, y+side*.2)) if side < 0 else m.wall((x+.85, y+.2), (x-.85, y+.2))
            face.arch(.85, 6.35, 1.35, 1.25, "3f7f86", .02, 8)
    for y in (S+2.55, S+8.3, S+14.7):
        m.light(E+.5, y, 2.7, 4.6, "ffd09a")
    for x in (4.9, -1.6, -8.1):
        m.light(x, 30.1, 2.9, 4, "ffc98e")
