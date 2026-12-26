"""Paramount Miami Worldcenter, 851 NE 1st Avenue, Miami.

Local x runs across the block toward the bay, y along the avenue. The origin
is the middle of the oval shaft. Two winged stacks of flats wrap the shaft.
"""
from math import atan2, cos, degrees, hypot, sin, tau
from art import circle, edges, glass, leaf, lit, metal, rectangle, warm, washed, water

DECK, FLOOR, BLADE = 27.4, 3.305, 35.75
WEST = [(-20.9, 33), (-14.9, 24.8), (-17.9, 20), (-20.1, 12), (-20.7, 5.2),
        (-20.7, -5.6), (-20.1, -12.4), (-17.9, -20.4), (-14.9, -25.2), (-21.3, -33)]
PLACE = dict(name="Paramount Miami Worldcenter", at=[-80.19183723, 25.78243099], angle=1.85,
             group="attraction", view=[2, 24, 92, 17.25, 60, -158], detail=62,
             replace=[[(-21.9, -46.2), (22.6, -46.2), (22.6, 142.4), (-20.8, 142.4), *WEST]])

SLAB = "e9edf0"
STUCCO = "e8e7e2"
SOFFIT = "b9c4cc"
GLAZE = glass("5588a8")
MULLION = metal("86abc2")
SHAFT = glass("244f82")
FIN = washed("7fa9d6")
RIM = washed("cfe2f2")
RECESS = glass("3a5a70")
RAIL = glass("9dbccb")
LOUVER = metal("676c73")
SCREEN = "3b4048"
PAVING = "d2cec3"
ROOF = "c6cccd"
POOL = water("38b5c4")
HEDGE = leaf("5d8050")

# Outer slab edge of the north wing, counterclockwise from the bay-side slot.
WING = [(20.75, 5.2), (20.2, 10), (18.7, 15), (16.7, 20), (12.7, 28), (7.9, 36), (3.2, 42),
        (-.3, 45.5), (-6.7, 40.2), (-9, 42.8), (-21.3, 32.3), (-14.9, 24.8), (-17.9, 20),
        (-19.5, 15), (-20.35, 10), (-20.7, 5.2)]
BAY, GLASS_BAY, POINT, NOTCH, CORNER = (0, 1), (2,), (7,), (9,), (10,)
AVENUE_GLASS, AVENUE = (11, 12), (13, 14)
FLUSH = (2, 3, 4, 5, 6, 11, 12)

# Screen height by bearing around the oval, from the laser survey.
CROWN = [(0, 194.4), (10, 195.8), (20, 197.7), (30, 200), (40, 202.6), (50, 205.2), (60, 208.2),
         (70, 210.3), (80, 211.8), (88, 212), (109, 212), (120, 209.4), (130, 205.2), (140, 202.6),
         (150, 200.3), (160, 197), (170, 195.4), (182, 194.3), (360, 194.3)]


def rim(a):
    a = degrees(a) % 360
    for (p, h), (q, k) in zip(CROWN, CROWN[1:]):
        if a <= q:
            return h+(k-h)*(a-p)/(q-p)


def oval(a, out=0):
    return (18.75+out)*cos(a), (32.45+out)*sin(a)


def slice_oval(low, high, out):
    """The part of the oval between two crosswise lines."""
    ring = []
    pts = [oval(tau*i/40, out) for i in range(40)]
    for p, q in edges(pts):
        if low <= p[1] <= high:
            ring.append(p)
        for y in sorted((low, high), reverse=p[1] > q[1]):
            if min(p[1], q[1]) < y < max(p[1], q[1]):
                t = (y-p[1])/(q[1]-p[1])
                ring.append((p[0]+(q[0]-p[0])*t, y))
    return ring


def inset(ring, d):
    """Parallel walls inside a counterclockwise outline."""
    out = []
    for i, p in enumerate(ring):
        a, b = ring[i-1], ring[(i+1) % len(ring)]
        ux, uy = p[0]-a[0], p[1]-a[1]
        vx, vy = b[0]-p[0], b[1]-p[1]
        m, n = hypot(ux, uy), hypot(vx, vy)
        ux, uy, vx, vy = ux/m, uy/m, vx/n, vy/n
        k = d/(1+ux*vx+uy*vy)
        out.append((p[0]-(uy+vy)*k, p[1]+(ux+vx)*k))
    return out


def plate(m, a, b, c, d, z, h=.32, rail=False):
    """One slab. a to b is its free edge, d to c meets the glass."""
    m.quad((*a, z+h), (*b, z+h), (*c, z+h), (*d, z+h), SLAB)
    m.quad((*a, z), (*b, z), (*b, z+h), (*a, z+h), SLAB)
    if m.detail:
        m.quad((*d, z), (*c, z), (*b, z), (*a, z), SOFFIT)
        if rail:
            m.quad((*a, z+h), (*b, z+h), (*b, z+h+1), (*a, z+h+1), RAIL)


def wing(m, side, roof):
    outer = WING if side > 0 else [(x, -y-.45) for x, y in WING[::-1]]
    inner = inset(outer, 1.7)
    n = len(outer)

    def strip(i, z, **kw):
        j = i if side > 0 else n-2-i
        plate(m, outer[j], outer[j+1], inner[j+1], inner[j], z, **kw)

    m.prism(inner, 0, roof-.5, GLAZE, cap=False)
    # Open terraces read darker than the flush curtain wall.
    for i in (*BAY, *POINT, *NOTCH, *CORNER, *AVENUE):
        j = i if side > 0 else n-2-i
        wall = m.wall(inner[j], inner[j+1])
        low = 12 if i in AVENUE else DECK
        wall.panel(wall.length/2, low, wall.length, roof-.6-low, RECESS, .05)
        for f in range(int((roof-31)/FLOOR)):
            if (f*7+i*13+f*i*3+(5 if side > 0 else 0)) % 17 < 3:
                s = wall.length*(.3+.4*((f*5+i) % 3)/2)
                wall.panel(s, 29.8+f*FLOOR, 1.9, 2.2, warm("7b8990"), .12)
    # Flush glass. A few rooms are lit, the same ones at both scales.
    for i in FLUSH:
        j = i if side > 0 else n-2-i
        wall = m.wall(inner[j], inner[j+1])
        low = 0 if i in AVENUE_GLASS else DECK
        rooms = max(1, round(wall.length/3.1))
        w = wall.length/rooms
        for f in range(-7 if i in AVENUE_GLASS else 0, int((roof-33)/FLOOR)):
            z = BLADE-2*FLOOR+f*FLOOR
            if m.detail:
                wall.panel(wall.length/2, z-.3, wall.length, .3, MULLION, .05)
            for k in range(rooms):
                if (f*f*7+k*19+i*29+f*k*5+(11 if side > 0 else 0)) % 37 < 5:
                    wall.panel(w*(k+.5), z+.35, w-.5, 2.3, warm("8b9aa2"), .08)
        if m.detail:
            for k in range(1, 2*rooms):
                wall.panel(w*k/2, low, .12, roof-.6-low, MULLION, .1)
    m.prism(outer, roof-.55, roof, SLAB, ROOF)
    if m.detail:
        walls = m.walls(inset(outer, 1.35))
        for wall in walls:
            wall.panel(wall.length/2, roof, wall.length, 1.05, RAIL, 0)

    def curved(first, z):
        """Two shallow turns up close, one straight run at a distance."""
        if m.detail:
            strip(first, z, rail=True)
            strip(first+1, z, rail=True)
        else:
            a = first if side > 0 else n-3-first
            plate(m, outer[a], outer[a+2], inner[a+2], inner[a], z)

    level = 0
    z = BLADE-6*FLOOR
    while z < roof-2:
        if z > DECK:
            curved(BAY[0], z-.32)
            for i in (*POINT, *NOTCH, *CORNER):
                strip(i, z-.32, rail=True)
            # The ends of the terraces face the recessed shaft.
            if m.detail:
                for j, k in ((0, 0), (n-1, n-1)):
                    x = 18.3 if outer[j][0] > 0 else -18.3
                    y = outer[j][1]
                    a, b = ((x, y), outer[j]) if (x > 0) == (side > 0) else (outer[j], (x, y))
                    m.quad((*a, z-.32), (*b, z-.32), (*b, z+1), (*a, z+1), SLAB)
        curved(AVENUE[0], z-.32)
        if level % 4 == 2 and z > DECK:
            for i in (*GLASS_BAY, *AVENUE_GLASS):
                strip(i, z-.32, h=.42)
            # Long blades taper into the flush glass.
            j = 3 if side > 0 else n-2-3
            a, b, c, d = outer[j], outer[j+1], inner[j+1], inner[j]
            if side > 0:
                b = tuple(p+(q-p)*.12 for p, q in zip(c, b))
            else:
                a = tuple(p+(q-p)*.12 for p, q in zip(d, a))
            plate(m, a, b, c, d, z-.32, .42)
        z += FLOOR
        level += 1


def shaft(m):
    n = 48 if m.detail else 28
    # Keep the slot at the north end square in plan at both scales.
    turns = [tau*i/n for i in range(n)]+[tau*88/360, tau*89/360, tau*108/360, tau*109/360]
    turns = sorted(a for a in set(turns) if not 89.5 < degrees(a) < 107.5 and
                   not (abs(degrees(a)-88) < 3 and round(degrees(a), 3) not in (88, 89)) and
                   not (abs(degrees(a)-108.5) < 3 and round(degrees(a), 3) not in (108, 109)))
    for a, b in zip(turns, turns[1:]+[tau]):
        slot = 88.5 < degrees(a) < 107.5
        ha, hb = (196.1, 196.1) if slot else (rim(a), rim(b))
        p, q = oval(a), oval(b)
        i, j = oval(a, -.45), oval(b, -.45)
        low = 5 if p[0] < 0 else 12
        m.quad((*p, low), (*q, low), (*q, hb), (*p, ha), SHAFT)
        m.quad((*p, ha), (*q, hb), (*j, hb), (*i, ha), RIM)
        m.quad((*j, 185.9), (*i, 185.9), (*i, ha), (*j, hb), glass("5b87aa"))
    # Raised glass fins, with the building's soft evening lines.
    count = 96 if m.detail else 36
    for k in range(count):
        a = tau*(k+.5)/count
        x, y = oval(a, .16)
        if 87 < degrees(a) < 110:
            continue
        low = (7.5 if x < 0 else DECK) if abs(y) < 5.6 else 162 if y < 0 else 175.5
        dx, dy = -sin(a)*18.75, cos(a)*32.45
        s = (.14 if m.detail else .2)/hypot(dx, dy)
        top = rim(a)-.1
        m.quad((x-dx*s, y-dy*s, low), (x+dx*s, y+dy*s, low), (x+dx*s, y+dy*s, top),
               (x-dx*s, y-dy*s, top), FIN)
    # Terraces at each end of the uppermost flats.
    for bearing, low, count in ((270, 162, 7), (98.5, 175.5, 6)):
        for f in range(1, count):
            z = low+f*FLOOR
            half = 26 if bearing == 270 else 9
            steps = 4 if m.detail else 2
            for i in range(steps):
                a = tau*(bearing-half+2*half*i/steps)/360
                b = tau*(bearing-half+2*half*(i+1)/steps)/360
                plate(m, oval(a, 1.15), oval(b, 1.15), oval(b, .05), oval(a, .05), z, rail=True)


def rooftop(m):
    m.cap(slice_oval(-40, -22.4, -.45), 186, PAVING)
    m.prism(slice_oval(-22.4, 40, -.5), 186, 191.2, SOFFIT, PAVING)
    m.prism(slice_oval(15.6, 29.8, -.5), 191.2, 199.7, STUCCO, ROOF)
    m.prism(slice_oval(22, 29.8, -.5), 199.7, 203.7, STUCCO, ROOF)
    # Lounge and plant floors step up toward the high end of the crown.
    half = [(24.5, 5.8), (20, 6.7), (12.5, 8.1), (4, 9), (-4, 9.1), (-12, 8.2), (-17, 6.7), (-21, 4.6), (-24, 1.9)]

    def lounge(low):
        side = [p for p in half if p[0] > low]
        return [(-u, v) for v, u in side]+[(u, v) for v, u in side[::-1]]

    m.prism(lounge(-30), 191.2, 199.8, glass("b9cdd6"), PAVING)
    m.prism([(x*.93, y) for x, y in lounge(-5)], 199.8, 203.7, STUCCO, ROOF)
    m.prism([(x*.9, y) for x, y in lounge(12)], 203.7, 207.2, STUCCO, ROOF)
    m.box(0, 21.7, 207.2, 6.6, 5.4, 3.5, STUCCO, top=ROOF)
    n = 20 if m.detail else 10
    pool = [(3.6*cos(tau*i/n), -17+5.4*sin(tau*i/n)) for i in range(n)]
    m.cap(pool, 199.93, POOL)
    m.cap([(9.7, -8.6), (12.6, -9.2), (13.4, -3), (13.4, 3), (12.8, 7.8), (9.7, 8.4)], 191.33, POOL)
    if m.detail:
        ring = [(x*1.07, y*.93) for x, y in lounge(-30)]
        for wall in m.walls(lounge(-30))[1:]:
            wall.panel(wall.length/2, 199.8, wall.length, 1.1, RAIL, .02)
        for y in (-8, 0, 8):
            m.column(-13, y, 191.2, 1.9, .7, STUCCO, 10, cap=HEDGE)
        for x, y in ((-3.6, 9), (3.4, 9), (-3.6, 3), (3.4, 3)):
            m.box(x, y, 203.7, 3.4, 2.8, 1.1, metal("a4adb1"))
    for a in (88, 109):
        x, y = oval(tau*a/360, -.25)
        m.box(x, y, 211.9, .5, .5, .35, lit("ff6652"))


def frontage(m, a, b, seed):
    """White wall with louvred openings over a tall colonnade."""
    wall = m.wall(a, b)
    n = max(1, round(wall.length/6.1))
    w = wall.length/n
    for i in range(n):
        s = (i+.5)*w
        shop = warm("8a8478") if (i*5+seed) % 7 in (1, 4) else glass("3f4c55")
        wall.panel(s, .3, w-1.5, 4.5, shop, .08)
        if m.detail:
            wall.panel(s, 5.1, w-1.5, 1.4, LOUVER, .08)
            wall.box(i*w, 0, 1.15, .7, 7.2, STUCCO, .25)
        for f in range(4):
            z = 9+f*4.4+(.8 if (i+f) % 2 else 0)
            blue = (i*3+f*5+seed) % 11 == 3
            tint = warm("77868d") if blue and (i+f) % 2 else glass("6796b4") if blue else LOUVER
            if m.detail:
                wide = w*(.52 if (i+f+seed) % 3 else .4)
                wall.panel(s-w*.2, z, wide, 3.1, tint, .1)
                wall.panel(s+w*.28, z+.3, w*.25, 2.6, LOUVER, .1)
            else:
                wall.panel(s, z, w*.75, 3, tint, .1)
    wall.box(wall.length/2, 7.2, wall.length, .5, .5, SLAB, .2)


def folded_screen(m, wall, start, stop):
    """Garage screen made of plain facets, light and dark in turn."""
    n = round((stop-start)/(4.2 if m.detail else 16))
    w = (stop-start)/n
    rows = 3 if m.detail else 1
    h = 13.4/rows
    for i in range(n):
        for f in range(rows):
            l, r, z = start+i*w+.12, start+(i+1)*w-.12, 12.7+f*h
            p, q, t, u = (wall.pt(l, z, .12), wall.pt(r, z, .12), wall.pt(r, z+h-.2, .12), wall.pt(l, z+h-.2, .12))
            one, two = ("555b64", SCREEN) if (i+f) % 2 else (SCREEN, "6c727b")
            if m.detail:
                if (i+f) % 2:
                    m.tri(p, q, t, one); m.tri(p, t, u, two)
                else:
                    m.tri(p, q, u, one); m.tri(q, t, u, two)
            else:
                m.quad(p, q, t, u, "4b5058")


def podium(m):
    ring = [(-21.9, -46.2), (20.1, -46.2), (19.7, 142.4), (-20.8, 142.4), (-20.9, 33), (-9, 33),
            (-9, -33), (-21.3, -33)]
    m.prism(ring, 0, DECK, STUCCO, PAVING)
    for wall in m.walls(ring):
        if wall.length > 25 and not (wall.a[0] == -9):
            wall.panel(wall.length/2, DECK, wall.length, 1.05, STUCCO, 0)
            wall.model.quad(wall.pt(wall.length, DECK, 0), wall.pt(0, DECK, 0), wall.pt(0, DECK+1.05, 0),
                            wall.pt(wall.length, DECK+1.05, 0), STUCCO)
    frontage(m, ring[0], ring[1], 2)
    frontage(m, ring[2], ring[3], 5)
    frontage(m, ring[3], ring[4], 1)
    frontage(m, ring[7], ring[0], 4)
    # Shops project along the pedestrian side, below the garage screen.
    shops = [(20, -45.6), (22.55, -45.6), (22.2, 141.8), (19.6, 141.8)]
    m.prism(shops, 0, 12.05, STUCCO, PAVING)
    wall = m.wall(shops[1], shops[2])
    n = 24
    for i in range(n):
        s = wall.length*(i+.5)/n
        shop = warm("8e867a") if (i*7) % 10 in (1, 5, 8) else glass("404e57")
        wall.panel(s, .3, wall.length/n-1.7, 5.2, shop, .06)
        if m.detail:
            wall.panel(s, 7, wall.length/n-2.4, 3.6, LOUVER, .06)
    wall = m.wall(ring[1], ring[2])
    folded_screen(m, wall, 1, 40.8)
    folded_screen(m, wall, 51.2, wall.length-1)
    # Glazed lobby below the avenue-side slot.
    for side in (-1, 1):
        wall = m.wall((-18.8, 11*max(side, 0)), (-18.8, 11*min(side, 0)))
        wall.panel(5.5, .2, 10, 6.6, warm("8c867c") if side > 0 else glass("47606e"), .3)
        if m.detail:
            for s in (.5, 3.8, 7.2, 10.5):
                wall.panel(s, .2, .22, 6.8, SLAB, .36)
    m.box(-18.8, 0, 7, 3.2, 23, .5, SLAB)
    # Deck bridge to the pool terrace across the pedestrian street.
    m.box(26.7, -.2, 25.8, 13.6, 9.4, 1.6, STUCCO, top=PAVING)
    if m.detail:
        for y in (-4.9, 4.5):
            a, b = (20, y), (33.5, y)
            for p, q in ((a, b), (b, a)):
                m.quad((*p, DECK), (*q, DECK), (*q, DECK+1.1), (*p, DECK+1.1), RAIL)


def terrace(m):
    for x in (-9.3, 8.5):
        for y in (59, 76.3):
            m.box(x, y, DECK, 11, 13, 8.35, STUCCO, top=ROOF, bottom=False)
            if m.detail:
                for wall in m.walls(rectangle(x, y, 11, 13)):
                    s = wall.length/2
                    wall.panel(s, DECK+.4, 7.4, 2.9, warm("8c908c") if (int(x)+int(y)) % 3 == 0 else RECESS)
                    wall.panel(s, DECK+4.5, 7.4, 2.7, RECESS)
                    wall.panel(s, DECK+3.7, wall.length, .3, SOFFIT, .06)
                m.box(x+1.5, y-2, DECK+8.35, 2.6, 2.2, .7, metal("a4adb1"))
    m.box(-.4, 73.5, DECK, 6.3, 19, 3.9, SOFFIT, top=ROOF, bottom=False)
    # Two plain tennis courts in a clipped green surround.
    lawn = [(-14.5, 86.5), (13.5, 86.5), (17, 90), (17, 117), (13.5, 120.5), (-14.5, 120.5), (-18, 117), (-18, 90)]
    m.cap(lawn, DECK+.06, "496b50")
    for x in (-9.3, 8.3):
        m.cap(rectangle(x, 103.5, 10.97, 23.77), DECK+.12, "345f9d")
        if m.detail:
            for u, v, w, d in ((-5.4, 0, .1, 23.7), (5.4, 0, .1, 23.7), (-4.1, 0, .1, 23.7), (4.1, 0, .1, 23.7),
                               (0, -11.8, 10.9, .1), (0, 11.8, 10.9, .1), (0, -6.4, 8.2, .1), (0, 6.4, 8.2, .1),
                               (0, 0, .1, 12.8)):
                m.cap(rectangle(x+u, 103.5+v, w, d), DECK+.16, SLAB)
            for flip in (1, -1):
                m.wall((x-6*flip, 103.5), (x+6*flip, 103.5)).panel(6, DECK+.12, 12, 1, "33383c", 0)
    # Screened plant at the north end.
    yard = rectangle(-.3, 131.6, 33.4, 14)
    for wall in m.walls(yard):
        wall.panel(wall.length/2, DECK, wall.length, 5.5, STUCCO, .1)
        for a, b in ((wall.length, 0),):
            m.quad(wall.pt(a, DECK, -.1), wall.pt(b, DECK, -.1), wall.pt(b, DECK+5.5, -.1),
                   wall.pt(a, DECK+5.5, -.1), SOFFIT)
    m.box(8.6, 131.6, DECK, 11.5, 9.5, 4.2, metal("8c979c"), bottom=False)
    m.box(-9.5, 132.5, DECK, 9, 5, 2.4, metal("9da7aa"), bottom=False)
    if m.detail:
        for x in (5.7, 11.5):
            for y in (129.2, 134):
                m.cap(circle(x, y, 1.75, 10), DECK+4.26, "3c454b")
    for x, y, w, d in ((9.5, 47.6, 16, 5), (-13, 47.6, 9, 4), (13.5, -42.5, 10, 4)):
        m.box(x, y, DECK, w, d, .75, HEDGE, bottom=False)
    for i, (x, y) in enumerate(((3.5, 47), (7.5, 48.8), (11, 46.4), (14.8, 48.4), (16.8, 43), (12.4, 42), (16.9, 37),
                                (-10.5, 48), (-14.6, 46.5), (-17, 41), (15.8, -41.8), (11.6, -43), (17.2, -37.5))):
        m.tree(x, y, DECK+.2, 7.2+i % 3*.7, "palm")


def build(m):
    podium(m)
    terrace(m)
    wing(m, 1, 175.5)
    wing(m, -1, 162)
    shaft(m)
    rooftop(m)
