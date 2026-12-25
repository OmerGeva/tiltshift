"""701 Brickell Avenue, Miami. X runs south and Y runs east, away from the avenue."""
from math import cos, pi, sin

from art import ashlar, glass, metal, pavers, rectangle, silvered, warm

N, S, W = -17.0, 17.0, -30.0        # north, south and avenue walls
BASE, MID, TOP = 37.5, 31.45, 25.4  # east end of each stage
FLOOR, SOFFIT = 3.8, 20.4
R = 6.5

PLACE = dict(
    name="701 Brickell",
    at=[-80.18975110, 25.76705628], angle=-103.25, group="building",
    anchor=[0, 0, 136], view=[0, 26, 52, 17.55, 60, 126], detail=135,
    replace=[[[-17.2, -30.2], [17.2, -30.2], [17.2, -21.4], [21.4, -21.4], [21.4, 21.4],
              [28.9, 21.4], [28.9, 142], [-24.6, 142], [-24.6, 26.3], [-17.2, 26.3]]],
    lot=dict(ground=[[-18, -33.2], [24, -33.2], [24, 20.4], [29.9, 20.4], [29.9, 143],
                     [-25.6, 143], [-25.6, 25.3], [-18, 25.3]], surface="plaza"),
)

GRANITE = ashlar("c2a893")
TRIM = ashlar("c8b19c")
SHADE = ashlar("8e7a6c")
GLASS = glass("5f88a3")
LOBBY = glass("4d6675")
MULLION = metal("3f5160")
CHROME = silvered("cfd6d9")
ROOF = "d6d5ce"
DECK = "8b9195"
FRAME = "c9c7bf"
DARK = "3d4246"
ROOMS = (warm("628aa3"), warm("6d8fa2"), warm("5a819b"))


def bend(x, y, r, a):
    """A quarter turn, counterclockwise from angle a, already in ring order."""
    n = 6
    return [(x+r*cos(a+pi/2*i/n), y+r*sin(a+pi/2*i/n)) for i in range(n+1)]


def plan(east, round_east, south=S, out=0.0):
    """Sharp northwest corner, round southwest one, and a round northeast one above."""
    r = R+out
    ring = [(N-out, W-out)] + bend(south-R, W+R, r, -pi/2) + [(south+out, east+out)]
    if round_east:
        return ring + bend(N+R, east-R, r, pi/2)
    return ring + [(N-out, east+out)]


def band(m, shape, z, h, tint, lips=True):
    """A thin projecting stone course around a glass stage."""
    outer = plan(*shape, out=.14)
    m.sides(outer, z, outer, z+h, tint)
    if lips and m.detail:
        inner = plan(*shape)
        for i in range(len(outer)):
            j = (i+1) % len(outer)
            m.quad((*outer[i], z+h), (*outer[j], z+h), (*inner[j], z+h), (*inner[i], z+h), tint)
            m.quad((*inner[i], z), (*inner[j], z), (*outer[j], z), (*outer[i], z), tint)


def rooms(m, wall, z, f, side):
    """The same scattered occupied offices at both scales."""
    count = max(1, int((wall.length-1)/4.55))
    step = wall.length/count
    for i in range(count):
        k = (i*37+f*59+side*83+i*f*13) % 101
        if k < 18:
            wall.panel(step*(i+.5), z+.05, step*(.62 if k % 2 else .93), FLOOR-1.68, ROOMS[k % 3], .05)


def stage(m, shape, low, high, side):
    """Ribbon windows between granite courses. Every course ends at a floor line."""
    ring = plan(*shape)
    m.prism(ring, low, high, GLASS, ROOF, bottom=True)
    floors = round((high-low)/FLOOR)
    walls = [w for w in m.walls(ring) if w.length > 5]
    for f in range(floors):
        z = low+f*FLOOR
        band(m, shape, z+FLOOR-1.6, 1.6, GRANITE)
        for j, wall in enumerate(walls):
            rooms(m, wall, z, f+side*7, j)
    if m.detail:
        for wall in m.walls(ring):
            n = max(1, round(wall.length/1.52))
            for i in range(n):
                wall.panel(wall.length*i/n, low, .09, high-low, MULLION, .07)


def shaft(m):
    # Two lower floors stop short on the plaza side, behind the tall columns.
    low = (BASE, False, 13.0)
    band(m, low, 12.8, 1.6, GRANITE)
    m.cap(plan(*low)[::-1], 12.82, SHADE)
    stage(m, low, 14.4, 22.0, 5)
    m.cap(plan(BASE, False, out=.13)[::-1], SOFFIT, SHADE)
    band(m, (BASE, False), SOFFIT, 1.6, GRANITE)
    stage(m, (BASE, False), 22.0, 94.2, 1)
    stage(m, (MID, True), 94.2, 113.2, 2)
    stage(m, (TOP, True), 113.2, 128.4, 3)
    # A continuous granite reveal climbs each long face near one end.
    for face, s, z in ((m.wall((S, W), (S, BASE)), 53.4, SOFFIT), (m.wall((N, BASE), (N, W)), 61.4, 12.8)):
        face.box(s, z, 1.5, .5, 131.6-z, SHADE, .12)
        for t in (-.92, .92):
            face.box(s+t, z, .36, .62, 131.6-z, TRIM, .16)


def crown(m):
    ring = plan(TOP, True, out=.14)
    inner = plan(TOP, True, out=-1.35)
    m.sides(ring, 128.4, ring, 134.1, GRANITE)
    # The rail track behind the parapet is one metre lower.
    lip = plan(TOP, True, out=-.25)
    for i in range(len(ring)):
        j = (i+1) % len(ring)
        m.quad((*ring[i], 134.1), (*ring[j], 134.1), (*lip[j], 134.1), (*lip[i], 134.1), TRIM)
        m.quad((*lip[j], 133.1), (*lip[i], 133.1), (*lip[i], 134.1), (*lip[j], 134.1), TRIM)
        m.quad((*lip[i], 133.1), (*lip[j], 133.1), (*inner[j], 133.1), (*inner[i], 133.1), FRAME)
        m.quad((*inner[j], 128.8), (*inner[i], 128.8), (*inner[i], 133.1), (*inner[j], 133.1), SHADE)
    m.cap(plan(TOP, True, out=-1.3), 128.8, ROOF)
    # Open concrete grid braces the parapet around the plant.
    for y in (-25.2, -16.2, 11.2, 20.4):
        m.box(0, y, 132.3, 31.4, .75, .8, FRAME)
    for x in (-10.5, -4.4, 4.4, 10.5):
        m.box(x, 17.6, 132.3, .7, 12.8, .8, FRAME)
        m.box(x, -22.5, 132.3, .7, 12.4, .8, FRAME)
    m.box(0, -8.4, 128.8, 10.1, 22.1, 5.4, ROOF, bottom=False)
    for x in (-8.35, 8.35):
        m.box(x, 6.9, 128.8, 9.3, 6.8, 6, metal("a4aaab"), bottom=False)
        for t in (-2.25, 2.25):
            m.column(x+t, 6.9, 134.8, 1.9, .55, metal("767d80"), 14 if m.detail else 8, cap=DARK)
            if m.detail:
                m.box(x+t, 6.9, 135.36, 3.5, .3, .07, FRAME)
                m.box(x+t, 6.9, 135.36, .3, 3.5, .07, FRAME)
        if m.detail:
            for z in (130, 131.6, 133.2):
                m.box(x, 6.9, z, 9.45, 6.95, .22, metal("858c8e"), bottom=False)
    if m.detail:
        for x, y, w, d, h in ((-9, -9, 3.4, 2, 2.5), (10, -12, 2, 3, 2.4), (1, 15, 5, 1.4, 1.9)):
            m.box(x, y, 128.8, w, d, h, metal("989fa0"), bottom=False)


def cluster(m, x, y, z, top):
    """Four polished tubes read as one fluted column."""
    if not m.detail:
        m.column(x, y, z, .98, top-z, CHROME, 6, cap=False)
        return
    for a, b in ((-.52, -.52), (.52, -.52), (.52, .52), (-.52, .52)):
        m.column(x+a, y+b, z, .5, top-z, CHROME, 9, cap=False)


def entrance(m):
    # The plaza stands above the avenue on the south half of the tower.
    m.box(14.7, -5.7, 0, 16.4, 52.0, 2.4, GRANITE, top=pavers("a9705c"), bottom=False)
    for i in range(5):
        m.box(6.5-i*1.5, -26.4, 0, 1.5, 10.6, 2.0-i*.4, TRIM, bottom=False)
    # Stone core, glass hall and the curved pavilion that swells toward the plaza.
    m.box(-2, 1.9, 0, 21, 48.8, 12.8, LOBBY, top=False, bottom=False)
    hall = [(8.4, -21.3)] + bend(14.6, -14.5, 6.8, -pi/2) + bend(14.6, 12.9, 6.8, 0) + [(8.4, 19.7)]
    m.prism(hall, 2.4, 13.0, LOBBY, cap=False)
    edge = [(8.4, -21.5)] + bend(14.6, -14.5, 7, -pi/2) + bend(14.6, 12.9, 7, 0) + [(8.4, 19.9)]
    m.prism(edge, 13.0, 14.6, GRANITE, ROOF, bottom=True)
    core = m.walls(rectangle(-2, 1.9, 21, 48.8))
    for j in (0, 3):
        w = core[j]
        n = 3 if j == 0 else 6
        for i in range(n+1):
            w.box(1+(w.length-2)*i/n, 0, 2, .5, 12.8, GRANITE, .1)
        w.box(w.length/2, 5.4, w.length, .6, 1.4, GRANITE, .2)
    w = core[0]
    for t in (.32, .68):
        w.panel(w.length*t, .3, 4.2, 4.6, warm("8f8672"), .2)
    for wall, spots in ((m.wall((21.4, -14.5), (21.4, 12.9)), (3.4, 10.3, 17.1, 24)),):
        for i, s in enumerate(spots):
            wall.panel(s, 2.6, 5.7, 9.9, warm("8b8a80") if i in (1, 2) else LOBBY, .05)
        if m.detail:
            for i in range(9):
                p = wall.xy(wall.length*i/8, .16)
                m.column(*p, 2.4, .2, 10.6, CHROME, 7, cap=False)
            wall.panel(wall.length/2, 6.1, wall.length, .28, MULLION, .1)
    if m.detail:
        for x, y in hall[1:-1:2]:
            m.column(x, y, 2.4, .2, 10.6, CHROME, 7, cap=False)
    for x in (-15.2, -5.2, 5):
        cluster(m, x, -28.2, 0 if x < 0 else 2.0, 12.82)
    for y in (-25.4,):
        cluster(m, 15.2, y, 2.4, SOFFIT)
    for y in (-16.6, -7.8, 1, 9.8, 18.6):
        cluster(m, 15.4, y, 14.6, SOFFIT)
        cluster(m, -15.4, y, 0, 12.82)
    m.light(17, -31, 5, 13, "ffd49a")
    m.light(22.6, -1, 6, 15, "ffd49a")
    m.light(-14, -30, 5, 11, "ffd49a")


def garage(m):
    ring = [(-24.4, 26.3), (16.9, 26.3), (16.9, 21.4)] + bend(22.3, 27.9, 6.5, -pi/2) + [
        (28.8, 128.7), (-24.4, 128.7)]
    level = 19.7/6
    m.prism(ring, 0, 19.7, DARK, DECK)
    skip = 1  # the wall buried under the tower
    for j, w in enumerate(m.walls(ring)):
        if j == skip:
            continue
        for f in range(7):
            z = max(0, f*level-.35)
            w.panel(w.length/2, z, w.length, 1.35 if f < 6 else 1.45, TRIM, .16)
            if m.detail and w.length > 1:
                a, b = w.pt(0, z+1.35, .16), w.pt(w.length, z+1.35, .16)
                m.quad(a, b, w.pt(w.length, z+1.35, 0), w.pt(0, z+1.35, 0), TRIM)
        if w.length > 20:
            n = round(w.length/9.15)
            for i in range(n+1):
                w.box(.45+(w.length-.9)*i/n, 0, .9, .5, 20.6, GRANITE, .02)
    # Inside faces of the upper parapet.
    for a, b in (((28.7, 128.6), (28.7, 28)), ((-24.3, 26.4), (-24.3, 128.6)), ((-24.3, 128.6), (28.7, 128.6))):
        m.wall(a, b).panel(m.wall(a, b).length/2, 19.7, m.wall(a, b).length, 1.05, TRIM, 0)
    # Sunshade over the parking deck.
    for x in (-23.9, -15.3, -6.7, 1.8, 10.3, 19.6, 28.4):
        m.box(x, 85.6, 22.45, .7, 86.2, .65, FRAME)
    for y, d in ((65.85, 3.7), (111.65, 3.5)):
        m.box(2.2, y, 22.5, 53, d, .7, FRAME)
    for y in (42.75, 128.35):
        m.box(2.2, y, 22.5, 53, .6, .6, FRAME)
    for x in (-23.9, -6.7, 10.3, 28.4):
        for y in (42.75, 65.85, 88.6, 111.65, 128.35):
            m.box(x, y, 19.7, .6, .6, 2.8, FRAME, top=False, bottom=False)
    if m.detail:
        for i in range(1, 28):
            y = 42.75+i*3.057
            if min(abs(y-65.85), abs(y-111.65)) > 2.1:
                m.box(2.2, y, 22.6, 52, .3, .45, FRAME)
        # Parked cars keep the deck in scale.
        for i in range(34):
            k = (i*29) % 47
            x, y = (-19.5, -11, 6, 15, 24)[k % 5], 46+(k*17 % 78)
            if 48 < y < 64 and 5 < x < 20:
                continue
            tint = ("d9dcdc", "555d63", "7f2f2c", "2f3a46", "b4b8ba")[i % 5]
            m.box(x, y, 19.75, 4.5, 1.8, .85, tint, bottom=False)
            m.box(x-.2, y, 20.6, 2.4, 1.6, .55, glass("33424b"), bottom=False)
    m.box(12.9, 56.6, 19.7, 7.2, 11, 6.9, ROOF, bottom=False)
    m.box(-20.7, 30.2, 19.7, 7, 7.6, 3.4, TRIM, top=SHADE, bottom=False)
    # Lower ramp deck and planted ledge toward the bay.
    m.box(2.2, 132.65, 0, 53.2, 7.9, 13.4, DARK, top=DECK, bottom=False)
    m.box(2.2, 139.3, 0, 53.2, 5.4, 7.0, TRIM, top=ROOF, bottom=False)
    m.box(2.2, 136.45, 7, 53.2, .3, 7.2, TRIM, bottom=False)
    for x in (-24.25, 28.65):
        m.box(x, 132.65, 0, .5, 7.9, 14.2, TRIM, bottom=False)
    if m.detail:
        for x in (-21, -17, -9, -1, 1.8, 9.6, 15, 22, 26):
            m.box(x, 138.5, 7, 1.7, 1.9, 1.3, metal("93999b"), bottom=False)


def build(m):
    shaft(m)
    crown(m)
    entrance(m)
    garage(m)
