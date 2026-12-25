"""219 East 44th Street. Local south faces the street, west is the core."""
from math import cos, sin, radians
from art import glass, lit, metal, rectangle, warm, window

PLACE = dict(name="219 East 44th Street", at=[-73.97237724, 40.75182077],
             angle=-28.8, group="building", detail=90,
             view=[0, -2, 64, 18.1, 52, -20], anchor=[-6, 1, 129],
             replace=[[0, 0, 10, 10]])

WHITE = "dde1e2"
JOINT = "bfc6c9"
GREY = "b4babd"
SEAM = "99a1a5"
SILVER = metal("bac1c5")
BRONZE = metal("38363a")
STEEL = metal("7d868c")
LOUVER = metal("4c5358")
PANE = glass("4d5661")
SKY = glass("6d96ab")
DARK = "3e4347"
DECK = "d9d8d1"
PAVER = "aaa9a2"
CONDOS = [warm("76898f"), window("7196a8"), warm("6c858f")]
ROOMS = [warm("77706a"), window("64747f"), warm("696662")]

W, E, S, N = -11.35, 11.35, -12.2, 12
CORE = -8                       # east side of the blank service slab
TERRACE, PODIUM, SHAFT = 5.3, 15.6, 88.5
BAYS = (-6.45, -2.45, 1.55, 5.55, 9.55)


def ring(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def block(m, area, z, top, paint, cap=None):
    m.prism(ring(*area), z, top, paint, cap)


def rim(m, area, z, h, paint, t=.24, sides=(0, 1, 2, 3)):
    """A parapet whose outer face sits on the given rectangle."""
    x0, y0, x1, y1 = area
    x, y, w, d = (x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0
    parts = [(x, y0+t/2, w, t), (x1-t/2, y, t, d-2*t),
             (x, y1-t/2, w, t), (x0+t/2, y, t, d-2*t)]
    for i in sides:
        a, b, c, e = parts[i]
        m.box(a, b, z, c, e, h, paint, bottom=False)


def hotel(m, wall, face):
    """Floors 4 to 26, one dark framed window per guest room."""
    for i, x in enumerate(BAYS):
        s = x-wall.a[0] if face == 0 else wall.a[0]-x
        for row in range(23):
            z = 16.45+row*3
            seed = (row*row*31 + i*83 + row*i*17 + face*59 + row*7) % 97
            paint = ROOMS[seed % 3] if seed < 18 else PANE
            wall.panel(s, z, 1.8, 1.98, BRONZE, .05)
            wall.panel(s, z+.16, 1.48, 1.68, paint, .09)
            if m.detail:
                wall.box(s, z-.1, 1.95, .24, .13, BRONZE, .1)
                wall.panel(s+.36, z+.16, .09, 1.68, BRONZE, .12)
    if m.detail:
        for row in range(24):
            wall.panel(wall.length/2, 16.1+row*3, wall.length, .055, JOINT, .025)
            if row < 23:
                for q in (.95, 1.9):       # joints stop at the window frames
                    ends = [0] + sorted(x-wall.a[0] if face == 0 else
                                        wall.a[0]-x for x in BAYS) + [wall.length]
                    for j in range(6):
                        a = ends[j]+(.92 if j else 0)
                        b = ends[j+1]-(.92 if j < 5 else 0)
                        if b-a > .2:
                            wall.panel((a+b)/2, 16.1+row*3+q, b-a, .04, JOINT, .025)


def crown(m, area, first, count, z):
    """Full-floor apartments behind narrow white slab edges."""
    h = 3.3
    for face, wall in enumerate(m.walls(ring(*area))):
        if face == 3:
            continue
        n = round(wall.length/1.75)
        step = wall.length/n
        for row in range(count):
            b = z+row*h
            floor = first+row
            wall.box(wall.length/2, b, wall.length+.18, .3, .32, WHITE)
            for i in range(n):
                seed = (floor*floor*37 + i*61 + floor*i*13 + face*43) % 101
                if seed < 15:
                    wall.panel((i+.5)*step, b+.42, step-.14, h-.55,
                               CONDOS[seed % 3], .035)
            if m.detail:
                wall.panel(wall.length/2, b+.98, wall.length, .07, WHITE, .06)
        if m.detail:
            for i in range(n+1):
                s = min(wall.length-.06, max(.06, i*step))
                wall.box(s, z+.32, .16 if i % 3 == 0 else .09, .16,
                         count*h-.32, WHITE, .04)


def drum(m):
    """The bowed metal lounge floats above the second-floor terrace."""
    n = 20 if m.detail else 10

    def arc(r):
        lo = radians(208.4)
        hi = radians(331.6)
        return [(-1.45+r*cos(lo+(hi-lo)*i/n), -3.3+r*sin(lo+(hi-lo)*i/n))
                for i in range(n+1)]
    bow, back, under = arc(8.2), arc(7.95), arc(6.6)
    m.cap(bow[::-1], 7.9, SILVER)
    m.cap(back, 10.45, PAVER)
    for i in range(n):
        a, b, c, d = bow[i], bow[i+1], back[i+1], back[i]
        m.quad((*a, 7.9), (*b, 7.9), (*b, 11.1), (*a, 11.1), SILVER)
        m.quad((*a, 11.1), (*b, 11.1), (*c, 11.1), (*d, 11.1), WHITE)
        m.quad((*c, 10.45), (*d, 10.45), (*d, 11.1), (*c, 11.1), SILVER)
        glow = i*20//n in (4, 5, 11, 15)
        m.quad((*under[i], TERRACE), (*under[i+1], TERRACE),
               (*under[i+1], 7.9), (*under[i], 7.9),
               warm("8f7355") if glow else PANE)
        if m.detail:
            wall = m.wall(a, b)
            for z in (8.55, 9.2, 9.85, 10.5):
                wall.panel(wall.length/2, z, wall.length, .035, SEAM, .025)
            if i % 5 == 0:
                wall.panel(.03, 7.9, .05, 3.2, SEAM, .03)
            m.wall(under[i], under[i+1]).panel(.05, TERRACE, .09, 2.6, STEEL, .03)
    for x in (-5.4, 2.5):
        m.column(x, -9.2, TERRACE, .24, 2.6, WHITE, 10, cap=False)


def street(m):
    block(m, (CORE, S+.35, E, -7.2), 0, TERRACE, metal("6b7073"), PAVER)
    block(m, (W, S+.35, CORE, -8.2), 0, TERRACE, WHITE, PAVER)
    front = m.wall((W, S+.35), (E, S+.35))
    # Bright end piers and a continuous slab edge meet both neighbors.
    front.box(1.35, 0, 2.7, .5, 4.3, WHITE, .1)
    front.box(21.65, 0, 2.1, .5, 4.3, WHITE, .1)
    front.box(front.length/2, 4.3, front.length, .55, 1.12, WHITE, .1)
    for s, w, paint in ((4.1, 2.3, PANE), (8.7, 5, warm("8b704f")),
                        (14.2, 3.1, PANE), (18.8, 2.9, warm("705d49"))):
        front.panel(s, .22, w, 3.55, paint, .05)
        if m.detail:
            n = max(2, round(w/1.2))
            for i in range(n+1):
                front.box(s-w/2+i*w/n, .15, .09, .15, 3.7, BRONZE, .09)
            front.box(s, 2.75, w, .13, .09, BRONZE, .09)
            front.box(s, 0, w+.2, .18, .2, BRONZE, .08)
    # Thin glass entrance canopy on cantilevered steel arms.
    m.box(-1.35, -13.7, 4.25, 10.2, 2.6, .12, glass("718c8d"))
    m.box(-1.35, -15, 4.18, 10.3, .12, .26, STEEL)
    if m.detail:
        for i in range(7):
            m.box(-6.3+i*1.65, -13.65, 4.05, .13, 2.7, .2, STEEL)
        for z in (.7, 1.4, 2.1, 2.8, 3.5):
            for s, w in ((1.35, 2.5), (21.65, 1.9)):
                front.panel(s, z, w, .04, JOINT, .37)
        m.light(-1.35, -13.4, 2.6, 4.2, "ffd9a6")
        m.box(1.35-11.35, S+.06, .1, 1.15, .1, 2.3, STEEL)
        rail = m.wall((W+.1, S+.05), (E-.1, S+.05))
        rail.panel(rail.length/2, 5.42, rail.length, .95, glass("a8bfc3"), 0)
        m.quad((E-.1, S+.04, 5.42), (W+.1, S+.04, 5.42),
               (W+.1, S+.04, 6.37), (E-.1, S+.04, 6.37), glass("a8bfc3"))
        for i in range(13):
            rail.box(i*rail.length/12, 5.42, .06, .07, 1, STEEL)
        rail.box(rail.length/2, 6.37, rail.length, .08, .06, STEEL)
        for x, y in ((-9.6, -10.5), (6.1, -10.8), (8.6, -10.2), (9.5, -8.4)):
            m.column(x, y, TERRACE, .06, .75, STEEL, 6)
            m.column(x, y, TERRACE+.72, .48, .06, "8f7352", 10)
            for dx in (-.8, .8):
                m.box(x+dx, y, TERRACE, .42, .42, .48, DARK)
        for x in (7.6, 10.3):
            m.box(x, -7.7, TERRACE, 1.5, .55, .55, DARK)
            m.ellipsoid(x, -7.7, TERRACE+.8, .72, .3, .42, "617b4f", 7, 4)


def roof(m):
    # Two timber tanks in divided, open-topped cells above the service slab.
    pen = (-11.32, -3.9, -5.3, 6.6)
    x, y = -8.31, 1.35
    m.cap(ring(*pen), 118, DARK)
    for a in m.walls(ring(*pen)):
        low = 116.5 if abs(a.cs) < .1 and a.sn < 0 else 112
        a.box(a.length/2, low, a.length, .28, 128-low, GREY, -.14, WHITE)
        if m.detail:
            for z in (118.8, 121.8, 124.8):
                a.panel(a.length/2, z, a.length, .05, SEAM, .025)
            for i in range(1, 4):
                a.panel(i*a.length/4, 116.6, .05, 11.4, SEAM, .025)
    m.box(x, y, 118, 5.5, .22, 9.9, GREY, top=WHITE, bottom=False)
    for dy in (-2.55, 2.55):
        n = 18 if m.detail else 10
        m.column(x, y+dy, 121.6, 1.95, 4.4, "a88460", n, cap=False)
        m.column(x, y+dy, 126, 2.08, 1.35, "c3a27c", n, upper=0)
        if m.detail:
            for z in (122.3, 123.3, 124.3, 125.3):
                m.column(x, y+dy, z, 1.98, .07, DARK, n, cap=False)
            for dx in (-1.2, 1.2):
                m.box(x+dx, y+dy, 118, .22, 3.2, 3.6, STEEL)
    for cell in ((W, -8.2, CORE, -3.9), (W, 6.6, CORE, N)):
        rim(m, cell, 116.3, .85, WHITE, .2)
        m.box((W+CORE)/2, (cell[1]+cell[3])/2, 116.3, 1.7, 2.1, 1.25, SILVER)
        if m.detail:
            m.column((W+CORE)/2, (cell[1]+cell[3])/2, 117.55, .6, .1, DARK, 12)

    # Plant room, dark equipment well and the twin-fan cooling tower.
    plant = (-5.3, -.3, 7.6, 8.6)
    block(m, plant, 111.9, 116.4, GREY, DECK)
    m.box(1.9, 5, 116.4, 8.3, 6.6, .06, DARK, bottom=False)
    rim(m, (-2.35, 1.6, 6.15, 8.45), 116.4, .75, WHITE, .2)
    m.box(1.55, 6.25, 116.46, 5, 2.15, 1.85, SILVER, bottom=False)
    m.box(1.55, 3.4, 116.46, 5, 1.45, 1.4, "96a2a5", bottom=False)
    for x in (.3, 2.8):
        m.column(x, 6.25, 118.31, .88, .22, DARK, 14 if m.detail else 8)
        if m.detail:
            for a in range(4):
                m.box(x, 6.25, 118.54, 1.5, .16, .04, STEEL, radians(a*45))
    if m.detail:
        for z in (113.4, 114.9):
            for wall in m.walls(ring(*plant))[:3]:
                wall.panel(wall.length/2, z, wall.length, .05, SEAM, .025)
        m.box(-3.9, 5.6, 116.4, 1.6, 2.4, 1.5, SILVER)
        for x in (-1.5, 3.8):
            m.box(x, -.29, 111.9, 1.4, .1, 2.2, BRONZE)
        for x in (-3, 1, 5.5):             # planters on the upper terrace
            m.box(x, -4.05, 111.9, 1.9, .5, .55, DARK)
            m.ellipsoid(x, -4.05, 112.65, .95, .3, .38, "657e55", 7, 4)
        m.box(9, 1.2, 108.5, .8, 2.7, .7, SILVER)


def build(m):
    street(m)
    drum(m)
    # Three-story base, with hotel plant louvers beneath a plain parapet.
    block(m, (CORE-.2, -7.2, E, N), 0, PODIUM, WHITE, DECK)
    rim(m, (CORE, -7.2, E, -5.2), PODIUM, .45, WHITE, .22, (0, 1))
    base = m.wall((CORE, -7.2), (E, -7.2))
    for a, b in ((.7, 15.4), (16.1, 19)):
        base.panel((a+b)/2, 11.25, b-a, 2.35, LOUVER, .04)
        if m.detail:
            for i in range(9):
                base.box((a+b)/2, 11.33+i*.26, b-a, .1, .07, SILVER, .08)
            n = round((b-a)/2.1)
            for i in range(n+1):
                base.box(a+i*(b-a)/n, 11.2, .1, .14, 2.45, WHITE, .1)
    base.panel(17.5, TERRACE+.1, 2, 2.3, warm("7b6751"), .04)
    if m.detail:
        base.panel(17.5, TERRACE, .1, 2.4, BRONZE, .08)
        for i in range(1, 13):
            base.panel(i*base.length/13, 13.75, .04, 2.2, JOINT, .025)
        base.panel(base.length/2, 10.9, base.length, .05, JOINT, .025)

    # A blank full-height slab guards the west lot line.
    block(m, (W, -8.2, CORE, N), 0, 116.3, GREY, DECK)
    if m.detail:
        core = m.walls(ring(W, -8.2, CORE, N))
        for z in range(22, 116, 6):
            for wall, a, b in ((core[0], 0, 3.35), (core[1], 0, 2.9),
                               (core[2], 0, 3.35), (core[3], 0, 20.2)):
                wall.panel((a+b)/2, z, b-a, .055, SEAM, .025)
        for s in (5.05, 10.1, 15.15):
            core[3].panel(s, 27, .055, 89.2, SEAM, .025)

    # Hotel shaft. Rooms face the street and rear yard; the east side is blank.
    body = ring(CORE-.2, -5.2, E, N)
    m.sides(body, PODIUM, body, SHAFT, WHITE)
    m.cap(body, SHAFT, DECK)
    south = m.wall((CORE, -5.2), (E, -5.2))
    north = m.wall((E, N), (CORE, N))
    hotel(m, south, 0)
    hotel(m, north, 1)
    for wall in (south, north):
        for a, b, n in ((2.35, 6.35, 4), (8.75, 14.05, 5), (16.6, 18.7, 2)):
            if wall is north:
                a, b = wall.length-b, wall.length-a
            wall.panel((a+b)/2, 85.75, b-a, 1.6, LOUVER, .05)
            if m.detail:
                for i in range(n+1):
                    wall.box(a+i*(b-a)/n, 85.7, .1, .12, 1.7, WHITE, .07)
        wall.box(wall.length/2, 88.1, wall.length, .22, .75, WHITE, .06)
    east = m.wall((E, -5.2), (E, N))
    east.panel(east.length/2, PODIUM, east.length, 72.5, GREY, .035)
    east.box(east.length/2, 88.1, east.length, .2, .75, WHITE, .05)
    if m.detail:
        for z in range(22, 88, 6):
            east.panel(east.length/2, z, east.length, .055, SEAM, .06)
        for i in range(1, 4):
            east.panel(i*east.length/4, PODIUM, .055, 72.5, SEAM, .06)
        # Glass guard around the lowest penthouse garden.
        for a, b in (((E-.12, -4.9), (E-.12, N-.1)), ((E-.12, N-.1), (CORE, N-.1))):
            rail = m.wall(a, b)
            rail.box(rail.length/2, 88.85, rail.length, .05, .85, glass("a8bfc3"))
            rail.box(rail.length/2, 89.7, rail.length, .09, .06, STEEL)
        for x in (-5, -1, 3, 7):
            m.box(x, 11.3, SHAFT, 2.2, .55, .55, DARK)
            m.ellipsoid(x, 11.3, SHAFT+.8, 1.05, .32, .42, "647b52", 7, 4)

    # Six broad apartment floors, then a narrower seventh.
    broad = (CORE-.2, -4.9, 10.1, 8.6)
    upper = (CORE-.2, -4.9, 7.6, 8.6)
    block(m, broad, SHAFT, 108.3, SKY, DECK)
    block(m, upper, 108.3, 111.6, SKY, DECK)
    crown(m, broad, 28, 6, SHAFT)
    crown(m, upper, 34, 1, 108.3)
    rim(m, broad, 108.3, .55, WHITE, .2, (0, 1, 2))
    rim(m, upper, 111.6, .7, WHITE, .2, (0, 1, 2))
    roof(m)

    # Low service annex in the rear yard.
    block(m, (W, N, -2.15, 18.45), 0, 5.1, GREY, PAVER)
    rim(m, (W, N, -2.15, 18.45), 5.1, .7, WHITE, .2, (1, 2, 3))
    m.box(-6.7, 16.7, 5.1, 5.5, 1.9, 2.1, SILVER)
