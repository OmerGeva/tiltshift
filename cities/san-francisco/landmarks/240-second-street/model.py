"""Marine Firemen's Union hall, 240 Second Street. See source.json.

Local metres. +X runs southeast along Second Street and +Y faces the street.
Z is zero at the entrance pavement. The street rises about 2 m along the front.
"""
from art import glass, metal, warm, window

LEFT, RIGHT, BACK, STEP, REAR = -20.15, 20.15, -21.75, -4.4, -25.3
RING = [(LEFT, REAR), (STEP, REAR), (STEP, BACK), (RIGHT, BACK), (RIGHT, 0), (LEFT, 0)]
STAIR = -19.65, -14.25, -28.0, REAR

PLACE = dict(name='Marine Firemen’s Union', at=[-122.397606196, 37.786103774], angle=-44.81,
             group='building', order=140, view=[0, -9, 4, 19.65, 40, -150], detail=54,
             replace=[[(-20.4, -25.6), (STEP, -25.6), (STEP, -22.1), (20.4, -22.1), (20.4, .3), (-20.4, .3)],
                      [(-20.4, -28.2), (-14, -28.2), (-14, -25.6), (-20.4, -25.6)]])

FOOT, ROOF, FRIEZE, COPING, TOP = -3, 9.97, 8.7, 10.38, 10.8
RECESS = .38
DOORS = -4.1, -.05
BAYS = [(-17.9, -14.9), (-13.4, -10.4), (-9.2, -6.15),
        (1.95, 5.1), (6.2, 9.4), (10.4, 13.7), (14.7, 17.95)]
SIDE_BAYS = [(3.1, 6.0), (7.1, 10.0), (11.2, 14.1), (15.4, 18.7), (20.2, 23.4)]

MARBLE, PALE, GREY, VEIN = 'e3e4e3', 'efefec', 'd2d6d8', 'c8cdd0'
GRANITE, SEAM = '743d38', '5d302d'
WALL, DECK, LINING = 'c9c5bb', 'a5a196', 'bdb9ae'
FRAME, PANE = metal('c3c8c8'), glass('46555c')
UNIT, RUST = metal('d5d6d1'), '9c6b5f'


def room(k):
    """A few offices are occupied, the same ones at both levels of detail."""
    h = (k * 7919 + k * k * 613) % 97
    return warm('dcb27c') if h < 11 else window('b7a183') if h < 21 else PANE


def panes(m, wall, s, z, w, h, k, out, bars, rails):
    """A metal window with thin glazing bars."""
    if m.detail:
        wall.panel(s, z, w, h, FRAME, out)
        wall.panel(s, z + .07, w - .14, h - .14, room(k), out + .035)
        for i in range(1, bars):
            wall.panel(s - w / 2 + w * i / bars, z + .07, .055, h - .14, FRAME, out + .07)
        for t in rails:
            wall.panel(s, z + h * t, w - .14, .055, FRAME, out + .07)
    else:
        wall.panel(s, z, w, h, room(k), out + .035)


def bay(m, wall, a, b, k):
    """Tall ground floor windows, a stone spandrel, then shorter ones."""
    w = (b - a) / 2 - .11
    for j, s in enumerate(((a + b) / 2 - w / 2 - .11, (a + b) / 2 + w / 2 + .11)):
        panes(m, wall, s, 1.32, w, 3.35, k + j, .02, 3, (.25, .5, .75))
        panes(m, wall, s, 6.6, w, 2.05, k + j + 40, .02, 2, (.28,))
        if m.detail and (k + j) % 5 < 2:
            wall.box(s - .3, 6.68, .62, .34, .4, UNIT, .14)
    if m.detail:
        wall.panel((a + b) / 2, 1.24, b - a, .08, FRAME, .1)
        wall.panel((a + b) / 2, 6.52, b - a, .08, FRAME, .1)
        wall.panel((a + b) / 2, 5.6, b - a, .035, SEAM, .02)


def slabs(m, wall, a, b, z, top, seed):
    """Marble facing: broad slabs with quiet tone changes. Joint lines shimmer."""
    if not m.detail:
        return
    n = max(1, round((b - a) / 1.12))
    rows = max(1, round((top - z) / 1.16))
    w, h = (b - a) / n, (top - z) / rows
    for r in range(rows):
        for i in range(n):
            t = (seed * 5 + r * 7 + i * 11 + r * i * 3) % 7
            if t < 3:
                wall.panel(a + w * (i + .5), z + r * h, w, h, (PALE, GREY, VEIN)[t], .06)


def body(m):
    d0, d1 = DOORS
    y = -RECESS
    x = LEFT + RECESS
    deep = -1.5
    # Recessed stone behind the piers on the street and northwest sides.
    for a, b, tint in (((x, y), (x, REAR), GRANITE), ((d0, y), (x, y), GRANITE),
                       ((RIGHT, y), (d1, y), GRANITE),
                       ((d1, y), (d1, deep), MARBLE), ((d0, deep), (d0, y), MARBLE)):
        m.quad((*a, FOOT), (*b, FOOT), (*b, FRIEZE), (*a, FRIEZE), tint)
    for a, b in (((LEFT, REAR), (STEP, REAR)), ((STEP, REAR), (STEP, BACK)),
                 ((STEP, BACK), (RIGHT, BACK)), ((RIGHT, BACK), (RIGHT, 0))):
        m.quad((*a, FOOT), (*b, FOOT), (*b, COPING), (*a, COPING), WALL)
    # The marble frieze is set back a little from the pier faces.
    f = -.27
    m.quad((RIGHT, f, FRIEZE), (LEFT, f, FRIEZE), (LEFT, f, COPING), (RIGHT, f, COPING), MARBLE)
    g = LEFT + .27
    m.quad((g, 0, FRIEZE), (g, REAR, FRIEZE), (g, REAR, COPING), (g, 0, COPING), MARBLE)
    m.quad((RIGHT, y, FRIEZE), (LEFT, y, FRIEZE), (LEFT, f, FRIEZE), (RIGHT, f, FRIEZE), GREY)
    m.quad((x, REAR, FRIEZE), (g, REAR, FRIEZE), (g, 0, FRIEZE), (x, 0, FRIEZE), GREY)

    # Coping, parapet lining and the flat roof.
    e = .05
    out = [(LEFT - e, REAR - e), (STEP + e, REAR - e), (STEP + e, BACK - e),
           (RIGHT + e, BACK - e), (RIGHT + e, e), (LEFT - e, e)]
    t = .62
    inner = [(LEFT + t, REAR + t), (STEP - t, REAR + t), (STEP - t, BACK + t),
             (RIGHT - t, BACK + t), (RIGHT - t, -t), (LEFT + t, -t)]
    m.sides(out, COPING, out, TOP, PALE)
    m.cap(out[::-1], COPING, GREY)
    m.cap(out, TOP, 'd3d1ca', [inner])
    m.sides(inner[::-1], ROOF, inner[::-1], TOP, LINING)
    m.cap(inner, ROOF, DECK)


def frontage(m):
    y = -RECESS
    wall, face = m.wall((RIGHT, y), (LEFT, y)), m.wall((RIGHT, 0), (LEFT, 0))
    at = lambda x: RIGHT - x
    openings = sorted(BAYS + [DOORS])
    x = LEFT
    for i, (a, b) in enumerate(openings + [(RIGHT, RIGHT)]):
        m.box((x + a) / 2, y / 2, FOOT, a - x, -y, COPING - FOOT, MARBLE, top=False, bottom=False)
        slabs(m, face, at(a), at(x), .05 if x < 0 else 1.1 if x > 9 else .05, COPING, i)
        x = b
    frieze = m.wall((RIGHT, -.27), (LEFT, -.27))
    for i, (a, b) in enumerate(openings):
        slabs(m, frieze, at(b), at(a), FRIEZE, COPING, i + 3)
    for i, (a, b) in enumerate(BAYS):
        bay(m, wall, at(b), at(a), i * 2)


def entrance(m):
    a, b = DOORS
    c, w = (a + b) / 2, b - a
    # Blank stone field where the building carries a relief. No artwork copied.
    m.box(c, -1.17, 3.05, w, .66, FRIEZE - 3.05, 'a98474', top=False)
    panel = m.wall((b, -.84), (a, -.84))
    if m.detail:
        for s in (.05, w - .05):
            panel.panel(s, 3.05, .1, FRIEZE - 3.05, '6f554c', .02)
        for z in (3.05, FRIEZE - .1):
            panel.panel(w / 2, z, w, .1, '6f554c', .03)
    back = m.wall((b, -1.5), (a, -1.5))
    m.quad((a, -1.5, .06), (b, -1.5, .06), (b, .02, .06), (a, .02, .06), 'a7a7a2')
    m.quad((a, .02, FOOT), (a, .02, .06), (b, .02, .06), (b, .02, FOOT), 'a7a7a2')
    back.panel(w / 2, .06, w, 3, FRAME, .01)
    n = 4
    for i in range(n):
        back.panel(w * (i + .5) / n, .16, w / n - .14, 2.1, warm('c99f6c') if i in (1, 2) else PANE, .04)
        if m.detail:
            back.panel(w * (i + .5) / n, 1.1, w / n - .14, .06, FRAME, .07)
    for s, d in ((.14, .22), (.5, .44), (.86, .22)):
        back.panel(w * s, 2.4, w * d, .52, PANE, .04)
    m.light(c, .4, 2.7, 4.5, 'ffd29a')


def sides(m):
    x = LEFT + RECESS
    wall = m.wall((x, 0), (x, REAR))
    face = m.wall((LEFT, 0), (LEFT, REAR))
    s = RECESS
    for i, (a, b) in enumerate(SIDE_BAYS + [(-REAR, -REAR)]):
        m.box((LEFT + x) / 2, -(s + a) / 2, FOOT, RECESS, a - s, COPING - FOOT, MARBLE, top=False, bottom=False)
        slabs(m, face, s if i else 0, a, -1.2, COPING, i + 11)
        s = b
    for i, (a, b) in enumerate(SIDE_BAYS):
        bay(m, wall, a, b, 17 + i * 2)

    # Plain rear, with a row of windows on each floor.
    back = m.wall((STEP, BACK), (RIGHT, BACK))
    for i, a in enumerate((-3.6, 1.1, 5.9, 10.7, 15.2)):
        for j in range(2):
            s = a + .78 + j * 1.56 - STEP
            panes(m, back, s, 1.3, 1.45, 2.4, 60 + i * 2 + j, .03, 2, (.5,))
            panes(m, back, s, 6.6, 1.45, 2.05, 80 + i * 2 + j, .03, 2, (.28,))
    wing = m.wall((LEFT, REAR), (STEP, REAR))
    for i, a in enumerate((-13.2, -8.8)):
        for j in range(2):
            s = a + .78 + j * 1.56 - LEFT
            panes(m, wing, s, 1.3, 1.45, 2.4, 100 + i * 2 + j, .03, 2, (.5,))
            panes(m, wing, s, 6.6, 1.45, 2.05, 110 + i * 2 + j, .03, 2, (.28,))


def roofscape(m):
    # Rear stair with its own low parapet.
    a, b, c, d = STAIR
    ring = [(a, c), (b, c), (b, d), (a, d)]
    inner = [(a + .4, c + .4), (b - .4, c + .4), (b - .4, d), (a + .4, d)]
    m.sides(ring, FOOT, ring, 9.05, WALL)
    m.cap(ring, 9.05, 'd3d1ca', [[(x, y - .01 if y == d else y) for x, y in inner]])
    m.sides(inner[::-1], 8.55, inner[::-1], 9.05, LINING)
    m.cap(inner, 8.55, DECK)
    if m.detail:
        m.wall((a, c), (b, c)).panel(4.2, -1.4, 1, 2.1, '77736b', .03)

    # Two pale units, then a rust-red group beside the rear parapet.
    for x, y, w, l, h, t, tint in ((2.35, -11.55, 4.1, 2.3, 1.0, .19, UNIT),
                                   (1.6, -14.0, 4.2, 2.1, 1.0, .06, UNIT),
                                   (9.3, -16.95, 2.4, 2.9, 1.2, 0, RUST),
                                   (11.1, -19.6, 1.9, 2.2, 1.22, 0, RUST),
                                   (8.8, -19.95, 2.5, 1.2, .98, 0, 'b58b7e')):
        m.box(x, y, ROOF, w, l, h, tint, t, bottom=False)
        if m.detail:
            n = max(2, int(w / .7))
            for i in range(n):
                q = (i + .5) / n - .5
                m.box(x + q * w, y + q * w * t, ROOF + h, .32, l * .62, .05,
                      '8b8d88' if tint is UNIT else '6f4b43', t, bottom=False)
    if m.detail:
        for x, y in ((-10.2, -11.5), (-13.6, -18.7), (-13, -21.5), (15.4, -13), (-4.4, -16.4)):
            m.column(x, y, ROOF, .18, .42, metal('aeb0ab'), 8)
    # Flagpole behind the parapet. It is bare in the photos.
    m.column(-2.04, -.72, ROOF, .085, 5.5, metal('d0d2d0'), 8 if m.detail else 4, .05)
    if m.detail:
        m.ellipsoid(-2.04, -.72, ROOF + 5.5, .12, .12, .12, metal('d8c07c'), 8, 4)


def build(m):
    body(m)
    frontage(m)
    entrance(m)
    sides(m)
    roofscape(m)
