"""816 Congress and the lower buildings in its survey outline · Austin, Texas."""
from art import (ashlar, brass, brick, edges, glass, lit, metal, pavers,
                 rectangle, standing_seam, window)
from details import shrub

PLACE = dict(name="816 Congress", at=[-97.7426525, 30.2705981], angle=-17.7,
             group="building", order=132, view=[1, -3, 24, 18.15, 53, 34], detail=67,
             replace=[[0, 0, 3, 3]], anchor=[-14, 17, 76])

# X follows the cross streets to the east, Y follows Congress to the north.
# Zero is the survey's middle grade. Congress is 3 m lower and Colorado 4 m higher.
GRANITE = ashlar("bdb5ab")
PALE = "d3cbbf"
PIER = "e0d9ce"
DARK = metal("34383b")
GLASS = glass("42718f")
SHADE = glass("34474f")
LAMPS = [window("6e8796"), window("5f7c8d"), window("7b8f98")]
BASE = -5.5
FLOOR = -3.45  # sidewalk beside Congress in the map terrain

# Heads of the window ribbons. The three tall roofs fall just above one of them.
HEADS = [72.2, 67.95, 63.9, 59.7, 55.5, 51.3, 47.05] + [43.25-3.8*i for i in range(12)]


def occupied(*key):
    """The same scattered rooms at either level of detail."""
    a = 17
    for k in key:
        a = (a*31+int(k)*97+11) % 1009
    return a % 100


def ribbons(m, w, z, top, key, bay=5.7):
    """Continuous glazing between granite spandrels, with a few lit rooms."""
    n = max(1, round(w.length/bay))
    step = w.length/n
    ceiling = top
    for i, head in enumerate(HEADS):
        tall = 3.1 if i == 0 else 2.35
        if head > top or head-tall < z:
            continue
        w.panel(w.length/2, head, w.length, ceiling-head, PALE, .11)
        if m.detail:
            w.panel(w.length/2, head-.09, w.length, .09, DARK, .125)
        for j in range(n if i else 0):
            k = occupied(key, i, j)
            if k < 15:
                part = step/3*(1 if k % 3 else 2)
                w.panel(j*step+part/2+(step-part)*(k % 2), head-tall, part, tall, LAMPS[k % 3], .05)
        ceiling = head-tall
    if ceiling > z:
        w.panel(w.length/2, z, w.length, ceiling-z, PALE, .11)
    for j in range(n+1):
        w.panel(min(w.length-.13, max(.13, j*step)), z, .26, top-z, PIER, .16)
    if m.detail:
        for j in range(n*3):
            if j % 3:
                w.panel(j*step/3, z, .085, top-z, metal("a4a9a9"), .14)


def parapet(m, w, z, h=.75, paint=PIER):
    w.box(w.length/2, z, w.length, .4, h, paint, -.2)


def tier(m, plan, z, top, starts, key, cap="aca79f"):
    """A faceted office volume. None marks a side buried in its neighbour."""
    m.prism(plan, z, top, GLASS, cap)
    for i, (w, start) in enumerate(zip(m.walls(plan), starts)):
        if start is not None:
            ribbons(m, w, start, top, key*10+i)
            if m.detail:
                parapet(m, w, top, .28)


def tower(m):
    # West mass and the taller core. They share the south and northeast planes.
    west = [(-49.3, 1.4), (10, 1.4), (16.4, 9), (16.4, 17.6), (0, 33.6),
            (-8.6, 41.6), (-29.7, 41.6), (-49.3, 21.1)]
    tier(m, west, BASE, 64.7, [3.4, 47.9, 47.9, 47.9, 26.2, 9, 26.2, 9], 1, "8f8a84")
    core = [(-43.3, 1.4), (10, 1.4), (16.4, 9), (16.4, 17.6), (0, 33.6),
            (-29.3, 33.6), (-43.3, 19.3)]
    # Roof wells sit behind the north and south parapets around the plant.
    north = [(-36.2, 25.4), (-28.4, 32.5), (-.8, 32.5), (5.6, 26.2)]
    south = [(-33, 3.4), (-1, 3.4), (-1, 8.8), (-33, 8.8)]
    tier(m, core, 64.7, 72.9, [64.7]*7, 2, False)
    m.cap(core, 72.9, "b9b3aa", [north, south])
    for well in (north, south):
        ring = well if well is south else well[::-1]
        m.cap(ring, 68.2, "918e89")
        for a, b in edges(ring):
            m.quad((*b, 68.2), (*a, 68.2), (*a, 72.9), (*b, 72.9), "a49f97")
        if m.detail:
            a, b = (ring[0], ring[1]) if well is south else (north[2], north[1])
            for j in range(1, 8):
                x = a[0]+(b[0]-a[0])*j/8
                m.box(x, sum(p[1] for p in ring)/4, 68.2, .4, 5.3, 4.55, "b7b1a7", bottom=False)
    m.box(-2.6, 17.4, 72.9, 17.2, 13.4, .32, "dcdedb", bottom=False)
    m.box(-22, 17.2, 72.9, 15.5, 8.6, .85, "a09c95", bottom=False)
    for x in (-27, -22, -17):
        m.column(x, 17.2, 73.75, 1.65, .28, metal("65727a"), 12 if m.detail else 6)
    if m.detail:
        m.column(7.5, 13, 72.9, 1.1, .18, "c9c4bb", 14)

    # Lower Congress mass and its angled court front.
    front = [(5, -7.9), (37.5, -7.9), (37.5, 18.3), (15.3, 41), (5.7, 41), (0, 34.1),
             (10, 20), (10, 3)]
    tier(m, front, BASE, 47.9, [12.3, 12.3, 12.3, 9, 26.2, None, None, 3.4], 3)
    if m.detail:
        for x, y, w, d in ((20, 27, 6.2, 3.1), (30.5, 5.8, 7.6, 2.8)):
            m.box(x, y, 47.9, w, d, 1.15, metal("aeb3b2"), bottom=False)
        m.box(16.6, -3.6, 47.9, 12, 4.3, .15, "8f9b79", bottom=False)

    # Triangular fillings bring the Ninth and Colorado frontages to the street line.
    corner = [(-49.3, 21.1), (-29.7, 41.6), (-49.3, 41.6)]
    tier(m, corner, BASE, 26.2, [None, 9, 9], 4, "86907d")
    notch = [(-8.6, 41.6), (0, 33.7), (5.7, 41), (5.7, 41.6)]
    tier(m, notch, BASE, 26.2, [None, None, None, 9], 5)
    if m.detail:
        for j in range(5):
            y = 26.4+j*3
            edge = -49.8+(y-21.1)*.956
            m.box((edge-48.8)/2, y, 26.2, edge+48.8, .38, .55, "c7c1b4", bottom=False)
    # Louvred shaft at the corner of Ninth and Colorado.
    for a, b in (((-49.3, 41.6), (-49.3, 37.3)), ((-46.1, 41.6), (-49.3, 41.6))):
        w = m.wall(a, b)
        w.panel(w.length/2, 9, w.length, 16.4, metal("9a968e"), .19)
        if m.detail:
            for j in range(26):
                w.panel(w.length/2, 9.25+j*.62, w.length, .14, metal("6f6e6a"), .21)


def street_base(m):
    """Granite garage storeys facing Colorado and Ninth."""
    w = m.wall((-49.3, 41.6), (-49.3, 1.4))
    w.panel(w.length/2, BASE, w.length, 9-BASE, GRANITE, .13)
    for s in (17.5, 23.5, 29.5):
        w.panel(s, 3.7, 4.2, 3.5, "35373a", .17)
        w.box(s, 7.2, 4.9, .4, .28, PIER, .25)
    m.light(*w.xy(23.5, 1.6), 6.6, 6, "ffd3a0")
    m.box(10.5, 41.2, BASE, 9.6, .9, 9-BASE, GRANITE, top=PIER, bottom=False)
    w = m.wall((5.7, 41.6), (-49.3, 41.6))
    w.panel(w.length/2, BASE, w.length, 9-BASE, GRANITE, .13)
    for j in range(9):
        s = 3+j*5.35
        if j > 6 and not m.detail:
            continue
        z = .5+.063*s
        w.panel(s, z, 3.5, 2.2, SHADE if j % 4 else LAMPS[1], .17)
        w.panel(s, z+3.2, 3.5, 1.6, SHADE, .17)
        if m.detail:
            w.panel(s, z, .1, 2.2, DARK, .2)
            w.panel(s, z+2.2, 3.7, .13, PIER, .2)


def podium_front(m, a, b, key, *, bay=6.7, dark=False):
    """Shopfront, paired windows and one upper ribbon in the low granite wings."""
    w = m.wall(a, b)
    n = max(1, round(w.length/bay))
    step = w.length/n
    skirt = metal("393c3e") if dark else GRANITE
    if dark:
        w.panel(w.length/2, -4, w.length, 5.4, skirt, .08)
    for j in range(n):
        s = step*(j+.5)
        size = step-1.35
        shop = LAMPS[0] if occupied(key, 40, j) < 60 else SHADE
        w.panel(s, FLOOR+.1, size, 4.25, shop, .13)
        w.panel(s, 3.0, size*.9, 2.15, LAMPS[j % 3] if occupied(key, 41, j) < 22 else GLASS, .13)
        w.panel(s, 7.45, step-.55, 2.55, LAMPS[j % 3] if occupied(key, 42, j) < 22 else GLASS, .13)
        if m.detail:
            for z, h, width in ((FLOOR+.1, 4.25, size), (3, 2.15, size*.9), (7.45, 2.55, step-.55)):
                for i in range(1, 4):
                    w.panel(s+width*(i/4-.5), z, .09, h, DARK, .17)
            w.panel(s, .1, size, .1, DARK, .18)
            w.panel(s, 2.83, size*.9+.2, .17, PIER, .18)
    if m.detail:
        for z in (1.6, 6.05, 11.1):
            w.panel(w.length/2, z, w.length, .07, "8f8981", .12)
    w.box(w.length/2, 11.95, w.length, .55, .5, PIER, -.12)


def podium(m):
    m.prism([(4.8, -14.9), (52.9, -14.9), (52.9, 18.1), (37.5, 18.1), (37.5, -7.9),
             (4.8, -7.9)], BASE, 12.2, GRANITE, "b8b2a8")
    angled = [(29.2, 26.5), (29.2, 29.5), (34.8, 35.3), (38.3, 35.4), (38.3, 41.7),
              (15.3, 41.7), (15.3, 41)]
    m.prism(angled, BASE, 12.2, GRANITE, "b8b2a8")
    m.box(46.4, -3.2, 12.2, 12.4, 8.1, 3.75, "bcb5ab", top="aaa49b", bottom=False)
    podium_front(m, (52.9, -14.9), (52.9, 18.1), 6)
    podium_front(m, (52.9, 18.1), (37.5, 18.1), 7, bay=5.1, dark=True)
    podium_front(m, (34.8, 35.3), (29.2, 29.5), 9, bay=8, dark=True)
    podium_front(m, (38.3, 41.7), (15.3, 41.7), 8, bay=5.75)
    w = m.wall((38.3, 35.4), (38.3, 41.7))
    w.panel(3.15, 7.45, 5.4, 2.55, GLASS, .13)
    w.panel(3.15, 3, 4.4, 2.15, GLASS, .13)
    # The inner entrance faces the open corner across the court.
    w = m.wall((37.5, 18.3), (29.2, 26.6))
    c = w.length/2
    w.panel(c, FLOOR, w.length, 12.2-FLOOR, GRANITE, .15)
    w.panel(c, 7.45, w.length-.6, 2.55, GLASS, .2)
    w.panel(c, 3, w.length*.8, 2.15, LAMPS[1], .2)
    w.panel(c, FLOOR, 7.2, 5.45, DARK, .22)
    w.panel(c, FLOOR+.05, 6.3, 4.95, window("a99f8a"), .27)
    if m.detail:
        for j in range(-2, 3):
            w.panel(c+j*1.25, FLOOR+.05, .09, 4.95, DARK, .32)


def court(m):
    """Open granite frame around the corner of Congress and Ninth."""
    m.prism([(37.5, 18.3), (53.1, 18.3), (53.1, 41.5), (38.3, 41.5), (38.3, 35.4),
             (34.8, 35.3), (29.2, 29.5), (29.2, 26.6)], BASE, FLOOR, "aaa69d", pavers("c9c2b6"))
    x, y = 52.25, 40.85
    posts = [40.85, 33.5, 26.2, 18.9]
    for j, v in enumerate(posts):
        # A former lower post at the middle of Congress gives way to a wide portal.
        z = 3.45 if j == 2 else BASE
        m.box(x, v, z, 1.55, 1.55, 7.1-z, GRANITE, top=False)
    for u in (45.6, 39.1):
        m.box(u, y, BASE, 1.55, 1.55, 7.1-BASE, GRANITE, top=False)
    for z, h in ((3.45, 1.6), (7.1, 1.5)):
        m.box(x, 29.85, z, 1.6, 23.6, h, GRANITE, top=PALE)
        m.box(44.85, y, z, 13.2, 1.6, h, GRANITE, top=PALE)
    # Dark reveal and slim lamp line around the new entrance opening.
    m.box(x, 26.2, 2.85, 1.72, 13.1, .6, DARK)
    for v in (19.95, 32.45):
        m.box(x, v, FLOOR, 1.72, .6, 3.45-FLOOR, DARK)
        m.box(x+.88, v+(.24 if v < 25 else -.24), FLOOR+.1, .05, .1, 6.2, lit("ffe7c2"))
    m.box(x+.88, 26.2, 2.84, .05, 12.1, .1, lit("ffe7c2"))
    m.light(50, 26.2, .8, 7, "ffdca8")
    m.light(38, 25.5, .2, 5, "ffd49a")
    for v, w, d in ((36.6, 10, 4.2), (20.6, 9, 2.3)):
        m.box(45.4, v, FLOOR, w, d, .42, "aaa195", top="6f8457", bottom=False)
        if m.detail:
            for i in range(9):
                shrub(m, 45.4+(i/8-.5)*(w-1.3), v+(.55 if i % 2 else -.55), FLOOR+.4,
                      .5+.09*(i % 3), "648353" if i % 2 else "789260", 7)
    if m.detail:
        for u, v in ((47.4, 36.9), (42.3, 36.4)):
            m.tree(u, v, FLOOR+.3, 6.2, "Yaupon Holly")


def corner_block(m):
    """Cream stone building at Eighth and Colorado, with its service deck."""
    stone, trim = ashlar("e2d9c2"), "eee5cf"
    m.box(-32.3, -17.0, -1, 32, 36.8, 18.2, stone, top="d8d6cd", bottom=False)
    m.box(-33.25, -37.6, -1, 21.1, 4.7, 21.2, stone, top="cbc7bb", bottom=False)
    m.box(-34.6, -21.2, 17.2, 5.4, 5.5, 2.9, "c5bfb2", bottom=False)
    m.box(-8.9, -17, -1, 14.8, 36.8, 8.1, stone, top="cfb98e", bottom=False)
    if m.detail:
        for a, b in (((-48.3, 1.4), (-48.3, -35.4)), ((-16.3, -35.4), (-16.3, 1.4))):
            w = m.wall(a, b)
            w.box(w.length/2, 17.2, w.length, .42, .55, trim, -.21)
        for j in range(4):
            m.box(-26, -8-j*6.2, 17.2, 2.3, 1.7, .95, metal("b3b7b4"), bottom=False)
    fronts = [((-48.3, 1.4), (-48.3, -35.4), 8, 1.65), ((-16.3, -35.4), (-16.3, 1.4), 7, 1.6),
              ((-43.8, -39.95), (-22.7, -39.95), 5, 2.0)]
    for i, (a, b, n, width) in enumerate(fronts):
        w = m.wall(a, b)
        step = (w.length-2)/n
        for j in range(n):
            s = 1+step*(j+.5)
            rows = ((4.9, 2.1), (8.8, 2.3), (12.4, 2.3)) if i != 1 else ((8.8, 2.3), (12.4, 2.3))
            if i != 1:
                w.panel(s, 11.1, width, 1.3, "b98f5d", .06)
            for r, (z, h) in enumerate(rows):
                paint = LAMPS[j % 3] if occupied(12+i, r, j) < 17 else SHADE
                w.panel(s, z, width, h, paint, .08)
                if m.detail:
                    w.panel(s, z, .1, h, "6d6a60", .11)
                    w.panel(s, z+h*.52, width, .08, "6d6a60", .11)
                    w.panel(s, z-.17, width+.34, .17, trim, .13)
        if m.detail and i != 1:
            w.panel(w.length/2, 7.95, w.length, .25, trim, .1)
            w.panel(w.length/2, 15.9, w.length, .16, "cfc5ab", .06)
    w = m.wall((-43.8, -39.95), (-22.7, -39.95))
    w.box(w.length/2, 19.75, w.length+.2, .35, .5, trim, 0)
    w.box(w.length/2, 1, 4.8, .6, 6.4, trim, .1)
    w.panel(w.length/2, 3, 3.3, 3.8, window("8f7c5f"), .43)
    m.light(*w.xy(w.length/2, 1.8), 6.3, 5, "ffd6a0")


def bay_window(m, y):
    """Dark metal oriel with a small hipped cap."""
    plan = [(52.6, y-1.75), (53.5, y-1.05), (53.5, y+1.05), (52.6, y+1.75)]
    dark = metal("4d413c")
    m.prism(plan, 1.2, 9.2, dark, False)
    for i, w in enumerate(m.walls(plan)[:3]):
        for z in (2.3, 6.1):
            w.panel(w.length/2, z, w.length-.24, 2.15,
                    LAMPS[2] if (z > 4) == (y > -21) and i == 1 else SHADE, .06)
        if m.detail and i == 1:
            w.panel(w.length/2, 2.3, .1, 5.95, dark, .1)
    top = [(52.55, y-1.1), (52.75, y-.7), (52.75, y+.7), (52.55, y+1.1)]
    eave = [(52.55, y-2), (53.75, y-1.2), (53.75, y+1.2), (52.55, y+2)]
    m.prism(eave, 9.2, 10.2, standing_seam("938f86"), roof=top)


def brick_front(m):
    """Bosche-Hogg frontage at 804 Congress and its later dark upper floors."""
    red, char, trim = brick("b96b50"), metal("4a5158"), "cf9272"
    m.box(26.35, -21.65, BASE, 42.7, 13.4, 23.3-BASE, char, top="e3e2dc", bottom=False)
    m.box(50.2, -21.65, BASE, 5.0, 13.4, 11.2-BASE, red, top="b6aa9b", bottom=False)
    for y in (-26.75, -16.55):
        m.box(46.4, y, 11.2, 4.1, 3.2, 15.2, char, top="596067", bottom=False)
    # A sloping roof bridges the recessed glass between the shoulder piers.
    m.quad((47.75, -25.15, 23.6), (47.75, -18.15, 23.6), (44.4, -18.15, 25.8),
           (44.4, -25.15, 25.8), standing_seam("b5b0a5"))
    m.quad((44.4, -18.15, 23.3), (44.4, -25.15, 23.3), (44.4, -25.15, 25.8),
           (44.4, -18.15, 25.8), char)
    w = m.wall((47.7, -25.15), (47.7, -18.15))
    for j in range(4):
        for r in range(3):
            on = occupied(21, r, j) < 25
            w.panel(.95+j*1.7, 11.9+r*3.8, 1.35, 3.2, LAMPS[j % 3] if on else SHADE, .08)
    for i, (a, b) in enumerate((((5, -28.35), (44, -28.35)), ((44, -14.95), (5, -14.95)))):
        w = m.wall(a, b)
        for j in range(8):
            for r in range(3):
                z = 11.9+r*3.8 if i == 0 else 13.1+r*3.4
                on = occupied(23+i, r, j) < 16
                w.panel(3+j*4.65, z, 2.7, 1.9, LAMPS[j % 3] if on else SHADE, .08)
                if m.detail:
                    w.panel(3+j*4.65, z, .1, 1.9, "777d80", .11)
    w = m.wall((52.7, -28.35), (52.7, -14.95))
    c = w.length/2
    w.box(c, 11.2, w.length, .4, 1.65, red, -.15, top=trim)
    for s in (3, w.length-3):
        w.box(s, 12.85, 2.5, .45, .9, red, -.15, top=trim)
        w.box(s, 13.7, 2.8, .6, .18, trim, -.12)
    w.box(c, 10.6, w.length+.2, .35, .35, trim, .12)
    for y in (-25.35, -17.95):
        bay_window(m, y)
    for s in (c-1.05, c+1.05):
        for z in (2.4, 6.4):
            w.panel(s, z, 1.35, 2.35, LAMPS[1] if s < c and z < 4 else SHADE, .08)
            if m.detail:
                w.panel(s, z+2.35, 1.7, .28, trim, .12)
                w.panel(s, z+1.35, 1.35, .09, "5d4639", .12)
    for s, width, paint in ((2.6, 2.9, SHADE), (c, 4.6, window("9a8354")), (w.length-2.6, 2.9, LAMPS[1])):
        w.panel(s, -3.4, width, 3.7, paint, .09)
        if m.detail:
            n = 4 if width > 4 else 2
            for j in range(n+1):
                w.panel(s+width*(j/n-.5), -3.4, .12, 3.7, brass("bb9b58"), .14)
            w.panel(s, -.75, width, .13, brass("bb9b58"), .14)
    for s in (.55, w.length-.55):
        w.box(s, BASE, 1.1, .4, 16.2, red, .08)
    if m.detail:
        # Roof terrace canopy without lettering or a pattern.
        m.box(50.2, -21.65, 13.6, 3.7, 6.2, .16, "a64c69")
        for y in (-24.5, -18.8):
            m.column(51.7, y, 11.2, .06, 2.4, "d7cfc2", 5)
        for j in range(3):
            m.box(14+j*9, -21.6, 23.3, 2.6, 2, 1.0, metal("aeb2b0"), bottom=False)
        m.light(50.8, -21.6, 13.4, 3.5, "ffc58c")
    m.light(53.8, -21.65, -.6, 6, "ffd096")


def low_corner(m):
    """Single-storey room at 800 Congress, roof parking and covered patio."""
    masonry_wall, steel = brick("b8a68e"), metal("42413f")
    m.box(25.6, -35.5, BASE, 41.7, 14.1, 2.35-BASE, masonry_wall, top="dcdad3", bottom=False)
    m.box(12.6, -35.5, 2.35, 15.6, 13.6, .08, "a3a29d", bottom=False)
    m.box(49.65, -35.5, 1.85, 6.6, 14.2, .5, steel, top="b1b0ab")
    m.box(49.65, -35.5, BASE, 6.4, 14.1, 2.15, "b4a893", top="a9a094", bottom=False)
    for y in (-42.2, -37.8, -33.3, -28.9):
        m.box(52.6, y, -3.4, .24, .24, 5.3, steel)
    w = m.wall((46.45, -42.4), (46.45, -28.6))
    for j in range(4):
        w.panel(1.85+j*3.4, -3.2, 2.85, 4.3, LAMPS[j % 3] if j != 2 else SHADE, .08)
        if m.detail:
            for i in range(1, 3):
                w.panel(1.85+j*3.4, -3.2+i*1.4, 2.85, .08, steel, .12)
            w.panel(1.85+j*3.4, -3.2, .09, 4.3, steel, .12)
    w = m.wall((4.8, -42.55), (46.4, -42.55))
    for j in range(6):
        s = 11.5+j*5.2
        low = 1.35-.105*s
        w.panel(s, max(low, -2.5), 3.4, 1.7-max(low, -2.5), LAMPS[2] if j in (1, 4) else SHADE, .07)
        if m.detail:
            for i in (-1, 0, 1):
                w.panel(s+i*.85, max(low, -2.5), .09, 1.7-max(low, -2.5), steel, .11)
    w.box(w.length/2, 2.1, w.length, .3, .5, steel, 0)
    if m.detail:
        for j in range(5):
            m.box(9+j*2.8, -38.7, 2.44, .1, 4.8, .02, "e8e6df", bottom=False)
        for y in (-39.5, -35.5, -31.5):
            m.light(49.5, y, 1.7, 2.8, "ffc685", True)


def build(m):
    tower(m)
    street_base(m)
    podium(m)
    court(m)
    corner_block(m)
    brick_front(m)
    low_corner(m)
