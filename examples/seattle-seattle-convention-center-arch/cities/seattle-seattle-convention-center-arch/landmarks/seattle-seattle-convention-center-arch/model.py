"""Seattle Convention Center, Arch building, 705 Pike Street.

The 1988 hall over Interstate 5, the 2001 glass vault across Pike Street with
its exhibit bridge, and the truck bridge farther east. +X runs up Pike Street,
+Y toward Pine Street. The office tower at 7th and Pike, the former Eagles
Auditorium and the hotel block north of Pike are separate buildings.
"""
from math import cos, sin, pi, tau
from art import (clear_glass, edges, glass, leaf, metal, standing_seam, warm,
                 washed, window)

FOOTPRINT = [
    (-95.2, -68.2), (-81, -68.2), (-81, -92), (-63.4, -92), (-55, -84.4), (-50, -76),
    (-25, -79), (-14.6, -88.4), (-5, -93.6), (13.2, -93.6), (24.2, -88.8), (39.2, -81.2),
    (45.2, -76.2), (45.2, -63), (51, -50), (52.2, -42.2), (60, -42), (66, -36), (76, -30),
    (76, 36.8), (-130.8, 36.8), (-127.4, 21.5), (-120.2, 21.5), (-120.2, 25.7),
    (-77.5, 20.9), (-77.5, -15.4), (-95.2, -15.4)]
GROUND = [
    (-96, -69.2), (-82, -69.2), (-82, -93), (-63, -93), (-54.2, -85), (-49.4, -77),
    (-25.4, -80), (-15.2, -89.2), (-5.4, -94.6), (13.5, -94.6), (24.7, -89.7), (39.8, -82),
    (46.2, -76.8), (46.2, -62.8), (51.9, -50.2), (53, -43.2), (60.4, -43), (66.5, -37), (77, -30.7),
    (77, 37.6), (-131.8, 37.6), (-128.2, 20.7), (-119.4, 20.7), (-119.4, 24.7),
    (-78.3, 20.1), (-78.3, -14.6), (-96, -14.6)]

PLACE = dict(name="Seattle Convention Center Arch", at=[-122.3314, 47.6119], angle=31.6,
             group="attraction", view=[-52, 14, 16, 17.55, 57, 84], detail=150,
             anchor=[-92, 51.6, 42], replace=[FOOTPRINT],
             lot=dict(ground=GROUND, surface="plaza"))

CONCRETE = "bdb6a7"
PANEL = "cfc8b9"
BOARD = "a39e92"
SHADE = "8d897f"
CAP = "d9d4c8"
GRAVEL = "8d8d82"
LIGHT_ROOF = "aaa898"
WHITE = "d6dad4"
FRAME = "bcc6c0"
DARK = glass("34474a")
TEAL = glass("4d8f86")
CUBE = glass("65998a")
CUBE_ROOF = "d3dbd2"
PANE = clear_glass("74bdb2")
BRONZE = metal("5d6764")
HEDGE = [leaf("4d6b3a"), leaf("5d7a42"), leaf("43603a"), leaf("6b7f45")]
GLOW = "ffd49a"

HALL, HIGH, OFFICE = 38.1, 41.8, 43.7
LEDGE = 27.4
YC, HALF, SPRING, RISE = 51.6, 14.7, 28.1, 11.7     # vault section
ARCH = [-129.3+9.144*i for i in range(9)]           # nine arches, 30 feet apart
BRIDGE = (-87.2, -59.8)
DECK = 21.0


def box(m, x0, y0, x1, y1, z0, z1, tint, top=None, bottom=False):
    m.box((x0+x1)/2, (y0+y1)/2, z0, x1-x0, y1-y0, z1-z0, tint, top=top, bottom=bottom)


def noise(i, j=0):
    return ((i*73 + j*151 + i*j*17) % 97)/97


def vault_point(t, grow=0.):
    return YC-(HALF+grow)*cos(t), SPRING+(RISE+grow)*sin(t)


def both(m, a, b, c, d, tint):
    m.quad(a, b, c, d, tint)
    m.quad(d, c, b, a, tint)


def vault(m):
    n = 16 if m.detail else 12
    west, east = ARCH[0]-.5, ARCH[-1]+.5
    section = [vault_point(pi*i/n) for i in range(n+1)]
    for (y0, z0), (y1, z1) in zip(section, section[1:]):
        m.quad((west, y1, z1), (west, y0, z0), (east, y0, z0), (east, y1, z1), PANE)
    # Built-up steel arches. The end pair stands a little proud.
    for k, x in enumerate(ARCH):
        path = [(x, *vault_point(pi*i/n, .3 if k in (0, 8) else .05)) for i in range(n+1)]
        if m.detail or k % 2 == 0:
            m.rail(path, .42 if k in (0, 8) else .3, WHITE, 4)
        if m.detail:
            hub = (x, YC, SPRING+3.4)
            for i in (0, 3, 6, 10, 13, 16):
                m.wire(path[i], hub, .05, WHITE)
            m.column(x, YC, hub[2]-.25, .4, .5, WHITE, 8)
            if k < 8:
                half = x+4.572
                rib = [(half, *vault_point(pi*i/n, .06)) for i in range(n+1)]
                for a, b in zip(rib, rib[1:]):
                    m.wire(a, b, .13, WHITE)
    # Pipes between the arches, then the fine glazing bars.
    for i in ((2, 5, 8, 11, 14) if m.detail else (3, 6, 9)):
        y, z = vault_point(pi*i/n, .05)
        m.beam((west, y, z), (east, y, z), .2, WHITE, 4)
    if m.detail:
        for i in range(1, n):
            if i not in (2, 5, 8, 11, 14):
                y, z = vault_point(pi*i/n, .06)
                m.wire((west, y, z), (east, y, z), .055, FRAME)
    # Edge girders. The north one meets the block across the street.
    for y in (YC-HALF, YC+HALF-.1):
        m.box((west+east)/2, y, SPRING-.75, east-west, .8, .9, WHITE)


def gable(m, x, out):
    """Teal glass end wall of the exhibit bridge with its elliptical frame."""
    n = 16 if m.detail else 12
    low = DECK+.8
    pts = [vault_point(pi*i/n, -.25) for i in range(n+1)]
    for (y0, z0), (y1, z1) in zip(pts, pts[1:]):
        both(m, (x, y0, low), (x, y1, low), (x, y1, z1), (x, y0, z0), TEAL)
    face = x+out*.16
    ry, rz, zc = 13.1, 8.5, low+8.7
    k = 32 if m.detail else 16
    ring = [(face, YC+ry*cos(tau*i/k), zc+rz*sin(tau*i/k)) for i in range(k)]
    m.rail(ring, .24, WHITE, 4, True)
    for j in range(-3, 4) if m.detail else (0,):
        y = YC+j*3.7
        top = SPRING+(RISE-.3)*max(0, 1-((y-YC)/HALF)**2)**.5
        m.beam((face, y, low), (face, y, top), .13 if j else .2, WHITE, 4)
    if m.detail:
        for z in (24.6, 27.4, 30.2, 33, 35.8):
            r = 1 if z < SPRING else (1-((z-SPRING)/RISE)**2)**.5
            m.wire((face, YC-HALF*r+.3, z), (face, YC+HALF*r-.3, z), .07, WHITE)
    # A handful of occupied bays behind the glass.
    for y, z in ((-9.2, 22.5), (-1.8, 22.5), (5.6, 25), (9.3, 22.5)):
        p = [(x+out*.07, YC+y-1.5, z), (x+out*.07, YC+y+1.5, z),
             (x+out*.07, YC+y+1.5, z+1.9), (x+out*.07, YC+y-1.5, z+1.9)]
        m.quad(*(p if out > 0 else p[::-1]), warm("8fae95"))


def exhibit_bridge(m):
    x0, x1 = BRIDGE
    y0, y1 = 36.9, 66.3
    box(m, x0, y0, x1, y1, 18.9, DECK, SHADE, "777a76", True)
    for x, out in ((x0, -1), (x1, 1)):
        gable(m, x, out)
        # Blank sign band along the edge of the deck.
        box(m, min(x, x+out*.7), y0, max(x, x+out*.7), y1, 18.5, DECK+.8, CAP, bottom=True)
    if m.detail:
        for i in range(1, 8):
            x = x0+(x1-x0)*i/8
            box(m, x-.25, y0+.1, x+.25, y1-.1, 18.2, 18.9, CONCRETE, bottom=True)
    # Paired piers at each kerb.
    for x in (x0+1.6, x1-1.6):
        for y in (36.1, 65.4):
            box(m, x-.9, y-.8, x+.9, y+.8, 0, 18.6, PANEL)
    m.light((x0+x1)/2, YC, 25, 15, GLOW)
    m.light((x0+x1)/2, YC, 15.5, 11, GLOW)
    m.light(-108, YC, 30, 15, "ffe2b8")


def truck_bridge(m):
    x0, x1, y0, y1 = 0, 29.3, 36.7, 66.4
    box(m, x0, y0, x1, y1, 18, 19.3, CONCRETE, "a9a79d", True)
    for x in (x0+.25, x1-.25):
        box(m, x-.25, y0, x+.25, y1, 19.3, 20.6, CAP)
        n = 10 if m.detail else 6
        def chord(i):
            s = i/n*2-1
            return (x, y0+(y1-y0)*i/n, 13.2+3.9*(1-s*s))
        for i in range(n):
            a, b = chord(i), chord(i+1)
            m.beam(a, b, .3, WHITE, 4)
            if m.detail:
                top = (x, b[1] if i < n/2 else a[1], 18)
                m.beam(a if i < n/2 else b, top, .16, WHITE, 4)
                if 0 < i:
                    m.beam(a, (x, a[1], 18), .14, WHITE, 4)


def grid(m, wall, z0, z1, bay, storey, paint, seed, share=9):
    """Light frame and a few lit rooms on one glass wall."""
    if wall.length < 1.2:
        return
    n, levels = max(1, round(wall.length/bay)), max(1, round((z1-z0)/storey))
    step, rise = wall.length/n, (z1-z0)/levels
    for i in range(n):
        for j in range(levels):
            if step > 1.8 and (seed*7+i*5+j*11+i*j) % share == 0:
                wall.panel((i+.5)*step, z0+j*rise+.35, step*.8, rise*.62, warm("a7ad8b"), .06)
    if m.detail:
        for i in range(n+1):
            wall.panel(min(max(i*step, .09), wall.length-.09), z0, .18, z1-z0, paint, .1)
        for j in range(1, levels+1):
            wall.panel(wall.length/2, z0+j*rise-.24, wall.length, .24, paint, .11)
    else:
        wall.panel(wall.length/2, z1-.4, wall.length, .4, paint, .1)


def pike_lobby(m):
    """Glazed corner lobby under the vault's south edge, with raking columns."""
    ring = [(-128.4, 22), (-120.3, 22), (-120.3, 26), (-95.3, 23.2), (-95.3, 33.2), (-113, 32.6), (-129.4, 29.2)]
    m.prism(ring, 0, 26.5, DARK, cap=False)
    walls = m.walls(ring)
    for k in (4, 5, 6):
        wall = walls[k]
        grid(m, wall, 5.4, 26.5, 3.1, 5.3, FRAME, 3+k, 6)
        for z in (4.7, 10.2, 15.5, 20.8):
            wall.box(wall.length/2, z, wall.length, .5, .85, PANEL, .12)
        if m.detail:
            for s in range(int(wall.length/2.4)):
                wall.panel(1.6+s*2.4, .15, 1.9, 3.6, warm("a99b78") if s % 3 == 0 else BRONZE, .08)
    roof = [(-127.5, 21.6), (-120.3, 21.6), (-120.3, 25.8), (-95.3, 23), (-95.3, 36.7), (-130.6, 36.7)]
    m.prism(roof, 26.5, LEDGE, WHITE, cap=LIGHT_ROOF, bottom=True)
    for x in ARCH[:4]:
        m.beam((x, 32.2, 0), (x, 36.4, 26.8), .48, WHITE, 8 if m.detail else 5)
        m.beam((x+2.4, 34.2, 0), (x+.3, 36.2, 26.8), .4, WHITE, 8 if m.detail else 5)
        if m.detail:
            m.column(x, 36.5, 26.4, .75, 1.5, WHITE, 8)
    # The tube that carries the entrance sign, left blank.
    m.beam((-130.4, 36.2, 7.6), (-98.4, 36.2, 7.6), .3, WHITE, 6)
    m.light(-124, 35, 4, 9, GLOW)
    m.light(-108, 35, 4, 9, GLOW)


def hall(m):
    body = [(-95.2, -63.6), (37.6, -63.6), (37.6, -56.6), (44, -56.6), (44, 31.4), (-95.2, 31.4),
            (-95.2, 23), (-77.6, 21), (-77.6, -15.3), (-95.2, -15.3)]
    m.prism(body, 0, HALL, CONCRETE, cap=GRAVEL)
    # Upper wall over the Pike Street arcade, then the planted ledge.
    box(m, -95.2, 31.4, 44, 33.6, 14, HALL, PANEL, GRAVEL, True)
    box(m, -95.2, 33.6, 1, 36.8, 14, LEDGE, PANEL, BOARD, True)
    box(m, 1, 31.4, 76, 36.8, 0, 14, BOARD, False)
    box(m, 1, 33.6, 76, 36.8, 14, LEDGE, CONCRETE, BOARD)
    # Exhibition roof: high bay, lower strip behind a clerestory, office wing.
    box(m, -47.6, -13.2, 44, 14, HALL, HIGH, PANEL, GRAVEL)
    box(m, -47.6, 14, 44, 26.4, HALL, HIGH-1.3, PANEL, LIGHT_ROOF)
    box(m, -47, 14, 43.4, 15.1, HIGH-1.3, HIGH, "e4e7e3")
    wing = [(-77.6, -15.3), (-76, -15.3), (-76, -25), (-66, -25), (-66, -15.3), (-47.6, -15.3),
            (-47.6, 26.6), (-90, 26.6), (-90, 22.45), (-77.6, 21)]
    m.prism(wing, HALL, OFFICE, PANEL, cap=LIGHT_ROOF)
    box(m, -47.9, -15.3, -47.3, 26.6, OFFICE, OFFICE+.8, CAP)
    # Stair and lift heads.
    box(m, -95.2, -68.2, -79, -58, 0, 46.7, CONCRETE, LIGHT_ROOF)
    box(m, -56.4, -63.9, -48.4, -54.4, HALL, 46.7, PANEL, LIGHT_ROOF)
    box(m, 42.6, 15, 47, 25.6, 36.2, 49.9, CONCRETE, LIGHT_ROOF)
    box(m, 49.6, 14.8, 58.6, 20.6, 36.2, 42.2, PANEL, LIGHT_ROOF)

    north = m.wall((44, 33.6), (-95.2, 33.6))
    office = m.wall((-47.6, 26.6), (-90, 26.6))
    for i in range(14):
        lit = i in (2, 7, 8, 12)
        if m.detail or lit:
            office.panel(1.6+i*3, 40.2, 2.2, 1.9, window("8d8b74") if lit else DARK, .06)
    if m.detail:
        # Precast joints, roof hatches and vents.
        for i in range(1, 15):
            north.panel(i*9.28, LEDGE+.2, .16, HALL-LEDGE-.2, SHADE, .04)
        ledge = m.wall((76, 36.8), (-95.2, 36.8))
        for i in range(1, 19):
            ledge.panel(i*9.02, 14.2 if i > 8 else .2, .16, 13 if i > 8 else 27, SHADE, .04)
        ledge.panel(37.5, 13.9, 75, .3, SHADE, .05)
        ledge.panel(123, 20.3, 96, .3, SHADE, .05)
        for x, y in ((-54, -25), (-30, -42), (2, -35), (18, -48), (-8, -28), (31, -22)):
            box(m, x-.8, y-.8, x+.8, y+.8, HALL, HALL+.9, CAP)
        for x, y in ((-20, 2), (12, 6), (30, -6)):
            box(m, x-.7, y-.7, x+.7, y+.7, HIGH, HIGH+.8, CAP)
        for y in (-63.4, 31.2):
            box(m, -78, y-.2, 37.4, y+.2, HALL, HALL+.7, CAP)

    # Shops and doors set back behind the columns, west of the truck bridge.
    shop = m.wall((1, 31.4), (-95.2, 31.4))
    shop.panel(shop.length/2, .6, shop.length-1, 8.2, DARK, .06)
    for i in range(16):
        if i in (1, 4, 5, 9, 12, 14):
            shop.panel(3+i*6, 1, 4.2, 3.2, warm("b59c72"), .1)
        if m.detail:
            shop.panel(i*6+.3, .6, .35, 8.2, FRAME, .12)
    for i in range(10):
        x = -93.6+i*10.3
        box(m, x-.8, 34.9, x+.8, 36.5, 0, 14, PANEL)
    if m.detail:
        shop.box(shop.length/2, 5.1, shop.length-2, 1.7, .25, BRONZE, .9)
    for x in (-50, -30, -10):
        m.light(x, 34, 5, 8, GLOW)


def east_terraces(m):
    """Planted parking decks that step down beside the hall."""
    deck = [(44, -49.8), (50.6, -49.8), (52, -42), (60, -42), (60, -36), (66, -36), (66, -30),
            (76, -30), (76, 33.6), (44, 33.6)]
    m.prism(deck, 0, 35, CONCRETE, cap="b9b7ad")
    box(m, 47.4, -40, 63.4, 23, 35, 36.2, PANEL, "d8d7cf")
    for x0, x1 in ((44, 47), (63.6, 66.2)):
        box(m, x0, -38, x1, 14 if x0 < 50 else 26, 35, 37.6, BOARD)
        for i in range(10 if m.detail else 4):
            step = (50 if x0 < 50 else 62)/(10 if m.detail else 4)
            y = -37.4+i*step
            box(m, x0+.35, y, x1-.35, y+step-.5, 37.6, 38.5+1.1*noise(i, 3), HEDGE[i % 4])
    east = m.wall((76, -30), (76, 33.6))
    for z in (9.5, 18.6, 27.4):
        east.box(east.length/2, z, east.length, 1.2, 1.4, BOARD, .3)
        if m.detail:
            east.panel(east.length/2, z-4.6, east.length-3, 3.2, "55534d", .05)
    # Corner stair and its lower planters.
    box(m, 37.6, -63, 44.4, -56.6, 0, 31, BOARD, HEDGE[1])
    if m.detail:
        for i, (x, y) in enumerate(((55, 29), (61, 27), (67, 30), (72, 27), (70, 20), (73, 31))):
            m.tree(x, y, 35, 6.4+2*noise(i, 5))
        for i, (x, y) in enumerate(((40, -60), (46, -47), (56, -40), (63, -34), (71, -28))):
            m.tree(x, y, 31 if i == 0 else 35, 4.2+1.4*noise(i, 9))


def hedges(m):
    n = 34 if m.detail else 12
    run = 171/n
    for i in range(n):
        x = -95+i*run
        if x > -58 and not (x < 1 and i % 7 == 3):
            box(m, x, 34.1, x+run-.15, 37.2, LEDGE, LEDGE+1.2+1.1*noise(i, 1), HEDGE[i % 4])
        if -48 < x < 44:
            box(m, x, 29, x+run-.15, 33.9, HALL, HALL+1.7+2.2*noise(i, 2), HEDGE[(i+1) % 4])
    if m.detail:
        # Vines over the edge of both planters.
        upper, lower = m.wall((44, 33.9), (-47, 33.9)), m.wall((76, 37.2), (-57, 37.2))
        for i in range(30):
            h = .7+2.8*noise(i, 6)
            upper.panel(1.6+i*3, HALL+.4-h, 2.9, h, HEDGE[i % 4], .02)
        for i in range(43):
            h = .5+2.3*noise(i, 8)
            lower.panel(1.7+i*3.07, LEDGE+.3-h, 2.8, h, HEDGE[(i+2) % 4], .02)


def cubes(m, tiers, base, seed):
    """Stepped glass cubes. Each tier starts where the roof below ends."""
    floor = base
    for t, (top, ring) in enumerate(tiers):
        m.prism(ring, 0, floor, BOARD, cap=False) if t == 0 else None
        m.prism(ring, floor, top, CUBE, cap=CUBE_ROOF)
        for k, wall in enumerate(m.walls(ring)):
            if abs(wall.a[1]+63.6) < .1 and abs(wall.b[1]+63.6) < .1:
                continue      # against the hall
            grid(m, wall, floor, top, 3.6, 3.3, BRONZE, seed+t*5+k, 8)
        floor = top-.01


def freeway_park_lobbies(m):
    y = -63.6
    east = [
        (25.4, [(-25, y), (-25, -78.6), (-19, -78.6), (-19, -83), (-14.5, -83), (-14.5, -88), (-9, -88), (-9, -91.2),
                (-5, -91.2), (-5, -93.4), (13, -93.4), (13, -91.2), (19.5, -91.2), (19.5, -88.6), (24, -88.6), (24, -86),
                (31, -86), (31, -83.4), (36, -83.4), (36, -81), (39, -81), (39, -76), (45, -76), (45, y)]),
        (28.4, [(-31, y), (-31, -75.2), (-17, -75.2), (-17, -79), (-13, -79), (-13, -85), (-7, -85), (-7, -88.6),
                (-2.5, -88.6), (-2.5, -90.8), (9.5, -90.8), (9.5, -88.6), (15, -88.6), (15, -86.5), (23, -86.5), (23, -84.5),
                (25, -84.5), (25, -81), (29, -81), (29, -79), (37, -79), (37, -75), (41, -75), (41, y)]),
        (33, [(-27, y), (-27, -73.6), (-13, -73.6), (-13, -76), (-9, -76), (-9, -82), (-3, -82), (-3, -85.2), (13.5, -85.2),
              (13.5, -83.4), (17.5, -83.4), (17.5, -81.5), (23.5, -81.5), (23.5, -75.6), (35.5, -75.6), (35.5, -69.5), (37, -69.5), (37, y)]),
        (36, [(-36.5, y), (-36.5, -67.3), (-29, -67.3), (-29, -70), (-25, -70), (-25, -73.2), (-7, -73.2), (-7, -75.4), (17, -75.4),
              (17, -73.2), (20, -73.2), (20, -70), (23, -70), (23, -67.3), (29, -67.3), (29, y)])]
    west = [
        (25.4, [(-78, y), (-78, -91.6), (-64, -91.6), (-64, -89), (-60, -89), (-60, -84), (-55, -84), (-55, y)]),
        (28.4, [(-79, y), (-79, -88.4), (-62, -88.4), (-62, -85.3), (-60.4, -85.3), (-60.4, -78.6), (-52, -78.6), (-52, y)]),
        (31.6, [(-80.5, -68.2), (-80.5, -85.3), (-67, -85.3), (-67, -79.5), (-61, -79.5), (-61, -73.4), (-50, -73.4), (-50, y), (-79, y), (-79, -68.2)]),
        (36, [(-79, y), (-79, -73.2), (-67, -73.2), (-67, -67.3), (-50.2, -67.3), (-50.2, y)])]
    cubes(m, east, 19.4, 2)
    cubes(m, west, 12, 5)
    # Board-formed base below park level, with a planted shelf at its foot.
    for ring, top in ((east[0][1], 19.4), (west[0][1], 12)):
        for k, wall in enumerate(m.walls(ring)):
            if wall.a[1] > -64 and wall.b[1] > -64:
                continue
            if m.detail:
                for z in (4.4, 8.8, 13.2, 17.6):
                    if z < top:
                        wall.panel(wall.length/2, z, wall.length, .22, SHADE, .05)
            if wall.length > 2.9 and k % 2:
                wall.panel(wall.length/2, top-2.4-1.5*noise(k, 2), wall.length-.3, 2.1+1.5*noise(k, 2), HEDGE[k % 4], .12)
    # Raised garden between the two lobbies.
    box(m, -50, -75.4, -31, y, 0, 28.4, BOARD, HEDGE[0])
    for i in range(6 if m.detail else 3):
        w = 19/(6 if m.detail else 3)
        x = -50+i*w
        box(m, x+.2, -74.8, x+w-.2, -69.8, 28.4, 30.4+1.8*noise(i, 4), HEDGE[i % 4])
        box(m, x+.2, -69.6, x+w-.2, y-.1, 28.4, 32.2+1.6*noise(i, 7), HEDGE[(i+1) % 4])
    if m.detail:
        # Slanted rooflights seen in rows on both lobby roofs.
        green = standing_seam("7fa99a")
        for i in range(6):
            box(m, -3+i*3, -74.6, -1.7+i*3, -66, 36, 36.45, green)
        for i in range(4):
            box(m, -77.4+i*2.6, -72.4, -76.2+i*2.6, -64.6, 36, 36.45, green)
            box(m, -78.6+i*2.8, -84.4, -77.3+i*2.8, -74.2, 31.6, 32.05, green)
    m.light(4, -92, 21.5, 11, GLOW)
    m.light(24, -84, 21.5, 9, GLOW)
    m.light(-70, -90, 14, 10, GLOW)


def build(m):
    hall(m)
    east_terraces(m)
    freeway_park_lobbies(m)
    pike_lobby(m)
    hedges(m)
    truck_bridge(m)
    exhibit_bridge(m)
    vault(m)
