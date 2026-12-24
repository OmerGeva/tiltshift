"""Folded white panels and a stair of terraces above Fleet Place."""
from math import cos, sin, radians
from art import glass, metal, warm, window, clear_glass, leaf, rectangle

TURN = -2.56
# Survey outline in metres east and north of the anchor, counterclockwise.
SURVEY = [(-20.35, 22.36), (-22.10, -16.83), (-4.39, -17.60), (-4.09, -6.27),
          (4.89, -6.50), (4.39, -19.51), (13.91, -25.71), (31.53, 2.56),
          (8.56, 7.09), (7.39, 20.87)]
_c, _s = cos(radians(TURN)), sin(radians(TURN))
PLAN = [(x*_c+y*_s, y*_c-x*_s) for x, y in SURVEY]

ROOF = 65.53            # 215 ft in the footprint record
GROUND = 4.63           # estimated lobby storey
STOREY = (ROOF-GROUND)/20
BAYS = 11
SETBACK = 2.7           # estimated terrace depth
# Storeys below the terrace for each west bay, north to south.
STAIR = [14]*5+[15, 16, 17, 18, 18, 19]

PLACE = dict(name="101 Fleet Place", at=[-73.9814128, 40.6928021], angle=TURN,
             group="tower", order=420, detail=56,
             view=[0, 0, 33, 18.35, 48, 20], anchor=[0, 0, 71],
             replace=[PLAN], clear=[PLAN])

WHITE = "f5f4f0"
SHADE = "dcd8d1"
SIDE = "b4bcc2"
DARK = glass("4f606c")
PALE = glass("7b8b95")


def level(n):
    """Elevation of the top of storey n."""
    return GROUND+(n-1)*STOREY


def pane(face, floor, bay):
    """The same occupied rooms at either scale."""
    k = (floor*37+bay*61+face*23+(floor*bay)*7+(bay//3)*(floor//2)*11) % 29
    if k in (3, 17):
        return warm("d9ab72")
    if k == 11:
        return window("c9b590")
    return PALE if k % 5 == 0 else DARK


def openings(m, w, face, floor, bay, s, width):
    z = level(floor-1)+.62
    tint = pane(face, floor, bay)
    w.panel(s, z, width, 2.02, tint, .045)
    if m.detail:
        w.panel(s-width*.08, z, .13, 2.02, WHITE, .075)
        w.panel(s, z-.33, width, .22, "8d8f8e", .06)


def folds(m, w, start, stop, z, top, flip, step):
    """Slanted folded piers. The broad end alternates between tiers."""
    for j in range(start, stop+1):
        s = min(max(j*step, .62), w.length)
        low, high = (1.22, .5) if flip else (.5, 1.22)
        # The ridge leans with the panel, giving a zigzag up the frontage.
        lean0, lean1 = (.62, .06) if flip else (.06, .62)
        if j == 0:
            low, high, lean0, lean1 = .5, .5, .1, .1
        ridge0, ridge1 = w.pt(s-lean0, z, .62), w.pt(s-lean1, top, .62)
        m.quad(w.pt(s-low, z, .02), ridge0, ridge1, w.pt(s-high, top, .02), WHITE)
        m.quad(ridge0, w.pt(min(s+.12, w.length), z, .02),
               w.pt(min(s+.12, w.length), top, .02), ridge1, SHADE)


def west(m):
    """Street frontage, ordered from north to south."""
    street = m.wall(PLAN[0], PLAN[1])
    step = street.length/BAYS
    inner = m.wall(street.xy(0, -SETBACK), street.xy(street.length, -SETBACK))

    # Front slab, one run for each terrace level.
    runs, j = [], 0
    while j < BAYS:
        k = j
        while k < BAYS and STAIR[k] == STAIR[j]:
            k += 1
        runs.append((j, k, level(STAIR[j])))
        j = k
    for i, (j, k, top) in enumerate(runs):
        a, b = j*step, k*step
        ring = [street.xy(a), street.xy(b), street.xy(b, -SETBACK), street.xy(a, -SETBACK)]
        m.quad(street.pt(a, -3), street.pt(b, -3), street.pt(b, top), street.pt(a, top), WHITE)
        low = -3 if i == 0 else runs[i-1][2]
        m.quad((*ring[3], low), (*ring[0], low), (*ring[0], top), (*ring[3], top),
               SIDE if i == 0 else WHITE)
        if k == BAYS:
            m.quad((*ring[1], -3), (*ring[2], -3), (*ring[2], top), (*ring[1], top), SHADE)
        m.cap(ring, top, "a9a59b")
        # Parapet and the glass guard above it.
        street.box((a+b)/2, top, b-a, .3, .32, WHITE, -.15)
        street.panel((a+b)/2, top+.32, b-a-.1, .78, clear_glass("a9c3cc"), -.12)
        if m.detail:
            street.panel((a+b)/2, top+1.08, b-a, .06, metal("9ba5a8"), -.1)
            for q in range(j, k):
                if (q*5+i) % 3 != 1:
                    x, y = street.xy((q+.5)*step, -.85)
                    m.box(x, y, top, .7, 1.5, .5, "8a8175", bottom=False)
                    m.ellipsoid(x, y, top+.85, .5, .85, .55, leaf("5f7d4c"), 6, 4)

    for q in range(BAYS):
        for floor in range(2, 22):
            face = street if floor <= STAIR[q] else inner
            openings(m, face, 0, floor, q, (q+.385)*step, step*.53)

    # Three-storey tiers of folded piers. The tier under a step is cut short.
    tiers = [(2, 2), (3, 5), (6, 8), (9, 11), (12, 14), (15, 17), (18, 21)]
    for t, (lo, hi) in enumerate(tiers):
        for q in range(BAYS):
            for face, z, top in ((street, level(lo-1), level(min(hi, STAIR[q]))),
                                 (inner, level(max(lo-1, STAIR[q])), level(hi))):
                if top-z > .5:
                    folds(m, face, q+1, q+1, z, top, t % 2, step)
                    if q == 0:
                        folds(m, face, 0, 0, z, top, t % 2, step)
                    face.box((q+.5)*step, top-.13, step, .62, .26, WHITE, .31)

    # Lobby glazing, a plain service bay and a slim entrance canopy.
    for q in range(BAYS):
        s = (q+.5)*step
        if q == BAYS-1:
            street.panel(s, .1, step*.68, 3, metal("8f9698"), .06)
            continue
        if q == 4:
            continue
        street.panel(s, .3, step*.78, 3.5, warm("9c815c") if q in (5, 6) else glass("46545c"), .06)
        if m.detail:
            for u in (-.26, 0, .26):
                street.panel(s+u*step, .3, .1, 3.5, "4b5052", .1)
            street.panel(s, 2.75, step*.78, .1, "4b5052", .1)
    street.box(6*step, 3.72, 2.3*step, 1.7, .24, WHITE, .85)
    if m.detail:
        m.light(*street.xy(6*step, 1.2), 3.4, 5, "ffc98c")
    return inner


def build(m):
    street = m.wall(PLAN[0], PLAN[1])
    core = [street.xy(0, -SETBACK), street.xy(street.length, -SETBACK)]+PLAN[2:]
    m.prism(core, -3, ROOF, SHADE, cap="b9b6ae")
    west(m)

    ring = m.walls(core)
    # The lot-line wall to the north has no windows in the reference views.
    ring[-1].panel(ring[-1].length/2, 0, ring[-1].length, ROOF, SIDE, .03)
    if m.detail:
        for n in range(2, 22, 3):
            ring[-1].panel(ring[-1].length/2, level(n), ring[-1].length, .07, "98a2a9", .05)

    # Plainer courtyard and garden elevations.
    for i, w in enumerate(ring[1:-1], 1):
        count = max(1, round((w.length-.8)/3.55))
        step = (w.length-.8)/count
        for q in range(count):
            s = .4+(q+.5)*step
            for floor in range(1, 22):
                if floor == 1:
                    w.panel(s, .4, step*.66, 3.1, DARK, .045)
                else:
                    openings(m, w, i, floor, q, s, step*.58)
        if m.detail:
            for n in range(2, 21, 3):
                w.panel(w.length/2, level(n)-.09, w.length, .18, WHITE, .1)

    # Parapet, cut from the same outline as the roof.
    for w in ring:
        w.box(w.length/2, ROOF, w.length, .3, .95, WHITE, -.15)

    # Stair, lift and plant rooms strung across the narrow waist.
    for x, y, u, v, h in ((-10.6, 1.7, 6.2, 7.6, 4.3), (-3.2, .9, 7.4, 5, 5.2),
                          (4.2, .7, 4.6, 5, 4.3), (12.4, .6, 3.4, 5.6, 3.4)):
        m.box(x, y, ROOF, u, v, h, "c9c7c1", top="aaa79f", bottom=False)
        if m.detail:
            m.box(x, y, ROOF+h, u+.24, v+.24, .16, WHITE, bottom=False)
    for x, y, u, v in ((-10.5, 13.6, 4.4, 2.6), (-2.2, 14.4, 3, 2.4),
                       (-12, -9.4, 3.6, 2.6), (12.2, -11.4, 4, 2.6), (20.6, -.2, 3, 2.4)):
        m.box(x, y, ROOF, u, v, 1.55, metal("a6adae"), bottom=False)
        if m.detail:
            for k in (-.25, .25):
                m.column(x+k*u, y, ROOF+1.55, .62, .16, "59646a", 10)
