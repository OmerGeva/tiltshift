"""Concrete-banded 1979 offices on a three-way bend, with projecting ribbon glass."""
from math import cos, sin, tau
from art import (glass, window, warm, metal, brick, pavers, circle,
                 edges, Wall)

PLACE = dict(
    name="1800 Massachusetts Avenue",
    at=[-77.0422759, 38.9087973],
    angle=0,
    group="building",
    detail=58,
    replace=[[0, 0, 4, 4]],
    view=[2, 0, 13, 18.75, 58, 215],
)

STONE = "cdc1ad"
SOFFIT = "b3a895"
BLUE = glass("35557f")
MULLION = metal("232d3a")
SHOP = glass("4b6468")
SEDUM = "6f7658"
DECK = pavers("dfd9cc")
SCREEN = "aaa598"

# Survey roof outline without the small entrance canopy, metres, counterclockwise.
PODIUM = [(-21.86, -31.74), (-5.68, -23.84), (-8.06, -18.63), (6.76, -11.96),
          (10.83, -10.05), (10.83, -13.22), (39.36, -13.21), (39.42, 7.27),
          (-11.6, 30.05), (-19.94, 11.38), (-36.44, 3.94), (-34.31, -.75),
          (-35.64, -1.36)]
# Upper floors. Survey edges, extended or inset parallel at the two terraces.
TOWER = [(-21.86, -31.74), (-5.68, -23.84), (-8.06, -18.63), (18.56, -6.54),
         (39.36, -6.54), (39.42, 7.27), (-6.1, 27.59), (-14.8, 8.11),
         (-35.64, -1.36)]
# C corner notch, G projecting glass, R recessed bay with columns, S column slit.
BAYS = ["CGSGC", "CG", "GSGSG", "GSGC", "CGSGC", "CGRGRGC", "CGSG", "GSGC", "CGRGC"]
HOUSE = [(-14, -14), (17.9, .3), (17.9, 5.4), (-4.3, 15.4), (-10, 2.2), (-19.2, -2)]
FANS = [(-19.2, -16.35), (-14, -14), (-19.2, -2), (-24.4, -4.35)]

LEVEL, STOREY, BAND = 4.0, 3.15, 1.45
FASCIA, ROOF, PARAPET = LEVEL + 7*STOREY, 27.53, 28.1
HOUSE_TOP, PEAK = 33.1, 34.36


def inset(ring, by):
    """Move each edge inward by its own distance and meet at the corners."""
    n = len(ring)
    by = by if isinstance(by, (list, tuple)) else [by]*n
    lines = []
    for (a, b), d in zip(edges(ring), by):
        w = Wall(None, a, b)
        lines.append((w.xy(0, -d), (w.cs, w.sn)))
    out = []
    for i in range(n):
        (p, u), (q, v) = lines[i-1], lines[i]
        k = u[0]*v[1] - u[1]*v[0]
        t = ((q[0]-p[0])*v[1] - (q[1]-p[1])*v[0])/k
        out.append((p[0]+t*u[0], p[1]+t*u[1]))
    return out


def spans(length, pattern):
    """Bay limits along one front. Glass takes the length left by the rest."""
    size = dict(C=min(4.1, length*.27), R=6.9, S=1.3)
    rest = (length - sum(size[c] for c in pattern if c != "G"))/pattern.count("G")
    s, out = 0, []
    for c in pattern:
        w = rest if c == "G" else size[c]
        out.append((c, s, s+w))
        s += w
    return out


def rim(m, ring, z, top, floor, tint, width=.35):
    """A hollow parapet or fascia with its own soffit edge."""
    inner = inset(ring, width)
    m.sides(ring, z, ring, top, tint)
    m.cap(ring, top, tint, [inner])
    m.sides(inner[::-1], floor, inner[::-1], top, tint)


def plans(m, walls):
    """One plan for the concrete bands and one for the glass behind them."""
    band, pane = [], []
    corner = inset(TOWER, 1.45)
    for i, (w, pattern) in enumerate(zip(walls, BAYS)):
        band.append(TOWER[i])
        if pattern[0] == "C":
            pane.append(corner[i])
        else:
            pane.append(inset(TOWER, .1)[i])
        run = spans(w.length, pattern)
        for j, (kind, a, b) in enumerate(run):
            first = j == 0
            if kind == "C":
                dip = [(b, 0), (b-.6, -.55), (b-1.2, -.55), (b-2.3, 0)]
                if first:
                    dip = dip[::-1]
                else:
                    dip = [(a+b-s, d) for s, d in dip]
                band += [w.xy(s, d) for s, d in dip]
            elif kind == "R":
                band += [w.xy(s, d) for s, d in
                         ((a, 0), (a+.9, -.9), (b-.9, -.9), (b, 0))]
            if kind == "G":
                if j:
                    pane.append(w.xy(a, -.1))
                if j < len(run)-1:
                    pane.append(w.xy(b, -.1))
            elif j and j < len(run)-1:
                d = -2.2 if kind == "R" else -1.35
                pane += [w.xy(a, d), w.xy(b, d)]
            elif first:
                pane.append(w.xy(b, -1.45))
            else:
                pane.append(w.xy(a, -1.45))
    return band, pane


def upper_floors(m):
    walls = m.walls(TOWER)
    band, pane = plans(m, walls)
    m.sides(pane, 5.0, pane, FASCIA, BLUE)
    for k in range(1, 7):
        z = LEVEL + k*STOREY
        m.sides(band, z, band, z+BAND, STONE)
        m.cap(band, z+BAND, STONE)
        if m.detail:
            m.cap(band[::-1], z, SOFFIT)

    def post(w, s, d):
        x, y = w.xy(s, d)
        m.column(x, y, 5.0, .5, FASCIA-5.0, STONE, 10 if m.detail else 5, cap=False)

    for i, (w, pattern) in enumerate(zip(walls, BAYS)):
        for j, (kind, a, b) in enumerate(spans(w.length, pattern)):
            if kind == "C":
                post(w, b-.75 if j == 0 else a+.75, -1.2)
                continue
            if kind == "S":
                post(w, (a+b)/2, -.8)
                continue
            if kind == "R":
                post(w, a+.95, -1.5)
                post(w, b-.95, -1.5)
                a, b, d = a+1.6, b-1.6, -2.2
            else:
                d = -.1
            n = max(1, round((b-a)/1.55))
            step = (b-a)/n
            if m.detail:
                for q in range(n+1):
                    s = min(max(a+q*step, a+.05), b-.05)
                    w.panel(s, 5.0, .1, FASCIA-5.0, MULLION, d+.05)
            # The same occupied rooms at both scales, two or three panes each.
            for f in range(7):
                q = 0
                while q < n:
                    seed = (i*37 + j*53 + f*71 + q*29 + f*q*13 + i*f*7) % 97
                    size = min(2 + seed % 2, n-q)
                    if seed < 23:
                        z = LEVEL + f*STOREY + BAND
                        for r in range(size):
                            w.panel(a+(q+r+.5)*step, z+.08, step-.14, STOREY-BAND-.16,
                                    window("42658f" if seed % 3 else "3b5b84"), d+.025)
                    q += size


def ground_floor(m):
    # Street fronts sit back under the band. Alley and lot-line walls stay solid.
    back = [.3, .3, .3, .3, .3, .3, 1.5, 2.0, .8, .8, .3, .3, .7]
    ring = inset(PODIUM, back)
    walls = m.walls(ring)
    street = {6: 5, 7: 11, 12: 8}
    for i, w in enumerate(walls):
        tint = SHOP if i in street else brick("a5806a") if i in (3, 4, 5) else STONE
        w.panel(w.length/2, -1.6, w.length, LEVEL+1.6, tint, 0)
        if i not in street:
            continue
        w.panel(w.length/2, -1.6, w.length, 2.05, STONE, .06)
        n = street[i]
        step = w.length/n
        for j in range(n):
            if i == 6 and j < 2:
                continue
            if i == 7 and j in (6, 7) or (i*5+j*3) % 7 == 0:
                w.panel((j+.5)*step, .55, step-.5, 2.9, warm("75705f"), .03)
            if m.detail:
                for q in range(3):
                    w.panel((j+q/3)*step+.06, .45, .09, LEVEL-.45, metal("a8aaa5"), .07)
    # Garage opening and service bay beside the alley on 18th Street.
    w = walls[6]
    w.panel(3.7, -.2, 6.8, 3.0, glass("23272b"), .1)
    w.panel(3.7, 2.8, 6.8, 1.2, STONE, .1)
    w.panel(9.1, -.2, 3.2, 4.2, STONE, .1)
    # Round columns carry the band along the three streets.
    for i, stops in ((6, (7.6, 13.4, 18.2)),
                     (7, (2.6, 9.6, 17.7, 23.8, 31.2, 37.3, 45.6, 52.5)),
                     (12, (2.9, 11.4, 21.8, 30.4))):
        a, b = list(edges(PODIUM))[i]
        w = m.wall(a, b)
        for s in stops:
            x, y = w.xy(s, -.75)
            m.column(x, y, -1.6, .55, LEVEL+1.6, STONE, 10 if m.detail else 5, cap=False)
    m.cap(PODIUM[::-1], LEVEL, SOFFIT)
    rim(m, PODIUM, LEVEL, LEVEL+BAND, 5.0, STONE, .4)
    m.cap(PODIUM, 5.0, DECK)
    # Surveyed entrance canopy.
    canopy = [(5.03, 24.11), (4.46, 22.85), (12.73, 19.23), (13.26, 20.42)]
    m.prism(canopy, 3.55, 4.0, metal("e3e0d8"), bottom=True)
    m.light(9, 23, 3.3, 7, "ffcf98")
    m.light(39.8, 1, 3.3, 5, "ffcf98")


def roof(m):
    m.cap(TOWER[::-1], FASCIA, SOFFIT)
    rim(m, TOWER, FASCIA, PARAPET, ROOF, STONE, .5)
    m.cap(TOWER, ROOF, SEDUM)
    deck = inset(TOWER, [4.6, 4.2, 4.4, 4.4, 5.2, 4.6, 4.2, 4.6, 4.6])
    m.cap(deck, ROOF+.16, DECK)
    # Concrete ribs cross the planted border at the structural bays.
    ribs = [2, 0, 4, 3, 1, 6, 3, 3, 3]
    for w, n in zip(m.walls(TOWER), ribs):
        for j in range(n):
            s = w.length*(j+1)/(n+1)
            w.box(s, ROOF+.02, .95, 3.7, .36, STONE, -2.35)
    # Large central penthouse with a planted roof.
    rim(m, HOUSE, ROOF, HOUSE_TOP, HOUSE_TOP-.45, SCREEN, .4)
    m.cap(HOUSE, HOUSE_TOP-.45, "777b63")
    # Open cooling-tower enclosure at the Connecticut Avenue end.
    rim(m, FANS, ROOF, 32.4, 30.9, SCREEN, .55)
    m.cap(FANS, 30.9, "555b5d")
    side = m.wall(FANS[3], FANS[0])
    for s in (4.75, 8.35):
        x, y = side.xy(s, -2.85)
        m.box(x, y, 30.92, 3.4, 3.5, .8, metal("a7b2b5"), side.angle)
        m.column(x, y, 31.72, 1.45, .5, metal("c5cccb"), 16 if m.detail else 8,
                 cap="32383a")
        if m.detail:
            for k in range(5):
                t = tau*k/5 + .3
                a, b = cos(t), sin(t)
                m.quad((x-.13*b, y+.13*a, 32.27), (x+.13*b, y-.13*a, 32.27),
                       (x+1.3*a+.24*b, y+1.3*b-.24*a, 32.27),
                       (x+1.3*a-.24*b, y+1.3*b+.24*a, 32.27), metal("d6dad6"))
    low = HOUSE_TOP-.43
    tilt = -.42
    m.box(1.2, 6.9, low, 4.8, 1.9, 1.3, metal("bfc3bd"), tilt)
    m.box(-2.2, 9.6, low, 1.7, 2.5, .8, metal("a97f66"), tilt)
    m.box(4.8, 10.2, low, 3.2, 1.6, .5, glass("9eb4b8"), tilt)
    m.box(-14.6, -9.4, low, 1.9, 2.0, 1.1, metal("c7c4b9"), .42)
    m.box(8.9, 2.5, low, 1.2, 1.9, .7, metal("a97f66"), tilt)
    for x, y, h in ((5.0, .7, PEAK-low), (5.9, 2.3, 1.35), (-3.6, 2.7, .8), (3.3, -3.2, .6)):
        m.column(x, y, low, .65, h, metal("d3d5cf"), 12 if m.detail else 6,
                 cap="8d9291")
    if m.detail:
        # Glass guard around the roof terrace and shaded tables at its east end.
        for a, b in edges(deck):
            m.beam((*a, ROOF+1.2), (*b, ROOF+1.2), .045, metal("8e979a"), 4)
        for x, y in ((25.6, 4.6), (29.6, 3.4), (22.9, .7), (26.5, .7), (31, .1)):
            m.column(x, y, ROOF+.16, .05, 2.2, metal("80786b"), 4, cap=False)
            m.column(x, y, ROOF+2.0, 1.2, .5, "c0a184", 8, .05, cap=False)
        for x in (19, 24, 29, 34):
            m.column(x, -9.6, 5.0, .05, 2.2, metal("80786b"), 4, cap=False)
            m.column(x, -9.6, 6.9, 1.2, .5, "b79c84", 8, .05, cap=False)


def flags(m):
    """Four plain flags in the corner planting. Placement is approximate."""
    w = m.wall(TOWER[5], TOWER[6])
    for s, tint in ((5.5, "b8474b"), (8.6, "566d9b"), (11.7, "b8474b"), (14.8, "7863a0")):
        x, y = w.xy(s, 5)
        m.column(x, y, -.6, .11, 12.4, metal("e7e8e3"), 8 if m.detail else 4, .06)
        a, b = w.xy(s+.08, 5), w.xy(s+1.0, 5.3)
        for p, q in ((a, b), (b, a)):
            m.quad((*p, 9.2), (*q, 9.2), (*q, 11.6), (*p, 11.6), tint)


def build(m):
    ground_floor(m)
    upper_floors(m)
    roof(m)
    flags(m)
