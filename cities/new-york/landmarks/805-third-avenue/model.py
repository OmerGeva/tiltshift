"""805 Third Avenue, a silver glass slab on steel columns with low atriums behind."""
from art import glass, metal, silvered, window

PLACE = dict(name="805 Third Avenue", at=[-73.9705815, 40.7554153],
             angle=-29.1, group="building", view=[-4, 0, 54, 17.75, 54, 158],
             detail=75, replace=[[2.6, 2.1, 8, 8], [20.7, -25.4, 3, 3]])

W, S, E, N = -19.7, -22.8, 19.7, 22.8
STEP = -4.9                       # The avenue side stops two storeys lower
SOFFIT, LOW, HIGH = 14.6, 106.1, 114.4
FLOORS = 25
PITCH = (LOW-SOFFIT) / FLOORS

SKIN = silvered("849aa4")
STEEL = metal("b9b0a5")
JOINT = metal("36424a")
RIM = metal("d5d4cd")
DARK = metal("23282b")
BASE = glass("333d40")
ATRIUM = glass("6f8d8c")
LIT = (window("8d9d9f"), window("949e98"), window("8397a0"))
GRAVEL, PALE = "a0988c", "c9c7bf"


def rect(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def deck(m, ring, z, top, paint, rim=RIM, holes=()):
    """Roof surface below a thin parapet."""
    inside = [(x + (.4 if x < sum(p[0] for p in ring)/len(ring) else -.4),
               y + (.4 if y < 0 else -.4)) for x, y in ring]
    m.cap(ring, top, rim, holes=[inside[::-1]])
    m.sides(inside[::-1], z, inside[::-1], top, rim)
    m.cap(inside, z, paint, holes=holes)


def facade(m, wall, side, panes, start, base, floors, pitch):
    """Paired rows of square panes. `start` keeps rooms aligned past the step."""
    step = wall.length / panes
    top = base + floors*pitch
    for floor in range(floors):
        z = base + floor*pitch
        wall.panel(wall.length/2, z-.07, wall.length, .17 if m.detail else .3, JOINT, .06)
        if m.detail:
            wall.panel(wall.length/2, z+pitch/2, wall.length, .075, JOINT, .06)
        for i in range(panes):
            level = floor + start
            room = i // 2
            seed = (level*73 + room*151 + side*37 + level*room*29) % 251
            if (seed*seed + 7*room + 3*level) % 29 < 4 and (seed + i) % 5:
                wall.panel((i+.5)*step, z+pitch/2+.12, step-.2, pitch/2-.28,
                           LIT[seed % 3], .09)
    for i in range(1, panes):
        if m.detail or i % 5 == 0:
            wall.panel(i*step, base, .13 if i % 5 == 0 else .07, top-base, JOINT, .07)


def corner(m, x, y, top):
    """Round supports continue up the shaft as a bundle of slim tubes."""
    if not m.detail:
        m.column(x, y, 0, .62, top, STEEL, 8)
        return
    m.column(x, y, 0, .68, SOFFIT, STEEL, 16)
    sx, sy = (1 if x > 0 else -1), (1 if y > 0 else -1)
    for dx, dy in ((0, 0), (-.62*sx, .12*sy), (.12*sx, -.62*sy)):
        m.column(x+dx, y+dy, SOFFIT, .34, top-SOFFIT, STEEL, 10)


def shaft(m):
    west, east = rect(W, S, STEP, N), rect(STEP, S, E, N)
    whole = rect(W, S, E, N)
    m.sides(whole, SOFFIT, whole, LOW, SKIN)
    m.cap(whole[::-1], SOFFIT, "8b8780")
    m.sides(east, LOW, east, HIGH, SKIN)
    for side, (wall, panes) in enumerate(zip(m.walls(whole), (26, 30, 26, 30))):
        facade(m, wall, side, panes, 0, SOFFIT, FLOORS, PITCH)
        wall.panel(wall.length/2, SOFFIT-.05, wall.length, .5, STEEL, .1)
    for side, (wall, panes) in enumerate(zip(m.walls(east), (16, 30, 16, 30))):
        facade(m, wall, side, panes, FLOORS, LOW, 2, (HIGH-LOW)/2)
        wall.panel(wall.length/2, HIGH-.32, wall.length, .32, RIM, .1)
    for i in (0, 2, 3):
        a, b = west[i], west[(i+1) % 4]
        wall = m.wall(a, b)
        wall.panel(wall.length/2, LOW-.32, wall.length, .32, RIM, .11)
    deck(m, west, 105.3, LOW, PALE)
    corner(m, W, S, LOW)
    corner(m, W, N, LOW)
    corner(m, E, S, HIGH)
    corner(m, E, N, HIGH)


def roof(m):
    well = rect(8.4, -12, 16.1, 12.4)
    deck(m, rect(STEP, S, E, N), 113.2, HIGH, GRAVEL, holes=[well[::-1]])
    m.sides(well[::-1], 110.4, well[::-1], 113.2, DARK)
    m.cap(well, 110.4, "3b3f40")
    lower = [(-16.7, -18.5), (-8.8, -18.5), (-8.8, -15.7), (STEP, -15.7),
             (STEP, 15.8), (-8.8, 15.8), (-8.8, 18.7), (-16.7, 18.7)]
    m.prism(lower, 105.3, 110.8, metal("a5a59f"), cap=PALE)
    for wall in m.walls(lower):
        wall.box(wall.length/2, 110.8, wall.length, .35, .3, RIM, -.18)
    house = rect(STEP, -13, 5.5, 13)
    m.sides(house, 113.2, house, 117.7, metal("a29d94"))
    deck(m, house, 117.1, 117.7, GRAVEL)
    # Two banks of six cooling cells stand in the sunken yard.
    for y in (-6.05, 6.05):
        m.box(10.95, y, 110.4, 3.7, 10.9, 5.8, metal("c3c2b8"), bottom=False)
        if m.detail:
            for i in range(6):
                v = y + (i-2.5)*1.8
                m.column(10.05, v, 116.2, .8, .3, metal("a9aca9"), 12, cap="34393b")
                m.box(11.95, v, 116.2, 1.4, .1, .1, "8b8a82", bottom=False)
    # Window-washing rig along the southern parapet.
    m.box(9, -19.5, 113.2, 7, 1.3, 1.5, RIM, bottom=False)
    if m.detail:
        for x in (6, 12):
            m.beam((x, -19.5, 114.6), (x-.5, -16, 115.8), .12, DARK)
        for v, length in ((0, 27), (-18.4, 5), (18.4, 5)):
            m.box(18, v, 113.2, 1.5, length, .06, DARK, bottom=False)
        m.box(17, 0, 113.2, .25, 27, .5, RIM, bottom=False)
        for x, v, w in ((-9.6, -5.3, 2.2), (-9.6, -1.9, 2.2),
                        (-9.6, 2.4, 2.2), (-6.9, -10.2, 1.6)):
            m.box(x, v, 110.8, w, 1.4, 1, metal("aaa99f"), bottom=False)
        m.column(0, -1, 117.1, .55, .5, "bbb4a7", 10)


def shopfront(m, y0, y1, panes):
    """Splayed glass under a sloping glass lid."""
    out, back, sill, crest = -19.0, -14.7, 9.2, 11.2
    m.quad((out, y1, 0), (out, y0, 0), (out+.7, y0, sill), (out+.7, y1, sill), BASE)
    m.quad((out+.7, y1, sill), (out+.7, y0, sill), (back, y0, crest), (back, y1, crest), ATRIUM)
    for y, flip in ((y0, False), (y1, True)):
        ring = [(out, y, 0), (back, y, 0), (back, y, crest), (out+.7, y, sill)]
        m.quad(*(ring[::-1] if flip else ring), BASE)
    for i in range(panes):
        s = y0 + (y1-y0)*(i+.5)/panes
        w = (y1-y0)/panes*.42
        if i % 3 != 1:
            for z0, z1 in ((.5, 3.7), (5.2, 8.3)):
                if z0 > 1 and i % 2:
                    continue
                a, b = out+.7*z0/sill-.05, out+.7*z1/sill-.05
                m.quad((a, s+w, z0), (a, s-w, z0), (b, s-w, z1), (b, s+w, z1), window("776d5a"))
    if m.detail:
        for i in range(panes+1):
            y = y0 + (y1-y0)*i/panes
            m.beam((out-.06, y, 0), (out+.64, y, sill), .06, STEEL, 4)
            m.beam((out+.64, y, sill), (back, y, crest), .05, STEEL, 4)
        for z in (4.4, sill):
            x = out-.08+.7*z/sill
            m.box(x, (y0+y1)/2, z, .14, y1-y0, .25, STEEL)


def street(m):
    core = rect(-14.7, -19.2, 19.7, 19.4)
    m.sides(core, 0, core, SOFFIT, DARK)
    south = rect(-14.7, S, 19.7, -19.2)
    m.prism(south, 0, 11.4, metal("4a4c4b"), cap="77736b")
    bay = (N-S) / 6
    for i in range(1, 6):
        m.column(W+.65, S+i*bay, 0, .62, SOFFIT, STEEL, 16 if m.detail else 8, cap=False)
    for i in range(1, 5):
        m.column(W+(E-W)*i/5, N-.65, 0, .62, SOFFIT, STEEL, 16 if m.detail else 8, cap=False)
    shopfront(m, S+.4, S+bay-.7, 4)
    shopfront(m, N-2*bay+.7, N-.9, 9)
    shopfront(m, S+2*bay+.8, S+3*bay-.8, 3)
    # The atrium door has a plain white lattice canopy, without lettering.
    front = m.wall((-14.7, 19.4), (-14.7, -19.2))
    door = 19.4-(S+1.5*bay)
    front.panel(door, .1, 6.2, 3.8, window("9a8560"), .08)
    front.panel(door, 5.2, 6.2, 4.6, window("7d7461"), .08)
    front.panel(19.4-(S+3.5*bay), .1, 6.2, 9.8, BASE, .08)
    m.box(-17.6, S+1.5*bay, 4.5, 6.6, 6, 1.35, metal("e2e0d9"))
    if m.detail:
        for i in range(9):
            m.box(-20.93, S+1.5*bay+(i-4)*.66, 4.62, .06, .07, 1.1, "aaa9a4")
        m.light(-17.6, S+1.5*bay, 4.1, 6, "ffd8a0")
    # East 50th Street has the same recessed glass. Its rhythm is estimated.
    side = m.wall((19.7, 19.4), (-14.7, 19.4))
    n = 14
    for i in range(n):
        s = side.length*(i+.5)/n
        side.panel(s, .3, side.length/n-.25, 4, window("776d5a") if i % 4 == 1 else BASE, .08)
        side.panel(s, 5, side.length/n-.25, 4.4, window("6f6a5d") if i % 5 == 3 else BASE, .08)
    side.panel(side.length/2, 9.6, side.length, .35, STEEL, .12)


def grid(m, a, b, c, d, across, up, paint):
    """Glazing bars on a sloping quad, given bottom left then counterclockwise."""
    if not m.detail:
        return
    def mix(p, q, t):
        return tuple(u+(v-u)*t for u, v in zip(p, q))
    for i in range(across+1):
        t = i/across
        m.beam(mix(a, b, t), mix(d, c, t), .06, paint, 4)
    for i in range(up+1):
        t = i/up
        m.beam(mix(a, d, t), mix(b, c, t), .06, paint, 4)


def annexes(m):
    # Glass passage and sloping court behind the corner restaurant.
    m.prism([(E, S), (25.2, S), (19.9, -1.5), (E, -1.5)], 0, 11.7,
            metal("716e67"), cap="8c877d")
    x0, x1, y0, y1 = 14.5, 25.6, -30.9, S
    a, b, c, d = (x0, y0, 8.2), (x1, y0, 8.2), (x1, y1, 11.6), (x0, y1, 11.6)
    m.quad(a, b, c, d, ATRIUM)
    m.quad((x1, y0, 0), (x1, y1, 0), c, b, BASE)
    m.quad((x0, y1, 0), (x0, y0, 0), a, d, BASE)
    m.quad((x0, y0, 0), (x1, y0, 0), b, a, BASE)
    grid(m, a, b, c, d, 6, 5, RIM)
    m.prism([(x0, -36.3), (27.2, -36.3), (27.2, y0), (x0, y0)], 0, 5.7,
            metal("6b665e"), cap="958876")
    wall = m.wall((x0, -36.3), (27.2, -36.3))
    for i in range(4):
        wall.panel((i+.5)*wall.length/4, .2, 2.7, 3.7,
                   window("8c7a59") if i in (1, 2) else BASE, .08)
    # A glazed pyramid and stepped shop roof fill the 50th Street side.
    x0, x1 = E, 30.6
    m.prism(rect(x0, -.7, x1, .9), 0, 2.8, "817d74")
    ring = rect(x0, .9, x1, 10)
    m.sides(ring, 0, ring, 5.4, ATRIUM)
    top = ((x0+x1)/2, 5.45, 7.9)
    for i in range(4):
        p, q = ring[i], ring[(i+1) % 4]
        m.tri((*p, 5.4), (*q, 5.4), top, ATRIUM)
        if m.detail:
            m.beam((*p, 5.4), top, .09, RIM, 4)
            m.beam((*p, 5.4), (*q, 5.4), .09, RIM, 4)
            for t in (.25, .5, .75):
                e = tuple(u+(v-u)*t for u, v in zip(p, q))
                k = 1-abs(2*t-1)
                near = tuple(u+(v-u)*k for u, v in zip((*(p if t < .5 else q), 5.4), top))
                m.beam((*e, 5.4), near, .045, RIM, 4)
    m.prism(rect(x0, 10, x1, 18.8), 0, 12, metal("77756e"), cap="68665f")
    a, b, c, d = (x1, N, 8.6), (x0, N, 8.6), (x0, 18.8, 12), (x1, 18.8, 12)
    m.quad(a, b, c, d, ATRIUM)
    m.quad((x1, N, 0), (x0, N, 0), b, a, BASE)
    m.quad((x1, 18.8, 0), (x1, N, 0), a, d, BASE)
    grid(m, a, b, c, d, 7, 2, STEEL)
    wall = m.wall((x1, N), (x0, N))
    for i in range(4):
        wall.panel((i+.5)*wall.length/4, .3, 2.4, 3.8,
                   window("887858") if i in (0, 2) else glass("4c5a5b"), .08)
        wall.panel((i+.5)*wall.length/4, 4.7, 2.4, 3.3, glass("4c5a5b"), .08)
    if m.detail:
        for i in range(6):
            m.box(x0+.95+i*1.8, 11.5, 12, 1.6, 2.2, .12, ATRIUM, bottom=False)
        for x, y, w in ((22.8, 14.4, 2.4), (26, 15.2, 2), (28.6, 14.2, 1.5)):
            m.box(x, y, 12, w, 1.4, 1.2, metal("a6a49b"), bottom=False)


def build(m):
    street(m)
    shaft(m)
    roof(m)
    annexes(m)
