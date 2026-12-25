"""Lenovo Center, Raleigh. Metres, z=0 at 130.0 m survey elevation.

Local +X points southeast through the main lobby, +Y northeast. Plan and
levels are fitted to the 2001 USGS lidar returns listed in source.json.
"""
from math import atan2, cos, hypot, sin, tau
from art import curtain, glass, metal, standing_seam, warm, edges, pavement

# The pack derives its ground from local minima, so its terrain swells under
# this wide roof. The offset restores the true 130.0 m datum at the origin.
PLACE = dict(
    name="Lenovo Center",
    at=[-78.7218794, 35.8033618],
    angle=-52,
    offset=-11.85,
    group="stadium",
    order=5,
    detail=60,
    view=[4, 0, 1, 17.75, 55, -24],
    anchor=[0, 0, 28],
    replace=[],
)

N = 72
PRECAST = "ddd4c3"
PANEL = "cfc5b3"
TRIM = "f0eee7"
RING_ROOF = "dedfda"
DECK = "b9b4a9"
TEAL = curtain("4f9a90")
DARK_TEAL = glass("2f6c69")
FRAME = "bfe0d6"
STEEL = metal("d3d8da")
RED = "c5262f"


def oval(cx, cy, a, b, n, count=N):
    """Superellipse with evenly spread bearings, counterclockwise."""
    out = []
    for i in range(count):
        t = tau*i/count
        c, s = cos(t), sin(t)
        r = (abs(c/a)**n + abs(s/b)**n)**(-1/n)
        out.append((cx+r*c, cy+r*s))
    return out


RING = oval(.5, -2.1, 85.3, 68, 2.23)      # lower outer wall
DRUM = (.3, 0, 83.2, 56, 2.05)             # high roof


def bow(x0, half, n=18):
    """Southeast frontage, a shallow arc bulging toward the forecourt."""
    ys = [-half+2*half*i/n for i in range(n+1)]
    return [(x0-.0095*y*y, y) for y in ys]


def parapet(m, ring, z, top, paint, thick=.7):
    """Inner face and coping. The outer wall already rises to top."""
    cx = sum(p[0] for p in ring)/len(ring)
    cy = sum(p[1] for p in ring)/len(ring)
    inner = []
    for x, y in ring:
        d = hypot(x-cx, y-cy)
        inner.append((x-(x-cx)*thick/d, y-(y-cy)*thick/d))
    for (a, b), (c, d) in zip(edges(ring), edges(inner)):
        m.quad((*a, top), (*b, top), (*d, top), (*c, top), TRIM)
        m.quad((*d, z), (*c, z), (*c, top), (*d, top), paint)
    return inner


def roof(m):
    # Median roof levels in ten nested bands of the survey.
    prof = [(1, 22.4), (.9, 22.75), (.78, 23.2), (.62, 24.0), (.42, 24.8), (.2, 25.35), (.07, 25.5)]
    cx, cy, a, b, n = DRUM
    rows = [([(cx+(x-cx)*k, cy+(y-cy)*k) for x, y in oval(*DRUM)], z) for k, z in prof]
    skin = standing_seam("eef0ef")
    drum = rows[0][0]
    m.sides(drum, 15.3, drum, 22.4, metal("c9ced0"))
    for (r1, z1), (r2, z2) in zip(rows, rows[1:]):
        m.sides(r1, z1, r2, z2, skin)
    m.cap(rows[-1][0], rows[-1][1], skin)
    # Eighteen hooded vents in a long loop, as counted on the orthophoto.
    # The highest scattered lidar returns fall in the same zone.
    loop = oval(-4, -1, 34, 12.5, 2.6, 360)
    steps = [hypot(b[0]-a[0], b[1]-a[1]) for a, b in edges(loop)]
    for i in range(18):
        want, j = sum(steps)*(i+.5)/18, 0
        while want > steps[j]:
            want -= steps[j]
            j += 1
        x, y = loop[j]
        m.box(x, y, 24.4, 1.5, 1.5, 2.6, "a9afb0", bottom=False)
    if m.detail:
        m.edge(drum, 22.45, .22, TRIM, 4)
        for (a, b), i in zip(edges(drum), range(N)):
            m.wall(a, b).panel(.12, 15.4, .16, 6.9, "aab1b3", .04)


def equipment(m, inner):
    """Packaged units on the lower roof, simplified and evenly thinned."""
    for i, w, d, h in ((9, 6, 3, 2.1), (13, 4, 3, 1.8), (24, 5, 3, 2), (28, 4, 4, 2.2),
                       (31, 7, 3, 1.9), (41, 5, 3, 2.1), (44, 4, 3, 1.7), (47, 7, 3.4, 2.1),
                       (54, 5, 3, 2), (60, 6, 3, 1.8)):
        (x, y), (u, v) = inner[i], inner[(i+1) % N]
        a = atan2(v-y, u-x)
        k = .935
        m.box(x*k, -2+(y+2)*k, 15.35, w, d, h, "b4babb", a, top="cfd3d2", bottom=False)
        if m.detail:
            m.column(x*k, -2+(y+2)*k, 15.35+h, 1, .35, "8b9395", 10)


def shell(m):
    # Precast outer wall. It extends below grade to meet the falling ground.
    m.sides(RING, -12, RING, 16.4, PRECAST)
    inner = parapet(m, RING, 15.3, 16.4, PANEL)
    m.cap(inner, 15.3, RING_ROOF, holes=[oval(*DRUM)[::-1]])
    equipment(m, inner)
    for i, w in enumerate(m.walls(RING)):
        mid = (i+.5)*360/N
        north_west = 144 < mid < 220
        front = mid < 27 or mid > 333
        entry = 72 < mid < 108 or 252 < mid < 288
        if front or entry:
            continue
        L = w.length
        if north_west:
            # Service side. Plain walls above the truck deck.
            if i % 3 == 0:
                w.panel(L/2, -3.8, L*.55, 3.3, "7c8583", .06)
        else:
            w.panel(L/2, 1.85, L, 4.3, TEAL, .06)
            if m.detail:
                w.panel(L/2, 6.15, L, .35, TRIM, .12)
            if i % 6 in (1, 2):
                w.panel(L/2, 7.6, L, 4.6, DARK_TEAL if i % 4 else TEAL, .06)
        if m.detail:
            for z in (9.9, 13.2) if i % 6 not in (1, 2) or north_west else (13.2,):
                w.panel(L/2, z, L, .13, "b7ad9b", .05)
            w.panel(.07, 6.5 if not north_west else -3.8, .13, 9.8 if not north_west else 20, "b7ad9b", .08)
            if not north_west:
                for k in range(1, 4):
                    w.panel(L*k/4, 1.85, .12, 4.3, FRAME, .1)
                w.panel(L/2, 4, L, .12, FRAME, .11)
                if i % 6 in (1, 2):
                    for k in (0, 1, 2):
                        w.panel(L*(k+.5)/3, 7.6, .11, 4.6, FRAME, .1)
                    for z in (9.1, 10.6):
                        w.panel(L/2, z, L, .11, FRAME, .11)
    # Blank vertical banners flanking the lobby. Lettering is omitted.
    for i in (9, 63):
        w = m.walls(RING)[i]
        w.box(w.length/2, 6.9, 3.4, .35, 8.6, RED, .25)


def lobby(m):
    """Curved glass southeast lobby below a precast crown."""
    arc = bow(96.8, 36)
    plan = arc+[(70, 36), (70, -36)]
    m.sides(plan, -4, plan, 17.1, PRECAST)
    inner = [(x-.75, y*.98) for x, y in arc]
    for (a, b), (c, d) in zip(zip(arc, arc[1:]), zip(inner, inner[1:])):
        m.quad((*a, 17.1), (*b, 17.1), (*d, 17.1), (*c, 17.1), TRIM)
        m.quad((*d, 16.1), (*c, 16.1), (*c, 17.1), (*d, 17.1), PANEL)
    for s in (-1, 1):
        ex, ey = (arc[-1] if s > 0 else arc[0])
        m.box((ex+73)/2, s*35.6, 16.1, ex-73, .7, 1, PRECAST, top=TRIM, bottom=False)
    m.cap(plan, 16.1, RING_ROOF)
    for i, (a, b) in enumerate(zip(arc, arc[1:])):
        w = m.wall(a, b)
        L = w.length
        w.panel(L/2, -1.2, L, 6.1, DARK_TEAL, .06)
        w.panel(L/2, 6.3, L, 6.9, TEAL, .06)
        w.panel(L/2, 13.1, L, .28, TRIM, .13)
        # The same occupied bays are lit at both levels of detail.
        if i in (3, 4, 8, 9, 13, 14):
            w.panel(L/2, -.6, 2.6, 2.9, warm("8a8f82"), .1)
        if m.detail:
            for k in range(3):
                w.panel(L*k/3+.06, 6.3, .12, 6.9, FRAME, .11)
                w.panel(L*k/3+.06, -1.2, .12, 6.1, FRAME, .11)
            for z in (8, 9.75, 11.45, 2.55):
                w.panel(L/2, z, L, .12, FRAME, .12)
            w.panel(.07, 13.4, .12, 3.6, "b7ad9b", .06)
            w.panel(L/2, 15.1, L, .12, "b7ad9b", .06)
    # Side returns show the same glazed ribbon for a short distance.
    for s in (-1, 1):
        x = arc[0][0]
        w = m.wall((x-10, -36), (x, -36)) if s < 0 else m.wall((x, 36), (x-10, 36))
        w.panel(5, 1.85, 9.6, 4.3, TEAL, .06)
        if m.detail:
            for k in range(6):
                w.panel(.2+k*1.92, 1.85, .12, 4.3, FRAME, .1)

    # Raised crown behind the lobby, continuous with the main roof edge.
    crown = bow(85, 30.5, 14)
    solid = crown+[(68, 30.5), (68, -30.5)]
    for a, b in zip([solid[-1]]+crown, crown+[solid[-2]]):
        m.quad((*a, 16.1), (*b, 16.1), (*b, 23.1), (*a, 23.1), PRECAST)
    m.cap(solid, 22.3, RING_ROOF)
    back = [(x-.7, y*.985) for x, y in crown]
    for (a, b), (c, d) in zip(zip(crown, crown[1:]), zip(back, back[1:])):
        m.quad((*a, 23.1), (*b, 23.1), (*d, 23.1), (*c, 23.1), TRIM)
        m.quad((*d, 22.3), (*c, 22.3), (*c, 23.1), (*d, 23.1), PANEL)
        if m.detail:
            m.wall(a, b).panel(.07, 16.2, .12, 6.8, "b7ad9b", .06)
    for s in (-1, 1):
        x0, x1 = 71, crown[0][0]
        m.box((x0+x1)/2-.1, 30.1*s, 22.3, x1-x0-.3, .74, .8, PRECAST, top=TRIM, bottom=False)
    w = m.wall(crown[4], crown[7])
    w.box(w.length/2, 18, 11, .5, 3.4, RED, .55)
    for y in (-26, -24.5, -23, 23, 24.5, 26):
        x = 85-.0095*y*y
        m.box(x+.35, y, 19.2, .35, .5, 2.4, TRIM, bottom=False)

    # Canopy carried on tapered trusses, with masts, rods and plain flags.
    lip = bow(104.6, 37)
    root = bow(96.7, 37)
    for (a, b), (c, d) in zip(zip(lip, lip[1:]), zip(root, root[1:])):
        m.quad((*c, 6.2), (*a, 6.2), (*b, 6.2), (*d, 6.2), TRIM)
        m.quad((*d, 5.1), (*b, 5.1), (*a, 5.1), (*c, 5.1), "aeb4b2")
        m.quad((*a, 5.1), (*b, 5.1), (*b, 6.2), (*a, 6.2), STEEL)
    for p, q, s in ((root[0], lip[0], 1), (lip[-1], root[-1], 1)):
        m.quad((*p, 5.1), (*q, 5.1), (*q, 6.2), (*p, 6.2), STEEL)
    for i in range(11):
        y = -33+6.6*i
        wall_x, tip = 96.8-.0095*y*y, 104.6-.0095*y*y+2.1
        m.box(tip-1.6, y, 4.2, 3.4, .55, .95, STEEL)
        m.column(wall_x+.55, y, 12.2, .13, 10, STEEL, 6)
        top = (wall_x+.65, y, 22)
        z1, z2 = 20.2, 21.9
        m.quad((top[0], y+.1, z1), (top[0]+.5, y+2.8, z1-.25), (top[0]+.5, y+2.8, z2-.3), (top[0], y+.1, z2), RED)
        m.quad((top[0], y+.1, z2), (top[0]+.5, y+2.8, z2-.3), (top[0]+.5, y+2.8, z1-.25), (top[0], y+.1, z1), RED)
        m.wire((wall_x+.6, y, 17.2), (tip, y, 5.1), .07, "e4e8e8")
        if m.detail:
            for dy in (-6.6, 6.6):
                if abs(y+dy) < 34:
                    u = y+dy
                    m.wire((wall_x+.6, y, 13.4), (104.6-.0095*u*u, u, 6.3), .05, "e4e8e8")
            m.beam((wall_x, y, 3.2), (tip-1.6, y, 4.3), .16, STEEL, 4)


def side_entry(m, s, face, tower):
    """Paired square pavilions with a recessed glass bay, one on each flank."""
    mid = (face+56)/2*s
    m.box(0, mid, -4, 30, face-56, 19.3, PRECAST, top=RING_ROOF, bottom=False)
    a, b = ((-14, face*s), (14, face*s))
    w = m.wall(a, b) if s < 0 else m.wall(b, a)
    w.panel(14, 1.85, 26.5, 10.9, TEAL, .06)
    w.panel(14, 12.75, 28, .3, TRIM, .12)
    for x in (6, 22):
        w.panel(x, 2, 3.4, 2.7, warm("8a8f82"), .1)
    if m.detail:
        for k in range(14):
            w.panel(.75+k*26.5/13, 1.85, .13, 10.9, FRAME, .11)
        for z in (4.9, 7.6, 10.2):
            w.panel(14, z, 26.5, .13, FRAME, .12)
    depth = tower-60
    for x in (-18.5, 18.5):
        m.box(x, (tower+60)/2*s, -4, 9.6, depth, 21.1, PRECAST, top=TRIM, bottom=False)
        t0, t1 = (x-4.8, tower*s), (x+4.8, tower*s)
        t = m.wall(t0, t1) if s < 0 else m.wall(t1, t0)
        t.panel(4.8, 1.85, 6.2, 4.3, TEAL, .06)
        if m.detail:
            for k in range(1, 4):
                t.panel(1.7+k*1.55, 1.85, .12, 4.3, FRAME, .1)
            for z in (6.5, 9.9, 13.2):
                t.panel(4.8, z, 9.6, .13, "b7ad9b", .05)
            t.panel(4.8, 6.6, .13, 10.4, "b7ad9b", .06)
    # Low flat canopy over the doors.
    m.box(0, (tower+1.6)*s, 5.1, 27, 7, .9, TRIM, bottom=True)
    for x in (-11.5, 0, 11.5):
        m.column(x, (tower+4)*s, -3, .28, 8.1, STEEL, 8, cap=False)
    m.light(0, (tower+5.5)*s, 3.6, 8, "ffd0a0")


def podium(m):
    """Raised concourse either side of the lobby, and the truck deck behind."""
    outer = oval(2.4, -2.2, 94.6, 77.8, 2.38)
    paving = pavement(DECK)
    for lo, hi in ((5, 25), (47, 67)):
        for i in range(lo, hi):
            a, b = outer[i % N], outer[(i+1) % N]
            c, d = RING[i % N], RING[(i+1) % N]
            m.quad((*c, 1.8), (*a, 1.8), (*b, 1.8), (*d, 1.8), paving)
            m.quad((*a, -6), (*b, -6), (*b, 1.8), (*a, 1.8), PANEL)
            if m.detail and i % 3:
                w = m.wall(a, b)
                w.box(w.length/2, 1.8, w.length, .25, .95, TRIM, -.2)
            if i % 3 == 0:
                # Broad stair leaves and paired gate piers face the parking.
                w = m.wall(a, b)
                L = w.length
                for k in range(5 if m.detail else 1):
                    n = 5 if m.detail else 1
                    w.box(L/2, -3, L*.72, 1.9*(n-k)/n+.2, 3+1.8*(k+.5)/n, "c9c3b7", 1.9*(n-k)/n/2)
                for u in (.05, .95):
                    w.box(L*u, 1.8, 1.1, 1.1, 3, PRECAST, -.8, top=TRIM)
        for i in (lo, hi):
            a, c = outer[i % N], RING[i % N]
            q = ((*c, -6), (*a, -6), (*a, 1.8), (*c, 1.8))
            m.quad(*(q if i == lo else q[::-1]), PANEL)
    # Truck deck, open edge toward the lower service yard.
    first, last = 29, 43
    edge = oval(0, 0, 106.3, 96, 2, N)
    for i in range(first, last):
        a, b, c, d = edge[i], edge[i+1], RING[i], RING[i+1]
        m.quad((*c, -3.9), (*a, -3.9), (*b, -3.9), (*d, -3.9), paving)
        w = m.wall(a, b)
        L = w.length
        m.quad((*a, -12), (*b, -12), (*b, -3), (*a, -3), PRECAST)
        m.quad((*b, -3.9), (*a, -3.9), (*a, -3), (*b, -3), PANEL)
        if 31 <= i < 41:
            w.panel(L/2, -11, L*.62, 4.9, "59615f", .06)
        if m.detail:
            w.box(L/2, -3, L, .4, .16, TRIM, -.1)
    for i in (first, last):
        a, c = edge[i], RING[i]
        q = ((*c, -12), (*a, -12), (*a, -3.9), (*c, -3.9))
        m.quad(*(q if i == first else q[::-1]), PRECAST)


def build(m):
    shell(m)
    roof(m)
    lobby(m)
    side_entry(m, 1, 70.5, 73.3)
    side_entry(m, -1, 74.3, 77.4)
    podium(m)
    for y in (-24, 0, 24):
        m.light(106-.0095*y*y, y, 3.4, 10, "ffd0a0")
