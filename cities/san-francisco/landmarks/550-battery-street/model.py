"""550 Battery Street, the west slab of the Golden Gateway apartments.

Local metres. -X faces Battery Street, +Y faces Jackson Street, +X meets the
garage deck. Z is NAVD88 elevation minus 3.9 m. See source.json.
"""
from math import cos, pi, sin
from art import glass, lit, metal, warm, window

X, S, N = 10.0, -43.05, 40.55       # main walls
BASE, STEP, FLOORS = 6.2, 3.0, 20   # underside of the first balcony, then every floor
RAIL, REACH, LONG = 1.25, 2.3, 1.3  # parapet height, projection of the two balcony types
DECK, ROOF, RIM = 6.0, 66.45, 67.57

# The same bays appear on both long fronts, listed by Y.
BALCONIES = [(-42.0, -38.1), (-30.9, -27.1), (-25.4, -21.5), (-14.3, -10.4), (-8.7, -4.9),
             (7.75, 11.6), (13.3, 17.1), (18.8, 22.6), (24.3, 28.2), (35.4, 39.4)]
LINKS = [(-27.1, -25.4), (-10.4, -8.7), (11.6, 13.3), (17.1, 18.8), (22.6, 24.3)]
WINDOWS = [(-38.1, -30.9), (-21.5, -14.3), (-4.9, 7.75), (28.2, 35.4)]
# Shallow full-width balconies cross the window bays on just these floors.
WIDE = {-1: [(0, 6, 10, 17), (0, 3, 7, 12), (0, 5, 11, 15), (0, 3, 8, 13, 16)],
        1: [(1, 5, 12, 17), (1, 4, 8, 15), (1, 7, 13, 16), (1, 3, 9, 14, 18)]}

PLACE = dict(name="550 Battery Street", at=[-122.4001967, 37.7964051], angle=9.1,
             group="building", view=[0, 0, 33, 18.0, 58, 42], detail=58,
             replace=[[(-11, -41), (11, -41), (11, 40), (-11, 40)]],
             clear=[[(-10, -42.8), (21.4, -41.4), (21.4, 39), (-10, 40.3)]])

WALL, WHITE, SHADE, FLOOR = "dcd9d0", "efede6", "bdbbb4", "a5a49f"
GRAVEL, CURB, UNIT = "b5b1a6", "e4e2da", metal("b3b8b8")
PANE, DOOR, SHOP = glass("3a4a55"), glass("33414b"), glass("2f3b43")
FRAME = "8d9294"
GLOWS = [window("c9a26c"), window("b99768"), window("a9a08c")]


def room(side, bay, k):
    """Repeatable choice of occupied rooms, shared by both detail levels."""
    n = (bay*47 + k*59 + side*31 + bay*k*17 + k*k*7) % 103
    return GLOWS[n % 3] if n < 21 else None


def balcony(m, w, a, b, z, reach, ends=0):
    """An open tray with a solid parapet. A and B are distances along the wall.
    Up close it has a floor and both returns. Far away, only its front and the
    outer return of a corner balcony (ENDS) remain."""
    f, top = z + .2, z + RAIL
    def q(*p, paint): m.quad(*[w.pt(*v) for v in p], paint)
    q((a, z, reach), (b, z, reach), (b, top, reach), (a, top, reach), paint=WHITE)
    if m.detail or ends < 0:
        q((a, z, 0), (a, z, reach), (a, top, reach), (a, top, 0), paint=WHITE)
    if m.detail or ends > 0:
        q((b, z, reach), (b, z, 0), (b, top, 0), (b, top, reach), paint=WHITE)
    if m.detail:
        q((a, f, 0), (a, f, reach), (b, f, reach), (b, f, 0), paint=FLOOR)
        t = .12
        q((b, f, reach-t), (a, f, reach-t), (a, top, reach-t), (b, top, reach-t), paint=SHADE)
        q((a, top, reach), (b, top, reach), (b, top, reach-t), (a, top, reach-t), paint=WHITE)
        q((a, f, reach), (a, f, 0), (a, top, 0), (a, top, reach), paint=SHADE)
        q((b, f, 0), (b, f, reach), (b, top, reach), (b, top, 0), paint=SHADE)


def front(m, side):
    w = m.wall((X, S), (X, N)) if side > 0 else m.wall((-X, N), (-X, S))
    def span(a, b): return (a-S, b-S) if side > 0 else (N-b, N-a)
    first = 1 if side > 0 else 0     # the garage deck replaces the lowest trays
    top = BASE + FLOORS*STEP

    for i, bay in enumerate(BALCONIES):
        a, b = span(*bay)
        c, width = (a+b)/2, b-a-.35
        if not m.detail:
            w.panel(c, BASE+.2, width, top-BASE-.7, DOOR, .03)
        for k in range(FLOORS):
            z, glow = BASE + k*STEP, room(side, i, k)
            if k >= first:
                balcony(m, w, a, b, z, REACH, {0: -side, 9: side}.get(i, 0))
            if m.detail:
                w.panel(c, z+.22, width, 2.25, DOOR, .03)
                w.panel(c, z+.22, .1, 2.25, FRAME, .07)
            if glow:
                q = -1 if (i+k) % 2 else 1
                w.panel(c+q*width/4, z+.22, width/2-.1, 2.25, glow, .06)

    # A narrower link and a privacy fin join each pair of balconies.
    for bay in LINKS:
        a, b = span(*bay)
        if m.detail:
            w.box((a+b)/2, BASE+first*STEP, .16, LONG, top-BASE-first*STEP, WALL, LONG/2)
        for k in range(first, FLOORS):
            z = BASE + k*STEP
            if m.detail:        # its neighbors already have the returns
                w.panel((a+b)/2, z, b-a, RAIL, WHITE, LONG)
                m.quad(w.pt(a, z+.2, LONG), w.pt(b, z+.2, LONG),
                       w.pt(b, z+.2, 0), w.pt(a, z+.2, 0), FLOOR)
            else:
                w.panel((a+b)/2, z, b-a, RAIL, WHITE, LONG)

    # Recessed bays with slim vertical windows. The middle bay is wider.
    for i, bay in enumerate(WINDOWS):
        a, b = span(*bay)
        n = 4 if i == 2 else 2
        for j in range(n):
            s = a + (b-a)*(j+.5)/n
            if not m.detail:
                w.panel(s, BASE+.45, 1.05, top-BASE-.9, PANE, .03)
            for k in range(FLOORS):
                z = BASE + k*STEP
                glow = room(side, 11+i*5+j, k)
                if m.detail or glow:
                    w.panel(s, z+.45, 1.05, 2.0, glow or PANE, .05)
                if m.detail:
                    w.panel(s, z+1.05, 1.05, .07, FRAME, .08)
        for k in range(FLOORS):
            z = BASE + k*STEP
            if k in WIDE[side][i]:
                balcony(m, w, a, b, z, LONG)
                if m.detail:
                    w.box((a+b)/2, z+.2, .12, LONG, STEP-.45, WALL, LONG/2)
            else:
                w.panel((a+b)/2, z-.1, b-a, .36, WHITE, .1)


def end(m, side):
    """Plain end walls, a slab edge at every floor and two window columns."""
    w = m.wall((-X, S), (X, S)) if side < 0 else m.wall((X, N), (-X, N))
    for k in range(FLOORS):
        z = BASE + k*STEP
        if m.detail:
            w.box(X, z, 2*X+.5, .45, .22, WHITE, .225)
        else:
            w.panel(X, z, 2*X, .24, WHITE, .4)
        for j, s in enumerate((4.1, 7.6, 12.4, 15.9)):
            glow = room(side*2, 31+j*3, k)
            if m.detail or glow:
                w.panel(s, z+1.0, 1.0, 1.35, glow or PANE, .04)
    if not m.detail:
        for s in (4.1, 7.6, 12.4, 15.9):
            w.panel(s, BASE+1, 1.0, FLOORS*STEP-1.65, PANE, .025)


def arcade(m, a, b, count, seed):
    """Round arches at the street with shopfronts set well behind them."""
    w = m.wall(a, b)
    pitch, pier, top = w.length/count, .5, 5.15
    r = (pitch-pier)/2
    spring = top - r
    n = 10 if m.detail else 4
    for i in range(count):
        c = pitch*(i+.5)
        lo, hi = c-pitch/2, c+pitch/2
        def q(p, paint): m.quad(*[w.pt(*v) for v in p], paint)
        for u, v in ((lo, c-r), (c+r, hi)):
            q([(u, -1, 0), (v, -1, 0), (v, spring, 0), (u, spring, 0)], WALL)
        arc = [(c-r*cos(pi*j/n), spring+r*sin(pi*j/n)) for j in range(n+1)]
        # Wall above the curve, then the white reveal through its thickness.
        outer = [(lo, spring)] + [(lo if j == 0 else hi if j == n else s, BASE)
                                  for j, (s, _) in enumerate(arc)] + [(hi, spring)]
        for j in range(n):
            (s0, z0), (s1, z1) = arc[j:j+2]
            u, v = outer[j+1][0], outer[j+2][0]
            q([(s0, z0, 0), (s1, z1, 0), (v, BASE, 0), (u, BASE, 0)], WALL)
            if m.detail:
                q([(s0, z0, -.55), (s1, z1, -.55), (s1, z1, 0), (s0, z0, 0)], WHITE)
                e = 1 + .16/r
                p = [(c+(s-c)*e, spring+(z-spring)*e) for s, z in arc[j:j+2]]
                q([(s0, z0, .04), (*arc[j+1], .04), (*p[1], .04), (*p[0], .04)], WHITE)
        m.tri(w.pt(lo, spring), w.pt(c-r, spring), w.pt(lo, BASE), WALL)
        m.tri(w.pt(c+r, spring), w.pt(hi, spring), w.pt(hi, BASE), WALL)
        if m.detail:
            q([(c-r, -1, 0), (c-r, -1, -.55), (c-r, spring, -.55), (c-r, spring, 0)], WHITE)
            q([(c+r, -1, -.55), (c+r, -1, 0), (c+r, spring, 0), (c+r, spring, -.55)], WHITE)
        glow = (i*5+seed) % 7 in (1, 4)
        w.panel(c, .35, pitch-.7, 3.5, warm("b98a55") if glow else SHOP, -3.35)
        if m.detail:
            w.panel(c, .35, .1, 3.5, FRAME, -3.3)
            w.panel(c, 2.75, pitch-.7, .1, FRAME, -3.3)


def well(m, x0, x1, y0, y1, top, paint=CURB):
    """A thin rooftop screen around open equipment."""
    t = .22
    for x in (x0, x1):
        m.box(x, (y0+y1)/2, ROOF, t, y1-y0+t, top-ROOF, paint, bottom=False)
    for y in (y0, y1):
        m.box((x0+x1)/2, y, ROOF, x1-x0-t, t, top-ROOF, paint, bottom=False)


def roof(m):
    def ring(x, s, n): return [(-x, s), (x, s), (x, n), (-x, n)]
    wall, lip = ring(X, S, N), ring(12.45, -44.75, 42.1)
    a, b, c = ring(11.8, -44.1, 41.45), ring(9.75, -43.0, 40.6), ring(9.45, -42.7, 40.3)
    # A flared brim: sloping soffit, upturned edge, gutter and inner curb.
    m.sides(wall, 66.2, lip, 66.85, SHADE)
    m.sides(lip, 66.85, lip, RIM, WHITE)
    m.cap(lip, RIM, WHITE, [a])
    m.sides(a[::-1], 66.96, a[::-1], RIM, SHADE)
    m.cap(a, 66.96, CURB, [b])
    m.sides(b, 66.96, b, 67.4, CURB)
    m.cap(b, 67.4, WHITE, [c])
    m.sides(c[::-1], ROOF, c[::-1], 67.4, CURB)
    m.cap(c, ROOF, GRAVEL)

    # Elevator house, its lower annex, and the screened fan wells either side.
    m.box(-.75, 3.7, ROOF, 7.5, 9.0, 72.05-ROOF, SHADE, top=GRAVEL, bottom=False)
    m.box(1.15, -3.5, ROOF, 5.3, 5.5, 69.3-ROOF, CURB, top=GRAVEL, bottom=False)
    well(m, -4.3, 3.3, 10.8, 33.0, 67.77)
    well(m, -4.3, 3.3, -35.5, -6.4, 67.77)
    for y in (38.3, -40.2):
        m.box(-1.45, y, ROOF, 3.5, 4.0, 69.1-ROOF, CURB, top=GRAVEL, bottom=False)
    m.box(2.5, -14.3, ROOF, 7.4, 4.0, 69.3-ROOF, UNIT, bottom=False)
    m.box(7.2, -14.0, ROOF, .2, 8.0, 69.7-ROOF, CURB, bottom=False)
    for y in (-10.0, -18.0):
        m.box(5.25, y, ROOF, 3.7, .2, 69.7-ROOF, CURB, bottom=False)
    m.box(0, -7.9, ROOF, 5.6, 1.7, 1.6, UNIT, bottom=False)
    for x, y, h in ((0, 31.3, 1.1), (-.4, 24, 1.4), (0, 17.8, 1.1), (.3, 13.4, 1.4),
                    (0, -21, 1.1), (-.4, -26.4, 1.4), (0, -33.3, 1.1)):
        m.box(x, y, ROOF, 2.6, 2.2, h, UNIT, bottom=False)
        if m.detail:
            m.column(x, y, ROOF+h, .8, .18, "5b6264", 10)
    if m.detail:
        # Low curbs around the raised middle bay, and slots in the well walls.
        for y in (10.1, -4.9):
            for x in (-7.0, 6.5):
                m.box(x, y, ROOF, 4.9, .2, .85, CURB, bottom=False)
        for x, d in ((-4.3, -.13), (3.3, .13)):
            for y0, count in ((11.9, 14), (-34.4, 18)):
                for i in range(count):
                    y = y0 + i*1.52
                    p = [(x+d, y, 66.65), (x+d, y+.75, 66.65), (x+d, y+.75, 67.5), (x+d, y, 67.5)]
                    m.quad(*(p if d > 0 else p[::-1]), "8b8f8f")


def deck(m):
    """The strip of shared garage deck and covered walk beside the tower."""
    x1, s, n = 21.4, -41.5, 39.1
    ring = [(X, s), (x1, s), (x1, n), (X, n)]
    m.prism(ring, -1, DECK, WALL, "b9b2a6")
    for y in (s+.1, n-.1):
        m.box((X+x1)/2, y, DECK, x1-X, .2, 1.05, CURB, bottom=False)
    m.box(17.75, 0, 9.05, 4.5, 80.8, .25, "8f8a80", top="aaa59b")
    m.box(17.75, -6.8, 9.35, 6.6, 4.5, .5, "77736b", top="a19c92")
    count = 18 if m.detail else 4
    for i in range(count):
        y = -39.6 + 79.2*i/(count-1)
        for x in (16.0, 19.5):
            m.box(x, y, DECK, .32, .32, 3.05, SHADE, top=False, bottom=False)
    if m.detail:
        # Patio dividers under the balconies, and round lamps along the walk.
        for y in (-34.5, -28, -20, -12, -6.5, 1.5, 9.7, 18, 24, 32):
            m.box(12.2, y, DECK, 4.2, .14, 1.35, CURB, bottom=False)
        for i in range(6):
            y = -32 + 12.8*i
            m.box(17.75, y, 8.85, .4, .4, .18, lit("ffd9a0"))


def build(m):
    corners = [(-X, S), (X, S), (X, N), (-X, N)]
    m.sides(corners, BASE, corners, 66.2, WALL)
    arcade(m, (-X, N), (-X, S), 18, 0)
    arcade(m, (-X, S), (X, S), 4, 3)
    arcade(m, (X, N), (-X, N), 4, 5)
    # Set-back shopfront core and the arcade ceiling above it.
    core = [(-6.6, S+3.4), (X, S+3.4), (X, N-3.4), (-6.6, N-3.4)]
    m.sides(core, -1, core, BASE, SHADE)
    m.cap(corners[::-1], BASE, SHADE)
    for y0, y1 in ((S, S+3.4), (N-3.4, N)):      # the arcade stops at the garage
        m.quad((X, y0, -1), (X, y1, -1), (X, y1, BASE), (X, y0, BASE), WALL)
    for side in (-1, 1):
        front(m, side)
        end(m, side)
    roof(m)
    deck(m)
