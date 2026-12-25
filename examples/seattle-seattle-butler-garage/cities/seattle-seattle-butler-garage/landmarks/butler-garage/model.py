"""Butler Garage, Second Avenue and James Street, Seattle.

A concrete parking deck of 2000 on the two stone storeys left from the 1890 Butler Block.
Local -Y faces James Street and +X faces Second Avenue.
"""
from art import ashlar, brick, glass, metal, rectangle, warm

W, S, E, N = -16.4, -17.85, 16.35, 17.35
WIDE, DEEP = E-W, N-S
MX, MY = (W+E)/2, (S+N)/2
PITCH, FIRST, DECK = 2.6, 8.8, 29.6
SILL, HEAD = 1.0, .3          # spandrel above and below each floor
LEVELS = [FIRST+PITCH*k for k in range(8)]
EAVE, TOP = 31.88, 32.25

PLACE = dict(name="Butler Garage", at=[-122.333053291, 47.602377561],
             group="attraction", angle=31.4, view=[0, 0, 15, 18.12, 55, -51],
             detail=54, replace=[[(W, S), (E, S), (E, N), (W, N)]],
             lot=dict(ground=[-16.6, -19, 17.5, 18.2], surface="plaza"))

CONCRETE = "c9c6bf"
PIER = "d6d3cc"
RIB = "dedbd3"
SLAB = "86847e"
CAP = "d9d6ce"
FLOOR = "4c4c4a"
ROOF = "a7a49a"
SHADE = "292c2f"
STONE = ashlar("a3927c")
ROCK = ashlar("8f7f6c")
TRIM = ashlar("b6a58e")
BRICK = brick("a4533f")
GLASS = glass("33424a")
DARK = metal("33373a")
GREEN = metal("24594d")
SIGN = metal("ece8dc")
LAMP = warm("85796a")
SHOP = warm("8b7a5f")

# Bay = (left, right, panes). Edges run along each wall, seen from outside.
SOUTH = [(1.1, 3.9, 2), (4.95, 7.75, 2), (8.95, 14.75, 3),
         (16.1, 19.5, 2), (20.8, 24.4, 2), (25.75, 31.5, 3)]
EAST = [(1.3, 8.1, 3), (9.4, 14.1, 2), (20.4, 25.1, 2), (26.4, 33.9, 3)]
STAIR = [(14.1, 16.9), (18.1, 20.4)]
NORTH = [(1.2, 8.2, 2), (9.4, 16.4, 2), (17.6, 24.2, 2), (25.4, 31.5, 2)]
WEST = [(1.2, 8.3, 3), (9.6, 16.9, 3), (18.2, 25.5, 3), (26.8, 34, 3)]


def ribs(w, a, b, z, top):
    """Vertical precast flutes. Three visible faces each."""
    n = round((b-a)/.52)
    for i in range(n):
        s = a+(i+.5)*(b-a)/n
        l, r, o = s-.12, s+.12, .13
        w.panel(s, z, .24, top-z, RIB, o)
        w.model.quad(w.pt(l, z, 0), w.pt(l, z, o), w.pt(l, top, o), w.pt(l, top, 0), RIB)
        w.model.quad(w.pt(r, z, o), w.pt(r, z, 0), w.pt(r, top, 0), w.pt(r, top, o), RIB)


def pier(w, a, b, flare, parapet):
    """Full-height pier, leaning out to carry the roof slab."""
    s, width, o = (a+b)/2, b-a, .16
    top = EAVE if flare else parapet
    w.box(s, 8.05, width, .5, top-8.05, PIER, o-.25, top=False)
    if flare:
        lo, m = 28.3, w.model
        out = flare
        m.quad(w.pt(a, lo, o), w.pt(b, lo, o), w.pt(b, EAVE, out), w.pt(a, EAVE, out), PIER)
        m.tri(w.pt(a, lo, o), w.pt(a, EAVE, out), w.pt(a, EAVE, o), PIER)
        m.tri(w.pt(b, lo, o), w.pt(b, EAVE, o), w.pt(b, EAVE, out), PIER)


def deck_wall(m, w, bays, side, ribbed, flare, parapet):
    # Everything outside a bay is a pier or solid stair wall.
    ends = [0]+[v for a, b, _ in bays for v in (a, b)]+[w.length]
    solids = list(zip(ends[::2], ends[1::2]))
    if side == 1:
        solids[2:3] = [(16.9, 18.1)]
        for a, b in STAIR:
            w.box((a+b)/2, 8.05, b-a, .25, parapet-8.05, CONCRETE, -.125)
            if m.detail:
                for z in LEVELS[1:]:
                    w.panel((a+b)/2, z+.1, .5, .5, DARK, .03)
                    w.panel((a+b)/2, z-.55, b-a, .06, SLAB, .025)
    for a, b in solids:
        pier(w, a, b, flare, parapet)
    for i, (a, b, panes) in enumerate(bays):
        s, width = (a+b)/2, b-a
        w.box(s, 8.05, width, .25, 1.75, CONCRETE, -.125)
        for z in LEVELS[1:]:
            w.box(s, z-HEAD, width, .25, SILL+HEAD, CONCRETE, -.125)
            if m.detail and ribbed:
                ribs(w, a+.12, b-.12, z-HEAD+.12, z+SILL-.14)
        w.box(s, DECK-.4, width, .25, parapet-DECK+.4, CONCRETE, -.125)
        if m.detail and flare:
            ribs(w, a+.1, b-.1, DECK-.3, parapet-.1)
        for f, z in enumerate(LEVELS):
            if m.detail:
                for j in range(1, panes):
                    w.panel(a+j*width/panes, z+SILL, .22, 1.3, SLAB, -.2)
            # A few lit aisles. The same ones stay lit in the overview.
            if (i*5+f*7+side*3+i*f) % 11 < 2:
                k = (i+f) % panes
                w.panel(a+(k+.5)*width/panes, z+SILL+.2, width/panes*.7, .85, LAMP, -.4)


def cars(m):
    """Roofs of parked cars just behind the sills."""
    tints = ("a3a9ad", "4d5458", "c4c5c2", "743a36", "46535f")
    for f, z in enumerate(LEVELS):
        for i in range(9):
            if (i*7+f*5) % 9 > 3:
                continue
            x, c = -13+i*3.1, tints[(i*3+f) % 5]
            m.box(x, S+1.35, z+.8, 1.65, 1.7, .62, c, bottom=False)
        for i in range(8):
            if (i*5+f*3) % 8 > 2:
                continue
            m.box(E-1.35, -14+i*3.6, z+.8, 1.7, 1.65, .62, tints[(i+f*2) % 5], bottom=False)
    for i, (x, y, z) in enumerate([(-12, -13.8, DECK), (-6.4, -13.8, DECK), (-3.6, -13.8, DECK),
                                   (7.8, -13.8, DECK), (13, -13.8, DECK), (-12, 13.6, 30.3)]):
        m.box(x, y, z+.25, 1.8, 4.3, .65, tints[i % 5], bottom=False)
        m.box(x, y-.2, z+.9, 1.55, 2.2, .55, GLASS, top=tints[i % 5], bottom=False)


def rooftop(m):
    # Two parking bays joined by sloping aisles, from the laser levels.
    a, b, c, d = W+.2, -4, 4, E-.2
    lo, mid, hi = DECK, 30.25, 31.05
    s, r, n = S+.2, 1.6, N-.2
    m.quad((a, s, lo), (d, s, lo), (d, -8, lo), (a, -8, lo), ROOF)
    m.quad((a, -8, lo), (b, -8, lo), (b, r, mid), (a, r, mid), ROOF)
    m.quad((b, -8, lo), (d, -8, lo), (d, r, lo), (b, r, lo), ROOF)
    m.quad((a, r, mid), (0, r, mid), (0, n, mid), (a, n, mid), ROOF)
    m.quad((0, r, mid), (d, r, hi), (d, n, hi), (0, n, mid), ROOF)
    # Step between the halves, and the enclosure around the down ramp.
    m.box(10, r+.15, lo, 12, .3, 2.4, CONCRETE, bottom=False)
    m.box(8.9, -.7, lo, .3, 4.3, 2.4, CONCRETE, bottom=False)
    m.box(12.2, -.6, lo+.02, 5.6, 3.6, .04, SHADE, bottom=False)
    # Stair and lift penthouse.
    m.box(0, -4.1, lo, 8, 7.8, 5.05, metal("59564f"), top="77746b", bottom=False)
    m.box(0, -4.1, lo+5.05, 8.2, 8, .3, metal("8b877d"), bottom=False)
    m.box(-2.8, .8, lo, 2.4, 1.8, 2.8, CONCRETE, bottom=False)
    if m.detail:
        for z in (1.2, 2.4, 3.6):
            m.box(0, -4.1, lo+z, 8.12, 7.92, .09, metal("77736a"), top=False, bottom=False)
        m.box(2.2, -8.03, lo, 1.1, .1, 2.15, metal("8a8b85"), bottom=False)
        for i in range(13):
            for y, z in ((-14, lo), (14, mid)):
                x = -15+i*2.5
                if y > 0 and x > 0:
                    z = mid+(hi-mid)*x/d
                m.box(x, y, z+.02, .11, 4.6, .03, "d7d3c1", bottom=False)
        for x, y, z in ((-13, -8.3, lo), (11.5, -8.3, lo), (-9, 8, mid), (9, 8, 30.7)):
            m.box(x, y, z, .55, .55, .5, CONCRETE, bottom=False)
            m.column(x, y, z, .08, 3.7, DARK, 5)
            m.box(x, y, z+3.7, .9, .35, .14, DARK)


def roof_slab(m):
    """Thin roof slab, open to the sky between its edge and the parapet."""
    h = TOP-EAVE
    m.box(MX, (S-1+S+.65)/2, EAVE, E+1.05-W+1, 1.65, h, CAP)
    m.box((E+1.05+E-.5)/2, (S+.65+N+.15)/2, EAVE, 1.55, N+.15-S-.65, h, CAP)
    m.box((W-1+W+.45)/2, (S+.65-8)/2, EAVE, 1.45, -8-S-.65, h, CAP)
    m.box((W+2.5+E-.5)/2, N-.45, EAVE, E-.5-W-2.5, 1.2, h, CAP)


def awning(m, w, s, width, low, high, out):
    a, b = s-width/2, s+width/2
    m.quad(w.pt(a, low, out), w.pt(b, low, out), w.pt(b, high, .3), w.pt(a, high, .3), GREEN)
    m.quad(w.pt(a, low-.35, out), w.pt(b, low-.35, out), w.pt(b, low, out), w.pt(a, low, out), GREEN)
    m.tri(w.pt(a, low, out), w.pt(a, high, .3), w.pt(a, low, .3), GREEN)
    m.tri(w.pt(b, low, out), w.pt(b, low, .3), w.pt(b, high, .3), GREEN)
    m.quad(w.pt(a, low, .3), w.pt(b, low, .3), w.pt(b, low, out), w.pt(a, low, out), DARK)


def storefront(m, w, a, b, top, lit=()):
    s, width, n = (a+b)/2, b-a, max(2, round((b-a)/1.6))
    w.panel(s, .2, width, top-.2, GLASS, .06)
    for i in range(n):
        if i in lit:
            w.panel(a+(i+.5)*width/n, .9, width/n*.8, top-1.7, SHOP, .1)
    if m.detail:
        for i in range(n+1):
            w.box(a+i*width/n, .2, .12, .16, top-.2, DARK, .1)
        w.box(s, .1, width, .2, .55, DARK, .08)
        w.box(s, top-.65, width, .16, .11, DARK, .1)


def upper_windows(m, w, a, b, count, blind=False):
    """The 1890 second storey: brick infill between rough stone piers."""
    s, width = (a+b)/2, b-a
    w.panel(s, 4.75, width, 2.6, BRICK, .05)
    for i in range(count):
        u = a+(i+.5)*width/count
        size = min(1.15, width/count*.62)
        w.panel(u, 4.95, size, 2.1, brick("8c4435") if blind else GLASS, .09)
        if m.detail:
            w.box(u, 4.78, size+.24, .24, .18, TRIM, .1)
            w.box(u, 7.05, size+.24, .2, .24, TRIM, .1)
            if not blind:
                w.panel(u, 5.95, size, .08, DARK, .13)


def stone_base(m, walls):
    m.prism(rectangle(MX, MY, WIDE, DEEP), -.35, 7.6, STONE, cap=False)
    m.box(MX, MY, 7.55, WIDE+.55, DEEP+.55, .5, TRIM)
    james, second, north, alley = walls
    for w in (james, second):
        w.box(w.length/2, 4.42, w.length+.3, .34, .3, TRIM, .05)
        if m.detail:
            for z in (.75, 1.5, 2.25, 3, 3.75):
                w.panel(w.length/2, z, w.length, .045, "76695a", .025)
    # James Street, from the alley to the corner.
    for s, width in ((.45, .9), (4.4, .8), (8.4, .75), (15.35, 1), (20.15, .85), (25.1, .95), (32.2, 1)):
        w = james
        base = 0 if s in (.45, 15.35, 25.1, 32.2) else 4.7
        w.box(s, base-.3 if not base else base, width, .32, 7.55-base+(0 if base else .3), ROCK, .08)
        if m.detail and not base:
            for k in range(8):
                w.box(s, .1+k*.92, width+.08, .4, .5, STONE, .09)
    for a, b, n, blind in ((.95, 4, 2, 0), (4.85, 8, 2, 0), (8.85, 14.8, 3, 0),
                           (15.9, 19.7, 2, 1), (20.6, 24.6, 2, 0)):
        upper_windows(m, james, a, b, n, blind)
    # Vehicle entrance, attendant door and blank fascia.
    james.panel(6.95, -.1, 5.3, 3.55, SHADE, .07)
    james.panel(2.45, -.1, 2.7, 3.55, "667985", .07)
    james.panel(6.95, 2.7, 4.4, .34, LAMP, .1)
    james.box(5.3, 3.45, 9.2, .3, 1.05, SIGN, .3)
    if m.detail:
        james.box(5.3, 3.36, 9.4, .36, .1, DARK, .3)
        james.box(5.3, 4.5, 9.4, .36, .1, DARK, .3)
        james.box(4.05, -.1, .45, .4, 3.5, TRIM, .12)
        james.panel(2.45, 0, 1.05, 2.4, GLASS, .1)
        james.box(6.95, 2.35, 4.6, .12, .16, "d8b53c", .2)
    james.arch(12.2, -.1, 2.7, 3.75, ROCK, .06)
    james.arch(12.2, -.1, 1.8, 3.1, metal("6e8089"), .11)
    if m.detail:
        james.panel(12.2, .05, .07, 2.8, DARK, .14)
        james.panel(12.2, 2.05, 1.8, .09, DARK, .14)
    for s in (18.6, 21.4):
        james.panel(s, .35, 1.9, 1.15, DARK, .06)
        if m.detail:
            james.box(s, 1.5, 2.2, .24, .3, TRIM, .06)
    storefront(m, james, 25.7, 31.6, 3.5, (1, 2))
    awning(m, james, 28.65, 5.7, 3.35, 6.75, 1.35)
    # Second Avenue shops.
    for s in (.5, 9, 17.5, 26, 34.7):
        second.box(s, -.3, 1, .32, 7.85, ROCK, .08)
        if m.detail:
            for k in range(8):
                second.box(s, .1+k*.92, 1.08, .4, .5, STONE, .09)
    for i, (a, b) in enumerate(((1.1, 8.4), (9.6, 16.9), (18.1, 25.4), (26.6, 34.1))):
        storefront(m, second, a, b, 3.6, ((0, 3), (2,), (1,), ())[i])
        if i < 2:
            awning(m, second, (a+b)/2, b-a-.1, 3.5, 6.75, 1.3)
        else:
            upper_windows(m, second, a, b, 4)
    # Blank blade sign at the corner.
    x, y = E+.62, S-.62
    m.box(x, y, 6.6, 1.5, .34, 3.7, GREEN, -.785)
    if m.detail:
        m.box(x, y, 6.85, 1.2, .4, 3.2, metal("35705f"), -.785)
        for z in (7.7, 9.5):
            m.beam((E, S, z), (x, y, z), .06, DARK, 4)
    if m.detail:
        for s in (5, 12, 19, 26):
            alley.panel(s, .1, 1.3, 2.3, DARK, .05)
        for s in (4, 11, 18, 25, 31):
            alley.panel(s, 4.9, 1.2, 1.9, GLASS, .05)
    m.light(*james.xy(7, 1.6), 1.5, 6, "ffd09a")
    m.light(*james.xy(28.6, 1.5), 2, 5.5, "ffc98a")
    m.light(*second.xy(5, 1.5), 2, 6, "ffc98a")


def build(m):
    walls = m.walls(rectangle(MX, MY, WIDE, DEEP))
    stone_base(m, walls)
    # Dark interior, two metres behind the openings, and the real floor plates.
    m.box(MX, MY, 8.05, WIDE-4.4, DEEP-4.4, DECK-8.35, SHADE, top=False, bottom=False)
    for z in LEVELS:
        m.box(MX, MY, z-HEAD, WIDE-.5, DEEP-.5, HEAD, SLAB, top=FLOOR)
    m.quad(*[(*p, DECK-.35) for p in rectangle(MX, MY, WIDE-.5, DEEP-.5)[::-1]], SLAB)
    deck_wall(m, walls[0], SOUTH, 0, True, .92, 30.7)
    deck_wall(m, walls[1], EAST, 1, False, .95, 30.9)
    deck_wall(m, walls[2], NORTH, 2, False, 0, 31.9)
    deck_wall(m, walls[3], WEST, 3, False, 0, 31)
    rooftop(m)
    roof_slab(m)
    if m.detail:
        cars(m)
