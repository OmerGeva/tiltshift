"""Mint at Riverfront, 92 SW 3rd Street, on the north bank of the Miami River."""
from math import hypot
from art import clear_glass, glass, metal, pavers, turf, warm, water, washed

PLACE = dict(name="Mint at Riverfront", at=[-80.19519953, 25.76953], angle=0,
             group="attraction", view=[-3, 0, 80, 17.6, 62, 38], detail=70,
             replace=[[(-36.7, -21.7), (-35.6, -23.6), (-32, -38.8), (-24.4, -39), (-2, -32.4), (9, -28.4),
                       (17, -23.4), (23.6, -17.2), (31.8, 1.9), (35.2, 16.3), (36.8, 28.8), (37.2, 40.3),
                       (-37.4, 38.6)]],
             lot=dict(ground=[(-37, -22.6), (-36.6, -24), (-33.2, -40.2), (-24.2, -40.7), (-1.5, -34),
                              (9.6, -30), (19.8, -23.8), (24.8, -17.8), (32.9, 1.6), (36.4, 16.2),
                              (38, 28.7), (38.5, 41.6), (-37.8, 39.6)], surface="plaza"))

WHITE = "f0f1ec"
SHADE = "d5dad8"
PANE = glass("86bcc4")
DEEP = glass("4f8492")
RAIL = "b9d6d9"
LOUVER = metal("6f7f88")
DECK = pavers("ddd8cb")
WOOD = "a4683f"
POOL = water("39aebd")
ROOMS = ("ffd79a", "f4c67f", "ffe3b8")

STEP = 2.942                  # measured floor spacing
BASE = 27.3                   # first floor above the podium deck
TOP = 147.9                   # penthouse floor
ROOF = 154.4
FLOORS = [BASE + STEP*k for k in range(42)]
LOW = [BASE + STEP*k for k in range(-7, 0)]

# Enclosed walls, counterclockwise from the southwest corner.
WALL = [(-30.7, -37.8), (-24, -37.7), (-14, -35.2), (-2, -31.7), (9.4, -27.5), (14.6, -23.8), (9.2, -19),
        (8.4, -6), (4, -5.8), (3.8, 5), (3.4, 18.8), (-1, 19), (-1, 23.3), (-11, 22.4), (-11, 18.2),
        (-17.9, 19.8), (-17.8, 3.4), (-16, 3.2), (-16.6, -18.2), (-31.2, -22.9), (-33.2, -25.2), (-30.9, -31.9)]
# Walls that continue below the deck to the riverside ground.
RIVER = WALL[:7] + WALL[18:]
ROOFLINE = [(-32, -39.1), (-26, -38.4), (-14, -35.5), (-2, -32), (9.4, -27.9), (18.6, -23.4), (9.4, -18.4),
            (10, -7.7), (8.4, -5.9), (5.6, -5.6), (5.8, 5), (4.6, 5.1), (4.6, 17), (3, 18.8), (-1, 19), (-1, 25),
            (-11, 24), (-11, 19.3), (-19.2, 21.5), (-19, 3.5), (-16.9, 3.3), (-17.6, -18.5), (-31.2, -22.9),
            (-36.4, -23.5), (-34, -27.2), (-32.2, -31.9)]
# Outer balcony edge, then the inner edge back along the wall.
SOUTH = ([(-32.2, -31.9), (-32, -39.1), (-24.4, -39.1), (-13.7, -36.6), (-1.9, -33), (9.1, -28.7)],
         [(9.4, -27.5), (-2, -31.7), (-14, -35.2), (-24, -37.7), (-30.7, -37.8), (-30.9, -31.9)])
PROW = ([(9.1, -28.7), (18.6, -23.4), (9.2, -18.2)], [(9.2, -19), (14.6, -23.8), (9.4, -27.5)])
TIP = ([(-31.2, -22.9), (-36.4, -23.5), (-33.2, -28.4)], [(-31.9, -29), (-33.2, -25.2)])
DECKS = [
    ([(8.7, -16.4), (10.1, -16.4), (10, -7.7), (8.4, -7.7)], []),
    ([(4, -5.7), (5.8, -5.6), (5.8, 5), (3.8, 5)], []),
    ([(3.8, 5.6), (4.8, 5.6), (4.7, 17), (3.4, 17)], []),
    ([(-1, 23.3), (-1, 25), (-11, 24), (-11, 22.4)], []),
    ([(-11, 19.6), (-19.2, 21.5), (-19.1, 15.6)], [(-17.9, 15.6), (-17.9, 19.8), (-11, 18.2)]),
    ([(-17.8, 5.6), (-19, 5.6), (-19, 3.4)], [(-17.8, 3.4)]),
    ([(-16, 3.2), (-17.2, 3.2), (-17.9, -17.6)], [(-16.6, -17.6)]),
    ([(-18.2, -18.7), (-18.6, -17.5), (-24.9, -19.6), (-24.6, -20.8)], []),
]
RIM = [(23.9, -17.4), (28.1, -8.1), (31.9, 1.9), (34, 9), (35.3, 16.3), (36.9, 28.8), (37.3, 40.5)]


def lamp(i, j):
    """Occupied rooms, identical at both levels of detail."""
    v = (i*i*13 + i*37 + j*j*7 + j*29 + i*j*11) % 101
    return warm(ROOMS[v % 3]) if v < 15 else None


def balcony(m, ring, z, rail=True):
    outer, inner = ring
    path = list(zip(outer, outer[1:]))
    for a, b in path:
        if not m.detail and hypot(b[0]-a[0], b[1]-a[1]) < 2.5:
            continue
        m.quad((*a, z-.26), (*b, z-.26), (*b, z+.06), (*a, z+.06), WHITE)
    if m.detail:
        m.cap(outer+inner, z+.06, SHADE)
        low = [(*p, z-.26) for p in outer+inner]
        if len(low) == 4:
            m.quad(*low[::-1], SHADE)
        if rail:
            for a, b in path:
                if hypot(b[0]-a[0], b[1]-a[1]) > 1.6:
                    m.quad((*a, z+.2), (*b, z+.2), (*b, z+1.12), (*a, z+1.12), RAIL)


def glazing(m, face, levels, seed, solid=()):
    """Glass bays. Dark panes belong to the wall, small lit rooms sit in front."""
    bays = max(1, round(face.length/3.7))
    wide = face.length/bays
    for j, z in enumerate(levels):
        for i in range(bays):
            s = (i+.5)*wide
            if any(a < s < b for a, b in solid):
                continue
            room = lamp(seed*7+i, j)
            if room:
                face.panel(s, z+.42, wide*.62, 1.9, room, .05)
    if m.detail:
        for i in range(bays+1):
            face.panel(min(max(i*wide, .09), face.length-.09), levels[0], .17, levels[-1]+STEP-levels[0], WHITE, .07)


def punched(m, face, a, b, levels, seed, columns):
    """White wall with a stack of separate windows."""
    face.panel((a+b)/2, levels[0], b-a, levels[-1]+STEP-levels[0], WHITE, .09)
    for i in range(columns):
        s = a+(b-a)*(i+.5)/columns
        if not m.detail:
            face.panel(s, levels[0], .85, levels[-1]+STEP-levels[0], DEEP, .11)
        for j, z in enumerate(levels):
            room = lamp(seed*5+i, j+3)
            if m.detail or room:
                face.panel(s, z+.75, 1.55, 1.55, room or DEEP, .13)


def pier(m, face, s, bottom, top, width=1.5, out=1.35):
    face.box(s, bottom, width, out+.3, top-bottom, WHITE, (out-.3)/2)


def tower(m):
    m.prism(WALL, BASE-.2, ROOF, PANE, cap=False)
    m.sides(RIVER, .1, RIVER, BASE-.2, PANE)
    f = m.walls(WALL)
    levels = LOW+FLOORS
    for i in (0, 1, 2, 3, 4, 5):
        glazing(m, f[i], levels, i+1)
    for i in (6, 8, 9, 10, 12, 14, 17):
        glazing(m, f[i], FLOORS, i+1)
    # Cross walls of the two broad faces rise unbroken from the deck.
    punched(m, f[6], .2, 3.4, FLOORS, 3, 1)
    punched(m, f[15], 4.6, 12.6, FLOORS, 4, 2)
    punched(m, f[18], 7.2, 10.9, levels, 6, 1)
    punched(m, f[18], 12.2, 15.1, levels, 7, 1)
    punched(m, f[21], .3, 4.4, levels, 8, 1)
    punched(m, f[20], 3.5, 6.8, levels, 9, 1)
    for i in (5, 6, 7, 10, 11, 13, 15, 16, 18, 19, 20, 21):
        if m.detail:
            for z in (levels if i == 5 or i > 17 else FLOORS):
                f[i].panel(f[i].length/2, z-.2, f[i].length, .34, WHITE, .06)
    # A penthouse floor line and a base course wrap the full plan.
    for face in f:
        face.panel(face.length/2, 151, face.length, .5, WHITE, .1)
    for i in (0, 1, 2, 3, 4, 5, 18, 19, 20, 21):
        face = f[i]
        face.panel(face.length/2, 6.1, face.length, .7, WHITE, .12)
        if m.detail:
            n = max(1, round(face.length/4))
            for k in range(n):
                face.panel(face.length*(k+.5)/n, .1, .5, 6, WHITE, .1)
    for i, s, w, out in [(6, 3.6, .7, 1.6), (7, 1, 1.9, .6), (8, 5.4, 1.5, 2.1), (9, .3, 1.7, 2.1),
                         (9, 12.9, 1.6, 1.3), (11, .5, .9, .5), (13, 3.6, .9, .6),
                         (15, 16, .9, 1.4), (17, .8, 1.3, 1.5), (17, 10.6, 1.4, 1.5), (17, 20.7, 1.3, 1.5)]:
        pier(m, f[i], s, BASE-.2, ROOF+4.3, w, out)
    for i, s, w in [(1, .9, 1.2), (2, 6.2, 1.1), (3, 9.9, 1.2)]:
        pier(m, f[i], s, .1, ROOF+4.3, w, 1.45)
    for i in (18,):
        pier(m, f[i], 6.7, .1, ROOF+4.6, 1, 1.3)
    for z in FLOORS:
        for ring in [SOUTH, PROW, TIP]+DECKS:
            balcony(m, ring, z, z < TOP+1)
    for z in LOW[1:]:
        for ring in (SOUTH, PROW, TIP):
            balcony(m, ring, z)


def crown(m):
    m.prism(ROOFLINE, ROOF-.35, ROOF+.3, WHITE, cap="d9dad4", bottom=m.detail)
    # Open white frame above the penthouses.
    frame = [(-30.6, -37.6), (-26, -37.6), (-14, -34.9), (-2, -31.4), (9.1, -27.4), (9.2, -18.7), (8, -6.3),
             (3.6, -6), (3.6, 4.8), (3, 18.4), (-4.2, 18.6), (-4.2, 23.4), (-9.6, 23.2), (-10.2, 17.8),
             (-17.6, 14.6), (-17.6, 4), (-16.6, 2.6), (-17.2, -18.2), (-31, -23.4), (-32.6, -27.4)]
    for face in m.walls(frame):
        n = max(1, round(face.length/5.6))
        if face.length > 3:
            face.box(face.length/2, 157.75, face.length+.4, .5, 1.05, WHITE)
            for i in range(n):
                face.box(face.length*(i+.02)/n+.25, ROOF+.3, .62, .5, 3.05, WHITE)
    # Lift and plant volumes at their measured levels.
    for x, y, w, d, top, tint in [(-13.6, -9, 5, 12.4, 160.3, LOUVER), (-4.6, -12.6, 11.6, 13.6, 159.7, SHADE),
                                  (-1.8, 1, 4.4, 13.4, 158.5, SHADE), (-4, 13.4, 3.4, 9.6, 158.6, WHITE),
                                  (-13.4, 9.4, 7.2, 4.4, 158.6, SHADE)]:
        m.box(x, y, ROOF+.3, w, d, top-ROOF-.3, tint, top="cfd3cf", bottom=False)
        if m.detail:
            m.box(x, y, top, w*.42, d*.34, .7, metal("a8b0b2"), bottom=False)
    if m.detail:
        for y in (-13.4, -10.5, -7.6, -4.7):
            m.column(-13.6, y, 160.3, 1.05, .45, metal("56636a"), 10)

    def ramp(a, b, low, high, t=.45):
        dx, dy = b[0]-a[0], b[1]-a[1]
        n = hypot(dx, dy)
        u, v = -dy/n*t/2, dx/n*t/2
        ring = [(a[0]-u, a[1]-v), (b[0]-u, b[1]-v), (b[0]+u, b[1]+v), (a[0]+u, a[1]+v)]
        tops = [low, high, high, low]
        for i in range(4):
            j = (i+1) % 4
            m.quad((*ring[i], ROOF+.3), (*ring[j], ROOF+.3), (*ring[j], tops[j]), (*ring[i], tops[i]), WHITE)
        m.quad(*[(*p, h) for p, h in zip(ring, tops)], WHITE)

    # Paired crown walls climb toward the river corner.
    ramp((-32.3, -29.4), (3.7, -17.9), 160, 164.9)
    ramp((-31.7, -31.8), (4, -21.7), 159.8, 164.5)
    ramp((3.8, -21.9), (3.6, -17.8), 164.5, 164.9)
    ramp((-9.4, 23), (-9.4, -21.8), 159.8, 162)


def podium(m):
    top = 27.15
    outline = [(-36.6, -21.8), (-31.2, -22.9), (-16.6, -18.2), (9.2, -19), (15.4, -20.4)]+RIM+[(23.8, 40.4), (-37.5, 38.5)]
    m.cap(outline, top, DECK)
    # Garage walls, west and north. The broad louvered strips keep the exposed deck levels.
    for a, b, bays in [((-37.5, 38.5), (-36.6, -21.8), 5), ((23.8, 40.4), (-37.5, 38.5), 5)]:
        face = m.wall(a, b)
        m.quad((*a, 0), (*b, 0), (*b, top+1.1), (*a, top+1.1), WHITE)
        m.quad((*b, top), (*a, top), (*a, top+1.1), (*b, top+1.1), WHITE)
        w = (face.length-7)/bays
        for k in range(8):
            for i in range(bays):
                if m.detail:
                    face.panel(3.5+w*(i+.5), 5.2+k*2.62, w-.75, 1.25, LOUVER, .07)
            if not m.detail:
                face.panel(face.length/2, 5.2+k*2.62, face.length-7.6, 1.2, LOUVER, .1)
        for i in range(bays):
            if i != 2:
                face.panel(3.5+w*(i+.5), .3, w*.6, 3.1, DEEP, .07)
            else:
                face.panel(3.5+w*(i+.5), .3, 6.4, 3.6, "4a5358", .07)
        m.light(*face.xy(face.length/2, 2), 3.2, 9, "ffd9a0")
    # Curved terraces look over the entry garden.
    inner = [(x-1.7, y+.2) for x, y in RIM]
    for i, (a, b) in enumerate(zip(inner, inner[1:])):
        face = m.wall(a, b)
        m.quad((*a, 0), (*b, 0), (*b, top-.1), (*a, top-.1), PANE)
        for j, z in enumerate([.6]+LOW[1:]):
            for s in (.27, .73):
                room = lamp(60+i*2+int(s*2), j)
                if room:
                    face.panel(face.length*s, z+.4, 2.5, 1.85, room, .06)
        if m.detail:
            for s in (.03, .5, .97):
                face.box(face.length*s, 0, .45, .5, top-.2, WHITE, .1)
    for z in LOW[1:]+[top-.12]:
        last = z > 27
        for (a, b), (c, d) in zip(zip(RIM, RIM[1:]), zip(inner, inner[1:])):
            m.quad((*a, z-.3), (*b, z-.3), (*b, z+(.25 if last else .1)), (*a, z+(.25 if last else .1)), WHITE)
            if m.detail or last:
                m.quad((*a, z+.13), (*b, z+.13), (*d, z+.13), (*c, z+.13), SHADE if not last else DECK)
            if m.detail:
                m.quad((*a, z+.25), (*b, z+.25), (*b, z+1.15), (*a, z+1.15), RAIL)
                m.quad((*c, z-.3), (*d, z-.3), (*b, z-.3), (*a, z-.3), SHADE)
    m.quad((-36.6, -21.8, 0), (-31.2, -22.9, 0), (-31.2, -22.9, top+.4), (-36.6, -21.8, top+.4), WHITE)
    end = m.wall((14.8, -20.6), RIM[0])
    m.quad((*end.a, 0), (*end.b, 0), (*end.b, top+.2), (*end.a, top+.2), WHITE)
    # Round stair towers at both ends of the pool terrace.
    m.column(17.5, -17.9, 0, 2.55, 30.3, WHITE, 20 if m.detail else 10, cap=SHADE)
    drum = [(24.5, 35.4), (25, 34.6), (26.2, 34.2), (27.4, 34.6), (27.9, 35.4), (27.9, 40), (27.4, 40.9), (26.2, 41.3),
            (25, 40.9), (24.5, 40)]
    m.prism(drum, 0, 30.5, WHITE, cap=SHADE)
    side = m.wall((37.3, 40.5), (27.9, 40.5))
    m.quad((*side.a, 0), (*side.b, 0), (*side.b, top+.2), (*side.a, top+.2), WHITE)
    for z in LOW[1:]:
        side.panel(4.7, z+.5, 6.6, 1.7, DEEP, .06)


def terrace(m):
    z = 27.15
    lawn = [(-36.3, 37.2), (-35.6, -20.8), (-31, -21.8), (-18.6, -17.6), (-18.6, 3), (-20.4, 4), (-20.4, 25.6), (4, 26.4),
            (4, 38.8)]
    m.cap(lawn, z+.05, turf("55823f"))
    m.cap([(-4, 25.6), (22.4, 26.4), (22.4, 36), (4.4, 35.6), (4.4, 26.6), (-4, 26.2)], z+.09, WOOD)
    m.cap([(6.2, 6), (13.4, 6), (13.4, 24.6), (6.2, 24.6)], z+.07, WOOD)
    pools = [[(18.1, -8.8), (24, -10.4), (27.5, -3.8), (30.7, 6.8), (32.5, 15), (32.8, 20), (26.3, 21), (25, 11.2), (21.9, 0)],
             [(26.5, 23.7), (33.2, 22.8), (33.6, 28.5), (26.2, 27.8)], [(27.1, 30.2), (33.2, 31), (33.6, 33.4), (26.9, 32.5)],
             [(7, 28.2), (21, 28.6), (21, 33.6), (7, 33.4)], [(-31, 7.8), (-26.2, 7.8), (-25.4, 28), (-31.4, 28)]]
    for i, ring in enumerate(pools):
        if m.detail:
            cx, cy = (sum(p[k] for p in ring)/len(ring) for k in (0, 1))
            m.cap([(cx+(x-cx)*1.09, cy+(y-cy)*1.09) for x, y in ring], z+.13, WHITE)
        m.cap(ring, z+.18, POOL if i < 4 else water("4c7f99"))
    m.light(25.5, 6, z+1.2, 11, "6fd8e4")
    m.light(14, 31, z+1.2, 8, "ffc27a")
    if m.detail:
        for x in (9.5, 14, 18.5):
            m.box(x, 30.9, z+.18, 2.9, 3.2, .75, "efe9dd")
            m.box(x, 30.9, z+.93, 1.1, 1.1, .3, warm("ffad5c"))
        for x, y in [(18, 6), (15.6, 11), (20.4, 14.2), (16.8, 19), (22, 22)]:
            m.column(x, y, z, .07, 2.4, WHITE, 5)
            m.column(x, y, z+2.2, 1.5, .55, "e9bd3c", 8, .1)
        m.box(-2.6, 33, z+2.8, 7, 5, .25, "76604f")
        for x in (-5.6, .4):
            for y in (31, 35):
                m.box(x, y, z, .22, .22, 2.8, "76604f")
    for i, y in enumerate((31, 25, 20.4, 14.4, 8.8, 3, -1.9, -7.5, -13.2)):
        m.tree(-34.4, y, z, 6.4+(i*5 % 7)*.42, "palm")
    for i, y in enumerate((31.6, 26, 20.6, 15, 8.8)):
        m.tree(-22.8, y, z, 7+(i*3 % 5)*.5, "palm")
    for x, y in ((-1.4, 31.4), (-4.4, 28.6)):
        m.tree(x, y, z, 7.4, "palm")


def build(m):
    podium(m)
    terrace(m)
    tower(m)
    crown(m)
