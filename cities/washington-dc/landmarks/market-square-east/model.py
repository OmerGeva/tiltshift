"""Market Square East: a giant Doric screen bent around the Navy Memorial,
with residential setbacks, an open loggia and a roof terrace above."""
from math import hypot
from art import ashlar, glass, warm, metal, water, edges, along

PLACE = dict(
    name="Market Square East",
    at=[-77.0223928, 38.8944387],
    angle=0,
    group="building",
    detail=62,
    replace=[[0, 0, 4, 4]],
    view=[-4, -6, 17, 18.15, 55, 32],
)

STONE = ashlar("ddd0b8")
WALL = ashlar("bda98d")
TRIM = "e6dcc8"
PALE = "e9e4d8"
DARK = glass("2f3c47")
PANE = glass("4c6070")
ROOM = warm("5d6a70")
FRAME = "2b3437"
GRAVEL = "bfa988"
PAVER = "d9d3c5"
AWNING = "2f5b49"

# Levels. Only the roof median and the plant maximum are surveyed.
BELT, LEDGE, CAPITAL, SOFFIT, TERRACE = 5.3, 8.6, 23.5, 26.45, 27.4
LOGGIA, SLAB, BEAM, ROOF, PLANT = 30.4, 33.3, 36.0, 39.42, 43.48

# Surveyed roof edge in local metres, counterclockwise from the northeast.
CURVE = [(-36.3, -2.8), (-34.91, -3.27), (-31.8, -4.7), (-28.85, -6.42), (-26.08, -8.41),
         (-23.51, -10.66), (-21.16, -13.16), (-19.07, -15.86), (-17.25, -18.75),
         (-15.72, -21.81), (-14.48, -25.0), (-13.56, -28.29), (-12.95, -31.66),
         (-12.68, -35.07), (-12.75, -39.6)]
BAYS = 9


def resample(path, n):
    """Equal steps, so that every facet of the curve is one column bay."""
    run = [hypot(b[0]-a[0], b[1]-a[1]) for a, b in zip(path, path[1:])]
    out = [path[0]]
    for k in range(1, n):
        s = sum(run)*k/n
        for a, b, d in zip(path, path[1:], run):
            if s <= d:
                out.append(along(a, b, s/d))
                break
            s -= d
    return out+[path[-1]]


ARC = resample(CURVE, BAYS)
OUTLINE = [(30.14, 31.5), (-38.18, 31.45)]+ARC+[(6, -39.57), (6, -37.1), (30.14, -37.05)]
SIMPLE = [(30.14, 31.5), (-38.18, 31.45)]+ARC+[(30.14, -39.57)]
# The set-back floors stop short of the avenue pavilion, with eight curved bays.
UPPER = resample(CURVE[:-1], 8)
STEPPED = [(30.14, 31.5), (-38.18, 31.45)]+UPPER+[(30.14, -35.07)]
# Edge order: north, west, curved bays, south (three edges in OUTLINE), east.


def inset(ring, sizes):
    """Move each edge inward by its own distance and meet the neighbours."""
    lines = []
    for (a, b), d in zip(edges(ring), sizes):
        n = hypot(b[0]-a[0], b[1]-a[1])
        u, v = (b[0]-a[0])/n, (b[1]-a[1])/n
        lines.append((a[0]-v*d, a[1]+u*d, u, v))
    out = []
    for i, (x, y, u, v) in enumerate(lines):
        p, q, r, s = lines[i-1]
        t = ((x-p)*v-(y-q)*u)/(r*v-s*u)
        out.append((p+t*r, q+t*s))
    return out


def setback(ring, north, west, curve, south, east):
    return inset(ring, [north, west]+[curve]*(len(ring)-4)+[south, east])


BASE = inset(OUTLINE, [.8]*len(OUTLINE))
MIDDLE = setback(SIMPLE, .8, .8, 3.5, 3.35, .8)
SCREEN = inset(OUTLINE, [1.95]*len(OUTLINE))
HOUSE = setback(STEPPED, 4.2, 4.2, 3.4, 2.5, 4.8)
INNER = setback(STEPPED, 6.1, 6.1, 5.3, 4.4, 6.7)
COURT = [(-8.4, 2.6), (-1.2, -9.4), (12.6, -9.4), (12.6, 2.6)]


def band(m, outer, inner, z, top, tint, bottom=False):
    """A continuous parapet or balcony slab between two parallel rings."""
    m.sides(outer, z, outer, top, tint)
    m.sides(inner[::-1], z, inner[::-1], top, tint)
    for (a, b), (c, d) in zip(edges(outer), edges(inner)):
        m.quad((*a, top), (*b, top), (*d, top), (*c, top), tint)
        if bottom:
            m.quad((*b, z), (*a, z), (*c, z), (*d, z), tint)


def occupied(i, j, k):
    """A repeatable scatter of rooms, independent of the detail level."""
    return (i*37+j*53+k*71+i*j*11+j*k*29) % 100 < 20


def bays(wall, n):
    return [(k, wall.length*(k+.5)/n) for k in range(n)]


def stack(m, w, side, n, levels, height, width, dark, out=.07):
    """Rows of windows. Far away, one dark strip per bay carries the lit rooms."""
    for k, s in bays(w, n):
        if not m.detail and len(levels) > 1:
            w.panel(s, levels[0], width, levels[-1]+height-levels[0], dark, out)
        for j, z in enumerate(levels):
            on = occupied(side, j+round(levels[0]), k)
            half = -1 if (side+j+k) % 2 else 1
            if m.detail or len(levels) == 1:
                w.panel(s, z, width, height, dark, out)
            if on:
                w.panel(s+half*width/4, z+.08, width/2-.16, height-.16, ROOM, out+.05)


def punched(m, w, side, n):
    """The tan side elevations: storefronts, paired sashes and attic windows."""
    step = w.length/n
    stack(m, w, side, n, [.3], 4.35, step*.68, DARK)
    stack(m, w, side, n, [6.05], 1.55, step*.56, PANE)
    levels = [9.45+j*2.98 for j in range(5)]
    stack(m, w, side, n, levels, 2.02, step*.52, PANE)
    stack(m, w, side, n, [24.4], 1.35, step*.52, PANE)
    if not m.detail:
        return
    for k, s in bays(w, n):
        w.panel(s, .3, .14, 4.35, FRAME, .13)
        for z, h in [(6.05, 1.55), (24.4, 1.35)]+[(z, 2.02) for z in levels]:
            w.panel(s, z, .3, h, TRIM, .15)
        for z in levels:
            w.panel(s, z-.72, step*.52, .72, TRIM, .09)
            w.panel(s, z+1.0, step*.52, .07, TRIM, .14)
        if side == 3 or k % 3 == 1:
            w.box(s, 3.35, step*.62, .9, .5, AWNING, .45)


def giant_order(m):
    """Curved front and Pennsylvania Avenue pavilion share one corner column."""
    curve = m.walls(MIDDLE)[2:2+BAYS]
    foot = m.walls(BASE)
    a, b = SCREEN[2+BAYS], SCREEN[3+BAYS]
    posts = SCREEN[2:3+BAYS]+[along(a, b, t) for t in (1/3, 2/3, 1)]
    for x, y in posts:
        m.column(x, y, LEDGE, .93, CAPITAL-LEDGE, STONE, 14 if m.detail else 7, .75, cap=False)
        if m.detail:
            m.column(x, y, LEDGE, 1.1, .3, TRIM, 12)
            m.column(x, y, CAPITAL-.85, .77, .5, TRIM, 12, 1.08)
        m.box(x, y, CAPITAL-.35, 2.15, 2.15, .35, TRIM)

    south = MIDDLE[2+BAYS]
    stops = [south]+[(p[0], south[1]) for p in posts[-3:]]
    fronts = [(w, 20+i) for i, w in enumerate(curve)]
    fronts += [(m.wall(p, q), 40+i) for i, (p, q) in enumerate(zip(stops, stops[1:]))]
    levels = [9.2+j*2.92 for j in range(5)]
    for w, side in fronts:
        c = w.length/2
        w.panel(c, LEDGE, w.length, CAPITAL-LEDGE, DARK, .05)
        for j, z in enumerate(levels):
            for k in range(3):
                s = w.length*(k+.5)/3
                if occupied(side, j, k):
                    w.panel(s, z+.1, w.length*.24, 1.75, ROOM, .12)
                elif m.detail:
                    w.panel(s, z+.1, w.length*.24, 1.75, PANE, .12)
            if m.detail:
                w.panel(c, z-.45, w.length, .3, FRAME, .16)

    # Rusticated ground arcade, small second-floor openings and attic frieze.
    lower = [(w, 60+i) for i, w in enumerate(foot[2:2+BAYS])]
    p, q = BASE[2+BAYS], BASE[3+BAYS]
    cuts = [along(p, q, t/3) for t in range(4)]
    lower += [(m.wall(u, v), 80+i) for i, (u, v) in enumerate(zip(cuts, cuts[1:]))]
    for w, side in lower:
        c = w.length/2
        lit = occupied(side, 2, 1)
        w.arch(c, .25, 3.3, 4.6, ROOM if lit else DARK, .07, 8 if m.detail else 4)
        w.panel(c, 6.15, 2.5, 1.45, ROOM if occupied(side, 5, 2) else PANE, .07)
        for t in (.27, .73):
            w.panel(w.length*t, 24.4, 1.45, 1.35,
                    ROOM if occupied(side, 7, round(t*10)) else PANE, .07)
        if m.detail:
            w.panel(c, 6.15, .14, 1.45, TRIM, .12)
            w.panel(c, .25, .12, 4.3, FRAME, .12)
            w.panel(c, 3.15, 3.3, .2, STONE, .15)
            w.box(c, 4.72, .62, .22, .58, TRIM, .1)
            w.box(c, 2.5, 3.2, 1.0, .5, AWNING, .5)


def residences(m):
    """Five apartment levels: attic, terrace, two-storey loggia and top floor."""
    m.prism(HOUSE, TERRACE, LOGGIA, PALE, cap=False)
    m.cap(HOUSE, LOGGIA, PAVER, holes=[COURT])
    m.sides(INNER, LOGGIA, INNER, ROOF, PALE)
    m.cap(INNER, ROOF, GRAVEL, holes=[COURT])
    well = COURT[::-1]  # clockwise once reversed, so the faces look into the court
    m.sides(well, TERRACE, well, ROOF, PALE)
    for i, w in enumerate(m.walls(well)):
        stack(m, w, i+180, 4, [TERRACE+.4+3*j for j in range(4)], 2, w.length*.17, PANE)

    lip = inset(HOUSE, [-.18]*len(HOUSE))
    shelf = inset(HOUSE, [.32]*len(HOUSE))
    band(m, lip, shelf, LOGGIA-.25, LOGGIA+.85, TRIM)
    band(m, HOUSE, INNER, SLAB-.15, SLAB+.12, PALE, bottom=True)
    band(m, lip, INNER, BEAM, BEAM+.75, TRIM, bottom=True)
    band(m, inset(INNER, [-.35]*len(INNER)), inset(INNER, [.3]*len(INNER)),
         ROOF-.5, ROOF+.3, TRIM, bottom=True)

    counts = [12, 6]+[1]*(len(UPPER)-1)+[7, 12]
    posts = inset(HOUSE, [.42]*len(HOUSE))
    for i, (n, w, back, line) in enumerate(zip(
            counts, m.walls(HOUSE), m.walls(INNER), m.walls(posts))):
        for k in range(n):
            x, y = line.xy(line.length*k/n)
            m.box(x, y, LOGGIA+.85, .68, .68, BEAM-LOGGIA-.85, PALE, line.angle,
                  top=False, bottom=False)
            if m.detail:
                w.panel(w.length*(k+.5)/n, SLAB+.12, w.length/n-.7, .8, metal("65817a"), -.12)
                if i in (0, 1, len(counts)-1) and k:
                    w.box(w.length*k/n, TERRACE, .24, 2.3, 1.9, PALE, 1.15)
        stack(m, w, i+100, n, [TERRACE+.35], 2.15, w.length/n*.66, PANE)
        stack(m, back, i+120, n, [LOGGIA+.3], 2.35, back.length/n*.78, DARK)
        stack(m, back, i+140, n, [SLAB+.3], 2.2, back.length/n*.78, DARK)
        stack(m, back, i+160, n, [BEAM+.95], 1.8, back.length/n*.74, PANE)
        if m.detail:
            for k, s in bays(w, n):
                w.panel(s, TERRACE+.35, .16, 2.15, PALE, .14)
            for k, s in bays(back, n):
                for t in (-.16, .16):
                    back.panel(s+t*back.length/n, BEAM+.95, .1, 1.8, PALE, .14)


def rooftop(m):
    # Plant enclosure with a covered west end and an open cooling tower bay.
    m.box(-8, 9.1, ROOF, 9, 9.8, PLANT-ROOF, PALE, top=GRAVEL, bottom=False)
    ring = [(-3.5, 4.2), (13.2, 4.2), (13.2, 14), (-3.5, 14)]
    core = [(-3.5, 4.6), (12.8, 4.6), (12.8, 13.6), (-3.5, 13.6)]
    band(m, ring, core, ROOF, PLANT, PALE)
    m.cap(core, ROOF+1.2, "69716f")
    m.box(7, 9.1, ROOF+1.2, 11, 7.2, 2.15, metal("aab4b5"), bottom=False)
    for x in (3.4, 7, 10.6):
        m.column(x, 9.1, ROOF+3.35, 1.6, .42, metal("c5cccb"), 14 if m.detail else 8,
                 cap="39464b")
        if m.detail:
            m.column(x, 9.1, ROOF+3.77, .36, .12, metal("c5cccb"), 8)
            for a in (.3, 1.35, 2.4):
                m.box(x, 9.1, ROOF+3.79, 2.9, .24, .05, "a4b0b1", a, bottom=False)
    m.box(-15, 8.4, ROOF, 3, 8, 2.3, PALE, bottom=False)
    m.box(14.7, 6, ROOF, 2.6, 1.7, 1.1, metal("a9b3b3"), bottom=False)
    # Two pale lift and stair housings flank the court.
    for y in (0, -5.8):
        m.box(14.1, y, ROOF, 2.6, 4, 1.9, PALE, bottom=False)

    # Swimming terrace.
    m.box(8.5, -19.8, ROOF, 26.6, 18.8, .3, PAVER, bottom=False)
    m.box(8, -14, ROOF+.3, 11.2, 6.2, .1, PALE, bottom=False)
    m.box(8, -14, ROOF+.4, 10.2, 5.2, .06, water("3b8f97"), bottom=False)
    m.box(9, -21.1, ROOF+.3, 7.8, 4.4, 2.5, PALE, bottom=False)
    for i, (x, y) in enumerate([(-3.4, -11.6), (-3.4, -27.6), (20.4, -11.6), (20.4, -27.6),
                                (2.2, -28), (15, -28)]):
        m.box(x, y, ROOF+.3, 1.7, 1.7, .6, "9a7f66", bottom=False)
        m.column(x, y, ROOF+.9, .95, 1.1, "557b48", 8 if m.detail else 5, .5)
    if m.detail:
        for j in range(5):
            for x in (-3.5, 20.5):
                m.box(x, -15-2.2*j, ROOF+.5, 1.9, .7, .18, "4c5a59", bottom=False)
        for x, y in [(-27, 19), (-24, 18.6), (-22, 18), (-9, 18), (-5, 18.5), (4, 18),
                     (9, 18), (16, 20), (19, 18), (17.5, 11.5), (18, 0), (18, -6),
                     (-26, 7), (-16, -1), (-15, -1.8)]:
            m.box(x, y, ROOF, 1, .8, .75, metal("cdd0cb"), bottom=False)
        m.box(-1.5, 0, TERRACE+.02, 3, 3, .5, "557b48", bottom=False)
        m.box(6, 0, TERRACE+.02, 3, 3, .5, "557b48", bottom=False)


def build(m):
    m.prism(BASE, -3, LEDGE-.55, STONE, cap=False)
    m.prism(inset(OUTLINE, [.55]*len(OUTLINE)), LEDGE-.55, LEDGE, TRIM, bottom=True)
    m.prism(MIDDLE, LEDGE, CAPITAL, WALL, cap=False)
    m.prism(BASE, CAPITAL, SOFFIT, STONE, cap=False, bottom=True)
    m.prism(OUTLINE, SOFFIT, TERRACE, TRIM, cap=PAVER, bottom=True)

    walls = m.walls(BASE)
    punched(m, walls[0], 1, 14)
    punched(m, walls[1], 2, 7)
    punched(m, walls[-2], 3, 5)
    punched(m, walls[-1], 4, 14)
    giant_order(m)
    if m.detail:
        for w in walls:
            w.box(w.length/2, BELT, w.length, .24, .34, TRIM, .12)
            w.box(w.length/2, CAPITAL+.05, w.length, .24, .4, TRIM, .12)
            n = round(w.length/1.85)
            for k in range(n):
                w.panel(w.length*(k+.5)/n, SOFFIT-.42, .8, .42, TRIM, .3)
    # Terrace parapet, set just inside the main cornice.
    rail = inset(OUTLINE, [.7]*len(OUTLINE))
    band(m, rail, inset(OUTLINE, [1.05]*len(OUTLINE)), TERRACE, TERRACE+.8, TRIM)

    residences(m)
    rooftop(m)
    for p in (ARC[3], ARC[6]):
        m.light(p[0]-1.2, p[1]-1.2, 3.2, 8, "ffc58a")
    m.light(-3.5, -41, 3.2, 8, "ffc58a")
