"""The Hollywood Roosevelt, a T-shaped 1927 hotel on Hollywood Boulevard.

The boulevard front faces local -Y, so +X is west and +Y is south.
"""
from math import hypot
from art import ashlar, glass, lit, metal, rectangle, warm


PLACE = dict(name="The Hollywood Roosevelt", at=[-118.34177818, 34.10115905],
             group="attraction", angle=180, view=[0, 0, 21, 18.55, 58, 222],
             detail=70,
             replace=[[(-24.6, -27.4), (24.6, -27.4), (24.6, 31), (12, 31), (12, 28.4),
                       (-7, 28.4), (-7, 27), (-18.7, 27), (-18.7, 29.8), (-24.1, 29.8),
                       (-24.1, 27), (-24.6, 27)]],
             lot=dict(ground=[(-25.5, -28.4), (25.5, -28.4), (25.5, 31.9), (11.2, 31.9), (11.2, 29.3),
                              (-17.7, 29.3), (-17.7, 30.7), (-25.5, 30.7)], surface="plaza"))

STUCCO = "f0e4c3"
BAND = "d5c196"
STONE = ashlar("d3bd94")
STONE_TRIM = "e2d1ab"
SHADE = "a78f69"
ROOF = "cfcabd"
GRAVEL = "b9b4a8"
TILE = "95614b"
RED = "8d4a3c"
FRAME = "f4f1e6"
PANE = glass("52636d")
DARK = glass("2c3942")
ROOM = (warm("8d7f68"), warm("a08a68"), warm("7f7667"))
STEEL = metal("d9dad5")
IRON = "ddd0ad"
TEAL = "5fb3a3"
NEON = lit("dd6547")

EAVE, ROW, PITCH, FLOORS = 41.8, 38.2, 3.2, 10
W, E = 8.5, -7.95                 # sides of the tower
FRONT, NECK, REAR = -27.45, 9.35, 24.25
END, BACK = 24.6, 27.05
T = [(E, FRONT), (W, FRONT), (W, NECK), (END, NECK), (END, REAR),
     (-END, REAR), (-END, NECK), (E, NECK)]


def inset(ring, d):
    """Offset a counterclockwise right-angled outline. Positive goes inward."""
    out = []
    for i, (x, y) in enumerate(ring):
        (px, py), (nx, ny) = ring[i-1], ring[(i+1) % len(ring)]
        u, v = hypot(x-px, y-py), hypot(nx-x, ny-y)
        ax, ay, bx, by = (x-px)/u, (y-py)/u, (nx-x)/v, (ny-y)/v
        out.append((x-d*(ay+by), y+d*(ax+bx)))
    return out


class Face:
    """A bedroom wall. Columns are distances along it, floors count from the top."""
    count = 0

    def __init__(self, m, a, b):
        self.m, self.w = m, m.wall(a, b)
        Face.count += 1
        self.seed = Face.count

    def window(self, s, row, w=1.18, h=1.72, z=None, arch=False):
        m, f = self.m, self.w
        z = ROW-PITCH*row if z is None else z
        key = (self.seed*37 + int(s*10)*13 + row*29 + row*int(s)*7) % 97
        tint = ROOM[key % 3] if key < 13 else PANE
        if arch:
            if m.detail:
                f.arch(s, z-.1, w+.42, h+.55, RED if arch == 2 else BAND, .05, 8)
            f.arch(s, z, w, h+.32, tint, .1, 6 if m.detail else 3)
        else:
            if m.detail:
                f.panel(s, z-.13, w+.24, h+.26, FRAME, .05)
            f.panel(s, z, w, h, tint, .1)
        if m.detail:
            f.panel(s, z+h*.48, w, .09, FRAME, .14)
            f.panel(s, z+.02, .07, h-.04, FRAME, .14)

    def column(self, s, w=1.18, rows=range(FLOORS), h=1.72, top=False):
        for r in rows:
            self.window(s, r, w, h, arch=1 if top and r == 0 else False)

    def pair(self, s, gap=1.6, rows=range(FLOORS), double=False):
        for r in rows:
            for t in (-gap/2, gap/2):
                self.window(s+t, r, .92, arch=2 if double and r == 2 else False)
            if double and r == 2:
                self.balustrade(s, ROW-PITCH*2-.45, gap+1.2)

    def balustrade(self, s, z, w, h=.62, out=.16):
        self.w.box(s, z, w, out*2, h, BAND)
        if self.m.detail:
            n = max(2, round(w/.55))
            for i in range(n):
                self.w.panel(s-w/2+w*(i+.5)/n, z+.16, w/n*.5, h-.32, SHADE, out+.05)

    def belt(self, a, b):
        self.w.box((a+b)/2, 37.3, b-a, .3, .32, BAND)


def shell(m):
    # Podium and small rear annex, then the T with its two chamfered bays.
    m.box(0, (FRONT+BACK)/2, -1.6, 2*END, BACK-FRONT, 10.6, STONE, top=GRAVEL, bottom=False)
    m.box(-21.4, 28.4, -1.6, 5.4, 2.75, 10.9, STUCCO, top=GRAVEL, bottom=False)
    for a, b in (((-END, BACK), (-END, FRONT)), ((-END, FRONT), (E, FRONT)),
                 ((W, FRONT), (END, FRONT)), ((END, FRONT), (END, BACK)), ((END, BACK), (-END, BACK))):
        f = m.wall(a, b)
        f.box(f.length/2, 9, f.length, .36, 1.05, STONE_TRIM, -.17)
        if m.detail and a != (END, FRONT):
            f.box(f.length/2, 8.72, f.length, .34, .3, STONE_TRIM, .12)
    m.sides(T, 9, T, 41.35, STUCCO)
    for bay in ([(W, 5.65), (12.2, NECK), (W, NECK)], [(-11.65, NECK), (E, 5.65), (E, NECK)]):
        m.prism(bay, 9, 31.3, STUCCO, GRAVEL)
        face = Face(m, *bay[:2])
        face.balustrade(face.w.length/2, 31.05, face.w.length, .9)
        for r in range(3, FLOORS):
            for s in (1.52, 3.72):
                face.window(s, r, 1.7, 1.6)
    # Low garden range and the raised rear entrance between two sloping flights.
    m.box(18.3, 29.05, -1.6, 12.6, 4, 5.4, STUCCO, top=GRAVEL, bottom=False)
    a, b = [], []
    for x, z in ((8.6, -1.6), (-6.8, -1.6), (-6.8, 1.2), (-.6, 5.9), (3.4, 5.9), (8.6, 1.4)):
        a.append((x, 28.35, z)), b.append((x, 27.05, z))
    for i, j, k in ((0, 1, 2), (0, 2, 5), (5, 2, 3), (5, 3, 4)):
        m.tri(a[i], a[k], a[j], STUCCO), m.tri(a[i], a[j], a[k], STUCCO)
    for i in range(1, 6):
        j = (i+1) % 6
        m.quad(a[i], b[i], b[j], a[j], BAND), m.quad(a[j], b[j], b[i], a[i], BAND)
    m.wall((8.6, 28.35), (-6.8, 28.35)).panel(7.2, .1, 2.6, 2.9, DARK, .08)
    # Corbelled eave, a narrow tiled slope and the flat roof behind it.
    eave, ridge = inset(T, -.42), inset(T, 1.9)
    m.sides(T, 41.35, eave, EAVE-.05, BAND)
    m.sides(eave, EAVE-.05, eave, EAVE+.12, RED)
    m.sides(eave, EAVE+.12, ridge, 43.05, TILE)
    m.sides(ridge[::-1], 42.5, ridge[::-1], 43.05, STUCCO)
    m.cap(ridge, 42.5, ROOF)


def crown(m):
    # Front pavilion: tiled pyramid above a three-arched loggia.
    x, y, r = .275, -22.95, 4.45
    m.box(x, y, 41.3, 2*r, 9, 3.55, STUCCO, top=False, bottom=False)
    lip = rectangle(x, y, 2*r+.6, 9.6)
    m.sides(lip, 44.75, lip, 44.92, RED)
    m.cap(lip[::-1], 44.75, BAND)
    m.prism(lip, 44.92, 47.85, TILE, cap=False, roof=rectangle(x, y, .1, .1))
    m.column(x, y, 47.6, .16, 1.3, metal("5b625f"), 5, .03)

    f = Face(m, (E, FRONT), (W, FRONT))
    mid = f.w.length/2
    for s, w in ((2.75, 1.18), (13.7, 1.18)):
        f.column(s, w)
    f.pair(mid, 1.95, [1, 3, 4, 5, 6, 7, 8])
    for t in (-1.7, 0, 1.7):
        f.window(mid+t, 2, 1.2, arch=2)
        f.w.arch(mid+t*1.36, 37.95, 1.62, 3.05, RED, .06, 8 if m.detail else 4)
        f.w.arch(mid+t*1.36, 37.95, 1.26, 2.8, DARK, .13, 8 if m.detail else 4)
        f.w.panel(mid+t*1.3, 42.95, .72, .95, DARK, .1)
    f.balustrade(mid, 34.75-3.35, 5.4)
    f.balustrade(mid, 37.1, 8.6, .95, .42)
    for s in (2.15, f.w.length-2.15):
        f.balustrade(s, 37.1, 4.1, .8)
    f.w.box(mid, 41.7, 8.9, .5, .3, BAND)
    if m.detail:
        for t in (-4.15, -1.18, 1.18, 4.15):
            f.w.box(mid+t, 41.9, .3, .42, 3.45, STONE_TRIM, .16)
            m.column(*f.w.xy(mid+t, .16), 45.35, .2, .75, STONE_TRIM, 5, .04)
        f.w.box(mid, 44.05, 1.25, .3, 1.15, STONE_TRIM, .16)
    # Balcony and flagstaffs above the entrance, with plain cloth.
    f.balustrade(mid, 9.1, 4.2, .85, .55)
    for t, color in ((-4.6, "a7483f"), (0, "eee7d4"), (4.6, "476783")):
        a, b = f.w.pt(mid+t, 9.7, .1), f.w.pt(mid+t, 12.1, 3.1)
        m.beam(a, b, .06, STEEL, 4)
        p, q = [tuple(u+(v-u)*k for u, v in zip(a, b)) for k in (.42, .97)]
        low = [(c[0]+.16, c[1], c[2]-1.75) for c in (p, q)]
        m.quad(p, q, low[1], low[0], color)
        m.quad(low[0], low[1], q, p, color)


def escape(m, f, a, b, rows, slope=1):
    """Iron landings with rails and one flight between each pair."""
    mid, w = (a+b)/2, b-a
    for r in rows:
        z = ROW-PITCH*r-.3
        f.w.box(mid, z, w, 1, .1, IRON, .52)
        if m.detail:
            f.w.box(mid, z+.92, w, .06, .07, IRON, 1)
            f.w.box(mid, z+.48, w, .05, .05, IRON, 1)
            for s in (a, mid, b):
                m.beam(f.w.pt(s, z, 1), f.w.pt(s, z+.95, 1), .035, IRON, 3)
            if r != rows[-1]:
                for d in (.45, .85):
                    m.beam(f.w.pt(mid+slope*w*.36, z, d), f.w.pt(mid-slope*w*.36, z-PITCH, d), .05, IRON, 3)


def rooms(m):
    length = NECK-FRONT
    west = Face(m, (W, FRONT), (W, NECK))
    east = Face(m, (E, NECK), (E, FRONT))
    for f, at in ((west, lambda d: d), (east, lambda d: length-d)):
        f.column(at(2.6), 1.3)
        for d in (15.4, 24.2, 32) if f is west else (8.6, 17.3, 25.8):
            f.column(at(d), top=True)
        for d in (11.6, 19.8, 28.2) if f is west else (13, 21.5, 29.7):
            f.pair(at(d), double=True)
        # The chamfered bays cover the last column below their balconies.
        if f is east:
            f.window(at(32.6), 0, arch=1)
            f.column(at(32.6), rows=range(1, FLOORS))
        f.column(at(35.2), rows=range(3))
        f.belt(0, length)
        f.balustrade(at(2.2), 37.1, 4.2, .8)
    east.column(length-5.9, .68, h=1.1)
    for r in range(FLOORS):
        west.window(5.7, r, .75, 1.35)
        west.w.panel(7.6, ROW-PITCH*r-.2, .95, 2.05, BAND, .1)
    escape(m, west, 5, 8.8, range(FLOORS))

    f = Face(m, (-END, NECK), (E, NECK))
    f.column(2.6, top=True)
    f.column(5.8, .75, range(1, FLOORS), 1.2)
    f.window(5.8, 0, .9, arch=1)
    for s in (8.9, 11.5):
        f.column(s, top=True)
    f.column(15, rows=range(3))
    f.belt(0, f.w.length)
    f = Face(m, (W, NECK), (END, NECK))
    f.column(1.8, rows=range(3))
    f.column(5.5, top=True)
    for r in range(FLOORS):
        if r == 2:
            for s in (8.35, 9.75):
                f.window(s, r, .98, arch=2)
            f.balustrade(9.05, ROW-PITCH*2-.45, 2.9)
        else:
            f.window(9.05, r, arch=r == 0)
    f.column(13, top=True)
    f.belt(0, f.w.length)

    # West end is nearly blank. East end has the second fire escape.
    f = Face(m, (END, NECK), (END, REAR))
    for r in range(1, FLOORS):
        f.window(7.2, r, .5, 1.25)
        f.window(13.2, r, .6, 1.1)
    f = Face(m, (-END, REAR), (-END, NECK))
    for s in (2.5, 12.6):
        f.column(s, 1.05)
    for r in range(FLOORS):
        f.window(6.3, r, .9)
        f.w.panel(8.4, ROW-PITCH*r-.2, .95, 2.05, BAND, .1)
    escape(m, f, 5.35, 9.75, range(FLOORS), -1)
    f.belt(0, f.w.length)

    # Garden front, with a slightly projecting centre.
    f = Face(m, (END, REAR), (-END, REAR))
    for s in (2.3, 6.3, 9.7, 13.6, 40.6, 46.8):
        f.column(s)
    f.pair(35.9, 1.9)
    f.column(43, .6, h=1)
    m.box(.2, REAR-.3, 9, 16.8, 1.3, 33, STUCCO, top=False, bottom=False)
    c = Face(m, (8.6, REAR+.35), (-8.2, REAR+.35))
    for s in (2.55, 14.1):
        c.pair(s, 1.9)
    for r in range(FLOORS):
        c.window(7.1, r)
        c.w.panel(9.15, ROW-PITCH*r-.2, .95, 2.05, BAND, .1)
    escape(m, c, 6.3, 9.9, range(-1, FLOORS))
    for s in (1.6, 3.5, 7.1, 8.7, 13.15, 15.05):
        c.window(s, 0, .95, 1.6, 42.85)


def frame(m, a, b, rows, base, back):
    """An open steel sign frame. The rows stay blank."""
    f, n = m.wall(a, b), 7
    top = rows[-1][3]
    def bar(s1, z1, s2, z2, r=.07, tint=STEEL, o1=0, o2=0):
        m.beam(f.pt(s1, z1, o1), f.pt(s2, z2, o2), r, tint, 4 if m.detail else 3)
    for i in range(n+1):
        s = f.length*i/n
        end = max((z1 for a1, z0, b1, z1 in rows if a1-.4 <= s <= b1+.4), default=base)
        bar(s, base, s, end, .08)
        if i % 2 == 0 or m.detail:
            bar(s, end-1.2, s, base, .055, o2=back)
        if m.detail and i < n:
            t = f.length*(i+1)/n
            low = rows[0][1]
            m.wire(f.pt(s, base), f.pt(t, low), .035, STEEL)
            m.wire(f.pt(t, base), f.pt(s, low), .035, STEEL)
    for a1, z0, b1, z1 in rows:
        for z in (z0, z1):
            bar(a1, z, b1, z, .1, NEON, .12, .12)
        for s in (a1, b1):
            bar(s, z0, s, z1, .1, NEON, .12, .12)
        if m.detail:
            bar(a1, (z0+z1)/2, b1, (z0+z1)/2, .045)
    return top


def rooftop(m):
    # Main penthouse and its lower south range.
    m.box(.2, 13.75, 42.4, 16.8, 9, 7.6, STUCCO, top=ROOF, bottom=False)
    for f in m.walls(rectangle(.2, 13.75, 16.8, 9)):
        f.box(f.length/2, 50, f.length+.4, .75, .3, STUCCO, -.15)
        f.box(f.length/2, 50.3, f.length+.7, .95, .3, TILE, -.1)
        if m.detail and f.length > 10:
            for s in (2.2, 4.4, 12.4, 14.6):
                for z in (46.9, 47.6, 48.3):
                    f.panel(s, z, .24, .3, SHADE, .06)
    m.box(4, 11.4, 50, 3.8, 3.8, 2.3, STUCCO, top=ROOF, bottom=False)
    m.box(.7, 12.7, 50, 2.6, 6, 1.5, "c2bfb5", top=GRAVEL, bottom=False)
    m.box(.2, 21.4, 41.4, 16.8, 6.4, 4.5, STUCCO, top=ROOF, bottom=False)
    f = m.wall((8.6, REAR+.35), (-8.2, REAR+.35))
    f.box(8.4, 45.9, 17.2, .8, .55, STUCCO, -.3)
    f.box(8.4, 46.45, 17.5, 1, .22, TILE, -.25)
    # Glazed west suite under a broad flat roof.
    m.box(11.7, 16.75, 42.4, 6.2, 11, 3.05, STUCCO, top=False, bottom=False)
    m.box(11.9, 16.75, 45.45, 6.9, 12.1, .42, BAND, top=ROOF)
    m.box(10.4, 17.5, 45.87, 3.5, 10, .85, STUCCO, top=ROOF, bottom=False)
    for f, length in ((m.wall((8.6, 11.25), (14.8, 11.25)), 5.2), (m.wall((14.8, 11.25), (14.8, 22.25)), 9),
                      (m.wall((14.8, 22.25), (8.6, 22.25)), 5.2)):
        f.panel(f.length/2, 43.05, length, 2.05, DARK, .07)
        if m.detail:
            for i in range(1, 4):
                f.panel(f.length/2-length/2+length*i/4, 43.05, .1, 2.05, FRAME, .12)
    # Stair heads, west parapet block, tank, cooling plant and flue.
    m.box(.05, 5, 42.4, 7.1, 8.6, 3.35, STUCCO, top=ROOF, bottom=False)
    m.box(4.05, -12.15, 42.4, 5.3, 4.6, 3.1, STUCCO, top=ROOF, bottom=False)
    m.box(22.55, 16.45, 41.3, 4.2, 5.8, 4.65, STUCCO, top=ROOF, bottom=False)
    m.column(17.2, 18.1, 42.5, 1.5, 3.4, "bdbbb2", 10 if m.detail else 6)
    m.box(-15.6, 15.4, 42.9, 5, 3.3, 4.7, metal("9fa8a8"), top="777f80")
    m.column(-19.1, REAR+.62, 9, .38, 34.7, STUCCO, 8 if m.detail else 5)
    m.column(-19.1, REAR+.62, 43.7, .38, .7, STUCCO, 8 if m.detail else 5, .68)
    if m.detail:
        for t in (-1.25, 1.25):
            m.column(-15.6+t, 15.4, 47.6, .95, .4, "59615f", 8)
        for y in (13, 14.6, 16.2, 17.8):
            m.box(-15.6, y*.4+9.2, 44, 5.1, .1, 2.6, "6e7779", top=False, bottom=False)
        for x, y, w, d, h in ((-10, 16.2, 2.5, 4.6, 1.2), (-19.8, 19.4, 2, 2.4, 1.5),
                              (-12.5, 20.2, 3.6, 1.6, 1.7), (17.6, 13, 3.2, 2.4, 1.1), (3.6, -5.5, 1.6, 2.2, .8)):
            m.box(x, y, 42.5, w, d, h, "b0b2ac", bottom=False)
        # Glass guard along the west roof terrace.
        f = m.wall((6.55, -9), (6.55, 9))
        for s in range(0, 19, 3):
            m.beam(f.pt(s, 42.5), f.pt(s, 44), .03, STEEL, 3)
        m.beam(f.pt(0, 44), f.pt(18, 44), .04, metal("a9c4c2"), 3)
    frame(m, (-4, -6.9), (-4, -26.8), [(3.8, 45.3, 15.2, 47.8), (0, 48.6, 19.9, 51.35)], 42.5, -3.2)
    frame(m, (12.5, 19.1), (-10.6, 19.1), [(0, 52.4, 23.1, 55.2), (4.8, 56, 18.2, 58.9)], 50, -3)
    # Podium equipment.
    for x, y, w, d, h in ((14.2, -10.6, 5, 2.8, 2.8), (13.7, .9, 5, 3.2, 2.8), (13.6, 5.7, 7.6, 2.2, 1.6),
                          (19, -20.6, 3.6, 3.6, 1.9), (-13, -20.8, 5, 2.4, 1.4), (-14.5, 2, 2.2, 3.4, 1.9)):
        m.box(x, y, 9, w, d, h, "b7b5aa", top="9c9c94", bottom=False)


def marquee(m):
    """Blank billboard on the podium corner, facing down the boulevard."""
    f = m.wall((-23.8, -15.15), (-17.7, -28.45))
    for s in (1.5, 5, 8.5, 12):
        m.beam(f.pt(s, 9, -.4), f.pt(s, 11.8, -.4), .1, STEEL, 4)
        if m.detail:
            m.beam(f.pt(s, 9, -2.4), f.pt(s, 12, -.4), .07, STEEL, 4)
    f.box(6.1, 11.6, 12.2, .85, 5.2, TEAL)
    f.panel(6, 12.35, 10.9, 3.7, "f0ead9", .47)
    f.panel(6, 12.6, 10.4, 3.2, glass("27313c"), .52)
    a, b = [], []
    for s, z in ((12.2, 9.9), (13.3, 9.9), (14.7, 18), (11.6, 18)):
        a.append(f.pt(s, z, .5)), b.append(f.pt(s, z, -.5))
    m.quad(*a, TEAL), m.quad(*b[::-1], TEAL)
    for i in range(4):
        j = (i+1) % 4
        m.quad(b[i], b[j], a[j], a[i], TEAL)


def base(m):
    """Two-storey shopfronts, arched windows and a dark main entrance."""
    def bay(f, s, w, arch=False, lamp=0):
        lower = warm("8c7a5c") if lamp else DARK
        f.panel(s, .55, w, 3.6, lower, .08)
        if arch:
            if m.detail:
                f.arch(s, 4.95, w+.6, 3.45, STONE_TRIM, .06, 10)
            f.arch(s, 5.05, w, 3.05, DARK, .13, 10 if m.detail else 5)
        else:
            f.panel(s, 5.15, w, 2.75, DARK, .1)
        if m.detail:
            f.panel(s, 4.2, w, .7, STONE_TRIM, .12)
            for t in (-w/2-.22, w/2+.22):
                f.box(s+t, .1, .3, .3, 4.85 if arch else 7.95, STONE_TRIM, .08)
            for t in (-w/6, w/6):
                f.panel(s+t, .55, .1, 3.6, "56656a", .17)
                f.panel(s+t, 5.1, .1, 2.5, "c9b78e", .19)
            f.panel(s, 6.35, w, .1, "c9b78e", .19)
            if not arch:
                f.box(s, 8, .55, .3, .55, STONE_TRIM, .1)

    front = m.wall((-END, FRONT), (END, FRONT))
    for i, s in enumerate((3.1, 8.4, 13.7)):
        bay(front, s, 3.9, lamp=i == 1)
    for s in (19.9, 24.9, 29.9):
        bay(front, s, 2.9, True, s == 24.9)
    for i, s in enumerate((36.1, 41.1, 46.1)):
        bay(front, s, 3.7, lamp=i != 1)
    # Entrance canopy, left plain.
    front.box(24.9, 4.25, 4.6, 1.6, .35, SHADE, .75)

    side = m.wall((-END, BACK), (-END, FRONT))
    n = side.length
    for i, d in enumerate((4.2, 11)):
        bay(side, n-d, 5.2, lamp=i == 0)
    for i, d in enumerate((17.2, 21.5, 25.8, 30.1, 34.4)):
        bay(side, n-d, 2.7, True, i == 2)
    side.box(n-25.8, 9.9, 2.6, .5, 1.5, STONE_TRIM, -.1)
    side.box(n-25.8, 11.4, 1.5, .45, .6, STONE_TRIM, -.1)
    service = Face(m, (-END, BACK), (-END, FRONT))
    for s in (1.8, 4.4, 7.7, 10.5, 13.3, 16):
        for r, z in enumerate((1.1, 4, 6.9)):
            service.window(s, 11+r, 1.05, 1.6, z)
    rear = Face(m, (END, BACK), (-END, BACK))
    for s in range(4, 42, 5):
        rear.window(s, 14, 1.3, 1.5, 6.3)
        if s % 2 == 0:
            rear.w.panel(s, .1, 2.2, 2.7, SHADE, .08)


def lights(m):
    for s in (-18.9, -8, .3, 9, 18.9):
        m.light(s, FRONT-1.2, 3.4, 6.5, "ffc583")
    for y in (-20, -10, 0, 10):
        m.light(-END-1, y, 3.4, 6, "ffc583")
    # Floodlights wash the tower from the podium roof.
    for x, y in ((E-1.5, -20), (E-1.5, -11), (E-1.5, -2), (W+1.5, -16), (W+1.5, -3)):
        m.light(x, y, 13, 12, "ffdba6")


def build(m):
    Face.count = 0
    shell(m)
    crown(m)
    rooms(m)
    rooftop(m)
    marquee(m)
    base(m)
    lights(m)
