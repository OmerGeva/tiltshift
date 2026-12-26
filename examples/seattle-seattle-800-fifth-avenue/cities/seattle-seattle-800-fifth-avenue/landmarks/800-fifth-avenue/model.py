"""800 Fifth Avenue, Seattle. Banded office tower, blank podium and raised garden.

+Y runs from Fifth toward Sixth Avenue. The tower's Cherry Street face is x = 0.
"""
from math import cos, sin, tau
from art import Wall, ashlar, edges, glass, metal, rectangle, warm


TOWER = [(-27.05, -32.25), (0, -32.25), (0, 32.25), (-27.05, 32.25),
         (-27.05, .05), (-35.05, .05), (-35.05, -22.9), (-27.05, -22.9)]
# The office floors stand over an open porch on Fifth Avenue.
LOBBY = [(-35.05, -22.9), (0, -22.9), (0, 32.25), (-27.05, 32.25), (-27.05, .05), (-35.05, .05)]
PODIUM = [(0, -23.6), (37, -23.6), (37, 38.6), (-14.4, 38.6), (-14.4, 32.25),
          (0, 32.25), (0, 13), (17.9, 13), (17.9, -13), (0, -13)]

PLACE = dict(name="800 Fifth Avenue", at=[-122.330265942, 47.60571974], angle=-58.35,
             group="attraction", view=[-4, 0, 74, 17.05, 60, 204], detail=54,
             replace=[TOWER, [(0, -23.6), (37, -23.6), (37, 38.6), (-14.4, 38.6), (-14.4, 32.25), (0, 32.25)]],
             lot=dict(ground=[-36.3, -38.4, 38.2, 39.8], surface="plaza"))

PANEL = metal("c2c7cb")
TRIM = metal("d0d4d6")
JOINT = metal("a4aab0")
SHADE = metal("7c838a")
GLASS = glass("2c3841")
MULLION = metal("424b52")
ROOF = ashlar("b7b3a8")
PODIUM_ROOF = ashlar("989990")
GRANITE = ashlar("a9a49b")
STEP = ashlar("b9b4aa")
PLANT = "5d7550"
STEEL = metal("8d9395")
DARK = metal("4a5054")
ROOM = [warm("67675f"), warm("5c6163"), warm("716b5c")]

FLOORS, SILL, PITCH, WINDOW = 36, 24.3, 3.81, 2.1
HEAD = SILL+(FLOORS-1)*PITCH+WINDOW
PORCH, ROOFTOP, RIM = 9.5, 161.3, 163.95
# Distance of each vertical pier from the start of its face.
PIERS = [(13.52,), tuple(9.21*i for i in range(1, 7)), (13.52,), (9.3, 18.5, 27.6), (), (11.2, 18.9), (), ()]


def inset(ring, by):
    """Offset a square-cornered outline inward, with an optional distance per edge."""
    n, out = len(ring), []
    by = by if isinstance(by, (list, tuple)) else [by]*n
    for i, (x, y) in enumerate(ring):
        for j in (i-1, i):
            (a, b), (c, d) = ring[j], ring[(j+1) % n]
            if abs(b-d) < 1e-6:
                y = b+by[j]*(1 if c > a else -1)
            else:
                x = a-by[j]*(1 if d > b else -1)
        out.append((x, y))
    return out


def ledge(m, outer, inner, z, tint, up=True):
    for (a, b), (c, d) in zip(edges(outer), edges(inner)):
        q = [(*a, z), (*b, z), (*d, z), (*c, z)]
        m.quad(*(q if up else q[::-1]), tint)


def inward(m, ring, z, top, tint):
    for a, b in edges(ring):
        if a != b:
            m.quad((*b, z), (*a, z), (*a, top), (*b, top), tint)


def slab(m, x0, y0, x1, y1, z, h, tint, top=None):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, h, tint, top=top, bottom=False)


def offices(m):
    glazing = inset(TOWER, .38)
    m.sides(glazing, SILL-.1, glazing, HEAD+.1, GLASS)
    # Light panels between the continuous strips of windows.
    for f in range(FLOORS):
        z = SILL+f*PITCH+WINDOW
        top = SILL+(f+1)*PITCH if f < FLOORS-1 else RIM
        m.sides(TOWER, z, TOWER, top, PANEL)
        if f < FLOORS-1:
            ledge(m, TOWER, glazing, top, TRIM)
        if m.detail:
            ledge(m, TOWER, glazing, z, SHADE, False)
    for j, (a, b) in enumerate(edges(TOWER)):
        wall, back = Wall(m, a, b), Wall(m, *list(edges(glazing))[j])
        # Corner posts turn both ways. Concave corners need none.
        posts = [(s, 1.35) for s in PIERS[j]]
        if j not in (4, 7):
            posts.append((.62, 1.24))
        if j not in (3, 6):
            posts.append((wall.length-.62, 1.24))
        for s, w in posts:
            m.box(*wall.xy(s, -.15), SILL-.2, w, .4, HEAD-SILL+.4, PANEL, wall.angle, top=False, bottom=False)
        n = round(wall.length/1.525)
        if m.detail:
            for i in range(1, n):
                back.panel(back.length*i/n, SILL, .1, HEAD-SILL, MULLION, .1)
        rooms = max(2, round(wall.length/3.05))
        for f in range(FLOORS):
            for i in range(rooms):
                # Tenants keep a few neighboring rooms on, with most of each floor dark.
                tenant = (f*37+j*53+(i//3)*71+f*f*5) % 19
                seed = (f*29+i*43+j*17+f*i*7) % 31
                if not (seed < 2 or tenant < 3 and seed % 3 == 0):
                    continue
                s = back.length*(i+.5)/rooms
                if any(abs(s-p) < 1.9 for p, _ in posts):
                    continue
                back.panel(s, SILL+f*PITCH+.12, 2.7, WINDOW-.26, ROOM[(i+f+j) % 3], .05)


def base(m):
    m.sides(LOBBY, 0, LOBBY, PORCH, PANEL)
    m.sides(TOWER, PORCH, TOWER, SILL, PANEL)
    ledge(m, TOWER, inset(TOWER, .38), SILL, TRIM)
    m.quad((-27.05, -22.9, PORCH), (0, -22.9, PORCH), (0, -32.25, PORCH), (-27.05, -32.25, PORCH), TRIM)
    for x in (-25.9, -1.15):
        slab(m, x-1.15, -32.25, x+1.15, -30.3, 0, PORCH, PANEL, False)
    front = Wall(m, (-27.05, -22.9), (0, -22.9))
    front.panel(13.52, .25, 26.2, 8.8, GLASS, .06)
    for i in range(12):
        s = .75+2.13*(i+.5)
        if i in (1, 2, 5, 7, 8, 10):
            front.panel(s, .55, 1.86, (4.1, 6.2, 5.1)[i % 3], warm("9a7a55"), .12)
        if m.detail:
            front.box(s-1.06, .25, .13, .3, 8.8, DARK, .12, False)
    if m.detail:
        front.panel(13.52, 5.15, 26.2, .16, DARK, .2)
    m.light(-19, -27, 1.2, 13, "ffc98c")
    m.light(-6, -27, 1.2, 13, "ffc98c")
    # A dark recess over the porch, then two window strips on the Columbia return.
    Wall(m, TOWER[0], TOWER[1]).panel(13.52, 11.5, 23.4, 2.45, SHADE, .07)
    side = Wall(m, TOWER[7], TOWER[0])
    for z, h in ((16.5, 2.9), (20.5, 2.6)):
        side.panel(3.95, z, 7.7, h, GLASS, .07)
        if m.detail:
            for i in range(1, 5):
                side.panel(.1+1.54*i, z, .1, h, MULLION, .12)
    if m.detail:
        for j, (a, b) in enumerate(edges(TOWER)):
            wall = Wall(m, a, b)
            if j == 1:
                continue
            for z in (4.7, 7.1, 9.5, 11.9, 14.3, 16.7, 19.1, 21.5):
                if j in (0, 7) and z < 10 or j == 7 and z > 15 or j == 0 and z < 14:
                    continue
                m.wire(wall.pt(14.5 if j == 2 else .05, z, .06), wall.pt(wall.length-.05, z, .06), .045, JOINT)
            for s in PIERS[j]:
                low = 14 if j == 0 else 0
                m.wire(wall.pt(s, low, .06), wall.pt(s, SILL, .06), .045, JOINT)


def rooftop(m):
    inner = inset(TOWER, .62)
    ledge(m, TOWER, inner, RIM, TRIM)
    inward(m, inner, ROOFTOP, RIM, PANEL)
    m.cap(inner, ROOFTOP, ROOF)
    # Plant house with an open well for four cooling towers.
    house = [(-22, -15.2), (-5.1, -15.2), (-5.1, 18.8), (-22, 18.8)]
    well = [(-13.1, -8.6), (-6, -8.6), (-6, 9.4), (-13.1, 9.4)]
    m.sides(house, ROOFTOP, house, 166.1, PANEL)
    m.cap(house, 166.1, ROOF, holes=[well])
    inward(m, well, ROOFTOP, 166.1, SHADE)
    m.cap(well, ROOFTOP+.05, DARK)
    for y in (-5.25, -1.95, 2.3, 5.6):
        slab(m, -12.4, y-1.5, -6.7, y+1.5, ROOFTOP, 4.35, STEEL, STEEL)
        for x in (-11, -8.1):
            m.column(x, y, 165.65, 1.12, .38, STEEL, 14 if m.detail else 4, cap=DARK)
            if m.detail:
                m.column(x, y, 166.03, .24, .08, STEEL, 6)
                for i in range(3):
                    c, s = cos(i*tau/6)*1.02, sin(i*tau/6)*1.02
                    m.beam((x-c, y-s, 166.07), (x+c, y+s, 166.07), .055, STEEL, 3)
    # Heights of the slender masts and window-cleaning arms come from single returns.
    for x, y, top in ((-3.7, 2.2, 170.5), (-4.5, 12.8, 170.4), (-4.4, 18, 170.5),
                      (-21.6, 18.1, 169.2), (-15.6, 20.4, 169), (-20.9, -15, 168.6), (-13.4, -15, 169.3)):
        m.beam((x, y, ROOFTOP), (x, y, top), .13, STEEL, 4)
        if top > 170:
            m.beam((x-.7, y-.8, top-.25), (x+.8, y+.8, top-.25), .16, STEEL, 4)
        elif m.detail:
            m.beam((x-.6, y, top-.5), (x+.6, y, top-.5), .08, STEEL, 4)
            for u in (-.6, .6):
                m.box(x+u, y, top-1.7, .22, .22, 1.6, TRIM)
    # Satellite dish on the Fifth Avenue side.
    x, y = -12.7, -23.6
    m.beam((x, y, ROOFTOP), (x, y, 163.5), .16, DARK, 5)
    n = 14 if m.detail else 7
    tilt = .66
    rim, hub = [], (x+.2, y-.2, 163.35)
    for i in range(n):
        u, v = 1.75*cos(i*tau/n), 1.75*sin(i*tau/n)
        # The bowl leans toward the south.
        w = v*sin(tilt)
        rim.append((x+u*.8-v*.6*cos(tilt)+.35, y-u*.6-v*.8*cos(tilt)-.45, 163.95+w))
    for i in range(n):
        a, b = rim[i], rim[(i+1) % n]
        m.tri(hub, a, b, TRIM)
        m.tri(hub, b, a, TRIM)
    # Open antenna frame near Sixth Avenue and two condensers beside the plant house.
    for u in (-1.1, 1.1):
        m.beam((-12.7+u, 28.6, ROOFTOP), (-12.7+u, 28.6, 166.8), .1, STEEL, 4)
        m.beam((-12.7+u, 28.6, 166), (-12.7+u, 30.4, ROOFTOP), .08, STEEL, 4)
    m.beam((-13.9, 28.6, 165.8), (-11.5, 28.6, 165.8), .1, STEEL, 4)
    if m.detail:
        for x in (-10, -7.5):
            slab(m, x-.9, -17.4, x+.9, -15.8, ROOFTOP, .95, TRIM, STEEL)
        track = [(-20.2, -13.4), (-14.4, -13.4), (-14.4, 11.3), (-6.6, 11.3), (-6.6, 17), (-20.2, 17)]
        for a, b in edges(track):
            w = Wall(m, a, b)
            w.box(w.length/2, 166.1, w.length, .2, .16, STEEL)


def podium(m):
    # Omit surfaces against the tower.
    hidden = {5, 9}
    thick = [0 if i in hidden or i == 4 else .5 for i in range(len(PODIUM))]
    inner = inset(PODIUM, thick)
    walls = []
    for i, ((a, b), (c, d)) in enumerate(zip(edges(PODIUM), edges(inner))):
        if i in hidden or i == 4:
            continue
        wall = Wall(m, a, b)
        walls.append((i, wall))
        m.quad((*a, 0), (*b, 0), (*b, 23.9), (*a, 23.9), PANEL)
        m.quad((*a, 23.9), (*b, 23.9), (*d, 23.9), (*c, 23.9), TRIM)
        m.quad((*d, 22.9), (*c, 22.9), (*c, 23.9), (*d, 23.9), PANEL)
    m.cap(inner, 22.9, PODIUM_ROOF)
    for x, y, w, d, h in ((31.5, 15.4, 3.6, 2.4, 1), (9.2, 20.3, 2.9, 2.9, .85)):
        m.box(x, y, 22.9, w, d, h, TRIM, bottom=False)
        if m.detail:
            m.box(x, y, 22.9+h, w-.5, d-.5, .06, GLASS, bottom=False)
    if m.detail:
        for y in (-17.5, -15.6, -6.2, -4.3, -1.5, .4, 5.3, 22.5):
            m.box(29.4, y, 22.9, 1.35, 1.35, .22, TRIM, bottom=False)
        for i, wall in walls:
            low = 3.2 if i in (0, 6, 7, 8) else 0
            for k in range(1, 10):
                z = 2.4*k
                if i in (0, 6, 7, 8) and z < 8.8:
                    continue
                m.wire(wall.pt(.05, z, .06), wall.pt(wall.length-.05, z, .06), .045, JOINT)
            n = max(1, round(wall.length/9.2))
            for k in range(1, n):
                m.wire(wall.pt(wall.length*k/n, low, .06), wall.pt(wall.length*k/n, 23.7, .06), .045, JOINT)
    # Two garage entrances on Cherry Street.
    cherry = Wall(m, PODIUM[1], PODIUM[2])
    for s in (14.6, 24.5):
        cherry.panel(s, 0, 5.4, 3.7, DARK, .07)
        if m.detail:
            cherry.box(s, 3.7, 6, .5, .35, SHADE, .2)
            cherry.panel(s, .08, 4.8, 2.7, glass("262c30"), .13)
        m.light(*cherry.xy(s, 1), 2.8, 5, "ffe0b8")
    # Glazed rooms look onto the raised terrace and garden.
    for i, wall in walls:
        if i not in (0, 6, 7, 8):
            continue
        wide = min(wall.length-1.4, 29)
        mid = 1+wide/2 if i == 0 else wall.length/2
        wall.panel(mid, 3.35, wide, 4.6, GLASS, .07)
        n = round(wide/2.3)
        for k in range(n):
            s = mid+wide*((k+.5)/n-.5)
            if (k*5+i*3) % 7 < 2:
                wall.panel(s, 3.6, wide/n-.3, 2.9, warm("8a7356"), .12)
            if m.detail and k:
                wall.box(s-wide/n/2, 3.35, .13, .26, 4.6, DARK, .12, False)
        if m.detail:
            wall.box(mid, 7.95, wide+.4, .5, .3, SHADE, .18)


def garden(m):
    # Courtyard, 3.2 m above Fifth Avenue.
    slab(m, 0, -13, 17.9, 13, 2.6, .6, STEP)
    slab(m, 1.2, -4.8, 8.4, 5.2, 3.2, .5, GRANITE, PLANT)
    slab(m, 14.2, -9.5, 16.4, 9.5, 3.2, .5, GRANITE, PLANT)
    for x, y, h, kind in ((4.7, 1.3, 4.6, "cherry"), (3.3, -3.1, 3.2, ""), (15.3, -6.6, 3.8, ""),
                          (15.3, 0, 3.4, ""), (15.3, 6.6, 3.8, "")):
        m.tree(x, y, 3.7, h, kind)
    m.light(10.7, 0, 3.8, 11, "ffd09a")
    # Two broad flights rise beside the porch to the terrace.
    slab(m, 0, -28, 8, -23.6, 0, 3.2, STEP)
    slab(m, 0, -32.6, 8, -28, 0, 1.5, STEP)
    for low, edge, n, rise in ((0, -32.6, 8, 1.5), (1.5, -28, 9, 1.7)):
        if m.detail:
            for k in range(1, n):
                slab(m, .2, edge-.31*(n-k), 7.8, edge-.31*(n-k-1), low, rise*k/n, STEP)
        else:
            y = edge-.31*(n-1)
            m.quad((.2, y, low), (7.8, y, low), (7.8, edge, low+rise), (.2, edge, low+rise), STEP)
            m.tri((7.8, y, low), (7.8, edge, low), (7.8, edge, low+rise), STEP)
            m.tri((.2, y, low), (.2, edge, low+rise), (.2, edge, low), STEP)
    slab(m, 8, -34.4, 29.2, -23.6, 0, 3.2, GRANITE, STEP)
    slab(m, 8.6, -34, 18.8, -32.2, 3.2, .55, GRANITE, PLANT)
    for x in (10.6, 13.9, 17.2):
        m.tree(x, -33.1, 3.7, 4.2)
    # Entry pavilion added after the elevation survey. Its height is estimated.
    slab(m, 20, -34, 28.8, -24, 3.2, 4.3, GLASS, False)
    m.box(24.3, -30.1, 7.5, 9.6, 13, .65, DARK, top=STEEL)
    for a, b in edges(rectangle(24.4, -29, 8.8, 10)):
        wall = Wall(m, a, b)
        n = 4
        for k in range(n):
            s = wall.length*(k+.5)/n
            if k in (1, 2) and wall.length > 9 or k == 2:
                wall.panel(s, 3.5, wall.length/n-.3, 3.1, warm("927754"), .05)
            if m.detail:
                wall.box(s-wall.length/n/2, 3.2, .14, .2, 4.3, DARK, .06, False)
    m.light(24.4, -35.4, 3.8, 9, "ffcf96")
    # Cherry Street corner, with narrow stairs beside a planted bed.
    if m.detail:
        for k in range(10):
            slab(m, 29.2, -34.2+k*.55, 31.6, -34.2+(k+1)*.55, 0, .32*(k+1), STEP)
    else:
        m.quad((29.2, -34.2, 0), (31.6, -34.2, 0), (31.6, -28.7, 3.2), (29.2, -28.7, 3.2), STEP)
    slab(m, 29.2, -28.7, 31.6, -23.6, 0, 3.2, STEP)
    slab(m, 31.6, -35, 37, -23.6, 0, 1.25, GRANITE, PLANT)
    for x, y, h in ((34.4, -32.6, 7.2), (34.1, -28.2, 6.6)):
        m.tree(x, y, 1.25, h)


def corner(m):
    # Stepped granite beds at Columbia Street, then the framed light well uphill.
    for x0, y0, x1, y1, h in ((-34.6, -31.6, -29.2, -27.9, .75), (-34.6, -27.4, -30, -23.7, 1.55)):
        slab(m, x0, y0, x1, y1, 0, h, GRANITE, GRANITE)
        slab(m, x0+.4, y0+.4, x1-.4, y1-.4, h, .08, PLANT)
    for x, y, z, h in ((-32.8, -29.7, .8, 4.8), (-30.6, -29.8, .8, 4.3), (-32.5, -25.5, 1.6, 4.9)):
        m.tree(x, y, z, h, "cherry")
    outer = [(-34.6, 7), (-27.05, 7), (-27.05, 30.5), (-34.6, 30.5)]
    hole = inset(outer, [.4, 0, .4, .4])
    m.sides(outer, 0, outer, 1.2, PANEL)
    ledge(m, outer, hole, 1.2, TRIM)
    inward(m, hole, .35, 1.2, SHADE)
    m.cap(hole, .35, DARK)
    for k in (1, 2, 3, 4, 5) if m.detail else (2, 4):
        y = 7+23.5*k/6
        slab(m, -34.4, y-.22, -27.05, y+.22, .85, .35, PANEL)


def build(m):
    base(m)
    offices(m)
    rooftop(m)
    podium(m)
    garden(m)
    corner(m)
