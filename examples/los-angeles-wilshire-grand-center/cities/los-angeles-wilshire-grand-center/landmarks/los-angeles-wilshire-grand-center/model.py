"""Wilshire Grand Center, Los Angeles. Tower, sail crown, spire and podium.

Local X runs along the tower toward Figueroa Street. Negative Y faces 7th Street.
"""
from art import (clear_glass, glass, glow, metal, pavers, silvered, warm,
                 washed, water)

# Podium edge, from Francisco Street along 7th to the prow, then back round the glass.
SOUTH = [(-87.5, -90.2), (-65, -82.8), (-37.5, -73.7), (-10, -64.5), (17, -55.5)]
CURVE = [(17, -55.5), (14.3, -49.4), (10, -43.6), (4, -38.3), (-3, -34.4), (-10, -32.2),
         (-20, -30.8), (-30, -28.7), (-41, -24.6)]

PLACE = dict(name="Wilshire Grand Center", at=[-118.259901852, 34.050105059], angle=-38.29,
             group="building", view=[-14, -14, 140, 16.6, 60, 80], detail=60,
             replace=[SOUTH + CURVE[1:7] + [(-24, -30), (-24, -14.4), (-2, -16.6), (16, -15.1),
                      (30.6, -11.8), (33.6, -4.5), (33.6, 6), (29, 6), (29, 16.4), (-7, 18.2),
                      (-50, 18.8), (-87.5, 18.8)]],
             lot=dict(ground=[(-88.7, -91.8), (18.2, -56.6), (39, -49.2), (39, 20), (-88.7, 20)],
                      surface="plaza"))

BLUE = silvered("7fa9c2")
NORTH = silvered("7599af")
END = glass("456476")
SPINE = glass("38505f")
DARK = glass("2c3f4b")
LINE = metal("7c9db1")
WHITE = metal("e6ebec")
STEEL = metal("c3ccd0")
SAIL = glass("66808d")
ROOF = metal("a4a9aa")
SHEET = metal("b3b8b8")
STONE = pavers("aaa69e")
DECK = pavers("cfc8bb")
ROOM = warm("7196ab")
OFFICE = warm("6a8b9c")

# Height, then the west and east tips of the south sheet, north sheet and spine.
PROFILE = [(0, -40.7, 31, -41, 29, -41.6, 34), (49, -40.3, 30.8, -40.2, 29, -41, 33.1),
           (97, -38.8, 29.5, -37.6, 27.4, -39.5, 31.4), (133, -36.8, 28.5, -35.6, 27, -38.2, 30.2),
           (181, -33.2, 27.3, -32, 25.6, -35.1, 28.6), (229, -28.4, 26, -27, 24, -31, 27),
           (255, -25.3, 25.3, -23.8, 23.4, -28.6, 26.4)]
KEYS = [p[0] for p in PROFILE]
OFFICES = [22.6+4.33*i for i in range(17)]
ROOMS = [105+3.525*i for i in range(41)]
S, N = 10, 6            # facets along the curved south and north faces
TOP = 255


def lerp(a, b, t):
    return a+(b-a)*t


def table(rows, h):
    for a, b in zip(rows, rows[1:]):
        if h <= b[0]:
            t = (h-a[0])/(b[0]-a[0])
            return [lerp(p, q, t) for p, q in zip(a[1:], b[1:])]
    return list(rows[-1][1:])


def south(x):
    return -16.63+.0046*(x+2)**2


def ring(h):
    """Tower outline at one height. The vertex order is the same all the way up."""
    sw, se, nw, ne, w, e = table(PROFILE, h)
    bow = .0014 if h < 104 else 0
    crest = 18.2 if h < 104 else 16.65
    out = [(x, south(x)) for x in (lerp(sw, se, i/S) for i in range(S+1))]
    a, b = south(sw)+.5, south(se)+.5
    out += [(se, b), (se-1.3, b), (se-1.3, -4.5), (e, -4.5), (e, 6), (ne-1.3, 6), (ne-1.3, 15.8), (ne, 15.8)]
    out += [(x, crest-bow*(x+7)**2) for x in (lerp(ne, nw, i/N) for i in range(N+1))]
    out += [(nw, 15.8), (nw+1.3, 15.8), (nw+1.3, 6), (w, 6), (w, .5), (w+1.6, .5), (w+1.6, -4.5),
            (sw+1.5, -4.5), (sw+1.5, a), (sw, a)]
    return out


E0 = S+1                # first edge of the east end
N0 = S+9                # first edge of the north face
W0 = N0+N+1             # first edge of the west end
# Broad faces of the two ends. The other end edges are thin returns.
EASTS = [(E0+1, 1.6), (E0+3, 2.2), (E0+5, 2)]
WESTS = [(W0+1, 2), (W0+3, 1.5), (W0+5, 1.5), (W0+7, 1)]


def face(m, i, h0, h1, tint, t0=0, t1=1, out=.1):
    """A panel on edge i, lying on the tapering wall."""
    low, high = ring(h0), ring(h1)
    j = (i+1) % len(low)

    def at(r, t, h):
        (ax, ay), (bx, by) = r[i], r[j]
        d = ((bx-ax)**2+(by-ay)**2)**.5
        return (lerp(ax, bx, t)+out*(by-ay)/d, lerp(ay, by, t)-out*(bx-ax)/d, h)
    m.quad(at(low, t0, h0), at(low, t1, h0), at(high, t1, h1), at(high, t0, h1), tint)


def tint_of(i):
    if i < S:
        return BLUE
    if N0 <= i < N0+N:
        return NORTH
    if i in (E0+3, W0+3, W0+5):
        return SPINE
    return END


def tower(m):
    levels = KEYS[:3]+[103.9, 104]+KEYS[3:]
    for h0, h1 in zip(levels, levels[1:]):
        low, high = ring(h0), ring(h1)
        for i in range(len(low)):
            j = (i+1) % len(low)
            m.quad((*low[i], h0), (*low[j], h0), (*high[j], h1), (*high[i], h1), tint_of(i))
    top = ring(TOP)
    m.cap(top, 252.6, ROOF)

    # White floor edges at the notched ends, thin blue-grey joints on the broad sheets.
    floors = OFFICES+ROOMS
    for k, h in enumerate(floors):
        for i, _ in EASTS+WESTS:
            face(m, i, h-.62, h+.62, STEEL if i in (E0+3, W0+3) else WHITE, out=.14)
        if m.detail:
            for i in range(S):
                face(m, i, h-.17, h+.17, LINE, out=.08)
            for i in ([N0+q for q in range(N)] if h < 104 else [N0]):
                if h < 104:
                    face(m, i, h-.17, h+.17, LINE, out=.08)
                else:
                    a, b = ring(h)[N0+N], ring(h)[N0]
                    m.quad((b[0], 16.73, h-.17), (a[0], 16.73, h-.17), (a[0], 16.73, h+.17),
                           (b[0], 16.73, h+.17), LINE)

    # Occupied rooms. The same bays stay lit in the overview.
    for k, h in enumerate(floors[:-3]):
        hotel = h > 104
        rise = 3.525 if hotel else 4.33
        for i in list(range(S))+[N0+q for q in range(N)]:
            for b in range(3):
                if (k*37+i*53+b*71+k*i*7+k*b*13) % 97 < (7 if hotel else 9):
                    face(m, i, h+.75, h+rise-.75, ROOM if hotel else OFFICE,
                         (b+.2)/3, (b+.8)/3, .11)
        for i, _ in EASTS+WESTS:
            if (k*k*17+i*41+k*31+k*i*5) % 89 < 9:
                face(m, i, h+.8, h+rise-.8, ROOM, .3, .62, .2)

    # Transfer storeys. White braces cross the south sheet and both ends.
    for i in range(S):
        face(m, i, 91.9, 104.6, DARK, out=.13)
    brace(m, range(S), 92.2, 104.3)
    for i, _ in (EASTS[0], EASTS[2], WESTS[0], WESTS[3]):
        slash(m, i, 92, 104.5)
        slash(m, i, 243, 254.4)
    for i in list(range(S))+[N0+q for q in range(N)]:
        face(m, i, 254.2, 255, WHITE, out=.12)
    if m.detail:
        # Four pairs of raised fins on the upper south sheet.
        for i, t in ((1, .5), (3, .5), (5, .5), (7, .5)):
            for d in (-.09, .09):
                for h0, h1 in ((133, 181), (181, 229), (229, 240)):
                    face(m, i, h0, h1, WHITE, t+d-.025, t+d+.025, .3)
    # Light strips climb the corners of the spine.
    for i, t in ((W0+4, .5), (E0+3, .97), (W0+3, .97)):
        for h0, h1 in zip(KEYS[1:], KEYS[2:]):
            face(m, i, h0, h1, washed("d4e4ee"), t-.03, t+.03, .2)


def slash(m, i, h0, h1, back=False, w=.17):
    low, high = ring(h0), ring(h1)
    (ax, ay), (bx, by) = low[i], low[(i+1) % len(low)]
    (cx, cy), (dx, dy) = high[i], high[(i+1) % len(high)]
    if back:
        ax, ay, bx, by, cx, cy, dx, dy = bx, by, ax, ay, dx, dy, cx, cy
    d = ((bx-ax)**2+(by-ay)**2)**.5
    ox, oy = .24*(by-ay)/d, -.24*(bx-ax)/d
    if back:
        ox, oy = -ox, -oy
    p = [(ax+ox, ay+oy, h0), (lerp(ax, bx, w)+ox, lerp(ay, by, w)+oy, h0),
         (dx+ox, dy+oy, h1), (lerp(dx, cx, w)+ox, lerp(dy, cy, w)+oy, h1)]
    m.quad(*(p[::-1] if back else p), WHITE)


def brace(m, bays, h0, h1):
    for i in bays:
        slash(m, i, h0, h1, back=i % 2 == 1)
        face(m, i, h0, h1, WHITE, 0, .09, .25)
        face(m, i, h0-.5, h0+.5, WHITE, out=.25)
        face(m, i, h1-.5, h1+.5, WHITE, out=.25)


SLOPE = [(-28.6, 268.5), (-25, 270.8), (-18, 274.1), (-8, 278), (0, 280.6), (10, 282), (20, 282.7), (26.2, 282.8)]
STATIONS = [-28.6, -26, -23, -18, -12, -5, 2, 9, 15, 20, 24, 26.2]


def crest(x):
    return table(SLOPE, x)[0]


def sail(x, h):
    """Front of the crown. It leans back and its west tip draws in as it rises."""
    y = -6.5+(.0086 if x < 0 else .0084)*(x+1)**2+.113*(h-259.5)
    return x+(max(0, h-257)*.21 if x < -28 else max(0, h-257)*.1 if x < -25 else 0), min(5.6, y)


def crown(m):
    base = 252.6
    ledge = [(x, min(5.9, -9.8+.0125*(x+1)**2)) for x in STATIONS]
    m.prism(ledge+[(26.2, 6.1), (-28.6, 6.1)], base, 256.3, STEEL, ROOF)
    for a, b in zip(STATIONS, STATIONS[1:]):
        cuts = [256.3, 266, 400]
        for h0, h1 in zip(cuts, cuts[1:]):
            p, q = min(h1, crest(a)), min(h1, crest(b))
            m.quad((*sail(a, h0), h0), (*sail(b, h0), h0), (*sail(b, q), q), (*sail(a, p), p), SAIL)
        p, q = crest(a), crest(b)
        (ax, ay), (bx, by) = sail(a, p), sail(b, q)
        ex = sail(a, 256.3)[0], sail(b, 256.3)[0]
        m.quad((ex[1], 6.1, 256.3), (ex[0], 6.1, 256.3), (ax, 6.1, p), (bx, 6.1, q), SAIL)
        m.quad((ax, ay, p-.7), (bx, by, q-.7), (bx, 6.1, q-.7), (ax, 6.1, p-.7), DARK)
        m.beam((ax, ay, p), (bx, by, q), .32, WHITE, 4)
        m.beam((ax, 6.1, p), (bx, 6.1, q), .32, WHITE, 4)
    for x in (-28.6, 26.2):                                   # the two short ends
        h = crest(x)
        a, b = (*sail(x, 256.3), 256.3), (*sail(x, h), h)
        c, d = (b[0], 6.1, h), (a[0], 6.1, 256.3)
        m.quad(*((d, a, b, c) if x < 0 else (a, d, c, b)), SAIL)
    # Paired horizontal rails measured every 3.15 m, clipped by the sloping rim.
    for k in range(8):
        h = 259.6+3.15*k
        for a, b in zip(STATIONS, STATIONS[1:]):
            if min(crest(a), crest(b)) < h+.6:
                continue
            for z, tall in ((h-.3, .6),)+(((h+.75, .22),) if m.detail else ()):
                tint = washed("cddde6") if k % 2 else WHITE
                (ax, ay), (bx, by) = sail(a, z), sail(b, z)
                m.quad((ax, ay-.2, z), (bx, by-.2, z), (bx, by-.2, z+tall), (ax, ay-.2, z+tall), tint)
                m.quad((bx, 6.3, z), (ax, 6.3, z), (ax, 6.3, z+tall), (bx, 6.3, z+tall), tint)
    if m.detail:
        for a, b in zip(STATIONS[2:], STATIONS[3:]):          # open lattice over the top
            p, q = crest(a), crest(b)
            m.beam((*sail(a, p), p), (a, 6.1, p), .16, WHITE, 3)
            m.beam((*sail(a, p), p), (b, 6.1, q), .13, STEEL, 3)
    # Rescue platform, window-washing arm and plant at the summit.
    m.box(5, 1.2, 281.5, 10, 8.6, .55, ROOF)
    m.box(20, 2.6, 282.4, 5.6, 4.6, 2.6, STEEL)
    m.box(-14, 1.4, 274, 2.2, 2.2, 7.2, STEEL)
    m.beam((-18, .6, 282), (-2.4, 2, 280.8), .5, STEEL, 4)


def spire(m):
    x, y = 27.45, 3.4
    m.column(x, y, 240, .76, 60, WHITE, 8, cap=False)
    m.column(x, y, 300, .76, 18, WHITE, 8, .45, cap=False)
    m.column(x, y, 318, .45, 17.3, WHITE, 8, .16)
    m.column(x, y, 334.6, .24, .5, glow("ff6a55"), 6)


# Louvred main roof. South-north rows of east edge X, then heights at west, middle, east.
SHELL = [(None, -65, 30.5, 31, 31), (-62, -56.5, 37.6, 36.5, 34.8), (-42, -49, 40.7, 39.2, 36.4),
         (-22, -41, 41.6, 40.3, 36.4), (-15, -50, 41.4, 40.4, 38.2), (-7, -50, 41, 40.3, 38.5), (16, -50, 39.2, 39.3, 38.8)]


def shell(detail):
    rows = []
    for y, e, a, b, c in SHELL:
        if y is None:
            rows.append([(-87.5, -90.2, a), (-76.25, -86.5, b), (-65, -82.8, c)])
        else:
            rows.append([(-87.5, y, a), ((e-87.5)/2, y, b), (e, y, c)])
    if not detail:
        return rows
    fine = rows[:1]
    for lo, hi in zip(rows, rows[1:]):
        n = max(1, round((hi[0][1]-lo[0][1])/8))
        fine += [[tuple(lerp(u, v, k/n) for u, v in zip(p, q)) for p, q in zip(lo, hi)] for k in range(1, n+1)]
    return fine


def screen_wall(m, a, b, ta, tb, tint, bands=True, out=.16):
    """A wall between two plan points with its own top height at each end."""
    m.quad((*a, 0), (*b, 0), (*b, tb), (*a, ta), tint)
    d = ((b[0]-a[0])**2+(b[1]-a[1])**2)**.5
    ox, oy = out*(b[1]-a[1])/d, -out*(b[0]-a[0])/d
    if bands:
        for f in (.2, .4, .6, .8, .985):
            if not m.detail and f in (.2, .6):
                continue
            m.quad((a[0]+ox, a[1]+oy, ta*f-.28), (b[0]+ox, b[1]+oy, tb*f-.28),
                   (b[0]+ox, b[1]+oy, tb*f+.28), (a[0]+ox, a[1]+oy, ta*f+.28), STEEL)


def podium(m):
    rows = shell(m.detail)
    for lo, hi in zip(rows, rows[1:]):
        for i in (0, 1):
            m.quad(lo[i], lo[i+1], hi[i+1], hi[i], SHEET)
        m.quad((*hi[0][:2], 11), (*lo[0][:2], 11), lo[0], hi[0], ROOF)          # Francisco side
        m.quad((*hi[0][:2], 0), (*lo[0][:2], 0), (*lo[0][:2], 11), (*hi[0][:2], 11), END)
        m.quad((*lo[2][:2], 24), (*hi[2][:2], 24), hi[2], lo[2], END)           # above the deck
        if m.detail:
            for u, v in zip(hi, hi[1:]):                                      # raised sheet seams
                m.beam((u[0], u[1], u[2]+.05), (v[0], v[1], v[2]+.05), .17, ROOF, 4)
    north = rows[-1]
    for u, v in zip(north, north[1:]):
        m.quad((*v[:2], 31.9), (*u[:2], 31.9), u, v, ROOF)
    # Wilshire Boulevard frontage and the lower link beside the tower.
    m.quad((-50, 18.8, 0), (-87.5, 18.8, 0), (-87.5, 18.8, 11), (-50, 18.8, 11), END)
    m.quad((-50, 18.8, 11), (-87.5, 18.8, 11), (-87.5, 18.8, 31.9), (-50, 18.8, 31.9), ROOF)
    m.quad((-87.5, 16, 31.9), (-50, 16, 31.9), (-50, 18.8, 31.9), (-87.5, 18.8, 31.9), SHEET)
    m.quad((-87.5, 18.8, 0), (-87.5, 16, 0), (-87.5, 16, 31.9), (-87.5, 18.8, 31.9), ROOF)
    m.quad((-50, 16, 0), (-50, 18.8, 0), (-50, 18.8, 31.9), (-50, 16, 31.9), ROOF)
    m.prism([(-50, -15), (-41, -22), (-38.4, -12), (-38.4, 16.3), (-50, 16.3)], 0, 31, END, ROOF)
    for i in range(9):                                        # upper wall windows, mostly dark
        x = -84.6+3.9*i
        hot = i in (2, 7)
        if m.detail or hot:
            m.quad((x+1.2, 18.95, 14), (x-1.2, 18.95, 14), (x-1.2, 18.95, 27), (x+1.2, 18.95, 27),
                   OFFICE if hot else DARK)
    for i in range(14):
        y = 12-7*i
        if -9 < y < 14:
            continue
        hot = i in (5, 10)
        if m.detail or hot:
            m.quad((-87.66, y+1.6, 14), (-87.66, y-1.6, 14), (-87.66, y-1.6, 25), (-87.66, y+1.6, 25),
                   OFFICE if hot else DARK)
    # Blank display panel in its frame.
    m.box(-87.7, 3, 11.5, .5, 13.6, 19.2, STEEL)
    m.box(-88, 3, 12.1, .3, 12.6, 18, glass("20272c"))

    # Curved glass front and the 7th Street wall.
    tops = [20, 20.6, 21.6, 23.6, 28.2, 31.8, 32.2, 32.2, 32.6]
    glass_wall = silvered("7d99a4")
    for i, (a, b) in enumerate(zip(CURVE, CURVE[1:])):
        screen_wall(m, a, b, tops[i], tops[i+1], glass_wall)
        for f in range(4):
            if (i*5+f*7) % 11 < 3:
                z = 3+5.3*f
                p, q = [(lerp(a[0], b[0], t), lerp(a[1], b[1], t)) for t in (.25, .6)]
                d = ((b[0]-a[0])**2+(b[1]-a[1])**2)**.5
                ox, oy = .12*(b[1]-a[1])/d, -.12*(b[0]-a[0])/d
                m.quad((p[0]+ox, p[1]+oy, z), (q[0]+ox, q[1]+oy, z), (q[0]+ox, q[1]+oy, z+2.6),
                       (p[0]+ox, p[1]+oy, z+2.6), OFFICE)
    rims = [30.5, 31, 29.4, 26, 20]
    for (a, b), u, v in zip(zip(SOUTH, SOUTH[1:]), rims, rims[1:]):
        screen_wall(m, a, b, u, v, END if a[0] < -40 else glass_wall)

    # Pool deck, with a garden terrace one level below inside the glass prow.
    m.cap([(-65, -82.8), (-37.5, -73.7), (-10, -64.5), (-10, -32.2), (-20, -30.8), (-30, -28.7),
           (-41, -24.6), (-49, -42), (-56.5, -62)], 25.2, DECK)
    m.cap([(-10, -64.5), (17, -55.5), (14.3, -49.4), (10, -43.6), (4, -38.3), (-3, -34.4), (-10, -32.2)],
          14.2, DECK)
    m.quad((-10, -64.5, 14.2), (-10, -32.2, 14.2), (-10, -32.2, 25.2), (-10, -64.5, 25.2), END)
    pool = [(-42.5, -63), (-17, -55.4), (-17, -50.3), (-40.3, -56.7)]
    m.cap(pool, 25.42, water("55bfd0"))
    m.box(-16, -38.5, 25.2, 6, 5, 7.3, STEEL)
    if m.detail:
        for a, b in zip(pool, pool[1:]+pool[:1]):
            m.beam((*a, 25.4), (*b, 25.4), .25, WHITE, 4)
        for i in range(8):
            x = -39+2.9*i
            m.box(x, .272*x-43.2, 25.2, 1, 2.1, .55, "3f77b5", .27, bottom=False)
            m.box(x, .3*x-53.6, 25.2, 1, 2, .55, "e9ebe8", .27, bottom=False)
    for x, y in ((-45, -47), (-47, -52.5), (-50.5, -59), (-52, -65.5)):
        m.tree(x, y, 25.2, 5.2)
    for x, y in ((1, -43), (-3, -52), (6, -51)):
        m.tree(x, y, 14.2, 7.5)
    for x, y in ((-30, -45), (-25, -64), (-45, -72)):
        m.light(x, y, 27, 9, "ffd7a0")


FLOW = [(-41, 31), (-36, 27), (-30, 22.6), (-25, 16.8), (-20, 12.4), (-14, 10.2), (-8, 9.7), (0, 11.4)]


def edge(x):
    for (bx, by), (ax, ay) in zip(CURVE, CURVE[1:]):
        if ax <= x <= bx:
            return lerp(ay, by, (x-ax)/(bx-ax))
    return CURVE[-1][1]


def skylight(m):
    """Glass canopy that pours down between the tower and podium."""
    def at(x, z, t):
        return (x, lerp(edge(x)+.3, south(x)-.35, t), z-1.5*4*t*(1-t))
    for (a, p), (b, q) in zip(FLOW, FLOW[1:]):
        for t0, t1 in ((0, .5), (.5, 1)):
            m.quad(at(a, p, t0), at(b, q, t0), at(b, q, t1), at(a, p, t1), clear_glass("a9cfda"))
            if m.detail:
                m.beam(at(a, p, t0), at(b, q, t1), .11, WHITE, 3)
                m.beam(at(a, p, t1), at(b, q, t0), .11, WHITE, 3)
        for t in (0, .5, 1):
            m.beam(at(a, p, t), at(b, q, t), .2, WHITE, 3)
    for x, z in FLOW[1:]:
        for t0, t1 in ((0, .5), (.5, 1)):
            m.beam(at(x, z, t0), at(x, z, t1), .17, WHITE, 3)
    m.quad((-24, edge(-24), 0), (-24, south(-24), 0), (-24, south(-24), 14), (-24, edge(-24), 14), DARK)
    m.light(-12, -24, 6, 12, "ffd29a")


def plaza(m):
    m.cap(PLACE["lot"]["ground"], .05, STONE)
    # Two raised planters and the palms beside the Figueroa Street steps.
    for x, y, w, d in ((14, -21.5, 17, 3), (35.6, -13, 2.6, 15)):
        m.box(x, y, .05, w, d, .85, SHEET, top="66784d", bottom=False)
    for x, y in ((8, -21.5), (13.8, -21.5), (20, -21.5), (35.6, -18), (35.6, -9), (22.5, -42), (18, -35)):
        m.tree(x, y, .5, 11.5, "palm")
    for x, y in ((24, -28), (30, -24), (-2, -22)):
        m.light(x, y, 3.4, 8, "ffd9a4")
    # Entrance glazing and the storefronts at street level.
    for i in range(S):
        face(m, i, .1, 7, DARK, out=.12)
        if i % 3 == 1:
            face(m, i, .8, 5.6, OFFICE, .3, .8, .2)
        face(m, i, 7, 7.7, WHITE, out=.35)
    # Shopfronts and upper lobby bands facing Wilshire Boulevard and Figueroa Street.
    for q in range(N):
        for t in (.05, .55):
            hot = (q*2+(t > .5)) % 5 == 1
            face(m, N0+q, .3, 6.4, OFFICE if hot else DARK, t, t+.4, .12)
        face(m, N0+q, 6.8, 7.5, WHITE, out=.25)
        face(m, N0+q, 15, 15.6, LINE, out=.12)
    for i, _ in EASTS:
        face(m, i, .3, 6.4, DARK, .1, .9, .12)
        for h in (6.8, 12, 17.4):
            face(m, i, h, h+.8, WHITE, out=.14)


def build(m):
    plaza(m)
    tower(m)
    crown(m)
    spire(m)
    podium(m)
    skylight(m)
