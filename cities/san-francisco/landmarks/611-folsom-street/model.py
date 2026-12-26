"""611 Folsom Street, a telephone exchange clad in aluminium panels.

Original geometry in local metres. +X faces Second Street, +Y faces Folsom.
Heights are above 17.2 m NAVD88. See source.json for the measured values.
"""
from math import hypot

from art import glass, metal, rectangle, warm, window

PLACE = dict(
    name="611 Folsom Street", at=[-122.3965109, 37.7849530], angle=44.9,
    group="building", order=80, view=[0, 0, 23, 18.15, 56, -72], detail=54,
    replace=[[[-20.8, -28.7], [20.8, -28.7], [20.8, 28.7], [-20.8, 28.7]]],
)

X, Y = 20.4, 28.3                       # half width and half length
BAY = 4.0                               # ten bays by fourteen
SILL, ROW, OPEN = 3.15, 2.673, 1.76     # seventeen rows, two to each storey
SOFFIT, PORTAL, HEAD = 3.05, 5.0, 47.7
ROOF, RIM = 48.55, 50.4

WALL, PIER, JOINT = "b0ada7", "bebcb7", "918e89"
TONES = [None, "a6a29b", "b9b6af", None, "9f9b95", "aca69c"]
RECESS, LOUVRE, SLAT = "77746f", "4a4a49", "686766"
PANE = [glass("4b5b63"), glass("43525a"), glass("55656a")]
ROOM = [window("6d7a78"), warm("8f8872")]
DECK, CURB, PLANT = "a3a09a", "c2beb6", "b0aeaa"


def ring(sides):
    """Counterclockwise outline. Each side lists (start, end, depth) recesses."""
    path = []
    for (ax, ay), (bx, by), notches in sides:
        n = hypot(bx-ax, by-ay)
        c, s = (bx-ax)/n, (by-ay)/n

        def at(t, d):
            return (ax+t*c-d*s, ay+t*s+d*c)
        path.append((ax, ay))
        for a, b, d in notches:
            path += [at(a, 0), at(a, d), at(b, d), at(b, 0)]
    return path


def outline(north=Y, se=(), ne=(), nw=()):
    return ring([((-X, -Y), (X, -Y), se), ((X, -Y), (X, north), ne),
                 ((X, north), (-X, north), nw), ((-X, north), (-X, -Y), ())])


# Openings, as distances along each facade seen from the street, left to right.
SE_WIN, NE_WIN, NW_WIN = (24.65, 32.15), (40.35, 47.85), (8.65, 16.15)
DOCK, ENTRY = (4.5, 12.3, 4.0), (32.7, 40.0, 3.0)
DEEP = .9


def mix(*v):
    """Stable scatter, identical at both levels of detail."""
    n = 41
    for k in v:
        n = ((n ^ (k+17))*2654435761) & 0xffffffff
        n ^= n >> 13
    return n


def shell(m):
    lower = outline(21.2, [DOCK, ENTRY])
    middle = outline(Y, [DOCK, (*SE_WIN, DEEP), ENTRY], [(*NE_WIN, DEEP)], [(*NW_WIN, DEEP)])
    upper = outline(Y, [(*SE_WIN, DEEP)], [(*NE_WIN, DEEP)], [(*NW_WIN, DEEP)])
    whole = outline()
    m.prism(lower, -3.5, SOFFIT, WALL, cap=False)
    m.prism(middle, SOFFIT, PORTAL, WALL, cap=False)
    m.prism(upper, PORTAL, HEAD, WALL, cap=False)
    m.prism(whole, HEAD, RIM, WALL, cap=False)
    # Arcade ceiling, portal ceilings, then the roof tray inside its parapet.
    m.cap(rectangle(0, (21.2+Y)/2, 2*X, Y-21.2)[::-1], SOFFIT, RECESS)
    for a, b, d in (DOCK, ENTRY):
        m.cap(rectangle((a+b)/2-X, -Y+d/2, b-a, d)[::-1], PORTAL, RECESS)
    inner = rectangle(0, 0, 2*X-2.4, 2*Y-2.4)
    m.cap(whole, RIM, CURB, [inner[::-1]])
    m.sides(inner[::-1], ROOF, inner[::-1], RIM, PIER)
    m.cap(inner, ROOF, DECK)


def openings(m, w, face, span):
    """Two bays of deep openings, one spandrel below each."""
    a, b = span
    mid, wide = (a+b)/2, b-a
    for k in range(18):
        lo = SOFFIT if k == 0 else SILL+(k-1)*ROW+OPEN
        hi = HEAD if k == 17 else SILL+k*ROW
        w.panel(mid, lo, wide, hi-lo, PIER if k % 2 else WALL, 0)
        if k < 17:
            m.quad(w.pt(a, hi), w.pt(b, hi), w.pt(b, hi, -DEEP), w.pt(a, hi, -DEEP), PIER)
        if m.detail and k:
            m.quad(w.pt(a, lo, -DEEP), w.pt(b, lo, -DEEP), w.pt(b, lo), w.pt(a, lo), RECESS)
    for k in range(17):
        for j in range(2):
            n = mix(face, k, j)
            pane = ROOM[(n >> 9) % 2] if n % 100 < 15 else PANE[n % 3]
            w.panel(a+wide*(j+.5)/2, SILL+k*ROW, wide/2-.4, OPEN, pane, -DEEP+.06)
            if m.detail:
                w.panel(a+wide*(j+.5)/2, SILL+k*ROW, .09, OPEN, PIER, -DEEP+.1)
    w.box(mid, SOFFIT, .44, DEEP, HEAD-SOFFIT, PIER, -DEEP/2+.02, False)


def louvre(m, w, s, z, high=OPEN):
    w.panel(s, z, 3.35, high, LOUVRE, .085)
    if m.detail:
        for i in range(1, 5):
            w.panel(s, z+i*high/5-.05, 3.35, .1, SLAT, .115)


def cladding(m, w, face, bays, span, start):
    """Pale piers, a shadow slot under the coping and uneven weathered panels."""
    edge = (w.length-bays*BAY)/2
    skip = [b for b in range(bays) if span and span[0] < edge+(b+.5)*BAY < span[1]]
    for b in range(bays+1):
        s = min(max(edge+b*BAY, .32), w.length-.32)
        if b-1 in skip and b in skip:
            continue
        w.panel(s, start, .5, 48.6-start, PIER, .09)
    for b in range(bays):
        s = edge+(b+.5)*BAY
        w.panel(s, 48.62, 3.3, .36, "3f3f3f", .05)
        if b in skip:
            continue
        for k in range(17):
            z = SILL+k*ROW
            if z < start:
                continue
            if face == 1 and b < 6 and k > 14 or face == 1 and k == 0 and 1 < b < 8:
                louvre(m, w, s, z)
                continue
            tone = TONES[mix(face, b, k, 5) % 6]
            if tone:
                w.panel(s, z, 3.4, OPEN, tone, .03)
    if m.detail:
        stops = [(0, w.length)] if not span else [(0, span[0]), (span[1], w.length)]
        for a, b in stops:
            for k in range(17):
                for z in (SILL+k*ROW, SILL+k*ROW+OPEN):
                    if z > start:
                        w.panel((a+b)/2, z-.03, b-a, .07, JOINT, .055)


def street(m):
    """Folsom arcade, Second Street vents, corner entrance and rear dock."""
    back = m.wall((X, 21.2), (-X, 21.2))
    for b in range(10):
        s = .4+(b+.5)*BAY
        back.panel(s, -1.0, 3.5, 3.5, ROOM[1] if b in (2, 3, 7) else PANE[b % 3], .06)
        if m.detail:
            back.panel(s, -1.0, .1, 3.5, PIER, .1)
            back.panel(s, 1.35, 3.5, .1, PIER, .1)
    for x in (-19.9, -12, -4, 4, 12, 19.9):
        m.box(x, Y-.5, -3.5, 1, 1, SOFFIT+3.5, PIER, top=False, bottom=False)
    m.light(-6, 25, 2.4, 6, "ffd3a0")
    m.light(10, 25, 2.4, 6, "ffd3a0")

    east = m.wall((X, -Y), (X, Y))
    for b in range(2, 14):
        louvre(m, east, .3+(b+.5)*BAY, .75, 1.35)

    # Entrance: two portals beside the Second Street corner.
    south = m.wall((-X, -Y), (X, -Y))
    a, b, d = ENTRY
    south.box((a+b)/2, -3.5, .6, .8, PORTAL+3.5, PIER, -.4, False)
    south.panel((a+b)/2, .3, b-a-.3, 4.3, PANE[1], -d+.06)
    south.panel((a+b)/2+1.8, .3, 2.6, 2.6, ROOM[1], -d+.1)
    m.light((a+b)/2-X, -Y+1.2, 4.2, 5, "ffd3a0")
    # Two loading doors with a painted steel roller curtain.
    a, b, d = DOCK
    for s in (a+2, b-2):
        south.panel(s, 1.0, 3.3, 3.6, metal("888b8b"), -d+.06)
        if m.detail:
            for i in range(1, 7):
                south.panel(s, 1.0+i*.5, 3.3, .07, "6d7071", -d+.09)


def rooftop(m):
    def block(x0, x1, y0, y1, top, paint, cap, base=ROOF):
        m.box((x0+x1)/2, (y0+y1)/2, base, x1-x0, y1-y0, top-base, paint, top=cap, bottom=False)

    block(5.25, 15.45, 6.2, 15.1, 52.85, PLANT, "aaa7a1")     # stair and lift
    block(1.35, 5.25, 5.6, 7.1, 51.9, PLANT, "c4c5c2")
    block(-1.9, 1.35, 5.6, 6.9, 49.5, CURB, "cbc8c1")         # duct, two legs
    block(-1.9, -.65, -16.8, 5.6, 49.4, CURB, "cbc8c1")
    block(-8.15, 1.85, -21, -16.8, 52.2, PLANT, "d3d5d4")     # pale plant room
    block(1.85, 3.25, -25.1, -16.8, 51.2, PLANT, "c9cbca")
    block(-8.65, -.65, -24.1, -21, 51.6, PLANT, "cfd1d0")
    block(5.45, 12.6, -26.4, -19.15, 51.55, PLANT, "aeaba5")  # antenna room
    for x0 in (3.1, 11.05):                                   # cooling units
        block(x0, x0+4.65, -2.9, 2.85, 54.15, metal("a9aeae"), "8b9192", 49.5)
        block(x0+.3, x0+4.35, -2.6, 2.55, 49.5, "6f7373", False)
        for y in (-1.45, 1.4):
            m.column(x0+2.33, y, 54.15, 1.15, .2, "555c5e", 12 if m.detail else 8)
    m.beam((11.98, -26.2, 51.5), (11.98, -26.2, 57.1), .07, metal("9ea2a3"), 4)
    for x, y in ((5.5, -19.9), (5.5, -23), (5.5, -26), (12.6, -21.9), (12.6, -25.7), (9, -26.5)):
        m.box(x, y, 51.2, .35, .35, 1.9, "d5d5d1", bottom=False)
    if not m.detail:
        return
    block(6.05, 8.55, 19.9, 21.6, 49.3, CURB, "cfd2d2")
    block(16.15, 17.35, 8.1, 10.1, 50.3, PLANT, "8f9392")
    block(14.25, 19.2, 3.6, 5.4, 49.8, metal("a5a9a8"), "9a9e9d")
    for y in (4.95, 3.35, -3.4):
        block(3.4, 14.6, y-.12, y+.12, 49.4, "8d918f", "a8acab")
    block(-3.1, -2.1, -14.8, -10.2, 49.5, metal("a5a9a8"), "b5b8b7")
    for x in (-11.85, -3.95, 4.05, 11.95):
        for y in (19.9, 11.9, 4, -4, -11.9, -19.9):
            if not (x > 0 and (y in (11.9, 4, -19.9)) or (x, y) == (-3.95, -19.9)):
                m.column(x, y, ROOF, .42, .22, "dcdcd7", 6)


def build(m):
    shell(m)
    faces = m.walls(outline())
    spans = [SE_WIN, NE_WIN, NW_WIN, None]
    for face, (w, bays, span) in enumerate(zip(faces, (10, 14, 10, 14), spans)):
        cladding(m, w, face, bays, span, (5.2, SOFFIT, SOFFIT, SOFFIT)[face])
        if span:
            openings(m, w, face, span)
    street(m)
    rooftop(m)
