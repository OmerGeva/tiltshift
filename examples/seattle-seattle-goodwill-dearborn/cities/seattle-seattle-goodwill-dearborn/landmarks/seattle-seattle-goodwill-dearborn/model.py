"""Seattle Goodwill, 1400 S Lane Street. The store lane is on the negative Y side.

The complex is a chain of joined halls. Wall lines, roof levels and rooftop
equipment come from USGS lidar. The rear stands in a hillside, so its lower
walls read as plain retaining concrete on the flat lot.
"""
from random import Random
from art import glass, metal, warm

OUTLINE = [(-97.3, -28), (-2.7, -28), (-2.7, -25.7), (4.8, -25.7), (4.8, -20), (23, -20),
           (23, -26.5), (98, -26.5), (98, 5.5), (78, 5.5), (78, 44.5), (3.5, 44.5),
           (3.5, 30.3), (-52.1, 30.3), (-52.1, 5.8), (-97.3, 5.8)]

PLACE = dict(
    name="Seattle Goodwill", at=[-122.31447395, 47.59700474], angle=0, group="attraction",
    view=[1, 0, 3, 17.95, 58, 18], detail=52,
    replace=[OUTLINE],
    lot=dict(surface="plaza",
             ground=[(-98.3, -29), (99, -29), (99, 6.5), (79, 6.5), (79, 45.3),
                     (2.9, 45.3), (2.9, 30.8), (-52.6, 30.8), (-52.6, 6.8), (-98.3, 6.8)]),
)

ROOF = "cfcec7"
GRAVEL = "aaa79b"
CREAM = "eee3c0"
CONCRETE = "b3aea3"
FASCIA = "77736d"
DARK = "55534f"
RIB = metal("8b8983")
PIPE = metal("b9bab4")
WOOD = "a65a32"
SOFFIT = "c98e55"
PANE = glass("3d4e59")
BLUE = "2c5183"
BLOCKS = ["f1e6c4", "f3ce66", "eda95c", "f6dc92"]


def slab(m, x0, y0, x1, y1, z0, z1, tint, top=None):
    """Box from its corners, with no hidden underside."""
    m.box((x0+x1)/2, (y0+y1)/2, z0, x1-x0, y1-y0, z1-z0, tint, top=top, bottom=False)


def parapet(m, x0, y0, x1, y1, z0, z1, tint, sides="nsew"):
    t = .3
    if "s" in sides: slab(m, x0, y0, x1, y0+t, z0, z1, tint)
    if "n" in sides: slab(m, x0, y1-t, x1, y1, z0, z1, tint)
    if "w" in sides: slab(m, x0, y0+t, x0+t, y1-t, z0, z1, tint)
    if "e" in sides: slab(m, x1-t, y0+t, x1, y1-t, z0, z1, tint)


def blockwork(m, x0, x1, y, top, rows, seed):
    """An original staggered pattern of painted blocks. One quad per block."""
    rng = Random(seed)
    wall, h, last = m.wall((x0, y), (x1, y)), top/rows, None
    for j in range(rows):
        s = 0
        while s < x1-x0-.01:
            w = rng.choice((2.4, 3.6, 4.8, 6))
            if x1-x0-s-w < 1.8:
                w = x1-x0-s
            tint = rng.choice([c for c in BLOCKS if c != last])
            wall.panel(s+w/2, j*h, w, h, tint, .04)
            s, last = s+w, tint


def west_halls(m):
    slab(m, -97.3, -27.7, -51.9, 5.8, 0, 6.3, CREAM, ROOF)
    slab(m, -52, -27.7, -2.7, 5.6, 0, 4.25, CREAM, ROOF)
    slab(m, -2.8, -18.8, 3, -7, 0, 4.24, FASCIA, DARK)
    slab(m, -2.8, -7, 3, 5.6, 0, 4.25, FASCIA, ROOF)
    # One ribbed metal screen runs across both halls and hides the lower roof.
    slab(m, -97.3, -28, -2.7, -27.7, 0, 6.45, CREAM, FASCIA)
    slab(m, -97.35, -28.14, -2.65, -28, 3.1, 6.5, RIB, FASCIA)
    blockwork(m, -52, -2.7, -28, 3.1, 5, 14)
    if m.detail:
        for i in range(78):
            m.box(-96.7+i*1.213, -28.18, 3.2, .16, .08, 3.2, metal("a09e97"), top=False, bottom=False)
    front = m.wall((-97.3, -28), (-2.7, -28))
    for i, s in enumerate((8, 17, 26, 35, 57, 70, 90)):
        front.panel(s, 2.05, 2.6, .8, warm("8c8f86") if i in (2, 5) else PANE, .07)
        if m.detail:
            front.box(s, 1.97, 2.8, .1, .08, FASCIA, .09)
    for s in (13, 31, 63, 84):
        front.panel(s, 0, 1.1, 2.15, DARK, .07)
    # Seven roof ventilators stand in one line.
    for x, z in ((-90, 6.3), (-72.5, 6.3), (-58, 6.3), (-44.8, 4.25), (-32.8, 4.25), (-22.3, 4.25), (-8.3, 4.25)):
        slab(m, x-1, -14.1, x+1, -10.5, z, z+1.5, PIPE)
        if m.detail:
            slab(m, x-1.12, -14.22, x+1.12, -10.38, z+1.5, z+1.62, FASCIA)
    if m.detail:
        for i in range(5):
            m.box(-97.36, -24+i*7, 0, .12, .45, 6.1, CONCRETE, bottom=False)


def store_entry(m):
    # Tall timber-lined porch, open to the south and east.
    slab(m, -3, -25.9, 5, -18.7, 5.45, 6, FASCIA, ROOF)
    m.quad((-3, -18.7, 5.44), (5, -18.7, 5.44), (5, -25.9, 5.44), (-3, -25.9, 5.44), SOFFIT)
    slab(m, -3, -25.7, -2.6, -18.8, 0, 5.45, WOOD)
    slab(m, -3.05, -25.95, -2.5, -25.6, 0, 5.45, FASCIA)
    slab(m, -2.6, -19, 3, -18.75, 3.4, 5.45, DARK)
    back = m.wall((-2.6, -19), (3, -19))
    for i in range(4):
        back.panel(.7+i*1.4, .06, 1.28, 2.3, warm("a9a48f") if i in (1, 2) else PANE, .02)
        back.panel(.7+i*1.4, 2.44, 1.28, .9, PANE if i % 2 else warm("a9a48f"), .02)
    if m.detail:
        for i in range(5):
            back.box(i*1.4, 0, .1, .12, 3.4, FASCIA, .04)
        back.box(2.8, 2.36, 5.6, .12, .09, FASCIA, .04)
        for i in range(8):
            m.box(-2.58, -22.3, .5+i*.62, .03, 6.5, .035, "8b4727", bottom=False)
    for y in (-25.3, -20.4):
        slab(m, 4.35, y-.17, 4.69, y+.17, 0, 5.45, FASCIA)
        slab(m, 4.15, y-.37, 4.89, y+.37, 0, .4, CONCRETE)
    m.light(1.6, -22.8, 1.8, 3.4, "ffc987")


def core(m):
    # Two-story center with the painted wall, office windows and flat eaves.
    slab(m, 2.9, -20, 31.2, 5.6, 0, 7.2, CREAM, GRAVEL)
    blockwork(m, 2.95, 31.15, -20, 7.05, 11, 33)
    slab(m, 2.85, -20.2, 17, -19.8, 7.05, 7.35, FASCIA)
    slab(m, 17, -21, 31.4, -19.8, 6.85, 7.3, FASCIA)
    front = m.wall((2.9, -20), (31.2, -20))
    front.panel(8.1, 5.35, 8, 1, FASCIA, .09)
    front.panel(8.1, 5.44, 7.82, .82, BLUE, .13)
    front.panel(21.2, 4.3, 13.9, 2.45, FASCIA, .08)
    for i in range(9):
        lamp = i in (2, 3, 7)
        for z, h in ((4.4, .95), (5.45, 1.2)):
            front.panel(14.98+i*1.53, z, 1.4, h, warm("b0b3a6") if lamp and z > 5 else PANE, .12)
    # Glazed lower entrance block.
    slab(m, 23, -26.1, 31.2, -20, 0, 3.4, DARK, top=False)
    slab(m, 22.8, -26.6, 31.2, -20, 3.4, 4.1, FASCIA, ROOF)
    slab(m, 22.8, -26.5, 23.2, -26.1, 0, 3.4, FASCIA)
    low = m.wall((23.2, -26.1), (31.2, -26.1))
    for i in range(5):
        low.panel(.75+i*1.3, .05, 1.2, 2.25, warm("a3a797") if i in (0, 3) else PANE, .05)
        low.panel(.75+i*1.3, 2.38, 1.2, .9, BLUE if i in (0, 4) else PANE, .05)
    m.light(26.5, -27.6, 1, 2.8, "ffd29a")
    # Measured rooftop plant.
    slab(m, 14, -1.5, 24.5, 5, 7.2, 9.8, PIPE)
    slab(m, 18.7, -12, 21.4, -9.2, 7.2, 10.8, FASCIA)
    slab(m, 23.8, -15.5, 25.3, 1, 7.45, 8.15, PIPE)
    slab(m, 5.6, -18, 7, -15.7, 7.2, 8.4, PIPE)
    slab(m, 15.1, -17, 16.9, -14.2, 7.2, 8.3, PIPE)
    slab(m, 29.1, 4.1, 30, 5, 7.2, 15.4, CONCRETE)
    if m.detail:
        for y in (-13, -7, -2.5):
            slab(m, 25.3, y-.4, 27.4, y+.4, 7.45, 7.95, PIPE)
        for i in range(5):
            slab(m, 15+i*1.9, -1.58, 16.2+i*1.9, -1.5, 7.8, 9.2, DARK)
        for x in (18.95, 21.15):
            slab(m, x-.12, -12.06, x+.12, -12, 7.6, 10.4, DARK)
        slab(m, 29, 4, 30.1, 5.1, 15.15, 15.4, FASCIA)
        for x, y in ((8, -8), (11, -3), (12, -13), (27.5, -17)):
            slab(m, x-.5, y-.5, x+.5, y+.5, 7.2, 7.8, PIPE)


def east_hall(m):
    x0, x1, s, ridge, n, low, high = 31.1, 98, -26.5, -6.3, 5.6, 4.05, 5.7
    # South roof rises to a north-lit monitor.
    m.quad((x0, s, 0), (x1, s, 0), (x1, s, low), (x0, s, low), CREAM)
    m.quad((x0, s, low), (x1, s, low), (x1, ridge, high), (x0, ridge, high), ROOF)
    m.quad((x1, s, 0), (x1, ridge, 0), (x1, ridge, high), (x1, s, low), CREAM)
    m.quad((x0, ridge, 0), (x0, s, 0), (x0, s, low), (x0, ridge, high), CREAM)
    m.quad((x1, ridge, 4), (x0, ridge, 4), (x0, ridge, high), (x1, ridge, high), FASCIA)
    slab(m, x0, ridge, x1, n, 0, 4.1, CREAM, ROOF)
    light = m.wall((x1, ridge), (x0, ridge))
    for i in range(16):
        light.panel(2.6+i*4.12, 4.45, 3.8, .95, warm("9ba9a4") if i in (4, 11) else PANE, .05)
    slab(m, x0, s-.18, x1+.05, s, 3.75, 4.12, FASCIA)
    front = m.wall((x0, s), (x1, s))
    # Doors match the trailers parked nose-out along the lane.
    for x in (65.5, 75, 78.6, 82.2, 92.8):
        front.panel(x-x0, .9, 2.9, 2.7, FASCIA, .04)
        front.panel(x-x0, 1, 2.55, 2.45, "c9cac4", .08)
        if m.detail:
            for z in (1.6, 2.2, 2.8):
                front.panel(x-x0, z, 2.55, .05, FASCIA, .11)
            for d in (-1, 1):
                front.box(x-x0+d, .45, .3, .25, .5, DARK, .13)
    for i in range(7):
        front.panel(4+i*4.2, 1.5, 2.9, 1.35, warm("a3a797") if i in (1, 4) else PANE, .06)
        if m.detail:
            front.panel(4+i*4.2, 1.5, .07, 1.35, FASCIA, .09)
            front.box(4+i*4.2, 1.4, 3.1, .12, .1, FASCIA, .06)
    for x in (63.2, 71, 88):
        front.panel(x-x0, 0, 1.1, 2.15, DARK, .06)
    if m.detail:
        for i in range(8):
            front.box(1.9+i*4.2, 0, .35, .12, 3.75, CONCRETE, .06)
        for x in (70.3, 87.5):
            m.light(x, -26.9, 3.5, 4, "ffcf98", True)


def rear_hall(m):
    slab(m, -52.1, 5.6, 3.5, 30.3, 0, 9.55, CONCRETE, ROOF)
    parapet(m, -52.1, 5.6, 3.5, 30.3, 9.55, 10, FASCIA)
    # The upper wall shows above the lower halls and the hillside.
    for a, b in (((-52.1, 5.6), (2.9, 5.6)), ((3.5, 30.3), (-52.1, 30.3)), ((-52.1, 30.3), (-52.1, 5.8))):
        w = m.wall(a, b)
        w.panel(w.length/2, 6.5, w.length, 3.05, CREAM, .03)
        if m.detail:
            for i in range(round(w.length/6.2)+1):
                w.box(min(max(i*6.2, .2), w.length-.2), 4.4, .32, .1, 5.15, CONCRETE, .06)


def parking_deck(m):
    slab(m, 3.5, 5.6, 78, 44.5, 0, 8.9, CONCRETE, "696b6b")
    parapet(m, 3.5, 5.6, 78, 44.5, 8.9, 9.8, CONCRETE, "nsw")
    # Cars enter level from the high ground at the northeast corner.
    slab(m, 77.7, 5.9, 78, 35.5, 8.9, 9.8, CONCRETE)
    slab(m, 3.5, 8.3, 18, 14.2, 8.9, 13, FASCIA, GRAVEL)
    house = m.wall((3.5, 8.3), (18, 8.3))
    side = m.wall((18, 8.3), (18, 14.2))
    side.panel(1.6, 8.9, 1.2, 2.2, PANE, .05)
    side.panel(4, 9.8, 1.8, 1.1, warm("a3a797"), .05)
    m.light(18.8, 11.5, 11.3, 5, "ffd29a", True)
    # Slim roof masts seen in the lidar returns.
    m.beam((5.7, 11.4, 13), (5.7, 11.4, 18.4), .07, metal("9a9b98"), 4)
    m.beam((12.7, 13.6, 13), (12.7, 13.6, 15.8), .06, metal("9a9b98"), 4)
    if m.detail:
        for i in range(4):
            house.panel(2+i*3.5, 11, 1.9, .9, DARK, .05)
        parapet(m, 3.5, 8.3, 18, 14.2, 13, 13.02, DARK)
        for x0, y0, y1 in ((6, 39.2, 44), (24, 24.2, 29), (24, 19.2, 24), (22, 6.4, 11.2)):
            for i in range(int((74-x0)/5.4)+1):
                x = x0+i*5.4
                m.quad((x, y0, 8.94), (x+.14, y0, 8.94), (x+.14, y1, 8.94), (x, y1, 8.94), "d5d4cb")
        east = m.wall((78, 5.6), (78, 44.5))
        for i in range(7):
            east.box(.3+i*6.38, 0, .5, .16, 8.9, "a29d92", .08)
        north = m.wall((78, 44.5), (3.5, 44.5))
        for i in range(13):
            north.box(.3+i*6.15, 0, .5, .16, 8.9, "a29d92", .08)


def forecourt(m):
    slab(m, -2.6, -28.6, 22.8, -20, 0, .1, "b9a595")
    slab(m, -2.6, -28.9, 22.8, -28.6, 0, .13, "e4b93c")
    x, y = 15.5, -23.6
    m.column(x, y, .1, .09, 11.9, metal("d8d9d4"), 6, .06)
    m.column(x, y, 12, .13, .12, metal("d9b867"), 6, .05)
    # A plain flag, drooping slightly away from the pole.
    for i in range(5):
        z = 11.6-i*.26
        for a, b, tint in ((0, .8, "2f4776" if i < 3 else None), (.8, 2, None)):
            tint = tint or ("f0ece1" if i % 2 else "b53a3c")
            p = [(x+.08+u, y, z-.22*u-d) for u, d in ((a, .26), (b, .26), (b, 0), (a, 0))]
            m.quad(*p, tint)
            m.quad(*[(u, v+.04, w) for u, v, w in p[::-1]], tint)
    slab(m, 19.3, -25.8, 21.9, -24.6, .1, .6, "95543f", "6f7d47")
    if m.detail:
        for cx in (7, 10):
            slab(m, cx-.07, -28.2, cx+.07, -28.06, .1, 1, FASCIA)
        m.column(5.9, -21, .1, .32, .95, "8f8c83", 8)


def build(m):
    west_halls(m)
    store_entry(m)
    core(m)
    east_hall(m)
    rear_hall(m)
    parking_deck(m)
    forecourt(m)
