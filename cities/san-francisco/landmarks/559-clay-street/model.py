"""559-561 Clay Street, a 1907 brick loft running through to Commercial Street.

Local metres. +Y faces Clay Street, -Y faces Commercial Street. See source.json.
"""
from art import brick, glass, lit, metal, window

PLAN = [(-3.23, -18.52), (4.49, -18.29), (4.43, -.78), (4.45, 18.54),
        (-4.97, 18.46), (-4.88, -.16), (-3.58, -.26), (-3.59, -1.68)]
PLACE = {'name': '559 Clay Street',
         'at': [-122.4025322, 37.7945236],
         'angle': 8.686,
         'group': 'building',
         'view': [0, 14, 8, 19.75, 42, 197],
         'detail': 54,
         'replace': [[list(p) for p in PLAN]]}

DECK, TOP = 16.1, 17.0
FLOORS = (4.75, 8.55, 12.35)
SKIN = .3  # street walls: brick stands this far in front of the glass

RED = brick('a65d45')
SIDE = brick('94604c')
STONE = 'c9b8a0'
DARK = metal('34383a')
SASH = 'd6d0c3'
PANE = glass('44545c')
ROOM = window('a98468')
ROOF = '96958f'
CURB = metal('a9adab')

# Core with the two street walls set back behind their brick skin.
CORE = [(-3.24, -18.22), (4.49, -17.99), (4.43, -.78), (4.45, 18.24),
        (-4.97, 18.16), (-4.88, -.16), (-3.58, -.26), (-3.59, -1.68)]
WELL = [(-2.94, -17.88), (4.14, -17.66), (4.08, -.78), (4.1, 17.88),
        (-4.62, 17.8), (-4.53, .19), (-3.23, .09), (-3.24, -1.68)]


def skin(w, s0, s1, z0, z1, paint=RED):
    w.box((s0+s1)/2, z0, s1-s0, SKIN, z1-z0, paint, SKIN/2)


def sash(m, w, s, z, wide, high, on):
    w.panel(s, z, wide, high, ROOM if on else PANE, .04)
    if m.detail:
        w.panel(s, z+high*.5-.05, wide, .1, SASH, .08)
        for side in (-1, 1):
            w.panel(s+side*(wide/2-.04), z, .08, high, SASH, .07)
        w.panel(s, z+high-.09, wide, .09, SASH, .075)


def upper(m, w, groups, lights):
    """Three office floors. Each group is (start, end, number of sashes)."""
    L = w.length
    for f, z in enumerate(FLOORS):
        end = FLOORS[f+1] if f < 2 else TOP-.02
        sill, head = z+.85, z+3.05
        skin(w, 0, L, z, sill)
        skin(w, 0, L, head, end)
        solid = 0
        n = 0
        for a, b, count in groups:
            skin(w, solid, a, sill, head)
            solid = b
            step = (b-a)/count
            for i in range(count):
                sash(m, w, a+(i+.5)*step, sill, step-.16, head-sill, (f, n) in lights)
                n += 1
            if m.detail:
                for i in range(1, count):
                    w.box(a+i*step, sill, .17, .2, head-sill, SASH, .1)
                w.box((a+b)/2, sill-.14, b-a+.3, .16, .14, STONE, SKIN+.08)
                w.box((a+b)/2, head, b-a+.3, .07, .24, STONE, SKIN+.035)
        skin(w, solid, L, sill, head)


def cornice(m, w):
    L = w.length
    w.box(L/2, TOP-.3, L, .34, .3, DARK, SKIN+.17)
    if m.detail:
        w.box(L/2, TOP-.52, L, .2, .22, RED, SKIN+.1)
        count = round(L/.62)
        for i in range(count):
            w.box((i+.5)*L/count, TOP-.74, .24, .14, .22, RED, SKIN+.07)


def street(m, w, shop, door, lamps):
    """Ground floor with a transomed shopfront and one entrance."""
    L = w.length
    (a, b), (c, d) = shop, door
    head = 3.45
    first, second = sorted((shop, door))
    skin(w, 0, first[0], -1, head)
    skin(w, first[1], second[0], -1, head)
    skin(w, second[1], L, -1, head)
    skin(w, 0, L, head, FLOORS[0])
    skin(w, a, b, -1, .6, DARK)
    mid, wide = (a+b)/2, b-a
    # One modest lit pane, the rest of the shop glass stays dark at night.
    third = wide/3
    for i in range(3):
        x = a+(i+.5)*third
        w.panel(x, .6, third-.08, 1.75, ROOM if i == 2 else PANE, .05)
        w.panel(x, 2.65, third-.08, .8, PANE, .05)
    w.box(mid, 2.35, wide, .16, .3, DARK, .1)
    e = (c+d)/2
    w.panel(e, 0, d-c, 2.4, glass('3a3432'), .05)
    w.panel(e, 2.5, d-c, .95, ROOM, .05)
    # Continuous dark metal bands bracket the brick frieze.
    w.box(L/2, head, L-.7, .1, .26, DARK, SKIN+.05)
    w.box(L/2, FLOORS[0]-.36, L-.3, .22, .36, DARK, SKIN+.11)
    if m.detail:
        for i in (1, 2):
            w.box(a+i*third, .6, .09, .12, 2.85, DARK, .1)
        w.box(e, 2.4, d-c, .14, .1, DARK, .09)
        w.box(e, 0, .07, .1, 2.4, DARK, .08)
        for s in (c, d):
            w.box(s, 0, .1, .1, head, STONE, SKIN+.02)
        w.box(e, -.05, d-c+.3, .35, .13, STONE, SKIN+.1)
    for s in lamps:
        x, y, z = w.pt(s, 3.92, SKIN+.55)
        m.column(x, y, z, .2, .07, lit('ffd6a0'), 8)
        if m.detail:
            m.column(x, y, z+.07, .22, .15, DARK, 8, upper=.07)
            m.beam(w.pt(s, 4.3, SKIN), w.pt(s, 4.3, SKIN+.55), .03, DARK, 4)
            m.beam((x, y, 4.3), (x, y, z+.2), .03, DARK, 4)
            m.light(*w.pt(s, 3.6, SKIN+.55), 3.2, 'ffc27c')


def skylight(m, x, y, w, d, h):
    m.box(x, y, DECK, w, d, h, CURB, bottom=False)
    if m.detail:
        m.box(x, y, DECK+h, w-.3, d-.3, .06, glass('6f8791'), bottom=False)


def roof(m):
    m.cap(CORE, TOP, STONE, [WELL[::-1]])
    m.sides(WELL[::-1], DECK, WELL[::-1], TOP, SIDE)
    m.cap(WELL, DECK, ROOF)

    # Stair bulkhead beside the west party wall.
    m.box(-3.05, 6.35, DECK, 2.3, 4.6, 2.9, 'aaa69b', top=ROOF, bottom=False)
    # Low gabled bulkhead at the Commercial Street end.
    x0, x1, y0, y1, xm = -2.85, -.6, -17.55, -13.9, -1.72
    m.quad((x0, y0, DECK), (x1, y0, DECK), (x1, y0, 18.1), (x0, y0, 18.1), 'aaa69b')
    m.quad((x1, y0, DECK), (x1, y1, DECK), (x1, y1, 18.1), (x1, y0, 18.1), 'aaa69b')
    m.quad((x1, y1, DECK), (x0, y1, DECK), (x0, y1, 18.1), (x1, y1, 18.1), 'aaa69b')
    m.quad((x0, y1, DECK), (x0, y0, DECK), (x0, y0, 18.1), (x0, y1, 18.1), 'aaa69b')
    m.tri((x0, y0, 18.1), (x1, y0, 18.1), (xm, y0, 19), 'aaa69b')
    m.tri((x1, y1, 18.1), (x0, y1, 18.1), (xm, y1, 19), 'aaa69b')
    m.quad((x1, y0, 18.1), (x1, y1, 18.1), (xm, y1, 19), (xm, y0, 19), CURB)
    m.quad((x0, y1, 18.1), (x0, y0, 18.1), (xm, y0, 19), (xm, y1, 19), CURB)
    # Sloping stair cover. Its north end is the highest point.
    x0, x1, y0, y1 = .75, 4.05, -17.5, -12.1
    m.quad((x0, y0, DECK), (x1, y0, DECK), (x1, y0, 17.5), (x0, y0, 17.5), 'b5b1a6')
    m.quad((x1, y0, DECK), (x1, y1, DECK), (x1, y1, 19.4), (x1, y0, 17.5), 'b5b1a6')
    m.quad((x1, y1, DECK), (x0, y1, DECK), (x0, y1, 19.4), (x1, y1, 19.4), 'b5b1a6')
    m.quad((x0, y1, DECK), (x0, y0, DECK), (x0, y0, 17.5), (x0, y1, 19.4), 'b5b1a6')
    m.quad((x0, y0, 17.5), (x1, y0, 17.5), (x1, y1, 19.4), (x0, y1, 19.4), CURB)
    if m.detail:
        m.quad((1.9, y1+.04, DECK+.1), (1.0, y1+.04, DECK+.1),
               (1.0, y1+.04, DECK+2.15), (1.9, y1+.04, DECK+2.15), DARK)

    # The raised central skylight and the lower ones shown by the survey.
    skylight(m, -1.0, -3.4, 3.7, 1.9, 1.1)
    for x, y, d in ((-1.9, 11.6, 2.6), (1.4, 11.6, 2.6), (1.5, 4.2, 3.4), (1.1, -9, 1.9)):
        skylight(m, x, y, 1.6, d, .4)
    if m.detail:
        for x, y in ((3.1, 8.2), (3, 1), (-1.9, -8), (2.8, -5.5)):
            m.column(x, y, DECK, .13, .75, CURB, 8)


def build(m):
    sides = m.walls(CORE)
    # Edge 0 is Commercial Street and edge 3 is Clay Street.
    for i, w in enumerate(sides):
        a, b = w.a, w.b
        m.quad((*a, -1), (*b, -1), (*b, TOP), (*a, TOP), RED if i in (0, 3) else SIDE)
    clay, commercial = sides[3], sides[0]

    L = clay.length
    street(m, clay, (.75, 6.35), (7.2, 8.7), (1.6, 4.7, 7.95))
    upper(m, clay, [(L/2-2.55, L/2+2.55, 3)], {(0, 0), (0, 1), (2, 2)})
    cornice(m, clay)

    L = commercial.length
    street(m, commercial, (2.75, 6.95), (.75, 2.05), (1.4,))
    third = L/3
    upper(m, commercial, [((i+.5)*third-.75, (i+.5)*third+.75, 1) for i in range(3)],
          {(0, 1), (1, 2)})
    cornice(m, commercial)
    roof(m)
