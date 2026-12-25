"""Royal Bank Plaza's north tower. Gold sawtooth bays between two granite blades."""
from math import cos, hypot, radians, sin
from art import ashlar, glass, metal, silvered, warm

# Outer corners, counterclockwise from the northwest pier. City Planning 2608.
PLAN = [(-21.89, 12.5), (-19.29, 3.76), (-20.29, 1.88), (-18.41, .87), (-15.9, -8.05),
        (-16.91, -9.93), (-15.03, -10.93), (-12.52, -19.66), (-13.52, -21.54), (-11.64, -22.54),
        (-8.94, -31.26), (-9.94, -33.14), (-8.06, -34.14), (-7.06, -32.26), (-3.41, -31.16),
        (-1.54, -37.37), (.26, -36.82), (12.27, -14.43), (14.31, -13.81), (13.69, -11.77),
        (20.41, .75), (22.45, 1.37), (21.83, 3.41), (32.55, 23.37), (32.06, 24.93), (25.87, 23),
        (24.74, 26.63), (25.74, 28.51), (23.86, 29.51), (22.86, 27.63), (13.93, 25.03),
        (12.05, 26.03), (11.05, 24.15), (2.22, 21.45), (.34, 22.45), (-.66, 20.57),
        (-9.38, 18.06), (-11.26, 19.06), (-12.26, 17.18), (-20.89, 14.38), (-22.77, 15.38),
        (-23.77, 13.5)]
PIERS = [(39, 40, 41, 0), (1, 2, 3), (4, 5, 6), (7, 8, 9), (10, 11, 12, 13), (17, 18, 19),
         (20, 21, 22), (26, 27, 28, 29), (30, 31, 32), (33, 34, 35), (36, 37, 38)]
# Sawtooth runs: start corner, pairs of narrow bays, blank granite before and after.
RUNS = {0: (3, 0, 0), 3: (3, 0, 0), 6: (3, 0, 0), 9: (3, 0, 0), 16: (5, 11.2, 0),
        19: (5, 0, 0), 22: (4, 0, 11.3), 29: (3, 0, 0), 32: (3, 0, 0), 35: (3, 0, 0), 38: (3, 0, 0)}
GRANITE = (14, 15, 23, 24)

ENTRY, FLOOR, CROWN, TOP = 9.2, 4.09, 91.04, 107.36   # 2 + 20 + 4 storeys, parapet
PEAK = 112

PLACE = dict(name="Royal Bank Plaza North Tower", at=[-79.3804, 43.64676], angle=0,
             group="attraction", view=[2, -2, 52, 17.75, 58, 235], detail=60,
             replace=[PLAN],
             lot=dict(ground=[(-25.2, 13.6), (-9.2, -35.7), (-1.9, -38.9), (1.2, -37.8), (23.6, 1),
                              (34, 23.6), (32.9, 26.3), (27, 28.9), (23.5, 31), (-23, 16.8)],
                      surface="plaza"))

GOLD = silvered("dcae58")
DARK = silvered("4b4336")
LOBBY = glass("2b2b2a")
FRAME = metal("d3c5a4")
COPING = metal("d9d2c0")
STONE = ashlar("dccbae")
JOINT = ashlar("b09d80")
ROOF = "b3a694"
PLANT = metal("a9a69d")
SHADE = metal("5d605f")
ROOM = warm("dcb062")


def outline(fine):
    """Corner list and the finish of the wall that starts at each corner."""
    ring = []
    for i, a in enumerate(PLAN):
        b = PLAN[(i+1) % len(PLAN)]
        if i not in RUNS:
            ring.append((a, STONE if i in GRANITE else DARK if i in (13, 25) else GOLD))
            continue
        pairs, before, after = RUNS[i]
        length = hypot(b[0]-a[0], b[1]-a[1])
        u, v = (b[0]-a[0])/length, (b[1]-a[1])/length
        n = pairs*2 if fine else pairs
        pitch = (length-before-after)/n
        tip = .42 if fine else .16
        ring.append((a, STONE if before else GOLD))
        for j in range(n):
            if j or before:
                out = 0 if not j else tip-pitch/2
                s = before+j*pitch
                ring.append(((a[0]+s*u+out*v, a[1]+s*v-out*u), GOLD))
            s = before+(j+.5)*pitch
            ring.append(((a[0]+s*u+tip*v, a[1]+s*v-tip*u), GOLD))
        if after:
            s = length-after
            ring.append(((a[0]+s*u, a[1]+s*v), STONE))
    return ring


def inset(ring, d):
    """Mitred inner edge of the parapet."""
    result = []
    for i, p in enumerate(ring):
        a, b = ring[i-1], ring[(i+1) % len(ring)]
        l, r = hypot(p[0]-a[0], p[1]-a[1]), hypot(b[0]-p[0], b[1]-p[1])
        n = (-(p[1]-a[1])/l, (p[0]-a[0])/l)
        q = (-(b[1]-p[1])/r, (b[0]-p[0])/r)
        k = d/(1+n[0]*q[0]+n[1]*q[1])
        result.append((p[0]+k*(n[0]+q[0]), p[1]+k*(n[1]+q[1])))
    return result


def walls(m, ring, z, top):
    for i, (a, tint) in enumerate(ring):
        w = m.wall(a, ring[(i+1) % len(ring)][0])
        low = 0 if tint in (STONE, DARK) and z == ENTRY else z
        w.panel(w.length/2, low, w.length, top-low, tint, 0)


def grid(m, ring, z, floors, step=1, height=.3):
    """Aluminium floor lines and folded corner trims."""
    for i, (a, tint) in enumerate(ring):
        if tint is not GOLD:
            continue
        w = m.wall(a, ring[(i+1) % len(ring)][0])
        for f in range(0, floors, step):
            w.panel(w.length/2, z+f*FLOOR, w.length, height, FRAME, .04)
        if m.detail:
            w.panel(.07, z, .14, floors*FLOOR, FRAME, .05)


def rooms(m, ring):
    """The same occupied offices at both scales, one narrow pane at a time."""
    for i, (a, tint) in enumerate(ring):
        if tint is not GOLD:
            continue
        w = m.wall(a, ring[(i+1) % len(ring)][0])
        for f in range(20):
            if (i*i*7+f*f*11+i*f*5+f*3) % 43 < 3:
                w.panel(w.length/2+.05, ENTRY+f*FLOOR+.55, w.length*.72, 2.75, ROOM,
                        .07 if m.detail else .62)


def entry(m):
    core = [(-18.2, 11.2), (-6.4, -30.4), (-1.6, -35.6), (0, -36), (31.6, 23), (24.4, 24.8)]
    m.prism(core, 0, ENTRY, LOBBY, cap=False)
    for ids in PIERS:
        ring = [PLAN[i] for i in ids]
        m.prism(ring, 0, ENTRY, GOLD, cap=False)
        if m.detail:
            for w in m.walls(ring)[:-1]:
                w.panel(w.length/2, 4.4, w.length, .3, FRAME, .04)
                w.panel(.08, 0, .16, ENTRY, FRAME, .05)
    if m.detail:
        for j in (0, 5):
            w = m.wall(core[j], core[(j+1) % len(core)])
            for i in range(1, 16):
                w.panel(w.length*i/16, 0, .13, ENTRY, SHADE, .04)
            w.panel(w.length/2, 4.4, w.length, .22, SHADE, .05)
            for i in (2, 3, 6, 7, 11, 14):
                w.panel(w.length*(i+.5)/16, .3, 2.1, 3.6, warm("6a5a43"), .07)
    for j in (0, 5):
        w = m.wall(core[j], core[(j+1) % len(core)])
        for t in (.25, .72):
            m.light(*w.xy(w.length*t, 1.2), 3.6, 7, "ffcb86")


def blades(m):
    """Granite course lines on the two tall end slabs."""
    ring = outline(True)
    for i, (a, tint) in enumerate(ring):
        if tint is STONE:
            w = m.wall(a, ring[(i+1) % len(ring)][0])
            for f in range(24):
                w.panel(w.length/2, ENTRY+f*FLOOR, w.length, .09, JOINT, .03)


def rooftop(m, ring):
    path = [p for p, _ in ring]
    inner = inset(path, .42)
    deck = TOP-1.05
    for i, (a, tint) in enumerate(ring):
        j = (i+1) % len(ring)
        m.quad((*a, TOP), (*path[j], TOP), (*inner[j], TOP), (*inner[i], TOP),
               STONE if tint is STONE else COPING)
        if m.detail:
            m.quad((*inner[j], deck), (*inner[i], deck), (*inner[i], TOP), (*inner[j], TOP), JOINT)
            if tint is not STONE:
                w = m.wall(a, path[j])
                w.panel(w.length/2, TOP-.75, w.length, .75, COPING, .06)
    m.cap(inner, deck, ROOF)

    turn = radians(61.8)
    c, s = cos(turn), sin(turn)
    def at(u, v):
        return 4+u*c-v*s, -4.5+u*s+v*c
    # Tapered lift house, long side parallel to the banking hall.
    house = [at(*p) for p in ((-9.6, -2.8), (5.7, -4.6), (9.4, -1.7), (9.5, 2.4), (-2.3, 4.7), (-7.6, 2.2))]
    m.prism(house, deck, PEAK, PLANT, cap="bcb5a7")
    # Open cooling plant to the west and the air handler to the north.
    m.box(*at(3.7, 11), deck, 8.6, 6.2, 2.5, SHADE, turn, top=PLANT, bottom=False)
    m.box(*at(15.4, .3), deck, 5.6, 4.3, 2.7, PLANT, turn, top=SHADE, bottom=False)
    if not m.detail:
        return
    m.edge(inset(house, .12), PEAK-.06, .13, COPING, 4)
    for u in (1, 3.7, 6.4):
        m.column(*at(u, 11), deck+2.5, 1.05, .5, FRAME, 10, cap=SHADE)
    for v in (-1.2, 1.5):
        m.column(*at(15.4, v), deck+2.7, .8, .35, SHADE, 8)
    m.box(*at(12.8, -5.2), deck, 5.2, 1.6, 1.2, PLANT, turn, bottom=False)
    for u in (11, 12.8, 14.6):
        m.column(*at(u, -5.2), deck+1.2, .58, .18, SHADE, 8)
    m.box(*at(-3.2, 14), deck, 2.6, 1.3, .9, COPING, turn, bottom=False)
    # Window-washing track, a double rail inside the parapet with corner turntables.
    track = [(-16.6, 10.7), (-4.4, -29), (1, -29.3), (26.6, 18.6), (23, 23.1)]
    for path in (track, inset(track, 1.25)):
        m.edge(path, deck+.16, .09, COPING, 3)
    for x, y in track:
        m.box(x, y, deck+.05, 1.7, 1.7, .24, FRAME, radians(17), bottom=False)
    for x, y in ((-11.4, -6), (-3, 14.8), (9.8, 18.7)):
        m.box(x, y, deck+.05, 1.7, 1.7, .24, FRAME, radians(17), bottom=False)


def build(m):
    crown = outline(False)
    offices = outline(True)
    entry(m)
    if m.detail:
        walls(m, offices, ENTRY, CROWN)
        walls(m, crown, CROWN, TOP)
        m.cap([p for p, _ in offices], CROWN, FRAME)
        m.cap([p for p, _ in offices][::-1], ENTRY, SHADE)
        grid(m, offices, ENTRY, 20)
        grid(m, crown, CROWN, 4)
        blades(m)
    else:
        walls(m, crown, ENTRY, TOP)
        grid(m, crown, ENTRY, 24, 2, .5)
    rooms(m, offices)
    rooftop(m, crown)
