"""182 Fifth Avenue, an 1858 house behind an 1871 cast-iron shopfront."""
from math import cos, pi, sin
from art import ashlar, brick, glass, metal, window

# The city's roof survey sits half a metre from the plan polygon. Follow the
# roof survey so the party walls meet the generated neighbours.
PLACE = dict(name="182 Fifth Avenue", at=[-73.9901253, 40.7413648],
             angle=-29.04, group="building", view=[12, 0, 11.5, 20.25, 34, -86],
             detail=60, replace=[[0, 0, 24, 5]])

FRONT, REAR, YARD, HALF = 15.28, -11.25, -15.25, 4.42
WIDTH = 2 * HALF
ROOF = 20.53
REVEAL = .42

IRON = "d9dcd4"
SHADE = "b7baaf"
STEEL = "c9cdc9"
SASH = metal("7f8985")
PANE = glass("4b5d66")
LAMP = window("d9b98a")
ROOFING = "d2cfc4"
COPING = "a99383"
TIN = "bdbdb4"

PIER, SHAFT = .66, .46
OPENING = (WIDTH - 2 * PIER - 3 * SHAFT) / 4
BAYS = [PIER + OPENING / 2 + i * (OPENING + SHAFT) for i in range(4)]
COLUMNS = [PIER + SHAFT / 2 + OPENING + i * (OPENING + SHAFT) for i in range(3)]
# Bottom of the sash, crown of the opening, underside of the next moulding.
STORIES = [(5.62, 9.12, 9.72), (10.12, 13.42, 13.98), (14.38, 17.56, 18.2)]
OCCUPIED = {(0, 1), (1, 0), (2, 3)}


def rounded_head(m, wall, s, crown, top):
    """Flat lintel with quarter-round corners, cut through the iron front."""
    r, half, n = .46, OPENING / 2, 5 if m.detail else 2
    wall.panel(s, crown, OPENING, top - crown, IRON, 0)
    curve = [(half - r + r * cos(pi * i / 2 / n), crown - r + r * sin(pi * i / 2 / n))
             for i in range(n + 1)]
    for (a, z), (b, w) in zip(curve, curve[1:]):
        m.tri(wall.pt(s + half, crown), wall.pt(s + b, w), wall.pt(s + a, z), IRON)
        m.tri(wall.pt(s - half, crown), wall.pt(s - a, z), wall.pt(s - b, w), IRON)
        if m.detail:
            m.quad(wall.pt(s + a, z), wall.pt(s + b, w), wall.pt(s + b, w, -REVEAL),
                   wall.pt(s + a, z, -REVEAL), SHADE)
            m.quad(wall.pt(s - b, w), wall.pt(s - a, z), wall.pt(s - a, z, -REVEAL),
                   wall.pt(s - b, w, -REVEAL), SHADE)
    flat = half - r
    m.quad(wall.pt(s - flat, crown, -REVEAL), wall.pt(s + flat, crown, -REVEAL),
           wall.pt(s + flat, crown), wall.pt(s - flat, crown), SHADE)


def arcade(m, wall, level):
    sill, crown, top = STORIES[level]
    wall.panel(WIDTH / 2, sill, WIDTH, top - sill, SHADE, .012 - REVEAL)
    for bay, s in enumerate(BAYS):
        wall.panel(s, sill, OPENING, crown - sill,
                   LAMP if (level, bay) in OCCUPIED else PANE, .04 - REVEAL)
        rounded_head(m, wall, s, crown, top)
        if m.detail:
            middle = (sill + crown) / 2
            wall.box(s, middle, OPENING, .08, .09, SASH, .08 - REVEAL)
            wall.box(s, sill, OPENING, .1, .12, SASH, .08 - REVEAL)
            for side in (-1, 1):
                wall.box(s + side * (OPENING / 2 - .05), sill, .1, .1,
                         crown - sill, SASH, .08 - REVEAL)
            if level == 0 and bay in (1, 2):
                for k in (-1, 1):
                    wall.panel(s + k * OPENING / 6, sill, .035, crown - sill, SASH, .1 - REVEAL)
    spring = crown - .46
    for s in COLUMNS:
        # The spandrel comes down to the capital, with a round shaft below.
        wall.box(s, spring, SHAFT, REVEAL, top - spring, IRON, -REVEAL / 2, top=False)
        x, y = wall.xy(s, -.17)
        m.column(x, y, sill, .19, spring - sill, IRON, 12 if m.detail else 6, upper=.17, cap=False)
        if m.detail:
            wall.box(s, sill, .46, .46, .2, IRON, -.18)
            m.column(x, y, sill + .2, .23, .09, IRON, 12)
            m.column(x, y, spring - .28, .2, .06, IRON, 12)
            m.column(x, y, spring - .13, .18, .13, IRON, 12, upper=.25)
    for end in (0, 1):
        s = PIER / 2 if end == 0 else WIDTH - PIER / 2
        wall.box(s, sill, PIER, REVEAL, top - sill, IRON, -REVEAL / 2, top=False)
        if m.detail:
            wall.box(s, spring - .1, PIER, .16, .17, IRON, .04)
            wall.box(s, sill, PIER, .14, .3, IRON, .03)
            wall.panel(s, sill + .5, .38, spring - sill - .85, SHADE, .012)
            wall.panel(s, sill + .55, .3, spring - sill - .95, IRON, .024)


def cornice(m, wall):
    mid = WIDTH / 2
    # Storefront cornice and the two continuous sill mouldings.
    for z, tall, out in ((5.08, .54, .34), (9.72, .4, .2), (13.98, .4, .2)):
        wall.box(mid, z, WIDTH, REVEAL + out * .55, tall, IRON, (out * .55 - REVEAL) / 2)
        wall.box(mid, z + tall - .15, WIDTH, REVEAL + out, .15, IRON, (out - REVEAL) / 2)
    # Main frieze, brackets and projecting shelf.
    wall.box(mid, 18.2, WIDTH, REVEAL, 1.95, SHADE, -REVEAL / 2, top=False)
    wall.box(mid, 20.13, WIDTH, .72 + REVEAL, .2, IRON, (.72 - REVEAL) / 2)
    wall.box(mid, 20.33, WIDTH, .86 + REVEAL, .2, IRON, (.86 - REVEAL) / 2)
    consoles = [.22] + COLUMNS + [WIDTH - .22]
    for s in consoles:
        wall.box(s, 18.78, .27, .42, 1.35, IRON, .21)
        if m.detail:
            wall.box(s, 18.55, .19, .25, .23, IRON, .12)
            wall.box(s, 19.72, .34, .56, .41, IRON, .28)
    if m.detail:
        wall.box(mid, 18.2, WIDTH, .12, .13, IRON, .06)
        for i in range(24):
            wall.box((i + .5) * WIDTH / 24, 5.17, .14, .18, .24, IRON, .22)
        for a, b in zip(consoles, consoles[1:]):
            s, w = (a + b) / 2, b - a - .5
            wall.panel(s, 18.72, w, .76, IRON, .02)
            wall.panel(s, 18.8, w - .16, .6, SHADE, .035)
            for k in (-1, 0, 1):
                wall.box(s + k * (b - a) * .25, 19.74, .2, .46, .39, IRON, .23)


def pediment(m, wall):
    """Segmental hood above the three middle supports."""
    mid, half, rise, base = WIDTH / 2, 2.55, 1.32, ROOF
    n = 20 if m.detail else 8
    radius = (half * half + rise * rise) / (2 * rise)

    def curve(inset):
        r = radius - inset
        cut = (r * r - (radius - rise) ** 2) ** .5
        points = []
        for i in range(n + 1):
            s = cut * (1 - 2 * i / n)
            points.append((mid + s, base + (r * r - s * s) ** .5 - radius + rise))
        return points

    outer, inner = curve(0), curve(.3)
    back, face, lip = -.3, .5, .84
    for i in range(n):
        a, b, c, d = outer[i], outer[i + 1], inner[i + 1], inner[i]
        m.quad(wall.pt(*a, lip), wall.pt(*b, lip), wall.pt(*c, lip), wall.pt(*d, lip), IRON)
        m.quad(wall.pt(*b, lip), wall.pt(*a, lip), wall.pt(*a, back), wall.pt(*b, back), TIN)
        m.quad(wall.pt(*d, lip), wall.pt(*c, lip), wall.pt(*c, face), wall.pt(*d, face), SHADE)
        m.tri(wall.pt(mid, base, face), wall.pt(*d, face), wall.pt(*c, face), SHADE)
        m.tri(wall.pt(mid, base, back), wall.pt(*b, back), wall.pt(*a, back), SHADE)
    if m.detail:
        # A plain shield and paired curls suggest the raised ornament.
        wall.box(mid, base + .1, .46, .12, .6, IRON, face + .05)
        for side in (-1, 1):
            for offset, r in ((.62, .23), (1.14, .17), (1.55, .11)):
                path = [wall.pt(mid + side * (offset + r * cos(t * pi / 4)),
                                base + .08 + r + r * sin(t * pi / 4), face + .04)
                        for t in range(7)]
                m.rail(path, .035, IRON, 4)


def storefront(m, wall):
    mid = WIDTH / 2
    panel = ashlar("d9d8cf")
    wall.box(mid, 3.55, WIDTH, REVEAL, 1.53, panel, -REVEAL / 2, top=False)
    for s, w in ((.25, .5), (6.55, .5), (WIDTH - .27, .54)):
        wall.box(s, 0, w, REVEAL, 3.55, panel, -REVEAL / 2, top=False)
    wall.box(2.35, 0, 3.7, REVEAL, .62, metal("8ea09d"), -REVEAL / 2)
    wall.panel(2.35, .62, 3.7, 2.93, window("b9a483"), .05 - REVEAL)
    wall.panel(5.25, 0, 2.1, 3.55, PANE, .05 - REVEAL)
    wall.panel(7.55, 0, 1.5, 3.55, PANE, .05 - REVEAL)
    if m.detail:
        for s in (.52, 1.75, 2.98, 4.2, 5.25, 6.28, 6.82, 7.55, 8.28):
            low = .62 if s < 4.2 else 0
            wall.box(s, low, .08, .1, 3.55 - low, STEEL, .1 - REVEAL)
        for s, w in ((5.25, 2.1), (7.55, 1.5)):
            wall.box(s, 2.42, w, .1, .1, STEEL, .1 - REVEAL)
            wall.box(s, 0, w, .1, .16, STEEL, .1 - REVEAL)
        for s in (2.2, 4.4, 6.6):
            wall.panel(s, 3.58, .025, 1.46, SHADE, .012)


def fire_escape(m, wall):
    """Two long landings, one short one, joined by stairs rising north."""
    deck = 1.02
    landings = [(5.72, COLUMNS[0] - .1, WIDTH - .08), (10.22, COLUMNS[0] - .1, WIDTH - .08),
                (14.48, BAYS[3] - .42, WIDTH - .08)]
    for z, a, b in landings:
        s, w = (a + b) / 2, b - a
        wall.box(s, z, w, deck, .09, STEEL, .2 + deck / 2)
        corners = [wall.pt(a, z + .95, .2), wall.pt(a, z + .95, .2 + deck),
                   wall.pt(b, z + .95, .2 + deck), wall.pt(b, z + .95, .2)]
        if m.detail:
            m.rail(corners, .025, STEEL, 4)
            m.rail([(x, y, z + .5) for x, y, _ in corners], .014, STEEL, 3)
            count = round(w / .3)
            for i in range(count + 1):
                q = a + w * i / count
                m.wire(wall.pt(q, z + .09, .2 + deck), wall.pt(q, z + .95, .2 + deck), .011, STEEL)
            for q in (a, b):
                for out in (.45, .7, .95):
                    m.wire(wall.pt(q, z + .09, out), wall.pt(q, z + .95, out), .011, STEEL)
            for q in (a + .2, b - .2):
                m.beam(wall.pt(q, z - .7, .02), wall.pt(q, z, .9), .025, STEEL, 4)
    for (low, a, _), (high, _, b) in zip(landings, landings[1:]):
        start, end = a + .55, b - 1.15
        for out in (.72, 1.17):
            m.beam(wall.pt(start, low + .09, out), wall.pt(end, high + .05, out), .05, STEEL, 4)
            if m.detail:
                m.beam(wall.pt(start, low + .98, out), wall.pt(end, high + .94, out), .022, STEEL, 4)
        if m.detail:
            for i in range(1, 17):
                t = i / 17
                q, z = start + (end - start) * t, low + .07 + (high - low) * t
                wall.box(q, z, .22, .43, .03, STEEL, .945)
                if i % 2:
                    m.wire(wall.pt(q, z, 1.17), wall.pt(q, z + .9, 1.17), .011, STEEL)
    if m.detail:
        for s in (WIDTH - .5, WIDTH - .16):
            m.beam(wall.pt(s, 3.1, 1.28), wall.pt(s, 6.6, 1.28), .022, STEEL, 4)
        for i in range(11):
            m.wire(wall.pt(WIDTH - .5, 3.25 + i * .3, 1.28),
                   wall.pt(WIDTH - .16, 3.25 + i * .3, 1.28), .014, STEEL)


def roof(m):
    dark, unit = glass("48494a"), metal("a6a49c")
    # Rear skylight and two broad, dark skylights near the middle.
    for x, y, w, d in ((-8.45, -1.5, 2.3, 3.8), (-.3, -1, 2.1, 4.1), (4.55, -1, 1.9, 4.1)):
        m.box(x, y, ROOF, w, d, .34, unit, top=dark, bottom=False)
    m.box(7, 2.1, ROOF, 1.25, 2.3, 1.5, unit, top="9a8579", bottom=False)
    m.box(-5.1, 1.1, ROOF, 1.2, 3.1, .95, unit, top="8c8179", bottom=False)
    # Low coping, plus the rise behind the cornice.
    m.box(REAR + .14, 0, ROOF, .28, WIDTH, .42, COPING, top="c4bcae", bottom=False)
    m.box(1.65, HALF - .11, ROOF, 25.5, .22, .28, COPING, top="c4bcae", bottom=False)
    m.box(1.65, -HALF + .11, ROOF, 25.5, .22, .28, COPING, top="c4bcae", bottom=False)
    if m.detail:
        for i in range(1, 5):
            m.box(-8.45, -3.4 + i * .76, ROOF + .34, 2.3, .06, .05, IRON, bottom=False)
        for x in (-9.0, -8.45, -7.9):
            m.box(x, -1.5, ROOF + .35, .06, 3.8, .05, IRON, bottom=False)
        for x, y in ((-8.4, 3.2), (-7.4, 3.2), (-7.4, 2.2)):
            m.column(x, y, ROOF, .38, .6, unit, 12, cap="4c4b49")
        for x, y, w, d in ((9.6, 2.7, 1.2, 1.7), (8.9, .9, .8, 1.2),
                           (12, 3, 1.4, 1.1), (11.3, .1, .8, .7)):
            m.box(x, y, ROOF, w, d, .4, unit, top="77706a", bottom=False)
        m.column(-3.2, -3.3, ROOF, .1, 1.1, unit, 8)


def back(m):
    wall = m.wall((REAR, HALF), (REAR, -HALF))
    for floor in range(3):
        z = 7.65 + floor * 4.25
        for bay in range(3):
            s = (bay + .5) * WIDTH / 3
            wall.panel(s, z, 1.2, 2.25, LAMP if (floor, bay) in ((0, 2), (2, 0)) else PANE, .03)
            if m.detail:
                wall.box(s, z - .14, 1.45, .2, .14, ashlar("b9ab98"), .08)
                wall.box(s, z + 2.25, 1.45, .12, .2, ashlar("b9ab98"), .05)
                wall.box(s, z + 1.09, 1.2, .06, .07, SASH, .05)


def build(m):
    rear = brick("91624f")
    inner = FRONT - REVEAL
    m.box((inner + REAR) / 2, 0, 0, inner - REAR, WIDTH, ROOF, rear, top=ROOFING, bottom=False)
    m.box((REAR + YARD) / 2, 0, 0, REAR - YARD, WIDTH, 6.5, rear, top="77746e", bottom=False)
    street = m.wall((FRONT, -HALF), (FRONT, HALF))
    storefront(m, street)
    for level in range(3):
        arcade(m, street, level)
    cornice(m, street)
    pediment(m, street)
    fire_escape(m, street)
    back(m)
    roof(m)
