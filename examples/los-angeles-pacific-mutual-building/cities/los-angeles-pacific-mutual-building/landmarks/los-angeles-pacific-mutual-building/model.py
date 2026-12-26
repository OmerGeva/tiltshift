"""PacMutual, 523 West Sixth Street: the 1921 H-plan offices, the 1908 corner
building in its white Moderne coat, and the tiled 1926 Carriage House.

Wall lines are written on the survey grid: U runs southeast along Sixth Street,
V runs back from it. at() moves that grid to the middle of the site.
"""
from math import cos, pi, sin
from zlib import crc32
from art import ashlar, brass, glass, metal, warm, washed

U0, V0 = 32, 26


def at(u, v):
    return u-U0, v-V0


def span(u0, v0, u1, v1):
    return [at(u0, v0), at(u1, v0), at(u1, v1), at(u0, v1)]


W, E = (-16.4, 1.9), (27.6, 46.4)        # the two office wings
S, N, BAR = -5.6, 43.8, (11, 27.3)       # their ends and the link between
OFFICES = [at(*p) for p in (
    (W[0], S), (W[1], S), (W[1], BAR[0]), (E[0], BAR[0]), (E[0], S), (E[1], S),
    (E[1], N), (E[0], N), (E[0], BAR[1]), (W[1], BAR[1]), (W[1], N), (W[0], N))]
CORNER = [at(*p) for p in (
    (53.9, -5.7), (83, -5.7), (83, 43.2), (48, 43.2), (48, 23.4), (59.6, 23.4), (59.6, 19.6), (53.9, 19.6))]
GARAGE = span(-16.3, 46.7, 83.4, 64.8)

PLACE = dict(name="Pacific Mutual Building", at=[-118.25445315, 34.04871034], angle=-37.5,
             group="attraction", view=[0, -4, 18, 18.1, 56, -34], detail=60,
             replace=[span(W[0], S, E[1], N), CORNER, GARAGE],
             lot=dict(ground=span(-18.4, -7.8, 85, 65.1), surface="plaza"))

STONE = ashlar("d9cbb8")
SMOOTH = "dfd2bf"
PALE = "e8dccb"
SHADE = "b9aa96"
DARK = "4b4a45"
FRAME = metal("5e8582")
OLIVE = metal("6d7263")
PANE = glass("3d4a54")
ROOF = "d3d0c8"
PLANT = "c3c3be"
WHITE = "eceae3"
FLUTE = "dddcd6"
TILE = "7d5648"
CREAM = "dccfb7"
IRON = metal("343735")
GOLD = brass("b98c45")

FLOOR = 3.42                              # typical office storey
ROWS = [13.95+FLOOR*i for i in range(7)]


def grow(ring, d):
    """Offset a right-angled counterclockwise outline outwards."""
    out = []
    for i, (x, y) in enumerate(ring):
        for (ax, ay), (bx, by) in ((ring[i-1], ring[i]), (ring[i], ring[(i+1) % len(ring)])):
            size = abs(bx-ax)+abs(by-ay)
            x, y = x+d*(by-ay)/size, y-d*(bx-ax)/size
        out.append((x, y))
    return out


def occupied(*key):
    """A few scattered rooms, the same at both detail levels."""
    return crc32(repr(key).encode()) % 1000 < 135


def room(*key):
    return warm("a99c86") if occupied(*key) else PANE


def ledge(m, ring, d, z, top, tint, cap=None):
    """A projecting course whose underside shows from the street."""
    outer = grow(ring, d)
    m.prism(outer, z, top, tint, cap=False)
    m.cap(outer, top, cap or tint, [ring[::-1]])
    for (a, b), (c, e) in zip(zip(ring, ring[1:]+ring[:1]), zip(outer, outer[1:]+outer[:1])):
        m.quad((*c, z), (*a, z), (*b, z), (*e, z), SHADE)


def block(m, u0, v0, u1, v1, z, top, tint, cap=None):
    m.prism(span(u0, v0, u1, v1), z, top, tint, cap=cap or tint)


# --- 1921 offices ---------------------------------------------------------

BAYS = [3, 3, 5, 3, 3, 9, 3, 3, 5, 3, 3, 9]
EDGE = [2.1, 1.6, 1.3, 1.6, 2.1, 2.1, 2.1, 1.6, 1.3, 1.6, 2.1, 2.1]
STREET = (0, 4, 11)


def balcony(m, wall, s, z):
    wall.box(s, z, 4.2, 1.15, .32, PALE, .55)
    if m.detail:
        for t in (-1.7, 0, 1.7):
            wall.box(s+t, z-.6, .36, .8, .6, SHADE, .4)
        for t in (-1.95, 0, 1.95):
            wall.box(s+t, z+.32, .3, .3, .85, PALE, .95)
        for i in range(12):
            if i % 6 != 5:
                wall.panel(s-1.65+i*.3, z+.32, .13, .7, PALE, .95)
        wall.box(s, z+1.02, 4.2, .34, .15, PALE, .95)
    else:
        wall.panel(s, z+.32, 4.2, .85, SMOOTH, 1.05)


def offices(m):
    walls = m.walls(OFFICES)
    m.prism(OFFICES, -.7, 37.2, STONE, cap=False)
    ledge(m, OFFICES, .5, 12.35, 13.05, PALE)
    ledge(m, OFFICES, .45, 37.1, 37.7, PALE)
    # The top two floors sit behind a giant order.
    m.prism(grow(OFFICES, -.85), 37.7, 44, glass("38444d"), cap=False)
    m.cap(OFFICES, 37.72, SMOOTH)
    m.prism(OFFICES, 43.9, 45.85, SMOOTH, cap=False)
    under = grow(OFFICES, -.85)
    for a, b, c, e in zip(OFFICES, OFFICES[1:]+OFFICES[:1], under[1:]+under[:1], under):
        m.quad((*a, 43.9), (*e, 43.9), (*c, 43.9), (*b, 43.9), SHADE)
    eave = grow(OFFICES, 1.6)
    for a, b, c, e in zip(eave, eave[1:]+eave[:1], OFFICES[1:]+OFFICES[:1], OFFICES):
        m.quad((*a, 46.45), (*e, 45.85), (*c, 45.85), (*b, 46.45), SHADE)
    m.prism(eave, 46.45, 46.95, PALE, cap=False)
    lip = grow(OFFICES, .9)
    m.sides(eave, 46.95, lip, 47.35, "a98f78")
    inner = grow(OFFICES, -2.7)
    m.cap(lip, 47.35, ROOF, [inner])
    m.sides(inner[::-1], 46, inner[::-1], 47.35, SHADE)
    m.cap(inner, 46, "c9c7c0")

    for k, (wall, bays, edge) in enumerate(zip(walls, BAYS, EDGE)):
        pitch = (wall.length-2*edge)/bays
        for i in range(bays):
            s = edge+pitch*(i+.5)
            blind = k == 5 and s > 28.5   # the corner building stands here
            for f, z in enumerate(ROWS):
                if blind and z < 24.2:
                    continue
                for h, t in enumerate((-1.13, 1.13)):
                    high = 1.75 if f == 6 else 2.12
                    if m.detail:
                        wall.panel(s+t, z-.08, 1.6, high+.16, FRAME, .04)
                        wall.panel(s+t, z-.22, 1.75, .15, PALE, .1)
                    wall.panel(s+t, z, 1.36, high, room(k, i, f, h), .08)
            # Colonnade: a pier between bays, a slender column inside each.
            if m.detail:
                for t in (-pitch/4, pitch/4):
                    if occupied(k, i, 9, int(t > 0)):
                        wall.panel(s+t, 38.55, pitch/2-1.1, 2.2, warm("a99c86"), -.78)
                wall.panel(s, 40.95, pitch-.7, .6, OLIVE, -.76)
                wall.panel(s, 37.9, pitch-.7, .5, OLIVE, -.74)
                x, y = wall.xy(s, -.36)
                m.column(x, y, 37.7, .42, .3, PALE, 8)
                m.column(x, y, 38, .34, 5.2, PALE, 8, .29, cap=False)
                m.column(x, y, 43.2, .3, .7, SMOOTH, 8, .5, cap=False)
            else:
                for t in (-pitch/4, pitch/4):
                    if occupied(k, i, 9, int(t > 0)):
                        wall.panel(s+t, 38.55, pitch/2-1.1, 2.2, warm("a99c86"), -.78)
                wall.panel(s, 37.7, .62, 6.2, PALE, -.2)
            if i:
                pier = s-pitch/2
                if m.detail:
                    wall.box(pier, 37.7, 1, .7, 6.2, SMOOTH, -.36, False)
                    wall.panel(pier, 43.2, 1.12, .62, PALE, .03)
                    for t in (-.27, 0, .27):
                        wall.panel(pier+t, 38.4, .09, 4.6, SHADE, .02)
                else:
                    wall.panel(pier, 37.7, 1, 6.2, SMOOTH, -.03)
        # Solid corners to the colonnade.
        for s in (edge/2-.12, wall.length-edge/2+.12):
            w = edge-.24
            wall.box(s, 37.7, w, .86, 6.2, SMOOTH, -.44, False)
        for i in {3: (1,), 5: (2,), 9: (4,)}[bays]:
            if k in (0, 4, 5, 11):
                balcony(m, wall, edge+pitch*(i+.5), ROWS[5]-.5)
        if k == 2:
            for i in (1, 3):
                balcony(m, wall, edge+pitch*(i+.5), ROWS[5]-.5)
        if m.detail:
            # Brackets under the eaves and the tile crest over them.
            n = round(wall.length/1.5)
            for i in range(n):
                s = wall.length*(i+.5)/n
                wall.box(s, 45.9, .42, 1.15, .4, PALE, .62, False)
                a, b = wall.pt(s-.24, 46.95, 1.58), wall.pt(s+.24, 46.95, 1.58)
                m.tri(a, b, wall.pt(s, 47.55, 1.3), "a98f78")
            for i in range(round(wall.length/.95)):
                wall.panel(.47+i*.95, 12.05, .4, .32, SHADE, .3)
    for k in STREET:
        arcade(m, walls[k], BAYS[k], EDGE[k], k)
    # Plain lower windows beside the lane.
    lane = walls[5]
    for i in range(5):
        for z in (1.2, 5, 8.8):
            lane.panel(4.6+i*5, z, 2.6, 2.3, room(5, i, int(z)), .06)


def arcade(m, wall, bays, edge, k):
    pitch = (wall.length-2*edge)/bays
    wide = pitch-1.05
    for i in range(bays):
        s = edge+pitch*(i+.5)
        if m.detail:
            wall.arch(s, 4.7, wide+.75, 7.15, PALE, .05, 14)
        wall.arch(s, 4.7, wide, 6.75, glass("424c50"), .1, 12 if m.detail else 5)
        wall.panel(s, .15, wide, 3.5, glass("2e383d"), .1)
        wall.panel(s, 3.65, wide+.1, 1.05, OLIVE, .16)
        if occupied(k, i, 40) or i % 3 == 0:
            wall.panel(s, .55, wide-.5, 2.5, warm("b79b72"), .15)
        for h in (-1, 1):
            if occupied(k, i, 50, h+1):
                wall.panel(s+h*wide*.3, 5.05, wide*.26, 2.45, warm("a99c86"), .14)
        if m.detail:
            wall.panel(s, 7.75, wide, .75, OLIVE, .17)
            for t in (-.16, .16):
                wall.panel(s+t*wide, 4.7, .16, 6.1, OLIVE, .19)
            for t in (-.25, .25):
                wall.panel(s+t*wide, .15, .1, 3.5, OLIVE, .19)
            wall.box(s, 11.3, .55, .4, .8, PALE, .15)
        if i:
            wall.box(s-pitch/2, -.7, .85, .5, 8.9, SMOOTH, .15)
            if m.detail:
                wall.box(s-pitch/2, 8.2, 1.05, .6, .5, PALE, .2)
    for s in (edge/2, wall.length-edge/2):
        if m.detail:
            for z in (1.2, 2.4, 3.6, 4.8, 6, 7.2):
                wall.panel(s, z, edge-.5, .1, SHADE, .06)
            wall.box(s, 8.2, edge-.1, .5, .5, PALE, .12)


def rooftop(m):
    plant = [
        (-13.5, 36.7, -1.8, 41.2, 52), (-15, 26.4, -3, 32, 50.7), (-12.2, 32, -11, 36.7, 50),
        (-10.5, -1, -6, 10, 51.3), (-1.2, 12.2, 7, 27, 49), (5.3, 19.4, 24.7, 26.9, 52.2),
        (27.1, 15.4, 30.9, 19, 53.5), (32.8, 27.2, 37.3, 38.5, 51.1), (37.5, 30, 42, 38.5, 49.7),
        (35.2, 8.2, 45.6, 27, 50.5), (33.8, 1, 40, 7.4, 50.3), (33, -3.4, 43.9, 1, 50.6),
        (30.5, 1.4, 32.6, 11, 48.6)]
    for u0, v0, u1, v1, top in plant:
        block(m, u0, v0, u1, v1, 46, top, PLANT, ROOF)
    if m.detail:
        for u, v in ((11.8, 17.6), (17.5, 17.3), (22.6, 16.6)):
            block(m, u-1.2, v-1.1, u+1.2, v+1.1, 46, 49.6, "aeb2b1")
        for i in range(5):                # vents on the central plant room
            block(m, 7+i*3.5, 21.5, 9+i*3.5, 24.5, 52.2, 52.55, "a5aaa9")
        for u, v, z in ((35.1, 33, 51.1), (40.4, 12, 50.5), (40.4, 22, 50.5), (-8, 39, 52), (-8.3, 4, 51.3)):
            m.column(*at(u, v), z, .8, .35, "a5aaa9", 10)
    for u, field, stripe in ((-7.25, "f0ece2", "b8473f"), (37, "f2eee4", "b8473f")):
        x, y = at(u, -3.3)
        m.beam((x, y, 46), (x, y, 53.4), .09, metal("e2e2dc"), 5 if m.detail else 3, .05)
        for back in (0, 1):               # cloth in plain fields, no emblems
            def cloth(z0, z1, tint):
                p, q = (x+.08, y), (x+2.7, y+.5)
                if back:
                    p, q = q, p
                m.quad((*p, z0), (*q, z0), (*q, z1), (*p, z1), tint)
            cloth(51.9, 53.2, field)
            cloth(51.5, 51.9, stripe)


def entrance(m):
    """The low front court, with its triumphal arch on Sixth Street."""
    block(m, W[1], -5.4, E[0], BAR[0], -.7, 12.3, STONE, ROOF)
    block(m, W[1], -5.4, E[0], -4, 12.3, 13.95, SMOOTH, PALE)
    block(m, 10.3, -6.6, 19.2, -4, -.7, 12.6, STONE)
    block(m, 9.8, -7.2, 19.7, -3.9, 12.6, 13.3, PALE)
    block(m, 10.7, -6.4, 18.8, -4, 13.3, 14.3, SMOOTH)
    face = m.wall(at(10.3, -6.6), at(19.2, -6.6))
    s = face.length/2
    if m.detail:
        face.arch(s, 0, 6.1, 11.55, PALE, .05, 18)
    face.arch(s, 0, 5.1, 11, "4a4338", .1, 16 if m.detail else 6)
    face.panel(s, .1, 3.6, 3.1, warm("d6a75f"), .15)
    face.panel(s, 3.3, 3.8, .55, GOLD, .17)
    face.panel(s, 4, 3.6, 3.6, warm("a87b3e"), .15)
    if m.detail:
        for i in range(13):
            face.panel(s-1.74+i*.29, 4, .08, 3.6, IRON, .19)
        for t in (-1.75, -.88, 0, .88, 1.75):
            face.panel(s+t, .1, .12, 3.2, GOLD, .19)
        for z in (5.7, 7.6):
            face.panel(s, z, 3.8, .22, GOLD, .21)
        face.box(s, 11, .9, .6, 1.3, PALE, .2)
        for i in range(11):
            face.box(s-4.1+i*.82, 12.2, .34, .5, .4, PALE, .25)
    for t in (-3.05, 3.05):
        x, y = face.xy(s+t, .15)
        m.box(x, y, 0, 1.3, 1.2, .9, SHADE)
        m.column(x, y, .9, .5, 7.1, PALE, 12 if m.detail else 5, .43, cap=False)
        m.column(x, y, 8, .45, .9, SMOOTH, 12 if m.detail else 5, .72)
    for u0, bay in ((W[1], 0), (19.2, 1)):
        side = m.wall(at(u0, -5.4), at(u0+8.4, -5.4))
        side.box(side.length/2, 11.75, 8.4, .5, .6, PALE, .2)
        for i in range(2):
            t = 2.3+i*3.8
            side.panel(t, .2, 3, 3.5, warm("b79b72") if i == bay else glass("2e383d"), .06)
            side.panel(t, 4.7, 3, 2.7, room(30, bay, i), .06)
            for h in (-.8, .8):
                side.arch(t+h, 8.3, 1.2, 2.7, room(31, bay, i, int(h > 0)), .06, 8 if m.detail else 3)
            if m.detail:
                side.panel(t, 3.7, 3.1, .9, OLIVE, .1)
                side.panel(t, 4.7, .14, 2.7, OLIVE, .1)
                side.panel(t, .2, .1, 3.5, OLIVE, .1)
                side.panel(t, 7.9, 3.4, .2, PALE, .12)
    # Two standing figures beside a blank oval shield, carved in 1921.
    x, y = at(14.75, -5.4)
    n, rows = (8, 5) if m.detail else (5, 3)
    m.ellipsoid(x, y, 15.4, .85, .4, 1.15, PALE, n, rows)
    for t in (-1.55, 1.55):
        m.column(x+t, y, 14.3, .5, 1.75, PALE, n, .3)
        m.ellipsoid(x+t, y, 16.3, .2, .2, .24, PALE, n, rows)
    m.light(*at(14.75, -9), 3.5, 8, "ffcf8d")
    # Rear light court.
    block(m, W[1], BAR[1], E[0], N, -.7, 10.2, SMOOTH, ROOF)
    block(m, 10, BAR[1], 17, 40.5, 10.2, 11.35, PLANT, ROOF)
    block(m, W[1], 41.8, E[0], 46.7, 10.2, 13.8, SMOOTH, ROOF)


# --- 1908 corner building -------------------------------------------------

def corner(m):
    m.prism(CORNER, -.7, 24.45, WHITE, cap=False)
    m.cap(CORNER, 24.4, ROOF)
    walls = m.walls(CORNER)
    south, east, north, west = walls[0], walls[1], walls[2], walls[7]
    for k, (wall, n) in enumerate(((south, 5), (east, 8))):
        pitch = (wall.length-2.4)/n
        for i in range(n):
            s = 1.2+pitch*(i+.5)
            wide = pitch*.53
            wall.panel(s, 6.6, wide, 13.8, glass("2f3438"), .05)
            for f in range(4):
                z = 6.9+3.45*f
                for h in (-1, 1):
                    lamp = occupied(20+k, i, f, h+1)
                    if m.detail or lamp:
                        wall.panel(s+h*wide*.25, z, wide*.44, 2, warm("a99c86") if lamp else glass("4c6474"), .09)
                if m.detail and f:
                    wall.panel(s, z-1.35, wide, 1.15, "4a3d38", .08)
            wall.panel(s, .1, pitch-.5, 3.4, warm("a78f6d") if (i+k) % 3 == 1 else glass("2c3236"), .07)
            if m.detail:
                for j in range(3):       # reeded piers between the tall bays
                    wall.panel(s-pitch/2+(j-1)*.7, 6.3, .3, 14.3, FLUTE, .1)
                for a in range(3):
                    for z in (4.75, 5.35):
                        wall.panel(s-pitch/2+(a-1)*.55, z, .3, .36, "55575a", .08)
                for a in range(6):
                    wall.panel(s-pitch/2+(a-2.5)*.33, 23, .17, .26, "77777a", .06)
                wall.panel(s, 1.9, .1, 1.6, IRON, .1)
        wall.box(wall.length/2, 3.6, wall.length, .5, .6, IRON, .2)
        if m.detail:
            wall.box(wall.length/2, 6, wall.length, .24, .22, WHITE, .1)
            wall.box(wall.length/2, 20.9, wall.length, .2, .18, WHITE, .08)
    for k, (wall, n) in enumerate(((west, 5), (north, 7))):
        for i in range(n):
            s = wall.length*(i+.5)/n
            for f in range(5):
                if k and f < 3:          # faces the Carriage House
                    continue
                wall.panel(s, 5+3.7*f, 2.3, 2, room(24+k, i, f), .05)
    # Roof levels, stair tower and the pale screen set back from Olive Street.
    m.prism(span(54.2, 8, 64.6, 19.4), 24.4, 24.55, SHADE, cap="b9b8b2")
    for u0, v0, u1, v1, top in (
            (66, 16.5, 78.3, 23.8, 29.1), (70, -2.4, 78.3, 6, 27), (64.2, 31.4, 72.4, 38, 28.1),
            (63.2, 20.4, 66, 29.8, 27.4), (70, 41.8, 76.4, 46.2, 27), (48.1, 20.2, 49.7, 27.4, 28.4),
            (62.5, 38.6, 80, 41.2, 26.5)):
        block(m, u0, v0, u1, v1, 24.4 if v1 < 43 and u0 > 50 else -.7, top, PLANT, ROOF)
    # Curved ends let the screen fall to the parapet.
    a, b = -3, 41
    line = [(a, 24.4)]
    steps = 5 if m.detail else 3
    line += [(a+1.2*(1-cos(pi/2*i/steps)), 24.4+4.1*sin(pi/2*i/steps)) for i in range(1, steps+1)]
    line += [(29, 28.5)]
    line += [(29+4.5*sin(pi/2*i/steps), 26.6+1.9*cos(pi/2*i/steps)) for i in range(1, steps+1)]
    line += [(b, 26.6), (b, 24.4)]
    for (v0, z0), (v1, z1) in zip(line, line[1:]):
        if v1 > v0:
            m.quad((*at(80.3, v0), 24.4), (*at(80.3, v1), 24.4), (*at(80.3, v1), z1), (*at(80.3, v0), z0), "e3e6e4")
            m.quad((*at(78.3, v1), 24.4), (*at(78.3, v0), 24.4), (*at(78.3, v0), z0), (*at(78.3, v1), z1), PLANT)
            m.quad((*at(78.3, v0), z0), (*at(80.3, v0), z0), (*at(80.3, v1), z1), (*at(78.3, v1), z1), ROOF)
    m.quad((*at(80.3, b), 24.4), (*at(78.3, b), 24.4), (*at(78.3, b), 26.6), (*at(80.3, b), 26.6), PLANT)
    # The low lane behind the west side, open to Sixth Street.
    block(m, 48, 19.6, 59.6, 23.4, -.7, 6.8, SMOOTH, ROOF)
    m.light(*at(68, -8), 3, 6, "ffd9a0")


# --- 1926 Carriage House --------------------------------------------------

def carriage(m):
    m.prism(GARAGE, -.7, 13.9, CREAM, cap=False)
    eave = grow(GARAGE, 1.3)
    deck = grow(GARAGE, -2.6)
    for a, b, c, e in zip(eave, eave[1:]+eave[:1], GARAGE[1:]+GARAGE[:1], GARAGE):
        m.quad((*a, 13.45), (*e, 13.7), (*c, 13.7), (*b, 13.45), "6b4d3c")
    m.prism(eave, 13.45, 13.68, "744a38", cap=False)
    m.sides(eave, 13.68, deck, 15.9, TILE)
    m.cap(deck, 15.9, ROOF)
    block(m, 34, 52.6, 45.4, 64.6, 13.9, 19.4, PLANT, ROOF)
    block(m, 26, 56, 33, 59.5, 15.9, 18, PLANT, ROOF)
    block(m, 45.4, 54, 52, 59, 15.9, 17, PLANT, ROOF)
    if m.detail:
        for u in (-8, 2, 12, 20, 58, 66, 74):
            block(m, u, 53+u % 4, u+1.6, 54.6+u % 4, 15.9, 16.8, "adb0ad")
        for a, b, c, e in zip(eave, eave[1:]+eave[:1], deck[1:]+deck[:1], deck):
            wall = m.wall(a, b)
            n = round(wall.length/2)
            for i in range(1, n):        # tile courses, drawn as broad ribs
                t = wall.length*i/n
                if 4 < t < wall.length-4:
                    m.quad(wall.pt(t-.14, 13.72, .03), wall.pt(t+.14, 13.72, .03),
                           wall.pt(t+.14, 15.94, -3.87), wall.pt(t-.14, 15.94, -3.87), "8f6655")
    walls = m.walls(GARAGE)
    for k, wall in ((1, walls[1]), (3, walls[3])):
        s = wall.length/2
        wall.box(s, 4.6, wall.length, .3, .4, PALE, .1)
        wall.panel(s-5, .1, 4.1, 3.3, warm("a78f6d"), .06)
        wall.panel(s+4.6, -.1, 5.4, 3.8, "3a3a38", .06)
        wall.arch(s, 0, 2, 3.8, "3c3934", .06, 8 if m.detail else 3)
        for t in (-5.2, 5.2):
            for z, h in ((5.8, 2.2), (9.1, 2.5)):
                wall.panel(s+t, z, 1.6, h, room(60+k, int(t), int(z)), .06)
        wall.panel(s, 5.5, 1.6, 2.3, PANE, .06)
        for i, t in enumerate((-1.95, 0, 1.95)):
            wall.arch(s+t, 9, 1.6, 3.6, warm("b79b72") if i == 1 else PANE, .06, 10 if m.detail else 4)
        if m.detail:
            for t in (-2.95, -.98, .98, 2.95):
                wall.box(s+t, 9, .24, .3, 2.9, PALE, .16)
            wall.panel(s-6, 12.3, 5, .75, SHADE, .05)
            wall.panel(s+6, 12.3, 5, .75, SHADE, .05)
            for t, w in ((-5.2, 2.2), (0, 6.2), (5.2, 2.2)):
                wall.box(s+t, 8.6, w, .8, .22, PALE, .4)
                wall.panel(s+t, 9.6, w, .07, IRON, .8)
                for i in range(round(w/.3)):
                    wall.panel(s+t-w/2+.15+i*.3, 8.8, .05, .8, IRON, .79)
            wall.box(s, 4.9, 3, .8, .22, PALE, .4)
            wall.panel(s, 5.9, 3, .07, IRON, .8)
    north = walls[2]
    north.box(north.length/2, 4.6, north.length, .3, .4, PALE, .1)
    for i in range(20):
        s = 2.6+i*(north.length-5.2)/19
        for f, (z, h) in enumerate(((5.8, 2.1), (9.1, 2.4))):
            north.panel(s, z, 1.5, h, room(70, i, f), .06)
            if m.detail:
                north.panel(s, z-.2, 1.9, .16, PALE, .1)
                north.panel(s, z, .08, h, IRON, .09)
        if m.detail:
            north.panel(s, 1.4, 1.3, 1.7, glass("36403f"), .06)
            north.panel(s, 12.4, 3.6, .55, SHADE, .05)
    m.light(*at(86, 55.7), 3, 5, "ffd39b")


def build(m):
    offices(m)
    rooftop(m)
    entrance(m)
    corner(m)
    carriage(m)
