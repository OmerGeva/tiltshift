"""111 Harbor Way (43-61 Pier 4 Boulevard), Seaport Square Block L4.

Two storey glass volumes turn in alternate directions about fixed folds in
the long sides, leaving a wedge of terrace and soffit at each corner. The
Boston survey gives the plan, both positions of the southwest corner and the
terrace and roof levels. Metres, X east and Y north of the survey centre.
"""
from math import hypot
from art import glass, window, metal, edges, along

PLACE = dict(name="111 Harbor Way", at=[-71.0451152, 42.3501398], angle=0,
             group="tower", view=[0, -2, 33, 18.0, 62, 30], detail=54,
             replace=[[0, 0, 12, 12]])

FRAME = metal("39363a")     # dark bronze aluminium
FIN = metal("454147")
THIN = metal("4c4d55")
PANE = glass("52718c")
LOW = glass("40566a")
OCCUPIED = window("56718a")
SOFFIT = "7b4637"
PORTAL = "643a31"
DECK = "c3beb4"
ROOF = "dcdcd6"
STEEL = "8d959a"

# Survey corners. EVEN volumes reach out at the north, ODD at the southwest.
WEST, EAST = (-17.31, 5.59), (22.68, -10.29)
SOUTH = (1.58, -43.65)
EVEN = [(-18.62, -32.29), SOUTH, EAST, (36.78, 17.15), (1.14, 37.79), WEST]
ODD = [(-22.46, -30.13), SOUTH, EAST, (38.2, 16.45), (4.2, 35.05), WEST]
FIRST = [(-23.18, -29.73), SOUTH, EAST, (37.6, 16.75), (.66, 38.11), (-21.3, 8.22)]
SHELF = FIRST[:4] + [(-3.09, 40.25), (-21.3, 8.22)]
# Podium. The southeast corner continues the two surveyed street lines.
STREET = [(-27.22, -30.05), (-19.8, -34.53), (.22, -45.8), EAST,
          (36.78, 17.15), (-3.1, 40.27), (-7.02, 42.51), (-25.62, 10.72)]
UPPER = STREET[:6] + [(-4.86, 37.11), (-25.62, 10.72)]
# Two storeys each, then the single glazed storey behind the parapet.
LEVELS = [21.9, 29.85, 37.8, 45.75, 53.7, 61.65, 69.6, 74.3]


def grow(ring, d):
    """Offset a counterclockwise ring outward with mitred corners."""
    out = []
    for i, (x, y) in enumerate(ring):
        (a, b), (c, e) = ring[i-1], ring[(i+1) % len(ring)]
        p, q = hypot(x-a, y-b), hypot(c-x, e-y)
        n1, n2 = ((y-b)/p, (a-x)/p), ((e-y)/q, (x-c)/q)
        k = d/(1+n1[0]*n2[0]+n1[1]*n2[1])
        out.append((x+(n1[0]+n2[0])*k, y+(n1[1]+n2[1])*k))
    return out


def fascia(m, ring, z, top, out=.16):
    """A dark slab edge that laps over the glass."""
    outer = grow(ring, out)
    m.sides(outer, z, outer, top, FRAME)
    if m.detail:
        inner = grow(ring, -.2)
        for (a, b), (c, d) in zip(edges(outer), edges(inner)):
            m.quad((*a, top), (*b, top), (*d, top), (*c, top), FRAME)
            m.quad((*b, z), (*a, z), (*c, z), (*d, z), FRAME)


def fin(m, w, s, z, top, wide, deep):
    """Three visible faces of a vertical frame. A flat strip from afar."""
    if not m.detail:
        w.panel(s, z, wide, top-z, FIN, .07)
        return
    w.panel(s, z, wide, top-z, FIN, deep)
    for t, side in ((s-wide/2, 0), (s+wide/2, 1)):
        a, b = w.xy(t, 0), w.xy(t, deep)
        if side:
            a, b = b, a
        m.quad((*a, z), (*b, z), (*b, top), (*a, top), FIN)


def occupied(level, face, bay):
    """The same scattered rooms at both levels of detail."""
    n = (level*7349 + face*3571 + bay*1987 + level*bay*613) % 101
    return n < 17 or (n < 31 and (level+face) % 4 == 1)


def bays(length, pitch=3.02):
    return max(1, round(length/pitch))


def curtainwall(m, ring, z, top, level, storeys=2, skip=()):
    for f, w in enumerate(m.walls(ring)):
        if w.length < 2 or f in skip:
            continue
        n = bays(w.length)
        step = w.length/n
        floor = (top-z)/storeys
        for i in range(n):
            s = step*(i+.5)
            for j in range(storeys):
                if occupied(level+j, f, i):
                    # Often only one half of a paired pane is in use.
                    half = (f+i*2+level+j) % 3
                    wide = step-.42 if half == 2 else step/2-.28
                    x = s+(half*2-1)*step/4 if half < 2 else s
                    w.panel(x, z+j*floor+.72, wide, floor-1.55, OCCUPIED, .03)
            if m.detail:
                w.panel(s, z+.4, .085, top-z-.8, THIN, .075)
        for i in range(n+1):
            s = min(max(step*i, .17), w.length-.17)
            fin(m, w, s, z+.3, top-.3, .34, .15)
        if m.detail:
            for j in range(storeys):
                w.panel(w.length/2, z+j*floor+floor*.36, w.length, .075, THIN, .055)
            if storeys == 2:
                w.panel(w.length/2, z+floor-.13, w.length, .26, THIN, .06)


def railing(m, a, b, z, pitch=2.6):
    if not m.detail:
        return
    w = m.wall(a, b)
    if w.length < 1:
        return
    n = max(1, round(w.length/pitch))
    m.beam(w.pt(0, z+1.07), w.pt(w.length, z+1.07), .045, FRAME, 4)
    m.beam(w.pt(0, z+.56), w.pt(w.length, z+.56), .022, FRAME, 3)
    for i in range(n+1):
        m.beam(w.pt(w.length*i/n, z), w.pt(w.length*i/n, z+1.07), .035, FRAME, 3)


def notch(ring, cuts):
    """Set back an entrance in named edges. Each is (start, end, depth)."""
    out = []
    for i, (a, b) in enumerate(edges(ring)):
        out.append(a)
        if i in cuts:
            s, e, d = cuts[i]
            k = hypot(b[0]-a[0], b[1]-a[1])
            nx, ny = -(b[1]-a[1])/k, (b[0]-a[0])/k
            p, q = along(a, b, s/k), along(a, b, e/k)
            out += [p, (p[0]+nx*d, p[1]+ny*d), (q[0]+nx*d, q[1]+ny*d), q]
    return out


def podium(m):
    # Recessed passage to Harbor Way, and the lobby on Pier 4 Boulevard.
    street_cuts = {2: (15.6, 24.6, 3.4), 7: (3.2, 11.2, 3.6)}
    upper_cuts = {2: (15.6, 24.6, 3.4), 7: (3.2, 11.2, 3.6)}
    m.prism(notch(STREET, street_cuts), -1, 6.5, LOW, cap=DECK)
    m.prism(notch(UPPER, upper_cuts), 6.5, 11.7, LOW, cap=False)
    m.prism(UPPER, 11.7, 13.2, FRAME, cap=DECK, bottom=True)
    fascia(m, UPPER, 12.25, 13.35, .24)
    fascia(m, UPPER, 11.62, 11.95, .12)

    for f, w in enumerate(m.walls(STREET)):
        cut = street_cuts.get(f)
        n = bays(w.length, 4.7)
        step = w.length/n
        spans = [(0, w.length)]
        if cut:
            spans = [(0, cut[0]), (cut[1], w.length)]
        for a, b in spans:
            w.panel((a+b)/2, 5.45, b-a, 1.25, FRAME, .1)
            w.panel((a+b)/2, -1, b-a, 1.55, FRAME, .1)
        for i in range(n+1):
            s = min(max(i*step, .4), w.length-.4)
            if cut and cut[0]-.4 < s < cut[1]+.4:
                continue
            fin(m, w, s, -1, 6.4, .78, .22)
        for i in range(n):
            s = step*(i+.5)
            if cut and cut[0]-step/2 < s < cut[1]+step/2:
                continue
            # Shops have a few warm bays and some solid service panels.
            pick = (f*5+i*3) % 7
            if pick in (1, 4):
                w.panel(s, .7, step-1, 3.5, window("66707a"), .04)
                if m.detail:
                    m.light(*w.xy(s, 1.5), 2.6, 5, "ffc78a")
            elif pick == 5:
                w.panel(s, .55, step-.8, 4.9, FRAME, .05)
            if m.detail:
                w.panel(s, 4.2, step-.7, .12, THIN, .09)
                for k in (-1, 1):
                    w.panel(s+k*step/6, .55, .08, 4.9, THIN, .085)

    for f, w in enumerate(m.walls(UPPER)):
        if w.length < 4:
            continue
        cut = upper_cuts.get(f)
        n = bays(w.length, 4.7)
        step = w.length/n
        for i in range(n+1):
            s = min(max(i*step, .3), w.length-.3)
            if cut and cut[0]-.4 < s < cut[1]+.4:
                continue
            fin(m, w, s, 6.5, 11.8, .6, .18)
        for i in range(n):
            s = step*(i+.5)
            if cut and cut[0]-step/2 < s < cut[1]+step/2:
                continue
            if occupied(1, f, i):
                w.panel(s, 7.3, step-.75, 3.8, OCCUPIED, .03)
            if m.detail:
                w.panel(s, 6.9, .08, 4.8, THIN, .075)
                w.panel(s, 7.75, step-.5, .08, THIN, .06)
    # The lower slab stops at both openings.
    for f, w in enumerate(m.walls(UPPER)):
        cut = upper_cuts.get(f)
        if w.length < 4:
            continue
        for a, b in ([(0, cut[0]), (cut[1], w.length)] if cut else [(0, w.length)]):
            w.panel((a+b)/2, 6.35, b-a, .5, FRAME, .25)

    for f, (s, e, d) in street_cuts.items():
        w = m.walls(STREET)[f]
        mid = (s+e)/2
        # Warm red returns and jambs, with a bright vestibule at the back.
        for t, sign in ((s, 1), (e, -1)):
            p, q = w.xy(t+sign*.05, 0), w.xy(t+sign*.05, -d)
            if sign < 0:
                p, q = q, p
            m.quad((*q, 0), (*p, 0), (*p, 11.7), (*q, 11.7), PORTAL)
            fin(m, w, t-sign*.38, -1, 11.8, .76, .26)
        w.panel(mid, .15, e-s-1.4, 3.35, window("8a7462"), -d+.05)
        w.panel(mid, 3.5, e-s-.2, .45, FRAME, -d+.1)
        if m.detail:
            for i in range(7):
                w.panel(s+.7+(e-s-1.4)*i/6, .1, .11, 3.4, FRAME, -d+.09)
            for i in range(1, 5):
                w.panel(s+(e-s)*i/5, 3.9, .1, 7.7, THIN, -d+.09)
            w.panel(mid, 7.6, e-s-.2, .12, THIN, -d+.08)
            m.light(*w.xy(mid, .6), 3.2, 8, "ffbd7d")

    # Railings follow the public edge of the podium and its low north step.
    r = grow(UPPER, -.12)
    for a, b in ((r[7], r[0]), (r[0], r[1]), (r[1], r[2]), (r[6], r[7])):
        railing(m, a, b, 13.35)
    r = grow(STREET, -.12)
    railing(m, r[6], r[7], 6.5)
    if m.detail:
        # Café tables on the west and south terrace seen from above.
        for a, b, n in ((UPPER[7], UPPER[0], 11), (UPPER[1], UPPER[2], 5)):
            w = m.wall(a, b)
            for i in range(n):
                s = w.length*(i+.7)/(n+.4)
                w.box(s, 13.9, 1.3, .7, .07, "8b7462", -1.35)
                for k in (-.95, .95):
                    w.box(s+k, 13.2, .42, .45, .48, "a86745", -1.35)


def volumes(m):
    m.prism(SHELF, 13.2, 18.3, PANE, cap=DECK)
    m.prism(FIRST, 18.3, LEVELS[0], PANE, cap=DECK)
    curtainwall(m, SHELF, 13.2, 18.3, 2, 1)
    curtainwall(m, FIRST, 18.3, LEVELS[0], 3, 1)
    fascia(m, SHELF, 17.95, 18.45)
    fascia(m, FIRST, LEVELS[0]-.42, LEVELS[0]+.2)
    railing(m, SHELF[4], SHELF[5], 18.45)
    railing(m, FIRST[4], FIRST[5], LEVELS[0]+.2)
    railing(m, FIRST[5], FIRST[0], LEVELS[0]+.2)
    railing(m, FIRST[0], EVEN[0], LEVELS[0]+.2)

    for i, (z, top) in enumerate(zip(LEVELS, LEVELS[1:])):
        north = i % 2 == 0
        ring = EVEN if north else ODD
        last = i == len(LEVELS)-2
        m.sides(ring, z, ring, top, PANE)
        m.cap(ring, top, ROOF if last else DECK)
        # The projecting wedge shows its warm underside.
        soffit(m, ring, z)
        curtainwall(m, ring, z, top, 4+i*2, 1 if last else 2)
        fascia(m, ring, z-.02, z+.42)
        fascia(m, ring, top-.42, top+(.45 if last else .2))
        if not last:
            # Guard only the exposed terrace. It narrows toward the fold.
            r = grow(ring, -.1)
            if north:
                railing(m, along(r[4], r[3], .08), r[4], top+.2)
                railing(m, r[4], along(r[4], r[5], .9), top+.2)
            else:
                railing(m, along(r[5], r[0], .1), r[0], top+.2)
                railing(m, r[0], along(r[0], r[1], .16), top+.2)
                railing(m, r[2], r[3], top+.2)


def soffit(m, ring, z):
    for (a, b, c) in ((0, 1, 2), (0, 2, 5), (2, 4, 5), (2, 3, 4)):
        p, q, r = ring[a], ring[b], ring[c]
        m.tri((*r, z), (*q, z), (*p, z), SOFFIT)


def crown(m):
    z = LEVELS[-1]
    # Follow the survey roof around the open cooling and service wells.
    house = [(-12.98, -15.53), (7.62, -28.17), (21.54, -6.85), (32.94, 14.87),
             (13.78, 26.39), (4.66, 10.91), (-6.9, 17.67), (-12.62, 8.23),
             (-2.86, 2.27)]
    m.prism(house, z, 80, FRAME, cap=ROOF)
    # Cooling tower pen on the north side.
    a, b, c, d = (-7.06, 17.6), (4.5, 10.95), (13.78, 26.39), (2.14, 33.2)
    for p, q in ((c, d), (d, a)):
        w = m.wall(p, q)
        w.box(w.length/2, z, w.length, .3, 5.1, FRAME, -.15)
    unit = [(-3.42, 17.83), (2.22, 14.67), (8.5, 25.87), (2.86, 29.03)]
    m.prism(unit, z, 78.9, STEEL, cap="b9bfc0")
    p, q = along(unit[0], unit[1], .5), along(unit[3], unit[2], .5)
    for i in range(4):
        x, y = along(p, q, (i+.5)/4)
        n = 14 if m.detail else 8
        m.column(x, y, 78.9, 1.36, .5, "a7afb1", n, cap="4a5358")
        if m.detail:
            for t in (0, 1.05, 2.1):
                m.box(x, y, 79.41, 2.3, .24, .05, "8b9496", t, bottom=False)
    # White service unit in the west notch.
    m.prism([(-13.98, -7.29), (-9.58, -7.57), (-8.74, 4.55), (-13.14, 4.87)],
            z, 78.8, "b6bbb9", cap="d3d5d0")
    # Low louvred plant south of the white roof.
    w = m.wall((-13.6, -18.2), (.9, -27.2))
    w.box(w.length/2, z, w.length, 7.2, 2.3, "4b5359", 4.4, top="6d767b")
    if m.detail:
        for i in range(9):
            w.box(w.length*(i+.5)/9, z+2.3, .32, 6.7, .28, "8e989c", 4.4)
        # Roofing seams, slightly proud of the membrane.
        for p, q in (((23.6, 14.3), (5.8, -18.2)), ((-1.2, 7.7), (14.7, -1.7))):
            s = m.wall(p, q)
            s.box(s.length/2, 80, s.length, .36, .06, "b3b4ae")
        for x, y in ((-5, -15), (2, -20)):
            m.box(x, y, 80, 1.1, 1.1, .55, "b8bdbc", -.51)
        m.edge(grow(house, -.12), 80.05, .11, "c9cac5", 4)


def build(m):
    podium(m)
    volumes(m)
    crown(m)
