"""City Tech's glass teaching block, balanced over a tiled theatre vault."""
from random import Random
from art import (ceramic, clear_glass, glass, glow, lit, metal, rectangle, warm,
                 washed)

W, E, S, N = -26.95, 7.45, -55.4, 38.9        # upper block, laser survey
SOFFIT, DECK, TOP = 19.0, 45.9, 47.0
GW, GN, BACK = -26.1, 31.9, -14.0             # recessed glass and rear of atrium
VS, VN, VE = 4.3, 38.6, 41.55                 # theatre vault

PLACE = dict(name="City Tech Academic Complex", at=[-73.9866472, 40.6955621], angle=-2.7,
             group="building", order=139, detail=96, view=[4, 4, 21, 17.72, 63, 139],
             anchor=[-9, -4, 57], replace=[[0, 0, 9, 9]],
             clear=[[(W, S), (E, S), (E, VS), (VE, VS), (VE, N), (W, N)]])

TILE = "dccfb9"
JOINT = "c2b49c"
CREAM = "d9ccb6"
STEEL = metal("b9c2c6")
BAND = "a3adb0"
SLATE = metal("66757c")
LOUVRE = metal("a0978a")
DARK = glass("405d69")
TEAL = glass("72a3a8")
CHANNEL = glass("9fc3bb")
ORANGE = ceramic("d9743d")
ROOM = warm("667a7d")

# Section through the vault. West foot inside the atrium, east eave at the court.
VAULT = [(-10.2, -.6), (-9.9, 3), (-9.0, 6.4), (-7.2, 9.6), (-4.4, 12.2), (-.4, 14.2),
         (4, 15.4), (9, 16.1), (14, 16.65), (19, 16.85), (24, 16.55), (29, 16.0),
         (33, 15.3), (37, 14.35), (VE, 12.9)]


def crown(x):
    for (a, h), (b, k) in zip(VAULT, VAULT[1:]):
        if a <= x <= b:
            return h+(k-h)*(x-a)/(b-a)
    raise ValueError(x)


def ribbons(m, w, start, end, seed):
    """Five storeys of clear, blinded and etched panes with slim yellow piers."""
    rng = Random(seed)
    span, mid = end-start, (start+end)/2
    low, floor = 21.4, 4.36
    w.panel(mid, low, span, floor*5, TEAL, .05)
    n = round(span/1.55)
    bay = span/n
    for f in range(5):
        z = low+f*floor
        w.panel(mid, z+3.52, span, .84, BAND, .13)
        i = 0
        while i < n:
            run = min(n-i, rng.choice((2, 3, 3, 4)))
            w.panel(start+(i+run/2)*bay, z+.06, run*bay-.08, 3.46, DARK, .08)
            for j in range(i, i+run):
                r = rng.random()
                s = start+(j+.5)*bay
                if r < .24:
                    w.panel(s, z+.12, bay-.16, 3.3, ROOM, .11)
                elif m.detail and r < .52:
                    w.panel(s, z+1.45, bay-.16, 1.98, "a9b9b8", .11)
            i += run
            if rng.random() < .3 and i < n:
                w.panel(start+i*bay+.36, z+.03, .56, 3.49, "e2cb86", .12)
            i += rng.choice((1, 1, 2))
        if m.detail:
            w.panel(mid, z+.82, span, .09, STEEL, .16)
            w.box(mid, z+3.45, span, .22, .1, BAND, .16)
    if m.detail:
        for i in range(n+1):
            w.panel(start+min(max(i*bay, .05), span-.05), low, .08, floor*5, SLATE, .145)


def block(m):
    """Tiled frame above the street, with a true parapet around the plant deck."""
    ring = [(W, S), (E, S), (E, N), (W, N)]
    inner = [(W+.9, S+.9), (E-.9, S+.9), (E-.9, N-.9), (W+.9, N-.9)]
    m.sides(ring, SOFFIT, ring, TOP, TILE)
    m.cap(ring, TOP, "e6dccb", [inner])
    m.sides(inner[::-1], DECK, inner[::-1], TOP, CREAM)
    m.cap(inner, DECK, "e7e8e4")
    # The underside shows wherever the lower glass is set back.
    m.quad((W, N, SOFFIT), (E, N, SOFFIT), (E, S, SOFFIT), (W, S, SOFFIT), washed("cdb191"))
    south, east, north, west = m.walls(ring)
    if m.detail:
        # Long ceramic planks read as fine courses, not masonry blocks.
        for w in (south, east, north, west):
            for z in [19.6, 20.2, 20.8]+[43.7+.62*i for i in range(5)]:
                w.panel(w.length/2, z, w.length, .06, JOINT, .025)
        for w, a, b in ((west, 85.3, 94.3), (south, 0, 3.9), (south, 31.3, 34.4),
                        (north, 0, 2.9), (east, 0, 14.7), (east, 91.1, 94.3)):
            for i in range(36):
                w.panel((a+b)/2, 21.4+.62*i, b-a, .06, JOINT, .025)
    ribbons(m, west, .12, 85.2, 285)
    ribbons(m, north, 3.0, north.length-.12, 131)
    ribbons(m, east, 14.8, 91.0, 41)
    # South rooms sit between sunshades, under a full-storey intake louvre.
    a, b = 4.0, 31.2
    mid, span = (a+b)/2, b-a
    south.panel(mid, 22.2, span, 21.1, LOUVRE, .05)
    rng = Random(77)
    n = 18
    for f in range(4):
        z = 22.35+4.3*f
        south.panel(mid, z, span, 2.55, DARK, .09)
        for i in range(n):
            s = a+(i+.5)*span/n
            r = rng.random()
            if r < .2:
                south.panel(s, z+.1, span/n-.16, 2.35, ROOM, .12)
            elif r < .45:
                south.panel(s, z+.1, span/n-.16, 2.35, TEAL, .12)
        if m.detail:
            for j in range(4):
                south.box(mid, z+2.72+j*.4, span, .34, .1, BAND, .2)
    if m.detail:
        for j in range(8):
            south.panel(mid, 39.65+j*.45, span, .13, SLATE, .1)
        for i in range(n+1):
            south.panel(a+i*span/n, 22.2, .09, 21.1, SLATE, .15)
        # Fine open joints divide the overhang and its intake grilles.
        for i in range(12):
            x = -21.3+i*2.0
            m.quad((x, 36.9, 18.96), (x+1.85, 36.9, 18.96),
                   (x+1.85, 34.0, 18.96), (x, 34.0, 18.96), SLATE)
    else:
        m.quad((-21.3, 36.9, 18.96), (2.6, 36.9, 18.96), (2.6, 34, 18.96), (-21.3, 34, 18.96), SLATE)
    for i in range(6):
        for y in (37.8, 33.0):
            x = -23+i*5.2
            m.quad((x-.24, y+.16, 18.95), (x+.24, y+.16, 18.95),
                   (x+.24, y-.16, 18.95), (x-.24, y-.16, 18.95), lit("ffe2b0"))


def podium(m):
    """Labs behind channel glass, the clear corner and the service portal."""
    core = [(GW, S+.8), (E-.05, S+.8), (E-.05, BACK), (GW, BACK)]
    m.sides(core, -3, core, SOFFIT, DARK)
    south, east, north, west = m.walls(core)
    # Rear wall of the atrium, with open galleries at three levels.
    north.panel(north.length/2, .3, north.length, 18.7, glow("e0b987"), .05)
    for z in (5.2, 10.2, 14.8):
        north.box(north.length/2, z, north.length, 2.2, .55, "eee5d3", 1.1)
        north.panel(north.length/2, z-2.3, north.length-5, 1.9, washed("c08a52"), .09)
    # Four projecting bays of ribbed glass divided by dark slots.
    for i in range(4):
        s = 3.6+i*7.75
        west.box(s, -3, 5.7, .75, 22, CHANNEL, .375)
        for z in (.1, 9.8, 18.5):
            west.panel(s, z, 5.74, .28, STEEL, .81)
        if m.detail:
            for j in range(1, 12):
                west.panel(s-2.85+j*.475, .4, .07, 18.1, "86ada7", .79)
        slot = s+3.87
        for z in (.7, 5.2, 10.4, 14.9):
            west.panel(slot, z, 1.7, 3.6, ROOM if (i+int(z)) % 4 == 1 else DARK, .06)
            west.panel(slot, z-.45, 1.95, .28, STEEL, .09)
    # Curtain-walled corner at Tech Place.
    for w, a, b in ((west, 31.4, west.length), (south, 0, 6.3)):
        c, d = (a+b)/2, b-a
        n = round(d/1.55)
        for k, z in enumerate((-.1, 4.5, 9.2, 13.9)):
            w.panel(c, z+3.5, d, .75, TEAL, .06)
            w.panel(c, z+4.2, d, .16, STEEL, .11)
            for i in range(n):
                if (i*3+k*5) % 7 == 2:
                    w.panel(a+(i+.5)*d/n, z+.2, d/n-.14, 3.2, ROOM, .06)
        for i in range(n+1) if m.detail else (0, n):
            w.panel(a+min(max(i*d/n, .06), d-.06), -.2, .1, 19.1, STEEL, .13)
    # Courtyard elevation, facts not photographed, kept quiet.
    for z in (4.4, 9.2, 14.0, 18.3):
        east.panel(east.length/2, z, east.length, .7, CREAM, .06)
    if m.detail:
        east.row(9, -.5, 19.4, .5, CREAM, out=.09)

    # The deep portal steps out from the block on Tech Place.
    x0, x1, y0 = -19.8, 8.9, S-2.2
    m.box((x0+x1)/2, S-.7, -3, x1-x0, 3.0, 21.1, TILE, bottom=False)
    face = m.wall((x0, y0), (x1, y0))
    a, b = 3.9, 25.6
    c, d, n = (a+b)/2, b-a, 14
    face.panel(c, -.4, d, 16.0, DARK, .05)
    face.panel(c, 4.6, d, .85, CREAM, .1)
    for z in (8.9, 12.2):
        face.panel(c, z, d, .15, STEEL, .11)
    for i in range(n):
        if i in (2, 3, 7, 11):
            face.panel(a+(i+.5)*d/n, 9.2, d/n-.14, 2.8, ROOM, .08)
    face.panel(a+12.8, -.4, 6.4, 4.5, metal("b2b4ae"), .1)
    if m.detail:
        for i in range(n+1):
            face.panel(a+min(max(i*d/n, .06), d-.06), 5.4, .1, 10.2, STEEL, .13)
        for i in range(1, 8):
            face.panel(a+12.8, -.4+i*.55, 6.4, .07, SLATE, .13)


def atrium(m):
    """Four-storey room seen through one skin of clear glass on each street."""
    room = [(GW, BACK), (E-.1, BACK), (E-.1, GN), (GW, GN)]
    m.prism(room, -3, .85, "b8b4aa", "cfb089")
    m.quad((GW, GN, 18.9), (E-.1, GN, 18.9), (E-.1, BACK, 18.9), (GW, BACK, 18.9), glow("d99c60"))
    # Courtyard wall south of the vault, finished on both faces.
    m.quad((E-.05, BACK, -3), (E-.05, VS, -3), (E-.05, VS, 19), (E-.05, BACK, 19), DARK)
    m.quad((E-.3, VS, .3), (E-.3, BACK, .3), (E-.3, BACK, 18.9), (E-.3, VS, 18.9), glow("dcb88a"))
    # Glass closes the narrow gap above the vault.
    m.quad((E-.1, VS, 15.9), (E-.1, GN, 15.9), (E-.1, GN, 19), (E-.1, VS, 19), TEAL)
    for y in (29.6, 20.8, 12, 3.2, -5.6):
        m.column(-23.6, y, .3, .55, 18.6, "dfe5dd", 10 if m.detail else 6, cap=False)
    for x in (-13.8, -3.4):
        m.column(x, 29.6, .3 if x < -10 else 12.3, .5, 18.6 if x < -10 else 6.6,
                 "dfe5dd", 10 if m.detail else 6, cap=False)
    for a, b in (((-23.2, .5), (-14.2, 18.6)), ((-14.2, .5), (-23.2, 18.6))):
        m.beam((a[0], 30.2, a[1]), (b[0], 30.2, b[1]), .42, "d3dfd8", 4)
    # Main stair rises to the theatre level.
    for x in (-17.6, -13.6):
        a, b = (x, 3.5, .9), (x, -11.8, 10.4)
        m.quad((x-1.2, a[1], a[2]), (x+1.2, a[1], a[2]), (x+1.2, b[1], b[2]), (x-1.2, b[1], b[2]), "8e9da0")
        m.quad((x-1.2, b[1], b[2]-.7), (x-1.2, a[1], a[2]-.1), (x-1.2, a[1], a[2]+1), (x-1.2, b[1], b[2]+1), "eee9dc")
    pane = clear_glass("86b9ae")
    m.quad((GW, GN, .3), (GW, BACK, .3), (GW, BACK, 19), (GW, GN, 19), pane)
    m.quad((-9.0, GN, 6.4), (GW, GN, .3), (GW, GN, 19), (-9.0, GN, 19), pane)
    m.quad((E, GN, 16), (-9.0, GN, 6.4), (-9.0, GN, 19), (E, GN, 19), pane)
    west = m.wall((GW, GN), (GW, BACK))
    north = m.wall((E, GN), (GW, GN))
    for z in (.85, 4.6, 9.2, 13.8, 18.7):
        west.panel(west.length/2, z, west.length, .13, SLATE, .05)
        clear = {0: 16.6, 1: 16.1, 2: 14.9, 3: 8.2}.get(round(z/4.6), 0)
        north.panel((clear+north.length)/2, z, north.length-clear, .13, SLATE, .05)
    count = 24
    for i in range(count+1):
        if m.detail or i % 6 == 0:
            west.panel(min(max(i*west.length/count, .06), west.length-.06), .3, .09, 18.6, SLATE, .07)
    for i in range(18):
        x = E-(i+1)*(E-GW)/18
        if m.detail or i % 6 == 5:
            foot = max(.3, crown(x)+.1) if x > -10.1 else .3
            north.panel(min(E-x, north.length-.06), foot, .09, 18.9-foot, SLATE, .07)
    if m.detail:
        # Point fixings give the frameless wall its close grid.
        for i in range(1, count):
            for z in (4.66, 9.26, 13.86):
                west.box(i*west.length/count, z-.1, .3, .12, .2, STEEL, .12)
    # Entrance and its cantilevered glass awning on Jay Street. No lettering.
    door = 33.5
    west.box(door, .3, 8.2, .8, 3.3, SLATE, .4)
    for i in range(6):
        west.panel(door-3.4+i*1.36, .45, 1.16, 2.8, ROOM if i in (1, 2, 4) else DARK, .84)
    west.box(33, 5.05, 23, 3.3, .13, "93abac", 1.65)
    west.box(33, 4.86, 23, .16, .34, SLATE, 3.25)
    for i in range(9 if m.detail else 3):
        west.box(21.8+i*(2.8 if m.detail else 11.2), 4.72, .16, 3.2, .34, SLATE, 1.6)
    for y in (20, 0):
        m.light(-16, y, 4, 11, "ffc583")
    m.light(GW-1.6, -1.6, 4.4, 6, "ffcf90")
    m.light(-6, 35.5, 17.5, 11, "ffd09a")


def theatre(m):
    """Orange tile wraps the hall; translucent channel glass fills its end."""
    for (a, h), (b, k) in zip(VAULT, VAULT[1:]):
        paint = ORANGE if b <= 9 else "e39a80"
        m.quad((b, VS, k), (b, VN, k), (a, VN, h), (a, VS, h), paint)
    rim, y = .85, VN-.85
    # Thick metal hood around the north end.
    lower = [(max(-9.35, x+.85) if h < 9 else x+(.55 if x < 0 else 0),
              h if h < 0 else h-(.35 if h < 9 else rim)) for x, h in VAULT]
    for (a, b), (c, d) in zip(zip(VAULT, VAULT[1:]), zip(lower, lower[1:])):
        m.quad((b[0], VN, b[1]), (d[0], VN, d[1]), (c[0], VN, c[1]), (a[0], VN, a[1]), STEEL)
        m.quad((d[0], VN, d[1]), (d[0], y, d[1]), (c[0], y, c[1]), (c[0], VN, c[1]), ORANGE)
    # Strips cut exactly to the curve: a translucent field and a tiled shoulder.
    xs = sorted({x for x, _ in lower if x > -9.3} | {-9.35, 26.5})

    def under(x):
        for (a, h), (b, k) in zip(lower, lower[1:]):
            if a <= x <= b and b > a:
                return h+(k-h)*(x-a)/(b-a)
        return lower[-1][1]
    for a, b in zip(xs, xs[1:]):
        for low, high, paint in ([(-3, 1.1, TILE), (1.1, 99, CHANNEL)] if b <= 26.5 else
                                 [(-3, 7.6, TILE), (7.6, 10.4, LOUVRE), (10.4, 99, CHANNEL)]):
            u, v = min(high, under(a)), min(high, under(b))
            if u > low or v > low:
                u, v = max(u, low), max(v, low)
                m.quad((b, y, low), (a, y, low), (a, y, u), (b, y, v), paint)
    # The hall's light falls through some, not all, of the glass bays.
    levels = (1.1, 5.0, 8.9, 12.8)
    edges = [-8.2+4.95*i for i in range(8)]
    for i, (a, b) in enumerate(zip(edges, edges[1:])):
        for j, z in enumerate(levels):
            high = min(z+3.72, under(max(a, -9))-.15, under(min(b, 41))-.15)
            if high-z > 1.2 and (i, j) not in ((0, 2), (2, 0), (3, 2), (4, 1), (4, 3), (6, 0), (6, 2)):
                m.quad((b-.14, y+.05, z+.16), (a+.14, y+.05, z+.16),
                       (a+.14, y+.05, high), (b-.14, y+.05, high), washed("dcdcba"))
        if m.detail:
            for k in range(1, 10):
                x = a+k*.495
                m.quad((x+.03, y+.08, 1.2), (x-.03, y+.08, 1.2),
                       (x-.03, y+.08, under(x)-.05), (x+.03, y+.08, under(x)-.05), "87aea7")
    for x in edges:
        top = under(x)
        m.quad((x+.09, y+.11, 1.1), (x-.09, y+.11, 1.1), (x-.09, y+.11, top), (x+.09, y+.11, top), STEEL)
    for z in levels:
        left = next(x/10 for x in range(-92, 200) if under(x/10) > z+.2)
        right = 26.5 if z < 10 else 38 if under(38) > z+.2 else 33
        m.quad((right, y+.13, z), (left, y+.13, z), (left, y+.13, z+.2), (right, y+.13, z+.2), STEEL)
    if m.detail:
        for z in range(6):
            m.quad((VE-.15, y+.05, 7.8+z*.43), (26.7, y+.05, 7.8+z*.43),
                   (26.7, y+.05, 7.95+z*.43), (VE-.15, y+.05, 7.95+z*.43), SLATE)
    # Court and lane elevations.
    for (a, h), (b, k) in zip(VAULT, VAULT[1:]):
        m.quad((a, VS, -3), (b, VS, -3), (b, VS, max(-3, k)), (a, VS, max(-3, h)),
               washed("d9c8ab") if b <= 4 else TILE)
    east = m.wall((VE, VS), (VE, VN))
    east.panel(east.length/2, -3, east.length, 15.9, TILE, 0)
    east.panel(east.length/2, 12.35, east.length, .55, ORANGE, .08)
    for s in (5.5, 16.5, 28):
        east.panel(s, -1.6, 2.2, 2.7, SLATE, .06)
    for y0 in (21.0, 24.4, 27.8):
        m.box(28.6, y0, 15.7, 3.2, 1.9, .75, "e8ab95", bottom=False)
    m.box(23.7, 24.3, 16.2, 1.6, 1.3, 1.2, STEEL, bottom=False)
    if m.detail:
        for x, y0 in ((11.8, 36.2), (16, 36.2), (28, 36), (9.8, 7)):
            m.box(x, y0, crown(x)-.1, 1.3, .8, .24, SLATE, bottom=False)


# West, east, south, north, height of plant grouped from laser returns.
PLANT = [
    (-19, -16.2, 25.4, 30.4, 48.7), (-19, -16.2, 22.4, 25.4, 49.8),
    (-19, -16.2, -1.2, 2.3, 49.8), (-19, -16.2, -6.6, -1.2, 48.4),
    (-23.4, -17.2, -13.2, -6.9, 49.9), (-24.5, -15.6, -16.0, -13.2, 48.0),
    (-14.4, 3.4, -13.0, -5.7, 50.0), (-10, 2.4, -5.7, -2.8, 48.6),
    (-9.9, -7.1, -21, -17.8, 49.8), (-7.1, 4.4, -20.4, -17.0, 48.4),
    (-4, 4.5, -25.4, -21.2, 49.9), (-13, -10, -28.6, -25.4, 49.8),
    (-10, -2.6, -29, -25.4, 48.5), (-1, 3.3, -46.2, -27.4, 54.9),
    (-2.6, -1, -46.2, -34.6, 51.2), (-23.6, -20.4, -35.2, -30, 49.9),
    (-14.4, -7.0, -46, -36, 49.0), (-11.4, -5.6, -36, -32.4, 48.0),
    (-23.4, -15.7, -45.0, -40.0, 48.8), (-17.8, -15.8, -56+1.8, -46, 48.6),
    (-13, -8.6, -53.4, -46.6, 48.3), (-7, -4, -52.8, -48, 47.6),
]


def plant(m):
    pale, grey = "e3e4df", metal("a9b4b8")
    for i, (a, b, c, d, z) in enumerate(PLANT):
        paint = grey if i in (3, 5, 9, 13, 14, 19, 20) else pale
        m.box((a+b)/2, (c+d)/2, DECK, b-a, d-c, z-DECK, paint, bottom=False)
        if m.detail and i in (4, 6, 13, 16):
            for w in m.walls(rectangle((a+b)/2, (c+d)/2, b-a, d-c)):
                w.panel(w.length/2, DECK+.9, w.length-1, min(2.2, z-DECK-1.3), LOUVRE, .06)
                for j in range(1, 5):
                    w.panel(w.length/2, DECK+.9+j*.42, w.length-1, .1, SLATE, .1)
    # Paired laboratory exhausts are the clearest round forms on the deck.
    for x in (-20.6, -17.5):
        m.column(x, -42.6, 48.8, 1.25, 1.5, grey, 14 if m.detail else 7, .92)
        m.column(x, -42.6, 50.3, .92, 3.3, STEEL, 14 if m.detail else 7, cap=SLATE)
    if m.detail:
        for x, y, z in ((-9, -9.4, 50), (-3, -9.4, 50), (0, -23.3, 49.9), (-10.7, -40, 49), (-10.7, -43.5, 49)):
            m.column(x, y, z, 1.05, .35, STEEL, 12, cap=SLATE)
        for y in (-44, -40.5, -37, -33.5, -30):
            m.box(1.15, y, 54.9, 4.3, .16, .1, STEEL, bottom=False)
        for x, y in ((-4, 22.4), (-7.6, 22), (-3.8, 13), (-20.5, 12), (-12, 9)):
            m.box(x, y, DECK, 1.1, 1.1, .9, STEEL, bottom=False)


def flag(m):
    x, y = -30.4, 21.5
    m.column(x, y, -.6, .13, 13, STEEL, 6, .07)
    if m.detail:
        m.box(x, y, 12.4, .3, .3, .22, metal("d8b969"))
    # Hanging cloth with a plain blue canton and broad stripes.
    w = m.wall((x, y), (x+.75, y-1.5))
    for back in (False, True):
        v = m.wall(w.b, w.a) if back else w
        c = v.length/2
        for i in range(5):
            v.panel(c, 9.6+i*.48, v.length, .48, "b64a4a" if i % 2 == 0 else "eee9df", .03)
        v.panel(c+(.45 if back else -.45), 10.95, .8, 1.05, "3b4f7c", .06)


def build(m):
    atrium(m)
    podium(m)
    theatre(m)
    block(m)
    plant(m)
    flag(m)
