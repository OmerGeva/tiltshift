"""County Hall, London. Ralph Knott's main block of 1911-33.

Local +Y faces the Thames and +X runs north along the embankment. The plan
follows one generalized Ordnance Survey outline. Heights, courts and roof
furniture are estimates, listed in source.json.
"""
from math import cos, sin, pi, radians, hypot
from art import (Wall, ashlar, brass, clay, curtain, edges, glass, lit_stone,
                 masonry, metal, pavers, rectangle, washed, window)

# Main corners, counterclockwise from the river end of Westminster Bridge Road.
SW, SE, NE, NW = (-113.96, 44.9), (-118.34, -34.13), (106.29, -62.75), (112.94, 44.9)
CX, CY, R = 0, 54.8, 28          # the crescent, facing the river
SPAN = radians(31)               # its ends, measured from the river line
OUTLINE = [SW, SE, NE, NW, (26.65, 45)] + [
    (CX+R*cos(a), CY+R*sin(a)) for a in (radians(-28-124*i/8) for i in range(9))] + [(-26.65, 45)]

# The terrace is drawn with the building, so the map's copy of it goes too.
TERRACE = [(CX+(R-.1)*cos(a), CY+(R-.1)*sin(a)) for a in (radians(-28-124*i/8) for i in range(9))]
TERRACE = TERRACE[::-1] + [(26.5, 45.8), (-26.5, 45.8)]

PLACE = dict(name="County Hall", at=[-0.11890986, 51.50198816], angle=82.55,
             group="attraction", view=[2, 14, 15, 16.95, 57, 122], detail=150,
             replace=[OUTLINE, TERRACE],
             lot=dict(ground=[(-115.3, 47.2), (-119.8, -35.4), (107.3, -64.3), (114.4, 47.2)],
                      surface="plaza"))

STONE, PALE, SHADE = ashlar("d8cfbd"), "e6decd", "a99f8f"
COURT, FLAT, PLANT = masonry("cbc5b8"), "8b8983", metal("b9bbb8")
TILE, COPPER, COPPER_LIT = clay("5c4137"), metal("83b7a1"), washed("83b7a1")
DARK, ROOM = glass("3b4650"), (window("ffd79a"), window("ffe3b5"), window("f6c583"))
RIVER = lit_stone("e2d8c4")

# Sill height, pane height and width for the five storeys of the outer walls.
FLOORS = [(1.5, 2.9, 1.7), (7.1, 3.5, 1.7), (12.9, 2.6, 1.5), (17.1, 2.4, 1.5), (21, 1.3, 1.4)]


def pane(floor, bay, salt):
    n = (floor*73856093 ^ bay*19349663 ^ salt*83492791) & 0xffff
    n = (n*40503 + 977) >> 3 & 1023
    return ROOM[n % 3] if n < 190 else DARK


def offset(path, d):
    """Mitred copy of an open path, moved to its left."""
    out = []
    for i, p in enumerate(path):
        sides = []
        for a, b in zip(path[max(i-1, 0):i+1], path[max(i, 1):i+2]) if 0 < i < len(path)-1 else [
                (path[0], path[1]) if i == 0 else (path[-2], path[-1])]:
            k = hypot(b[0]-a[0], b[1]-a[1])
            sides.append((-(b[1]-a[1])/k, (b[0]-a[0])/k))
        u, v = sides[0], sides[-1]
        k = d/(1+u[0]*v[0]+u[1]*v[1])
        out.append((p[0]+(u[0]+v[0])*k, p[1]+(u[1]+v[1])*k))
    return out


def sweep(m, path, profile):
    """Extrude (depth, height, paint) steps along the ranges."""
    for (d, z, _), (e, t, paint) in zip(profile, profile[1:]):
        low, high = offset(path, d), offset(path, e)
        for i in range(len(path)-1):
            m.quad((*low[i], z), (*low[i+1], z), (*high[i+1], t), (*high[i], t), paint)


def ring(r, a):
    return CX+r*cos(a), CY+r*sin(a)


def band(m, r, z, s, t, paint, inward=True, n=20, span=SPAN):
    """One curved strip of the crescent, seen from the river or the courts."""
    turn = [-pi+span+(pi-2*span)*i/n for i in range(n+1)]
    if inward:
        turn.reverse()
    for a, b in zip(turn, turn[1:]):
        m.quad((*ring(r, a), z), (*ring(r, b), z), (*ring(s, b), t), (*ring(s, a), t), paint)


def windows(m, wall, start, end, bays, salt, dormers=True):
    for i in range(bays):
        s = start+(end-start)*(i+.5)/bays
        for f, (z, h, w) in enumerate(FLOORS):
            wall.panel(s, z, w, h, pane(f, i, salt), -.64)
        if m.detail:
            wall.box(s, 10.75, 2.3, .4, .4, PALE, -.55)
        if not dormers:
            continue
        for f, (z, depth, h) in enumerate(((25.3, 1.3, 2.1), (29.7, 4.1, 1.9))):
            if f and i % 2 == 0:
                continue
            if m.detail:
                wall.box(s, z, 1.9, 1.7, h, COPPER, -depth-.85)
                wall.box(s, z+h, 2.2, 2, .22, COPPER, -depth-.9)
            else:
                # One leaning copper face keeps the dormer rows at a distance.
                m.quad(wall.pt(s-1, z, -depth), wall.pt(s+1, z, -depth),
                       wall.pt(s+1, z+h+.2, -depth-.9), wall.pt(s-1, z+h+.2, -depth-.9), COPPER)
            wall.panel(s, z+.3, 1.25, h-.5, pane(f+5, i, salt), -depth+.06)


def chimney(m, x, y, angle, base=29, top=43.5):
    if not m.detail:
        m.box(x, y, base, 3.8, 1.8, top+.5-base, STONE, angle, top=PALE, bottom=False)
        return
    m.box(x, y, base, 3.7, 1.7, top-base, STONE, angle, bottom=False)
    m.box(x, y, base, 4.6, 2.3, 36.8-base, STONE, angle, bottom=False)
    m.box(x, y, top, 4.2, 2.2, .5, PALE, angle)
    for t in (-1.1, 0, 1.1):
        m.box(x+t*cos(angle), y+t*sin(angle), top+.5, .6, .6, .5, clay("9a6a50"), angle, bottom=False)


def corner(m, before, at, after, salt):
    """A rusticated end pavilion with one great arch on each street."""
    def toward(p, d):
        k = hypot(p[0]-at[0], p[1]-at[1])
        return at[0]+(p[0]-at[0])*d/k, at[1]+(p[1]-at[1])*d/k
    a, b = toward(before, 13), toward(after, 13)
    m.prism([a, at, b, (a[0]+b[0]-at[0], a[1]+b[1]-at[1])], 0, 24, STONE)
    for j, wall in enumerate((Wall(m, a, at), Wall(m, at, b))):
        wall.arch(6.5, 6.3, 5.4, 13.6, SHADE, .05, 8 if m.detail else 5)
        for f, (z, h) in enumerate(((7, 4.2), (12.4, 4.6))):
            wall.panel(6.5, z, 2.6, h, pane(f, j, salt), .1)
        wall.panel(6.5, 1.4, 2.6, 3, pane(3, j, salt), .06)
        wall.panel(6.5, 21, 2.6, 1.4, pane(4, j, salt), .06)
        if m.detail:
            for z in (5.7, 8.4, 11.1, 13.8, 16.5, 19.4):
                for s in (1.9, 11.1):
                    wall.box(s, z, 3.6, .22, .5, PALE, .06)
            wall.box(6.5, 19.2, 1.3, .5, 1.5, PALE, .2)


def crescent(m):
    n = 20 if m.detail else 13
    for r, z, s, t, paint in [
            (28, 4, 28, 6, STONE), (28, 6, 31.6, 6, PALE), (31.6, 6, 31.6, 19.6, RIVER),
            (31.6, 19.6, 27.9, 19.6, SHADE), (27.9, 19.6, 27.9, 22.4, STONE),
            (27.9, 22.4, 27.1, 22.9, PALE), (27.1, 22.9, 27.1, 23.5, PALE),
            (27.1, 23.5, 28.7, 23.6, PALE), (28.7, 23.6, 28.7, 29, STONE),
            (28.7, 29, 30.5, 29, PALE), (30.5, 29, 30.5, 30.8, glass("55616a")),
            (30.5, 30.8, 37.5, 41, TILE)]:
        band(m, r, z, s, t, paint, n=n)
    band(m, 43, 0, 43, 30, COURT, False, n)
    band(m, 43, 30, 37.5, 41, TILE, False, n)

    def at(i, count):
        return -pi+SPAN+(pi-2*SPAN)*i/count
    for i in range(16):
        a = at(i+.5, 16)
        x, y = ring(29, a)
        m.column(x, y, 6, .82, 12.6 if m.detail else 13.6, RIVER, 10 if m.detail else 5, upper=.7, cap=False)
        if m.detail:
            m.box(x, y, 18.6, 2, 1.7, 1, PALE, a+pi/2, top=False)
            m.box(x, y, 6, 2, 2, .5, PALE, a+pi/2, bottom=False)
    for i in range(15):
        a, b = at(i+.62, 16), at(i+1.38, 16)
        wall = Wall(m, ring(31.55, b), ring(31.55, a))
        middle = i == 7
        for f, (z, h) in enumerate(((7, 4), (12.2, 2.7), (16, 2.6))):
            if middle and f == 0:
                wall.arch(wall.length/2, 6.05, 2.5, 5, window("ffd79a"), .08, 8)
            else:
                wall.panel(wall.length/2, z, 1.7, h, pane(f, i, 31), .08)
        wall = Wall(m, ring(28.7, b), ring(28.7, a))
        # Alternating round lights and blank tablets on the high parapet.
        if m.detail:
            c = wall.length/2
            for r, paint, out in ((1.05, PALE, .06), (.72, DARK, .1)):
                pts = [wall.pt(c+r*(1.3 if middle else 1)*cos(pi*k/5), 26.4+r*sin(pi*k/5), out) for k in range(10)]
                for k in range(1, 9):
                    m.tri(pts[0], pts[k], pts[k+1], paint)
            wall.panel(wall.length/2+1.85, 25.2, 1.1, 2.4, PALE, .07)
        else:
            wall.panel(wall.length/2, 25.7, 1.35, 1.4, DARK, .07)
    for i in range(14):
        x, y = ring(29.3, at(i+.5, 14))
        m.wire((x, y, 29), (x, y, 35.2), .07, "e9e7df")

    # Raised river terrace held between the two pavilions.
    turn = [-pi+SPAN+(pi-2*SPAN)*i/n for i in range(n+1)]
    deck = [ring(28, a) for a in turn]+[(25.8, 45.6), (-25.8, 45.6)]
    m.prism(deck, 0, 4, STONE, "b3aca1")
    front = Wall(m, (25.8, 45.6), (-25.8, 45.6))
    front.box(25.8, 4, 51.6, .5, .9, PALE, -.3)
    for i in range(9):
        front.panel(7+4.7*i, .9, 3.2, 2, pane(1, i, 77), .06)
    m.wire((0, 43.8, 4), (0, 43.8, 31), .13, "eceae2")
    if m.detail:
        # The low curved wall in front of the colonnade.
        for r, z, t, u in ((25, 4, 25, 5.1), (25, 5.1, 25.6, 5.1)):
            band(m, r, z, t, u, PALE, n=n, span=radians(48))
        band(m, 25.6, 4, 25.6, 5.1, PALE, False, n, radians(48))


def pavilion(m, side):
    """River pavilion at one end of the crescent, below a hipped roof."""
    def at(points):
        flip = [(side*x, y) for x, y in points]
        return flip if side > 0 else flip[::-1]
    m.prism(at([(23.9, 40.2), (24, 38), (30, 29), (42, 29), (42, 45.6), (26.65, 45.6)]), 0, 23, STONE, cap=False)
    m.prism(at([(23.4, 40.2), (23.5, 37.6), (30, 28.6), (42.5, 28.6), (42.5, 46.2), (26.3, 46.2)]), 23, 24.1, PALE,
            bottom=m.detail)
    m.prism(at([(24.5, 39.6), (24.6, 38), (30, 29), (41.6, 29), (41.6, 45), (27.2, 45)]), 24.1, 30.6, STONE)
    # The ridge of the crescent ends above the pavilion and hips down on three sides.
    a = -SPAN
    peak = (side*37.5*cos(a), CY+37.5*sin(a), 41)
    inner, outer = ring(30.5, a), ring(43, a)
    eave = [(side*inner[0], inner[1], 30.8), (side*24.9, 39.4, 30.65), (side*27.4, 44.7, 30.65),
            (side*41.3, 44.7, 30.65), (side*41.3, 32.6, 30.65), (side*outer[0], outer[1], 30)]
    for p, q in zip(eave, eave[1:]):
        m.tri(*((q, p, peak) if side > 0 else (p, q, peak)), TILE)
    a, b = at([(42, 45.6), (26.65, 45.6)])
    wall = Wall(m, a, b)
    c = wall.length/2
    wall.panel(c, 6.4, 6.6, 13.2, SHADE, .05)
    for f, (z, h) in enumerate(((7.2, 4), (12.2, 2.9), (16, 2.7))):
        wall.panel(c, z, 2.7, h, pane(f, side+3, 9), .1)
    wall.panel(c, 1.2, 2.6, 3.2, pane(3, side+3, 9), .06)
    for s in (c-2.55, c+2.55):
        m.column(*wall.xy(s, .15), 6.2, .8, 13, RIVER, 10 if m.detail else 5, cap=False)
    wall.box(c, 19.2, 7.4, 1.3, 1, PALE, .2)
    wall.arch(c, 24.9, 3.8, 3.9, pane(9, side+3, 4), -.52, 8 if m.detail else 5)
    if m.detail:
        for k in range(9):
            t = pi*(k+.5)/9
            m.beam(wall.pt(c+2.05*cos(t), 26.9+2.05*sin(t), -.45), wall.pt(c+2.9*cos(t), 26.9+2.9*sin(t), -.45),
                   .2, PALE, 4)
        for z in (5.7, 8.4, 11.1, 13.8, 16.5, 19.4):
            for s in (2, wall.length-2):
                wall.box(s, z, 3.6, .22, .5, PALE, .06)
    chimney(m, side*43.2, 34.3, pi/2, 24, 46.5)


def portico(m):
    """Ceremonial entrance on Belvedere Road, with five wide bays."""
    k = (NE[1]-SE[1])/(NE[0]-SE[0])
    def line(x):
        return x, SE[1]+(x-SE[0])*k
    wall = Wall(m, line(-28), line(28))
    n, c = wall.length, wall.length/2
    def slab(d, e, z, t, paint, s0=0, s1=None):
        s1 = n if s1 is None else s1
        m.prism([wall.xy(s0, e), wall.xy(s1, e), wall.xy(s1, d), wall.xy(s0, d)], z, t, paint)
    slab(-3, 1.5, 0, 5.8, STONE)
    slab(-3, 1.8, 5.8, 6.3, PALE)
    slab(-3, -.4, 6.3, 19.6, RIVER)
    slab(-3, 1.4, 19.6, 22.6, STONE)
    slab(-3, 2.2, 22.6, 23.6, PALE)
    slab(-8, .2, 23.6, 30.8, STONE)
    slab(-8.2, .6, 30.8, 31.5, PALE)
    for s0, s1 in ((0, 6), (n-6, n)):
        slab(-3, 1.3, 6.3, 19.6, STONE, s0, s1)
        slab(-7, 1.2, 23.6, 29.2, STONE, s0, s1)
    step = (n-14)/5
    for i in range(6):
        s = 7+step*i
        for t in ((.6,) if i == 0 else (-.6,) if i == 5 else (-.95, .95)):
            m.column(*wall.xy(s+t, .65), 6.3, .72, 13.3, RIVER, 10 if m.detail else 5, upper=.64, cap=False)
    for i in range(5):
        s = 7+step*(i+.5)
        wall.panel(s, .3, 3.4, 4.6, window("ffd79a") if i == 2 else glass("38322d"), 1.56)
        for f, (z, h) in enumerate(((7, 3.4), (12.6, 2.6), (16, 2.6))):
            for j in (-1, 0, 1):
                wall.panel(s+j*1.9, z, 1.4, h, pane(f, i*3+j+1, 51), -.34)
    if m.detail:
        x, y, z = c, 1.6, 6.3
        m.tri(wall.pt(x-3.6, z, y), wall.pt(x+3.6, z, y), wall.pt(x, z+1.8, y), PALE)
        m.quad(wall.pt(x+3.6, z, y), wall.pt(x+3.6, z, -.4), wall.pt(x, z+1.8, -.4), wall.pt(x, z+1.8, y), PALE)
        m.quad(wall.pt(x-3.6, z, -.4), wall.pt(x-3.6, z, y), wall.pt(x, z+1.8, y), wall.pt(x, z+1.8, -.4), PALE)
    for i in range(5):
        s = c+(i-2)*9.6
        m.wire(wall.pt(s, 27, .7), wall.pt(s, 39, .7), .08, "e9e7df")


def fleche(m):
    """Green copper lantern riding the ridge at the middle of the crescent."""
    x, y = 0, CY-37.5
    def square(half):
        return rectangle(x, y, 2*half, 2*half)
    m.prism(square(3.5), 33, 43.6, COPPER, roof=square(3.05), cap=False)
    m.box(x, y, 43.6, 7, 7, .6, COPPER, bottom=m.detail)
    m.box(x, y, 44.2, 5.6, 5.6, 2.3, COPPER, bottom=False)
    m.box(x, y, 46.5, 6, 6, .35, COPPER, bottom=m.detail)
    core = 1.25
    for sx in (-1, 1):
        for sy in (-1, 1):
            m.box(x+sx*1.75, y+sy*1.75, 46.85, 1.2, 1.2, 5.3, COPPER_LIT, top=False, bottom=False)
            if m.detail:
                m.column(x+sx*2.55, y+sy*1.5, 46.85, .3, 5.3, COPPER, 7, cap=False)
                m.column(x+sx*1.5, y+sy*2.55, 46.85, .3, 5.3, COPPER, 7, cap=False)
                m.column(x+sx*3, y+sy*3, 44.2, .32, 1.6, COPPER, 6, upper=.12)
    m.box(x, y, 46.85, 2*core, 2*core, 5.3, window("d9a765"), top=False, bottom=False)
    m.box(x, y, 51.1, 4.6, 4.6, 1.1, COPPER, top=False, bottom=m.detail)
    m.box(x, y, 52.2, 6, 6, .75, COPPER)
    m.prism(square(2.7), 52.95, 54.1, COPPER, roof=square(1.5), cap=False)
    m.box(x, y, 54.1, 3, 3, 1.9, COPPER, bottom=False)
    for a, b in edges(square(1.5)):
        Wall(m, a, b).panel(1.5, 54.4, .9, 1.3, DARK)
    m.box(x, y, 56, 3.6, 3.6, .35, COPPER, bottom=m.detail)
    m.prism(square(1.5), 56.35, 57.2, COPPER, roof=square(.7), cap=False)
    m.prism(square(.7), 57.2, 58.6, COPPER, roof=square(.18), cap=False)
    if m.detail:
        m.ellipsoid(x, y, 58.9, .5, .5, .5, COPPER, 8, 4)
    else:
        m.box(x, y, 58.5, .8, .8, .8, COPPER, bottom=False)
    m.beam((x, y, 59.3), (x, y, 61.2), .09, brass("b99243"), 4)
    m.ellipsoid(x, y, 60.8, .85, .16, .28, brass("c7a04d"), 6 if m.detail else 4, 4 if m.detail else 2)


def interior(m):
    """Cross-ranges, light wells and the two octagonal halls."""
    k = (NE[1]-SE[1])/(NE[0]-SE[0])
    def east(x):
        return SE[1]+(x-SE[0])*k+15
    # West face, east face, top of wall, ridge height or None, end nearest the river.
    blocks = [(-74, -60, 27, 34, 30), (-29, -17, 26, 31.5, 20), (28, 40, 28, None, 31), (61, 73, 28, None, 30)]
    for a, b, top, ridge, y in blocks:
        low = [(a, east(a)), (b, east(b)), (b, y), (a, y)]
        m.prism(low, 0, top, COURT, cap=FLAT)
        if ridge:
            c = (a+b)/2
            for x, sign in ((a, 1), (b, -1)):
                p = [(x, east(x), top), (x, y, top), (c, y, ridge), (c, east(c), ridge)]
                m.quad(*(p[::-1] if sign > 0 else p), TILE)
    # Members' Courtyard dormers and carriage arch, seen across the circle.
    wall = Wall(m, (-60, east(-60)), (-60, 30))
    for i in range(14):
        s = wall.length*(i+.5)/14
        if m.detail:
            wall.box(s, 27.6, 1.9, 1.8, 2, COPPER, -1.7)
        else:
            wall.panel(s, 27.6, 1.9, 2, COPPER, -.8)
        wall.panel(s, 27.9, 1.2, 1.4, pane(5, i, 98), -.72)
    wall.arch(wall.length/2, .1, 5.4, 9.5, glass("332f2c"), .09, 8)
    m.column(-44.5, 0, 0, 9, .9, STONE, 20 if m.detail else 12, cap=pavers("b0aa9e"))

    # Later glazed infill at the inland ends of three courts.
    for x, y, w, d, h in ((50.5, east(50)+4, 21, 8, 27), (21.5, east(21)+6, 13, 12, 28), (-31, east(-31)+14, 4.5, 28, 27)):
        m.box(x, y, 0, w, d, h, curtain("61757c"), top=FLAT, bottom=False)
    # Council Chamber behind the crescent, and the later hall in the north court.
    for x, y, r, z in ((4, -8, 12, 17), (85.5, -6, 10, 21)):
        m.column(x, y, 0, r, z, COURT, 8, cap=FLAT, phase=pi/8)
        m.column(x, y, z, r-.8, .8, PALE, 8, cap="a5a49e", phase=pi/8)
        m.box(x, y, z+.8, 5, 8, 1.7, PLANT, bottom=False)
    m.box(20, 2, 0, 14, 20, 14, COURT, top=FLAT, bottom=False)
    m.box(-9, -20, 0, 12, 18, 12, COURT, top=FLAT, bottom=False)
    # Rooftop plant and long skylights on the flat cross-ranges.
    m.box(67, 8, 28, 9, 15, 3.6, metal("d5d6d2"), bottom=False)
    m.box(34, -6, 28, 6.5, 21, 2.2, metal("d5d6d2"), bottom=False)
    for x, y, d in ((67, -20, 24), (34, -27, 14)):
        m.prism(rectangle(x, y, 7, d), 28, 30.6, glass("70838a"), roof=rectangle(x, y, .6, d-1))
    for x, y, w, d, h in ((62, 32.3, 5, 4, 3), (84, 32, 4, 4, 2.5), (-70, 32, 7, 4, 2.4), (-92, 31.8, 6, 4, 3),
                          (99, -30, 4, 7, 3), (98.5, 10, 4, 6, 2.6), (-100, 0, 4, 8, 3), (60, -43.6, 7, 4, 2.8),
                          (-60, -28, 8, 4, 2.6)):
        m.box(x, y, 29.9, w, d, h, PLANT, bottom=False)
    # The south light well is split in two.
    m.box(-88, 0, 0, 28, 13, 26, COURT, top=FLAT, bottom=False)
    if m.detail:
        for i in range(8):
            m.column(65+(i % 2)*4, 2.7+(i//2)*3.5, 31.6, 1.3, .3, "4c5356", 8)
            m.box(33.7, -14.5+i*2.4, 30.2, 5, 1.3, .25, "545c5f", bottom=False)
    for x in (-67, -23):
        for t in (.3, .72):
            y = east(x)+(24-east(x))*t
            chimney(m, x, y, 0, 27, 39.5)


def build(m):
    path = [(-37, 45), SW, SE, NE, NW, (37, 45)]
    sweep(m, path, [(.7, 0, None), (.7, 5.7, STONE), (.3, 5.8, PALE), (.3, 6.3, PALE), (.7, 6.35, PALE),
                    (.7, 23, STONE), (-.4, 23.3, PALE), (-.4, 24.2, PALE), (1, 24.4, COPPER),
                    (8.6, 36, TILE), (9.5, 36, COPPER), (10.4, 30, TILE), (15.5, 30, FLAT), (15.5, 0, COURT)])
    river_s, south, east, north, river_n = [Wall(m, a, b) for a, b in zip(path, path[1:])]
    windows(m, river_s, 7.5, river_s.length-13.5, 15, 1)
    windows(m, river_n, 13.5, river_n.length-7.5, 15, 2)
    windows(m, north, 13.5, north.length-13.5, 21, 3)
    windows(m, south, 13.5, south.length/2-6, 5, 4)
    windows(m, south, south.length/2+6, south.length-13.5, 5, 5)
    a = (-28+118.34)*1.0081
    b = (28+118.34)*1.0081
    windows(m, east, 13.5, a-1, 20, 6)
    windows(m, east, b+1, east.length-13.5, 17, 7)
    for i, (p, q, r) in enumerate(((path[0], SW, SE), (SW, SE, NE), (SE, NE, NW), (NE, NW, path[-1]))):
        corner(m, p, q, r, 11+i)

    # The carriage arch from Westminster Bridge Road to the Members' Courtyard.
    c = south.length/2
    south.box(c, 0, 11.5, 1.4, 23, STONE, -.35)
    south.arch(c, .1, 6, 12.5, glass("332f2c"), .4, 10 if m.detail else 6)
    south.panel(c, 15.2, 2.6, 3, pane(1, 1, 60), .4)
    if m.detail:
        for i in range(11):
            t = pi*(i+.5)/11
            m.beam(south.pt(c+3.2*cos(t), 9.6+3.2*sin(t), .4), south.pt(c+4.4*cos(t), 9.6+4.4*sin(t), .4), .25, PALE, 4)

    # Great stone stacks along the ridges, turned square to each street.
    for wall, places in ((river_s, (22, 40, 58)), (river_n, (18, 36, 54)), (north, (18, 40, 68, 90)),
                         (south, (18, 61)), (east, (20, 45, 70, 101, 136, 166, 190, 210))):
        for s in places:
            chimney(m, *wall.xy(s, -9.6), wall.angle+pi/2)
    interior(m)
    crescent(m)
    pavilion(m, 1)
    pavilion(m, -1)
    portico(m)
    fleche(m)
