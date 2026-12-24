"""The Northshore · 110 San Antonio Street, Austin, Texas.

Local x runs east along Second Street and y north along San Antonio Street.
Heights below are metres above the lowest kerb, as measured in the lidar, and
RISE moves them to the map's ground at the middle of the block.
"""
from math import sin, pi
from art import (brick, curtain, edges, glass, lit_stone, metal, turf, warm,
                 washed, water, window)

RISE = 1.5

PLACE = dict(
    name="The Northshore", at=[-97.7494886, 30.2653284], angle=-17.6,
    group="building", order=101, detail=67,
    view=[0, 2, 50, 17.55, 57, 38],
    anchor=[26, 18, 128],
    replace=[[0, 0, 3, 3]],
    clear=[[(-38, -33.5), (13, -33.5), (13, -43.5), (39, -43.5), (39, 38), (-40, 38)],
           [(-39.5, -45), (-18, -45), (-13, -35), (-39.5, -35)]])

STONE = "ddd8cb"
DARK = brick("51545a")
PANE = glass("3d5d70")
VOID = "262c31"
SLAB = "d3cfc3"
RAIL = glass("7d9aa5")
ROOF = "c3c2bb"
GREY = metal("5a6268")
WINE = "74463a"

# Bay kinds along the long residential faces: glass, brick and balcony stack.
RHYTHM = "gbgOgbgbgOgbbgOgbg"


def occupied(i, j, seed):
    """The same scattered rooms are in use at either level of detail."""
    return (i*i*7 + j*11 + i*j*5 + seed*3) % 29 in (2, 9, 17)


def build(m):
    def h(value):
        return value-RISE

    def block(x0, y0, x1, y1, z, top, paint, cap=ROOF):
        m.prism([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], h(z), h(top), paint, cap)

    def solid(x0, y0, x1, y1, z, top, paint, cap=None, bottom=False):
        m.box((x0+x1)/2, (y0+y1)/2, h(z), x1-x0, y1-y0, top-z, paint, top=cap, bottom=bottom)

    def homes(w, a, b, z, top, floors, seed, out=0, pattern=RHYTHM, balcony=.95):
        """Brick and glass bays between pale slab edges, with stacked balconies."""
        n = max(2, round((b-a)/3.4))
        wide = (b-a)/n
        storey = (top-z)/floors
        for i in range(n):
            kind = pattern[(i+seed) % len(pattern)]
            s = a+wide*(i+.5)
            if kind == "b":
                w.panel(s+wide*.12, h(z), wide*.7, top-z, DARK, out+.07)
            elif kind == "O":
                w.panel(s, h(z), wide, top-z, VOID, out+.07)
            for j in range(floors):
                base = h(z+j*storey)
                if occupied(i, j, seed):
                    width = wide*(.24 if kind == "b" else .43)
                    x = s-wide*.35 if kind == "b" else s-wide*.18
                    w.panel(x, base+.5, width, storey-.95, warm("71827f"), out+.12)
                if kind == "O" and m.detail:
                    w.box(s, base-.12, wide*.94, balcony, .22, SLAB, out+balcony/2)
                    w.panel(s, base+.1, wide*.94, 1.02, RAIL, out+balcony)
            if m.detail and kind == "g":
                w.panel(s+wide*.12, h(z), .1, top-z, GREY, out+.14)
        for j in range(floors):
            w.panel((a+b)/2, h(z+j*storey)-.24, b-a, .56, SLAB, out+.17)

    def frame(w, a, b, z, top, post=1.45, beam=1.75, depth=1.0, left=True, right=True):
        """The oversized pale portal around a stack of homes."""
        out = depth/2-.25
        w.box((a+b)/2, h(top-beam), b-a, depth, beam, STONE, out)
        for on, s in ((left, a+post/2), (right, b-post/2)):
            if on:
                w.box(s, h(z), post, depth, top-beam-z, STONE, out, top=False)

    def prow(x0, x1, y, z, top, floors, seed):
        """Glass lakefront bay between two recessed stacks of corner balconies."""
        storey = (top-z)/floors
        notch, deep, fin = 3.9, 2.5, 1.1
        front = m.wall((x0+notch, y-.35), (x1-notch, y-.35))
        n = round(front.length/1.55)
        for j in range(1, floors+1):
            front.panel(front.length/2, h(z+j*storey)-.62, front.length, .62, GREY, .08)
        if m.detail:
            for i in range(n+1):
                front.panel(front.length*i/n, h(z), .09, top-z, metal("80929b"), .12)
        for x, side in ((x0+(fin+notch)/2, 0), (x1-(fin+notch)/2, 1)):
            for j in range(floors):
                base = h(z+j*storey)
                if m.detail:
                    m.box(x, y+deep/2, base-.12, notch-fin, deep, .24, SLAB)
                    w = m.wall((x-(notch-fin)/2, y), (x+(notch-fin)/2, y))
                    w.panel(w.length/2, base+.12, w.length, 1.03, RAIL, .03)
                else:
                    m.quad((x-1.4, y, base-.2), (x+1.4, y, base-.2),
                           (x+1.4, y, base+.32), (x-1.4, y, base+.32), SLAB)
                if (j*7+side*4+seed) % 10 == 3:
                    w = m.wall((x-.95, y+deep), (x+.95, y+deep))
                    w.panel(w.length/2, base+.35, w.length, 2.1, warm("6c7b7c"), .05)

    def tier(y0, z, top, floors, seed, crown, west, south_from=None):
        """One step of the tower. Each upper tier retreats from the lake."""
        x0, x1, y1 = 13.9, 38.7, 38.7
        n, d, f = 3.9, 2.5, 1.1
        ring = [(x0, y0), (x0+f, y0), (x0+f, y0+d), (x0+n, y0+d), (x0+n, y0-.35),
                (x1-n, y0-.35), (x1-n, y0+d), (x1-f, y0+d), (x1-f, y0), (x1, y0),
                (x1, y1), (x0, y1)]
        foot = z if south_from is None else south_from
        for i, (a, b) in enumerate(edges(ring)):
            paint = (curtain("47667a") if i == 4 else STONE if i in (0, 8) else
                     curtain("4a6472") if i == 10 else PANE if i in (9, 11) else VOID)
            m.quad((*a, h(foot)), (*b, h(foot)), (*b, h(top)), (*a, h(top)), paint)
        m.cap(ring, h(top), ROOF)
        prow(x0, x1, y0, foot, top, floors if south_from is None else 8, seed)
        # West and east portals reach past the main face and finish as thin fins.
        a = m.wall((x0, y1), (x0, y0))
        b = m.wall((x1, y0), (x1, y1))
        span = y1-y0
        homes(a, 0 if z > 40 else 21, span-1.3, z, top, floors, seed)
        homes(b, 1.3, span, z, top, floors, seed+5)
        frame(a, max(0, span-west), span, z, crown, left=west < span)
        frame(b, 0, min(span, west), z, crown, right=west < span)
        # Second Street end, with solid slab edges.
        c = m.wall((x1, y1), (x0, y1))
        for j in range(floors):
            c.panel(c.length/2, h(z+j*(top-z)/floors)-.24, c.length, .56, SLAB, .1)
        for s in (.7, c.length*.36, c.length*.64, c.length-.7):
            c.panel(s, h(z), 1.4, top-z, STONE if s < 2 or s > 22 else DARK, .13)

    def trellis(x0, y0, x1, y1, roof, top):
        """Open steel shades above the rows of rooftop condensers."""
        solid(x0+.6, y0+.6, x1-.6, y1-.6, roof+.02, top-.75, "7b8286", "4b5257")
        n = round((x1-x0)/1.25)
        if m.detail:
            for i in range(n+1):
                x = x0+(x1-x0)*i/n
                solid(x-.13, y0, x+.13, y1, top-.3, top, "50585e")
            for y in (y0+.15, y1-.15):
                solid(x0, y-.13, x1, y+.13, top-.55, top-.3, "50585e")
                for x in (x0+.2, (x0+x1)/2, x1-.2):
                    solid(x-.12, y-.12, x+.12, y+.12, roof, top-.55, "50585e")

    # ---------------------------------------------------------------- tower
    tier(-34.4, 28.1, 44.5, 5, 2, 45.75, 33.5, 18)
    tier(-18.4, 44.5, 88.4, 14, 6, 89.7, 36.4)
    tier(-2.6, 88.4, 124.3, 12, 11, 126.9, 41.3)
    # Parapets between the two fins.
    for y, z, top in ((-34.75, 44.5, 45.3), (-18.75, 88.4, 89.3), (-2.95, 124.3, 126.4)):
        solid(17.8, y, 34.8, y+.4, z, top, GREY)
    solid(13.9, 38.2, 38.7, 38.7, 124.3, 126.9, STONE)
    # Shoulders of the tower below the residential floors.
    for a, b in (((38.7, 24), (38.7, 38.7)), ((38.7, 38.7), (13.9, 38.7))):
        w = m.wall(a, b)
        w.panel(w.length/2, h(-1), w.length, 19, glass("49636f"), 0)
    east = m.wall((38.7, -34.4), (38.7, 38.7))
    homes(east, 0, 73.1, 18, 28.1, 3, 4)
    frame(east, 0, 33.5, 18, 29, beam=.1, right=False)
    north = m.wall((38.7, 38.7), (13.9, 38.7))
    north.box(12.4, h(8.3), 24.8, .7, 1.1, STONE, .3)
    for i in range(9):
        north.panel(.5+23.8*i/8, h(2), .6, 26, STONE, .1)
    if m.detail:
        for j in range(1, 6):
            north.panel(12.4, h(8.8+j*3.2), 24.8, .4, GREY, .07)

    # Rooftop plant follows the measured high points.
    solid(18, 13.8, 26.1, 22, 124.3, 129.6, "aeb3b2", "d0d0ca")
    solid(28.2, 12.8, 31.4, 27, 124.3, 128.3, "8c9496", "c1c4c1")
    solid(22, -.4, 32.6, 3, 124.3, 128.25, "a6acac", "c8cac5")
    if m.detail:
        for x in (20, 24):
            m.column(x, 25.2, h(124.3), 1.05, 1.5, GREY, 10)
        for i in range(5):
            for j in range(3):
                solid(18.2+j*1.9, 27.5+i*1.9, 19.5+j*1.9, 28.8+i*1.9, 124.3, 125.35, "767f83")
                solid(33+j*1.4, 20+i*2.7, 34+j*1.4, 21.4+i*2.7, 124.3, 125.35, "767f83")
    trellis(20, -14.8, 33, -5.6, 88.4, 90.9)
    trellis(18.5, -31, 34.4, -22.6, 44.5, 47)

    # ------------------------------------------- lakefront and east shoulder
    low = [(12, -44.3), (39.9, -44.3), (39.9, 24), (38.75, 24), (38.75, -34.4), (12, -34.4)]
    m.prism(low, h(-4), h(17.9), DARK, "bdb8aa")
    for a, b, seed in ((low[0], low[1], 3), (low[1], low[2], 8), (low[5], low[0], 1)):
        w = m.wall(a, b)
        n = max(2, round(w.length/3.45))
        step = w.length/n
        w.panel(w.length/2, h(.4), w.length-.8, 3.9, glass("2f4a58"), .06)
        w.box(w.length/2, h(17.4), w.length+.3, .55, 1.0, STONE, .1)
        w.box(w.length/2, h(4.7), w.length, .8, .5, STONE, .3)
        for i in range(n):
            for j in range(3):
                paint = warm("7d8a86") if occupied(i, j, seed) else PANE
                if m.detail or paint[1] == 72:
                    w.panel(step*(i+.5), h(6.3+j*3.75), step*.62, 2.45, paint, .07)
            if m.detail:
                w.panel(step*i+.2, h(.4), .3, 4.3, GREY, .11)
        if not m.detail:
            for j in range(3):
                w.panel(w.length/2, h(6.3+j*3.75), w.length*.94, 2.45, glass("485862"), .04)
    if m.detail:
        # Furnished terrace at the foot of the glass prow.
        for x in (15, 21, 27, 33, 37):
            solid(x, -36.6, x+2.6, -35.6, 17.9, 18.8, "6e6a5e", turf("6b8752"))
        for x in (18, 25, 31):
            m.column(x, -39.5, h(17.9), 1.35, .16, "8c8375", 10)

    # ------------------------------------------------------- north-west wing
    x0, y0, x1, y1 = -40.5, 18, 13.9, 38.9
    block(x0, y0, x1, y1, -4, 44.7, PANE)
    street = m.wall((x1, y1), (x0, y1))
    west = m.wall((x0, y1), (x0, y0))
    court = m.wall((x0, y0), (x1, y0))
    homes(street, 0, 54.4, 28.7, 44.7, 5, 3)
    homes(west, 1.4, 19.5, 28.7, 44.7, 5, 1, pattern="gbgbggbg")
    homes(court, 3, 54.4, 28.7, 44.7, 5, 7, balcony=1.5, pattern="gbOObgOObgO")
    frame(street, 0, 54.4, 27.6, 45.65, left=False)
    frame(west, 0, 20.9, 27.6, 45.65)
    court.box(27.2, h(43.9), 54.4, .8, 1.75, STONE, .15)
    court.box(.9, h(24), 1.8, .8, 19.9, STONE, .15)
    # The end wall is a pale stone frame around one great office window.
    west.box(10.45, h(-4), 20.9, .5, 31.6, STONE, .1)
    west.panel(10.45, h(9), 16.6, 14.4, glass("34505f"), .39)
    west.panel(10.45, h(24.6), 20.9, 2.5, glass("2f444f"), .39)
    west.panel(7.5, h(1), 11, 5.7, glass("34505f"), .39)
    west.box(7.5, h(6.8), 12.4, 2.2, .35, GREY, 1.1)
    street.panel(27.2, h(9.3), 54.4, 17.6, curtain("47616f"), .06)
    street.box(27.2, h(8.2), 54.4, .8, 1.1, STONE, .2)
    street.panel(27.2, h(26.7), 54.4, .9, STONE, .16)
    for i in range(9):
        street.panel(.7+53*i/8, h(1), 1.0, 25.9, STONE, .18)
    for i in (1, 4, 6):
        street.panel(4+53*i/8, h(2.4), 4.6, 4.5, window("827866"), .11)
    if m.detail:
        for j in range(1, 5):
            street.panel(27.2, h(9.3+j*3.55), 54.4, .45, GREY, .1)
            west.panel(10.45, h(9+j*2.88), 16.6, .16, GREY, .44)
        for i in range(1, 7):
            west.panel(2.15+i*16.6/7, h(9), .14, 14.4, GREY, .44)
        for i in range(32):
            street.panel(1.7*(i+.5), h(9.3), .12, 17.4, GREY, .13)
    for z in (35.1, 38.3):
        solid(-20, 16.2, 13.9, 18, z-.15, z+.12, SLAB, bottom=True)
        court.panel(37.2, h(z+.12), 33.9, 1.05, RAIL, 1.78)
    # Roof units, a pale stair head and a long steel shade.
    solid(-39.8, 20, -36.2, 27, 44.7, 47.3, "777d80", "d4d3cc")
    solid(-31, 25, -27, 34, 44.7, 48, "a4abab", "c4c7c4")
    solid(-24.6, 23, -21.2, 33.6, 44.7, 47, "8e9799", "b9bebc")
    trellis(-19.5, 22, 11, 34, 44.7, 46.95)

    # -------------------------------------------- garage, screen and car deck
    sw, se, ne, nw = (-38.1, -34.2), (12, -34.2), (13.9, 18), (-37, 18)
    m.prism([sw, se, ne, nw], h(-4), h(24.05), "5d6365", "b8b5ac")
    deck = [(-18.2, -34.2), (13.9, -34.2), (13.9, 18), (-37, 18), (-37, 12.6), (-18.2, 12.6)]
    m.prism(deck, h(24.05), h(28.1), "6a7074", "c9bda8")
    inner = m.wall((-18.2, 12.6), (-18.2, -34.2))
    for i in range(7):
        inner.panel(5+i*6, h(24.6), 4.9, 2.3, "24292c", .05)
    solid(-38.1, -34.2, -18.2, -33.8, 24.05, 25.25, "9fa4a4")
    solid(-37.95, -33.8, -37.4, 12.6, 24.05, 25.25, "9fa4a4")
    if m.detail:
        for i in range(17):
            for x in (-34.6, -21.8):
                y = -30.5+i*2.6
                solid(x-2.4, y, x+2.4, y+.11, 24.05, 24.08, "e6e4da")

    screen = "b3babb"
    # The second face takes up the wave where the first one leaves the corner.
    turn = 2*pi*(m.wall(nw, sw).length-4.2)/17.2
    for (a, b), phase in (((nw, sw), 0), ((sw, se), turn)):
        w = m.wall(a, b)
        start = 4.2 if phase == 0 else 0
        length = w.length-start
        n = round(length/(2.15 if m.detail else 4.3))
        w.panel(start+length/2, h(9), length, 15.8, "4c5254", .05)
        def edge(k, i, low):
            # Alternating crests open pockets between the three bands.
            q = i/n
            wave = sin(2*pi*(q*length/17.2)+phase+k*2.3)
            return (h(8.7+k*5.45+.75*wave) if low else h(8.7+k*5.45+4.95+.42*sin(
                2*pi*(q*length/17.2)+phase+k*2.3+1.2)), 1.5+.5*wave if low else .8)
        for k in range(3):
            for i in range(n):
                s, t = (start+length*g/n for g in (i, i+1))
                (za, oa), (zb, ob) = edge(k, i, True), edge(k, i+1, True)
                (zc, oc), (zd, od) = edge(k, i+1, False), edge(k, i, False)
                # Mitre the flared bands at the Cesar Chavez corner.
                near = 1 if phase and i == 0 else 0
                far = 1 if not phase and i == n-1 else 0
                m.quad(w.pt(s-near*oa, za, oa), w.pt(t+far*ob, zb, ob),
                       w.pt(t+far*oc, zc, oc), w.pt(s-near*od, zd, od), screen)
                if m.detail:
                    for f in (.0, .25, .5, .75):
                        def on(u, lo, o1, hi, o2, f=f):
                            return w.pt(u, lo+(hi-lo)*f, o1+(o2-o1)*f+.05)
                        def up(u, lo, o1, hi, o2, f=f+.045):
                            return w.pt(u, lo+(hi-lo)*f, o1+(o2-o1)*f+.05)
                        m.quad(on(s, za, oa, zd, od), on(t, zb, ob, zc, oc),
                               up(t, zb, ob, zc, oc), up(s, za, oa, zd, od), "80898c")
        # Small uplights in the pockets, as in the evening views.
        for k in range(1, 3):
            for i in range(int(length//17.2)+1):
                s = start+((i+.25)*17.2-(phase+k*2.3)/(2*pi)*17.2) % length
                w.panel(s, h(8.0+k*5.45), 4.2, .7, warm("a89f8b"), .3)
    # Garage entrance, lobby glass and stone below the metal waves.
    foot = m.wall(nw, sw)
    foot.panel(24, h(5.7), 36, 2.5, glass("3a515c"), .08)
    foot.panel(13, h(.2), 9, 4.2, VOID, .08)
    foot.panel(41, h(-.8), 14, 6, "c9c2b3", .1)

    # The sinuous white lip around the pool terrace.
    lip = [(-21.2, -23.4), (-20.3, -27), (-19.8, -30.6), (-21, -33.6), (-19.4, -35.7),
           (-15.4, -35.9), (-10.4, -35.1), (-5, -35), (0, -35.9), (3.8, -36.6), (6, -35.7),
           (6, -34), (-3, -32.6), (-13.4, -32.7), (-16.9, -30.6), (-17.6, -23.4)]
    m.prism(lip, h(27.35), h(28.4), lit_stone("ece9df"), bottom=True)
    south = [(-17.2, -30.4), (-13.4, -32.5), (-3, -32.4), (6, -33.8), (13.8, -33.8)]
    for a, b in zip(south, south[1:]):
        w = m.wall(a, b)
        w.panel(w.length/2, h(28.1), w.length, 1.35, RAIL, 0)

    # Pool garden. The pool lies where the laser found no return.
    pool = [(-8.4, -23), (.2, -23), (.2, -13.2), (-1.6, -10.4), (-4.8, -11), (-6.2, -14)]
    m.cap(pool, h(28.17), water("55bfd0"))
    solid(-17.6, 12.8, 10.6, 16.8, 28.1, 28.65, "a49c8c", turf("5f8148"))
    solid(-17.6, -22, -15.7, 11.8, 28.1, 29, "a49c8c", turf("557843"))
    solid(-11, 1.8, 7, 9.6, 28.1, 28.6, "a49c8c", turf("6c8c50"))
    solid(-12, -30.8, -1, -27.4, 28.1, 28.3, "a49c8c", turf("77a04f"))
    solid(-35.6, 13, -19, 15.9, 28.1, 28.7, "a49c8c", turf("5f8148"))
    solid(11, -26, 13.9, 17.8, 31.2, 31.9, STONE, bottom=True)
    for x, y, tall in ((-11, 15, 4.4), (-11, 7, 4.2), (-10.8, -1, 4.6), (3.1, 15, 4.5),
                       (3.2, 7, 4.7), (3.2, -1, 4.7), (-15.2, -26.3, 3.3), (-29, 14.4, 3.5),
                       (-21.8, 14.4, 3.6), (-16.6, 3, 3), (-16.6, -4, 3)):
        m.tree(x, y, h(28.5), tall, "oak")
    for i in range(4):
        y = -22+i*3.6
        solid(-14.8, y, -12, y+2.8, 30.5, 30.95, "35435a", bottom=True)
        if m.detail:
            for x in (-14.6, -12.2):
                solid(x-.1, y+.1, x+.1, y+2.7, 28.1, 30.5, "796a58")
    if m.detail:
        for i in range(8):
            solid(1.2, -22.4+i*1.15, 3.1, -21.7+i*1.15, 28.1, 28.5, "e5e0d4")
        for x, y in ((6, -8), (7, -14), (6.5, -20), (-7, -7.5), (0, -7)):
            m.column(x, y, h(28.1), .07, 2.3, "d0d0cb", 5)
            m.column(x, y, h(30.2), 1.5, .55, "35435a", 8, upper=.1)

    # ----------------------------------- wine-coloured corner restaurant
    shop = [(-40.2, -46), (-16.4, -46), (-11.4, -36.7), (-11.4, -34.2), (-40.2, -34.2)]
    m.prism(shop, h(-4), h(5.1), glass("324b57"), "a59c8d")
    solid(-20, -43.4, -14.8, -34.2, 5.1, 8.5, WINE, "a8a59d")
    front, slope, side = (m.wall(shop[0], shop[1]), m.wall(shop[1], shop[2]),
                          m.wall(shop[4], shop[0]))
    for w, posts in ((front, 4), (slope, 2), (side, 3)):
        size = w.length
        w.box(size/2, h(8.15), size, 1.9, 1.55, WINE, -.95)
        w.box(size/2, h(4.3), size, .5, 1.05, WINE, -.1)
        for i in range(posts):
            s = .9+(size-1.8)*i/(posts-1)
            w.box(s, h(5.3), 1.8, 1.7, 2.85, WINE, -.86, top=False)
            if m.detail and i < posts-1:
                gap = (size-1.8)/(posts-1)
                w.panel(s+gap/2, h(5.35), gap-1.8, 1.0, RAIL, .02)
        if m.detail:
            for i in range(round(size/1.7)+1):
                w.panel(min(size-.08, .08+i*1.7), h(-1), .12, 5.3, "383c3d", .05)
    for s in (4.6, 15.2):
        front.panel(s, h(.4), 3.2, 3.2, window("8d7a5f"), .04)
    m.light(-28, -47.5, h(3), 9, "ffc583")
    m.light(-42.5, 28, h(5), 9, "ffd09a")
    m.light(26, 41, h(5), 9, "ffd09a")
