"""The former DiLido at 1 Lincoln Road. Two high wings, a drum and beach lanais."""
from math import atan2, cos, hypot, pi, sin, tau
from art import circle, glass, metal, pavers, rectangle, turf, warm, washed, water

SITE = [(-86.2, -30.8), (-85.2, -34.6), (-81.6, -37.2), (-31.2, -37.2), (-31.2, -27.4),
        (-23.7, -27.9), (2.4, -29.2), (2.4, -35.1), (14.2, -35.8), (14.2, -38), (51.8, -38), (51.8, -36.2), (79, -36.2), (80, -16.5), (85.4, -9), (86.4, 0),
        (85.4, 9), (80, 15), (79.2, 33.6), (-66, 33.6), (-69.2, 11.8), (-79.9, 11.8)]
HOTEL = [(-85.2, -31), (-84.2, -34.3), (-81.3, -36.3), (-31.8, -36.3), (-31.8, -26),
         (-23.7, -27.4), (-7.8, -27.4), (3, -28.6), (3, -34), (14.5, -34.6), (14.5, -35.2), (77, -35.2), (79, -16), (84.4, -8.6), (85.3, 0),
         (84.4, 8.6), (79, 14.5), (77, 32.7), (-65.2, 32.2), (-67.8, 12), (-79, 10.5)]
PLACE = dict(name="The Ritz-Carlton, South Beach", at=[-80.129, 25.7912],
             group="attraction", angle=1.2, view=[-8, -4, 14, 18.32, 58, 32],
             detail=54, replace=[HOTEL], lot=dict(ground=SITE, surface="plaza"))

WHITE = washed("f1eee6")
STUCCO = "ece8de"
SHADE = "d5d0c4"
ROOF = "ded6c0"
GLASS = glass("2b343d")
SMOKE = glass("353a40")
ROOM = warm("8d8069")
RAIL = metal("c5cbcd")
GREY = metal("8d9397")
AWNING = "d9dcdb"
STONE = pavers("d8cbb1")

ROOF_Z = 39.2
DECK = 5.2
LANAI = 14.8


def occupied(*key):
    n = 17
    for k in key:
        n = (n*31+int(k)*7+11) % 9973
    return n*37 % 100 < 21


def inset(ring, d):
    """Move each side of a convex counterclockwise ring inward."""
    out = []
    for i, p in enumerate(ring):
        a, b = ring[i-1], ring[(i+1) % len(ring)]
        u = (p[0]-a[0], p[1]-a[1])
        v = (b[0]-p[0], b[1]-p[1])
        lu, lv = hypot(*u), hypot(*v)
        n, k = (-u[1]/lu, u[0]/lu), (-v[1]/lv, v[0]/lv)
        s = d/(1+n[0]*k[0]+n[1]*k[1])
        out.append((p[0]+(n[0]+k[0])*s, p[1]+(n[1]+k[1])*s))
    return out


def curb(m, ring, z, h, t=.35, tint=STUCCO):
    """A parapet that keeps its open roof."""
    inner = inset(ring, t)
    m.sides(ring, z, ring, z+h, tint)
    m.sides(inner[::-1], z, inner[::-1], z+h, tint)
    m.cap(ring, z+h, tint, [inner[::-1]])


def slab(m, ring, z, h=.32, tint=WHITE, top=None):
    m.prism(ring, z, z+h, tint, cap=top or tint, bottom=True)


def punched(m, face, floors, spots, w, h, key):
    for f, z in enumerate(floors):
        for i, s in enumerate(spots):
            face.panel(s, z, w, h, ROOM if occupied(key, f, i) else GLASS, .06)
            if m.detail:
                face.panel(s-w*.24, z, .09, h, STUCCO, .1)
                face.panel(s, z-.17, w+.24, .15, SHADE, .11)


def ribbon(m, face, z, h, key, bay=3.6, lines=3, s0=0, s1=None):
    """Dark strip glazing with a few separate occupied rooms."""
    s1 = face.length if s1 is None else s1
    width = s1-s0
    face.panel((s0+s1)/2, z, width, h, SMOKE, .05)
    n = max(1, round(width/bay))
    for i in range(n):
        if occupied(key, i):
            face.panel(s0+(i+.5)*width/n, z+.12, width/n*.72, h-.24, ROOM, .1)
    if m.detail:
        for j in range(1, lines+1):
            face.panel((s0+s1)/2, z+h*j/(lines+1), width, .09, STUCCO, .15)


def rails(m, points, z):
    if m.detail:
        for h in (.38, .72, 1.06):
            for a, b in zip(points, points[1:]):
                m.wire((*a, z+h), (*b, z+h), .028, RAIL)


# Collins and Lincoln corner --------------------------------------------------

PODIUM = [(-79, 10.5), (-85.3, -31), (-85.1, -32.9), (-84.3, -34.6), (-83, -35.8),
          (-81.2, -36.3), (-31.8, -36.3), (-31.8, -14.5), (-40.2, -14.5), (-40.2, 10.5)]


def podium(m):
    m.prism(PODIUM, 0, 13.1, WHITE, cap=ROOF)
    front = PODIUM[:7]
    outer = [(-80.2, 10.5), (-86, -31), (-85.8, -33.2), (-84.8, -35.2), (-83.2, -36.6),
             (-81.2, -37.1), (-31.8, -37.1)]
    for z, h in ((3.65, .3), (6.25, .3), (11.5, .32)):
        slab(m, outer+front[::-1], z, h)
    for j, (a, b) in enumerate(zip(front, front[1:])):
        face = m.wall(a, b)
        s, long = face.length/2, face.length > 5
        w = face.length
        face.panel(s, .45, w-(.8 if long else 0), 2.95, GLASS, .05)
        face.panel(s, 6.55, w, 1.42, SMOKE, .05)
        face.panel(s, 10.06, w, 1.44, SMOKE, .05)
        n = round(w/1.72) if long else 1
        for i in range(n):
            t = (i+.5)*w/n
            if long and i % 3 == 1 and occupied(j, i, 5):
                face.panel(t, .5, w/n*.86, 2.8, ROOM, .09)
            if m.detail or i % 3 == 0:
                face.box(t, 6.55, .15, .74, 4.95, STUCCO, .39, top=False)
            if m.detail and long:
                face.panel(t, .45, .1, 2.95, STUCCO, .12)
        if m.detail:
            for z in (6.98, 7.42, 7.92, 9.98, 10.45, 10.93):
                face.box(s, z, w, .52, .09, STUCCO, .3)
    # The screen turns the corner beside the entrance court.
    side = m.wall((-31.8, -36.3), (-31.8, -27))
    side.panel(1.9, 6.55, 3.8, 4.95, SMOKE, .05)
    side.panel(4.6, .45, 7.4, 2.95, GLASS, .05)
    for i in range(4):
        side.box(.1+i*1.23, 6.55, .15, .74, 4.95, STUCCO, .39, top=False)
    if m.detail:
        for z in (6.55, 7.92, 9.98, 11.42):
            side.box(1.9, z, 3.9, .7, .12, STUCCO, .37)
        for s in (.95, 2.8, 4.6, 6.4, 8.25):
            side.panel(s, .45, .1, 2.95, STUCCO, .12)
    # Lower glazed lobby roof, the plain block beside it and the link to the wing.
    m.prism([(-40.2, -10.6), (-20, -10.6), (-20, 12), (-40.2, 12)], 0, 8.1, WHITE, cap=ROOF)
    skylight = [(-39.4, -9.9), (-28.4, -9.9), (-28.4, 9.9), (-39.4, 9.9)]
    m.prism(skylight, 8.1, 10.7, glass("a7b2b4"),
            roof=[(-34.1, -4.2), (-33.7, -4.2), (-33.7, 4.2), (-34.1, 4.2)])
    m.prism([(-40.8, -14.7), (-27.3, -14.7), (-27.3, -10.6), (-40.8, -10.6)], 0, 16.8, STUCCO, cap=ROOF)
    m.prism([(-31.8, -26), (-23, -26), (-23, -14.7), (-31.8, -14.7)], 0, 12.4, WHITE, cap=ROOF)
    if m.detail:
        for x, y in ((-76, 4), (-76.6, -9), (-73, -30), (-63, -10), (-55, -27), (-46, -28), (-45, -8)):
            m.box(x, y, 13.1, 2.2, 1.5, .85, GREY, bottom=False)


# High wings ------------------------------------------------------------------

N_ROOF = [(-67.1, 12.2), (1, 11.5), (1, 31.9), (-64.7, 31.9)]
N_LOW = [(-67.2, 12.7), (1.2, 12.7), (1.2, 32), (-64.6, 32)]
E_ROOF = [(.6, 10.1), (17.4, 10.1), (17.4, 32.5), (.6, 32.5)]
E_LOW = [(.6, 11.7), (15.7, 11.7), (15.7, 32.3), (.6, 32.3)]
S_ROOF = [(-25.8, -35), (-10.6, -35), (-8.7, -34.2), (-7.5, -32.6), (-6.9, -30.5),
          (-.2, 11.7), (-20.7, 11.7), (-26, -17), (-25.4, -21.5)]
S_LOW = [(-25.5, -34.5), (-8.5, -34.5), (-8.5, -30.5), (-1.9, 12.8), (-19.5, 12.8), (-24.8, -17)]
UPPER = (28.4, 31.9, 35.4)


def tip(m, face, key):
    """Seven rows and four bays in a deep white frame."""
    w, n, step = face.length, 4, 22.5/7
    for f in range(7):
        z = 7.9+f*step
        face.box(w/2, z-.12, w, .95, .24, WHITE, .45)
        for i in range(n):
            t = (i+.5)*w/n
            face.panel(t, z+.12, w/n, 1.15, STUCCO, .34)
            if f < 6:
                face.panel(t, z+1.27, w/n-.25, step-1.4, ROOM if occupied(key, f, i) else GLASS, .08)
                if m.detail:
                    face.panel(t+w/n*.26, z+1.27, .1, step-1.4, STUCCO, .13)
                    face.panel(t+w/n*.38, z+2.15, w/n*.24, .08, STUCCO, .13)
            elif m.detail:
                for h in (1.55, 1.92, 2.29):
                    face.panel(t, z+h, w/n-.25, .055, RAIL, .34)
    face.box(w/2, 30.28, w, .95, .3, WHITE, .45)
    for i in range(n+1):
        face.box(min(max(i*w/n, .15), w-.15), 7.9, .3, .95, 22.4, WHITE, .45, top=False)


def crown(m, ring, z, low):
    slab(m, ring, z-.3, .3, WHITE, ROOF)
    curb(m, inset(ring, 1.7), z, 1.35)


def north(m):
    m.prism(N_LOW, 0, 28.4, WHITE, cap=False)
    top = inset(N_ROOF, .45)
    m.prism(top, 28.4, ROOF_Z-.3, STUCCO, cap=False)
    slab(m, [(-53.2, 11.6), (-19, 11.3), (-19, 13), (-53.2, 13)], 28.1, .3)
    crown(m, N_ROOF, ROOF_Z, 28.4)
    south, _, back, west = m.walls(top)
    for f, z in enumerate(UPPER):
        ribbon(m, south, z+.3, 2.75, 30+f, s0=13.8, s1=48)
        ribbon(m, back, z+.3, 2.5, 40+f, 4.1, 2, .5, 53)
        if f:
            ribbon(m, west, z+.3, 2.9, 50+f)
            ribbon(m, south, z+.3, 2.9, 53+f, s0=0, s1=6.6)
            slab(m, [(-67.1, 12.1), (-60, 12.1), (-60, 13), (-66.2, 13), (-64, 31.1), (-60, 31.1),
                     (-60, 32), (-64.7, 32)], z-.14, .28)
        if m.detail or f == 1:
            slab(m, [(-53.2, 11.65), (-19, 11.4), (-19, 12.2), (-53.2, 12.2)], z+3.15, .25)
    s, _, b, w = m.walls(N_LOW)
    punched(m, s, [14.7, 17.9, 21.1, 24.4], [16+i*3.95 for i in range(8)], 1.95, 1.5, 1)
    punched(m, b, [9.1+3.2*i for i in range(6)], [3+i*4.25 for i in range(12)], 1.9, 1.45, 2)
    tip(m, w, 3)
    w.panel(w.length/2, .6, w.length-1.4, 2.8, GLASS, .06)
    w.panel(w.length/2, 4.3, w.length-1.4, 2.4, SMOKE, .06)
    # Stairs rise beyond the roof on both flanks. The mounted panel stays blank.
    m.box(-56.7, 15.4, 0, 6.8, 6.9, 42.3, WHITE, top=ROOF, bottom=False)
    m.box(-56.6, 28.7, 0, 6.8, 7, 42.3, WHITE, top=ROOF, bottom=False)
    s.panel(3.7, 25.2, 5.7, 4.7, WHITE, .75)
    s.box(3.7, 25.2, 5.7, .3, 4.7, WHITE, .5)


def east_end(m):
    """The ocean end has corner windows and deep wraparound balconies."""
    m.prism(E_LOW, 0, ROOF_Z-.3, WHITE, cap=False)
    crown(m, E_ROOF, ROOF_Z, 31.9)
    s, e, b, _ = m.walls(E_LOW)
    floors = [9.2+3.2*i for i in range(6)]
    punched(m, s, floors, [3.4, 7.3, 11], 1.9, 1.5, 11)
    punched(m, e, floors, [6.4, 10.2, 13.9, 17.6], 1.9, 1.5, 12)
    punched(m, b, floors[2:], [3, 7, 11], 1.8, 1.4, 13)
    for f, z in enumerate(floors):
        paint = ROOM if occupied(14, f) else GLASS
        s.panel(14.15, z, 1.9, 1.7, paint, .06)
        e.panel(.95, z, 1.9, 1.7, paint, .06)
        if m.detail:
            slab(m, [(13.9, 11.05), (16.35, 11.05), (16.35, 13.7), (15.7, 13.7), (15.7, 11.7), (13.9, 11.7)],
                 z+1.72, .16)
    for f, z in enumerate((31.6, 35.1)):
        slab(m, [(2.2, 10.2), (17.3, 10.2), (17.3, 32.3), (15.6, 32.3), (15.6, 11.8), (2.2, 11.8)], z, .32)
        ribbon(m, s, z+.32, 3.1, 60+f, 3.7, 2, 1.5)
        ribbon(m, e, z+.32, 3.1, 64+f, 3.4, 2, 0, 20)
        rails(m, [(2.2, 10.3), (17.2, 10.3), (17.2, 32.2)], z+.32)
        if m.detail:
            for y in (17, 22.1, 27.2):
                m.box(16.45, y, z+.32, 1.5, .14, 2.05, STUCCO, bottom=False)
    # The single projecting loggia on the pool side.
    m.box(16.6, 18, 27.8, 1.8, 5.6, .25, WHITE)
    m.box(16.6, 18, 31, 1.8, 5.6, .25, WHITE)
    for y in (15.3, 20.7):
        m.box(16.6, y, 28.05, 1.8, .22, 2.95, WHITE, bottom=False)
    m.box(7, 29.2, ROOF_Z, 13, 6.4, 4.6, STUCCO, top=ROOF, bottom=False)
    curb(m, rectangle(7, 29.2, 13, 6.4), ROOF_Z+4.6, 1.05, .25)


def lincoln(m):
    m.prism(S_LOW, 7.9, 28.4, WHITE, cap=False, bottom=True)
    # The lobby is behind a two-storey entrance court and its square columns.
    m.prism([(-23.7, -27.4), (-7.8, -27.4), (-1.9, 12.8), (-19.5, 12.8)], 0, 7.9, STUCCO, cap=False)
    lobby = m.wall((-23.7, -27.4), (-7.8, -27.4))
    lobby.panel(9, .15, 11, 2.9, GLASS, .06)
    lobby.panel(9, .25, 3.5, 2.7, warm("a18e6d"), .1)
    lobby.panel(8.1, 4.45, 15.4, 2.55, SMOKE, .06)
    lobby.panel(12, 4.55, 2.8, 2.35, ROOM, .1)
    if m.detail:
        for z in (5.05, 5.7, 6.35):
            lobby.panel(8.1, z, 15.4, .1, WHITE, .14)
        for x in (4.6, 7.2, 10.8, 13.4):
            lobby.panel(x, .15, .1, 2.9, WHITE, .14)
    for x in (-24.6, -19.3, -14, -9.2):
        m.box(x, -33.9, 0, .95, .95, 7.9, WHITE, top=False, bottom=False)
    for x in (-24.6, -9.2):
        m.box(x, -27.95, 0, .95, .95, 7.9, WHITE, top=False, bottom=False)
    m.box(-15.3, -34.75, 6.75, 7.4, .22, 1.15, WHITE)
    m.light(-16, -31, 5.6, 9, "ffd7a0")
    wall = [(-25.2, -34.4), (-10.8, -34.4), (-9.3, -33.7), (-8.4, -32.3), (-8.2, -30.5),
            (-1.5, 11.7), (-20.3, 11.7), (-25.6, -17), (-25, -21.5)]
    m.prism(wall, 28.4, ROOF_Z-.3, STUCCO, cap=False)
    # The dark inner face projects beyond the plain hotel wall below.
    box = [(-26.7, -20.6), (-24, -20.6), (-18.8, 11.6), (-20.7, 11.6)]
    m.prism(box, 28.1, ROOF_Z-.02, STUCCO, cap=ROOF, bottom=True)
    crown(m, S_ROOF, ROOF_Z, 28.4)
    outer = m.walls(box)[3]
    low = m.walls(S_LOW)
    faces = m.walls(wall)
    for f, z in enumerate(UPPER):
        ribbon(m, outer, z+.3, 2.8, 70+f)
        if m.detail:
            ribbon(m, m.walls(box)[0], z+.3, 2.8, 75+f)
        ribbon(m, faces[4], z+.3, 2.8, 80+f, 3.7, 1, 3)
        slab(m, [(-7, -30.5), (-.4, 11.6), (-1.7, 11.6), (-8.3, -30.5)], z-.15, .3)
        rails(m, [(-7, -30.4), (-.5, 11.5)], z+.15)
        if m.detail:
            for i in range(1, 11):
                x, y = faces[4].xy(i*3.8, .6)
                m.box(x, y, z+.15, .13, 1.2, 1.9, STUCCO, faces[4].angle, bottom=False)
        if f:
            for j, face in enumerate(faces[:4]):
                face.panel(face.length/2, z+.3, face.length, 2.9, SMOKE, .05)
                if m.detail:
                    for h in (1.05, 1.8, 2.55):
                        face.panel(face.length/2, z+h, face.length, .09, STUCCO, .13)
            for i in range(4):
                if occupied(87, f, i):
                    faces[0].panel(1.8+i*3.6, z+.42, 2.5, 2.66, ROOM, .1)
            slab(m, [(-25.8, -35), (-10.6, -35), (-8.7, -34.2), (-7.5, -32.6), (-6.9, -30.5),
                     (-8.2, -30.5), (-8.4, -32.3), (-9.3, -33.7), (-10.8, -34.4), (-25.8, -34.4)], z-.14, .28)
    tip(m, low[0], 4)
    punched(m, low[4], [14.7, 17.9, 21.1, 24.4], [2.4+i*3.75 for i in range(8)], 1.95, 1.5, 5)
    punched(m, low[2], [19.2, 22.4, 25.4], [5+i*3.78 for i in range(10)], 1.95, 1.4, 6)
    m.box(-22.5, -23.8, 0, 6.6, 8.1, 42.3, WHITE, -.05, top=ROOF, bottom=False)
    m.box(-25.95, -31.3, 24.9, .35, 5.4, 4.8, WHITE)


def drum(m):
    x, y, r, z, h = -10, 18.6, 11.1, ROOF_Z, 7
    n = 36
    ring = circle(x, y, r, n)
    m.sides(ring, z, ring, z+h, metal("a3a7a7"))
    inner = circle(x, y, r-.4, n)
    m.sides(inner[::-1], z, inner[::-1], z+h, GREY)
    m.cap(ring, z+h, WHITE, [inner[::-1]])
    # The western segment stays open above its cooling equipment.
    lid = [p for p in inner if p[0] > -15.1]
    lid.sort(key=lambda p: atan2(p[1]-y, p[0]-x))
    m.prism(lid, z+h-.7, z+h-.35, STUCCO, cap=ROOF, bottom=True)
    for i in range(18):
        a = tau*i/18
        px, py = x+cos(a)*(r+.1), y+sin(a)*(r+.1)
        m.box(px, py, z, .34, .24, h+.1, WHITE, a, bottom=False)
    if m.detail:
        for j in range(1, 5):
            m.edge(circle(x, y, r+.04, n), z+j*1.4, .05, STUCCO, 3)
        m.box(-17.6, 18.6, z, 4.2, 9.4, 3.2, GREY, bottom=False)
        for v in (16.4, 20.8):
            m.column(-17.6, v, z+3.2, 1.75, .5, metal("5d6569"), 12)


def plant(m):
    """Rooftop ducts, small units and stair masts, placed from the laser returns."""
    for x, y, w, d, h in ((-32, 17.8, 5, 2, 1.8), (-12.4, -6.4, 4, 2.6, 1.8), (-17, -10, 1, 25, .9),
                          (-37, 19, 23, .9, .8), (-46, 22.5, .9, 6, .9)):
        a = -.158 if d > 20 else 0
        m.box(x, y, ROOF_Z, w, d, h, GREY, a, bottom=False)
    if m.detail:
        for x, y in ((-42, 25), (-27, 24), (-20, 28), (-15.5, 0), (-10, -20), (-14, -27), (8, 18), (11, 22)):
            m.box(x, y, ROOF_Z, 1.8, 1.4, .95, GREY, bottom=False)


# Pool side -------------------------------------------------------------------

def edge_x(y):
    return -1.9+.158*y


def terraces(m):
    """Rooms step down from the southern wing toward the pool."""
    lo, hi = -21.5, 11.7

    def step(a, b):
        return [(edge_x(lo)+a, lo), (edge_x(lo)+b, lo), (edge_x(hi)+b, hi), (edge_x(hi)+a, hi)]

    tops = (17.4, 14.5, 11.5)
    outs = (4.4, 6.9, 9.4)
    m.prism(step(-1.5, 24), 0, 8.4, WHITE, cap=STONE)
    start = -1.5
    for level, (z, out) in enumerate(zip(tops, outs)):
        ring = step(start, out)
        base = 8.4 if level == 2 else tops[level+1]
        m.prism(ring, 8.4, z, WHITE, cap=STONE)
        face = m.walls(ring)[1]
        n = 9
        w = face.length/n
        for i in range(n):
            s = (i+.5)*w
            face.panel(s, base+.1, w-.5, 2.15, ROOM if occupied(20, level, i) else GLASS, .06)
            p, q = s-w/2+.18, s+w/2-.18
            m.quad(face.pt(p, base+2.05, 1.45), face.pt(q, base+2.05, 1.45),
                   face.pt(q, base+2.8, .08), face.pt(p, base+2.8, .08), AWNING)
            if m.detail:
                face.box(s-w/2, base, .16, 1.9, 1.5, WHITE, .95)
        start = out
    face = m.walls(step(0, 9.4))[1]
    if m.detail:
        for i in range(10):
            face.box(i*face.length/9, 8.4, .2, 6.6, 1.5, WHITE, 3.4)
    front = m.walls(step(0, 24))[1]
    front.panel(front.length/2, 5.35, front.length-1, 2.5, SMOKE, .06)
    for i in range(7):
        if occupied(22, i):
            front.panel(2.4+i*4.75, 5.4, 3.1, 2.35, ROOM, .1)
    for i in range(0, 9, 1 if m.detail else 2):
        front.box(.4+i*(front.length-.8)/8, DECK, .42, .42, 3.2, WHITE, .5, top=False)
    rails(m, [front.xy(0, -.1), front.xy(front.length, -.1)], 8.4)


def links(m):
    m.prism([(-7.8, -33.3), (14.6, -34.6), (14.6, -21.4), (-5.4, -21.4)], 3.6, 12.4, WHITE, cap=STONE, bottom=True)
    # Ground floor steps back beside the entrance drive.
    m.prism([(-7.8, -27.4), (3, -28.6), (3, -34), (14.6, -34.6), (14.6, -21.4), (-5.4, -21.4)], 0, 3.6, WHITE, cap=False)
    m.wall((-7.8, -27.4), (3, -28.6)).panel(5.4, .15, 9.6, 2.9, GLASS, .06)
    face = m.wall((-7.8, -33.3), (14.6, -34.6))
    face.panel(11.2, 5, 21, 3.7, SMOKE, .06)
    for i in range(6):
        if occupied(24, i):
            face.panel(2.5+i*3.5, 5.1, 2.9, 3.5, ROOM, .1)
    face.panel(16.6, .4, 9.8, 2.6, GLASS, .06)
    if m.detail:
        for z in (5.7, 6.45, 7.2, 7.95):
            face.panel(11.2, z, 21, .13, WHITE, .16)
    slab(m, [(-7.8, -34.2), (14.6, -35.4), (14.6, -34.6), (-7.8, -33.3)], 3.55, .28)
    m.prism([(7, -29.8), (13.6, -30.8), (14.7, -22), (8.2, -20.8)], 12.4, 17.4, WHITE, cap=ROOF)
    curb(m, [(7, -29.8), (13.6, -30.8), (14.7, -22), (8.2, -20.8)], 17.4, 1.5, .3)
    m.prism([(15.6, 21), (25.5, 21), (25.5, 32.4), (15.6, 32.4)], 0, LANAI, WHITE, cap=ROOF)
    m.box(21.7, 26.5, LANAI, 8.4, 5.8, 6.5, WHITE, top=ROOF, bottom=False)
    curb(m, rectangle(21.7, 26.5, 8.4, 5.8), LANAI+6.5, 1.1, .3)


def lanai(m, back, ring, end, court, key):
    """One three-storey beach wing. Court is the glazed wall behind its balconies."""
    m.prism(ring, 0, LANAI, WHITE, cap=ROOF)
    m.prism(end, 0, LANAI, WHITE, cap=ROOF)
    curb(m, inset(end, .9), LANAI, 1.1, .3)
    face = m.wall(*court)
    n, depth = 8, 3.1
    w = face.length/n
    for f in range(3):
        z = DECK+.05+f*3.12
        for i in range(n):
            face.panel((i+.5)*w, z+.05, w-.3, 2.5, ROOM if occupied(key, f, i) else GLASS, .06)
            if m.detail:
                face.panel((i+.36)*w, z+.05, .1, 2.5, WHITE, .11)
        if f:
            face.box(face.length/2, z-.22, face.length, depth, .26, WHITE, depth/2)
            rails(m, [face.xy(0, depth), face.xy(face.length, depth)], z)
        for i in range(n+1):
            if m.detail or f == 2 and i % 2 == 0:
                face.box(min(max(i*w, .1), face.length-.1), z, .2, depth-.7, 2 if f else 1.9, WHITE, depth/2-.3)
    # Folded fabric canopies cover the top balconies.
    for i in range(n):
        a, b, c = i*w+.12, (i+.5)*w, (i+1)*w-.12
        lo, hi = LANAI-.35, LANAI+.5
        for p, q, u, v in ((a, b, lo, hi), (b, c, hi, lo)):
            m.quad(face.pt(p, u, depth), face.pt(q, v, depth), face.pt(q, v+.1, .1), face.pt(p, u+.1, .1), AWNING)
            if m.detail:
                m.quad(face.pt(q, v-.05, depth), face.pt(p, u-.05, depth), face.pt(p, u+.05, .1), face.pt(q, v+.05, .1), AWNING)
    face.box(face.length/2, LANAI, face.length, .3, 1, STUCCO, -.3)
    out = m.wall(*back)
    spots = [3+i*(out.length-6)/12 for i in range(13)]
    punched(m, out, [6.1, 9.2, 12.2], spots, 2.2, 1.45, key+1)


def court(m):
    deck = [(14, -35.2), (77, -35.2), (79, -16), (82.6, -11.5), (84.6, -6), (85.3, 0),
            (84.6, 6), (82.6, 11.5), (79, 15), (77, 32.6), (15.6, 32.6)]
    m.prism(deck, 0, DECK, STUCCO, cap=STONE)
    rails(m, deck[2:9], DECK)
    m.box(33, -36.4, 0, 37, 2.4, DECK, STUCCO, top=turf("6f8a55"), bottom=False)
    for i in range(7):
        m.box(17.5+i*5.2, -37.65, 1, 3.1, .08, 2.7, SMOKE, top=False, bottom=False)
    lanai(m, ((76, 32.7), (25, 32.7)), [(25, 21), (62, 21), (62, 32.7), (25, 32.7)],
          [(61.5, 14), (77.3, 13.8), (78, 19), (75.7, 32.7), (61.5, 32.7)], ((25.5, 21), (61.5, 21)), 90)
    lanai(m, ((15, -35.2), (76, -35.2)), [(14.5, -35.2), (62, -35.2), (62, -23.5), (14.5, -23.5)],
          [(61.8, -35.2), (76.9, -35.2), (78.2, -20), (77.4, -16), (61.8, -16)], ((61.8, -23.5), (17.5, -23.5)), 94)
    pool = [(31, -5.5), (39.7, -5.5), (39.7, -9.6), (48.7, -9.6), (48.7, -5.5), (57.2, -5.5), (58.3, -4),
            (58.3, 1.1), (57.2, 2.5), (48.7, 2.5), (48.7, 7), (39.7, 7), (39.7, 2.5), (31, 2.5), (30, 1.1), (30, -4)]
    wide = [(30.6, -6), (39.2, -6), (39.2, -10.1), (49.2, -10.1), (49.2, -6), (57.5, -6), (58.8, -4.2),
            (58.8, 1.3), (57.5, 3), (49.2, 3), (49.2, 7.5), (39.2, 7.5), (39.2, 3), (30.6, 3), (29.5, 1.3), (29.5, -4.2)]
    m.prism(wide, DECK, DECK+.1, "315f9b")
    m.cap(pool, DECK+.17, water("58b8c8"))
    for x, y, w, d in ((35, 14.6, 17, 4), (54.6, 13.5, 11, 5), (30, -17.3, 13, 4), (53.5, -17, 13, 4.4)):
        m.box(x, y, DECK, w, d, .4, STUCCO, top=turf("64834d"), bottom=False)
    for i, (x, y) in enumerate(((28, 14.6), (34.6, 14.8), (53, 14.6), (59.4, 13), (26, -17), (33.6, -17.5),
                                (52.7, -17.5), (59, -16.5))):
        m.tree(x, y, DECK+.35, 7.4+i % 3*.8, "palm")
    if m.detail:
        for x in (32, 36.6, 52, 56.6, 64, 68.4, 72.8):
            for y in (-8.7, 5.8) if x < 60 else (-7, -1, 5):
                m.column(x, y, DECK, .07, 2.3, WHITE, 4, cap=False)
                m.column(x, y, DECK+2.2, 1.45, .55, "f2efe8", 6, .05, cap=False)
                for t in (-1, 1):
                    m.box(x+.1, y+t*.85, DECK+.18, 1.9, .65, .22, "aeb0ae", bottom=False)


def build(m):
    podium(m)
    north(m)
    east_end(m)
    lincoln(m)
    drum(m)
    plant(m)
    terraces(m)
    links(m)
    court(m)
