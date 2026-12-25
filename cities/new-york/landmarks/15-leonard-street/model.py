"""15 Leonard Street. Black steel and channel glass between red brick piers.

Plan coordinates U run east along Leonard Street from the southwest corner of
the seven-storey front, V runs back into the block. P() moves them to local metres.
"""
from art import brick, glass, metal, warm, window

PLACE = dict(name="15 Leonard Street", group="tower",
             at=[-74.0079602, 40.7188568], angle=-31.1,
             replace=[[(-8.4, -8.4), (8.6, -8.4), (8.6, 4.9), (3.8, 11.2), (-5.4, 11.2), (-8.4, 2.4)]],
             anchor=[0, 0, 38], detail=70, view=[0, -3, 17, 19.75, 55, 64])

W, D = 18.14, 13.3          # brick front and depth of its east wall
TERRACE, DECK, ROOF = 26.1, 29.75, 33.2
FLOORS = [5.05, 8.5, 12.05, 15.55, 19.05, 22.55, 26.0]

BRICK = brick("9f6756")
STEEL = metal("34373d")
FRAME = metal("24272c")
CHANNEL = "c3cfcc"
SEAM = "8f9d9c"
PANE = glass("4d5f6c")
FROST = "a9bcb8"
PAVING = "cfc5b2"
GRAVEL = "aaa497"
CAP = "7e8482"
TAN = "bfb29a"
SHRUB = "66704c"

# Each upper storey as seen from the street, west to east.
# W is a broad divided window, N a slim one, P a pair of slim ones.
RHYTHM = ["PNPNPNP", "WWNWNNW", "WNWNWNW", "WWNWNNW", "WNWNWNW", "PPNPNNP"]
WIDTH = dict(W=1.78, N=.72, P=1.5)


def P(*points):
    return [(u-9, v-9) for u, v in points]


def block(m, u0, v0, u1, v1, z, top, tint, cap=None, bottom=False):
    m.prism(P((u0, v0), (u1, v0), (u1, v1), (u0, v1)), z, top, tint, cap, bottom=bottom)


def side(m, a, b):
    return m.wall(*P(a, b))


def lit_room(floor, bay, facade=0):
    return (floor*7 + bay*5 + floor*bay*3 + facade*11) % 13 in (1, 6)


def street_front(m):
    wall = side(m, (0, 0), (W, 0))
    left, right = .95, W-.95
    for i, bays in enumerate(RHYTHM):
        low, high = FLOORS[i]+.3, FLOORS[i+1]-.12
        wall.panel(W/2, low, right-left, high-low, FRAME, .04)
        glazing = (right-left-.16-sum(WIDTH[b] for b in bays))/6
        s = left+.08
        for j, kind in enumerate(bays):
            w = WIDTH[kind]
            on = lit_room(i, j)
            tint = window("8d8069") if on else PANE
            if kind == "P":
                for x in (s+w*.25, s+w*.75):
                    wall.panel(x, low+.1, w*.5-.14, high-low-.2, tint, .1)
            else:
                wall.panel(s+w/2, low+.1, w-.14, high-low-.2, tint, .1)
            if m.detail:
                wall.panel(s+w/2, low+.78, w-.1, .08, FRAME, .15)
                if kind == "W":
                    wall.panel(s+w*.56, low+.86, .07, high-low-.96, FRAME, .15)
            s += w
            if j < 6:
                # Ribs and planks share one plane, so they cannot shimmer.
                if m.detail:
                    plank = (glazing-.06)/4
                    for k in range(4):
                        x = s+.03+k*plank
                        wall.panel(x+plank/2-.02, low, plank-.04, high-low, CHANNEL, .1)
                        if k < 3:
                            wall.panel(x+plank-.02, low, .04, high-low, SEAM, .1)
                else:
                    wall.panel(s+glazing/2, low, glazing-.06, high-low, CHANNEL, .1)
                s += glazing
    # Steel channels run past the glass and die into the brick piers.
    for i, z in enumerate(FLOORS[1:-1]):
        deep = .46 if i == 0 else .3
        wall.box(W/2, z-.12, W-.7, .3, deep-.02, STEEL, .15)
        if m.detail:
            for h in (z-.15, z+deep-.17):
                wall.box(W/2, h, W-.7, .44, .07, FRAME, .22)
    # Tall plain fascia under the terrace.
    wall.box(W/2, 25.88, W-.1, .34, 1.02, STEEL, .15)
    if m.detail:
        wall.box(W/2, 26.9, W, .5, .08, FRAME, .15)


def garage_door(m, wall, s, w, panes):
    wall.panel(s, 0, w, 2.55, FRAME, .1)
    wall.panel(s, 2.68, w, .72, FROST, .1)
    if not m.detail:
        if panes:
            wall.panel(s, .62, w-.24, 1.75, FROST, .16)
        return
    wall.panel(s, 2.68, .08, .72, FRAME, .15)
    if panes:
        for i in range(4):
            for j in range(4):
                wall.panel(s-w/2+(j+.5)*w/4, .62+i*.46, w/4-.13, .36, FROST, .16)
    else:
        for i in range(1, 5):
            wall.panel(s, i*.5, w-.12, .035, "565a60", .16)


def ground_floor(m):
    wall = side(m, (0, 0), (W, 0))
    wall.panel(W/2, -.5, W-1.7, 4.2, STEEL, .04)
    # West to east: shopfront glazing, private door, lobby, garage, service door, garage, door.
    wall.panel(2.15, .1, 2.0, 2.45, PANE, .1)
    wall.panel(2.15, 2.68, 2.0, .72, FROST, .1)
    wall.panel(4.35, .1, 1.2, 2.45, PANE, .1)
    wall.panel(4.35, 2.68, 1.2, .72, warm("bda679"), .1)
    wall.panel(6.35, .1, 1.75, 2.45, warm("a38c65"), .1)
    wall.panel(6.35, 2.68, 1.75, .72, warm("bda679"), .1)
    garage_door(m, wall, 9.05, 2.75, True)
    wall.panel(11.3, .55, .85, 2.0, FROST, .1)
    garage_door(m, wall, 13.65, 3.1, True)
    wall.panel(16.35, .55, 1.0, 1.95, FROST, .1)
    if m.detail:
        for s, w in ((2.15, 2.0), (4.35, 1.2), (6.35, 1.75)):
            wall.panel(s+w*.08, .1, .09, 2.45, FRAME, .16)
        for i in range(5):
            wall.panel(11.3, 2.74+i*.14, .85, .055, "555a60", .1)
        for s in (3.45, 5.2, 7.45, 10.65, 11.9, 15.45):
            wall.box(s, 0, .26, .26, 3.55, STEEL, .13)
    # Two-part steel spandrel, glass marquee and its hangers.
    wall.box(W/2, 3.6, W-1.6, .24, 1.62, STEEL, .12)
    if m.detail:
        for z in (3.6, 4.32, 5.16):
            wall.box(W/2, z, W-1.6, .4, .08, FRAME, .2)
    # Opaque pale glass keeps the thin canopy cheap at every distance.
    m.box(0, -.95-9, 3.5, W-1.5, 1.5, .07, "86a49f")
    if m.detail:
        for i in range(8):
            s = 1.35+i*(W-2.7)/7
            wall.box(s, 3.34, .12, 1.45, .13, FRAME, .95)
            wall.box(s, 3.68, .1, .2, 1.45, FRAME, .34)
            m.beam(wall.pt(s, 4.85, .4), wall.pt(s, 3.6, 1.45), .035, FRAME, 4)


def west_garage(m):
    # One storey fills the gap between the brick wall and 9 Leonard Street.
    ring = P((-5.25, .15), (0, .15), (0, 9.5), (3, 9.5), (3, 14.4), (-5.25, 14.4))
    m.prism(ring, -.5, 4.85, STEEL, PAVING)
    wall = side(m, (-5.25, .15), (0, .15))
    garage_door(m, wall, 2.75, 3.7, False)
    wall.box(2.62, 3.55, 5.2, .24, 1.5, STEEL, .12)
    if m.detail:
        for z in (3.55, 4.25, 5.0):
            wall.box(2.62, z, 5.2, .38, .08, FRAME, .19)
        for z in (5.5, 5.95):
            m.beam(wall.pt(.15, z, .05), wall.pt(5.1, z, .05), .03, FRAME, 4)
        for i in range(14):
            s = .15+i*4.95/13
            m.beam(wall.pt(s, 5.08, .05), wall.pt(s, 5.95, .05), .018, FRAME, 3)


def parapet(m, a, b, z, h=.85, tint=BRICK, thick=.28):
    """Low wall on the inner side of a counterclockwise edge."""
    wall = side(m, a, b)
    wall.box(wall.length/2, z, wall.length, thick, h, tint, -thick/2, CAP)


def punched(m, wall, s, z, w, h, on=False):
    if m.detail:
        wall.panel(s, z-.08, w+.16, h+.16, FRAME, .04)
    wall.panel(s, z, w, h, window("8d8069") if on else PANE, .09)


def side_walls(m):
    east = side(m, (W, 0), (W, D))
    for i, z in enumerate(FLOORS[3:-1]):
        punched(m, east, 1.95, z+.95, .85, 1.75, i == 1)
        if i < 2:
            punched(m, east, 8.6, z+1.1, .6, 1.5)
        punched(m, east, 12.2, z+1.1, .6, 1.5, i == 0)
    west = side(m, (0, 9.5), (0, 0))
    punched(m, west, 4.6, 20.1, .65, 1.6)
    punched(m, west, 4.4, 4.95, .9, 2.1)


def rear(m):
    # Unphotographed elevation: broad clear and translucent glazing in brick.
    faces = [((11.4, 18.3), (3, 18.3), 3, 5.05), ((W, D), (15, D), 1, 5.4)]
    for f, (a, b, bays, base) in enumerate(faces):
        wall = side(m, a, b)
        step = wall.length/bays
        for i, z in enumerate(FLOORS[:-1]):
            low = max(z, base)+.4
            for j in range(bays):
                s = (j+.5)*step
                h = FLOORS[i+1]-low-.45
                on = lit_room(i, j, f+1)
                if m.detail:
                    wall.panel(s, low-.09, step*.8+.18, h+.18, FRAME, .04)
                wall.panel(s-step*.14, low, step*.52, h, window("8d8069") if on else PANE, .09)
                wall.panel(s+step*.27, low, step*.26, h, CHANNEL, .09)
    wall = side(m, (15, 15), (11.4, 15))
    for i in range(5):
        low = max(FLOORS[i], 5.4)+.4
        punched(m, wall, 1.8, low, 2.3, FLOORS[i+1]-low-(1.05 if i == 4 else .45), i == 3)


def penthouse(m):
    # Brick returns flank the recessed eighth storey.
    block(m, 0, 3, 3, 7.4, TERRACE, DECK, BRICK, PAVING)
    block(m, 11.4, 4, W, 11, TERRACE, DECK, BRICK, PAVING)
    ring = P((3, 2), (8.9, 2), (8.9, 4), (11.4, 4), (11.4, 15.5), (3, 15.5))
    m.prism(ring, TERRACE, ROOF, metal("737b7c"), PAVING)
    # Two-storey glass front with a pale transom band.
    for k, (a, b, n) in enumerate((((3, 2), (8.9, 2), 7), ((8.9, 2), (8.9, 4), 2), ((3, 3), (3, 2), 1))):
        wall = side(m, a, b)
        L = wall.length
        wall.panel(L/2, TERRACE+.05, L, ROOF-TERRACE-.05, FRAME, .04)
        step = L/n
        for i in range(n):
            s = (i+.5)*step
            on = k == 0 and i in (2, 3)
            wall.panel(s, TERRACE+.15, step-.12, 2.85, window("9d9788") if on else glass("728896"), .1)
            wall.panel(s, 29.2, step-.12, 2.75, glass("8295a5"), .1)
            wall.panel(s, 32.05, step-.12, 1.0, glass("9dbab8"), .1)
    # Eighth-storey windows facing the front terrace, and the set-back rear.
    wall = side(m, (11.4, 4), (W, 4))
    for i in range(3):
        punched(m, wall, 1.3+i*2.1, TERRACE+.1, 1.8, 2.6, i == 1)
    wall = side(m, (11.4, 15.5), (3, 15.5))
    for i in range(3):
        punched(m, wall, 1.45+i*2.75, TERRACE+.1, 2.2, 2.6, i == 2)
        punched(m, wall, 1.45+i*2.75, DECK+.15, 2.2, 2.5)
    wall = side(m, (11.4, 4), (11.4, 11))
    punched(m, wall, 2.0, DECK+.1, 2.4, 2.4)
    punched(m, wall, 5.1, DECK+.1, 2.4, 2.4, True)

    # Survey roof bulkheads step from 36.0 to 36.3 m. Tank room above.
    block(m, 5, 3.9, 8, 8, ROOF, 36.0, TAN, GRAVEL)
    block(m, 5.5, 8, 11.4, 14.6, ROOF, 36.3, TAN, GRAVEL)
    block(m, 6.8, 11, 9.6, 13, 36.3, 37.8, TAN, "c9c2b3")
    for u in (8.75, 10.15):
        for v in (4.6, 6.2):
            block(m, u, v, u+1.0, v+1.15, ROOF, 34.9, "b8bbb7")
            if m.detail:
                m.column(u+.5-9, v+.57-9, 34.9, .39, .08, "3c4043", 10)

    # Brick upstands at the lot lines.
    for a, b, z, h in (((W, .1), (W, 4), TERRACE, .85), ((W, 4), (W, 11), DECK, .55),
                       ((W, 11), (W, D), TERRACE, .85), ((W-.28, D), (11.4, D), TERRACE, .85),
                       ((0, 3), (0, .1), TERRACE, .85), ((0, 7.4), (0, 3), DECK, .4),
                       ((0, 9.5), (0, 7.4), TERRACE, .85), ((3, 9.5), (.28, 9.5), TERRACE, .85),
                       ((3, 18.3), (3, 15.5), TERRACE, .95), ((11.4, 15.5), (11.4, 18.3), TERRACE, .95),
                       ((11.12, 18.3), (3.28, 18.3), TERRACE, .95)):
        parapet(m, a, b, z, h)
    # Hedges and clipped shrubs behind the fascia, as in the overhead photo.
    block(m, .5, .55, 8.2, 1.15, TERRACE, 27.25, SHRUB)
    block(m, 9.4, .55, 16.6, 1.15, TERRACE, 27.2, SHRUB)
    block(m, 15.6, 6.4, 17.0, 7.8, DECK, 30.35, "e2ded3")
    if m.detail:
        m.ellipsoid(11.6-9, 2.6-9, 26.75, .85, .75, .75, SHRUB, 8, 4)
        for u, v in ((17.3, 4.7), (17.3, 9.4)):
            block(m, u-.4, v-.4, u+.4, v+.4, DECK, 30.4, STEEL)
            m.ellipsoid(u-9, v-9, 31.6, .85, .85, 1.35, "758052", 7, 4)
        # Thin guards round the glass roof and front terrace.
        path = [(*p, 34.2) for p in P((11.3, 15.4), (3.1, 15.4), (3.1, 2.1), (8.8, 2.1), (8.8, 4.1), (11.3, 4.1))]
        m.rail(path, .03, FRAME, 4, True)
        for a, b in zip(path, path[1:]+path[:1]):
            n = max(1, round((abs(a[0]-b[0])+abs(a[1]-b[1]))/1.5))
            for i in range(n):
                x, y = a[0]+(b[0]-a[0])*i/n, a[1]+(b[1]-a[1])*i/n
                m.beam((x, y, ROOF), (x, y, 34.2), .025, FRAME, 3)


def build(m):
    # Seven full storeys, notched on the west behind the front rooms.
    m.prism(P((0, 0), (W, 0), (W, D), (11.4, D), (11.4, 18.3), (3, 18.3), (3, 9.5), (0, 9.5)),
            -.5, TERRACE, BRICK, PAVING)
    block(m, 11.4, D, 15, 15, 5.1, 22.1, BRICK, PAVING)
    # Single-storey rooms reach into the rear yard.
    m.prism(P((11.4, D), (W, D), (W, 17.6), (13.2, 17.6), (13.2, 20.7), (3, 20.7), (3, 18.3), (11.4, 18.3)),
            -.5, 4.95, BRICK, GRAVEL)
    west_garage(m)
    street_front(m)
    ground_floor(m)
    side_walls(m)
    rear(m)
    penthouse(m)
    for u in (4.35, 6.35):
        m.light(u-9, -1.1-9, 3.1, 3.2, "ffc98f")
