"""212 East 48th Street, nine storeys of red brick with a bracketed cornice.

Local axes: +x runs east along the street front, +y faces 48th Street.
"""
from math import cos, pi, sin

from art import brick, edges, glass, metal, warm, window

PLACE = dict(name="212 East 48th Street", at=[-73.9710174, 40.7540915],
             angle=-28.9, group="building", detail=70, replace=[[0, 0, 6, 6]],
             view=[-1, 2, 17, 19.25, 52, -136], anchor=[-1, 3, 35])

RED = brick("a5695a")
PATCH = brick("9a6052")
TAN = brick("b79f7c")
STUCCO = "d8c99f"
STONE = "cfc5ae"
CREAM = "e6d9ae"
TILE = "b5694b"
IRON = metal("25292b")
FRAME = metal("35383a")
PANE = glass("3b4c57")
SHADE = glass("596970")
ROOF = "dcdad2"
GRAVEL = "aaa79f"
PAVERS = "c79583"
GREEN = "1d6a50"
WOOD = "8a6242"
LEAVES = "5e7848"
LIGHTS = [window("8a8068"), warm("806a4d"), window("6f7774")]

# Survey outline, counterclockwise from the northeast corner.
OUTLINE = [(11.83, 11.96), (-13.05, 11.96), (-13.05, -2.29), (-5.77, -2.29),
           (-5.77, -14.5), (11.83, -14.5), (11.83, -6.06), (6.73, -6.06),
           (6.73, 2.49), (11.83, 2.49)]
SKINS = [RED, STUCCO, TAN, TAN, RED, RED, TAN, TAN, TAN, RED]
PENTHOUSE = [(10.36, 7.82), (-13, 7.82), (-13, -2.24), (-2.08, -2.24),
             (-2.08, -5.27), (2.18, -5.27), (2.18, -2.5), (6.68, -2.5),
             (6.68, .82), (1.2, .82), (1.2, 3.48), (10.36, 3.48)]

LOBBY, THIRD, PITCH, DECK, WING, RIM = 3.6, 6.9, 3.24, 30., 29.4, 30.9
FLOORS = [LOBBY] + [THIRD+PITCH*i for i in range(7)]
# Distance from the east corner, width, height. Rhythm 1-2-2-2-1 and a blank end.
BAYS = [(2.1, 1.05, 1.75), (5.1, 1.05, 1.75), (6.55, 1.05, 1.75),
        (9.2, 1.2, 1.8), (10.85, 1.2, 1.8), (13.9, .95, 1.5),
        (15.95, .95, 1.5), (19.2, 1.45, 1.95)]


def inset(ring, d):
    """Shift every side of a right-angled, counterclockwise ring inward."""
    out = []
    for i, (x, y) in enumerate(ring):
        for (a, b), (c, e) in ((ring[i-1], (x, y)), ((x, y), ring[(i+1) % len(ring)])):
            if abs(c-a) > abs(e-b):
                v = y + (d if c > a else -d)
            else:
                u = x + (-d if e > b else d)
        out.append((u, v))
    return out


def parapet(m, ring, deck, top, width, inner, coping):
    inside = inset(ring, width)
    m.cap(ring, top, coping, (inside,))
    m.sides(inside[::-1], deck, inside[::-1], top, inner)
    return inside


def sash(m, wall, s, z, w, h, seed, cooler=True, out=.05):
    """One double-hung window. The same rooms are lit in both levels."""
    n = (seed*seed*37 + seed*101 + 17) % 211
    tint = LIGHTS[n % 3] if n < 36 else SHADE if n % 4 == 1 else PANE
    if not m.detail:
        wall.panel(s, z, w, h, tint, out)
        return
    wall.panel(s, z, w, h, FRAME, out)
    for lower in (0, 1):
        wall.panel(s, z+.07+lower*h/2, w-.16, h/2-.12, tint, out+.035)
    wall.box(s, z-.13, w+.2, .2, .13, STONE, .1)
    if cooler and n % 5 == 2:
        wall.box(s, z+.01, .62, .42, .4, "aaa99f", .29)


def railing(wall, s, z, w, out, h=.85):
    wall.box(s, z, w, .05, .05, IRON, out)
    wall.box(s, z+h, w, .06, .06, IRON, out)
    count = round(w/.2)
    for i in range(count+1):
        wall.panel(s-w/2+w*i/count, z+.05, .04, h-.05, IRON, out)


def front(m, wall):
    # Limestone foot and the iron-grilled windows of the ground floor.
    wall.box(10.35, 0, 20.7, .1, 1.7, STONE, .05)
    for i, (s, w, _) in enumerate(BAYS):
        sash(m, wall, s, .8, w+.05, 2.2, 301+i*7, False, .13)
        if m.detail:
            for k in range(6):
                wall.panel(s+(k/5-.5)*w, .8, .045, 2.2, IRON, .26)
            for z in (.85, 1.55, 2.5, 2.96):
                wall.panel(s, z, w+.1, .05, IRON, .27)
    for row, z in enumerate(FLOORS):
        for i, (s, w, h) in enumerate(BAYS):
            sash(m, wall, s, z+(.62 if row == 0 else .8), w,
                 h+(.2 if row == 0 else 0), row*53+i*19+5)
    # The plain western strip was patched in a slightly darker brick.
    wall.panel(22.75, 3.1, 3.5, 5.7, PATCH, .035)
    wall.box(10.35, THIRD-.2, 20.7, .3, .28, STONE, .15)
    if m.detail:
        wall.panel(20.98, 8.8, .09, 18.9, PATCH, .035)
        for s, w in ((5.82, 2.9), (10.02, 3.2), (19.2, 1.9)):
            wall.box(s, THIRD+.6, w, .42, .1, STONE, .21)
            railing(wall, s, THIRD+.72, w-.06, .4)

    # Painted bracketed cornice across the full width.
    mid = wall.length/2
    wall.box(mid, 28.98, wall.length, .14, .5, CREAM, .07)
    wall.box(mid, 29.48, wall.length, .3, .5, CREAM, .15)
    wall.box(mid, 29.98, wall.length, 1.0, .3, CREAM, .5)
    wall.box(mid, 30.28, wall.length, 1.16, .34, CREAM, .58)
    for i in range(17):
        s = .4+(wall.length-.8)*i/16
        wall.box(s, 29.42, .3, .58, .56, CREAM, .59)
        if m.detail:
            wall.box(s, 29.08, .24, .3, .34, CREAM, .29)

    # Entrance at the western corner under a barrel canopy.
    s = 22.75
    wall.box(s, 0, 3.5, .22, 3.05, STONE, .11)
    wall.panel(s, .06, 2.3, 2.45, warm("8c6a45"), .25)
    if m.detail:
        for k in (-1.12, -.4, .4, 1.12):
            wall.box(s+k, .06, .13, .08, 2.45, WOOD, .29)
        for z in (.06, 2.1, 2.42):
            wall.box(s, z, 2.3, .08, .12, WOOD, .29)
        m.light(*wall.xy(s, 1.4), 2.6, 4.5, "ffcf94", False)
    n = 10 if m.detail else 5
    arc = [(s-2.05*cos(pi*i/n), 3.25+.95*sin(pi*i/n)) for i in range(n+1)]
    for (a, za), (b, zb) in zip(arc, arc[1:]):
        m.quad(wall.pt(a, za, 2.7), wall.pt(b, zb, 2.7),
               wall.pt(b, zb, .04), wall.pt(a, za, .04), GREEN)
        m.quad(wall.pt(a, za-.03, .04), wall.pt(b, zb-.03, .04),
               wall.pt(b, zb-.03, 2.69), wall.pt(a, za-.03, 2.69), "174f3d")
        m.tri(wall.pt(s, 3.25, 2.7), wall.pt(b, zb, 2.7), wall.pt(a, za, 2.7), GREEN)
    wall.box(s, 2.95, 4.1, .05, .3, GREEN, 2.69)
    for e in (-2.03, 2.03):
        wall.box(s+e, 2.95, .05, 2.66, .3, GREEN, 1.37)


def rear(m, walls):
    """Garden and light-court faces. Window positions are estimates."""
    for face, spots in ((2, (2.2, 4.25, 6.3)), (3, (2, 4.7, 7.6, 10.3)),
                        (4, (2, 4.6, 8.8, 13, 15.6)), (5, (2.4, 6)),
                        (6, (2.55,)), (7, (1.6, 4.3, 7)), (8, (2.55,))):
        for row, z in enumerate(FLOORS):
            for i, s in enumerate(spots):
                sash(m, walls[face], s, z+.8, 1.1, 1.65, face*131+row*47+i*23)
        for i, s in enumerate(spots):
            if face != 2:
                sash(m, walls[face], s, .9, 1.1, 1.8, face*71+i*29, False)
    # Three arched lobby doors open on the garden.
    for s in (2.2, 4.25, 6.3):
        walls[2].arch(s, .06, 1.75, 3.05, "5a625f", .05, 8 if m.detail else 5)
        walls[2].arch(s, .12, 1.5, 2.86, warm("7d6a4c"), .09, 8 if m.detail else 5)
        if m.detail:
            for k in (-.38, 0, .38):
                walls[2].panel(s+k, .12, .06, 2.1, "5a625f", .13)
            for z in (.8, 1.45, 2.15):
                walls[2].panel(s, z, 1.5, .06, "5a625f", .13)


def roof(m):
    inside = parapet(m, OUTLINE, WING, RIM, .34, "c9c2b4", TILE)
    m.cap(inside, WING, PAVERS)
    # Front terrace, a little higher than the shared deck over the wing.
    terrace = [(11.47, 11.6), (-12.69, 11.6), (-12.69, -1.93), (6.37, -1.93),
               (6.37, 2.85), (11.47, 2.85)]
    m.prism(terrace, WING, DECK, GRAVEL)

    for i, (a, b) in enumerate(edges(PENTHOUSE)):
        paint = STUCCO if i in (0, 1) else TAN
        m.quad((*a, WING), (*b, WING), (*b, 33.55), (*a, 33.55), paint)
    top = parapet(m, PENTHOUSE, 33.3, 33.55, .22, ROOF, "bdb8aa")
    m.cap(top, 33.3, ROOF)
    walls = m.walls(PENTHOUSE)
    for i, s in enumerate((1.8, 4.2, 7.2, 14.2, 17, 20.6)):
        sash(m, walls[0], s, DECK+.35, 1.5, 2.1, 811+i*31, False)
    for i, s in enumerate((2, 5)):
        sash(m, walls[10], s, DECK+.6, 1.2, 1.7, 911+i*31, False)
    sash(m, walls[4], 2.1, WING+.15, 1.2, 2.2, 940, False)

    # Boiler flue against the party wall, survey outline.
    m.box(-12.82, -2.83, 0, 1.84, 1.42, 35.1, STUCCO, top="8e8a80", bottom=False)
    # Stair and lift bulkhead near the middle of the roof.
    m.box(1.1, 5.9, 33.3, 2.1, 3, 2.3, TAN, top=ROOF, bottom=False)
    # Low glazed lean-to beside the penthouse and the wing deck.
    m.box(4.45, -3.95, WING, 3.7, 2.7, 2.2, glass("66757a"), top=glass("7d898b"), bottom=False)
    for x, y, w, d in ((-10.6, 5.2, 2, 1.1), (-9.4, 3.2, 1.2, 1.7), (-7.3, .9, 1.6, 1.3)):
        m.box(x, y, 33.3, w, d, .55, metal("5b6163"), bottom=False)
    if not m.detail:
        return

    for x in (3.15, 4.0, 4.9, 5.75):
        m.box(x, -3.95, WING+2.2, .07, 2.7, .06, FRAME, bottom=False)
    for y in (-4.9, -3.95, -3):
        m.box(4.45, y, WING+2.2, 3.7, .07, .07, FRAME, bottom=False)
    for x, y, h in ((-5.4, 4.6, .9), (7.9, 5.6, 1.1), (-2.2, 1.2, .8)):
        m.column(x, y, 33.3, .17, h, FRAME, 8)
    # Iron fence over the coping around the shared deck.
    for i in (3, 4, 5, 6):
        a, b = OUTLINE[i], OUTLINE[i+1]
        wall = m.wall(a, b)
        railing(wall, wall.length/2, RIM+.04, wall.length-.36, -.17, .75)
    # Planters, tables and umbrellas on the wing. Generic furnishings.
    for x, y, w, d in ((-4.9, -12, .7, 3.2), (-4.9, -7.6, .7, 3), (0, -13.7, 4, .7),
                       (6, -13.7, 4, .7), (11, -10, .7, 4.6), (9.2, -6.95, 3, .7)):
        m.box(x, y, WING, w, d, .55, WOOD, bottom=False)
        m.box(x, y, WING+.55, w-.14, d-.14, .42, LEAVES, bottom=False)
    for x, y, tint in ((8, -9.4, "7893ad"), (3.4, -11.4, "e3ddcf"), (.4, -10.6, "e3ddcf")):
        m.column(x, y, WING, .05, 2.3, FRAME, 5)
        m.column(x, y, WING+2, 1.25, .5, tint, 8, upper=.08)
        m.column(x, y, WING+.68, .6, .06, WOOD, 8)
    # Planting strip behind the street cornice.
    for x in (-9, -5.4, 4.4, 8):
        m.box(x, 11.15, DECK, 2.4, .6, .5, WOOD, bottom=False)
        m.box(x, 11.15, DECK+.5, 2.25, .46, .5, LEAVES, bottom=False)


def build(m):
    walls = m.walls(OUTLINE)
    for wall, paint in zip(walls, SKINS):
        m.quad(wall.pt(0, 0), wall.pt(wall.length, 0),
               wall.pt(wall.length, RIM), wall.pt(0, RIM), paint)
    front(m, walls[0])
    rear(m, walls)
    roof(m)
