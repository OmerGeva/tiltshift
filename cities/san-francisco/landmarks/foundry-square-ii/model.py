"""Foundry Square II, 405 Howard Street. Metres, +X toward Fremont, +Y toward Howard."""
from art import ashlar, brick, clear_glass, glass, lit, metal, warm, window

PLACE = dict(name="Foundry Square II", at=[-122.3951137, 37.7885583], angle=45.135,
             group="building", order=70, view=[-6, 4, 20, 17.75, 58, 100], detail=54,
             replace=[[[-45, -40], [38, -40], [38, 42], [-22, 42], [-22, 21], [-45, 21]]])

BASE, PODIUM, FLOOR = 9.5, 30.7, 4.24
SLATE, STONE = ashlar("868782"), ashlar("cfccc2")
WHITE, ROOF = metal("d5d8d4"), metal("c9c8c1")
DARK, PANE, TEAL = glass("33454d"), glass("49626f"), glass("34645f")
SKIN = clear_glass("a5dccd")
FRAME = metal("9fb9b0")
ROOMS = (window("9a9b8e"), warm("988c78"), window("8d9896"))

# Roof heights are survey elevations less 6.7 m of ground.
LOW = [(-32, 41.6), (-29, 41.3), (-22, 39.6), (-14, 39.6), (-12, 40), (-4.6, 43.4),
       (0, 44.1), (6.5, 44.8), (13, 43.9), (24, 44), (33, 46)]
WEST = [(-39.5, 41.1)] + LOW + [(42.9, 46.7)]
EAST = [(-39.5, 39.5)] + LOW + [(42.9, 43.5)]
CRESTS = [[(-31, 41.95), (-22, 44.3), (-14, 44.4), (-4.7, 43.75)],
          [(6.6, 45.4), (14, 48.5), (24.5, 48.5), (32.4, 46.4)]]
WELL = (-6.5, 7, -4.6, 6.5)


def at(profile, y):
    for (a, p), (b, q) in zip(profile, profile[1:]):
        if y <= b:
            return p+(q-p)*max(0, y-a)/(b-a)
    return profile[-1][1]


def room(*key):
    """The same scattered occupied rooms at each scale."""
    n = 17
    for k in key:
        n = (n*31+k*k*7+k*13+5) % 9973
    return ROOMS[n % 3] if n % 100 < 21 else None


def sheet(m, x0, x1, profile, sides="", thick=.5):
    for (a, p), (b, q) in zip(profile, profile[1:]):
        m.quad((x0, a, p), (x1, a, p), (x1, b, q), (x0, b, q), ROOF)
        m.quad((x0, b, q-thick), (x1, b, q-thick), (x1, a, p-thick), (x0, a, p-thick), WHITE)
        if "w" in sides:
            m.quad((x0, b, q-thick), (x0, a, p-thick), (x0, a, p), (x0, b, q), WHITE)
        if "e" in sides:
            m.quad((x1, a, p-thick), (x1, b, q-thick), (x1, b, q), (x1, a, p), WHITE)
    (a, p), (b, q) = profile[0], profile[-1]
    if "s" in sides:
        m.quad((x0, a, p-thick), (x1, a, p-thick), (x1, a, p), (x0, a, p), WHITE)
    if "n" in sides:
        m.quad((x1, b, q-thick), (x0, b, q-thick), (x0, b, q), (x1, b, q), WHITE)


def part(profile, lo, hi):
    return [(lo, at(profile, lo))]+[p for p in profile if lo < p[0] < hi]+[(hi, at(profile, hi))]


def slate(m, w, bays, seed, floors=range(5)):
    """Punched windows, broken by tall glazed bays. Widths fit the frontage."""
    fixed = sum(n for k, n in bays if k != "w")
    pitch = (w.length-fixed)/max(1, sum(n for k, n in bays if k == "w"))
    s = 0
    for g, (kind, n) in enumerate(bays):
        if kind == "w":
            for i in range(n):
                c = s+(i+.5)*pitch
                for f in floors:
                    z = BASE+.75+f*FLOOR
                    if m.detail:
                        w.panel(c, z-.18, pitch*.7+.3, 3.26, metal("30383b"), .05)
                    w.panel(c, z, pitch*.7, 2.9, room(seed, g, i, f) or PANE, .1)
                    if m.detail:
                        w.panel(c, z+2.2, pitch*.7, .09, WHITE, .14)
                        w.panel(c, z, .09, 2.2, WHITE, .14)
            s += n*pitch
            continue
        if kind == "g":
            c, lo = s+n/2, floors[0]
            top = PODIUM-.65
            w.panel(c, BASE+.35+lo*FLOOR, n-.3, top-BASE-.35-lo*FLOOR, DARK, .07)
            cells = max(1, round(n/3))
            for f in floors:
                z = BASE+f*FLOOR
                for i in range(cells):
                    tint = room(seed, g, i, f, 3)
                    if tint:
                        w.panel(s+.15+(n-.3)*(i+.5)/cells, z+.8, (n-.3)/cells-.25, 2.5, tint, .1)
                if m.detail:
                    for dz, h in (.32, .3), (1.5, .08), (3.2, .08):
                        w.panel(c, z+dz, n-.3, h, WHITE, .15)
            if m.detail:
                count = max(2, round(n/1.45))
                for i in range(count+1):
                    w.panel(s+.15+(n-.3)*i/count, BASE+.35+lo*FLOOR, .08,
                            top-BASE-.35-lo*FLOOR, WHITE, .14)
        s += n


def skin(m, a, b, low, seed):
    """Point-fixed outer glass standing clear of the inner curtain wall."""
    outer = m.wall(a, b)
    n, top = outer.length, 32.8
    cells = round(n/2.15)
    for f in range(5):
        z = BASE+f*FLOOR
        outer.panel(n/2, z-.05, n, .5, metal("84a69c"), -1.1)
        for i in range(0, cells, 2):
            tint = room(seed, i, f, 7)
            if tint:
                outer.panel((i+1)*n/cells, z+.9, n/cells*1.75, 2.3, tint, -1.1)
    outer.panel(n/2, low, n, top-low, SKIN, 0)
    m.quad(outer.pt(n, PODIUM, -.04), outer.pt(0, PODIUM, -.04),
           outer.pt(0, top, -.04), outer.pt(n, top, -.04), SKIN)
    outer.panel(n/2, top-.1, n, .14, WHITE, .06)
    step = 1 if m.detail else 5
    for i in range(0, cells+1, step):
        outer.panel(min(n-.05, max(.05, i*n/cells)), low, .11 if m.detail else .2, top-low, FRAME, .05)
    if m.detail:
        z = low
        while z < top-.3:
            outer.panel(n/2, z, n, .1, FRAME, .07)
            z += FLOOR/2
        for i in range(0, cells+1, 2):     # outriggers over the parapet
            s = i*n/cells
            m.beam(outer.pt(s, top-.35, .45), outer.pt(s, PODIUM+.6, -1.7), .07, WHITE, 3)


def base(m, w, bays, seed):
    """Two-storey colonnade in front of the lobby glass, solid under tall bays."""
    fixed = sum(n for k, n in bays if k != "w")
    pitch = (w.length-fixed)/max(1, sum(n for k, n in bays if k == "w"))
    s = 0
    for g, (kind, n) in enumerate(bays):
        if kind == "w":
            for i in range(0, n+1, 1 if m.detail else 2):
                w.box(s+i*pitch, -3, .95, 1.1, BASE+3, STONE, -.7, top=False)
            for i in range(n):
                tint = room(seed, g, i, 11)
                if tint or i % 2:
                    w.panel(s+(i+.5)*pitch, .6, pitch*.62, 3.3, tint or lit("e9bd83"), -2.12)
            s += n*pitch
            continue
        if kind == "g" and n > 5:
            w.box(s+n/2, -3, n+1.2, 2.3, BASE+3, SLATE, -1.2, top=False)
            w.panel(s+n/2, .2, n-.5, BASE-.6, DARK, .05)
            if m.detail:
                for z in (3.1, 4.7, 6.3, 7.9):
                    w.panel(s+n/2, z, n-.5, .12, WHITE, .09)
                for i in range(5):
                    w.panel(s+.25+(n-.5)*i/4, .2, .1, BASE-.6, WHITE, .1)
        s += n


def upper(m, a, b, height, seed):
    """Three recessed office floors in a fine white grid, cut by the roof wave."""
    w = m.wall(a, b)
    n = w.length
    cuts = sorted({0, n} | {abs(y-a[1]) for y, _ in LOW if min(a[1], b[1]) < y < max(a[1], b[1])}
                  | ({abs(2.5-a[0])} if a[1] == b[1] else set()))
    for s, t in zip(cuts, cuts[1:]):
        p, q = height(w.xy(s+.001)), height(w.xy(t-.001))
        m.quad(w.pt(s, PODIUM), w.pt(t, PODIUM), w.pt(t, q), w.pt(s, p), PANE)
    cells = round(n/4.4)
    for f in range(3):
        z = PODIUM+f*4.1
        for i in range(cells):
            s = (i+.5)*n/cells
            top = min(height(w.xy(s-n/cells/2+.01)), height(w.xy(s+n/cells/2-.01)))
            tint = room(seed, i, f, 5)
            if tint and z+3.5 < top:
                w.panel(s, z+.9, n/cells-.5, 2.5, tint, .05)
    rails = [(PODIUM+3.9, .36), (PODIUM+8, .36)]
    if m.detail:
        rails += [(PODIUM+f*4.1+dz, .1) for f in range(4) for dz in (1.1, 2.1, 3.1)]
    for z, thick in rails:                 # stop each rail where the roof dips
        start = None
        for i in range(int(n*2)+2):
            s = min(n, i/2)
            clear = i <= n*2 and height(w.xy(s)) > z+thick
            if clear and start is None:
                start = s
            elif not clear and start is not None:
                if s-start > 1:
                    w.panel((start+s-.5)/2, z, s-.5-start, thick, WHITE, .1)
                start = None
    step = 1 if m.detail else 6
    for i in range(0, cells*3+1, step):
        s = min(n-.06, max(.06, i*n/cells/3))
        w.panel(s, PODIUM, .26 if i % 3 == 0 else .09, height(w.xy(s))-PODIUM, WHITE, .12)


def neighbours(m):
    """Older brick building and slate annex inside the same survey outline."""
    red, trim = brick("995b46"), "c9beb0"
    x0, x1, y0, y1, top = -46.7, -24.3, -17.7, -5.6, 13.4
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.prism(ring, -3, top, red, cap="aaa79d")
    m.box((x0+x1)/2, y0-.02, top-.3, x1-x0+.3, .5, .5, trim)
    m.box(x0, (y0+y1)/2, top-.3, .5, y1-y0+.3, .5, trim)
    for w, count, seed in ((m.wall((x0, y1), (x0, y0)), 5, 41), (m.wall((x0, y0), (x1, y0)), 8, 42)):
        for f, z in enumerate((6, 9.7)):
            for i in range(count):
                s = (i+.5)*w.length/count
                tint = room(seed, i, f) or DARK
                if m.detail:
                    w.arch(s, z, 1.15, 2.3, tint, .05, 5)
                    w.panel(s, z-.15, 1.4, .16, trim, .08)
                else:
                    w.panel(s, z, 1.1, 2.2, tint, .05)
        w.panel(w.length/2, 5.1, w.length, .28, "4d504e", .1)
        for i in range(3 if count == 5 else 4):
            k = 3 if count == 5 else 4
            w.panel((i+.5)*w.length/k, 1.7, w.length/k*.74, 3.1, lit("e2b179") if i == 1 else DARK, .06)

    x0, x1, y0, y1, top = -46.6, -24.2, -41, -25.6, 22.3
    m.prism([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], -3, top, SLATE, cap="b8b6ad")
    west = m.wall((x0, y1), (x0, y0))
    for f in range(3):
        for i in range(3):
            west.panel((i+.5)*west.length/3, 10.2+f*FLOOR, 3.3, 2.7, room(44, i, f) or PANE, .06)
    west.panel(west.length/2, 1.8, west.length*.8, 4.6, DARK, .06)
    m.box(-32.3, -32.5, top, 9.4, 4.2, 3, metal("a6aaa7"))


def build(m):
    podium = [(-24.2, -40.4), (38.6, -40.4), (38.6, 42.9), (-23.2, 42.9),
              (-23.2, 20.4), (-46.4, 20.4), (-46.4, -5.5), (-24.2, -5.5)]
    lobby = [(-24.2, -40.4), (36.4, -40.4), (36.4, 40.7), (-21.2, 40.7),
             (-21.2, 20.4), (-46.2, 20.4), (-46.2, -5.5), (-24.2, -5.5)]
    a, b, c, d = WELL
    well = [(a, c), (b, c), (b, d), (a, d)]
    m.sides(lobby, -3, lobby, BASE, DARK)
    walls = [SLATE, SLATE, SLATE, TEAL, TEAL, SLATE, SLATE, PANE]
    for i, tint in enumerate(walls):
        p, q = podium[i], podium[(i+1) % 8]
        m.quad((*p, BASE), (*q, BASE), (*q, PODIUM), (*p, PODIUM), tint)
    m.cap(podium[::-1], BASE, "c4c3ba")
    m.cap(podium, PODIUM, "bab8af", [well])


    howard = [("s", 2), ("g", 5.6), ("w", 4), ("g", 6.4), ("w", 4), ("s", .8), ("g", 3.4)]
    fremont = [("s", 2), ("g", 5.6), ("w", 4), ("g", 6.4), ("w", 4), ("g", 6.4), ("w", 3), ("g", 5.6), ("s", 2)]
    w = m.wall((38.6, 42.9), (-23.2, 42.9))
    slate(m, w, howard, 1); base(m, w, howard, 2)
    w = m.wall((38.6, -40.4), (38.6, 42.9))
    slate(m, w, fremont, 3); base(m, w, fremont, 4)
    w = m.wall((-46.4, 20.4), (-46.4, -5.5))
    first = [("g", 3.2), ("w", 4), ("s", 1)]
    slate(m, w, first, 5)
    for i in range(5):
        w.box(3.4+i*5.1, -3, 1.2, .5, BASE+3, SLATE, .02, top=False)
    slate(m, m.wall((-46.4, -5.5), (-24.2, -5.5)), [("s", 1.8), ("g", 7.2), ("s", 13.2)], 6, range(1, 5))
    rear = m.wall((-24.2, -40.4), (38.6, -40.4))
    slate(m, rear, [("s", 2), ("w", 5), ("g", 6.4), ("w", 5), ("s", 2)], 7)
    rear.panel(rear.length/2, BASE-.5, rear.length, .5, STONE, .05)
    for i in range(0, 13, 1 if m.detail else 3):
        rear.panel(.6+i*(rear.length-1.2)/12, -3, 1.2, BASE+3, SLATE, .04)
    court = m.wall((-24.2, -5.5), (-24.2, -40.4))
    for f in range(5):
        court.panel(court.length/2, BASE+f*FLOOR+3.75, court.length, .3, WHITE, .05)
        for i in range(8):
            tint = room(8, i, f)
            if tint:
                court.panel((i+.5)*court.length/8, BASE+f*FLOOR+.9, 3.5, 2.4, tint, .05)

    skin(m, (-24.4, 42.9), (-24.4, 21.6), BASE-.3, 9)
    skin(m, (-24.4, 21.6), (-46.4, 21.6), 2.2, 10)
    for p, q, z in (((-23.2, 42.9), (-24.4, 42.9), BASE-.3), ((-46.4, 21.6), (-46.4, 20.4), 2.2)):
        m.quad((*p, z), (*q, z), (*q, 32.8), (*p, 32.8), SKIN)
    for y in (42.3, 37.1, 31.9, 26.7):
        m.column(-23.8, y, -3, .38, BASE+3, STONE, 10 if m.detail else 5, cap=False)
    for x in (-45.6, -40.2, -34.8, -29.4):
        m.column(x, 21, -3, .38, BASE+3, STONE, 10 if m.detail else 5, cap=False)

    # Parapet coping along the slate walls.
    for x, y, u, v in ((7.6, 42.75, 62, .3), (38.45, 1.2, .3, 83.4), (7.2, -40.25, 62.8, .3),
                       (-46.25, 7.4, .3, 25.8), (-35.3, -5.35, 22.2, .3)):
        if m.detail:
            m.box(x, y, PODIUM, u, v, .8, metal("8f918c"), bottom=False)

    high = lambda p: at(WEST if p[0] < 2.5 else EAST, p[1])-.42
    x0, x1, y0, y1 = -19.6, 29.6, -37.7, 40.9
    upper(m, (x0, y0), (x1, y0), high, 11)
    upper(m, (x1, y0), (x1, y1), high, 12)
    upper(m, (x1, y1), (x0, y1), high, 13)
    upper(m, (x0, y1), (x0, y0), high, 14)

    e0, e1 = -21.6, 31.6
    sheet(m, e0, 2.5, part(WEST, 33, 42.9), "wne")
    sheet(m, 2.5, e1, part(EAST, 33, 42.9), "en")
    sheet(m, e0, e1, part(LOW, d, 33), "wes")
    sheet(m, e0, a, part(LOW, c, d), "we")
    sheet(m, b, e1, part(LOW, c, d), "we")
    sheet(m, e0, e1, part(LOW, -32, c), "wen")
    sheet(m, e0, 11, part(WEST, -39.5, -32), "wse")
    sheet(m, 11, e1, part(EAST, -39.5, -32), "es")
    m.quad((2.5, 33, 45.5), (2.5, 40.9, 43.5), (2.5, 40.9, 46.1), (2.5, 33, 45.5), PANE)
    for crest in CRESTS:
        sheet(m, -12.6, 23.1, crest, "wens")
        for (p, h), (q, k) in zip(part(crest, crest[0][0], crest[-1][0]), crest[1:]):
            for x, s, t, i, j in ((-12, q, p, k, h), (22.5, p, q, h, k)):
                m.quad((x, s, at(LOW, s)-.5), (x, t, at(LOW, t)-.5), (x, t, j-.4), (x, s, i-.4), PANE)

    # Light well and its glazed floor.
    for p, q in zip(well, well[-1:]+well[:-1]):
        s, t = at(LOW, p[1]), at(LOW, q[1])
        m.quad((*p, 10.4), (*q, 10.4), (*q, t), (*p, s), PANE)
        w = m.wall(p, q)
        for f in range(8 if m.detail else 0):
            w.panel(w.length/2, 13+f*4.1, w.length, .4, WHITE, .06)
    m.cap(well, 10.4, glass("7fa3a5"))
    if m.detail:
        for i in range(1, 5):
            m.box(a+(b-a)*i/5, (c+d)/2, 10.42, .14, d-c, .12, WHITE, bottom=False)

    m.box(-28.5, 14.5, PODIUM, 12, 2.8, .7, metal("a9aca8"), bottom=False)
    m.box(-31.7, -1, PODIUM, 5.6, 4, 2.4, metal("a9aca8"), bottom=False)
    for y in (5.2, -4):
        m.box(33.4, y, PODIUM, 2.2, 2.4, 3, metal("a9aca8"), bottom=False)
    m.box(17, 19, 48.45, 7, 8, .35, metal("aeb0ab"), bottom=False)
    # Glass entrance canopy on Howard.
    if m.detail:
        m.box(-11.5, 44.6, 5.2, 8, 3.2, .12, SKIN)
        for x in (-15, -11.5, -8):
            m.beam((x, 42, 5.1), (x, 46.1, 5.1), .08, WHITE, 4)
    # Plaza trees, placed and sized from canopy returns.
    for x, y, h in ((-44.5, 40.5, 12.5), (-37, 38.5, 11.5), (-39.5, 34.8, 13.5),
                    (-43.8, 34.8, 8.5), (-28.6, 33.5, 5)):
        m.tree(x, y, -.3, h, "Platanus x hispanica")
    neighbours(m)
