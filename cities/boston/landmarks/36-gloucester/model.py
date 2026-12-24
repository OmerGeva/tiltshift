"""36 Gloucester Street, also 279A Newbury Street. South end of a brick row of
four from 1880-81, with a slate mansard, two angled bays, a big wall chimney
and a glazed restaurant front. Local +X runs along Newbury Street toward
Gloucester Street and +Y along Gloucester Street. Z=0 is the sidewalk.
"""
from math import hypot
from art import (rectangle, edges, brick, shingle, ashlar, metal, glass, window,
                 clear_glass)

PLACE = dict(name="36 Gloucester Street", at=[-71.0845297, 42.349257], angle=17.90,
             group="building", order=70, view=[10, -2, 7.4, 19.55, 58, -24], detail=62,
             anchor=[10, -1, 18.6],
             # The rear survey block, and just this house's end of the shared row.
             replace=[[-.6, .6, 3.6, 7]],
             buildingCut=[[(2.7, -7.3), (18.3, -7.3), (18.3, 2.1), (2.7, 2.1)]])

BRICK = brick("a95d4d")
DARK_BRICK = brick("8a4b40")
STONE = ashlar("e6dfcc")
CREAM = "eee9da"
SLATE = shingle("56605f")
ROSE = shingle("9a625a")
WOOD = "2f3536"
ROOF = "6d7476"
LEAD = metal("59625f")
PANE = glass("46565f")
BLIND = glass("8d918a")
ROOM = window("7a6a50")

EAVE, TOP = 12.4, 15.35
# Survey corners, counterclockwise from the rear. The party wall is edge 9.
RING = [(3.0, -4.7), (4.0, -4.7), (5.08, -6.64), (6.93, -6.72), (8.0, -4.95),
        (16.1, -4.76), (17.58, -3.37), (17.53, -1.44), (16.0, -.62), (15.96, 2.1),
        (3.0, 2.1)]
PARTY = 9
# Lit rooms as (edge, floor, bay). Everything else stays dark.
LIT = {(2, 1, 0), (5, 2, 0), (4, 3, 1), (7, 1, 0), (1, 3, 0), (8, 2, 0), (10, 2, 1)}
FLOORS = [(2.5, 2.2), (6.4, 1.9), (9.88, 1.55)]


def inset(ring, d):
    """Move every wall but the party wall inward by d."""
    lines = []
    for i, ((x, y), (u, v)) in enumerate(edges(ring)):
        n = hypot(u-x, v-y)
        k = 0 if i == PARTY else d
        lines.append((x-(v-y)/n*k, y+(u-x)/n*k, u-x, v-y))
    out = []
    for i in range(len(ring)):
        x, y, a, b = lines[i-1]
        u, v, c, e = lines[i]
        t = ((u-x)*e-(v-y)*c)/(a*e-b*c)
        out.append((x+a*t, y+b*t))
    return out


def band(m, z, h, out, paint):
    """A string course on the street and rear walls."""
    r = inset(RING, -out)
    for i, ((a, b), (c, d)) in enumerate(zip(edges(RING), edges(r))):
        if i == PARTY:
            continue
        m.quad((*c, z), (*d, z), (*d, z+h), (*c, z+h), paint)
        m.quad((*c, z+h), (*d, z+h), (*b, z+h), (*a, z+h), paint)
        if m.detail:
            m.quad((*a, z), (*b, z), (*d, z), (*c, z), paint)


def sash(m, w, s, z, width, h, paint):
    w.panel(s, z, width, h, paint, .05)
    if m.detail:
        for k in (-1, 1):
            w.box(s+k*(width/2+.03), z, .09, .12, h, WOOD, .05)
        for q in (0, h*.5-.04, h-.07):
            w.box(s, z+q, width, .1, .08, WOOD, .06)


def dormer(m, w, s, width, paint):
    w.box(s, EAVE+.18, width+.4, 1.0, 2.05, WOOD, -.4)
    w.panel(s, EAVE+.34, width, 1.65, paint, .13)
    w.box(s, EAVE+2.2, width+.72, 1.25, .28, WOOD, -.38)
    if m.detail:
        w.box(s, EAVE+2.03, width+.54, 1.1, .17, WOOD, -.38)
        w.box(s, EAVE+1.13, width, .08, .08, WOOD, .15)


def chimney(m, x, y, w, d, z, top):
    m.box(x, y, z, w, d, top-.75-z, BRICK, bottom=False)
    m.box(x, y, top-.75, w+.16, d+.16, .3, DARK_BRICK)
    m.box(x, y, top-.45, w+.26, d+.26, .45, BRICK)


def house(m):
    walls = m.walls(RING)
    # The party wall shows only where the neighbouring roof is lower.
    m.prism(RING, -1.2, EAVE, BRICK, cap=False)
    band(m, 0, .5, .06, STONE)
    band(m, 1.12, .42, .09, STONE)
    band(m, 2.18, .27, .1, STONE)
    band(m, 4.92, .62, .17, STONE)
    band(m, 6.08, .27, .09, STONE)
    band(m, 8.4, .4, .09, STONE)
    band(m, 9.6, .25, .09, STONE)
    band(m, 11.48, .28, .09, STONE)
    band(m, 12.18, .28, .3, WOOD)

    # Slate mansard with two rose courses, then the dark cornice and flat roof.
    steps = [(0, 0, SLATE), (.18, .75, ROSE), (.28, 1.15, SLATE), (.42, 1.72, ROSE),
             (.52, 2.12, SLATE), (.68, 2.68, None)]
    for (a, z, paint), (b, y, _) in zip(steps, steps[1:]):
        lo, hi = inset(RING, a), inset(RING, b)
        for i, ((p, q), (r, t)) in enumerate(zip(edges(lo), edges(hi))):
            if i != PARTY:
                m.quad((*p, EAVE+z), (*q, EAVE+z), (*t, EAVE+y), (*r, EAVE+y), paint)
    m.prism(inset(RING, .46), EAVE+2.68, TOP, WOOD, cap=ROOF)

    # One bay on each angled face. The long wall has paired lights and a window.
    bays = {1: [(1.12, .95)], 2: [(.93, 1.15)], 3: [(1.0, .95)],
            4: [(1.0, .52), (1.78, .52), (7.35, 1.05)], 5: [(1.0, 1.05)],
            6: [(.96, 1.15)], 7: [(.87, .9)], 8: [(1.3, 1.0)],
            10: [(3.2, .95), (5.2, .95)]}
    for e, row in bays.items():
        for f, (z, h) in enumerate(FLOORS, 1):
            for b, (s, width) in enumerate(row):
                if f == 1 and e in (4, 8):
                    continue
                paint = ROOM if (e, f, b) in LIT else BLIND if (e*3+f*5+b) % 4 == 0 else PANE
                sash(m, walls[e], s, z, width, h, paint)
    for e in (2, 5, 6, 7):
        walls[e].panel(bays[e][0][0], .62, bays[e][0][1], .42, PANE, .075)
    for e, s, width in ((1, 1.12, .8), (2, .93, 1.05), (3, 1.0, .8), (4, 1.35, .85),
                        (4, 7.2, .95), (5, 1.0, .9), (6, .96, 1.05), (7, .87, .75),
                        (8, 1.3, .95), (10, 3.2, .9)):
        dormer(m, walls[e], s, width, ROOM if (e, s) in ((6, .96), (3, 1.0)) else PANE)

    if m.detail:
        # Corbelled brick teeth under the eave.
        for i, w in enumerate(walls):
            if i in (PARTY, 0):
                continue
            n = max(3, round(w.length/.42))
            for k in range(n):
                w.box(w.length*(k+.5)/n, 11.8, .17, .22, .4, DARK_BRICK, .08)
        # Recessed ornamental panels beside the chimney.
        for z, h in ((6.5, 1.7), (9.95, 1.35)):
            walls[4].panel(3.35, z, 1.05, h, DARK_BRICK, .04)

    # Gloucester Street door and stoop.
    w = walls[8]
    w.box(1.42, 1.5, 1.95, .3, 3.5, STONE, .1)
    w.panel(1.42, 1.5, 1.3, 2.75, glass("272c2d"), .27)
    w.box(1.42, 4.9, 2.35, .62, .5, STONE, .2)
    n = 7 if m.detail else 3
    for k in range(n):
        w.box(1.42, 0, 1.45, 1.8*(n-k)/n, 1.5*(k+1)/n, "8f7a6c", .9*(n-k)/n)
    for q in (-1, 1):
        w.box(1.42+q*.84, 0, .2, 1.85, .95, STONE, .95)
        if m.detail:
            m.beam(w.pt(1.42+q*.84, 2.4, .2), w.pt(1.42+q*.84, 1.5, 1.8), .035, WOOD)
            m.beam(w.pt(1.42+q*.84, .9, 1.8), w.pt(1.42+q*.84, 1.5, 1.8), .035, WOOD)


def roof(m):
    chimney(m, 13.77, -4.72, 1.6, 1.05, 0, 18.1)
    m.box(13.77, -4.72, 15.15, 1.74, 1.19, .3, WOOD)
    chimney(m, 3.3, -2.75, .75, 1.75, 12.4, 17.25)
    # Party wall, raised in steps, with the shared stack.
    m.box(5.25, 2.0, 12.4, 3.7, .36, 4.5, BRICK, top=LEAD, bottom=False)
    m.box(11.5, 2.0, 12.4, 8.9, .32, 3.65, WOOD, top=LEAD, bottom=False)
    m.box(13.75, 2.0, 15.3, 2.2, .7, 1.95, BRICK)
    # The survey draws the rest of the row about 2 m taller than lidar does.
    # Close its cut end so the hollow shell does not show above this roof.
    m.quad((3.0, 2.1, 12.4), (15.95, 2.1, 12.4), (15.95, 2.1, 17.55), (3.0, 2.1, 17.55), "bd9181")
    # Skylight and small rooftop pieces.
    m.box(8.6, 1.02, TOP, 2.6, 1.0, .5, CREAM, top=glass("a9bdc3"), bottom=False)
    if m.detail:
        m.column(6.2, -3.6, TOP, .16, .55, LEAD, 8)
        m.column(11.2, -1.8, TOP, .13, .5, LEAD, 8)
        for y in (.65, 1.4):
            m.box(8.6, y, TOP+.5, 2.6, .05, .05, LEAD, bottom=False)


def restaurant(m):
    """The glazed front, the Newbury Street entrance and rear terrace room."""
    ring = [(10.6, -4.7), (11.35, -6.65), (15.3, -6.6), (16.0, -4.76)]
    m.prism(ring, -.6, .45, BRICK, cap=False)
    m.prism(ring, .45, 5.05, CREAM, cap=False)
    # The lead roof leans on the brick wall.
    eaves = [(10.35, -4.7), (11.2, -6.87), (15.45, -6.82), (16.25, -4.76)]
    ridge = [(11.4, -4.86), (12.2, -5.15), (14.6, -5.15), (15.3, -4.8)]
    m.prism(eaves, 4.95, 5.12, WOOD, cap=False)
    m.sides(eaves, 5.12, ridge, 5.75, LEAD)
    m.cap(ridge, 5.75, LEAD)
    walls = m.walls(ring)[:3]
    for k, w in enumerate(walls):
        n = 5 if k == 1 else 2
        span = w.length-.3
        for i in range(n):
            s = .15+span*(i+.5)/n
            on = (k, i) in {(1, 1), (1, 3), (2, 0)}
            w.panel(s, 2.45, span/n-.13, 2.0, ROOM if on else PANE, .05)
            w.panel(s, .55, span/n-.13, 1.25, ROOM if (k, i) == (1, 2) else PANE, .05)
        if m.detail:
            w.box(w.length/2, 2.12, w.length+.1, .22, .27, CREAM, .1)

    # Blank arched surround at 279A, with a small glass vestibule before it.
    w = m.wall((8.0, -4.95), (16.1, -4.76))
    w.box(1.3, .3, 1.75, .24, 4.6, CREAM, .1)
    w.panel(1.3, 3.35, .85, 1.2, PANE, .24)
    m.box(9.3, -6.05, 0, 1.75, 2.1, 2.75, glass("3f4c50"), top=glass("647479"), bottom=False)
    m.box(9.3, -6.05, 2.75, 1.95, 2.3, .16, CREAM)
    if m.detail:
        for x in (8.42, 9.3, 10.18):
            m.box(x, -7.12, 0, .1, .1, 2.75, CREAM)
        # Tie rods holding the lead roof.
        for x in (12.1, 14.9):
            m.beam((x, -6.3, 5.28), (x, -4.8, 7.3), .035, WOOD, 4)

    # Low rear room below the terrace. It stands on the lower alley grade.
    m.prism(rectangle(-.1, -1.2, 6.2, 8.0), -1.6, 1.5, BRICK, cap="a79c8e")
    m.box(-.1, -5.1, 1.5, 6.2, .25, .55, BRICK, top=STONE)
    m.box(-3.08, -1.2, 1.5, .24, 8.0, .45, BRICK, top=STONE)
    # Rear service ell, lower than the main eave.
    m.box(2.1, 1.2, -1.2, 1.85, 1.8, 13.5, BRICK, top=ROOF, bottom=False)

    # Garden edge and umbrellas on Newbury Street.
    m.box(4.0, -10.25, 0, 11.6, .55, .8, "5d7048")
    m.box(14.6, -10.25, 0, 6.2, .55, .8, "5d7048")
    for x in (-1.5, 9.95, 11.25, 17.55):
        m.box(x, -10.25, 0, .5, .6, 1.25, BRICK)
        m.box(x, -10.25, 1.25, .62, .72, .2, STONE)
    for x, y in ((3.2, -8.5), (6.0, -8.5), (13.0, -8.5), (15.8, -8.5)):
        m.column(x, y, 2.2, 1.15, .45, "f1ede2", 8, .08, cap=False)
        if m.detail:
            m.column(x, y, 0, .05, 2.3, WOOD, 5)
            m.column(x, y, .72, .45, .06, "b9a58c", 8)


def build(m):
    house(m)
    roof(m)
    restaurant(m)
