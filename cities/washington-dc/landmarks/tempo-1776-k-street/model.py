"""1776 K Street NW. A 1968 office block refaced in 2026 as a hotel."""
from art import glass, metal, warm, window

PLACE = dict(
    name="Tempo by Hilton Washington DC Downtown",
    at=[-77.0412386, 38.9021911],
    angle=0,
    group="hotel",
    detail=60,
    replace=[[0, 0, 8, 8]],
    view=[-3, 1, 19, 18.35, 58, 138],
)

# Survey roof outline with its intermediate, nearly collinear points removed.
NE, NW, SW = (25.79, 14.33), (-24.77, 14.03), (-24.60, -14.89)
SE, NOTCH, EAST = (18.78, -14.65), (18.75, -9.68), (25.70, -9.64)

FRAME = metal("353b43")
PANEL = "a3aab2"
MARBLE = "e9e4db"
RUST = metal("8a4431")
PANE = glass("627a8d")
WOOD = "a87650"
ROOMS = [window("6b6259"), warm("5e564f"), window("645f5c")]

CANOPY = 4.55
LEVELS = [7.9, 17.2, 26.5, 35.8]   # the frames hold three floors each
FLOOR = 3.1
ROOF = 39.75                       # surveyed median
BACK = -.62                        # window plane behind the survey line


class Front:
    """A street wall measured from the northwest corner. out > 0 is the street."""
    def __init__(self, m, a, b, from_start):
        self.m, self.w, self.start = m, m.wall(a, b), from_start
        self.length = self.w.length

    def s(self, u):
        return u if self.start else self.length-u

    def panel(self, u0, u1, z0, z1, paint, out):
        self.w.panel(self.s((u0+u1)/2), z0, u1-u0, z1-z0, paint, out)

    def slant(self, low, high, z0, z1, paint, o0, o1=None):
        """Upright face. low and high give u limits. o0, o1 are depths at each."""
        o1 = o0 if o1 is None else o1
        p = [(low[0], z0, o0), (low[1], z0, o1), (high[1], z1, o1), (high[0], z1, o0)]
        if not self.start:
            p = [p[1], p[0], p[3], p[2]]
        self.m.quad(*[self.w.pt(self.s(u), z, o) for u, z, o in p], paint)

    def bar(self, u0, u1, z0, z1, paint, o0, o1):
        self.w.box(self.s((u0+u1)/2), z0, u1-u0, o1-o0, z1-z0, paint, (o0+o1)/2)

    def leg(self, low, high, z0, z1, paint, o0, o1):
        """A tapered pier with exposed front and flanks."""
        self.slant(low, high, z0, z1, paint, o1)
        for i in (0, 1):
            a, b = self.s(low[i]), self.s(high[i])
            q = [self.w.pt(a, z0, o0), self.w.pt(a, z0, o1),
                 self.w.pt(b, z1, o1), self.w.pt(b, z1, o0)]
            self.m.quad(*(q if (i == 0) == self.start else q[::-1]), paint)


def occupied(k, bay, floor):
    n = (bay*37+floor*61+k*23+bay*floor*11) % 101
    return ROOMS[n % 3] if n < 19 else None


def rooms(f, k, bay, u0, u1, z0, z1, out):
    """One dark strip with a few separate lit rooms at both scales."""
    f.panel(u0, u1, z0, z1, PANE, out)
    n = round((z1-z0)/FLOOR)
    h = (z1-z0)/n
    for i in range(n):
        z = z0+i*h
        paint = occupied(k, bay, round(z/FLOOR))
        if paint:
            f.panel(u0+.06, u1-.06, z+.42, z+h-.16, paint, out+.05)
        if f.m.detail:
            f.panel(u0, u1, z-.12, z+.26, FRAME, out+.10)


def framed(f, k, start, count, step, levels, corner=False):
    """Dark grid with angled perforated-metal panels beside each window."""
    end = start+count*step
    # One wall owns the square where two bands meet at the corner.
    lead = start if not corner else (-BACK if f.start else -.27)
    for z0, z1 in zip(levels, levels[1:]):
        for i in range(count):
            u = start+i*step
            if corner and i == 0:
                rooms(f, k, i, .10, step-.36, z0+.25, z1-.25, -.10)
            else:
                rooms(f, k, i, u, u+step-1.24, z0, z1, BACK+.05)
                f.slant((u+step-1.24, u+step-.33), (u+step-1.24, u+step-.33),
                        z0, z1, PANEL, BACK+.05, .06)
            f.bar(u+step-.34, u+step, z0, z1, FRAME, BACK, .12)
        f.bar(lead, end, z1-.27, z1+.27, FRAME, BACK, .27)
    f.bar(lead, end, levels[0]-.27, levels[0]+.27, FRAME, BACK, .27)
    if not corner:
        f.bar(start-.12, start+.24, levels[0], levels[-1], FRAME, BACK, .27)


def marble(f, k, start, count, step, z0, z1):
    """Preserved prow-shaped piers, unbroken from the canopy to the terrace."""
    for i in range(count):
        u = start+i*step
        rooms(f, k, 20+i, u+.40, u+step-.40, z0, z1, BACK+.05)
    for i in range(count+1):
        u = start+i*step
        lo, hi = (u if i == 0 else u-.42), (u if i == count else u+.42)
        if lo < u:
            f.slant((lo, u), (lo, u), z0, z1, MARBLE, BACK, .06)
        if hi > u:
            f.slant((u, hi), (u, hi), z0, z1, MARBLE, .06, BACK)
    f.bar(start, start+count*step, z1-.22, z1+.27, FRAME, BACK, .02)


def lobby(f, start, end, out, step, z1, gap=0):
    """Dark mullions and separately lit public rooms."""
    n = max(1, round((end-start)/step))
    d = (end-start)/n
    for i in range(n):
        a, b = start+i*d, start+(i+1)*d
        f.panel(a+.08, b-.08, .35, 3.75, PANE if gap and i % gap == 1 else ROOMS[i % 3], out+.05)
        if z1 > 6:
            f.panel(a+.08, b-.08, 4.5, z1, ROOMS[1] if i % 3 == 0 else PANE, out+.05)
        if f.m.detail:
            f.panel(a-.08, a+.08, .1, z1, FRAME, out+.12)


def build(m):
    north = Front(m, NE, NW, False)
    west = Front(m, NW, SW, True)
    n, w = north.length/20, 2.63
    block, middle = 8*n, 14*n
    turn = 8*w

    # Main shell. The two lower floors step back below the northwest frame.
    # The corners follow the slightly skewed survey walls.
    x0, y1 = NW[0]-BACK, NW[1]+BACK
    southwest, southeast = (SW[0]-BACK, SW[1]+.36), (SE[0], SE[1]+.36)
    northeast = (EAST[0], NE[1]+BACK)
    shell = [southwest, southeast, NOTCH, EAST, northeast, (x0, y1)]
    cut_x, cut_y = NW[0]+block, SW[1]+(west.length-turn)
    cut_n, cut_w = north.w.xy(north.s(block), BACK), west.w.xy(turn, BACK)
    low = [southwest, southeast, NOTCH, EAST, northeast, cut_n,
           north.w.xy(north.s(block), BACK-2.2), (x0+2.2, y1-2.2),
           west.w.xy(turn, BACK-2.2), cut_w]
    m.prism(low, -1.8, LEVELS[0]-.1, FRAME, cap=False)
    m.prism(shell, LEVELS[0]-.1, LEVELS[-1]+.1, FRAME, cap="8b8b87")
    # Soffit over the open corner.
    z = LEVELS[0]-.27
    for a, b, c, d in ((x0, cut_x, y1-2.2, NW[1]+.2), (NW[0]-.2, x0+2.2, cut_y, NW[1]+.2)):
        m.quad((a, d, z), (b, d, z), (b, c, z), (a, c, z), "76513c")

    # Two frames flank the old marble bays on K Street. One wraps the corner.
    framed(north, 0, 0, 8, n, LEVELS, corner=True)
    marble(north, 1, block, 6, n, CANOPY+.5, LEVELS[-1])
    framed(north, 2, middle, 6, n, [CANOPY+.5]+LEVELS[1:])
    framed(west, 3, 0, 8, w, LEVELS, corner=True)
    marble(west, 4, turn, 3, (west.length-turn-.1)/3, CANOPY+.5, LEVELS[-1])

    # Public rooms, canopies and the V-shaped columns.
    lobby(north, 2.9, block, BACK-2.2, 2.4, 7.3)
    lobby(west, 2.9, turn, BACK-2.2, 2.4, 7.3)
    lobby(north, block+.2, north.length-.3, BACK, 2.5, 4.4, gap=3)
    lobby(west, turn+.2, west.length-.3, BACK, 2.5, 4.4, gap=2)
    for f, step in ((north, n), (west, w)):
        for j in range(4):
            u = step*(2*j+1)
            f.leg((u-.55, u+.55), (u-1.0, u+1.0), -1.8, CANOPY+.1, RUST, -.85, -.05)
            for q in (-1, 1):
                a, b = sorted((u+q*.12, u+q*1.0)), sorted((u+q*.72, u+q*1.55))
                f.leg(a, b, CANOPY+.1, LEVELS[0]-.2, RUST, -.85, -.05)
    north.bar(-1.9, north.length-.2, CANOPY, CANOPY+.46, FRAME, .85, 1.9)
    west.bar(-.85, turn+1.6, CANOPY, CANOPY+.46, FRAME, .85, 1.9)
    north.bar(block, north.length-.2, CANOPY, CANOPY+.46, FRAME, BACK, .85)
    west.bar(turn, turn+1.6, CANOPY, CANOPY+.46, FRAME, BACK, .85)
    north.bar(block+2.1*n, block+3.9*n, CANOPY-.28, CANOPY+.62, metal("23282e"), .7, 2.15)
    if m.detail:
        for f, step in ((north, n), (west, w)):
            for j in range(4):
                u = step*(2*j+1)
                f.bar(u-.16, u+.16, CANOPY+.08, CANOPY+.36, FRAME, -.05, .85)
        # Blank blade sign, without lettering.
        west.bar(.42, .62, 10.1, 16.1, metal("23282e"), .55, 1.75)
        for z in (11.2, 14.9):
            west.bar(.47, .57, z, z+.13, FRAME, -.1, .55)

    # South elevation on the alley. Its present finish is an estimate.
    alley = m.wall((SW[0], SW[1]), SE)
    count = 17
    step = alley.length/count
    for i in range(count):
        s = (i+.5)*step
        crest = LEVELS[-1] if i == 0 else ROOF-.75
        alley.panel(s, .3, step-.7, crest-.3, PANE, -.30)
        for j in range(1, 12):
            paint = occupied(5, i, j)
            z = CANOPY+(j-1)*FLOOR
            if paint and z+FLOOR < crest+.4:
                alley.panel(s, z+.45, step-.82, FLOOR-.75, paint, -.24)
            if m.detail and z < crest:
                alley.panel(s, z-.14, step-.6, .5, "55595c", -.20)
    for i in range(count+1):
        s = min(max(i*step, .35), alley.length-.35)
        alley.box(s, -1.8, .7, .36, (LEVELS[-1]+.3 if i == 0 else ROOF-.6)+1.8, MARBLE, -.18)

    # Recessed top floor. The corner stays open as a terrace under the roof.
    tx, ty = NW[0]+13.5, NW[1]-6.8
    sx, sy = NW[0]+1.6, SW[1]+7.9
    top = [(sx, SW[1]+.36), southeast, NOTCH, EAST, (EAST[0], NW[1]-2.3),
           (tx, NW[1]-2.3), (tx, ty), (sx+1.6, ty), (sx+1.6, sy), (sx, sy)]
    m.prism(top, LEVELS[-1]+.1, ROOF-.6, metal("51585e"), cap=False)
    for (a, b), bays in (((top[4], top[5]), 14), ((top[5], top[6]), 2),
                         ((top[6], top[7]), 4), ((top[7], top[8]), 5)):
        g = m.wall(a, b)
        d = g.length/bays
        for i in range(bays):
            lit = (i*5+bays) % 7 < 2
            g.panel((i+.5)*d, LEVELS[-1]+.45, d-.2, 2.55, ROOMS[i % 3] if lit else PANE, .05)
    roof = [(SW[0]+1.4, SW[1]-.05), (SE[0], SE[1]-.05), NOTCH, EAST, (NE[0]-.05, NE[1]+.2),
            (NW[0]-.2, NW[1]+.2), (NW[0]-.2, cut_y), (SW[0]+1.4, cut_y)]
    m.prism(roof, ROOF-.6, ROOF, FRAME, cap="77787a")
    z = ROOF-.62
    for a, b, c, d in ((tx, EAST[0], NW[1]-2.3, NW[1]+.1), (NW[0]-.1, tx, ty, NW[1]+.1),
                       (NW[0]-.1, sx+1.6, cut_y, ty)):
        m.quad((a, d, z), (b, d, z), (b, c, z), (a, c, z), WOOD)
    for x, y in ((NW[0]+1.1, NW[1]-1.1), (NW[0]+7.3, NW[1]-1.1), (NW[0]+1.1, NW[1]-7.0)):
        m.box(x, y, LEVELS[-1]+.1, .3, .3, ROOF-LEVELS[-1]-.7, FRAME, top=False, bottom=False)

    # Raised roof rim, broad plant room and its twin-fan cooling tower.
    for a, b in zip(roof, roof[1:]+roof[:1]):
        e = m.wall(a, b)
        e.box(e.length/2, ROOF, e.length, .24, .3, FRAME, -.13)
    penthouse(m)


def penthouse(m):
    """Position is judged by eye. The surveyed maximum bounds its height."""
    left, right, low, high, top = -12.3, 19.2, -9.2, 2.5, 46.4
    m.prism([(left, low), (right, low), (right, high), (left, high)],
            ROOF, top, "b9b5aa", cap="6d6e6f")
    for x, y, a, b in ((3.45, low, 31.5, .25), (3.45, high, 31.5, .25),
                       (left, -3.35, .25, 11.7), (right, -3.35, .25, 11.7)):
        m.box(x, y, top, a, b, .32, "d3d0c6")
    m.box(16.2, -4.6, top, 3.3, 7.4, 1.45, metal("929ca3"))
    for y in (-6.4, -2.8):
        m.column(16.2, y, top+1.45, 1.38, .34, metal("596168"), 14 if m.detail else 8, cap="30363b")
    if not m.detail:
        return
    for y in (-6.4, -2.8):
        for a in (.4, 1.97):
            m.box(16.2, y, top+1.81, 2.5, .26, .05, metal("b8c0c4"), a)
    south = m.wall((left, low), (right, low))
    for s in (6, 14, 25):
        south.panel(s, ROOF+1.8, 3.6, 2.5, metal("69717a"), .05)
        for k in range(4):
            south.panel(s, ROOF+2.1+k*.58, 3.3, .12, "b7bab9", .10)
    m.box(12.6, -8.1, top, 1.4, 1.1, .8, metal("a7adaf"))
    m.box(-5.4, -1.2, top, 1.7, 1.4, .9, metal("a7adaf"))
    # Paver walks and small vents on the dark membrane roof.
    m.box(1.5, 8.6, ROOF, 44, 1.2, .07, "a6a59f", bottom=False)
    m.box(-18.4, -2.1, ROOF, 1.2, 20.2, .07, "a6a59f", bottom=False)
    for x, y in ((-7, 6), (5.8, 5.4), (14, 11.4), (22.4, 3)):
        m.box(x, y, ROOF, .8, .8, .75, metal("a7adaf"), bottom=False)
