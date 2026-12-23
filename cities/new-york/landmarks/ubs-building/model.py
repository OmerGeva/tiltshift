"""Sixth Avenue office slab and stepped cross-street wing."""
from art import glass, metal, rectangle, warm, window

PLACE = dict(name="UBS Building", at=[-73.98020792, 40.76104105], angle=-29.07,
             group="tower", detail=90, view=[-10, 0, 92, 17.6, 39, -106],
             anchor=[0, 0, 165.4], replace=[[-36.3, -.4, 8, 8]])

STEEL = metal("a9b6bc")
FRAME = metal("71838f")
BLACK = metal("222b38")
ROOF = "929aa0"


def stack(m, plan, base, top, floors, seed, vents=(), omit=()):
    """Continuous dark sashes behind groups of occupied offices."""
    m.prism(plan, base, top, metal("343e4c"), cap=ROOF)
    step = (top-base)/floors
    for side, wall in enumerate(m.walls(plan)):
        if side in omit:
            continue
        length = wall.length
        count = round(length/3.05)
        pitch = length/count
        for level in range(floors):
            z = base + step*level
            if level in vents:
                wall.panel(length/2, z, length, step, BLACK, .08)
                if m.detail:
                    for j in range(6):
                        wall.panel(length/2, z+j*step/6, length, .09, FRAME, .15)
                continue
            pane = glass(("536e82", "607b90", "526779")[(level+side+seed)%3])
            wall.panel(length/2, z+.21, length, step*.64, pane, .08)
            if m.detail:
                wall.panel(length/2, z, length, .13, STEEL, .14)
            for bay in range(count):
                key = (level*293 + bay*73 + seed*29 + side*107)
                h = (key*key*31 + 19*key) % 997
                if h < 185:
                    light = warm("77858c") if h < 65 else window("81959f")
                    wall.panel((bay+.5)*pitch, z+.25, pitch-.25, step*.61, light, .17)
        for i in range(2*count+1):
            if i % 2 and not m.detail:
                continue
            s = .12 + (length-.24)*i/(2*count)
            if m.detail and i % 4 == 0:
                wall.box(s, base, .24, .27, top-base, STEEL, .21)
            else:
                wall.panel(s, base, .14 if i%2 else .21, top-base, FRAME if i%2 else STEEL, .23)
        wall.panel(length/2, top-.32, length, .32, STEEL, .36)


def build(m):
    # Deep reveal around the avenue lobby, with outer piers on the slab line.
    lobby = rectangle(0, 0, 46, 39)
    m.prism(lobby, -1, 7.6, glass("395563"), cap=False)
    for side, w in enumerate(m.walls(lobby)):
        n = 7 if side%2 == 0 else 6
        for i in range(n+1):
            w.box(w.length*i/n, -1, .76, .84, 8.6, STEEL, 2)
            if i < n:
                s = w.length*(i+.5)/n
                w.panel(s, .35, w.length/n-.6, 4.7, warm("947f65"), .09)
                if m.detail:
                    for offset in (-1.55, 0, 1.55):
                        w.box(s+offset, 0, .15, .16, 7.55, FRAME, .19)
    m.box(24.5, 0, 4.55, 6.8, 15, .45, FRAME)
    m.box(0, 0, 7.55, 50.7, 44, .45, STEEL, top=False)
    stack(m, rectangle(0, 0, 50.7, 44), 8, 160.9, 39, 2, (13, 37, 38))

    # The cross-street bars share a taller recessed spine.
    stack(m, rectangle(-61.95, -.64, 59.4, 54.25), 0, 44.4, 11, 5, omit=(3,))
    stack(m, rectangle(-58.5, -.45, 66.3, 36), 44.4, 63.9, 5, 7, (4,), (1, 3))
    m.box(-28.8, -.45, 0, 6.9, 36, 44.4, glass("435968"), top=False)
    for y, z in ((-23.1, 44.4), (22, 44.7)):
        m.box(-61.95, y, z-.2, 59.45, 9.4, .35, FRAME, top=ROOF)

    # Mechanical rooms and recessed cooling court.
    m.prism([(-4, -.8), (-.9, -.8), (-.9, -7.2), (6.5, -7.2),
             (6.5, 6.6), (-4, 6.6)], 160.9, 165.4, FRAME, cap="bac1c2")
    m.box(-16, 3, 160.9, 3, 6.8, 3.3, FRAME, top=ROOF)
    m.box(0, -13.1, 160.9, 42, 11.4, .19, BLACK)
    if m.detail:
        for x in (-15, -5, 5, 15):
            m.box(x, -13, 161.09, 8.7, 8.7, .68, FRAME, top="a7b1b4")
            m.column(x, -13, 161.77, 3.42, .31, STEEL, 16, cap=BLACK)
            m.column(x, -13, 162.08, .89, .18, FRAME, 8)
        for y in (-20.7, 20.7):
            m.box(0, y, 160.9, 48, .32, .63, STEEL)
        for x in (-24, 24):
            m.box(x, 0, 160.9, .32, 41.4, .63, STEEL)
