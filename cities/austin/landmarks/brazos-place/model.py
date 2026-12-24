"""Brazos Place, the former Commodore Perry Hotel · Austin, Texas."""
from art import clear_glass, glass, metal, pavers, rectangle, standing_seam, warm, window

PLACE = dict(name="Brazos Place", at=[-97.7409937, 30.2700383], angle=-18.5,
             group="building", order=94, view=[7, -6, 17, 19.12, 47, -52],
             detail=62, replace=[[0, 0, 5, 5]], anchor=[13, -17, 44])

# Heights below are metres above the municipal base (152.82 m NAVD88).
# The map's smoothed grade at the origin is 2.38 m higher.
GRADE = 2.38
FLOOR = 8.0
STOREY = 2.87

BRICK = "d2dde2"
INFILL = "7e9fb5"
BAND = "e9eff0"
BASE = "b4c0c7"
PANEL = "a5abae"
FRAME = "dbe2e3"
STEEL = metal("718793")
DECK = "506878"
DARK = glass("40515b")
SHOP = glass("36454d")
ROOMS = (window("77736a"), warm("8b8069"), window("697478"))


def level(k):
    """Balcony returns show the same 2.87 m rise in both wings."""
    return FLOOR+STOREY*k-GRADE


def pane(w, s, k, width, key, height=1.72, sill=.72):
    """A framed opening. The same rooms are occupied at both scales."""
    m = w.model
    z = level(k)+sill
    seed = (key*37+k*61+key*k*13) % 29
    paint = ROOMS[seed % 3] if seed < 6 else DARK
    if m.detail:
        w.panel(s, z-.09, width+.18, height+.18, FRAME, .07)
    w.panel(s, z, width, height, paint, .11)
    if m.detail:
        for j in range(1, max(2, round(width/.95))):
            w.panel(s-width/2+j*width/max(2, round(width/.95)), z, .07, height, FRAME, .14)


def infill(w, a, b, low, high):
    """A recessed-looking blue bay with pale bands at each floor line."""
    w.panel((a+b)/2, level(low)-.15, b-a, STOREY*(high-low)+.15, INFILL, .03)
    if w.model.detail:
        for k in range(low, high):
            w.panel((a+b)/2, level(k)-.1, b-a, .27, BAND, .055)


def balcony(w, s, k, width, depth=1.5):
    m = w.model
    z = level(k)
    w.box(s, z-.24, width, depth, .24, DECK, depth/2+.03)
    top = z+1.04
    w.box(s, top, width, .07, .07, STEEL, depth)
    if not m.detail:
        return
    for t in (s-width/2, s+width/2):
        w.box(t, top, .07, depth, .07, STEEL, depth/2)
        w.box(t, z, .07, .07, 1.05, STEEL, depth)
    n = round(width/.55)
    for j in range(1, n):
        w.panel(s-width/2+j*width/n, z, .05, 1.04, STEEL, depth)


def stack(w, s, width, low, high, key, door=3.1):
    for k in range(low, high):
        pane(w, s, k, door, key, 2.18, .08)
        balcony(w, s, k, width)


def column(w, s, low, high, width, key):
    for k in range(low, high):
        pane(w, s, k, width, key)


def parapet(m, points, z, height, paint=BRICK, thick=.28):
    """Upstand along the inside of an open counterclockwise roof edge."""
    for a, b in zip(points, points[1:]):
        w = m.wall(a, b)
        w.box(w.length/2, z, w.length, thick, height, paint, -thick/2, top=BAND)


def shopfront(w, s, sill, width, top, count, light=False):
    z = sill-GRADE
    w.panel(s, z, width, top-sill, warm("8d7b5d") if light else SHOP, .06)
    if w.model.detail:
        for j in range(count+1):
            w.panel(s-width/2+j*width/count, z, .11, top-sill, FRAME, .1)
        w.panel(s, z+(top-sill)*.42, width, .13, FRAME, .11)


def tower(m):
    roof = 37.0-GRADE
    plan = [(-1.45, -34.2), (24, -34.2), (24, -4.7), (6, -4.7), (6, -18), (-1.45, -18)]
    m.prism(plan, -4.4, roof, BRICK, pavers("c3b8a3"))
    south, east, _, court, _, west = m.walls(plan)
    parapet(m, [(-1.45, -18), (-1.45, -34.2), (24, -34.2), (24, -4.7)], roof, 1.05)
    # Eighth Street, with the wide central infill and one balcony stack.
    infill(south, 1.75, 3.95, 0, 10)
    infill(south, 5.2, 18.7, 0, 10)
    infill(south, 20.4, 22.75, 0, 10)
    column(south, 2.85, 0, 10, 1.65, 1)
    column(south, 21.55, 0, 10, 1.75, 2)
    column(south, 17.8, 0, 10, 1.2, 3)
    column(south, 15.75, 0, 10, 1.3, 4)
    column(south, 6.6, 3, 10, 1.05, 5)
    column(south, 8.65, 3, 10, 1.05, 6)
    column(south, 7.5, 0, 3, 3.55, 7)
    column(south, 12.35, 0, 3, 4.1, 8)
    stack(south, 12.45, 4.5, 3, 10, 9)
    south.box(16.75, 7.7-GRADE, .23, .22, 27.7, BAND, .12)
    # Three balcony stacks and paired narrow windows on Brazos Street.
    infill(east, 2.0, 4.1, 0, 10)
    column(east, 3.05, 0, 10, 1.7, 11)
    for j, (centre, wide) in enumerate(((7.85, 4.7), (14.55, 5.1), (25.1, 5.0))):
        infill(east, centre-2.7, centre+2.7, 0, 10)
        column(east, centre, 0, 3, 3.9, 12+j)
        stack(east, centre, wide, 3, 10, 16+j)
    infill(east, 18.35, 21.7, 0, 10)
    column(east, 19.2, 0, 10, 1.1, 20)
    column(east, 20.95, 0, 10, 1.1, 21)
    # Rear faces look onto the podium. Openings here are estimated.
    infill(west, 4.9, 11.0, 3, 10)
    stack(west, 7.65, 4.3, 3, 10, 24)
    column(west, 2.55, 3, 10, 1.4, 25)
    column(west, 13.6, 3, 10, 1.4, 26)
    for i, s in enumerate((2.5, 6.6, 10.7)):
        column(court, s, 3, 10, 1.6, 28+i)
    # Brick piers under a continuous thin canopy follow the rising sidewalk.
    south.panel(12.72, -3.6, 25.45, 8.9, BASE, .025)
    for i in range(6):
        shopfront(south, 3.35+i*3.85, 1.95+i*.26, 2.85, 7.1, 3, i in (1, 4))
    east.panel(14.75, -1.7, 29.5, 7.0, BASE, .025)
    for i in range(4):
        shopfront(east, 2.7+i*4.05, 3.55+i*.13, 3.05, 7.1, 2, i == 2)
    shopfront(east, 28.05, 4.55, 2.1, 7.1, 2)
    south.box(12.95, 7.25-GRADE, 26.9, 1.3, .48, PANEL, .6)
    east.box(9.4, 7.25-GRADE, 18.8, 1.3, .48, PANEL, .6)
    # Projecting entrance portal on Brazos.
    east.box(19.15, 1.8, .85, 1.95, 7.4, PANEL, .9)
    east.box(26.35, 1.8, .85, 1.95, 7.4, PANEL, .9)
    east.box(22.75, 8.05-GRADE, 6.35, 1.95, 1.15+GRADE, PANEL, .9)
    east.panel(22.75, 4.2-GRADE, 6.35, 3.85, warm("a38e69"), .08)
    if m.detail:
        for s in (19.7, 21.7, 23.8, 25.8):
            east.panel(s, 4.2-GRADE, .13, 3.85, FRAME, .13)
        m.light(*east.xy(22.75, 1.5), 7.6-GRADE, 5, "ffd09a")


def addition(m):
    """The later north wing steps down to 34 m beside the taller core."""
    high = 36.8-GRADE
    low = 34.1-GRADE
    core = [(4.6, -4.7), (24, -4.7), (24, 4.4), (18, 4.4), (18, 13), (4.6, 13)]
    end = [(18, 4.4), (24, 4.4), (24, 23.3), (4.6, 23.3), (4.6, 13), (18, 13)]
    m.prism(core, -2, high, BRICK, "d8d9d5")
    m.prism(end, -2, low, BRICK, "aaaead")
    east = m.wall((24, -4.7), (24, 23.3))
    west = m.wall((4.6, 23.3), (4.6, -4.7))
    north = m.wall((24, 23.3), (4.6, 23.3))
    parapet(m, [(24, -4.7), (24, 4.4)], high, .7)
    parapet(m, [(24, 4.4), (24, 23.3), (17, 23.3)], low, .95)
    parapet(m, [(9, 23.3), (4.6, 23.3), (4.6, 13)], low, .95)
    # Broad blue bays break into pale piers above the plain lower storeys.
    infill(east, .5, 5.6, 2, 10)
    infill(east, 6.1, 13.4, 2, 9)
    infill(east, 14.7, 19.9, 2, 9)
    infill(east, 20.9, 27.7, 2, 9)
    for i, s in enumerate((1.5, 4.55)):
        column(east, s, 2, 10, 1.35, 31+i)
    for i, s in enumerate((15.85, 18.75)):
        column(east, s, 2, 9, 1.35, 33+i)
    east.box(3.0, 13.4-GRADE, .23, .22, 22.6, BAND, .12)
    east.box(17.3, 13.4-GRADE, .23, .22, 20.5, BAND, .12)
    column(east, 9.7, 2, 3, 4.4, 35)
    column(east, 24.4, 2, 3, 4.4, 36)
    stack(east, 9.7, 6.4, 3, 9, 37, 3.9)
    stack(east, 24.4, 6.2, 3, 9, 38, 3.9)
    # Grey street level, with a slim canopy and broad shop openings.
    east.panel(14, 1.2, 28, 9.6, BASE, .025)
    east.box(14.1, 13.18-GRADE, 27.8, .5, .34, PANEL, .2)
    for i in range(5):
        shopfront(east, 3.2+i*5.35, 4.75+i*.1, 4.15, 7.7, 3, i in (0, 3))
    east.box(14.1, 7.95-GRADE, 27.8, 1.3, .4, PANEL, .6)
    for s, key in ((3.2, 41), (18.1, 42)):
        infill(west, s-2.8, s+2.8, 4, 9)
        stack(west, s, 5.6, 4, 9, key, 3.4)
    for i, s in enumerate((8.3, 12.3, 23.5)):
        column(west, s, 4, 9, 1.5, 43+i)
    for i, s in enumerate((2.2, 5.0, 17.4)):
        column(north, s, 3, 9, 1.35, 47+i)
    # Closed stair shaft standing on the wedge roof.
    m.box(13, 25.05, 15.8-GRADE, 8, 3.5, 21.4, BRICK, top="c3cdd1", bottom=False)


def podium(m):
    """Low Eighth Street annex, courtyard roof and the north-west hall."""
    roof = 12.35-GRADE
    plan = [(-25.5, -33), (-1.45, -33), (-1.45, -18), (6, -18), (6, -6),
            (-.5, -6), (-.5, .2), (-25.5, .2)]
    m.prism(plan, -5.4, roof, PANEL, "8d9291")
    ground = m.wall((-25.5, -33), (-1.45, -33))
    for i in range(3):
        shopfront(ground, 3.2+i*5, .95+i*.12, 4.1, 4.15, 4, i == 1)
    # Upper floors project over the sidewalk, except above the east entry.
    m.box(-13.6, -34.0, 8.45-GRADE, 24.3, 2.05, 4.4, PANEL)
    m.box(-17.65, -34.0, 4.3-GRADE, 16.2, 2.05, 4.15, PANEL)
    face = m.wall((-25.75, -35.03), (-1.45, -35.03))
    for z, groups, entry in ((9.35, 6, 0), (5.35, 4, 1)):
        for i in range(groups):
            s = 2.15+i*4.0
            lit = (i*3+entry) % 5 == 1
            face.panel(s, z-GRADE, 3.65, 1.9, ROOMS[2] if lit else DARK, .05)
            if m.detail:
                for j in range(5):
                    face.panel(s-1.825+j*.9125, z-GRADE, .09, 1.9, FRAME, .09)
    if m.detail:
        for z in (4.95, 8.45, 11.55):
            face.panel(12.15 if z > 8 else 8.1, z-GRADE, 24.3 if z > 8 else 16.2, .07, "858d91", .04)
    ground.panel(20.1, 5.35-GRADE, 6.8, 1.9, DARK, .06)
    ground.panel(20.1, 1.25-GRADE, 5.6, 2.7, warm("9d8861"), .06)
    if m.detail:
        for j in range(5):
            ground.panel(17.6+j*1.25, 1.25-GRADE, .11, 2.7, FRAME, .1)
        m.light(-5.4, -34, 4-GRADE, 4.2, "ffd09a")
    parapet(m, [(-25.5, .2), (-25.5, -33)], roof, .45, PANEL)
    alley = m.wall((-25.5, .2), (-25.5, -33))
    for i in range(5):
        for z in (5.4, 9.2):
            alley.panel(4+i*6.2, z-GRADE, 1.9, 1.55, ROOMS[0] if (i, z) == (3, 9.2) else DARK, .05)
    # Glazed roof light, triangular ramp roof and paired cooling fans.
    m.box(-13.45, -11.55, roof, 6.1, 8.8, .75, FRAME, top=clear_glass("b9d5da"), bottom=False)
    if m.detail:
        for i in range(1, 4):
            m.box(-16.5+i*1.525, -11.55, roof+.75, .11, 8.8, .09, FRAME, bottom=False)
        for i in range(1, 5):
            m.box(-13.45, -15.95+i*1.76, roof+.75, 6.1, .11, .09, FRAME, bottom=False)
    m.prism([(-16.8, .15), (-6.3, -9.1), (-.5, -9.1), (-.5, .15)], roof, 14.15-GRADE, "b0b5b3")
    m.box(-4.25, -13.9, roof, 8.3, 8.7, 5.0, "8f999d", bottom=False)
    m.box(-3.95, -13.9, roof+5, 4.8, 7.3, 3.2, metal("84949b"), top="6d797e", bottom=False)
    for y in (-15.6, -12.2):
        m.column(-3.95, y, roof+8.2, 1.45, .55, "a9b5b8", 14, cap="43515a")
        if m.detail:
            for a in (0, 1.57):
                m.box(-3.95, y, roof+8.75, 2.6, .2, .07, "c3cbcc", a, bottom=False)
    # The hall roof rises gently east from the alley, measured by lidar.
    a, b, c, d = (-26.3, .2), (-.5, .2), (-.5, 22.9), (-26.3, 22.9)
    west, east = 18.05-GRADE, 19.55-GRADE
    heights = (west, east, east, west)
    corners = [(*p, z) for p, z in zip((a, b, c, d), heights)]
    for p, q in zip(corners, corners[1:]+corners[:1]):
        m.quad((*p[:2], -4.4), (*q[:2], -4.4), q, p, BASE)
    m.quad(*corners, "dcdedb")
    m.prism([(-.5, -6), (4.6, -6), (4.6, 23.3), (-.5, 23.3)], -3, 19.6-GRADE, BASE, "c2c7c6")
    hall = m.wall(c, d)
    for i in range(5):
        for z in (6.2, 10.4, 14.6):
            hall.panel(3.2+i*4.85, z-GRADE, 2.2, 1.5,
                       ROOMS[1] if (i*4+round(z)) % 11 == 3 else DARK, .05)
            if m.detail:
                hall.panel(3.2+i*4.85, z-GRADE, .08, 1.5, FRAME, .08)
    side = m.wall(d, a)
    for i in range(4):
        side.panel(3.5+i*5.1, 13.8-GRADE, 2.2, 1.4, DARK, .05)
    for y in (18.7, 15):
        m.box(-14.5, y, 18.7-GRADE, 1.5, 1.15, 1.1, "aeb7b8", bottom=False)


def wedge(m):
    """Tapering north extension following the diagonal property edge."""
    plan = [(5, 23.3), (23.4, 23.3), (23.4, 31), (11.2, 45.3), (10.9, 51.5), (5, 51.5)]
    roof = 16.1-GRADE
    m.prism(plan, -2.3, roof, BASE, standing_seam("aab2b3"))
    parapet(m, plan[1:]+plan[:1], roof, 1.2, BASE)
    _, east, diagonal, north, _, west = m.walls(plan)
    for w, n in ((east, 1), (diagonal, 4)):
        for i in range(n):
            s = w.length*(i+.5)/n
            shopfront(w, s, 5.15, w.length/n-1.1, 8.0, 3, w is diagonal and i == 1)
        if m.detail:
            for z in (8.6, 11.0, 13.4):
                w.panel(w.length/2, z-GRADE, w.length, .13, PANEL, .05)
    if m.detail:
        for w in (north, west):
            for z in (8.6, 11.0, 13.4):
                w.panel(w.length/2, z-GRADE, w.length, .13, PANEL, .05)


def rooftop(m):
    roof = 37-GRADE
    house = [(4, -29), (18.6, -29), (18.6, -4.7), (7.5, -4.7), (7.5, -24.8), (4, -24.8)]
    m.prism(house, roof-.3, 40.45-GRADE, BRICK, "999f9e")
    m.edge(house, 40.45-GRADE, .12, BAND, 4)
    # South and east penthouse windows open to the shared terrace.
    for w, n in ((m.wall(house[0], house[1]), 4), (m.wall(house[1], house[2]), 7)):
        for i in range(n):
            w.panel(w.length*(i+.5)/n, roof+.75, 1.65, 1.75,
                    ROOMS[1] if i in (1, 5) else DARK, .06)
    m.box(7.35, -21.3, roof, 10.3, 6.4, 43.25-37, BRICK, top="a8aeac", bottom=False)
    m.box(17.6, -.8, roof-.3, 5.2, 6.2, 44.9-36.7, BRICK, top="c9ccc8", bottom=False)
    m.box(16.6, -15.4, 40.45-GRADE, 2.1, 4.4, 1.5, metal("8f9da2"), bottom=False)
    # Compact condensers on the lower north roof.
    for x, y, w, d, h in ((13.8, 18.4, 4.2, 2.6, 1.7), (17.7, 16.8, 2.4, 2.4, 1.5),
                          (16.2, 21.3, 2.2, 1.6, 1.3)):
        m.box(x, y, 34.1-GRADE, w, d, h, metal("929fa3"), top="77858a", bottom=False)
    m.column(7.2, 18.4, 34.1-GRADE, .8, .55, "ddd8cb", 12)
    if m.detail:
        # Pale planters and paving squares along the terrace edge.
        for i in range(7):
            m.box(21.2, -31.8+i*3.65, roof, .9, .9, .5, "ded9cc", bottom=False)
        for i in range(5):
            m.box(1.2+i*3.7, -31.8, roof, .9, .9, .5, "ded9cc", bottom=False)


def build(m):
    podium(m)
    wedge(m)
    addition(m)
    tower(m)
    rooftop(m)
