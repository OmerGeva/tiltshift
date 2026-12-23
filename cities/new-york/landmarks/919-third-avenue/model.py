"""919 Third Avenue, with the separate corner building left in place."""
from art import glass, metal, window

PLACE = dict(name="919 Third Avenue", at=[-73.967589, 40.7589628],
             group="building", angle=-29, view=[-7, 2, 95, 17.35, 53, 165],
             detail=175, replace=[[8.8, 0, 18, 17]])

steel = metal("343840")
edge = metal("545764")
vent = metal("181e29")
pane = glass("476077")
sky = glass("557188")


def facade(m, wall, side):
    count = 22 if side % 2 == 0 else 11
    span = wall.length
    bay = span / count
    z = 8
    for floor in range(42):
        if floor in (10, 28):
            wall.panel(span/2, z, span, 6.6, vent, .09)
            for i in range(count):
                wall.panel((i+.5)*bay, z, .37, 6.6, edge, .18)
            if m.detail:
                for i in range(11):
                    wall.panel(span/2, z+.3+i*.56, span, .105, steel, .13)
            z += 6.6
        if not m.detail:
            wall.panel(span/2, z+.72, span-.4, 2.42, pane, .07)
        for i in range(count):
            seed = (floor*71 + i*43 + side*107 + floor*i*13) % 257
            lit = (seed*seed + 11*i + floor) % 23 < 4
            if m.detail or lit:
                tint = sky if seed % 4 == 0 else pane
                if lit:
                    tint = window("687987" if seed % 3 else "897f73")
                wall.panel((i+.5)*bay, z+.72, bay-.39, 2.42, tint, .14)
        if m.detail:
            wall.panel(span/2, z+.53, span, .105, edge, .12)
        z += 3.77
    for i in range(count+1):
        s = max(.12, min(span-.12, i*bay))
        wall.panel(s, 8, .24, 171.8, steel, .24)
        if m.detail:
            wall.panel(s-.085, 8, .07, 171.8, edge, .29)


def build(m):
    tower = [(-42.2, -14.5), (26.3, -14.5), (26.3, 20.2), (-42.2, 20.2)]
    # Recessed lobby and free-standing perimeter piers
    m.box(-7.95, 2.85, 0, 65, 31, 8, glass("354557"), top=False)
    for side, w in enumerate(m.walls(tower)):
        n = 10 if side % 2 == 0 else 5
        for i in range(n):
            w.box(.55+(w.length-1.1)*i/n, 0, .98, 1, 8, steel, -.55)
        if side == 2:
            continue
        for i in range(n*2):
            s = (i+.5)*w.length/(n*2)
            if i % 3 == 1:
                w.panel(s, .45, 2.6, 4.3, window("907f6a"), -1.6)
            if m.detail:
                w.box(s, .1, .14, .22, 7.9, edge, -1.57)
        if side == 3:
            w.box(w.length/2, 5, 18, 5, .58, steel, .7)
            w.panel(w.length/2, 5.05, 17.8, .14, metal("beb9af"), 3.25)
    m.prism(tower, 8, 180.2, steel, cap="777b80")
    for side, w in enumerate(m.walls(tower)):
        facade(m, w, side)

    wing = [(26.65,-27.4), (59.1,-27.4), (59.1,2.6),
            (35.8,2.6), (35.8,33.2), (26.65,33.2)]
    m.prism(wing, 0, 25.2, metal("554d49"), cap="85817b")
    for w in m.walls(wing):
        for j in range(5):
            w.panel(w.length/2, 4.9+4.05*j, w.length-.8, 2.25, pane, .08)
        if m.detail:
            n = round(w.length/3)
            for i in range(1, n):
                w.panel(i*w.length/n, 4.6, .42, 20, steel, .18)

    # Open mechanical enclosure with an offset solid lift house
    m.box(-6, 4.8, 180.2, 14.4, 18.9, 10.6, edge, top="989b9a")
    screen = [(-18.8,-10.2), (20.4,-10.2), (20.4,14.5), (-18.8,14.5)]
    for w in m.walls(screen):
        w.box(w.length/2, 180.2, w.length, .38, 10.7, steel, top="959699")
        if m.detail:
            for i in range(16):
                w.panel(w.length/2, 180.55+i*.64, w.length, .25, vent, .25)
            w.row(round(w.length/3), 180.2, 10.7, .17, edge, out=.32)
    if m.detail:
        for x in (5, 14):
            for y in (-4, 6):
                m.column(x, y, 180.2, 3.65, 3.4, edge, 16)
                m.column(x, y, 183.6, 3.05, .32, vent, 16)
