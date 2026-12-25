"""Bartlett Hotel, 238-242 O'Farrell Street (1914). Metres, see source.json.

+X runs east along the O'Farrell frontage and +Y runs into the block. The
origin is the middle of the sidewalk frontage, where the survey meets the street.
"""
from art import brick, edges, glass, lit, metal, window

# Survey outline in local metres. The front is moved out to the lidar wall face.
FRONT = -.5
PLAN = [(-7.5, FRONT), (7.5, FRONT), (7.8, .5), (7.8, 10.2), (6.55, 10.2),
        (6.5, 28.65), (7.75, 28.7), (7.75, 38.4), (-7.45, 38.4), (-7.45, 28.75),
        (-6.2, 28.75), (-6.2, 10.3), (-7.4, 10.3)]
PLACE = dict(name="Bartlett Hotel", at=[-122.4087373, 37.7864433], angle=9.2,
             group="building", order=98, anchor=[0, 18, 29.5],
             view=[0, 7, 13, 19.45, 47, -24], detail=52,
             replace=[[(-7.2, .4), (7.2, .4), (7.2, 9.9), (6.2, 9.9), (6.2, 28.9),
                       (7.2, 28.9), (7.2, 38), (-7.1, 38), (-7.1, 29), (-5.9, 29),
                       (-5.9, 10), (-7.1, 10)]])

DECK, PARAPET = 24.7, 25.86
FLOORS = [5.0 + 3.3*i for i in range(6)]    # second to seventh floors
BAYS = (-4.95, -1.92, 1.92, 4.95)
OCCUPIED = {(0, 1), (1, 3), (2, 0), (3, 2), (4, 3), (5, 1)}
REAR_LIT = {(1, 0), (2, 2), (4, 1), (5, 3)}
WELL_LIT = {(3, 1), (4, 4), (5, 2)}

RED = brick("b67f6e")
BUFF = "dac59d"
CREAM = "e5dccb"
MAROON = "743b40"
SIDE = "a89c8f"
IRON = "ddd5c4"
DARK = metal("2b2f35")
PANE = glass("40525f")
ROOM = window("5e6a6e")


def front_windows(m, w):
    for f, z in enumerate(FLOORS):
        for b, x in enumerate(BAYS):
            s = x+7.5
            tint = ROOM if (f, b) in OCCUPIED else PANE
            sill, width, high = z+.72, 1.86, 1.92
            arched = f == 4
            if arched:
                sill, high = z+.6, 1.95
                if m.detail:
                    w.arch(s, sill-.12, width+.62, high+.3, BUFF, .05, 12)
                    w.arch(s, sill, width+.2, high+.1, MAROON, .1, 12)
                w.arch(s, sill+.06, width, high-.04, tint, .15, 10 if m.detail else 6)
            else:
                if m.detail:
                    w.panel(s, sill-.06, width+.2, high+.16, MAROON, .08)
                w.panel(s, sill, width, high, tint, .14)
            if m.detail:
                w.panel(s, sill, .13, high-.05, MAROON, .19)
                w.panel(s, sill+1.32, width, .1, MAROON, .185)
                w.box(s, sill-.2, width+.42, .2, .15, CREAM, .1)
                # Pale inset tablets decorate only the two outer bays.
                if b in (0, 3) and f < 5:
                    w.panel(s, z+.05, 1.3, .3, CREAM, .07)
        if m.detail:
            w.panel(7.5, z+.35, .8, 2.25, MAROON, .08)
            w.panel(7.5, z+.45, .6, 2.05, PANE, .13)


def facade(m):
    w = m.wall(PLAN[0], PLAN[1])
    front_windows(m, w)
    # Four buff brick chains divide the red wall into one, two and one bays.
    for i, x in enumerate((-7.24, -3.45, 3.45, 7.24)):
        w.panel(x+7.5, 5.0, .34, 16.25, BUFF, .05)
        if m.detail:
            for j in range(18):
                w.panel(x+7.5+(0 if 0 < i < 3 else .1 if i == 0 else -.1),
                        5.08+j*.9, .56 if 0 < i < 3 else .5, .45, BUFF, .065)
    w.box(7.5, 21.18, 15.0, .46, .34, CREAM, .23)
    w.box(7.5, 4.55, 15.0, .3, .4, MAROON, .15)
    w.box(7.5, PARAPET-.3, 15.0, .2, .3, CREAM, .1)
    if m.detail:
        w.box(7.5, 20.98, 15.0, .22, .2, BUFF, .11)
        for j in range(25):
            w.box(.3+j*.6, 20.99, .2, .36, .19, CREAM, .18)


def street(m):
    w = m.wall(PLAN[0], PLAN[1])
    base = -.45
    w.panel(7.5, base, 15.0, 4.95, "3a3b3e", .03)
    # Folding front, two central entrances and the red-framed cafe window.
    for s, width, tint in ((2.5, 3.5, PANE), (6.1, 2.4, glass("252c32")),
                           (9.15, 2.5, glass("252c32")), (12.7, 2.7, ROOM)):
        w.panel(s, .1, width, 2.85, tint, .09)
    for s, width, tint in ((.35, .5, "77746f"), (4.6, .42, "85837f"),
                           (7.6, .42, "85837f"), (10.85, .65, brick("a4442f")),
                           (14.55, .8, brick("a4442f"))):
        w.box(s, base, width, .24, 3.55, tint, .12)
    if m.detail:
        w.box(12.7, base, 3.0, .2, .95, brick("a4442f"), .12)
        for s in (1.35, 2.5, 3.65, 5.5, 6.7, 8.55, 9.75, 12.7):
            w.panel(s, .1, .09, 2.85, "24262a", .13)
        for s in (4.6, 7.6, 10.85):
            w.box(s, 2.0, .18, .16, .34, lit("ffd08a"), .32)

    # The marquee crosses the full frontage, with higher rounded end panels.
    plan = [(-8.05, FRONT), (-8.05, -3.25), (-7.25, -3.95), (7.25, -3.95),
            (8.05, -3.25), (8.05, FRONT)]
    m.prism(plan, 3.02, 4.0, DARK, cap="55585b", bottom=True)
    for side in (-1, 1):
        a, b = (side*8.05, -3.25), (side*7.25, -3.95)
        wall = m.wall(a, b) if side < 0 else m.wall(b, a)
        wall.box(wall.length/2, 3.02, wall.length, .14, 1.5, DARK, .05)
        m.box(side*8.02, -1.9, 3.02, .14, 2.75, 1.5, DARK)
    f = m.wall((-7.25, -3.95), (7.25, -3.95))
    for z in (3.12, 3.82):
        f.panel(7.25, z, 14.2, .07, CREAM, .04)
    if m.detail:
        for s in (.18, 7.05, 7.45, 14.32):
            f.panel(s, 3.12, .06, .77, CREAM, .045)
        for i in range(25):
            m.box(-7.2+i*.6, -3.78, 2.93, .1, .1, .09, lit("ffc47a"))
        for x in (-6.2, -2.1, 2.1, 6.2):
            m.beam((x, -3.3, 4.0), (x, FRONT, 5.7), .035, DARK, 4)
    for x in (-4.4, 0, 4.4):
        m.light(x, -2.7, 2.8, 4.2, "ffbd73")

    # Blank projecting blade sign.
    m.box(-4.05, -2.75, 5.55, .28, 2.75, 2.1, DARK)
    if m.detail:
        for z in (5.9, 7.2):
            m.beam((-4.05, -1.4, z), (-4.05, FRONT, z), .045, DARK, 4)
        for side in (-1, 1):
            for z in (5.67, 7.48):
                y0, y1 = (-3.95, -1.55) if side > 0 else (-1.55, -3.95)
                x = -4.05+side*.17
                m.quad((x, y0, z), (x, y1, z), (x, y1, z+.06), (x, y0, z+.06), CREAM)


def fire_escape(m):
    out = FRONT-1.15
    for i, z in enumerate(FLOORS):
        z += .15
        m.box(0, (FRONT+out)/2, z, 4.4, 1.15, .09, IRON)
        m.beam((-2.2, out, z+.95), (2.2, out, z+.95), .035, IRON, 4)
        if m.detail:
            for x in (-2.2, 2.2):
                m.beam((x, FRONT, z+.95), (x, out, z+.95), .03, IRON, 4)
                m.beam((x, FRONT, z-.65), (x, out, z), .035, IRON, 3)
            m.beam((-2.2, out, z+.5), (2.2, out, z+.5), .02, IRON, 3)
            for j in range(15):
                x = -2.2+j*4.4/14
                m.beam((x, out, z), (x, out, z+.95), .018, IRON, 3)
        if i:
            low = FLOORS[i-1]+.24
            for y in ((out+.18, out+.62) if m.detail else (out+.4,)):
                m.beam((1.15, y, low), (-.7, y, z), .04, IRON, 4)
            if m.detail:
                for j in range(1, 9):
                    t = j/9
                    x, h = 1.15-1.85*t, low+(z-low)*t
                    m.beam((x, out+.18, h), (x, out+.62, h), .025, IRON, 3)
    # Gooseneck ladder over the parapet.
    for x in (1.35, 1.75):
        m.rail([(x, -1.1, 21.7), (x, -1.1, 26.6), (x, .25, 26.6), (x, .25, DECK)],
               .035, IRON, 4)
    if m.detail:
        for j in range(12):
            m.beam((1.35, -1.1, 22.1+j*.38), (1.75, -1.1, 22.1+j*.38), .02, IRON, 3)


def quiet_walls(m):
    """Plain rear and light-well openings. Their spacing is estimated."""
    rear = m.wall(PLAN[7], PLAN[8])
    west = m.wall(PLAN[10], PLAN[11])
    for f, z in enumerate(FLOORS):
        for b in range(4):
            on = (f, b) in REAR_LIT
            if m.detail or on:
                rear.panel(2.0+b*3.73, z+.85, 1.25, 1.65, ROOM if on else PANE, .08)
        if f < 2:
            continue
        for b in range(6):
            on = (f, b) in WELL_LIT
            if m.detail or on:
                west.panel(1.6+b*3.05, z+.85, 1.05, 1.6, ROOM if on else PANE, .08)


def rooftop(m):
    roof = "b5b6b4"
    gray = "aaa9a5"
    # Bulkhead in two joined volumes, with the surveyed stack on top.
    m.box(1.45, 9.45, DECK, 3.1, 4.7, 27.5-DECK, gray, top=roof)
    m.box(4.2, 8.45, DECK, 2.4, 2.9, 28.1-DECK, "b9b5ad", top=roof)
    m.column(1.45, 8.75, 27.5, .36, 2.0, metal("8c9092"), 8)
    m.column(3.5, 11.4, DECK, .17, 4.1, metal("8c9092"), 6)
    # Round tank on a low stand.
    n = 18 if m.detail else 12
    m.column(4.5, 15.5, DECK, 1.35, .45, "77736d", n, cap=False)
    m.column(4.5, 15.5, DECK+.45, 1.6, 3.2, "958b7e", n, cap=False)
    m.column(4.5, 15.5, 28.35, 1.68, .38, "aaa398", n, upper=.25)
    if m.detail:
        for z in (25.6, 26.5, 27.4):
            m.column(4.5, 15.5, z, 1.64, .07, "6b655e", n, cap=False)
        m.box(4.85, 7.02, DECK, .85, .06, 2.05, "5e605f")
    # Small roof curbs and rear vents.
    for x, y, a, b, h in ((-4.5, 25.0, 1.5, 1.2, 1.7), (-3.7, 33.5, 2.0, .5, 2.6),
                          (-4.6, 36.5, .7, 1.8, 1.6), (-2.0, 37.0, .5, .5, 3.4)):
        m.box(x, y, DECK, a, b, h, gray, top=roof)
    if m.detail:
        for x, y in ((-3.8, 6.1), (-2.0, 6.1), (1.0, 5.8), (-2.2, 9.6), (-1.5, 17),
                     (1.5, 17.2), (-1.5, 24.4), (1.7, 24.4), (-3.2, 29), (-1.4, 29),
                     (2.6, 29), (.5, 32.2)):
            m.box(x, y, DECK, 1.0, .85, .95, "a4a5a3", top=glass("76858b"))


def build(m):
    for i, (a, b) in enumerate(edges(PLAN)):
        m.quad((*a, -2.5), (*b, -2.5), (*b, PARAPET), (*a, PARAPET),
               RED if i == 0 else SIDE)
    # A thin parapet encloses the lower roof deck, including both light wells.
    t = .32
    inner = [(-7.18, FRONT+t), (7.2, FRONT+t), (7.48, .55), (7.48, 9.88), (6.23, 9.88),
             (6.18, 28.97), (7.43, 29.02), (7.43, 38.08), (-7.13, 38.08), (-7.13, 29.07),
             (-5.88, 29.07), (-5.88, 9.98), (-7.08, 9.98)]
    m.cap(PLAN, PARAPET, "c9c1b3", [inner])
    m.sides(inner[::-1], DECK, inner[::-1], PARAPET, "aaa59c")
    m.cap(inner, DECK, "a9adae")
    facade(m)
    street(m)
    fire_escape(m)
    quiet_walls(m)
    rooftop(m)
