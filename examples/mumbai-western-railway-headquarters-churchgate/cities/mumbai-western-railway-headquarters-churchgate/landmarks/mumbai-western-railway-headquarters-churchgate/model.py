"""Western Railway headquarters at Churchgate, F. W. Stevens, 1894 to 1899.

Local axes. The long west front faces -Y, its south end is +X.
"""
from math import cos, hypot, pi, sin, tau
from art import ashlar, circle, clay, glass, lit_stone, metal, rectangle, washed, window

PLACE = dict(name="Western Railway Headquarters", at=[72.82836431903257, 18.933620807426834],
             group="attraction", angle=-84.4, view=[2, 0, 20, 18.2, 58, 58], detail=62,
             replace=[[[-42, -15], [-24, -15], [-24, -5], [-11, -5], [-11, -12.5], [11, -12.5],
                       [11, -5], [24, -5], [24, -15], [42, -15], [42, 21], [24, 21], [24, 9],
                       [-24, 9], [-24, 11], [-42, 11]]],
             # The carriage drive under the west porch belongs to the live map.
             lot=dict(ground=[-43, -15.6, 49, 23]))

BASALT = ashlar("7b756c")
DARK = ashlar("625d56")
STONE = washed("e2d5bd")
TRIM = ashlar("dccdb2")
DOME = lit_stone("e8d8b8")
RED = ashlar("b06a4e")
TILE = clay("a5583f")
GLASS = glass("414f5a")
ROOM = window("e9b66f")
IRON = metal("4a4845")
FLAT = ashlar("a39a8b")


def occupied(*key):
    """The same few rooms are lit at both detail levels."""
    n = 17
    for k in key:
        n = ((n ^ round(k*10)+997)*7919+(n >> 5)) % 1000003
    return n*31 % 1009 < 125


def opening(m, face, s, z, w, h, arched=True, key=0):
    pane = ROOM if occupied(face.a[0], face.a[1], s, z, key) else GLASS
    if not m.detail:
        face.panel(s, z, w, h, pane, .06)
        return
    if arched:
        face.arch(s, z-.25, w+.6, h+.6, TRIM, .06, 5)
        face.arch(s, z, w, h, pane, .13, 5)
    else:
        face.panel(s, z-.25, w+.55, h+.85, TRIM, .06)
        face.panel(s, z, w, h, pane, .13)


def pair(m, face, s, z, w, h, gap):
    """Two narrow lights. At a distance a wholly dark pair shares one pane."""
    keys = [occupied(face.a[0], face.a[1], s+u, z, 0) for u in (-gap, gap)]
    if m.detail or any(keys):
        for u in (-gap, gap):
            opening(m, face, s+u, z, w, h, False)
    else:
        face.panel(s, z, 2*gap+w*.6, h, GLASS, .06)


def bays(m, face, a, b, n, z, w, h, arched=True):
    for i in range(n):
        opening(m, face, a+(b-a)*(i+.5)/n, z, w, h, arched)


def bands(m, face, a, b, levels, h=.28):
    if m.detail:
        for z in levels:
            face.panel((a+b)/2, z, b-a, h, TRIM, .04)


def parapet(m, ring, z, h=1.1):
    """Pale balustrade above a dark string course."""
    for face in m.walls(ring):
        face.panel(face.length/2, z-.5, face.length, h+.5, STONE, .16)
        if m.detail:
            n = max(2, round(face.length/1.15))
            for i in range(n):
                face.panel(face.length*(i+.5)/n, z+.22, .5, h-.5, DARK, .2)


def finial(m, x, y, z, h):
    m.column(x, y, z, .2, h, STONE, 4 if m.detail else 3, 0)
    if m.detail:
        m.ellipsoid(x, y, z+h*.36, .33, .33, .24, STONE, 6, 3)


def onion(m, x, y, z, r, h):
    """Slightly bulbous Indo-Saracenic shell."""
    p = [(.93, 0), (1.03, .22), (.98, .45), (.73, .72), (.36, .92), (.0, 1.03)]
    if not m.detail:
        p = [p[0], p[2], p[3], p[5]]
    m.lathe(x, y, [(r*a, z+h*b) for a, b in p], DOME, 14 if m.detail else 7)


def pinnacle(m, x, y, z, r, h):
    """Small domed turret at a parapet corner."""
    if not m.detail:
        m.column(x, y, z, r, h, STONE, 4, r*.25, cap=False)
        return
    n = 6
    m.column(x, y, z, r, h*.62, STONE, n, cap=False)
    m.column(x, y, z+h*.62, r*1.12, h*.38, DOME, n, 0)


def turret(m, x, y, base, size=5.5, top=20., r=2.15, drum=3.9):
    """Square corner tower, octagonal lantern and dome."""
    half = size/2
    ring = rectangle(x, y, size, size)
    m.prism(ring, base, top, BASALT, FLAT)
    parapet(m, ring, top)
    for dx in (-1, 1):
        for dy in (-1, 1):
            pinnacle(m, x+dx*(half-.42), y+dy*(half-.42), top+.5, .48, 2.9)
    lantern = circle(x, y, r, 8, pi/8)
    m.prism(lantern, top, top+drum, BASALT, cap=False)
    for face in m.walls(lantern):
        if m.detail:
            face.arch(.5*face.length, top+.95, .95, 2.35, STONE, .05, 4)
            face.arch(.5*face.length, top+1.05, .55, 2.0, GLASS, .1, 4)
    m.column(x, y, top+drum-.3, r*1.13, .5, STONE, 8, cap=None if m.detail else False, phase=pi/8)
    onion(m, x, y, top+drum+.2, r*1.05, r*1.72)
    finial(m, x, y, top+drum+r*1.82, 2.5)


def gable(m, face, s, z, w, h, back, attic=True):
    """Triangular stone gable with a tiled roof running back into the block."""
    l, r, t = face.pt(s-w/2, z, .1), face.pt(s+w/2, z, .1), face.pt(s, z+h, .1)
    m.tri(l, r, t, BASALT)
    bl, br, bt = face.pt(s-w/2, z, -back), face.pt(s+w/2, z, -back), face.pt(s, z+h, -back)
    m.quad(l, t, bt, bl, TILE)
    m.quad(r, br, bt, t, TILE)
    m.tri(br, bl, bt, BASALT)
    for a in (l, r):
        m.beam((*a[:2], a[2]+.1), (*t[:2], t[2]+.1), .27, STONE, 4 if m.detail else 3)
    if attic:
        for u in (-1.15, 0, 1.15):
            if m.detail:
                face.arch(s+u, z+.6, .95, 2.1+(u == 0)*.6, STONE, .14, 4)
                face.arch(s+u, z+.7, .6, 1.75+(u == 0)*.6, GLASS, .19, 4)


def figure(m, face, s, z, h, wings=True):
    """Generic crowning figure. A mark on the skyline, with no carved detail."""
    x, y, _ = face.pt(s, z, -.1)
    m.box(x, y, z-.3, .95, .95, .7, STONE)
    m.column(x, y, z+.4, .46, h*.7, STONE, 6 if m.detail else 4, .24)
    if m.detail:
        m.ellipsoid(x, y, z+.4+h*.82, .27, .27, .33, STONE, 6, 4)
        if wings:
            for d in (-1, 1):
                m.tri(face.pt(s, z+h*.42, -.2), face.pt(s+d*1.0, z+h*.95, -.25), face.pt(s, z+h*.75, -.2), STONE)
                m.tri(face.pt(s, z+h*.42, -.2), face.pt(s, z+h*.75, -.2), face.pt(s+d*1.0, z+h*.95, -.25), STONE)


COURSES = (1.1, 4.95, 6.0, 7.6, 10.35, 11.5, 13.1, 15.7, 17.4)


def pavilion(m, x):
    """End pavilion on the west front. Two domes around an arcaded gable."""
    y, w = -15, 18
    face = m.wall((x-w/2, y), (x+w/2, y))
    bands(m, face, 0, w, COURSES)
    for s in (2.75, w-2.75):
        for z, h in ((1.7, 2.7), (7, 2.7), (12.6, 3.)):
            pair(m, face, s, z, .85, h, .95)
    for a in (5.5, 12.5):
        face.box(a, 0, .45, .5, 19.2, BASALT, .1)
    bays(m, face, 5.8, 12.2, 2, .6, 2.3, 4.1)
    bays(m, face, 5.8, 12.2, 3, 6.7, 1.55, 3.3)
    bays(m, face, 5.8, 12.2, 4, 12.5, 1.15, 3.1)
    if m.detail:
        for z in (5.75, 11.55):
            face.box(9, z, 6.7, .75, .75, STONE, .3)
    face.panel(9, 16.9, 6.7, .5, STONE, .12)
    gable(m, face, 9, 19.2, 7.2, 4.5, 16)
    figure(m, face, 9, 23.8, 2.2)


def ranges(m):
    # South wing, north wing, then the lower range between them.
    south, north = rectangle(33, 3, 18, 36), rectangle(-33, -2, 18, 26)
    m.prism(south, 0, 19.2, BASALT, FLAT)
    m.prism(north, 0, 19.2, BASALT, FLAT)
    spine = [(-24, -5), (24, -5), (24, 9), (-24, 9)]
    m.prism(spine, 0, 16.5, BASALT, FLAT)
    for ring in (south, north, spine):
        m.prism([(x+(.12 if x > sum(p[0] for p in ring)/4 else -.12),
                  y+(.12 if y > sum(p[1] for p in ring)/4 else -.12)) for x, y in ring], 0, .85, DARK, cap=False)
    # Tiled hips behind the parapets.
    m.prism([(-24, -3.7), (24, -3.7), (24, 7.7), (-24, 7.7)], 16.6, 20.8, TILE,
            roof=[(-24, 1.9), (24, 1.9), (24, 2.1), (-24, 2.1)])
    for x0, x1, y0, y1 in ((25.6, 40.4, -8, 19.4), (-40.4, -25.6, -8, 9.4)):
        c = (x0+x1)/2
        m.prism([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], 19.2, 23.3, TILE,
                roof=[(c-.1, y0+5), (c+.1, y0+5), (c+.1, y1-6), (c-.1, y1-6)])


def west_front(m):
    pavilion(m, 33)
    pavilion(m, -33)
    for a, b in ((-24, -11), (11, 24)):
        face = m.wall((a, -5), (b, -5))
        w = b-a
        bands(m, face, 0, w, COURSES[:-1])
        bays(m, face, .4, w-.4, 4, .8, 2., 3.7)
        bays(m, face, .4, w-.4, 4, 6.8, 1.75, 3.2)
        bays(m, face, .4, w-.4, 4, 12, 2.1, 3.2)
        face.panel(w/2, 16.1, w, 1.4, STONE, .16)
        if m.detail:
            face.box(w/2, 5.8, w, .9, .3, STONE, .45)
            face.panel(w/2, 6.1, w, .7, STONE, .9)
            for i in range(11):
                face.panel(w*(i+.5)/11, 16.7, .55, .55, DARK, .2)
        for i in (0, 1, 2):
            pinnacle(m, a+w*(i+.5)/3, -4.8, 17.2, .42, 2.5)
        # Small dormer in the middle of each roof slope.
        d = m.wall((a+w/2-1.5, -3.6), (a+w/2+1.5, -3.6))
        d.panel(1.5, 16.6, 3, 1.5, RED, .05)
        gable(m, d, 1.5, 18.1, 3, 1.5, 4, False)


def south_front(m):
    """Veer Nariman Road side, with its own gable, dome and carriage porch."""
    face = m.wall((42, -15), (42, 21))
    bands(m, face, 0, 36, COURSES)
    for s in (2.75, 33.25):
        for z, h in ((1.7, 2.7), (7, 2.7), (12.6, 3.)):
            pair(m, face, s, z, .85, h, .95)
    for a, b in ((5.8, 12.6), (23.4, 30.2)):
        bays(m, face, a, b, 3, .8, 1.5, 3.7)
        bays(m, face, a, b, 3, 6.8, 1.4, 3.3)
        bays(m, face, a, b, 3, 12.4, 1.4, 3.3)
        face.panel((a+b)/2, 18.7, b-a, 1.5, STONE, .14)
    bays(m, face, 13.2, 22.8, 5, 6.9, 1.35, 3.2)
    bays(m, face, 13.2, 22.8, 6, 12.5, 1.1, 3.1)
    for a in (12.9, 23.1):
        face.box(a, 0, .8, .8, 20.4, BASALT, .15)
        pinnacle(m, *face.xy(a, .15), 20.4, .62, 3.6)
    if m.detail:
        face.box(18, 11.5, 9.4, .7, .75, STONE, .3)
    face.panel(18, 16.9, 9.4, .5, STONE, .12)
    gable(m, face, 18, 19.2, 9.6, 5.6, 9)
    finial(m, *face.xy(18, -.1), 24.8, 1.8)
    porch(m, 45, 3, 6, 9.5, 5.9, True)


def porch(m, x, y, w, d, h, side):
    """Carriage porch. Piers carry a terrace, so the arches stay open."""
    m.box(x, y, h-1.1, w, d, 1.1, BASALT, top=FLAT)
    ring = rectangle(x, y, w, d)
    parapet(m, ring, h+.1, .95)
    for dx in (-1, 1):
        for dy in (-1, 1):
            m.box(x+dx*(w/2-.55), y+dy*(d/2-.55), 0, 1.1, 1.1, h-1.1, BASALT, top=False, bottom=False)
    if side:
        m.box(x+w/2-.55, y, 0, 1.1, 1.1, h-1.1, BASALT, top=False, bottom=False)
    else:
        for u in (-1, 1):
            m.box(x+u*w/6, y-d/2+.55, 0, .9, 1.1, h-1.1, BASALT, top=False, bottom=False)
    if m.detail:
        # Pale voussoirs, drawn as an open arc over each gap.
        long = m.wall((x+w/2, y-d/2), (x+w/2, y+d/2)) if side else m.wall((x-w/2, y-d/2), (x+w/2, y-d/2))
        n = 2 if side else 3
        for i in range(n):
            s, r = long.length*(i+.5)/n, long.length/n/2-.35
            for j in range(6):
                a, b = pi*j/6, pi*(j+1)/6
                def at(q, k):
                    return long.pt(s+k*r*cos(q), h-3.3+k*r*.92*sin(q), .06)
                m.quad(at(a, .86), at(a, 1.1), at(b, 1.1), at(b, .86), RED if j % 2 else STONE)
    m.light(x, y, 3.2, 6, "ffc583")


def center(m):
    """The projecting entrance bay, with a tall arch between twin domes."""
    m.prism(rectangle(0, -8.75, 22, 7.5), 0, 19.6, BASALT, FLAT)
    face = m.wall((-11, -12.5), (11, -12.5))
    bands(m, face, 0, 5.2, COURSES)
    bands(m, face, 16.8, 22, COURSES)
    for s in (2.6, 19.4):
        for z, h in ((1.7, 2.7), (7, 2.7), (12.6, 3.)):
            pair(m, face, s, z, .85, h, .9)
    face.arch(11, 5.9, 10.6, 14.2, RED, .08, 14 if m.detail else 8)
    face.arch(11, 5.9, 9.8, 13.7, STONE, .15, 14 if m.detail else 8)
    face.arch(11, 14.6, 8.0, 4.1, GLASS, .24, 10 if m.detail else 6)
    if m.detail:
        for u in (-2.4, -.8, .8, 2.4):
            face.panel(11+u, 14.6, .28, 3.9-abs(u)*.45, STONE, .3)
        face.box(11, 13.5, 9.4, .7, .9, STONE, .35)
    for i, u in enumerate((-3, -1, 1, 3)):
        pane = ROOM if i in (1,) else GLASS
        face.arch(11+u, 9.9, 1.25, 3.1, pane, .24, 5 if m.detail else 2)
    for i, u in enumerate((-2.6, 0, 2.6)):
        face.arch(11+u, 6.6, 1.6, 2.7, ROOM if i == 1 else GLASS, .24, 5 if m.detail else 2)
    gable(m, face, 11, 19.6, 11.6, 5, 7, False)
    figure(m, face, 11, 24.7, 2.9, False)
    # Returns of the bay, seen between the wings.
    for a, b in (((11, -12.5), (11, -5)), ((-11, -5), (-11, -12.5))):
        side = m.wall(a, b)
        bands(m, side, 0, 7.5, COURSES)
        for z, h in ((1.7, 2.7), (7, 2.7), (12.6, 3.)):
            bays(m, side, 1.2, 6.3, 2, z, 1.1, h)
        side.panel(3.75, 19.1, 7.5, 1.3, STONE, .14)
    for x in (-8.4, 8.4):
        turret(m, x, -9.9, 19.4, 5.2, 20.6, 1.95, 3.5)
    porch(m, 0, -14.75, 13, 4.5, 5.6, False)


def tower(m):
    """100 ft square stage, then two octagons and a ribbed dome to 160 ft."""
    cx, cy = 0, 1.6
    base = rectangle(cx, cy, 13.4, 13.4)
    m.prism(base, 16.5, 30.5, BASALT, FLAT)
    for face in m.walls(base):
        s = face.length/2
        for z in ((20.8, 22.4, 24, 25.6, 27.2, 28.8) if m.detail else (22.4, 25.6, 28.8)):
            face.panel(s, z, face.length, .38, TRIM, .05)
        for u in (-3.6, 3.6):
            face.panel(s+u, 24.5, .75, 2.5, GLASS, .1)
    parapet(m, base, 30.5, 1.3)
    for dx in (-1, 1):
        for dy in (-1, 1):
            x, y = cx+dx*5.75, cy+dy*5.75
            m.column(x, y, 30.5, 1.0, 1.9, STONE, 8 if m.detail else 5)
            if m.detail:
                m.column(x, y, 32.4, .55, 2.2, GLASS, 6, cap=False)
                for i in range(6):
                    a = tau*i/6
                    m.column(x+.78*cos(a), y+.78*sin(a), 32.4, .15, 2.2, STONE, 3, cap=False)
                m.column(x, y, 34.6, 1.1, .3, STONE, 8)
            else:
                m.column(x, y, 32.4, .8, 2.5, STONE, 5, cap=False)
            m.lathe(x, y, [(1.0, 34.9), (.9, 35.6), (.0, 36.5)], DOME, 8 if m.detail else 5)
            finial(m, x, y, 36.3, 1.2)
    for z0, z1, r0, r1, turret_h in ((30.5, 38.4, 5.75, 5.35, 3.6), (38.4, 44.2, 4.35, 3.85, 3.0)):
        a, b = circle(cx, cy, r0, 8, pi/8), circle(cx, cy, r1, 8, pi/8)
        m.prism(a, z0, z1, BASALT, FLAT, roof=b)
        mid = circle(cx, cy, r0+.03, 8, pi/8)
        for i, face in enumerate(m.walls(mid)):
            w, s = face.length, face.length/2
            h = z1-z0
            if m.detail:
                for k in (.2, .4, .6, .8):
                    face.panel(s, z0+h*k, w*.985, .25, TRIM, .02)
                face.arch(s, z0+h*.28, w*.62, h*.58, STONE, .07, 6)
                for u in (-1, 1):
                    face.arch(s+u*w*.135, z0+h*.32, w*.2, h*.42, GLASS, .13, 4)
            else:
                face.panel(s, z0+h*.28, w*.58, h*.54, STONE, .05)
                face.panel(s, z0+h*.32, w*.4, h*.42, GLASS, .1)
        parapet(m, circle(cx, cy, r1+.12, 8, pi/8), z1, .95)
        for x, y in circle(cx, cy, r1+.12, 8, pi/8):
            pinnacle(m, x, y, z1-.4, .45 if r1 > 5 else .37, turret_h)
    n = 16 if m.detail else 8
    m.column(cx, cy, 44.2, 3.25, 1.15, STONE, n, 3.15, cap=False)
    m.lathe(cx, cy, [(3.15, 45.35), (3.02, 46.3), (2.5, 47.5), (1.5, 48.4), (.0, 48.8)]
            if m.detail else [(3.15, 45.35), (2.6, 47.4), (.0, 48.8)], DOME, n)
    # Weather vane finial, estimated above the published 160 ft crown.
    m.column(cx, cy, 48.6, .3, 3.3, STONE, 5, .06)
    if m.detail:
        m.ellipsoid(cx, cy, 49.6, .5, .5, .35, STONE, 8, 4)
    m.box(cx+.5, cy, 51.3, 1.25, .1, .4, IRON)


def rear(m):
    """East and north sides. Plainer bays with the same courses."""
    for a, b, n in (((24, 9), (-24, 9), 12), ((-24, 11), (-42, 11), 5), ((42, 21), (24, 21), 5),
                    ((-42, 11), (-42, -15), 7)):
        face = m.wall(a, b)
        w = hypot(b[0]-a[0], b[1]-a[1])
        bands(m, face, 0, w, (4.95, 10.35, 15.7))
        for z in (1.2, 6.8, 12.3):
            bays(m, face, .8, w-.8, n, z, 1.35, 3, z > 10)
        top = 16.5 if n == 12 else 19.2
        face.panel(w/2, top-.4, w, 1.3, STONE, .14)
    for a, b in (((24, 21), (24, 9)), ((24, -5), (24, -15)), ((-24, -15), (-24, -5))):
        face = m.wall(a, b)
        bands(m, face, 0, face.length, COURSES)
        for z in (1.2, 6.8, 12.3):
            bays(m, face, .8, face.length-.8, 3, z, 1.35, 3)
        face.panel(face.length/2, 18.8, face.length, 1.3, STONE, .14)
    # Gable on the north return.
    face = m.wall((-42, 11), (-42, -15))
    gable(m, face, 13, 19.2, 8, 4.6, 8)


def grounds(m):
    for x, y, h in ((-20, -11.5, 12), (-14.5, -13, 10), (14.5, -12.5, 11), (20, -11, 13)):
        m.tree(x, y, 0, h, "palm")
    for x in (-3.6, 3.6):
        m.light(x, -17.6, 3, 5, "ffc583")


def build(m):
    ranges(m)
    west_front(m)
    south_front(m)
    center(m)
    tower(m)
    rear(m)
    for x, y in ((26.75, -12.25), (39.25, -12.25), (39.25, 18.25),
                 (-26.75, -12.25), (-39.25, -12.25), (-39.25, 8.25)):
        turret(m, x, y, 19)
    grounds(m)
