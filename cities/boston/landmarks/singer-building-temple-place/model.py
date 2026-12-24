"""Singer Building, 55 Temple Place, Boston. Little & Russell, 1926.

Local -y faces Temple Place and +x runs west, to the right as seen from the
street. The survey gives the plan, the 25.0 m roof, the 26.0 m projecting front
and the 28.6 m stair house. Heights between those levels are estimates.
"""
from math import cos, pi, sin
from art import brick, glass, metal, warm, window

PLACE = dict(name="Singer Building", group="building",
             at=[-71.0617672, 42.354847], angle=144.808,
             view=[0, -11, 14, 20.0, 57, 153], anchor=[0, -6, 27],
             # The pack holds the main block and the stair house separately.
             replace=[[0, 0, 1.4, 1.4], [1.78, 3.55, .9, .9]], detail=60)

STONE = "cfc8ba"
TRIM = "e4dccb"
SHADE = "b9b09f"
BUFF = brick("cdbfa6")
RED = brick("98594a")
IRON = metal("25282a")
SASH = "2a2d2e"
FESTOON = metal("4b4f4e")
DARK = [glass("46545c"), glass("3e4b53"), glass("4d5a60")]
LIT = [warm("4c5358"), window("4a5257")]
ROOF = "777a7b"

FRONT, BACK = -11.73, 12.8
EAST, WEST = -3.35, 3.15
TOP = 25.0
RING = [(EAST, FRONT), (WEST, FRONT), (3.16, BACK), (-3.05, BACK)]
STOREY = 3.35
SILLS = [10.25+STOREY*i for i in range(4)]
BAYS = (1.17, 3.25, 5.33)
OCCUPIED = {(0, 1), (1, 0), (3, 2)}
REAR_LIT = {(1, 2), (2, 0)}
DECK = "a8968a"


def pane(floor, bay, occupied=OCCUPIED):
    k = floor+bay
    return LIT[k % 2] if (floor, bay) in occupied else DARK[(2*floor+bay) % 3]


def openings():
    """Centre, half width, sill, head, floor and bay for the upper front."""
    out = [(s, .53, 5.15, 8.35, -1, j) for j, s in enumerate(BAYS)]
    return out+[(s, .53, z, z+2.12, i, j) for i, z in enumerate(SILLS)
                for j, s in enumerate(BAYS)]


def recessed(w, depth=.26):
    """Limestone sheet with actual window reveals, from the balcony up."""
    m, holes = w.model, openings()
    xs = [0]+[x for s in BAYS for x in (s-.53, s+.53)]+[w.length]
    zs = [4.95]+[z for i in (0, 3, 6, 9, 12) for z in holes[i][2:4]]+[23.0]
    for i, (a, b) in enumerate(zip(xs, xs[1:])):
        if i % 2 == 0:
            w.panel((a+b)/2, zs[0], b-a, zs[-1]-zs[0], STONE, 0)
            continue
        for z, t in list(zip(zs, zs[1:]))[::2]:
            w.panel((a+b)/2, z, b-a, t-z, STONE, 0)
    for s, r, z, t, i, j in holes:
        w.panel(s, z, 2*r, t-z, pane(i, j), -depth)
        for q, side in ((s-r, 1), (s+r, -1)):
            pts = [w.pt(q, z, 0), w.pt(q, z, -depth), w.pt(q, t, -depth), w.pt(q, t, 0)]
            m.quad(*(pts if side > 0 else pts[::-1]), SHADE)
        m.quad(w.pt(s-r, z, 0), w.pt(s+r, z, 0), w.pt(s+r, z, -depth), w.pt(s-r, z, -depth), TRIM)
        m.quad(w.pt(s-r, t, -depth), w.pt(s+r, t, -depth), w.pt(s+r, t, 0), w.pt(s-r, t, 0), SHADE)


def sashes(w, s, r, z, t, out, french=False):
    """Slim black frame. Casements get a transom and paired leaves."""
    h = t-z
    for q in (s-r+.035, s+r-.035):
        w.panel(q, z, .07, h, SASH, out+.02)
    for q in (z, t-.07):
        w.panel(s, q, 2*r, .07, SASH, out+.024)
    if french:
        w.panel(s, z, .075, h, SASH, out+.028)
        for k in range(1, 5):
            w.panel(s, z+h*k/5, 2*r, .075 if k == 4 else .04, SASH, out+.032)
    else:
        w.panel(s, z+h*.49, 2*r, .085, SASH, out+.028)


def surround(w, s, r, z, t):
    """Raised moulding across the head and down both jambs."""
    for q in (s-r-.12, s+r+.12):
        w.box(q, z, .075, .07, t-z+.13, TRIM, .035)
    w.box(s, t+.13, 2*r+.33, .1, .085, TRIM, .05)


def shopfront(w):
    n = w.length
    # Dark glazed infill between limestone pilasters. The door sits to the right.
    w.panel(n/2, -1.5, n, 1.95, "6d6961", .02)
    w.panel(2.46, .45, 3.72, 2.35, window("474a49"), .03)
    w.panel(5.02, -.05, 1.38, 2.85, "473429", .03)
    w.panel(3.25, 2.92, 5.0, .88, glass("4d5350"), .03)
    w.box(3.25, 2.78, 5.2, .16, .15, SASH, .08)
    for s in (.36, n-.36):
        w.box(s, -1.5, .62, .3, 5.45, STONE, .15)
        w.box(s, 3.55, .76, .42, .4, TRIM, .19)
    w.box(n/2, 3.92, n, .4, .7, STONE, .2)
    w.box(n/2, 4.62, n, .66, .14, SHADE, .3)
    w.box(n/2, 4.76, n, .96, .19, TRIM, .45)
    if not w.model.detail:
        return
    for s in (.36, n-.36):
        for d in (-.18, 0, .18):
            w.panel(s+d, .2, .07, 3.25, SHADE, .306)
        w.box(s, -1.5, .74, .4, 1.62, TRIM, .2)
    for s in (.72, 2.88, 4.32, 5.76):
        w.box(s, .05, .09, .12, 3.75, SASH, .07)
    # Leaded transom, reduced to a run of oval lights.
    for j in range(7):
        s = 1.08+j*.72
        ring = [w.pt(s+.23*cos(2*pi*k/10), 3.36+.33*sin(2*pi*k/10), .05) for k in range(10)]
        for k in range(1, 9):
            w.model.tri(ring[0], ring[k], ring[k+1], glass("8e9a8f"))
        if j:
            w.panel(s-.36, 2.93, .04, .87, SASH, .055)
    # Panelled wooden door under a small pediment.
    w.panel(4.98, 0, .92, 2.05, "63473a", .06)
    w.panel(4.98, .95, .6, .92, glass("5a5f58"), .075)
    w.box(4.98, 2.08, 1.2, .16, .1, "765747", .08)
    w.model.tri(w.pt(4.38, 2.18, .13), w.pt(5.58, 2.18, .13), w.pt(4.98, 2.56, .13), "765747")
    for j in range(22):
        w.box((j+.5)*n/22, 4.48, .14, .15, .14, TRIM, .46)
    w.model.light(*w.xy(3.0, 1.0), 2.7, 3.4, "ffc98c")


def balcony(w):
    """Second-floor iron rail, bowed at each of the three casements."""
    path = [(.1, .3)]
    for s in BAYS:
        path += [(s+.8*x, .42+.42*y) for x, y in
                 ((-1, 0), (-.82, .6), (-.4, .95), (.4, .95), (.82, .6), (1, 0))]
    path += [(w.length-.1, .3)]
    for a, b in zip(path, path[1:]):
        for z in (5.05, 5.98):
            w.model.beam(w.pt(a[0], z, a[1]), w.pt(b[0], z, b[1]), .028, IRON, 4)
        count = max(1, round(((b[0]-a[0])**2+(b[1]-a[1])**2)**.5/.16))
        for k in range(count):
            p, q = [tuple(u+(v-u)*t/count for u, v in zip(a, b)) for t in (k, k+1)]
            if k % 2:
                p, q = q, p
            w.model.beam(w.pt(p[0], 5.05, p[1]), w.pt(q[0], 5.98, q[1]), .015, IRON, 3)


def entablature(w):
    n = w.length
    for z, h, d, tint in ((22.95, .3, .16, TRIM), (23.25, .55, .1, STONE),
                          (23.8, .2, .3, SHADE), (24.0, .25, .46, TRIM),
                          (24.25, .28, .78, TRIM), (24.53, .22, .9, SHADE)):
        w.box(n/2, z, n, d+.4, h, tint, (d-.4)/2)
    # Balustrade. Its cap is the 26.0 m survey level.
    w.box(n/2, 24.75, n, .42, .22, STONE, .42)
    w.box(n/2, 25.74, n, .5, .26, TRIM, .42)
    if not w.model.detail:
        w.box(n/2, 24.97, n, .24, .77, STONE, .42)
        return
    w.box(n/2, 23.38, n, .1, .29, TRIM, .14)
    for j in range(24):
        w.box((j+.5)*n/24, 23.8, .15, .14, .19, TRIM, .37)
    for s in (.3, 2.21, 4.29, n-.3):
        w.box(s, 24.97, .56, .38, .77, STONE, .42)
    for a, b in ((.58, 1.93), (2.49, 4.01), (4.57, n-.58)):
        for j in range(6):
            w.model.column(*w.xy(a+(b-a)*(j+.5)/6, .42), 24.97, .07, .77, TRIM, 6, .055, False)


def rear(w):
    """Red-brick back wall: three sashes and an escape door per upper floor."""
    for i, z in enumerate(SILLS):
        for j, s in enumerate((.95, 2.3, 3.65)):
            w.panel(s, z, .9, 1.85, pane(i, j, REAR_LIT), .04)
            if w.model.detail:
                sashes(w, s, .45, z, z+1.85, .04)
                w.box(s, z-.14, 1.12, .16, .14, "b9aa97", .06)
        w.panel(5.2, z-.6, .86, 2.2, "d2d0c8", .04)
        if w.model.detail:
            w.box(5.0, z-.8, 1.9, 1.0, .1, IRON, .5)
            for a, b in (((4.05, 0), (4.05, 1)), ((4.05, 1), (5.95, 1)), ((5.95, 1), (5.95, 0))):
                for h in (.3, .85):
                    w.model.beam(w.pt(a[0], z-.7+h, a[1]), w.pt(b[0], z-.7+h, b[1]), .024, IRON, 4)
            for s in (4.05, 4.68, 5.32, 5.95):
                w.model.beam(w.pt(s, z-.7, 1), w.pt(s, z+.15, 1), .024, IRON, 4)


def roof(m):
    m.cap(RING, TOP, ROOF)
    m.box(0, -4.55, TOP+.02, 5.75, 12.9, .12, DECK, bottom=False)
    m.box(-.02, 9.8, TOP+.02, 5.2, 4.7, .1, "978d82", bottom=False)
    # Low coping. The front third of the west side is a solid stone return.
    m.box(WEST-.16, -9.6, TOP, .3, 3.5, 1.0, STONE, bottom=False)
    m.box(WEST-.14, 3.0, TOP, .28, 19.0, .4, TRIM, bottom=False)
    m.box(EAST+.24, -4.6, TOP, .28, 13.4, .4, TRIM, bottom=False)
    m.box(-2.92, 9.6, TOP, .28, 6.1, .55, TRIM, bottom=False)
    m.box(.05, BACK-.16, TOP, 5.66, .28, .55, TRIM, bottom=False)
    # Stair and lift house, an L in plan.
    house = [(1.82, -.68), (3.0, -.68), (3.0, 6.5), (-.08, 6.5), (-.08, 2.12), (1.82, 2.12)]
    m.prism(house, TOP, 28.6, "c4beb1", "888b8b")
    if not m.detail:
        return
    m.edge(house, 28.6, .08, TRIM, 4)
    door = m.wall((-.08, 2.12), (1.82, 2.12))
    door.panel(1.0, TOP+.14, .95, 2.1, "586064", .04)
    side = m.wall((-.08, 6.5), (-.08, 2.12))
    side.panel(1.9, TOP+1.1, 1.0, 1.1, DARK[0], .04)
    # Open rail along the west and east edges of the front terrace.
    for x, a, b in ((WEST-.14, -7.85, -.75), (EAST+.24, -11.0, 1.9)):
        n = round((b-a)/1.4)
        for h in (.75, 1.1):
            m.beam((x, a, TOP+h), (x, b, TOP+h), .025, IRON, 4)
        for k in range(n+1):
            y = a+(b-a)*k/n
            m.beam((x, y, TOP+.4), (x, y, TOP+1.1), .025, IRON, 4)
    for x, y in ((1.35, 7.25), (.35, 7.25)):
        m.box(x, y, TOP, .75, .6, .7, metal("b9bdbc"), bottom=False)
        m.column(x, y, TOP+.7, .24, .05, "575e61", 8)


def build(m):
    front, west, back, east = m.walls(RING)
    for w, paint in ((west, BUFF), (back, RED), (east, BUFF)):
        w.panel(w.length/2, -1.5, w.length, TOP+1.5, paint, 0)
    front.panel(front.length/2, -1.5, front.length, 6.45, STONE, 0)
    front.panel(front.length/2, 23.0, front.length, 2.0, STONE, 0)
    if m.detail:
        recessed(front)
    else:
        front.panel(front.length/2, 4.95, front.length, 18.05, STONE, 0)
    for s, r, z, t, i, j in openings():
        if m.detail:
            sashes(front, s, r, z, t, -.26, i < 0)
            surround(front, s, r, z, t)
        else:
            front.panel(s, z, 2*r, t-z, pane(i, j), .04)
    for s in BAYS:
        front.panel(s, 9.0, .92, .72, FESTOON, .025)
        if m.detail:
            swag = [front.pt(s+.36*x, 9.56-.3*(1-x*x), .06) for x in (-1, -.5, 0, .5, 1)]
            m.rail(swag, .04, metal("858a86"), 4)
    # The limestone turns the exposed west corner in alternating blocks.
    for k in range(16 if m.detail else 1):
        h = .5 if m.detail else 8.0
        size = 1.25 if k % 2 else .95
        west.panel(size/2, 17.0+h*k, size, h, STONE, .025)
        if m.detail and k:
            west.panel(size/2, 17.0+h*k, size, .035, SHADE, .035)
    shopfront(front)
    if m.detail:
        balcony(front)
    else:
        front.box(front.length/2, 5.05, front.length-.3, .04, .9, "85827a", .6)
    entablature(front)
    rear(back)
    roof(m)
