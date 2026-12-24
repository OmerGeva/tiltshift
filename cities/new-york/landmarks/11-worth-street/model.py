"""11 Worth Street, the middle of three joined Naylor lofts in Tribeca."""
from art import brick, glass, metal, rectangle, window, warm

# The surveyed party walls. The street front is the south edge. The origin sits
# 0.9 m from the footprint centre so the walls meet Nos. 9 and 13, which the map
# draws from the city 3-D survey.
W, E, S, N = -3.86, 3.83, -14.57, 14.56
PLACE = dict(name="11 Worth Street", at=[-74.0081056, 40.7181708], angle=-30.81,
             group="building", detail=46, view=[0, -14.5, 11.8, 21.08, 58, 84],
             anchor=[0, -8, 23], replace=[[0, 0, 6.4, 26]])

RED = brick("9f4b3a")
SIDE = brick("95503f")
STONE = "c3ad95"
BAND = "80746d"
CORNICE = "474b4c"
FRAME = "77706a"
DARK = "3b3a3a"
ROOF = "b9b4aa"
RAIL = metal("a5a6a2")
BAYS = (1.29, 3.84, 6.38)
DEEP = .24


def deck(y):
    """The 2017 lidar roof falls about 0.95 m from the street to the rear."""
    return 19.83 - .0335*y


# Sill and head elevations for floors two to six.
FLOORS = ((5.35, 7.6), (8.5, 10.55), (11.45, 13.4), (14.3, 16.05), (16.85, 18.7))
# Occupied rooms, by floor and bay. The same rooms are lit at both scales.
LIT = {(0, 2): warm("8b8274"), (2, 0): window("7f8580"), (3, 1): warm("8a8071")}
REAR_LIT = {(1, 1): warm("8b8274"), (4, 0): window("7f8580")}
SHADE = "a89c8b"
AIR = {(0, 1), (2, 1), (3, 1)}


def sash(m, wall, s, z, top, width, light, seed, out):
    """Two-over-two sash, with a blind drawn to a different height."""
    h = top - z
    wall.panel(s, z, width, h, light or glass(("3d4c55", "46565f", "35434c")[seed % 3]), out)
    if not light and seed % 4 != 1:
        drop = h*(.24, 0, .47, .36)[seed % 4]
        wall.panel(s, top-drop, width-.16, drop, SHADE, out+.025)
    if m.detail:
        for side in (-1, 1):
            wall.panel(s+side*(width/2-.045), z, .09, h, FRAME, out+.06)
        wall.panel(s, z, width-.18, .1, FRAME, out+.06)
        wall.panel(s, z+h*.5-.045, width-.18, .09, FRAME, out+.06)
        wall.panel(s, z+.1, .045, h*.5-.145, FRAME, out+.06)
        wall.panel(s, z+h*.5+.045, .045, h*.5-.045, FRAME, out+.06)


def masonry_skin(wall, low, high, openings, width, paint):
    """Brick piers and spandrels leave real window reveals."""
    edges = [0] + [x for s in BAYS for x in (s-width/2, s+width/2)] + [wall.length]
    for a, b in zip(edges[::2], edges[1::2]):
        wall.box((a+b)/2, low, b-a, DEEP, high-low, paint, -DEEP/2)
    levels = [low] + [z for pair in openings for z in pair] + [high]
    for a, b in zip(levels[::2], levels[1::2]):
        for s in BAYS:
            wall.box(s, a, width, DEEP, b-a, paint, -DEEP/2)


def street_front(m, wall):
    n = wall.length
    masonry_skin(wall, 4.78, 19.4, FLOORS, 1.24, RED)
    for f, (z, top) in enumerate(FLOORS):
        for i, s in enumerate(BAYS):
            sash(m, wall, s, z, top, 1.24, LIT.get((f, i)), f*5+i*3+f*i, -DEEP+.03)
            # Projecting stone lintels and sills carry across the row.
            wall.box(s, top, 1.62, .2, .23, STONE, .05)
            wall.box(s, z-.17, 1.56, .24, .17, STONE, .07)
            if (f, i) in AIR:
                wall.box(s+.1, z, .68, .62, .42, "c6c5bd", .1)
                if m.detail:
                    wall.panel(s+.1, z+.06, .56, .3, "858986", .425)
            if m.detail:
                # Iron shutter pintles left on each side of the openings.
                for side in (-1, 1):
                    for y in (.3, top-z-.3):
                        wall.box(s+side*.7, z+y, .09, .09, .1, DARK, .04)

    # Brick corbel table under the shallow pressed-metal cornice.
    wall.box(n/2, 19.4, n, .32, .52, RED, -.08)
    count = 19
    if m.detail:
        for i in range(count):
            s = (i+.5)*n/count
            wall.box(s, 19.54, .2, .16, .38, RED, .16)
        wall.box(n/2, 19.24, n, .07, .1, RED, .035)
    wall.box(n/2, 19.92, n, .64, .16, CORNICE, .08)
    wall.box(n/2, 20.08, n, .82, .24, CORNICE, .17)
    wall.box(n/2, 20.32, n, .98, .18, "5b5f5e", .25)


def shopfront(m, wall):
    """Stuccoed granite piers, bulkhead window, entrance and glazed bay."""
    n = wall.length
    floor = .82
    wall.box(n/2, 0, n, DEEP, floor, "9c8c7e", -DEEP/2)
    edges = (0, .28, 2.31, 2.8, 4.88, 5.35, 7.39, n)
    for a, b in zip(edges[::2], edges[1::2]):
        wall.box((a+b)/2, floor, b-a, DEEP+.1, 3.93-floor, STONE, -DEEP/2+.05)
    for i, (a, b) in enumerate(zip(edges[1::2], edges[2::2])):
        s, w = (a+b)/2, b-a
        out = -DEEP+.03
        if i == 0:
            wall.box(s, floor, w, .16, .95, RED, -.16)
            wall.box(s, floor+.95, w, .24, .1, STONE, -.1)
            wall.panel(s, 1.87, w, 1.38, glass("71817e"), out)
            wall.panel(s, 3.25, w, .68, glass("38434a"), out)
            if m.detail:
                wall.panel(s, 3.2, w, .09, DARK, out+.05)
        elif i == 1:
            wall.panel(s, floor, w, 3.93-floor, DARK, out)
            wall.panel(s-.35, floor+.04, 1.02, 2.2, "5a4a41", out+.03)
            wall.panel(s+.62, floor+.35, .62, 1.89, glass("46545a"), out+.03)
            wall.panel(s, 3.18, w-.16, .62, warm("a49273"), out+.03)
            if m.detail:
                wall.panel(s-.35, floor+1.05, .7, .95, glass("4b585e"), out+.06)
                wall.box(s+.06, floor+1, .05, .07, .3, RAIL, out+.09)
        else:
            wall.panel(s, floor, w, 3.93-floor, glass("4b5a60"), out)
            wall.panel(s, 3.22, w, .71, glass("333e45"), out+.02)
            if m.detail:
                for x in (-w/2+.05, 0, w/2-.05):
                    wall.panel(s+x, floor, .09, 3.11, DARK, out+.06)
                wall.panel(s, 3.17, w, .1, DARK, out+.07)
                wall.panel(s, floor, w, .2, DARK, out+.07)
    # Broad painted fascia and the weathered stone cornice above it.
    wall.box(n/2, 3.93, n, .44, .6, BAND, -.02)
    wall.box(n/2, 4.53, n, .62, .25, STONE, .07)

    # Concrete loading platform. It meets the ramp in front of No. 9.
    wall.box(n/2, 0, n, 1.55, floor, "aaa397", .775)
    for i in range(5):
        wall.box(.05+i*(n-.1)/4, floor, .06, .06, 1, RAIL, 1.47)
    for z in (.5, 1):
        wall.box(n/2, floor+z-.05, n, .05, .05, RAIL, 1.47)


def rear(m, wall):
    # A plain service elevation. Its opening pattern follows the street front.
    openings = ((1.25, 3.55),) + FLOORS
    masonry_skin(wall, 0, 19.35, openings, 1.15, SIDE)
    for f, (z, top) in enumerate(openings):
        for i, s in enumerate(BAYS):
            sash(m, wall, s, z, top, 1.15, REAR_LIT.get((f, i)), f*7+i*5+1, -DEEP+.03)
            if m.detail:
                wall.box(s, top, 1.4, .1, .18, STONE, .03)
                wall.box(s, z-.13, 1.4, .14, .13, STONE, .05)


def roof(m):
    front, back = S+.45, N-.45
    def slope(x, y, w, d, paint, lift=0):
        a, b, c, e = rectangle(x, y, w, d)
        m.quad(*[(*p, deck(p[1])+lift) for p in (a, b, c, e)], paint)

    def raised(x, y, w, d, h, paint, top=None):
        low = deck(y+d/2)-.03
        m.box(x, y, low, w, d, deck(y)+h-low, paint, top=top, bottom=False)

    # Front parapet, low rear curb and the flat seam shared with No. 13.
    m.box((W+E)/2, S+.35, 19.3, E-W, .22, 1.2, SIDE, top="9fa19c", bottom=False)
    m.box((W+E)/2, N-.12, 19.35, E-W, .24, .2, SIDE, top="b5b5ad")
    slope(E-.2, 0, .4, N-S-.92, "cbc8bf", .05)
    # The west party wall rises above both terraces, in two levels.
    for y0, y1, top in ((front, -1, 21.65), (-1, back+.2, 21.15)):
        m.box(W+.17, (y0+y1)/2, 19.3, .34, y1-y0, top-19.3, SIDE, top="8f9d95", bottom=False)

    # Sloping stair bulkhead along the east party wall.
    x, y, w, d = 3.0, -9.85, 1.5, 4.2
    a, b, c, e = rectangle(x, y, w, d)
    z, low, high = 20, 21, 22.55
    wall = "a3877a"
    m.quad((*a, z), (*b, z), (*b, low), (*a, low), wall)
    m.quad((*b, z), (*c, z), (*c, high), (*b, low), wall)
    m.quad((*c, z), (*e, z), (*e, high), (*c, high), wall)
    m.quad((*e, z), (*a, z), (*a, low), (*e, high), wall)
    m.quad((*a, low), (*b, low), (*c, high), (*e, high), "8b7566")
    m.box(x, y+d/2-.5, high-.1, w+.12, 1.15, .16, "d3d6d5")

    # Two glazed skylights, solid hatches, vents and the front planter.
    raised(-1.0, -4.5, 1.8, 2.1, .28, "918775", glass("66717a"))
    raised(2.45, 10.8, .85, .9, .28, "7e715e", glass("5b666e"))
    raised(-.9, -10.4, 1.65, 1.8, .35, "918d80")
    raised(2.35, -5.4, .85, .8, .3, "7e715e")
    raised(2.0, 4.6, .85, .8, .3, "7e715e")
    raised(-.75, -13.0, 5.2, .55, .5, "4c4a45", "66705b")
    for i in range(7):
        # The shrubs at the west end are the tallest.
        h = (1.35, 1.2, 1.05, .35, .25, .4, .2)[i]
        if m.detail or i < 3:
            m.box(-2.95+i*.74, -13.0, 20.7, .5, .42, h, ("71815f", "7f8c66")[i % 2],
                  bottom=False)
    if m.detail:
        # Terrace paving shows as a light grid in the middle of the roof.
        for i in range(6):
            slope(-2.95+i*1.1, .4, .045, 9.4, "a39e95", .025)
        for i in range(9):
            slope(-.2, -4.3+i*1.17, 5.6, .045, "a39e95", .035)
        m.column(-2.3, 12.5, deck(12.5)-.05, .3, .5, "79776e", 10)
        z = deck(7.6)-.05
        m.column(3.2, 7.6, z, .13, 1.05, RAIL, 8)
        m.column(3.2, 7.6, z+1.05, .3, .22, "d8d8d2", 10, .12)


def build(m):
    core = [(W, S+DEEP), (E, S+DEEP), (E, N-DEEP), (W, N-DEEP)]
    m.prism(core, 0, 19.3, SIDE, cap=False)
    # Party walls follow the sloping roof deck.
    south, north = S+DEEP, N-DEEP
    m.quad((E, south, 19.3), (E, north, 19.3), (E, north, deck(north)), (E, south, deck(south)), SIDE)
    m.quad((W, north, 19.3), (W, south, 19.3), (W, south, deck(south)), (W, north, deck(north)), SIDE)
    m.quad((W, south, deck(south)), (E, south, deck(south)),
           (E, north, deck(north)), (W, north, deck(north)), ROOF)
    street = m.wall((W, S), (E, S))
    street_front(m, street)
    shopfront(m, street)
    rear(m, m.wall((E, N), (W, N)))
    roof(m)
