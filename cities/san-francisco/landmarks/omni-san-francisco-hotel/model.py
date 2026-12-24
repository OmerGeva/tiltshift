"""Omni San Francisco Hotel, 500 California Street. Metres, see source.json.

Local X runs east along California Street, Y north along Montgomery Street.
Z=0 is the map's ground at PLACE, about 7.0 m NAVD88.
"""
from math import cos, pi, sin
import numpy as np
from art import (ashlar, brick, clear_glass, earcut, glass, lit, metal, warm, window)

# Survey outline of the tower, simplified to right angles.
OUTLINE = [(-25.2, -17.75), (17.65, -17.75), (17.65, 25.3), (2.25, 25.3), (2.25, 21.05),
           (-5.1, 21.05), (-5.1, 4.85), (-20.9, 4.85), (-20.9, -2.65), (-25.2, -2.65)]
PLACE = dict(name="Omni San Francisco Hotel", at=[-122.4031246, 37.7930907], angle=8.85,
             group="building", order=70, view=[0, 0, 29, 18.5, 52, -30], detail=70,
             replace=[OUTLINE])

BASE, STONE, TRIM = ashlar("c2a178"), ashlar("d6c3a0"), "dccdae"
BRICK, REAR = brick("9c6153"), brick("a5776a")
FRAME, IRON, PLINTH, SHADE = "e6dcc0", metal("35424b"), "c9c8c4", "8f7857"
PANES = [glass("566773"), glass("66767f"), glass("4b5b67"), glass("738087")]
ROOF, LEDGE, UNIT, DUCT = "bdbcb7", "e2dccd", metal("a9adad"), metal("c0c2c0")

# Floor levels between the surveyed ground and roof are estimates.
CORNICE, BAND, FIRST, PITCH, FRIEZE, LOGGIA, CORBEL, TOP = (
    12.1, 16.6, 17.5, 3.55, 49.6, 53.3, 59.4, 62.0)
WALL_S, WALL_E = -17.25, 17.2  # wall planes, inside the cornice outline


def pane(seed):
    """One occupied room in five, in the same bays at both detail levels."""
    r = (seed*7919 + seed*seed*31 + seed//7*113) % 101
    if r < 15:
        return window(("ffd394", "ffc67e", "ffe0ac")[r % 3])
    return PANES[r % 4]


def face(w, ring, holes, paint, out=0.):
    """A flat wall with real openings, drawn once so no strips overlap."""
    paths = [ring]+holes
    pts = [p for path in paths for p in path]
    ends = np.cumsum([len(p) for p in paths], dtype=np.uint32)
    ids = earcut.triangulate_float64(np.array(pts, dtype=np.float64), ends).reshape(-1, 3)
    for i, j, k in ids:
        (a, b), (c, d), (e, f) = pts[i], pts[j], pts[k]
        if (c-a)*(f-b)-(d-b)*(e-a) < 0:
            j, k = k, j
        w.model.tri(*(w.pt(*pts[n], out) for n in (i, j, k)), paint)


def rect(s, z, wide, high):
    return [(s-wide/2, z), (s+wide/2, z), (s+wide/2, z+high), (s-wide/2, z+high)]


def arch(s, foot, r, crown, n=10):
    spring = crown-r
    return [(s-r, foot), (s+r, foot)] + [
        (s+r*cos(pi*i/n), spring+r*sin(pi*i/n)) for i in range(n+1)]


def grid(w, lo, hi, sills, high, columns, paint):
    """A wall of regular rectangular openings as bands and piers.
    The repeated order of its corners compresses far better than earcut."""
    edge = lo
    for z in sills:
        if z > edge:
            w.panel(w.length/2, edge, w.length, z-edge, paint, 0)
        s = 0
        for c, wide in columns+[(w.length, 0)]:
            stop = c-wide/2
            w.panel((s+stop)/2, z, stop-s, high, paint, 0)
            s = c+wide/2
        edge = z+high
    w.panel(w.length/2, edge, w.length, hi-edge, paint, 0)


def reveal(w, path, depth, paint, out=0., open_foot=False):
    """The sides of an opening, facing into it."""
    for i, (a, b) in enumerate(zip(path, path[1:]+path[:1])):
        if open_foot and i == 0:
            continue
        w.model.quad(w.pt(*a, out), w.pt(*b, out), w.pt(*b, out-depth), w.pt(*a, out-depth), paint)


def fan(w, path, out, paint):
    """A convex pane behind an opening."""
    for i in range(1, len(path)-1):
        w.model.tri(w.pt(*path[0], out), w.pt(*path[i], out), w.pt(*path[i+1], out), paint)


def archivolt(w, s, spring, r, wide, out, paint, n=10):
    """A flat arch moulding, proud of the wall."""
    ring = [(cos(pi*i/n), sin(pi*i/n)) for i in range(n+1)]
    for (a, b), (c, d) in zip(ring, ring[1:]):
        w.model.quad(w.pt(s+r*a, spring+r*b, out), w.pt(s+(r+wide)*a, spring+(r+wide)*b, out),
                     w.pt(s+(r+wide)*c, spring+(r+wide)*d, out), w.pt(s+r*c, spring+r*d, out), paint)


def ledge(w, z, h, depth, paint, grow=0.):
    """A projecting course. grow carries it round the street corner."""
    a, b = (0, w.length+grow) if grow >= 0 else (grow, w.length)
    w.box((a+b)/2, z, b-a, depth, h, paint, out=depth/2)


def sash(w, s, z, wide, high, seed):
    """Cream double-hung window. Recessed close up, a flush panel far away."""
    m = w.model
    if not m.detail:
        w.panel(s, z, wide, high, FRAME, .04)
        w.panel(s, z+.1, wide-.26, high-.2, pane(seed), .09)
        return
    w.panel(s, z, wide, high, FRAME, -.24)
    w.panel(s, z+.1, wide-.24, high/2-.13, pane(seed), -.2)
    w.panel(s, z+high/2+.03, wide-.24, high/2-.13, pane(seed), -.2)


def street(m, a, b, side):
    """The two street fronts: ten bays, single windows at the ends, pairs between."""
    w = m.wall(a, b)
    # A bay on the 5 mm storage grid repeats exactly, which packs smaller.
    n, pitch = 10, 4.1
    margin = round((w.length-n*pitch)/2, 2)
    bay = [margin+pitch*(i+.5) for i in range(n)]
    south = side == 0
    grow = .4 if south else 0
    ground = (lambda s: 1.62-.054*s) if south else (lambda s: -.62-.008*s)

    # Rusticated two-storey base with an arcade.
    arches = [(bay[i], 1.3, 5.5) for i in ((0, 1, 2, 3, 6, 7, 8, 9) if south else range(7))]
    if not south:
        arches.append(((bay[7]+bay[8])/2, 2.1, 5.5))
    squares = [i for i in range(n) if not south or i not in (4, 5)]
    entry = (bay[4]+bay[5])/2
    holes = [arch(s, -2.5, r, top, 10 if m.detail else 5) for s, r, top in arches]
    if south:
        holes.append(arch(entry, -2.5, 3.0, 10.0, 16 if m.detail else 8))
    else:
        holes.append(rect(bay[9]+.3, -2.5, 1.3, 5.5))
    lights = [rect(bay[i], 8.3, 1.75, 2.3) for i in squares]
    face(w, [(0, -3), (w.length, -3), (w.length, CORNICE), (0, CORNICE)],
         holes+(lights if m.detail else []), BASE)
    for k, (s, r, top) in enumerate(arches):
        shape = holes[k]
        reveal(w, shape, .75, SHADE if m.detail else BASE, open_foot=True)
        fan(w, shape, -.75, IRON)
        # Lamps show in the upper light of a few arches, the rest stay dark.
        glow = warm("c98e56") if (k*3+side) % 4 == 1 else glass("3d4d58")
        g = ground(s)
        for t in (-.5, .5):
            w.panel(s+t*r*.92, g+.75, r*.78, 5.5-r-g-1.2, glow, -.68)
        if m.detail:
            w.panel(s, 5.5-r-.1, r*1.7, r*.72, glass("53656f"), -.68)
            w.panel(s, 5.5-r-.35, r*2, .22, IRON, -.62)
    for k, i in enumerate(squares):
        s = bay[i]
        tint = warm("dba766") if (i*5+side*2) % 7 in (1, 4) else glass("4c5d68")
        if m.detail:
            reveal(w, lights[k], .3, SHADE)
            w.panel(s, 8.3, 1.75, 2.3, IRON, -.3)
            for x in (-.42, .42):
                w.panel(s+x, 8.4, .72, 1.25, tint, -.26)
                w.panel(s+x, 9.73, .72, .77, tint, -.26)
            w.box(s, 7.93, 2.2, .24, .37, STONE, out=.12)
        else:
            w.panel(s, 8.3, 1.75, 2.3, tint, .05)

    # Pale granite plinth steps with the hill.
    cuts = sorted([(s-r, s+r) for s, r, _ in arches] +
                  ([(entry-3.0, entry+3.0)] if south else [(bay[9]-.35, bay[9]+.95)]))
    edge = 0
    for lo, hi in cuts+[(w.length, w.length)]:
        if lo-edge > .2:
            s = (lo+edge)/2
            w.box(s, -3, lo-edge, .08, ground(s)+1.15+3, PLINTH, out=.04)
        edge = hi
    if m.detail:
        # Blank discs in the arcade spandrels. Their ornament is left out.
        for (s, r, _), (t, q, _) in zip(arches, arches[1:]):
            if t-s < pitch*1.6:
                x = (s+r+t-q)/2
                for i in range(12):
                    p, q2 = 2*pi*i/12, 2*pi*(i+1)/12
                    m.tri(w.pt(x, 6.45, .1), w.pt(x+.5*cos(p), 6.45+.5*sin(p), .07),
                          w.pt(x+.5*cos(q2), 6.45+.5*sin(q2), .07), "d9d2c2")
    if south:
        entrance(w, entry, holes[-1], ground(entry))
    else:
        reveal(w, holes[-1], .4, SHADE, open_foot=True)
        fan(w, holes[-1], -.4, IRON)

    # Base cornice, pale stone storey and dentilled band.
    ledge(w, CORNICE+.45, .4, .45, TRIM, .45 if south else 0)
    ledge(w, CORNICE, .45, .16, BASE, .16 if south else 0)
    columns = [(bay[i]+d, 1.5 if d == 0 else 1.12, i, j) for i in range(n)
               for j, d in enumerate((0,) if i in (0, n-1) else (-.9, .9))]
    storeys = [(CORNICE, FIRST, [13.6], STONE), (FIRST, LOGGIA, [
        FIRST+.22+PITCH*f for f in range(9)]+[FRIEZE+.3], BRICK)]
    for part, (lo, hi, sills, paint) in enumerate(storeys):
        if not m.detail:
            w.panel(w.length/2, lo, w.length, hi-lo, paint, 0)
        for f, z in enumerate(sills):
            if m.detail:
                top = sills[f+1] if f+1 < len(sills) else hi
                grid(w, lo if f == 0 else z, top, [z], 2.05, [c[:2] for c in columns], paint)
            for c, (s, wide, i, j) in enumerate(columns):
                if m.detail:
                    reveal(w, rect(s, z, wide, 2.05), .24, SHADE if part == 0 else "7c4437")
                    if part:
                        w.panel(s, z-.14, wide+.2, .14, TRIM, .05)
                sash(w, s, z, wide, 2.05, 1+c+(f+part*3)*23+side*311)
    ledge(w, BAND+.3, .6, .28, TRIM, .28 if south else 0)
    ledge(w, FRIEZE-.22, .22, .12, TRIM, .12 if south else 0)
    ledge(w, LOGGIA-.4, .5, .26, TRIM, .26 if south else 0)
    if m.detail:
        for lo, step, wide, high, deep in ((CORNICE+.05, .82, .3, .4, .38), (BAND+.08, .55, .27, .22, .2)):
            count = round(w.length/step)
            for i in range(count):
                s = (i+.5)*w.length/count
                w.panel(s, lo, wide, high, TRIM, deep)
                m.quad(w.pt(s-wide/2, lo, deep), w.pt(s-wide/2, lo, 0),
                       w.pt(s+wide/2, lo, 0), w.pt(s+wide/2, lo, deep), SHADE)

    # Arcaded top storey: paired arched lights under one round arch.
    openings, seeds = [], []
    for i, s in enumerate(bay):
        for j, d in enumerate((0,) if i in (0, n-1) else (-.8, .8)):
            openings.append(arch(s+d, 54.0, .56, 57.4, 6 if m.detail else 3))
            seeds.append(700+side*97+i*5+j)
    face(w, [(0, LOGGIA), (w.length, LOGGIA), (w.length, TOP-.6), (0, TOP-.6)],
         openings if m.detail else [], STONE)
    for path, seed in zip(openings, seeds):
        s = (path[0][0]+path[1][0])/2
        if m.detail:
            reveal(w, path, .4, SHADE)
            fan(w, path, -.4, FRAME)
            w.panel(s, 54.1, .88, .95, pane(seed), -.34)
            w.panel(s, 56.05, .88, .8, pane(seed), -.34)
            w.panel(s, 55.1, 1.06, .85, IRON, -.12)
        else:
            fan(w, path, .06, pane(seed))
            w.panel(s, 55.1, 1.06, .75, IRON, .12)
    for i in range(1, n-1):
        archivolt(w, bay[i], 57.05, 1.52, .3, .14, TRIM, 10 if m.detail else 5)
    for i in range(1, n):
        s = margin+pitch*i
        if m.detail:
            w.box(s, LOGGIA+.1, .42, .3, 3.45, TRIM, out=.15)
            w.box(s, 56.8, .72, .4, .32, TRIM, out=.2)
        else:
            w.panel(s, LOGGIA+.1, .55, 3.7, TRIM, .12)

    # Corbel arcade beneath the roof edge.
    count = 50
    if m.detail:
        step = w.length/count
        for i in range(count):
            s = (i+.5)*step
            w.panel(s, 59.75, step*.55, .85, SHADE, .03)
            w.box(i*step+.12, 59.55, .24, .36, 1.25, TRIM, out=.18)
    else:
        w.panel(w.length/2, 59.9, w.length, .7, "b7a27e", .05)
    ledge(w, 60.8, .6, .4, TRIM, grow)


def entrance(w, s, shape, g):
    """Round portal with three stepped orders and a fan-shaped glass canopy."""
    m = w.model
    n = 16 if m.detail else 8
    spring, bronze = 7.0, metal("a87f4b")
    archivolt(w, s, spring, 3.02, .85, .09, STONE, n)
    path, out = shape, 0
    for k, r in enumerate((2.65, 2.3, 1.98) if m.detail else (1.98,)):
        reveal(w, path, .4 if m.detail else 1.2, SHADE, out, True)
        out -= .4 if m.detail else 1.2
        outer = (path[1][0]-path[0][0])/2
        tint = ("b8925f", "a27c4e", "b8925f")[k]
        archivolt(w, s, spring, r, outer-r, out, tint, n)
        for t in (-1, 1):
            w.panel(s+t*(outer+r)/2, -2.5, outer-r, spring+2.5, tint, out)
        path = arch(s, -2.5, r, spring+r, n)
    fan(w, path, out-.02, IRON)
    fan(w, arch(s, 4.1, 1.8, spring+1.8, n), out+.03, glass("465965"))
    if m.detail:
        for t in (-.9, 0, .9):
            w.panel(s+t, 4.1, .1, spring-4.1+(1.8**2-t*t)**.5, IRON, out+.07)
        w.panel(s, spring-.1, 3.6, .14, IRON, out+.07)
    w.panel(s, 3.6, 3.96, .5, bronze, out+.08)
    for t in (-1.45, -.5, .5, 1.45):
        w.panel(s+t, g+.15, .8, 3.3-g, warm("d99a55"), out+.05)
    # Canopy: a shallow fan, high at the outer edge.
    z, half = 5.3, 4.4
    rim = [(s-half*cos(pi*i/10), .2+3.1*sin(pi*i/10)) for i in range(11)]
    lift = lambda o: z+.13*o
    for (a, p), (b, q) in zip(rim, rim[1:]):
        m.tri(w.pt(s, z, .2), w.pt(a, lift(p), p), w.pt(b, lift(q), q), clear_glass("9fc0ba"))
        m.tri(w.pt(s, z-.05, .2), w.pt(b, lift(q)-.05, q), w.pt(a, lift(p)-.05, p), metal("7f9690"))
        if m.detail:
            m.beam(w.pt(a, lift(p), p), w.pt(b, lift(q), q), .07, metal("6e7f7b"), 4)
            m.beam(w.pt(s, z-.35, .2), w.pt(a, lift(p)-.08, p), .06, metal("8d9a96"), 4)
    m.light(*w.pt(s, 4.6, 1.8), 7, "ffb765")


def rear(m, a, b, foot, rows, cols, phase=0):
    """Party and light-court walls. Openings here are estimated."""
    w = m.wall(a, b)
    w.panel(w.length/2, foot, w.length, 61.5-foot, REAR if cols else BRICK, 0)
    for f in rows:
        z = FIRST+.3+PITCH*f
        if z < foot+1:
            continue
        for i in range(cols):
            s = w.length*(i+.5)/cols
            c = pane(1300+phase*53+f*17+i)
            if m.detail:
                w.panel(s, z-.08, 1.42, 2.0, FRAME, .04)
                w.panel(s, z, 1.2, 1.82, c, .08)
            else:
                w.panel(s, z, 1.2, 1.82, c, .06)


def build(m):
    street(m, (-25.2, WALL_S), (WALL_E, WALL_S), 0)
    street(m, (WALL_E, WALL_S), (WALL_E, 25.3), 1)

    # Plain party walls and the brick light court behind the two street wings.
    rear(m, (WALL_E, 25.3), (2.25, 25.3), -3, (), 0)
    rear(m, (2.25, 25.3), (2.25, 21.05), -3, (), 0)
    rear(m, (2.25, 21.05), (-5.1, 21.05), -3, range(0, 12), 2, 1)
    rear(m, (-5.1, 21.05), (-5.1, 4.85), -3, range(0, 12), 5, 2)
    rear(m, (-5.1, 4.85), (-20.9, 4.85), -3, range(0, 12), 5, 3)
    rear(m, (-20.9, 4.85), (-20.9, -2.65), -3, (), 0)
    rear(m, (-20.9, -2.65), (-25.2, -2.65), -3, (), 0)
    rear(m, (-25.2, -2.65), (-25.2, WALL_S), -3, (), 0)
    west = m.wall((-25.2, -2.65), (-25.2, WALL_S))
    if m.detail:  # recessed blind panels
        for f in range(4, 10):
            west.panel(west.length*.62, FIRST+.3+PITCH*f, 1.5, 2.0, "7c4437", .04)

    # Low rear annexe in the light court, with a gently cambered roof.
    low = [(-18.0, 4.85), (-5.1, 4.85), (-5.1, 21.05), (2.25, 21.05), (2.25, 24.9), (-18.0, 24.9)]
    m.sides(low, -3, low, 12.4, "c9c1b3")
    m.cap(low, 12.4, "a9adae")
    m.box(-11.55, 13.0, 12.4, 5.2, 15.2, .45, "b6b9b9", bottom=False)
    side = [(-24.6, -2.65), (-20.9, -2.65), (-20.9, 4.85), (-18.0, 4.85), (-18.0, 24.9), (-24.6, 24.9)]
    m.sides(side, -3, side, 6.7, "b9b1a4")
    m.cap(side, 6.7, "a3a5a5")

    # Pale stone roof ledge, thin parapet, then the recessed roof.
    eave = [(-25.2, -17.75), (17.65, -17.75), (17.65, 25.3), (2.25, 25.3), (2.25, 21.05),
            (-5.1, 21.05), (-5.1, 4.85), (-20.9, 4.85), (-20.9, -2.65), (-25.2, -2.65)]
    outer = [(-24.2, -16.2), (15.95, -16.2), (15.95, 24.6), (2.95, 24.6), (2.95, 20.35),
             (-4.7, 20.35), (-4.7, 4.4), (-20.5, 4.4), (-20.5, -3.35), (-24.2, -3.35)]
    inner = [(-23.9, -15.9), (15.65, -15.9), (15.65, 24.3), (3.25, 24.3), (3.25, 20.05),
             (-4.4, 20.05), (-4.4, 4.1), (-20.2, 4.1), (-20.2, -3.65), (-23.9, -3.65)]
    m.sides(eave, 61.4, eave, TOP, LEDGE)
    m.cap(eave, TOP, LEDGE, [outer[::-1]])
    m.sides(outer, TOP, outer, 62.7, LEDGE)
    m.cap(outer, 62.7, LEDGE, [inner[::-1]])
    m.sides(inner[::-1], 61.5, inner[::-1], 62.7, "a59c8c")
    m.cap(inner, 61.5, ROOF)
    # The soffit closes the street overhang.
    for ring in ([(-25.2, -17.75), (-25.2, WALL_S), (WALL_E, WALL_S), (17.65, -17.75)],
                 [(17.65, -17.75), (WALL_E, WALL_S), (WALL_E, 25.3), (17.65, 25.3)]):
        m.quad(*((x, y, 61.4) for x, y in ring), SHADE)

    # Mechanical penthouse with an open well around the cooling plant.
    house = [(-2.5, -14.3), (13, -14.3), (13, 7.8), (4.75, 7.8), (4.75, 5.5), (-2.5, 5.5)]
    well = [(3.2, -13.3), (3.2, -7.1), (12.2, -7.1), (12.2, -13.3)]
    m.sides(house, 61.5, house, 65.55, "c9c5bb")
    m.cap(house, 65.55, "cfcfcb", [well])
    m.sides(well, 61.5, well, 65.55, "9b9a95")
    m.cap(well[::-1], 61.55, "8d8f8f")
    m.box(8.15, -9.5, 61.55, 5.7, 4.0, 6.45, UNIT, bottom=False)
    # Larger rooftop plant follows survey returns. Small pieces close up only.
    for x, y, wide, deep, high in ((1.3, 6.4, 6.4, 1.6, 1.7), (6.3, 12.3, 3.5, 2.2, 1.4),
                                   (10.3, 12.3, 4.1, 2.4, 1.4), (14.6, 10.9, 1.2, 8.2, 1.3),
                                   (-13.5, -9.4, 2.1, 7.2, 1.5), (-8.4, -8.2, 1.5, 5.6, 1.9)):
        m.box(x, y, 61.5, wide, deep, high, UNIT, bottom=False)
    if m.detail:
        for x in (6.3, 8.15, 10.0):
            m.column(x, -9.5, 68.0, .82, .3, metal("5f696c"), 14, cap=metal("49545a"))
        for x, y, wide, deep, high in (
                (-21.6, -9.6, 4.4, 1.1, 2.4), (-18.7, -4.4, 2.7, 1.7, 2.4), (6.2, 10.2, 3.4, 1.3, 1.6),
                (8.2, 21.0, 1.2, 4.2, 2.5), (8.1, 19.3, 2.9, 1.3, 2.3), (4.8, 18.0, 1.3, 1.5, 2.0),
                (6.6, 15.1, 4.4, .9, 1.2), (-17.2, -7.2, .8, 3.0, 1.4)):
            m.box(x, y, 61.5, wide, deep, high, DUCT, bottom=False)
        for x, y in ((1.2, 3.4), (3.9, 3.4), (1.2, -2.2), (3.9, -2.2), (1.1, -10.3)):
            m.box(x, y, 65.55, .8, .8, .45, DUCT, bottom=False)
