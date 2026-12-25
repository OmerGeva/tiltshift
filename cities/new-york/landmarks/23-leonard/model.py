"""23 Leonard Street, the west third of a neo-Grec loft row in Tribeca."""
from art import ashlar, brick, glass, leaf, metal, pavers, warm, window

PLACE = dict(name="23 Leonard Street", at=[-74.0075716, 40.7187139], angle=-31.09,
             group="building", view=[0, -8, 11, 19.95, 43, 18],
             anchor=[0, 0, 26], detail=48, replace=[[0, 0, 3, 10]])

W, E, S, N = -3.5, 3.64, -12.77, 12.73
ROOF, CORNICE = 21.05, 21.5
BRICK = brick("c67c62")
ARCH = brick("b0614b")
SIDE = brick("b08470")
STONE = ashlar("d9c6a4")
SILL = "a98f76"
IRON = metal("292a2e")
IRON_TRIM = metal("3e4045")
REVEAL = "5a3029"
SASH = "d8d1c2"
OAK = "70452f"
PANES = ("4b606c", "5a717b", "3e525e")
# Sill height and opening height for the five loft floors.
FLOORS = [(4.72, 2.3), (8.35, 2.15), (11.75, 2.05), (15.0, 1.95), (18.1, 1.7)]
BAYS = (1/6, 1/2, 5/6)


def curve(s, z, w, h, rise, n):
    """Points on a shallow arch, left to right, h measured to its crown."""
    return [(s+w*(i/n-.5), z+h-rise*(2*i/n-1)**2) for i in range(n+1)]


def opening(wall, s, z, w, h, rise, paint, out, n):
    top = curve(s, z, w, h, rise, n)
    for (a, p), (b, q) in zip(top, top[1:]):
        wall.model.quad(wall.pt(a, z, out), wall.pt(b, z, out),
                        wall.pt(b, q, out), wall.pt(a, p, out), paint)


def hood(wall, s, z, w, h, rise, depth, paint, out, n):
    top = curve(s, z, w, h, rise, n)
    for (a, p), (b, q) in zip(top, top[1:]):
        wall.model.quad(wall.pt(a, p, out), wall.pt(b, q, out),
                        wall.pt(b, q+depth, out), wall.pt(a, p+depth, out), paint)


def pane(side, floor, bay):
    key = (floor*37 + bay*53 + side*29 + floor*bay*11) % 17
    if key in (3, 11):
        return warm("8b8a78")
    if key == 7:
        return window("7a8a8c")
    return glass(PANES[key % 3])


def lofts(m, wall, side):
    front = side == 0
    n = 6 if m.detail else 2
    for floor, (z, h) in enumerate(FLOORS):
        if front:
            # Sill course and the course that joins the stone shoulders.
            for level, tall in ((z-.2, .15), (z+h-.42, .16)):
                wall.panel(wall.length/2, level, wall.length, tall, STONE, .025)
        for bay, t in enumerate(BAYS):
            s, w = wall.length*t, 1.22
            if m.detail:
                opening(wall, s, z, w, h, .18, REVEAL, .045, n)
                opening(wall, s, z+.04, w-.16, h-.17, .15, SASH if front else IRON_TRIM, .06, n)
            opening(wall, s, z+.1, w-.32, h-.3, .12, pane(side, floor, bay), .075, n)
            if m.detail:
                wall.panel(s, z+h*.47, w-.2, .08, SASH if front else IRON_TRIM, .1)
                if front:
                    wall.panel(s, z+.1, .045, h-.31, SASH, .09)
                    hood(wall, s, z, w, h, .18, .27, ARCH, .035, n)
                    for sign in (-1, 1):
                        # Pale impost blocks and the surviving shutter pins.
                        wall.box(s+sign*(w/2+.15), z+h-.43, .3, .1, .34, STONE, .03)
                        for dz in (.3, h-.75):
                            wall.panel(s+sign*(w/2+.045), z+dz, .07, .1, IRON, .05)
                wall.box(s, z-.17, w+.16, .24, .15, SILL, .09)


def cornice(m, wall):
    L = wall.length
    wall.panel(L/2, 20.28, L, .12, STONE, .05)
    if m.detail:
        # Paneled brick frieze under a dentil course.
        for i in range(13):
            wall.panel(L*(i+.5)/13, 20.5, .36, .22, "66352c", .03)
        for i in range(27):
            wall.box(L*(i+.5)/27, 20.86, .13, .16, .12, ARCH, .08)
    else:
        wall.panel(L/2, 20.5, L, .22, "8a4a3c", .03)
    wall.box(L/2, 20.98, L, .3, .18, ARCH, .12)
    wall.box(L/2, 21.16, L, .56, CORNICE-21.16, ARCH, .02, top="8f7468")


def storefront(m, wall):
    L = wall.length
    wall.panel(L/2, 0, L, 4.4, IRON, .03)
    for i, t in enumerate(BAYS):
        s = L*t
        if i:
            # Paired glazed wood doors in the middle and east bays.
            wall.panel(s, .55, 1.72, 2.98, OAK, .06)
            for sign in (-1, 1):
                wall.panel(s+sign*.4, 1.13, .56, 1.5,
                           warm("a18a6a") if i == 2 else glass("4a4e4f"), .09)
                if m.detail:
                    wall.panel(s+sign*.4, .7, .56, .3, "553322", .09)
            wall.panel(s, 2.94, 1.5, .47, glass("655d50"), .09)
            if m.detail:
                for dx in (-.38, 0, .38):
                    wall.panel(s+dx, 2.94, .06, .47, OAK, .11)
                wall.panel(s, .55, .05, 2.2, "3c241a", .11)
        else:
            wall.panel(s, .55, 1.72, .95, BRICK, .06)
            wall.panel(s, 1.55, 1.6, 1.86, glass("465259"), .08)
            if m.detail:
                wall.panel(s, .75, 1.3, .52, ARCH, .08)
                wall.panel(s, 1.55, .07, 1.86, IRON_TRIM, .1)
                wall.panel(s, 2.82, 1.6, .08, IRON_TRIM, .1)
    for i in range(4):
        s = min(max(L*i/3, .24), L-.24)
        wall.box(s, .5, .46, .26, 3.1, IRON, .1)
        if m.detail:
            wall.box(s, .5, .54, .36, .28, IRON_TRIM, .12)
            wall.box(s, 3.24, .56, .4, .34, IRON_TRIM, .13)
    # Pressed-metal cornice above the iron piers.
    wall.box(L/2, 3.6, L, .22, .5, IRON, .1)
    wall.box(L/2, 4.1, L, .62, .17, IRON_TRIM, .2)
    wall.box(L/2, 4.27, L, .4, .14, IRON, .12)


def platform(m, wall):
    L = wall.length
    # Granite vault edge below the later diamond-plate deck.
    wall.box(L/2, -.4, L, 1.95, .62, "a8a092", .97)
    wall.box(L/2, .22, L, 1.55, .32, IRON_TRIM, .78, top=metal("5d6166"))
    if not m.detail:
        return
    for i in range(2):
        wall.box(L*5/6, .22, 1.35, .3, .2-.1*i, IRON_TRIM, 1.68+.02*i)
    wall.box(L*.55, .54, 1.5, .42, .5, IRON, 1.22)
    wall.box(L*.55, 1.04, 1.4, .34, .28, leaf("55703f"), 1.22)
    runs = [((.05, 1.5), (L*.71, 1.5))]
    for a, b in runs:
        for z in (.98, 1.42):
            m.beam(wall.pt(a[0], z, a[1]), wall.pt(b[0], z, b[1]), .025, IRON, 4)
        for i in range(5):
            s = a[0]+(b[0]-a[0])*i/4
            m.beam(wall.pt(s, .54, a[1]), wall.pt(s, 1.42, a[1]), .025, IRON, 4)


def skylight(m, x, y):
    m.box(x, y, ROOF, 1.5, 1.9, .32, "d5d8d5", top="d5d8d5", bottom=False)
    for i in range(3):
        m.box(x, y-.56+i*.56, ROOF+.33, 1.2, .42, .06, glass("4d7381"), bottom=False)


def roof(m):
    # Timber-toned deck, gray membrane, then a pale strip at the rear.
    for y0, y1, paint in ((S+.3, 4.2, pavers("937d70")), (4.2, 10.2, "71818c"),
                          (10.2, N-.2, "b5b1a8")):
        m.quad((W+.2, y0, ROOF), (E-.12, y0, ROOF), (E-.12, y1, ROOF),
               (W+.2, y1, ROOF), paint)
    m.box(W+.1, (S+N)/2, ROOF-.05, .2, N-S-.5, .4, SIDE, top="b9b4aa", bottom=False)
    m.box(E-.06, (S+N)/2, ROOF-.05, .12, N-S-.5, .3, SIDE, top="b9b4aa", bottom=False)
    m.box((W+E)/2, N-.1, ROOF-.05, E-W, .2, .35, SIDE, top="b9b4aa", bottom=False)

    # The brick enclosure and stair slope follow separate lidar surfaces.
    m.box(-2.05, -11, ROOF, 2.88, 3.45, 24.4-ROOF, BRICK, top="b3b6b3", bottom=False)
    x0, x1, y0, y1 = -3.28, -1.45, -6.9, -4.05
    low, high = 22.1, 23.4
    cover = metal("a7aaa7")
    side = metal("85827d")
    m.quad((x0, y0, low), (x1, y0, low), (x1, y1, high), (x0, y1, high), cover)
    m.quad((x0, y0, ROOF), (x1, y0, ROOF), (x1, y0, low), (x0, y0, low), side)
    m.quad((x1, y1, ROOF), (x0, y1, ROOF), (x0, y1, high), (x1, y1, high), side)
    m.quad((x1, y0, ROOF), (x1, y1, ROOF), (x1, y1, high), (x1, y0, low), side)
    m.quad((x0, y1, ROOF), (x0, y0, ROOF), (x0, y0, low), (x0, y1, high), side)
    skylight(m, 1.6, -1.8)
    skylight(m, 1.6, -7)
    m.box(-1.2, 11.35, ROOF, 2.9, .5, .55, metal("4c5051"), .6, bottom=False)
    if not m.detail:
        return
    deck = m.wall((-.61, -12.68), (-.61, -9.3))
    deck.panel(1.8, ROOF+.05, .95, 2.1, IRON_TRIM, .04)
    m.box(-2.05, -11, 24.4, 3.02, 3.55, .1, "c2c1b9", bottom=False)
    for y in (-8.55, -7.6):
        m.box(-2.75, y, ROOF, .9, .7, .85, metal("777d7e"), top=IRON, bottom=False)
    for x, y in ((-2.75, 3.3), (-2.75, 1.6)):
        m.box(x, y, ROOF, .7, 1.2, .5, "5f5148", bottom=False)
        m.box(x, y, ROOF+.5, .6, 1.1, .45, leaf("667a4b"), bottom=False)
    # Roof guard along the open half of the street parapet.
    y = S+.18
    for z in (CORNICE+.45, CORNICE+.85):
        m.beam((-.5, y, z), (E-.1, y, z), .022, IRON_TRIM, 4)
    for i in range(12):
        x = -.5+(E-.1+.5)*i/11
        m.beam((x, y, CORNICE), (x, y, CORNICE+.85), .018, IRON_TRIM, 3)


def build(m):
    ring = [(W, S), (E, S), (E, N), (W, N)]
    south, east, north, west = m.walls(ring)
    for wall, paint in ((south, BRICK), (east, SIDE), (north, SIDE), (west, SIDE)):
        wall.panel(wall.length/2, -.4, wall.length, ROOF+.4, paint, 0)
    storefront(m, south)
    lofts(m, south, 0)
    cornice(m, south)
    platform(m, south)
    lofts(m, north, 1)
    roof(m)
