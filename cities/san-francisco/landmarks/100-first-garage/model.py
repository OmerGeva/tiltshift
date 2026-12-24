"""100 First Garage and Sun Terrace, 22 Minna Street.

Local metres. +X runs northeast along Mission, +Y northwest to Mission.
Street level is zero. Levels come from public laser returns. See source.json.
"""
from art import glass, lit, metal, pavers, rectangle, window
from details import bench, shrub

PLACE = dict(name="100 First Garage and Sun Terrace", at=[-122.39784, 37.7890617], angle=45,
             group="building", order=99, view=[-1, 5, 5, 18.95, 50, 165], detail=60,
             replace=[[(-16.1, -21.3), (15.4, -21.3), (15.4, 3.8), (8.6, 3.8), (8.6, 26.8), (-16.6, 26.8)]])

W, S, N = -16.7, -21.4, 26.95    # southwest, Minna and Mission faces
DECK, LOW = 7.05, 6.4            # garden level, and the paving beside the tower
WALL, CAP = "dedbd2", "eeebe2"
STONE, SOIL = "e2ddd0", "5d7a45"
PAVE = pavers("c9bba6")
DARK = "2b3032"
Q = .7853981634

UPPER = [(W, S), (14.2, S), (14.2, -16.4), (9.5, -16.4), (6, -15.2), (3, -12.5), (5.7, -10.2),
         (3.5, -8), (3.2, -2), (7.7, 1.2), (7.7, N), (W, N)]
LOWER = [(14.2, -16.4), (15.5, -16.4), (15.5, 4.6), (7.7, 4.6), (7.7, 1.2), (3.2, -2), (3.5, -8),
         (5.7, -10.2), (3, -12.5), (6, -15.2), (9.5, -16.4)]
PIT = (-16.2, -10.7, 24.45, 25.7)    # stair down behind the Mission wall
GATE = (-7.9, .9, 2.8)               # vehicle portal: two sides and lintel

# Zigzag beds. The taller planting steps back from the low stone rim.
WEST = [(W, -14.8), (-14.9, -14.8), (-12.7, -12.5), (-13.2, -8.5), (-13.2, -5.2), (-5.7, 2.2),
        (-7.6, 4.6), (-5.8, 6.5), (-12.7, 10.6), (-15, 11.2), (-11.6, 14), (-13.7, 16.5),
        (-8.2, 22), (-6.3, 20.7), (-5, 22.2), (-8.3, 22.9), (W, 22.9)]
EAST = [(6.7, 21.2), (5, 20), (1.5, 22.2), (-2.2, 20), (3, 16.2), (2.2, 13.6), (-2.2, 8),
        (3.5, 4), (6.7, 1.8)]
SOUTH = [(-9.6, -16.6), (-2.6, -16.6), (-4.2, -14.1), (-6.2, -15.1), (-8, -13.3)]

# x, y, base above the deck, total height
TREES = [(1.8, 20.6, .95, 7), (5.2, 15.3, .95, 7.7), (3.7, 7.6, .95, 7.7),
         (-4, 14.6, .7, 5), (-8.4, 16.6, .5, 4.6), (-8.9, 22.4, .95, 6.8),
         (-15.6, 19.7, .95, 7.6), (-15.5, 13.4, .95, 7.8), (-15.4, 7.8, .95, 8),
         (-14.2, 3.8, .95, 8.3), (-8.7, 3.2, .95, 7.4), (-11.4, -1.8, .95, 7.4),
         (-15.2, -3.4, .95, 7), (-15.4, -11.2, .95, 5), (-11.6, -15, 1.1, 6.6),
         (-10.9, -20.2, 1, 5.8), (-15.4, -20.2, 1, 5.3), (1.2, -2.7, .85, 4.2),
         (8.6, -19.9, 1.1, 5.6), (12.8, -18.6, 1.1, 5.2), (3.2, -20.2, 1, 4.8)]


def band(m, a, b, z, top, paint):
    m.quad((*a, z), (*b, z), (*b, top), (*a, top), paint)


def bed(m, x, y, w, d, h, angle=0, fill=SOIL):
    """Pale stone box with planting set just inside its rim."""
    m.box(x, y, DECK, w, d, h, STONE, angle, bottom=False)
    m.box(x, y, DECK + h, w - .7, d - .7, .16, fill, angle, bottom=False)


def shell(m):
    x0, x1, lintel = GATE
    # Mission: the wall splits round the vehicle portal, then runs over it.
    for a, b in ((7.7, x1), (x0, W)):
        band(m, (a, N), (b, N), -1, lintel, WALL)
    band(m, (7.7, N), (W, N), lintel, 7.45, WALL)
    for a, b in (((x1, N), (x1, 22.5)), ((x1, 22.5), (x0, 22.5)), ((x0, 22.5), (x0, N))):
        # Faces look into the recess.
        band(m, a, b, .02, lintel, "4b4a47" if a[0] != b[0] else "716d66")
    m.quad((x0, 22.5, lintel), (x1, 22.5, lintel), (x1, N, lintel), (x0, N, lintel), "6b6963")
    m.quad((x0, 22.5, .3), (x1, 22.5, .3), (x1, N, .26), (x0, N, .26), "4d5050")
    # The other street, alley and tower sides.
    band(m, (W, N), (W, S), -1, DECK, WALL)
    band(m, (W, S), (14.2, S), -1, DECK, WALL)
    band(m, (14.2, S), (14.2, -16.4), -1, DECK, WALL)
    band(m, (14.2, -16.4), (15.5, -16.4), -1, LOW, WALL)
    band(m, (15.5, -16.4), (15.5, 4.6), -1, LOW, WALL)
    band(m, (15.5, 4.6), (7.7, 4.6), -1, LOW, WALL)
    band(m, (7.7, 1.2), (7.7, N), LOW - 7.4, DECK, WALL)
    # One low step separates the garden from the paving beside the tower.
    for a, b in zip(UPPER[2:10], UPPER[3:11]):
        if a[1] < 1.2:
            band(m, a, b, LOW, DECK, STONE)
    a, b, c, d = PIT
    hole = [(a, c), (b, c), (b, d), (a, d)]
    m.cap(UPPER, DECK, PAVE, [hole])
    m.cap(LOWER, LOW, PAVE)
    for p, q in ((hole[1], hole[0]), (hole[0], hole[3]), (hole[3], hole[2])):
        band(m, p, q, 3.6, DECK, "aaa69c")
    steps = 10 if m.detail else 3
    for i in range(steps):
        x = -15 + (i + .5) * 4.3 / steps
        m.box(x, (c + d) / 2, 3.6, 4.3 / steps, d - c, (i + 1) * 3.45 / steps - .02,
              STONE, bottom=False)
    m.quad((a, c, 3.6), (-15, c, 3.6), (-15, d, 3.6), (a, d, 3.6), "a5a198")


def edges_and_beds(m):
    # Broad Mission coping carries across the narrow side passage.
    m.box(-17.85, 26.35, -1, 2.3, 1.2, 9, WALL, top=CAP)
    m.box(-4.5, 26.35, DECK, 24.4, 1.2, .95, WALL, top=CAP, bottom=False)
    m.box(7.2, 13.5, DECK, 1, 24.5, 1, WALL, top=CAP, bottom=False)
    m.box(-16.45, 4.1, DECK, .5, 37.8, 1, WALL, top=CAP, bottom=False)
    m.box(-13, 23.65, DECK, 9.4, .8, 1.85, WALL, top=CAP, bottom=False)
    # Eight planter boxes project over Minna.
    for i in range(8):
        x = -14.45 + 3.63 * i
        m.box(x, -21.85, 7.3, 3.15, 1.25, 1.55, CAP)
        m.box(x, -21.85, 8.85, 2.75, .85, .3, SOIL, bottom=False)
        if m.detail:
            for k in (-1, 0, 1):
                shrub(m, x + k * .84, -21.85, 9, .37, ("6d8c4d", "87994f", "557845")[(i + k) % 3], 6)
    # Beds against the edge walls.
    for ring, shift in ((WEST, -1.25), (EAST, 1.2)):
        wall = W if shift < 0 else 6.7
        m.prism(ring, DECK, DECK + .45, STONE)
        inner = [(x if x == wall else x + shift, min(y, 22.6)) for x, y in ring]
        m.prism(inner, DECK + .45, DECK + .95, STONE, cap=SOIL)
    m.prism(SOUTH, DECK, DECK + .5, STONE, cap=SOIL)
    bed(m, -11.9, -14.9, 3, 3, 1.1, Q)
    bed(m, -13.2, -20.25, 6.8, 2.1, 1)
    bed(m, 3.5, -20.25, 7, 2.1, 1)
    bed(m, 10.95, -20.3, 6.4, 2, 1.1)
    bed(m, 8.6, -17.9, 1.7, 2.6, 1.1)
    bed(m, 13.3, -17.9, 1.7, 2.6, 1.1)
    # Planter pieces in the northern garden.
    for x, y, w, d, h in ((-8.4, 16.6, 4, 3.1, .5), (-6.4, 18.1, 2.1, 2.1, .75),
                          (-4, 13.9, 5.1, 3, .7), (-1.9, 17, 2.6, 2, .7), (-4.4, 19.6, 1.3, 2.1, .45)):
        bed(m, x, y, w, d, h, Q)
    bed(m, 1.2, -2.7, 3.1, 3.1, .85, Q)
    # The square dark basin, low screen walls and flat roof vents.
    m.box(-4.85, -9.4, DECK, 4.2, 4.2, .45, STONE, Q, bottom=False)
    m.box(-4.85, -9.4, DECK + .45, 3, 3, .06, glass("243237"), Q, bottom=False)
    m.box(4.7, -16.9, DECK, 5.8, .7, 1.55, WALL, top=CAP, bottom=False)
    m.box(7.35, -18, DECK, .7, 2.8, 1.55, WALL, top=CAP, bottom=False)
    m.box(-12, -17.3, DECK, 3.6, .8, 1.8, WALL, top=CAP, bottom=False)
    bed(m, -5.9, -19.8, 3.6, 2.9, 1, fill="8b938c")
    for x in (-12.1, 4.9):
        m.box(x, -18.6, DECK, 3.2, 1.2, .1, DARK, bottom=False)
    m.box(7, -5.5, LOW, 7, .6, 1.25, STONE, Q, bottom=False)
    for x, y, z, h in TREES:
        m.tree(x, y, DECK + z, h, "olive" if h < 5.5 else "ficus")


def mission_stairs(m):
    """Four short flights between the garage and the tower, up to the terrace."""
    x0, x1 = 7.7, 15.5
    n = 9 if m.detail else 1
    for k, y in enumerate((22.6, 17.6, 12.6, 8)):
        z = 1.6 * k
        for i in range(n):
            # Each tread is solid to the ground. A flight ends at its landing.
            top = z + 1.6 * (i + 1) / n
            a, b = y - 3 * i / n, y - 3 * (i + 1) / n
            m.quad((x0, a, z + 1.6 * i / n), (x0, a, top), (x1, a, top), (x1, a, z + 1.6 * i / n), "cbc4b5")
            m.quad((x0, b, top), (x1, b, top), (x1, a, top), (x0, a, top), STONE)
        end = (17.6, 12.6, 8, 4.6)[k]
        if end < y - 3:
            m.quad((x0, end, z + 1.6), (x1, end, z + 1.6), (x1, y - 3, z + 1.6), (x0, y - 3, z + 1.6), PAVE)
        # Stepped cheek wall on the tower side.
        m.box(15.55, (y + end) / 2, -.6, .3, y - end, z + 3.1, WALL, top=CAP, bottom=False)
    if m.detail:
        for x in (10.3, 12.9):
            for k, y in enumerate((22.6, 17.6, 12.6, 8)):
                z = 1.6 * k
                m.beam((x, y, z + .95), (x, y - 3, z + 2.55), .04, metal("8d9696"))
                for t in (0, 1):
                    m.beam((x, y - 3 * t, z + 1.6 * t), (x, y - 3 * t, z + .95 + 1.6 * t), .035, metal("8d9696"))


def street_fronts(m):
    mission = m.wall((7.7, N), (W, N))

    def at(x):
        return 7.7 - x
    # Shop bay and entry. A few panes stay lit at both levels of detail.
    mission.panel(at(-12.75), .15, 5.1, 2.65, glass("40555b"), .04)
    for x, w in ((-14.4, 1.35), (-11.2, 1.35)):
        mission.panel(at(x), .5, w, 1.95, window("dfb886"), .08)
    mission.panel(at(3.75), .1, 2.1, 2.7, glass("40555b"), .04)
    mission.panel(at(4.2), .3, .75, 2.1, window("d9b17d"), .08)
    # Dim safety lights inside the open garage portal.
    for x in (-5.9, -1.4):
        m.box(x, 24.4, 2.66, 1.5, .16, .09, lit("e9c68e"), bottom=True)
    minna = m.wall((W, S), (14.2, S))
    # Minna openings are estimated. Dark louvres sit between planter joints.
    for i in range(8):
        s = -14.45 + 3.63 * i - W
        if i == 3:
            minna.panel(s, .1, 1.5, 2.4, "5a605e", .05)
        else:
            minna.panel(s, 3.2 if i % 2 else 1.1, 2.5, 1.5 if i % 2 else 3.6, metal("4a5050"), .05)
    if not m.detail:
        return
    for x in (-15.32, -12.75, -10.18, 2.7, 4.8):
        mission.box(at(x), .1, .1, .12, 2.75, metal("8f9693"), .06)
    for x in (-12.75, 3.75):
        mission.box(at(x), 2.76, 5.2 if x < 0 else 2.2, .16, .12, metal("8f9693"), .06)
    # Fine panel joints.
    for x in (-13.4, -9, -4.6, -.2, 4.8):
        mission.panel(at(x), 2.95, .055, 4.45, "b7b4ab", .03)
    for z in (2.93, 5.2):
        mission.panel(12.2, z, 24.4, .055, "b7b4ab", .034)
    for i in range(8):
        s = -14.45 + 3.63 * i - W
        if i != 3:
            z, h = (3.2, 1.5) if i % 2 else (1.1, 3.6)
            for k in range(int(h / .3)):
                minna.box(s, z + .1 + k * .3, 2.5, .09, .07, metal("868d8a"), .09)
    for x in (-8.8, 1.7):
        m.column(x, 27.45, 0, .1, 1, metal("8d9696"), 8)


def furnishings(m):
    if not m.detail:
        return
    greens = ("5f8248", "77904d", "4d7044", "8a9c58")
    spots = [(-15.6, 21.6), (-13.2, 21.4), (-14.9, 17.5), (-14.3, 13.9), (-15.6, 9.3), (-12.4, 8.6),
             (-9.8, 7.2), (-10.5, 4.6), (-12.6, 1.2), (-10.6, .4), (-14.9, -.8), (-15.6, -6.4),
             (-15.4, -9), (-15, -12.9), (5.6, 19), (4.7, 17.9), (5.8, 12.8), (3.9, 11.8), (1.4, 8.4),
             (5.7, 9.8), (5.6, 5.4)]
    for i, (x, y) in enumerate(spots):
        shrub(m, x, y, DECK + .9, .55 + .12 * (i % 3), greens[i % 4], 7)
    for i in range(9):
        shrub(m, (-15.7, -13.6, -12.4, 1, 2.1, 5.8, 9.9, 11.3, 13.6)[i], -20.25, DECK + 1.1,
              .48, greens[(i * 3) % 4], 7)
    for i, (x, y, z) in enumerate(((-9.2, 15.8, .6), (-7.4, 17.3, .6), (-5.3, 12.8, .8), (-2.8, 15.1, .8),
                                   (-1.9, 17, .8), (-6.4, 18.1, .85), (-4.4, 19.6, .55), (-7, -15.8, .55),
                                   (-4.3, -15.4, .55))):
        shrub(m, x, y, DECK + z, .5, greens[i % 4], 7)
    # Cafe tables, matching the sort of seating seen on the terrace.
    for x, y in ((-10, 13), (-3.4, 6.4), (-.2, -8.6), (-9.3, -8.1), (-1.6, 1.4)):
        m.column(x, y, DECK, .05, .72, metal("a9b0b0"), 6)
        m.column(x, y, DECK + .72, .42, .05, metal("c4c9c8"), 10)
        for dx, dy in ((.8, 0), (-.4, .7), (-.4, -.7)):
            m.box(x + dx, y + dy, DECK + .4, .42, .42, .06, metal("b7bdbc"))
            m.box(x + dx * 1.25, y + dy * 1.25, DECK + .46, .4, .07, .4, metal("b7bdbc"), Q * (0 if dx < 0 else 2))
    for x, y, a in ((-6.6, -4.4, Q), (0, 3.6, -Q), (-1.2, -13.4, 0)):
        bench(m, x, y, DECK, 1.9, a)


def lights(m):
    for x, y in ((-4.2, 9), (-8.6, -6.2), (.4, -6.6), (-.6, 23)):
        m.column(x, y, DECK, .06, 3.1, metal("4a5455"), 6)
        m.column(x, y, DECK + 3.1, .17, .34, lit("ffe2ac"), 8)
        m.light(x, y, DECK + 3.2, 5, "ffbf84")


def build(m):
    shell(m)
    edges_and_beds(m)
    mission_stairs(m)
    street_fronts(m)
    furnishings(m)
    lights(m)
