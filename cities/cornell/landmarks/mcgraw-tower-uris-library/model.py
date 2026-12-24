"""McGraw Tower and Uris Library, Cornell University.

Local metres from the tower axis. DATUM lifts the recipe so its zero is the
surveyed 244.0 m paving beside the tower, above the smoother local terrain.
"""
from math import cos, pi, sin, tau
from zlib import crc32

from art import (ashlar, brass, glass, metal, pavers, rectangle, shingle, washed,
                 window)
from details import archway, roundel, shrub

PLACE = dict(name="McGraw Tower and Uris Library",
             at=[-76.48504659107572, 42.44757148769221], angle=0,
             group="attraction", view=[-15, 6, 20, 18.62, 60, 24], detail=60,
             anchor=[0, 0, 55], replace=[],
             area=[(-48.7, -17), (4.6, -17), (4.6, 43.4), (-48.7, 43.4)])

DATUM = .53
BASE = -6.2                       # carried below the west slope
STONE = ashlar("d2b88c")
PALE = ashlar("dfcba4")
TRIM = "d9c39a"
SHADE = "b39a73"
RED = ashlar("a56f5d")
SLATE = shingle("7f868a")
LEAD = metal("596069")
SEAM = "8d949b"
DARK = "2b2a2c"
PANE = glass("43535f")
FRAME = "e6dcc6"
WARM = ("6e6354", "75664f", "645c54")   # muted by day, lit after dark

EAVE = 13.0


def build(m):
    faces, lights = len(m.faces), len(m.lights)
    library(m)
    terrace(m)
    tower(m)
    # The whole recipe shares one datum shift.
    m.faces[faces:] = [tuple((p[0], p[1], p[2]+DATUM) for p in f[:3])+(f[3],)
                       for f in m.faces[faces:]]
    m.lights[lights:] = [(l[0], l[1], l[2]+DATUM, *l[3:]) for l in m.lights[lights:]]


# ---------------------------------------------------------------- windows

def pane(w, s, z, wide, high, arched=False, bars=True):
    """One recessed-looking bay. A fixed few are occupied after dark."""
    n = crc32(f"{w.a[0]:.1f}/{w.a[1]:.1f}/{s:.1f}/{z:.1f}".encode()) >> 5
    fill = window(WARM[n % 3]) if n % 13 < 2 else PANE
    draw = w.arch if arched else w.panel
    if not w.model.detail:
        draw(s, z, wide, high, fill, .06)
        return
    if arched:
        w.arch(s, z-.1, wide+.34, high+.27, TRIM, .05, 7)
        w.arch(s, z, wide, high, fill, .09, 7)
    else:
        w.panel(s, z, wide, high, fill, .07)
        w.panel(s, z+high, wide+.36, .3, TRIM, .09)
    w.box(s, z-.2, wide+.3, .3, .2, TRIM, .05)
    if bars:
        w.panel(s, z+high*.5, wide, .09, FRAME, .12)


def cornice(m, w, z, a=0, b=None):
    """Projecting eaves course over a line of small stone brackets."""
    b = w.length if b is None else b
    w.box((a+b)/2, z-.34, b-a, .8, .34, TRIM, .02)
    if m.detail:
        n = max(2, int((b-a)/.72))
        for i in range(n):
            w.panel(a+(b-a)*(i+.5)/n, z-.7, .34, .34, SHADE, .06)


# ---------------------------------------------------------------- library

def gable(m, y_or_x, lo, hi, mid, peak, axis, sign):
    """Stone gable with a raised coping and a square block at the apex."""
    def p(u, z, out=0):
        c = y_or_x+sign*out
        return (u, c, z) if axis == "y" else (c, u, z)
    a, b, c = p(lo, EAVE), p(hi, EAVE), p(mid, peak)
    # wind outward
    if (axis == "y") == (sign < 0):
        m.tri(a, b, c, STONE)
    else:
        m.tri(b, a, c, STONE)
    for end in (lo, hi):
        m.beam(p(end, EAVE+.2, -.1), p(mid, peak+.2, -.1), .34, TRIM, 4)
    x, y, _ = p(mid, 0, -.12)
    m.box(x, y, peak-.2, .95, .95, 1.0, TRIM)


def chimney(m, x, y, z, top, w, d):
    m.box(x, y, z, w, d, top-z-.3, ashlar("8f7c66"), top=False, bottom=False)
    m.box(x, y, top-.3, w+.22, d+.22, .3, SHADE, bottom=True)


def end_bay(m, w, s, wide):
    """Shallow central projection below each of the two great gables."""
    w.box(s, BASE, wide, 1.8, 12.75-BASE, STONE, 0, top=TRIM)
    w.box(s, 12.6, wide+.4, 2.3, .34, TRIM, 0)
    front = m.wall(w.xy(s-wide/2, .9), w.xy(s+wide/2, .9))
    c = wide/2
    pane(front, c, 7.6, 1.75, 4.1, True)
    for k in (-1, 1):
        pane(front, c+k*2.05, 7.6, 1.05, 3.9)
        pane(front, c+k*2.05, 1.1, 1.05, 2.1)
    pane(front, c, 4.7, 1.65, 1.8)
    pane(front, c, 1.1, 1.65, 2.1)
    for k in (-1, 0, 1):
        pane(w, s+k*2.0, 13.75, 1.1, 2.15+(.3 if k == 0 else 0), True, False)
    w.panel(s, 17.2, .3, 1.35, DARK, .05)


def library(m):
    # The long reading-room block, with a gable west and a faceted east end.
    main = [(-47.9, 9.1), (.9, 9.1), (4.3, 12.5), (4.3, 19.4), (.9, 22.8), (-47.9, 22.8)]
    m.prism(main, BASE, EAVE, STONE, cap=False)
    ridge, apex = 15.95, (-2.7, 15.95, 20.75)
    west = (-47.8, ridge, 20.75)
    o = [(-47.8, 8.65), (1.1, 8.65), (4.75, 12.3), (4.75, 19.6), (1.1, 23.25), (-47.8, 23.25)]
    e = [(*p, EAVE-.02) for p in o]
    m.quad(e[0], e[1], apex, west, SLATE)
    m.quad(e[4], e[5], west, apex, SLATE)
    for i in (1, 2, 3):
        m.tri(e[i], e[i+1], apex, shingle(("7a8185", "8a9194", "80878b")[i-1]))
    gable(m, -47.9, 9.1, 22.8, ridge, 21.0, "x", -1)
    s, se, east, ne, n, w = m.walls(main)
    for face in (s, se, east, ne, n):
        cornice(m, face, EAVE)
    end_bay(m, w, w.length/2, 6.4)
    for sx in (1.7, w.length-1.7):
        pane(w, sx, 5.2, .9, 1.7)

    # Clerestory rhythm above both low aisles, grouped as pairs of tall lights.
    for i in range(8):
        pane(s, 30.6+i*2.05+(i//2)*.18, 9.55, 1.25, 2.3)
    for i in range(6):
        pane(n, 1.7+i*2.1+(i//2)*.2, 9.55, 1.25, 2.3)
    for i in range(5):
        for j, (z, h) in enumerate(((-2.2, 2.0), (1.4, 3.1), (5.8, 1.9), (8.9, 2.8))):
            pane(n, 37.2+i*2.35, z, 1.1, h)
    for face, count in ((se, 2), (east, 3), (ne, 2)):
        for i in range(count):
            at = face.length*(i+.5)/count
            pane(face, at, 9.3, 1.3, 2.7)
            pane(face, at, 5.1, 1.3, 2.7)
        face.box(face.length/2, 8.45, face.length, .24, .25, TRIM, .02)
        face.panel(face.length/2, BASE, face.length, 1.2-BASE, RED, .04)

    # North wing, hipped at its far end.
    north = [(-34.3, 21), (-14.4, 21), (-14.4, 43.3), (-34.3, 43.3)]
    m.prism(north, BASE, EAVE, STONE, cap=False)
    a, b, c, d = (-34.75, 17, EAVE), (-13.95, 17, EAVE), (-13.95, 43.75, EAVE), (-34.75, 43.75, EAVE)
    p, q = (-24.45, 17, 19.45), (-24.45, 35.9, 19.45)
    m.quad(b, c, q, p, SLATE)
    m.quad(d, a, p, q, SLATE)
    m.tri(c, d, q, shingle("7a8185"))
    _, ne2, nn, nw = m.walls(north)
    cornice(m, ne2, EAVE, 2.4)
    cornice(m, nn, EAVE)
    cornice(m, nw, EAVE, 0, 20)
    for i in range(6):
        for j, (z, h) in enumerate(((5.2, 2.3), (9.2, 2.7))):
            pane(nn, 2.3+i*2.75, z, 1.2, h)
        if i < 3:
            pane(nn, 2.3+i*2.75, 1.0, 1.1, 2.2)
    for z, h in ((1.4, 1.9), (5.3, 2.2), (9.3, 2.6)):
        for at in (17.6, 20.4):
            pane(ne2, at, z, 1.1, h)
        for at in (15.6, 18):
            pane(nw, at, z, 1.05, h)
    # Work rooms and turrets clustered on the west side of that wing.
    bay = [(-34.3, 38.6), (-36.6, 38), (-38, 35.8), (-38, 31.9), (-36.4, 29), (-34.3, 28.4)]
    m.prism(bay, BASE, 12.7, STONE, cap=False)
    m.prism([(x-.25 if x < -35 else x, y) for x, y in bay], 12.4, 13.05, TRIM, cap=SLATE, bottom=True)
    for i, face in enumerate(m.walls(bay)[1:4]):
        for z, h in ((-2, 1.8), (1.4, 2.4), (5.4, 2.4), (9.2, 2.4)):
            pane(face, face.length/2, z, 1.35, h)
    m.column(-33.0, 42.0, BASE, 1.5, 14.9-BASE, STONE, 12, cap=False)
    m.column(-33.0, 42.0, 14.6, 1.72, .32, TRIM, 12)
    m.column(-33.0, 42.0, 14.92, 1.72, 1.95, SLATE, 12, 0)
    m.column(-34.5, 23.4, BASE, 1.25, 13.1-BASE, STONE, 12, cap=TRIM)
    m.box(-35, 29.3, BASE, 1.3, 1.5, 16.6-BASE, STONE, top=TRIM, bottom=False)
    chimney(m, -33.6, 29.8, 8, 20.0, 1.3, 1.1)
    m.box(-29.55, 45.8, BASE, 9.5, 5.4, 3.3-BASE, STONE, top="8b8579", bottom=False)

    # South wing and its gabled front to the terrace.
    south = [(-31.8, -4), (-18.3, -4), (-18.3, 10), (-31.8, 10)]
    m.prism(south, BASE, EAVE, STONE, cap=False)
    for x0, x1 in ((-32.25, -25.1), (-25.1, -17.85)):
        z0, z1 = (EAVE-.02, 19.55) if x0 < -30 else (19.55, EAVE-.02)
        m.quad((x0, -3.85, z0), (x1, -3.85, z1), (x1, 16.4, z1), (x0, 16.4, z0), SLATE)
    gable(m, -4, -31.8, -18.3, -25.05, 19.75, "y", -1)
    front, side, _, _ = m.walls(south)
    end_bay(m, front, 6.65, 6.3)
    for at in (1.75, 11.85):
        pane(front, at, 5.0, 1.0, 1.9)
    cornice(m, side, EAVE, 0, 13)
    for i in range(6):
        pane(side, 1.35+i*2.05, 9.5, 1.15, 2.4)
        if i < 3:
            pane(side, 1.35+i*2.05, 4.9, 1.15, 2.6)
            pane(side, 1.35+i*2.05, 1.3, 1.15, 1.9)
    if m.detail:                  # roof light seen from above
        m.quad((-29.9, 3.4, 15.12), (-28.1, 3.4, 16.78), (-28.1, 5.9, 16.78), (-29.9, 5.9, 15.12), FRAME)
        m.quad((-29.7, 3.6, 15.4), (-28.3, 3.6, 16.69), (-28.3, 5.7, 16.69), (-29.7, 5.7, 15.4), glass("8fa7b2"))

    # Flat-roofed book stacks, their windows drawn as tall stacked slots.
    stack = [(-45.5, -3.9), (-31.8, -3.9), (-31.8, 9.1), (-45.5, 9.1)]
    m.prism(stack, BASE, 12.2, STONE, cap="54575b")
    f, _, _, g = m.walls(stack)
    for face in (f, g):
        face.box(face.length/2, 12.0, face.length+.3, .75, .5, TRIM, 0)
        face.panel(face.length/2, BASE, face.length, -.55-BASE, RED, .05)
        if m.detail:
            for i in range(int(face.length/.72)):
                face.panel(.4+i*.72, 11.65, .34, .34, SHADE, .06)
    m.box(-39.8, 1.4, 12.2, 6.4, 7, 1.0, "686b6e", bottom=False, top="5e6165")
    for k, at in enumerate((1.9, 4.75, 6.4, 8.05, 9.7, 12.2)):
        for j, (z, h) in enumerate(((-2.6, 1.5), (.2, 3.3), (4.6, 1.8), (7.5, 3.5))):
            pane(f, at, z, .98, h)
    for k, at in enumerate((3.0, 10.0)):
        for j, (z, h) in enumerate(((-2.6, 1.5), (.2, 3.3), (4.6, 1.8), (7.5, 3.5))):
            pane(g, at, z, .98, h)

    # Low aisles north and south of the reading room.
    aisle = [(-18.3, 2.9), (-1, 2.9), (1.4, 3.6), (1.4, 9.1), (-18.3, 9.1)]
    m.prism(aisle, BASE, 8.6, STONE, cap="777c7f")
    row = m.walls(aisle)[0]
    row.box(7.2, 8.35, 14.4, .7, .4, TRIM, 0)
    for i in range(9):
        at = 1.25+i*1.32+(i//3)*.55
        pane(row, at, 5.2, .95, 2.05)
        if m.detail and i % 3:
            m.column(*row.xy(at-.66, .12), 5.1, .14, 2.2, PALE, 6)
    corner = [(-1+2*cos(a), 29+2*sin(a)) for a in (0, pi/8, pi/4, 3*pi/8, pi/2)]
    low = [(-14.4, 22.8), (1, 22.8), *corner, (-14.4, 31)]
    m.prism(low, BASE, 8.55, STONE, cap="777c7f")
    walls = m.walls(low)
    for face in walls[1:-1]:
        face.box(face.length/2, 8.25, face.length+.1, .6, .4, TRIM, 0)
        face.panel(face.length/2, BASE, face.length, 1.1-BASE, RED, .04)
    row = walls[-2]
    for group in (1.4, 5.7):
        for i in range(3):
            pane(row, group+i*1.08, 5.4, .78, 2.0)
            pane(row, group+i*1.08, 2.0, .6, 1.4)
            if m.detail and i:
                m.column(*row.xy(group+i*1.08-.54, .12), 5.3, .13, 2.15, PALE, 6)
    pane(walls[1], 3.2, 5.4, 1.1, 2.0)

    for x, y, z, top, w1, d1 in ((-25.1, 32.5, 18.6, 21.4, 1.0, 1.9),
                                 (-26, 39.3, 15.5, 22.2, .9, .9),
                                 (-32.7, 19.1, 16, 21.7, 1.1, 1.3),
                                 (-33.2, 13.2, 16, 21.8, 1.1, 1.3),
                                 (-28.3, 9.7, 15.5, 21.5, 1.6, 1.2)):
        chimney(m, x, y, z, top, w1, d1)
    entrance(m)


def entrance(m):
    """Arched stone portal facing the Arts Quad."""
    m.box(-12.4, 33.1, BASE, 4.0, 7.2, 13-BASE, STONE, top=False, bottom=False)
    m.box(-12.25, 33.1, 12.85, 4.7, 7.9, .55, TRIM, top="6f7477")
    w = m.wall((-10.4, 29.5), (-10.4, 36.7))
    c = 3.6
    w.arch(c, 1.8, 3.2, 4.6, "5b3a31", .04, 10)
    w.panel(c, 1.8, 2.4, 2.35, "c8b38c", .07)
    for k in (-1, 1):
        w.panel(c+k*.58, 1.85, .92, 2.05, window("75664f"), .1)
    for i in range(8):            # plain gilt lunette, artwork omitted
        a, b = pi*i/8, pi*(i+1)/8
        m.tri(w.pt(c, 4.7, .08), w.pt(c+1.15*cos(a), 4.7+1.15*sin(a), .08),
              w.pt(c+1.15*cos(b), 4.7+1.15*sin(b), .08), brass("c79b4b"))
    archway(w, c, 4.8, 1.6, .85, .25, PALE, TRIM, .28, 12 if m.detail else 6)
    for k in (-1, 1):
        w.box(c+k*2.02, 4.5, .95, .5, .3, TRIM, .1)
        m.column(*w.xy(c+k*1.78, .22), 1.8, .2, 2.7, "8b8781", 8)
        w.box(c+k*3.25, .3, .72, .36, 12.55, PALE, .05)
    w.box(c, 8.35, 5.8, .34, .3, TRIM, .02)
    for i in (-1, 0, 1):
        pane(w, c+i*1.95, 8.75, 1.1, 2.0)
    if m.detail:
        for at in (-2.75, -1.17, -.78, .78, 1.17, 2.75):
            m.column(*w.xy(c+at, .14), 8.65, .14, 2.05, PALE, 7)
    w.box(c, 11.55, 5.8, .3, 1.05, TRIM, 0)
    for i in range(11):           # continued to the lower pack terrain
        run = .7+i*.3
        m.box(-10.45+run/2, 33.1, -1.4, run, 4.2+i*.2, 3.1-i*.2, "a87768", bottom=False)
    m.light(-9.6, 33.1, 5.0, 7, "ffbf7a")


# ---------------------------------------------------------------- terrace

def terrace(m):
    """Curved terrace over the later underground reading room."""
    curve = [(-23+6.9*cos(a), -9.8+7.0*sin(a)) for a in (pi+pi/2*i/8 for i in range(9))]
    ring = [(-29.9, -3), *curve, (-4.2, -17), (-4.2, 3.2), (-29.9, 3.2)]
    wall = ashlar("d6cfbd")
    m.prism(ring, BASE, .7, wall, cap=pavers("c9bfab"))
    path = [(-29.75, -5), *[(x+.12, y+.12) for x, y in curve], (-4.4, -16.85)]
    for a, b in zip(path, path[1:]):
        w = m.wall(a, b)
        w.box(w.length/2, .7, w.length+.1, .34, .42, wall, 0, "e3ddcd")
    for i, (x, y, w, d) in enumerate(((-20.5, -7.7, 3.6, 4), (-15.5, -7.7, 3.6, 4),
                                      (-9.3, -7.7, 3.4, 4), (-15.7, -1.1, 3, 3.5),
                                      (-9.9, -1.1, 3.2, 3.5))):
        m.box(x, y, .7, w, d, .62, wall, bottom=False, top="5d4b3d")
        for k in range(3 if m.detail else 1):
            a = i+tau*k/3
            r = .8 if m.detail else 0
            shrub(m, x+r*cos(a), y+r*sin(a), 1.25, .75+.18*(k % 2), ("75414a", "845058", "6b6a45")[k], 7)


# ---------------------------------------------------------------- tower

H = 3.68                          # half the surveyed shaft width


def tower(m):
    shaft = rectangle(0, 0, 2*H, 2*H)
    m.prism(shaft, BASE, 32.2, STONE, cap=DARK)
    m.box(0, 0, BASE, 2*H+.5, 2*H+.5, 1.1-BASE, PALE, top=TRIM, bottom=False)
    for z, h, out in ((4.75, .22, .16), (31.25, .3, .34)):
        ringbox(m, z, h, out)
    for f, w in enumerate(m.walls(shaft)):
        c = w.length/2
        # Narrow stair lights, with two tripled groups.
        for z in (24.1, 21.4, 18.7, 13.0, 10.3, 7.6):
            w.panel(c, z, .19, 1.15, DARK, .04)
        for z, h in ((15.7, 1.25), (1.9, 2.3)):
            for k in (-1, 0, 1):
                w.panel(c+k*.72, z, .22, h, DARK, .04)
        if m.detail:
            w.panel(c, 2.95, 1.95, .16, PALE, .07)
            for k in range(7):    # corbels below the belfry sill
                w.box(c+(k-3)*.66, 30.75, .26, .42, .5, SHADE, .1)
        clock(m, w, c, 28.45, 1.62)
        belfry_face(m, w)
    ceiling = rectangle(0, 0, 2*H-.1, 2*H-.1)[::-1]
    m.quad(*[(*p, 38.6) for p in ceiling], DARK)
    # Chime frame and a few bells, visible through the open arcades.
    bronze = metal("8a7350")
    for x, y, r in ((-1.2, -1.1, .72), (1.2, .9, .82), (1.15, -1.25, .5), (-1.15, 1.25, .56)):
        n = 9 if m.detail else 6
        m.lathe(x, y, [(r, 33.9), (r*.72, 33.9+r*.55), (r*.55, 33.9+r*1.3), (0, 33.9+r*1.55)], bronze, n)
    for y in (-1.2, 1.1):
        m.box(0, y, 35.3, 6, .24, .26, "50443b")
    m.light(0, 0, 35.6, 5, "ffb768")
    spire(m)


def ringbox(m, z, h, out, tint=TRIM):
    m.box(0, 0, z, 2*(H+out), 2*(H+out), h, tint)


def clock(m, w, s, z, r):
    ink = "31363c"
    face = washed("fff2d6")
    roundel(w, s, z, r+.3, PALE, PALE, .05, .1, 24 if m.detail else 12)
    if m.detail:
        w.clock(s, z, r, .09, face, ink)
        for i in range(24):       # inner minute ring, no numerals drawn
            a, b = tau*i/24, tau*(i+1)/24
            m.beam(w.pt(s+r*.66*sin(a), z+r*.66*cos(a), .11),
                   w.pt(s+r*.66*sin(b), z+r*.66*cos(b), .11), .025, ink, 3)
    else:
        roundel(w, s, z, r, face, ink, .1, .12, 12)
        w.panel(s, z-.1, .1, 1.1, ink, .16)


def belfry_face(m, w):
    """Open three-light arcade with real depth, so sky shows through."""
    c, r, pitch = w.length/2, .52, 1.32
    z0, spring, top, deep = 32.2, 36.35, 39.35, .62
    n = 6 if m.detail else 3

    def sheet(points, tint=STONE):
        for out, order in ((0, points), (-deep, points[::-1])):
            q = [w.pt(s, z, out) for s, z in order]
            m.quad(*q, tint if out == 0 else SHADE)
    left, right = c-pitch-r, c+pitch+r
    sheet([(0, z0), (left, z0), (left, top), (0, top)])
    sheet([(right, z0), (w.length, z0), (w.length, top), (right, top)])
    for s, flip in ((left, 1), (right, -1)):
        q = [w.pt(s, z0, 0), w.pt(s, z0, -deep), w.pt(s, spring, -deep), w.pt(s, spring, 0)]
        m.quad(*q[::flip], PALE)
    for k in (-1, 0, 1):
        o = c+k*pitch
        arc = [(o-r*cos(pi*i/n), spring+r*sin(pi*i/n)) for i in range(n+1)]
        for (a, za), (b, zb) in zip(arc, arc[1:]):
            sheet([(a, za), (b, zb), (b, top), (a, top)])
            m.quad(w.pt(a, za, 0), w.pt(a, za, -deep), w.pt(b, zb, -deep), w.pt(b, zb, 0), PALE)
        if m.detail:
            for i in range(n):    # pale arch rings
                def p(j, q):
                    return w.pt(o-q*cos(pi*j/n), spring+q*sin(pi*j/n), .05)
                m.quad(p(i, r), p(i+1, r), p(i+1, r+.14), p(i, r+.14), PALE)
            for z in (.35, .7, 1.05):
                m.beam(w.pt(o-r, z0+z, -.2), w.pt(o+r, z0+z, -.2), .028, DARK, 3)
    for k in (-.5, .5):
        s = c+k*pitch
        half = pitch/2-r
        sheet([(s-half, spring), (s+half, spring), (s+half, top), (s-half, top)])
        q = [w.pt(s-half, spring, 0), w.pt(s-half, spring, -deep), w.pt(s+half, spring, -deep), w.pt(s+half, spring, 0)]
        m.quad(*q, PALE)
        for d in ((-.16, -.46) if m.detail else (-.3,)):
            m.column(*w.xy(s, d), z0, .13 if m.detail else .17, spring-z0-.25, PALE, 7 if m.detail else 4)
        w.box(s, spring-.27, .34, .62, .27, TRIM, -.3)


def spire(m):
    """Steep lead pyramid, chevron seams and a sharper leaded finial."""
    base, tip, z0, z1 = 3.97, .43, 39.72, 50.2
    ringbox(m, 39.05, .3, .1)
    ringbox(m, 39.35, .37, .26, SHADE)
    a, b = rectangle(0, 0, 2*base, 2*base), rectangle(0, 0, 2*tip, 2*tip)
    m.quad(*[(*p, z0-.02) for p in a[::-1]], DARK)
    m.sides(a, z0, b, z1, LEAD)
    m.sides(b, z1, rectangle(0, 0, .30, .30), 51.35, metal("4d545c"))
    m.sides(rectangle(0, 0, .30, .30), 51.35, rectangle(0, 0, .04, .04), 52.7, metal("4d545c"))
    for p, q in zip(a, b):
        m.beam((*p, z0), (*q, z1), .075, SEAM, 4)
    if not m.detail:
        return
    m.box(0, 0, z1-.09, 2*tip+.16, 2*tip+.16, .18, metal("4d545c"))
    columns, step, rise, width = 10, .98, .62, .045
    col = 2*base/columns
    for k in range(4):
        ca, sa = cos(k*pi/2), sin(k*pi/2)

        def at(u, z):
            d = base+(tip-base)*(z-z0)/(z1-z0)+.03
            return (u*ca+d*sa, u*sa-d*ca, z)

        def limit(z):
            return base+(tip-base)*(z-z0)/(z1-z0)
        for i in range(columns):
            u0 = -base+i*col
            up = i % 2 == 0
            for j in range(12):
                z = z0+.1+j*step
                p = (u0, z if up else z+rise)
                q = (u0+col, z+rise if up else z)
                line = clip(p, q, limit, z1)
                if line:
                    (u, za), (v, zb) = line
                    m.quad(at(u, za-width), at(v, zb-width), at(v, zb+width), at(u, za+width), SEAM)


def clip(p, q, limit, top):
    """Trim one seam to the tapering face, by sampling along it."""
    keep = []
    for i in range(9):
        t = i/8
        u, z = p[0]+(q[0]-p[0])*t, p[1]+(q[1]-p[1])*t
        if z < top-.15 and abs(u) <= limit(z)-.03:
            keep.append((u, z))
    return (keep[0], keep[-1]) if len(keep) > 2 else None
