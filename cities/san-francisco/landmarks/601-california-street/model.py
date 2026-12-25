"""601 California Street (International Building, 1961). Metres. See source.json.

Local axes follow the street grid: +x faces Kearny Street, +y California Street.
Survey elevations are written as absolute heights and lowered by BASE.
"""
from art import glass, metal, warm

BASE = 20.7                                  # survey elevation of local zero
E, N, W, S = 19.5, 16.5, -18.0, -17.05       # tower faces
NE, NN, NW, NS = 15.45, 12.55, -14.2, -13.1  # where each front stops at a corner
TIP = -19.1                                  # shallow prow on the west front
STEP, FIRST, FLOORS = 3.98, 39.3, 17         # bottom of the lowest tower band
BAND = 2.0
TERRACE, ROOF, RIM = 109.5, 114.1, 115.15
DECK, PARAPET = 33.95, 35.05
WEST = -36.0                                 # west edge of the fourth floor terrace

STONE = "cbc4b7"
UNDER = "aaa498"
LEDGE = "d8d2c6"
JOINT = "77736b"
STEEL = metal("343a40")
FRAME = metal("2b3338")
COPPER = metal("7fa899")
RIB = metal("a5c4b6")
CREAM = "cdbb98"
WHITE = "dedcd4"
PANES = (glass("3f5a5f"), glass("48666a"), glass("385056"))
ROOMS = (warm("6c6a60"), warm("66675f"), warm("726c60"))   # quiet by day

PLACE = dict(name="601 California Street", at=[-122.4047236, 37.7923474], angle=9.1,
             group="building", order=90, view=[-4, 0, 44, 18.0, 52, 58], detail=54,
             replace=[[[-19.9, -17.6], [19.8, -17.6], [19.8, 17.5], [-19.9, 17.5]]],
             # The generated building on the south lot turns stray laser returns into a
             # tall slab over an open yard. Clip only that strip, not its garage.
             buildingCut=[[(-14.6, -26.2), (20.2, -26.2), (20.2, -16.5), (-14.6, -16.5)]],
             clear=[[(-37, -17.6), (20, -17.6), (20, 17), (-37, 17)]])


def chance(*key):
    n = 2166136261
    for k in key:
        n = ((n ^ (k + 37)) * 16777619) & 0xffffffff
    n ^= n >> 15
    n = (n * 2246822519) & 0xffffffff
    return ((n ^ (n >> 13)) & 0xffff) / 65536


def occupied(side, floor, i):
    """The same rooms are lit at both detail levels, in twos and threes."""
    busy = .34 if chance(side, floor, 71) < .25 else .12
    return chance(side, floor, i // 3, 5) < busy and chance(side, floor, i, 9) < .8


def plan(d=0.):
    """Tower outline, faces inset by d, with a square notch at each corner."""
    e, n, w, s = E-d, N-d, W+d, S+d
    a, b, c, f = NE-d, NN-d, NW+d, NS+d
    x, y, p, q = E-3.2, N-3.2, W+3.2, S+3.2       # inner corners of the notches
    return [(c, s), (a, s), (a, q), (x, q), (x, f), (e, f), (e, b), (x, b), (x, y),
            (a, y), (a, n), (c, n), (c, y), (p, y), (p, b), (w, b),
            (w, 1.9), (TIP+d, -.5), (w, -3.0), (w, f), (p, f), (p, q), (c, q)]


# Each front: start and end of the wall, seen left to right from outside.
def fronts(d):
    return [((NW+d, S+d), (NE-d, S+d), 21), ((E-d, NS+d), (E-d, NN-d), 18),
            ((NE-d, N-d), (NW+d, N-d), 21), ((W+d, NN-d), (W+d, 1.9), 8),
            ((W+d, 1.9), (TIP+d, -.5), 2), ((TIP+d, -.5), (W+d, -3.0), 2),
            ((W+d, -3.0), (W+d, NS+d), 8)]


def ring_strip(m, low, z, high, top, tint):
    m.sides(low, z-BASE, high, top-BASE, tint)


def tower(m):
    glazed = .42 if m.detail else 0.
    outer, middle, inner = plan(), plan(.27), plan(glazed)
    for floor in range(FLOORS+1):
        z = FIRST + floor*STEP
        top = z + BAND + (.5 if floor == FLOORS else 0)
        if m.detail:
            # Precast band folded inward along its middle.
            ring_strip(m, outer, z, middle, z+BAND*.5, STONE)
            ring_strip(m, middle, z+BAND*.5, outer, top, STONE)
            if floor:
                ring_strip(m, inner, z, outer, z, UNDER)
            ring_strip(m, outer, top, inner, top, LEDGE)
        else:
            ring_strip(m, outer, z, outer, top, STONE)
        if floor < FLOORS:
            ring_strip(m, inner, top, inner, z+STEP, PANES[floor % 3])
        for side, ((a, b, n), (o, p, _), (r, t, _)) in enumerate(
                zip(fronts(glazed), fronts(0), fronts(.27))):
            glazing, face, fold = m.wall(a, b), m.wall(o, p), m.wall(r, t)
            step = glazing.length/n
            if floor < FLOORS:
                for i in range(n):
                    if occupied(side, floor, i):
                        glazing.panel((i+.5)*step, top+.06-BASE, step*.9, STEP-BAND-.12,
                                      ROOMS[int(chance(side, floor, i, 3)*3)], .03)
                if m.detail:
                    for i in range(n+1):
                        s = min(max(i*step, .05), glazing.length-.05)
                        glazing.panel(s, top-BASE, .085, STEP-BAND, FRAME, .055)
            if m.detail and side not in (4, 5):
                for i in range(n//3+1):
                    # Three windows to a panel, with narrower end panels.
                    k = (i + (.5 if n % 6 else 0))*3/n
                    if not .03 < k < .97:
                        continue
                    s, q = k*face.length, k*fold.length
                    for g, h, c, d in ((s, q, z, z+BAND*.5), (q, s, z+BAND*.5, top)):
                        wa, wb = (face, fold) if c == z else (fold, face)
                        m.quad(wa.pt(g-.04, c-BASE, .02), wa.pt(g+.04, c-BASE, .02),
                               wb.pt(h+.04, d-BASE, .02), wb.pt(h-.04, d-BASE, .02), JOINT)
    m.cap(plan()[::-1], FIRST-BASE, UNDER)
    # Open terrace around the penthouse office.
    m.cap(plan(.3), TERRACE-BASE, "a9a69c")
    room = [(E-3.3, N-3.3), (W+3.3, N-3.3), (W+3.3, S+3.3), (E-3.3, S+3.3)]
    m.sides(room, TERRACE-BASE, room, 113.4-BASE, PANES[0])
    for side, (a, b) in enumerate(zip(room, room[1:]+room[:1])):
        w = m.wall(a, b)
        n = round(w.length/2.2)
        for i in range(n):
            if occupied(side, 40, i):
                w.panel((i+.5)*w.length/n, TERRACE+.3-BASE, w.length/n*.9, 3.2, ROOMS[0], .04)
        if m.detail:
            w.row(n+1, TERRACE-BASE, 3.9, .1, FRAME, margin=-w.length/n/2+.1, out=.07)


def corners(m):
    """Dark steel columns stand clear of the fronts and end below the tower."""
    for sx, sy, x, y in ((1, 1, E, N), (1, -1, E, S), (-1, 1, W, N), (-1, -1, W, S)):
        cx, cy = x-sx*3.15, y-sy*3.15
        m.box(cx, cy, 38.2-BASE, 1.9, 1.9, 113.4-38.2, STEEL, bottom=True, top=False)
        if m.detail:
            # Raised flanges, then the heavy foot and its bearing pin.
            m.box(cx+sx*1.0, cy+sy*1.0, 41-BASE, .8, .8, 113.4-41, STEEL, top=False, bottom=False)
            m.box(cx, cy, 38.0-BASE, 2.6, 2.6, 2.4, STEEL)
            m.box(cx, cy, 37.0-BASE, 1.5, 1.5, 1.0, FRAME, top=False)


def rect(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def podium(m):
    levels = ((23.35, 26.3), (27.95, 30.85), (32.45, PARAPET))
    x0, x1, y0, y1 = -20.0, E, S, N
    outer, middle = rect(x0, y0, x1, y1), rect(x0+.3, y0+.3, x1-.3, y1-.3)
    if not m.detail:
        middle = outer
    # Glass turns away from the two Kearny Street corners under a deep soffit.
    g = .75
    pane = [(x0+.3, y0+g), (x1-3.8, y0+g), (x1-g, y0+3.2), (x1-g, y1-3.2), (x1-3.8, y1-g),
            (x0+.3, y1-g)]
    # Street floor: shaded lobby behind square piers.
    low = [(x0+.3, y0+1.2), (x1-3.4, y0+1.2), (x1-3.4, y1-3.4), (4, y1-3.4), (4, y1-.5),
           (x0+.3, y1-.5)]
    m.prism(low, -6, 23.35-BASE, glass("2f3a3d"), cap=False)
    m.wall((4, y1-.5), (x0+.3, y1-.5)).panel(12.15, -6, 24.3, 23.35-BASE+6, "a59f94", .03)
    m.wall((x0+.3, y0+1.2), (x1-3.4, y0+1.2)).panel(12, -6, 24, 23.35-BASE+6, "a59f94", .03)
    for y in (-14.6, -7.4, 0, 7.4, 14.6):
        m.box(17.6, y, -6, 1.5, 1.5, 23.35-BASE+6, "57585a", top=False, bottom=False)
    m.box(9.6, 14.6, -6, 1.5, 1.5, 23.35-BASE+6, "57585a", top=False, bottom=False)
    lobby = m.wall((x1-3.4, y0+1.2), (x1-3.4, y1-3.4))
    for i in (3, 4, 7, 8, 9):
        lobby.panel(1.1+i*2.25, -2.3, 1.9, 3.6, ROOMS[2], .05)
    if m.detail:
        for i in range(13):
            lobby.panel(i*2.25+.6, -6, .1, 8.6, FRAME, .07)

    for level, (z, top) in enumerate(levels):
        mid = (z+top)/2
        profile = ((outer, z, middle, mid), (middle, mid, outer, top)) if m.detail else (
            (outer, z, outer, top),)
        for low_ring, lo, high_ring, hi in profile:
            # The top band stays open to the west, where the terrace continues.
            for i in range(3 if level == 2 else 4):
                j = (i+1) % 4
                m.quad((*low_ring[i], lo-BASE), (*low_ring[j], lo-BASE),
                       (*high_ring[j], hi-BASE), (*high_ring[i], hi-BASE), STONE)
        m.cap(outer[::-1], z-BASE, UNDER)
        if level < 2:
            m.cap(outer, top-BASE, LEDGE)
            m.prism(pane, top-BASE, levels[level+1][0]-BASE, PANES[level], cap=False)
            walls = m.walls(pane)
            for side, count in ((0, 21), (1, 2), (2, 16), (3, 2), (4, 21)):
                w = walls[side]
                step = w.length/count
                # The uphill end of each street front is solid service wall.
                solid = 9 if side == 4 else 0
                for i in range(count):
                    if side == 4 and i >= count-solid or side == 0 and i < 6:
                        continue
                    if occupied(side+10, level, i):
                        w.panel((i+.5)*step, top+.05-BASE, step*.9, 1.5, ROOMS[1], .03)
                    if m.detail:
                        w.panel(i*step+.05, top-BASE, .1, 1.6, FRAME, .06)
                if solid:
                    run = solid*step
                    w.panel(w.length-run*.68, top-BASE, run*.64, 1.6, STONE, .05)
        if m.detail:
            for a, b, c, d, n in ((outer[1], outer[2], middle[1], middle[2], 7),
                                  (outer[2], outer[3], middle[2], middle[3], 9),
                                  (outer[0], outer[1], middle[0], middle[1], 9)):
                p, q = m.wall(a, b), m.wall(c, d)
                for i in range(1, n):
                    s, t = p.length*i/n, q.length*i/n
                    m.quad(p.pt(s-.05, z-BASE, .02), p.pt(s+.05, z-BASE, .02),
                           q.pt(t+.05, mid-BASE, .02), q.pt(t-.05, mid-BASE, .02), JOINT)
                    m.quad(q.pt(t-.05, mid-BASE, .02), q.pt(t+.05, mid-BASE, .02),
                           p.pt(s+.05, top-BASE, .02), p.pt(s-.05, top-BASE, .02), JOINT)

    # Recessed fourth floor below the overhanging tower.
    a = rect(W+4.0, S+4.0, E-4.0, N-4.0)
    m.prism(a, DECK-BASE, FIRST-BASE, glass("2d3b3e"), cap=False)
    for side, w in enumerate(m.walls(a)):
        n = round(w.length/2.1)
        for i in range(n):
            if occupied(side+20, 0, i):
                w.panel((i+.5)*w.length/n, DECK+.5-BASE, 1.8, 3.3, ROOMS[0], .04)
        if m.detail:
            w.row(n+1, DECK-BASE, FIRST-DECK, .12, FRAME, margin=-w.length/n/2+.1, out=.07)
    girder = rect(W+2.4, S+2.4, E-2.4, N-2.4)
    m.prism(girder, 38.35-BASE, FIRST-BASE, STEEL, cap=False)
    m.cap(girder[::-1], 38.35-BASE, STEEL)


def terrace(m):
    """Fourth floor terrace, carried west over the garage."""
    x0, y0, x1, y1 = WEST-.1, S, E, 15.9
    lip = .35
    m.sides([(-19.9, y1), (x0, y1), (x0, y0), (-19.9, y0)][:4], -4,
            [(-19.9, y1), (x0, y1), (x0, y0), (-19.9, y0)], 33.2-BASE, CREAM)
    edge = [(-20.0, y0), (-20.0, y1), (x0, y1), (x0, y0)]
    for a, b in zip(edge[1:], edge[2:]+edge[:1]):
        m.wall(a, b).box(m.wall(a, b).length/2, 33.2-BASE, m.wall(a, b).length, lip,
                         PARAPET-33.2, STONE, out=-lip/2, top=LEDGE)
    # Garage front on California Street: brick piers between steel windows.
    front = m.wall((-20.0, y1), (x0, y1))
    for i in range(4):
        s = 2.1 + i*4
        front.panel(s, 28.2-BASE, 2.7, 1.9, glass("5b6563"), .04)
        front.panel(s+2, 28.2-BASE, 1.1, 1.9, "9c5143", .04)
    front.box(front.length/2, 30.9-BASE, front.length, .45, .3, "d9caa9", out=.2)
    # Inner face of the podium parapet, paving and planters share one deck.
    m.cap(rect(x0+lip, y0+lip, E-lip, N-lip), DECK-BASE, "a7a49b")
    inner = rect(-19.6, y0+lip, E-lip, N-lip)
    for a, b in ((0, 1), (1, 2), (2, 3)):
        p, q = inner[b], inner[a]
        m.quad((*p, DECK-BASE), (*q, DECK-BASE), (*q, PARAPET-BASE), (*p, PARAPET-BASE), STONE)
        o = [(-20.0, S), (E, S), (E, N), (-20.0, N)]
        m.quad((*o[a], PARAPET-BASE), (*o[b], PARAPET-BASE), (*p, PARAPET-BASE),
               (*q, PARAPET-BASE), LEDGE)
    green = "71805a"
    m.box(-26.6, 0, DECK-BASE, 1.8, 7.4, 1.1, STONE, top=green, bottom=False)
    for y, d in ((9.4, 6.0), (-9.2, 6.4)):
        m.box(-25.4, y, DECK-BASE, 3.6, d*.55, .5, STONE, top=green, bottom=False)
    m.box(-33.6, 14.2, DECK-BASE, 3.6, 1.5, .8, STONE, top=green, bottom=False)
    m.box(-33.6, -15.4, DECK-BASE, 3.6, 1.5, .8, STONE, top=green, bottom=False)
    # Sixteen flagpoles along the west edge. The flags are left plain.
    for i in range(16):
        y = -15.7 + i*2.05
        m.column(-35.0, y, DECK-BASE, .075, 9.55, metal("c9ccca"), 5 if m.detail else 3)
        if m.detail:
            m.column(-35.0, y, 43.5-BASE, .13, .2, metal("d3b36b"), 5)


def roof(m):
    e, n, w, s = E+.02, N+.05, W-.02, S-.05
    outer = rect(w, s, e, n)
    fascia, lip = 113.55, rect(w+.42, s+.42, e-.42, n-.42)
    m.cap(outer[::-1], fascia-BASE, "d9d5ca")
    m.sides(outer, fascia-BASE, outer, 114.2-BASE, "d9d5ca")
    slope = rect(w+.14, s+.14, e-.14, n-.14)
    m.sides(outer, 114.2-BASE, slope, RIM-BASE, COPPER)
    m.cap(slope, RIM-BASE, RIB, [lip[::-1]])
    m.sides(lip[::-1], ROOF-BASE, lip[::-1], RIM-BASE, "9a9c94")
    m.cap(lip, ROOF-BASE, "a3a29a")
    # Pale maintenance surface inside the darker gravel margin.
    a = [(-13.5, -13), (14.2, -13), (15, -12.2), (15, 11.4), (14.2, 12.2), (-12.7, 12.2),
         (-13.5, 11.4)]
    m.cap(a, ROOF+.06-BASE, "d5d4cc")
    if m.detail:
        for a, b in zip(outer, outer[1:]+outer[:1]):
            line = m.wall(a, b)
            count = round(line.length/1.43)
            for i in range(count):
                t = (i+.5)*line.length/count
                m.quad(line.pt(t-.1, 114.2-BASE, .03), line.pt(t+.1, 114.2-BASE, .03),
                       line.pt(t+.1, RIM-BASE, -.1), line.pt(t-.1, RIM-BASE, -.1), RIB)

    # Louvred screen around the plant, with an open trellis across its top.
    x0, x1, y0, y1, top = -8.9, 10.3, -9.0, 8.2, 121.45
    cage = rect(x0, y0, x1, y1)
    z = ROOF-BASE
    m.sides(cage, z, cage, 119.6-BASE, "b9bab4")
    inside = rect(x0+.2, y0+.2, x1-.2, y1-.2)
    m.sides(inside[::-1], 116.8-BASE, inside[::-1], 119.6-BASE, "8d918e")
    m.cap(cage, 119.6-BASE, WHITE, [inside[::-1]])
    m.cap(inside, 116.8-BASE, "898d8a")
    for x, y, w, d in ((.7, y0+.45, 19.2, .9), (.7, y1-.45, 19.2, .9),
                       (x0+.45, -.4, .9, 15.4), (x1-.45, -.4, .9, 15.4)):
        m.box(x, y, 120.9-BASE, w, d, .55, WHITE)
    # Main elevator and plant room, then two cooling towers in the open north well.
    m.box(1.6, -3.75, 116.8-BASE, 14.0, 8.0, 4.9, WHITE, bottom=False)
    for x in (-1.7, 3.6):
        m.box(x, 4.1, 116.8-BASE, 4.0, 4.0, 5.0, metal("8f989a"), bottom=False)
        if m.detail:
            for a in (-1, 1):
                for b in (-1, 1):
                    m.column(x+a, 4.1+b, 121.8-BASE, .78, .12, metal("4b5558"), 8)
    if m.detail:
        for y in (-6.9, -4.7, -2.5, -.3, 1.6, 3.6, 5.6):
            m.box(-7.0, y, 120.95-BASE, 2.2, .35, .45, WHITE)
            if y > -1:
                m.box(8.4, y, 120.95-BASE, 2.2, .35, .45, WHITE)
        for x in (-5.8, 7.5):
            m.box(x, 4, 120.95-BASE, .35, 7, .45, WHITE)
        for a, b in zip(cage, cage[1:]+cage[:1]):
            w = m.wall(a, b)
            count = round(w.length/2.1)
            for i in range(count+1):
                t = min(max(i*w.length/count, .15), w.length-.15)
                w.box(t, z, .22, .22, 6.8, WHITE, out=-.08)
            for h in range(1, 6):
                w.panel(w.length/2, z+h*.9, w.length, .16, "8d918e", .03)
        # Low roof units beside the screen.
        m.box(7, 8.85, z, 7, 1.2, 1.3, metal("a9adaa"), bottom=False)
        m.box(-6.4, 8.75, z, 4.4, 1.0, 2.0, metal("a9adaa"), bottom=False)
        m.box(12.3, 5.4, z, 3.7, 2.8, 1.25, metal("b4b7b3"), bottom=False)


def yard(m):
    """Low Kearny Street front between the podium and the garage next door."""
    with m.drape():
        m.cap(rect(-18.5, -28, 16.2, -15.8), .06, "a9a69d")
        m.cap(rect(16.2, -28, 20.4, N), .06, "bdb9af")
    m.box(17.9, -21.65, -6, 3.2, 9.1, 25.2-BASE+6, "b3ada1", top="a7a49b", bottom=False)


def build(m):
    yard(m)
    tower(m)
    corners(m)
    podium(m)
    terrace(m)
    roof(m)
