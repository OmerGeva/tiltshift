"""85 Worth Street (83-85), an 1859-60 marble store and loft in Tribeca."""
from art import ashlar, brick, glass, leaf, metal, rectangle, warm, window

PLACE = dict(name="85 Worth Street", at=[-74.005201, 40.7168499], angle=-31.13,
             group="building", view=[0, -10, 13, 20.15, 54, 12],
             anchor=[0, -5, 27], detail=58, replace=[[0, 0, 7, 12]])

W, D = 14.8, 28.5          # survey footprint
ROOF, TOP = 21.65, 22.8    # terrace deck, surveyed cornice height
PENT = 25.9                # filed 85 ft roof
FRONT, REAR = -9.55, 8.2   # penthouse faces

MARBLE = ashlar("e6d9c0")
TRIM = "f0e4cc"
SHADE = "c6b89f"
IRON = "f1ede3"
DOOR = "bdb4a5"
SASH = "39383a"
YELLOW = brick("a58d68")
RED = brick("9d5f4b")
STONE = "a79f91"
CLAD = metal("777d80")
DARK = metal("4c5052")
MEMBRANE = "c4c2b9"
PAVER = "cfc6b8"

BAYS = [-5.55 + i*2.22 for i in range(6)]
# Opening bottom and top, then hood top, for floors two to five.
FLOORS = ((6.35, 9.05, 9.82), (10.65, 13.1, 13.86),
          (14.85, 16.95, 17.62), (18.42, 19.95, 20.65))


def pane(floor, bay, side):
    seed = (floor*53 + bay*31 + side*67 + floor*bay*17) % 29
    if seed in (3, 11, 18):
        return warm("8b8477")
    if seed in (7, 24):
        return window("7d878b")
    return glass(("3d474d", "465157", "343e45")[seed % 3])


def proud(wall, s, z, w, h, out, paint, top=None):
    """A block standing off the wall, its back buried in the masonry."""
    wall.box(s, z, w, out + .08, h, paint, (out - .08)/2, top)


def sash(m, wall, s, z, w, h, paint):
    wall.panel(s, z, w, h, SASH, .04)
    wall.panel(s, z + .07, w - .14, h - .14, paint, .07)
    if m.detail:
        wall.panel(s, z + .07, .055, h - .14, SASH, .1)
        wall.panel(s, z + h*.49, w - .14, .08, SASH, .1)


def front(m, wall):
    mid = W/2
    for f, (z, top, hood) in enumerate(FLOORS):
        h = top - z
        for i, x in enumerate(BAYS):
            s = mid + x
            sash(m, wall, s, z, 1.04, h, pane(f + 2, i, 0))
            # Moulded jambs, a deep entablature and a flat pediment.
            for side in (-1, 1):
                proud(wall, s + side*.65, z, .26, h + .12, .16, TRIM)
            proud(wall, s, top, 1.6, .24, .2, TRIM)
            proud(wall, s, hood - .24, 2.0, .24, .46, TRIM)
            if m.detail:
                for side in (-1, 1):
                    proud(wall, s + side*.85, z, .13, h + .24, .09, SHADE)
                proud(wall, s, top + .24, 1.76, hood - top - .48, .3, SHADE)
            if f in (1, 2):
                proud(wall, s, z - .2, 1.88, .2, .3, TRIM)
                if m.detail:
                    for side in (-1, 1):
                        proud(wall, s + side*.72, z - .43, .23, .23, .22, TRIM)
    # Sill course over the shop cornice, with a pedestal between bays.
    proud(wall, mid, 6.14, W, .19, .26, TRIM)
    if m.detail:
        for i in range(7):
            proud(wall, mid + (i - 3)*2.22, 5.55, .34, .59, .2, TRIM)
        for x in BAYS:
            wall.panel(mid + x, 5.68, 1.5, .34, SHADE, .05)
    proud(wall, mid, 18.12, W, .24, .26, TRIM)

    # Alternating quoins mark both party walls.
    for end in (-1, 1):
        if not m.detail:
            proud(wall, mid + end*7.08, 6.33, .62, 14.4, .1, TRIM)
            continue
        for j in range(30):
            z = 6.42 + j*.475
            if 17.86 < z < 18.36:
                continue
            w = .84 if j % 2 else .52
            proud(wall, mid + end*(W/2 - w/2), z, w, .37, .15, TRIM)

    # Main cornice, brackets, dentils and the tall scrolled end consoles.
    proud(wall, mid, 21.02, W, .22, .2, TRIM)
    proud(wall, mid, 21.98, W, .32, .82, TRIM)
    proud(wall, mid, 22.3, W, TOP - 22.3, 1.02, MARBLE, TRIM)
    if m.detail:
        for i in range(16):
            proud(wall, mid + (i - 7.5)*.87, 21.6, .27, .38, .62, TRIM)
        for i in range(42):
            proud(wall, mid + (i - 20.5)*.325, 21.28, .17, .17, .24, TRIM)
    for end in (-1, 1):
        s = mid + end*(W/2 - .3)
        proud(wall, s, 20.72, .56, 1.3, .42, SHADE, TRIM)
        proud(wall, s, 22.02, .58, .9, 1.13, SHADE, TRIM)
        if m.detail:
            proud(wall, s, 22.92, .5, .28, .88, TRIM)


def shop(m, wall):
    """The restored iron front: six openings behind columns, no lettering."""
    mid = W/2
    proud(wall, mid, 0, W, .16, .5, STONE)
    proud(wall, mid, 4.38, W, .67, .43, IRON)
    proud(wall, mid, 5.05, W, .2, .66, TRIM)
    proud(wall, mid, 5.25, W, .24, .92, TRIM, SHADE)
    if m.detail:
        for i in range(34):
            proud(wall, mid + (i - 16.5)*.43, 4.93, .21, .12, .6, TRIM)
    for i, x in enumerate(BAYS):
        s = mid + x
        wall.panel(s, .16, 1.9, 4.22, DOOR, .04)
        wall.panel(s, 3.42, 1.6, .76,
                   warm("a39682") if i in (1, 4, 5) else glass("384247"), .07)
        if i < 3:
            wall.panel(s, 1.12, 1.6, 2.02, warm("a89c89") if i == 1
                       else glass("4a5558"), .07)
            if m.detail:
                for side in (-1, 1):
                    wall.panel(s + side*.42, .42, .66, .46, SHADE, .07)
        else:
            for side in (-1, 1):
                wall.panel(s + side*.41, 1.02, .46, 2.12, glass("3c484c"), .07)
                if m.detail:
                    wall.panel(s + side*.41, .38, .46, .44, SHADE, .07)
            if m.detail:
                wall.panel(s, .2, .05, 3.0, SASH, .08)
        if m.detail:
            proud(wall, s, 3.2, 1.9, .13, .14, IRON)
    for i in range(1, 6):
        x, y = wall.xy(mid + (i - 3)*2.22, .19)
        m.column(x, y, .4, .21, 3.72, IRON, 12 if m.detail else 6,
                 upper=.175, cap=False)
        if m.detail:
            m.box(x, y, .16, .54, .5, .24, IRON, bottom=False)
            m.column(x, y, 4.0, .19, .2, IRON, 12, upper=.27, cap=False)
            m.box(x, y, 4.2, .56, .5, .18, IRON)
    for end in (-1, 1):
        s = mid + end*(W/2 - .36)
        proud(wall, s, .16, .7, 4.22, .3, IRON)
        if m.detail:
            for j in range(4):
                wall.panel(s + (j - 1.5)*.14, .62, .05, 3.3, SHADE, .33)


def back(m, wall):
    """Plain brick rear with iron sash, almost against the next building."""
    for f, (z, top, _) in enumerate(FLOORS):
        for i in range(6):
            s = W/2 + (i - 2.5)*2.3
            sash(m, wall, s, z, 1.12, top - z, pane(f + 2, i, 1))
            if m.detail:
                proud(wall, s, z - .16, 1.36, .16, .12, STONE)
                proud(wall, s, top, 1.36, .2, .06, STONE)
    proud(wall, W/2, 21.85, W, .3, .3, metal("596a5f"))
    if m.detail:
        # Fire escape on the last bay.
        for z in (6.1, 10.4, 14.6, 18.2):
            wall.box(W/2 + 5.75, z, 2.4, .8, .06, DARK, .45)
            wall.box(W/2 + 5.75, z + .92, 2.4, .05, .05, DARK, .83)
            for j in range(7):
                wall.box(W/2 + 4.58 + j*.39, z + .06, .035, .035, .86, DARK, .83)


def terraces(m):
    m.box(0, (-D/2 + FRONT)/2 + .15, ROOF, W - .8, FRONT + D/2 - .3, .06,
          PAVER, bottom=False)
    m.box(0, (D/2 + REAR)/2 - .15, ROOF, W - .8, D/2 - REAR - .3, .06,
          PAVER, bottom=False)
    z = ROOF + .06
    greens = ("5f7f42", "6f8f49", "4f7140")
    for i in range(5):
        x = -5.6 + i*2.8
        m.box(x, -13.18, z, 1.9, .55, .62, "3c3b3a", bottom=False)
        m.box(x, -13.18, z + .62, 1.75, .45, .2, leaf(greens[i % 3]), bottom=False)
        if m.detail:
            for dx in (-.48, .48):
                m.ellipsoid(x + dx, -13.18, z + 1.2, .38, .38, .4,
                            leaf(greens[(i + 1) % 3]), 7, 4)
    # Evergreens screen the deeper rear terrace.
    for i in range(7):
        x = -5.85 + i*1.95
        h = 2.0 + (i*7 % 4)*.18
        m.box(x, 13.12, z, 1.65, .6, .65, "3c3b3a", bottom=False)
        for dx in ((-.4, .4) if m.detail else (0,)):
            m.column(x + dx, 13.12, z + .65, .48 if m.detail else .75, h,
                     leaf(greens[i % 3]), 6 if m.detail else 4, upper=.06)
    if m.detail:
        m.box(-3.4, -11.3, z + .62, 2.5, .85, .08, "a98b66")
        for dx in (-1, 1):
            m.box(-3.4 + dx, -11.3, z, .09, .7, .62, "a98b66", bottom=False)
        for x in (-1.8, 1.2):
            m.box(x, 11.0, z, 2.0, .8, .42, "e6dfd0", bottom=False)


def penthouse(m):
    y, depth = (FRONT + REAR)/2, REAR - FRONT
    ring = rectangle(0, y, W - .7, depth)
    m.prism(ring, ROOF, PENT - .18, CLAD, cap=False)
    m.box(0, y, PENT - .18, W - .5, depth + .3, .18, DARK, top=MEMBRANE)
    walls = m.walls(ring)
    for side in (0, 2):
        wall = walls[side]
        for i in range(4):
            s = wall.length*(i + .5)/4
            paint = (warm("a09480") if (i + side) in (1, 5) else glass("465459"))
            wall.panel(s, ROOF + .12, 3.0, 2.85, DARK, .03)
            for dx in (-.72, .72):
                wall.panel(s + dx, ROOF + .2, 1.34, 2.68, paint, .06)
            if m.detail and side == 0:
                wall.box(s + 1.76, PENT - .75, .1, .3, .1, metal("b6aa93"), .15)
    # Skylights, vents and service enclosure. Positions are approximate.
    z = PENT
    for i in range(4 if m.detail else 0):
        x = -4.9 + i*1.65
        m.box(x, 4.8, z, 1.05, .85, .2, DARK, top=glass("596a72"), bottom=False)
    m.box(4.9, -2.8, z, 3.1, 4.5, 2.4, CLAD, top=MEMBRANE, bottom=False)
    m.box(-3.4, -1.1, z, 1.8, 1.2, .85, "aaa9a2", bottom=False)
    if m.detail:
        m.box(4.9, -2.8, z + 2.4, 3.3, 4.7, .12, DARK, top=MEMBRANE)
        m.box(-3.4, -1.1, z + .85, 1.4, .8, .06, DARK, bottom=False)
        for x, y in ((2.3, 3.0), (3.6, 1.7)):
            m.column(x, y, z, .24, .6, metal("85898a"), 8)


def build(m):
    ring = rectangle(0, 0, W, D)
    south, east, north, west = m.walls(ring)
    a, b, c, d = ring
    m.cap(ring, ROOF, MEMBRANE)
    m.quad((*a, 0), (*b, 0), (*b, ROOF), (*a, ROOF), MARBLE)
    m.quad((*b, 0), (*c, 0), (*c, ROOF), (*b, ROOF), YELLOW)
    m.quad((*c, 0), (*d, 0), (*d, ROOF), (*c, ROOF), YELLOW)
    m.quad((*d, 0), (*a, 0), (*a, ROOF), (*d, ROOF), YELLOW)
    # Parapets rise from the deck: marble front, brick party walls, brick rear.
    m.box(0, -D/2 + .15, ROOF, W, .3, TOP - ROOF, MARBLE, top=TRIM, bottom=False)
    m.box(0, D/2 - .15, ROOF, W, .3, .75, YELLOW, top=STONE, bottom=False)
    for x in (-W/2 + .15, W/2 - .15):
        m.box(x, 0, ROOF, .3, D - .6, 1.55, RED, top=STONE, bottom=False)
    # Facade stone turns the corners where neighbours stand slightly back.
    east.panel(.75, 0, 1.5, TOP, MARBLE, .03)
    west.panel(D - .75, 0, 1.5, TOP, MARBLE, .03)
    front(m, south)
    shop(m, south)
    back(m, north)
    terraces(m)
    penthouse(m)
