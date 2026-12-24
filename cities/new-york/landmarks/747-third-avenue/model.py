"""747 Third Avenue, a stepped silver grid. Local west faces Third Avenue."""
from art import glass, metal, window, lit

PLACE = dict(name="747 Third Avenue", at=[-73.97204, 40.75353], angle=-29,
             group="building", view=[0, -1, 66, 17.85, 53, 165], detail=95,
             replace=[[2.2, -3.4, 6, 6]])

# Roof levels follow the city survey. Every office storey is 3.4 m.
WING_TOP, BASE_TOP, TOWER_TOP = 24, 44.2, 126.2
SECOND, OFFICE, PITCH, BAY = 4.9, 10.2, 3.4, 1.52

SILVER = "cdd4d6"
FIN = "d6dcdd"
VENT = "3b464d"
BODY = glass("7497aa")
TINTS = [glass(c) for c in ("587a8e", "8fb0bf", "a9c0c8", "6688a0")]
ROOM = window("93aab3")
SHOP = window("8aa0a8")
DARK = glass("26333a")
CONCRETE = "aaa79f"
ROOF = "9d978c"
WHITE = "e6e8e5"
STEEL = metal("a9adac")


def front(m, a, b, base, top, seed):
    """A curtain wall. Only the storeys clear of the next roof are drawn."""
    wall = m.wall(a, b)
    n = max(2, round(wall.length / BAY))
    step, mid = wall.length / n, wall.length / 2
    m.quad(wall.pt(0, base), wall.pt(wall.length, base),
           wall.pt(wall.length, top), wall.pt(0, top), BODY)
    rows = [(OFFICE + i*PITCH, PITCH) for i in range(34)]
    if base == 0:
        shops(m, wall, seed)
        rows.insert(0, (SECOND, OFFICE - SECOND))
    for floor, (z, high) in enumerate(rows):
        if z < base - .5 or z + high > top + .5:
            continue
        glazed = high - 1.32
        wall.panel(mid, z, wall.length, .62, VENT, .04)
        wall.panel(mid, z + high - .7, wall.length, .7, SILVER, .06)
        for i in range(n):
            key = i*73856093 ^ floor*19349663 ^ seed*83492791
            key = ((key ^ key >> 13) * 1274126177 >> 9) % 97
            on = key < 12
            if on or (m.detail and key < 62):
                tint = ROOM if on else TINTS[key % 4]
                wall.panel((i+.5)*step, z + .62, step, glazed, tint, .03)
    # Mullions run past each roof and end on a horizontal rail.
    low, high = max(base, SECOND), top + 1.05
    for i in range(n + 1):
        s = min(max(i*step, .1), wall.length - .1)
        wide = .2 if i in (0, n) else .11
        if m.detail:
            f, g = .27, 0
            for p, q in (((s-wide/2, g), (s-wide/2, f)),
                         ((s-wide/2, f), (s+wide/2, f)),
                         ((s+wide/2, f), (s+wide/2, g))):
                m.quad(wall.pt(p[0], low, p[1]), wall.pt(q[0], low, q[1]),
                       wall.pt(q[0], high, q[1]), wall.pt(p[0], high, p[1]), FIN)
        else:
            wall.panel(s, low, wide, top - low, FIN, .16)
    wall.box(mid, top, wall.length, .3, .45, SILVER, -.15)
    if m.detail:
        wall.box(mid, top + .97, wall.length, .1, .1, FIN, .2)


def shops(m, wall, seed):
    """Plate glass between silver piers, below a plain continuous fascia."""
    n = max(1, round(wall.length / 6.1))
    step = wall.length / n
    wall.panel(wall.length/2, 3.95, wall.length, .95, SILVER, .1)
    wall.panel(wall.length/2, 0, wall.length, 3.95, DARK, .03)
    for i in range(n):
        s = (i+.5)*step
        if wall.length > 6:
            wall.panel(s, .5, step-1.3, 2.75, SHOP if (i+seed) % 3 == 0 else DARK, .08)
        if m.detail:
            wall.panel(s, 3.3, step-1, .6, VENT, .12)
            wall.panel(s, 0, step-1, .45, "777e80", .12)
            for t in (-.25, 0, .25):
                wall.panel(s+t*(step-1), .45, .09, 2.85, STEEL, .14)
    for i in range(n+1):
        s = min(max(i*step, .4), wall.length-.4)
        wall.box(s, 0, .8, .35, 3.95, STEEL, .1)


def plain(m, a, b, base, top):
    """Concrete service wall, with a slim coping."""
    wall = m.wall(a, b)
    m.quad(wall.pt(0, base), wall.pt(wall.length, base),
           wall.pt(wall.length, top), wall.pt(0, top), CONCRETE)
    wall.box(wall.length/2, top, wall.length, .3, .45, SILVER, -.15)
    if m.detail:
        for i in range(1, int((top-base)/(PITCH*3))+1):
            wall.panel(wall.length/2, top-i*PITCH*3, wall.length, .09, "918f89", .025)
    return wall


def portal(m):
    """White entrance frame at the north corner of the projecting wing."""
    m.box(-11.05, -1.95, 0, 4.5, 3.1, 4.5, STEEL, top="8e9190")
    m.box(-11, -.42, .5, 3.2, .1, 2.9, DARK)
    m.box(-14.35, -.35, 0, 2.5, .4, 5.7, WHITE)
    m.box(-14.35, -12.05, 0, 2.3, .4, 5.4, WHITE)
    m.box(-14.35, -6.2, 4.15, 2.1, 11.3, 1.3, WHITE)
    m.box(-15.75, -7.7, 4.0, 1.6, 5.5, .28, STEEL)
    m.box(-13.42, -7.5, .4, .12, 7.6, 3.7, "c4a77e")
    m.box(-13.52, -7.5, .4, .12, 1.6, 2.8, lit("f4e6cd"))
    for y in (-9.25, -5.75):
        m.box(-13.52, y, .4, .12, 1.8, 2.6, DARK)
    for y, d in ((-3.5, 1.2), (-11, 1.7)):
        m.box(-14.2, y, 0, 1.7, d, 4.15, STEEL)
    m.box(-13.95, -1.75, .5, .15, 2.1, 3.4, window("b5b0a3"))
    if m.detail:
        for i in range(12):
            m.box(-14.3, -1.75, .62+i*.28, .08, 2.2, .1, WHITE)
        for i in range(3):
            m.box(-14.3+i*.18, -7.2, i*.14, 1.9-i*.36, 6, .14, "4c5052")
        m.box(-13.52, -7.5, 3.12, .16, 5.6, .24, lit("ffe9c4"))
        for y in (-8.8, -7.2, -5.6):
            m.beam((-15.1, y, .95), (-13.9, y, 1.3), .035, FIN)
            m.beam((-15.1, y, 0), (-15.1, y, .95), .035, FIN)
        for y in (-9, -6):
            m.light(-14.9, y, 3.7, 4.5, "ffd7a0", False)


def plaza(m):
    for x, y, w, d in ((-12.1, 5.2, 1.6, 6), (-12.1, 15.2, 1.6, 6.5),
                       (-3, 24.2, 6.5, 1.3), (6.5, 24.2, 5.5, 1.3)):
        m.box(x, y, 0, w, d, .42, "9b9a94", bottom=False)
        m.box(x, y, .42, w-.35, d-.35, .48, "5e7b4b", bottom=False)


def roof(m):
    # Survey bulkheads at 129.7 and 135.3 m, within a chamfered screen.
    m.box(2.5, .85, TOWER_TOP, 7, 18.5, 3.5, "bdb6a8", top="d9d2c2", bottom=False)
    m.box(10.25, 2, TOWER_TOP, 10.1, 13, 9.1, "b1aba0", top="d2ccbe", bottom=False)
    ring = [(14.7, -10.6), (12.6, -14.9), (1.6, -14.9), (-2.3, -11.5),
            (-2.3, 11.6), (-.7, 13.1), (14.7, 13.1)]
    for a, b in zip(ring, ring[1:]):
        m.wall(a, b).box(m.wall(a, b).length/2, TOWER_TOP, m.wall(a, b).length,
                         .22, 1.9, "7f7c76", top="c5c0b4")
    # Framed cooling tower south of the lift housing.
    m.box(10.2, -8.3, TOWER_TOP+.6, 6.4, 4.4, 2.9, metal("8a9192"), top="30373b")
    # A tan conical tank and a smaller dark one.
    m.column(11.4, 4.9, 136.2, 2.35, 3.3, "8c6c50", 14, cap=False)
    m.column(11.4, 4.9, 139.5, 2.5, .9, "bd9871", 14, upper=0)
    m.column(11.4, .1, 136.2, 1.9, 2.5, "4d4a46", 14, cap="393836")
    if m.detail:
        for i in range(8):
            m.box(7.4+i*.8, -8.3, 129.72, .09, 4.4, .09, "bac2c3", bottom=False)
        for i in range(6):
            m.box(10.2, -10.3+i*.8, 129.74, 6.4, .09, .09, "bac2c3", bottom=False)
        for y, r in ((4.9, 1.6), (.1, 1.25)):
            for dx in (-r, r):
                for dy in (-r, r):
                    m.box(11.4+dx, y+dy, 135.3, .2, .2, .92, "5b5854")
        for x, y, w, d in ((.6, -10, 3.4, 1.4), (3.6, -10, 1.6, 1.6), (5.1, -13, 2, 2.2)):
            m.box(x, y, TOWER_TOP+.35, w, d, 1.15, "aaa395", top="78563f")
        for a, b in (((1, -11.6), (4.6, -13.4)), ((2.2, -13.3), (4.7, -10.9))):
            m.beam((*a, 127.1), (*b, 127.1), .1, STEEL, 4)
        m.box(14, 4.2, 135.3, 1.3, 2, 1.1, metal("8e8b84"))
        m.box(14.2, -2.6, 135.3, .9, 1.4, .8, metal("8e8b84"))
        # Equipment on the avenue terraces.
        for x, y, z in ((-11.2, -9.2, 24), (-11.2, -20.5, 24), (18.4, -16.8, 126.2)):
            m.box(x, y, z, 1.8, 3, 1.35, metal("9da3a2"), top="565c5d")


def build(m):
    # Visible terraces have one owner and stop at the walls above.
    m.cap([(-13.3, -27.6), (15.3, -27.6), (15.3, -23.4), (-8.8, -23.4),
           (-8.8, -3.5), (-13.3, -3.5)], WING_TOP, ROOF)
    m.cap([(-8.8, -23.4), (15.3, -23.4), (15.3, -18.9), (-4.9, -18.9),
           (-4.9, 16), (15.3, 16), (15.3, 22.4), (-8.8, 22.4)], BASE_TOP, ROOF)
    m.cap([(-4.9, -18.9), (21.4, -18.9), (21.4, -9.7), (15.3, -9.7),
           (15.3, 16), (-4.9, 16)], TOWER_TOP, "a59d90")

    # Projecting six-storey wing.
    front(m, (-13.3, -3.5), (-13.3, -27.6), 0, WING_TOP, 1)
    front(m, (-13.3, -27.6), (15.3, -27.6), 0, WING_TOP, 2)
    front(m, (-8.8, -3.5), (-13.3, -3.5), 0, WING_TOP, 3)
    plain(m, (15.3, -27.6), (15.3, -23.4), 0, WING_TOP)
    # Twelve-storey block.
    front(m, (-8.8, 22.4), (-8.8, -3.5), 0, BASE_TOP, 4)
    front(m, (-8.8, -3.5), (-8.8, -23.4), WING_TOP, BASE_TOP, 5)
    front(m, (-8.8, -23.4), (15.3, -23.4), WING_TOP, BASE_TOP, 6)
    front(m, (15.3, 22.4), (-8.8, 22.4), 0, BASE_TOP, 7)
    plain(m, (15.3, -23.4), (15.3, -18.9), 0, BASE_TOP)
    plain(m, (15.3, 16), (15.3, 22.4), 0, BASE_TOP)
    # Tower and the service core projecting at its south-east corner.
    front(m, (-4.9, 16), (-4.9, -18.9), BASE_TOP, TOWER_TOP, 8)
    front(m, (-4.9, -18.9), (21.4, -18.9), BASE_TOP, TOWER_TOP, 9)
    front(m, (15.3, 16), (-4.9, 16), BASE_TOP, TOWER_TOP, 10)
    m.quad((15.3, -18.9, 0), (21.4, -18.9, 0),
           (21.4, -18.9, BASE_TOP), (15.3, -18.9, BASE_TOP), CONCRETE)
    plain(m, (21.4, -18.9), (21.4, -9.7), 0, TOWER_TOP)
    plain(m, (21.4, -9.7), (15.3, -9.7), 0, TOWER_TOP)
    rear = plain(m, (15.3, -9.7), (15.3, 16), 0, TOWER_TOP)
    # Paired, staggered stair windows beside the core, clear of the neighbour.
    for i in range(35):
        z = 5.6 + i*PITCH
        for j in range(2):
            key = (i*13 + j*31 + i*i*5) % 11
            if m.detail or key == 0:
                rear.panel(3.1+j*1.7, z+j*1.1, 1.05, 1.5,
                           ROOM if key == 0 else DARK, .05)

    portal(m)
    roof(m)
    if m.detail:
        plaza(m)
