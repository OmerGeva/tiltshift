"""Scotia Plaza, the red granite office tower at 40 King Street West, Toronto.

+Y runs along the broad west face, away from King Street. The plan repeats
under a half turn, so one half of the outline describes both ends.
"""
from math import hypot
from zlib import crc32
from art import Wall, along, edges, glass, metal, warm

HALF = [(-19.3, 14), (-18.45, 14.8), (-15.27, 14.8), (-15.27, 18), (-14.5, 18.8),
        (-11.25, 18.8), (-11.25, 22), (-10.48, 22.8), (-7.25, 22.8), (-7.25, 26),
        (-6.45, 26.8), (-3.22, 26.8), (-3.22, 30.05), (-2.44, 30.85), (.7, 30.85),
        (.7, 34), (1.56, 34.8), (4.72, 34.8), (4.72, 38), (5.55, 38.8),
        (14.56, 38.8), (15.37, 38), (15.37, 34.8), (18.48, 34.8), (19.3, 34.02)]
RING = (HALF + [(-x, -y) for x, y in HALF])[::-1]

PLACE = dict(name="Scotia Plaza", at=[-79.37954469, 43.64948683], angle=16.7,
             group="attraction", view=[0, 0, 138, 16.85, 58, 210], detail=62,
             replace=[RING],
             lot=dict(ground=[-20.6, -40.1, 20.6, 40.1], surface="plaza"))

GRANITE = "a9664f"
DEEP = "8a4e3f"
LEDGE = "b7785f"
GLASS = glass("33302f")
RECESS = glass("473530")
FRAME = metal("8a6458")
DECK = "c3bcb0"
GREY = metal("83868a")
ROOMS = [warm("a08a68"), warm("978a75"), warm("8f7858")]

ROOF = 274.5
BASE = 19.1
# Lower edge of each recess step, and half its width along the face.
STEPS = [(223.1, 3.1), (231.1, 6.2), (239.1, 9.3), (247.2, 12.4), (254.9, 15.5), (264, 18.6)]
DEPTH = 3.98
SIDE = 19.3
MIDDLE = 10.01      # recess centre: -10.01 on the west face, +10.01 on the east
PANE = -.15       # glass sits behind the stone, which follows the survey outline
FLOORS = [BASE + 4*i for i in range(51)]
for low, high in zip([z for z, _ in STEPS], [z for z, _ in STEPS[1:]] + [ROOF]):
    FLOORS += [low, (low+high)/2]
FLOORS.append(ROOF)


def occupied(face, bay, floor):
    n = crc32(f"{face}/{bay}/{floor}".encode()) % 1000
    # Some floors are busier than others.
    return n < (130 if crc32(f"{face}:{floor}".encode()) % 11 < 3 else 38)


def grid(m, a, b, bays, seed, first, last, width=1.9, lintel=.95, group=1):
    """Granite lattice over one dark pane. first and last index FLOORS."""
    w = Wall(m, a, b)
    low, high = FLOORS[first] if m.detail or first else 0, FLOORS[last]
    w.panel(w.length/2, low, w.length, high-low, GLASS, PANE)
    cuts = [0] + [q for s in bays for q in (s-width/2, s+width/2)] + [w.length]
    for s, e in zip(cuts[::2], cuts[1::2]):
        w.panel((s+e)/2, low, e-s, high-low, GRANITE, 0)
    for i in range(first, last+1, group):
        z = FLOORS[i]
        reach = lintel*group
        z0, z1 = max(low, z-reach), min(high, z+reach)
        if i == len(FLOORS)-1:
            z0 = ROOF-2.3
        w.panel(w.length/2, z0, w.length, z1-z0, GRANITE, -.012)
        if m.detail and first < i < last:
            # Shadow joint where two floors of stone meet.
            w.panel(w.length/2, z-.09, w.length, .18, DEEP, .02)
    for i in range(first, last):
        z, top = FLOORS[i]+lintel+.05, FLOORS[i+1]-lintel-.05
        if i == len(FLOORS)-2:
            top = ROOF-2.4
        for j, s in enumerate(bays):
            if occupied(seed, j, i):
                w.panel(s, z, width-.12, top-z, ROOMS[(i+j+seed) % 3], -.08 if group == 1 else .03)


def lobby(m, a, b, bays):
    """Tall lower floors behind the same piers. From afar grid() reaches the ground."""
    if not m.detail:
        return
    w = Wall(m, a, b)
    w.panel(w.length/2, 0, w.length, BASE, GLASS, PANE)
    cuts = [0] + [q for s in bays for q in (s-.95, s+.95)] + [w.length]
    for s, e in zip(cuts[::2], cuts[1::2]):
        w.panel((s+e)/2, 0, e-s, BASE, GRANITE, 0)
    for z, h in ((0, .7), (8.6, 1.9), (13.3, 1.9), (BASE-.95, .95)):
        w.panel(w.length/2, z, w.length, h, GRANITE, -.012)


def broad_bays(length):
    c = length/2
    inner = [c + 1.55*k for k in range(-11, 12, 2)]
    return [c-22.55, c-20.05] + inner + [c+20.05, c+22.55]


def broad_face(m, a, b, seed):
    """West or east face with its stepped V of glass."""
    w = Wall(m, a, b)
    c = w.length/2
    bays = broad_bays(w.length)
    lobby(m, a, b, bays)
    split = FLOORS.index(STEPS[0][0])
    grid(m, a, b, bays, seed, 0, split)
    for k, (low, half) in enumerate(STEPS):
        high = STEPS[k+1][0] if k < 5 else ROOF
        first = split + 2*k
        for side in (0, 1):
            s, e = (0, c-half) if side == 0 else (c+half, w.length)
            grid(m, w.xy(s), w.xy(e), [t-s for t in bays if s < t < e],
                 seed, first, first+2)
        # Back pane, the two returns, then the ledge just uncovered.
        m.quad(w.pt(c-half, low, -DEPTH), w.pt(c+half, low, -DEPTH),
               w.pt(c+half, high, -DEPTH), w.pt(c-half, high, -DEPTH), RECESS)
        for s, d0, d1 in ((c-half, 0, -DEPTH), (c+half, -DEPTH, 0)):
            r = Wall(m, w.xy(s, d0), w.xy(s, d1))
            r.panel(r.length/2, low, r.length, high-low, DEEP, 0)
            if m.detail:
                r.panel(r.length/2, low+1, 2, high-low-2.2, GLASS, .05)
        previous = STEPS[k-1][1] if k else 0
        for s, e in ((c-half, c-previous), (c+previous, c+half)):
            m.quad(w.pt(s, low), w.pt(e, low), w.pt(e, low, -DEPTH),
                   w.pt(s, low, -DEPTH), LEDGE)
        # Fine square glazing bars, coarser from a distance.
        bars = 4*(k+1) if m.detail else k+1
        for i in range(1, bars):
            w.panel(c-half+2*half*i/bars, low, .15 if m.detail else .26, high-low, FRAME, .05-DEPTH)
        rows = 4 if m.detail else 2
        for i in range(rows):
            w.panel(c, low+(high-low)*i/rows, half*2, .17 if m.detail else .3, FRAME, .06-DEPTH)
        for i in range(2):
            for j in range(round(half*2/3.1)):
                if occupied(seed+9, j, first+i):
                    w.panel(c-half+3.1*(j+.25), low+(high-low)*i/2+.3, 1.25,
                            (high-low)/4-.45, ROOMS[(i+j) % 3], .03-DEPTH)


def shaft(m):
    seed = 0
    for a, b in edges(RING):
        length = hypot(b[0]-a[0], b[1]-a[1])
        seed += 1
        if length < 2:
            m.quad((*a, 0), (*b, 0), (*b, ROOF), (*a, ROOF), GRANITE)
        elif length > 40:
            broad_face(m, a, b, seed)
        else:
            bays = [length/2] if length < 5 else [length/2-2.9, length/2, length/2+2.9]
            lobby(m, a, b, bays)
            last = len(FLOORS)-1
            grid(m, a, b, bays, seed, 0, last, group=1 if m.detail else 2)


def crown():
    """Roof outline, with the widest recess step cut from both broad faces."""
    ring = []
    half = STEPS[-1][1]
    for a, b in edges(RING):
        ring.append(a)
        length = hypot(b[0]-a[0], b[1]-a[1])
        if length > 40:
            inward = DEPTH if a[0] < 0 else -DEPTH
            p, q = (along(a, b, .5+s*half/length) for s in (-1, 1))
            ring += [p, (p[0]+inward, p[1]), (q[0]+inward, q[1]), q]
    return ring


def crane(m, x, y, dx, dy, length):
    """A parked window-washing rig on the roof track."""
    m.box(x, y, ROOF-1.2, 2.7, 3.5, 2.8, DEEP, bottom=False)
    n = hypot(dx, dy)
    tip = (x+dx*length/n, y+dy*length/n, ROOF+1.05)
    m.beam((x, y, ROOF+1.9), tip, .3, metal("8d5a4d"), 4)
    m.box(tip[0], tip[1], ROOF-1.2, .8, 2.7, 2.4, GREY, bottom=False)


def roof(m):
    from shapely.geometry import Polygon
    outline = crown()
    def inset(d):
        return list(Polygon(outline).buffer(-d, join_style="mitre").exterior.coords)[:-1]
    core = inset(.4)
    if not Polygon(core).exterior.is_ccw:
        core.reverse()
    if m.detail:
        # A plain core behind the panes closes any hairline gap at the corners.
        m.sides(core, 0, core, ROOF-1.25, DEEP)
    inner = inset(.75)
    if not Polygon(inner).exterior.is_ccw:
        inner.reverse()
    m.cap(outline, ROOF, LEDGE, [inner[::-1]])
    deck = ROOF-1.2 if m.detail else ROOF-.05
    if m.detail:
        m.sides(inner[::-1], deck, inner[::-1], ROOF, DEEP)
    m.cap(inner, deck, DECK)
    ell = [(-6.48, -12.2), (5.67, -12.2), (5.67, 4.44), (.18, 4.44), (.18, -3.96), (-6.48, -3.96)]
    m.prism(ell, ROOF-1.2, ROOF+.1, DEEP, cap="aaa294")
    m.box(-2.7, .6, ROOF-1.2, 3.86, 4.17, 2.7, LEDGE, top="a7705a", bottom=False)
    m.box(-7.3, -24.1, ROOF-1.2, 7.65, 3.87, 1.7, GREY, bottom=False)
    crane(m, -13.1, 11.2, 9, -7, 9.5)
    crane(m, 12, 31.6, -5, -9, 13)
    if m.detail:
        for d in (2.9, 4.4):
            m.edge(inset(d), ROOF-1.14, .07, "817d76", 3)
        for x, y, w, d in ((-6.5, -30.5, 3.3, 3), (-11.2, -31, 2.7, 3.2), (-9, -35.4, 6.3, 1.7)):
            m.box(x, y, ROOF-1.2, w, d, .22, glass("394247"), bottom=False)
        for x, y in ((3.6, -10.1), (5.9, -14.2), (1.3, -13.8)):
            m.box(x, y, ROOF-1.2, 1.7, 2.6, 1.35, "d4d2cb", bottom=False)
        for i in range(8):
            m.box(-7.3, -25.75+i*.47, ROOF+.5, 7.5, .16, .07, "606468", bottom=False)
        m.box(-4.7, 9.3, ROOF-1.2, .8, 9.5, .75, GREY, bottom=False)


def build(m):
    shaft(m)
    roof(m)
