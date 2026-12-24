"""William P. Hobby Jr. State Office Building · Austin, Texas.

Three offices from three architects on one plaza. A stepped bronze glass tower
with red spandrels, a terraced stucco block and a wedge of pale concrete.
Coordinates are true east and north. Roof tiers repeat on a 3.5 m storey.
"""
from math import hypot, sin
from art import glass, metal, pavers, warm, washed

CREAM = "d9ccb3"
STUCCO = "d2bf9e"
TRIM = "e6dbc4"
ROOF = "aaa9a5"
PALE = "c9c3b6"
RED = metal("96352f")
ROOFRED = metal("a5483f")
BRONZE = glass("3a4156")
DARK = glass("232a38")
SHADE = "2c2b30"
PIPE = metal("a9b4b3")
WARM = warm("e8b778")

# Offices stand at 5.2 m plus whole storeys. The top one is a little taller.
FLOORS = [5.2, 8.7, 12.2, 15.7, 19.2, 22.7, 26.2, 29.7, 33.2, 36.7, 40.2, 43.7, 47.4]

PODIUM = [(-19.2, 51.8), (.2, 12.8), (-14.5, 5.4), (-26, 26.3), (-40.3, 18.4), (-43.4, 8.5),
          (-46.6, -.5), (-49.4, -12), (-49.8, -17.5), (-47.4, -23.6), (-38, -28.6),
          (-36, -30.6), (-28.4, -31.8), (-22, -33.9), (13, -45.2), (27.2, -37.6),
          (28.8, -31.6), (43, 13.2), (41.2, 16.4), (44.3, 27.4), (31.2, 35.6), (-7.5, 48.6)]

# The concrete block. A long prow points at Fourth and Lavaca.
WEST = [(-7.5, 49), (9.4, 15), (16.5, 2.7)]
NORTH_LOW = WEST + [(23.4, -12.8), (29.4, -23.6), (34.5, -6), (38.6, 1), (41, 14.6), (44.3, 27.4), (32, 35.5)]
NORTH_STEP = [(20.4, -4), (23.4, -12.8), (30.4, -9.2)]
NORTH_MID = WEST + [(20.4, -4), (30.4, -9.2), (34.7, -5), (38.2, 5), (40, 15), (39.6, 21), (32, 35.5)]
NORTH_TOP = WEST + [(26.6, -.8), (38.2, 5.6), (40.2, 14.6), (39.7, 20.8), (31.4, 35.7)]
PROW = [(39.6, 21), (44.3, 27.4), (50.4, 30.6), (32, 35.5)]
PENT = [(4, 31.3), (10, 17), (13, 17.7), (16.5, 16.3), (19.4, 8.8), (24.4, 6.3),
        (31.6, 9), (33.7, 12), (27.3, 26.3), (22.3, 30.6), (10, 33.8)]

# Stucco terraces along Guadalupe, widest at street level.
WEST_TIERS = [
    (5.2, 8.7, [(-26.4, 21), (-38.6, 15.4), (-42.7, 4.9), (-45.5, 0), (-49.4, -12), (-49.8, -17.5),
                (-47.4, -23.6), (-38, -28.6), (-36, -30.6), (-28.4, -31.6), (-22, -33.7), (-18, -20), (-18.8, 0), (-23, 16)]),
    (8.7, 12.2, [(-27.4, 17.4), (-39.1, 11.6), (-43, 3), (-47.2, -3), (-49.3, -12), (-49.7, -17.4),
                 (-47.3, -23.4), (-38, -28.4), (-28.4, -28.6), (-22, -33.4), (-18, -20), (-18.8, 0), (-23.2, 16.2)]),
    (12.2, 15.7, [(-27.4, 14.6), (-38.4, 10.6), (-39.6, 7), (-46, -3.7), (-46.4, -12), (-45.3, -19.4),
                  (-42.4, -25.8), (-37, -28), (-27, -27.6), (-20.6, -33), (-18, -20), (-17.8, 0), (-21, 8.4)]),
    (15.7, 19.2, [(-27.4, 14.5), (-38.3, 10.5), (-39.5, 7), (-45.9, -3.7), (-46.3, -12), (-45.2, -19.4),
                  (-42.4, -25.6), (-37, -25.8), (-25.6, -22.4), (-24.5, -10), (-18.8, -.9), (-21, 7)]),
]
WEST_PENT = [(-33.8, 3), (-39.5, -.2), (-41.3, -6.6), (-35.6, -21.6), (-30.6, -19.4), (-25.6, -11.6), (-30.6, -4)]


def cross(a, b, c, d):
    """Intersection of two edge lines."""
    ux, uy, vx, vy = b[0]-a[0], b[1]-a[1], d[0]-c[0], d[1]-c[1]
    t = ((c[0]-a[0])*vy-(c[1]-a[1])*vx)/(ux*vy-uy*vx)
    return a[0]+ux*t, a[1]+uy*t


def tower(north=0, south=0, chamfer=0):
    """Six-sided plan with its two stepped ends drawn in by metres."""
    ring = [(4.4, 10.2), (-13.4, 1.3), (-22, -22.3), (-19, -30), (9.4, -41.9), (28.4, -31.6)]
    n = len(ring)
    lines = []
    for i, off in enumerate((north, 0, chamfer, 0, south, 0)):
        a, b = ring[i], ring[(i+1) % n]
        k = hypot(b[0]-a[0], b[1]-a[1])
        dx, dy = -(b[1]-a[1])/k*off, (b[0]-a[0])/k*off
        lines.append(((a[0]+dx, a[1]+dy), (b[0]+dx, b[1]+dy)))
    return [cross(*lines[i-1], *lines[i]) for i in range(n)]


def inside(p, ring):
    x, y = p
    odd = False
    for (a, b), (c, d) in zip(ring, ring[1:]+ring[:1]):
        if (b > y) != (d > y) and x < (c-a)*(y-b)/(d-b)+a:
            odd = not odd
    return odd


def build(m):
    solids = []

    def solid(ring, z, top, paint, cap=ROOF):
        m.prism(ring, z, top, paint, cap)
        solids.append((ring, z, top))

    def open_at(w, s, z, out=.6):
        p = w.xy(s, out)
        return not any(lo < z < hi and inside(p, ring) for ring, lo, hi in solids)

    # Tower tiers: storey range, setback at the plaza end, setback at the south end.
    tiers = [(5.2, 33.2, 0, 0), (33.2, 36.7, 1.5, 0), (36.7, 40.2, 3, 1.3),
             (40.2, 43.7, 4.5, 2.6), (43.7, 47.4, 6, 3.9)]
    solid(PODIUM, -2.4, 5.2, STUCCO, PALE)
    # Low links between the three blocks.
    solid([(-22, -33.7), (13, -45), (27, -37.5), (28.6, -31.6), (23.4, -12.8), (9.4, 15), (4.4, 10.2), (-18, -20)],
          5.2, 8.72, STUCCO, PALE)
    solid([(-21, 8.2), (-24.6, -10), (-25.7, -22.4), (-20.6, -33), (-8, -36.5), (-13.4, 1.3)], 8.72, 15.72, STUCCO, PALE)
    solid(NORTH_LOW, 5.2, 15.7, CREAM)
    solid(NORTH_STEP, 15.7, 19.2, CREAM)
    solid(NORTH_MID, 15.7, 26.2, CREAM)
    solid([(16.5, 2.7), (20.4, -4), (26.6, -.8)], 26.2, 29.7, CREAM)
    solid(NORTH_TOP, 26.2, 33.5, CREAM)
    solid(PROW, 22.7, 26.2, CREAM)
    m.cap(PROW[::-1], 22.7, TRIM)
    for i, (z, top, ring) in enumerate(WEST_TIERS):
        solid(ring, z, top, STUCCO, PALE)
    for z, top, a, b in tiers:
        solid(tower(a, b, 2.6 if z == 40.2 else 0), z, top, BRONZE, "8f8b89")
    # The upper floors oversail the open corner balcony.
    ring, hollow = tower(6, 3.9), tower(4.5, 2.6, 2.6)
    m.cap([ring[3], ring[2], hollow[2], hollow[3]], 43.7, SHADE)

    glazed_tower(m, tiers, open_at)
    concrete(m, open_at)
    terraces(m, open_at)
    street(m, open_at)
    roofs(m)
    plaza(m)


def glazed_tower(m, tiers, open_at):
    for z, top, a, b in tiers:
        ring = tower(a, b, 2.6 if z == 40.2 else 0)
        levels = [f for f in FLOORS if z <= f < top]
        for k, w in enumerate(m.walls(ring)):
            for f in levels:
                if not open_at(w, w.length/2, f+1.8):
                    continue
                w.panel(w.length/2, f, w.length, .4, RED, .06)
                if m.detail:
                    w.panel(w.length/2, f+2.02, w.length, .15, RED, .06)
            n = max(2, round(w.length/(1.9 if m.detail else 5.7)))
            low = z
            while low < top-1 and not open_at(w, w.length/2, low+1.8):
                low += 3.5
            if low < top-1:
                for i in range(1, n):
                    w.panel(w.length*i/n, low, .1 if m.detail else .16, top-low, metal("6d5a5c"), .045)
            # A few rooms are lit, at the same places in both versions.
            step = w.length/max(2, round(w.length/1.9))
            for j, f in enumerate(levels):
                for i in range(int(w.length/step+.1)):
                    if (i*7+FLOORS.index(f)*11+k*5) % 23 in (0, 9) and open_at(w, step*(i+.5), f+1.8):
                        w.panel(step*(i+.5), f+.62, step-.26, 1.32, WARM, .05)
        m.edge(ring, top-.02, .17, RED, 4 if m.detail else 3)
        # Rails on the stepped terraces at both ends.
        if m.detail and 33.2 <= top < 47:
            for k in (0, 4):
                w = m.walls(ring)[k]
                for h in (.45, .85):
                    m.beam(w.pt(.2, top+h, -.14), w.pt(w.length-.2, top+h, -.14), .055, RED, 4)
    # Two columns stand at the open southwest corner.
    x = tower(4.5, 2.6)
    for px, py in (x[2], x[3]):
        m.column(px*.985, py*.985, 40.2, .42, 3.5, RED, 8 if m.detail else 5, cap=False)
    m.cap(tower(4.5, 2.6), 40.22, "8f8b89")
    if m.detail:
        w = m.wall(x[2], x[3])
        for h in (.4, .75, 1.1):
            m.beam(w.pt(0, 40.2+h, -.12), w.pt(w.length, 40.2+h, -.12), .06, RED, 4)
    # Recessed double-height lobby above the plaza terrace.
    w = m.walls(tower())[0]
    s = w.length/2
    w.panel(s, 5.3, 13.4, 5.9, SHADE, .1)
    for t in (-4.4, 0, 4.4):
        w.panel(s+t, 5.4, 3.3, 5.1, DARK, .15)
    w.box(s, 11.1, 14.2, .5, .5, RED, .2)
    for t in (-2.2, 2.2):
        m.column(*w.xy(s+t, .55), 5.2, .4, 5.95, RED, 8 if m.detail else 5, cap=False)


def concrete(m, open_at):
    """Punched windows in panels, two narrow openings then one broad one."""
    def dress(ring, low, high, skip=()):
        for k, w in enumerate(m.walls(ring)):
            if w.length < 3 or k in skip:
                continue
            n = max(1, round((w.length-1.2)/2.75))
            step = (w.length-1.2)/n
            for f in FLOORS:
                if not low <= f < high:
                    continue
                for i in range(n):
                    s = .6+step*(i+.5)
                    if not (open_at(w, s-.8, f+1.8) and open_at(w, s+.8, f+1.8)):
                        continue
                    wide = step-(.42 if i % 4 == 1 else .95)
                    paint = WARM if (i*5+FLOORS.index(f)*13+k*7) % 29 in (0, 12) else DARK
                    if m.detail:
                        w.panel(s, f+.78, wide+.34, 2.16, TRIM, .035)
                    w.panel(s, f+.9, wide, 1.88, paint, .06)
                    if m.detail and i % 4 == 1:
                        w.panel(s, f+.9, .12, 1.88, RED, .1)
                if m.detail and open_at(w, w.length/2, f+1.8):
                    w.panel(w.length/2, f-.04, w.length, .09, "b7a98f", .03)
    dress(NORTH_LOW, 8.7, 15.7)
    dress(NORTH_STEP, 15.7, 19)
    dress(NORTH_MID, 15.7, 26)
    dress(NORTH_TOP, 26.2, 33)
    dress([(16.5, 2.7), (20.4, -4), (26.6, -.8)], 26.2, 29)
    # Corner balconies stacked at the sharp west end.
    ring = NORTH_TOP
    for w, side in ((m.wall(ring[0], ring[1]), 0), (m.wall(ring[-1], ring[0]), 1)):
        s = w.length-1.95 if side else 1.95
        for f in FLOORS[2:8]:
            w.panel(s, f+.7, 2.9, 2.35, SHADE, .11)
            if m.detail:
                for h in (.95, 1.25, 1.55):
                    w.panel(s, f+h, 2.9, .09, RED, .16)
    # Glass galleries descend from the west face to the plaza terrace.
    w = m.wall(WEST[0], WEST[1])
    for out, low, top in ((5.6, 5.2, 8.2), (4.1, 8.2, 11.6), (2.6, 11.6, 14.85)):
        plan = [w.xy(5.6, 0), w.xy(5.6, out), w.xy(32.2, out), w.xy(32.2, 0)]
        m.prism(plan, low-.05, top, CREAM, TRIM)
        for q in m.walls(plan)[:3]:
            q.panel(q.length/2, top-2.05, q.length-.3, 1.62, DARK, .05)
            q.panel(q.length/2, top-.3, q.length, .3, TRIM, .09)
            if m.detail:
                n = max(1, round(q.length/2.2))
                for i in range(n+1):
                    q.panel(.15+(q.length-.3)*i/n, top-2.05, .12, 1.62, RED, .08)
    # The prow is a flying terrace on a single post.
    m.column(47.2, 30.5, -1, .42, 23.7, CREAM, 8 if m.detail else 5, cap=False)


def terraces(m, open_at):
    for j, (z, top, ring) in enumerate(WEST_TIERS):
        for k, w in enumerate(m.walls(ring)):
            if w.length < 2.6 or not open_at(w, w.length/2, z+1.8):
                continue
            n = max(1, int((w.length-1)/1.75))
            step = (w.length-1)/n
            for i in range(n):
                # Bays gather into clusters with plain wall between them.
                if n > 3 and (i+j) % 5 == 4:
                    continue
                s = .5+step*(i+.5)
                if not (open_at(w, s-.5, z+1.8) and open_at(w, s+.5, z+1.8)):
                    continue
                paint = WARM if (i*3+j*11+k*5) % 19 == 0 else DARK
                w.panel(s, z+1.0, 1.22, 1.72, paint, .055)
                if m.detail:
                    w.panel(s, z+.45, 1.05, .32, SHADE, .055)
            if m.detail:
                for i in range(max(1, round(w.length/6))):
                    s = w.length*(i+.5)/max(1, round(w.length/6))
                    for t in (-1.05, 0, 1.05):
                        if abs(t) < w.length/2-.7:
                            w.panel(s+t, top-.42, .8, .2, "806f58", .05)
            # Red pipe rails trace every terrace edge.
            m.beam(w.pt(0, top+.42, -.1), w.pt(w.length, top+.42, -.1), .1, RED, 4 if m.detail else 3)
    # Deep loggias face the corner of Third and Guadalupe.
    for a, b in ((WEST_TIERS[0][2][5], WEST_TIERS[0][2][6]), (WEST_TIERS[0][2][6], WEST_TIERS[0][2][7])):
        w = m.wall(a, b)
        w.panel(w.length/2, 5.75, w.length-1, 2.45, SHADE, .1)


def street(m, open_at):
    """Tall openings between plain piers at the pavement."""
    for k, w in enumerate(m.walls(PODIUM)):
        if w.length < 3.4:
            continue
        n = max(1, round(w.length/4))
        step = w.length/n
        for i in range(n):
            s = step*(i+.5)
            tall = k in (18, 19, 20)
            w.panel(s, .1, step-1.05, 4.2 if tall else 3.5, DARK, .05)
            if m.detail:
                w.panel(s, 2.9, step-1.05, .12, RED if k < 4 else "5b554f", .08)
            if i % 3 == 1:
                m.light(*w.xy(s, .8), 3.1, 3.6, "ffc27d")
        if k in (0, 1, 2, 3, 4, 5, 6):
            m.beam(w.pt(0, 5.72, -.12), w.pt(w.length, 5.72, -.12), .11, RED, 4 if m.detail else 3)
    # Red drum and door at the Fourth Street corner of the terrace.
    m.box(-12.7, 49, 5.2, 5.6, 2.8, 3.2, ROOFRED, -.33)
    m.column(-15.4, 49.9, 5.2, 1.4, 3.2, ROOFRED, 12 if m.detail else 6)
    # Low wall and rail beside the ramp on Guadalupe.
    path = [(-53.4, -12), (-45.6, 12), (-41.3, 23.4)]
    for a, b in zip(path, path[1:]):
        w = m.wall(a, b)
        w.box(w.length/2, -1.6, w.length, .4, 2.65, STUCCO)
        m.beam(w.pt(0, 1.4, 0), w.pt(w.length, 1.4, 0), .08, RED, 4 if m.detail else 3)


def curb(m, ring, z, h=.55, paint=TRIM):
    """Parapet, drawn as a slim standing rim."""
    for w in m.walls(ring):
        w.box(w.length/2, z, w.length, .32, h, paint, -.18)


def roofs(m):
    curb(m, NORTH_TOP, 33.5, .5)
    m.prism(PENT, 33.5, 38.6, CREAM, "b9b7b1")
    curb(m, WEST_TIERS[-1][2], 19.2, .5, STUCCO)
    m.prism(WEST_PENT, 19.2, 23.55, STUCCO, "b9b4aa")
    # Louvres and plant in the north enclosure.
    m.box(22.4, 13, 38.6, 5.2, 6.2, .5, "7c7f80", -.35, top=SHADE)
    for x, y in ((21.3, 14.6), (23.6, 11.4)):
        m.column(x, y, 38.7, 1.05, .95, "cfd0cb", 12 if m.detail else 6, cap=SHADE)
    for x, y in ((-37.3, -14.3), (-34.7, -16.6)):
        m.box(x, y, 23.55, 2.1, 2.6, .8, "9a9a96", .48, top=SHADE)
    m.box(-32.7, -6.6, 23.55, 2.4, 3.2, 1.05, "d2d0c8", .48)
    # Tower penthouse, then the red screen folded round an open plant yard.
    pent = [(8.4, .2), (-8, -8.4), (4.6, -34.6), (23.8, -25.2)]
    m.prism(pent, 47.4, 53.05, ROOFRED, "a7a6a5")
    m.edge(pent, 53.05, .16, RED, 4 if m.detail else 3)
    for a, b, h in (((-8, -8.6), (-14, -31.6), 53.05), ((-14, -31.6), (4.4, -36), 52)):
        w = m.wall(a, b)
        w.box(w.length/2, 47.4, w.length, .7, h-47.4, ROOFRED)
    m.box(-6.3, -25.6, 47.4, 6.6, 5.4, 6.75, "b4b8b8", .28, top="8c9191")
    for t in (-1.6, 1.6):
        m.column(-6.3+t, -25.6+t*.29, 54.15, 1.2, .4, "d3d5d2", 12 if m.detail else 6, cap=SHADE)
    if m.detail:
        for a, b in ((pent[0], pent[1]), (pent[3], pent[0])):
            w = m.wall(a, b)
            for i in range(1, round(w.length/1.9)):
                w.panel(w.length*i/round(w.length/1.9), 47.7, .1, 5.2, RED, .05)
        for x, y in ((12, -9), (9, -21), (16.5, -20)):
            m.box(x, y, 53.05, 1.5, 1.2, .55, "c5c7c4", .5)
        for x, y in ((3, 41), (15, 38.6), (35, 24), (33, 4.6)):
            m.box(x, y, 33.5, 1.4, 1.4, .6, "c4c2bb", -.33)


def plaza(m):
    """Pipe pergola over planters, with the banded paving kept low."""
    n = 5 if m.detail else 3
    outer = m.wall((-23.4, 49.9), (-4, 14.2))
    inner = m.wall((-20.8, 28.2), (-12.6, 9.8))
    m.beam(outer.pt(0, 4.4), outer.pt(outer.length, 4.4), .28, PIPE, n+1)
    m.beam(inner.pt(0, 4.4), inner.pt(inner.length, 4.4), .28, PIPE, n+1)
    for i in range(7):
        m.column(*outer.xy(outer.length*(i+.1)/6.2), -.8, .34, 5.2, PIPE, n+2, cap=False)
    for i in range(4):
        m.column(*inner.xy(inner.length*(i+.1)/3.2), -.8, .34, 5.2, PIPE, n+2, cap=False)
    for i in range(12 if m.detail else 6):
        t = (i+.5)/(12 if m.detail else 6)
        a, b = inner.pt(inner.length*t, 4.55), outer.pt(outer.length*(.545+.455*t), 4.55)
        m.beam(a, b, .13, PIPE, 4 if m.detail else 3)
    for t in (.12, .32, .52, .7, .88):
        x, y = outer.xy(outer.length*t, -1.7)
        m.box(x, y, -.8, 4.6, 1.7, 1.35, "c4c3bb", outer.angle, top="71804f")
    if m.detail:
        with m.drape():
            for k in range(4):
                def edge(j, side):
                    s, q = j*2.4, 2.9*k+.65*side+.8*sin(j*.85)
                    return -27+.45*s-.89*q, 46.5-.89*s-.45*q, .07
                for j in range(9-k):
                    m.quad(edge(j, 1), edge(j+1, 1), edge(j+1, -1), edge(j, -1), pavers("d6c9a8"))
    # Three red flagstaffs on the west side of the entrance.
    for i in range(3):
        x, y = -27.8-i*1.7, 28.6-i*.95
        m.column(x, y, -.6, .13, 11, RED, 5, .07)
        w = m.wall((x, y), (x+2.1, y+.7))
        if i == 0:
            for q, paint in ((0, washed("a8393e")), (1, washed("f0ece2")), (2, washed("a8393e"))):
                for side in (1, -1):
                    f = w if side > 0 else m.wall(w.b, w.a)
                    f.panel(f.length/2, 8.7+q*.44, f.length, .44, paint, .01)
    for t in (.2, .5, .8):
        m.light(*outer.xy(outer.length*t, -2), 2.6, 6, "ffc98b")


PLACE = dict(name="Hobby Building", at=[-97.7465911, 30.2665275], angle=0, group="building",
             view=[-5, 3, 17, 18.5, 50, 143], detail=60, anchor=[2, -14, 55],
             replace=[[(-15.5, 5), (-26, 26.8), (-41, 18), (-52, -16), (-48, -24), (13, -44.5),
                       (28.5, -32), (43.2, 13.2), (44.3, 28), (50.5, 30.8), (-15.5, 53)]])
