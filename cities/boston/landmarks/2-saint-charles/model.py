"""2 Saint Charles Street, Boston. An end-of-row brick house with a round bow.

Original geometry in metres. Local +X runs from the back yard to the street,
+Y runs north along the row. Survey facts and estimates are in source.json.
"""
from art import brick, glass, lit, metal, shingle, warm, window

BACK, FRONT, SOUTH, NORTH = -6.28, 5.37, -2.96, 2.45
BOW_Y = -1.37
# Flat facets carry the windows. Short ones between them round the corners.
BOW = [(0, -1.59), (.36, -1.49), (.98, -.92), (1.16, -.72), (1.27, -.46),
       (1.27, .46), (1.16, .72), (.98, .92), (.36, 1.49), (0, 1.59)]
BOW_WINDOWS = ((1, .60), (4, .76), (7, .60))
EAVE, LIP, RIDGE, REAR = 9.9, 12.85, 13.2, 12.8
RIDGE_X = -1.5

PLACE = dict(name="2 Saint Charles Street", at=[-71.0721198, 42.3470165],
             angle=19.805, group="building", order=99,
             view=[2.2, 0, 6.8, 20.45, 50, 246], detail=60,
             replace=[[(BACK, SOUTH), (FRONT, SOUTH), (6.6, -2.4), (6.6, -.4),
                       (FRONT, NORTH), (BACK, NORTH)]])

WALL = brick("b0684f")
STONE = "a08f81"
STEP = "c0aa97"
BLACK = metal("3a3d41")
SLATE = shingle("686d75")
MEMBRANE = "6b7074"
WOOD = "ad8660"
RED = "b32a24"
DARK = glass("34424c")
LAMP = window("dba770")


def roof_z(x):
    if x < RIDGE_X:
        return REAR+(RIDGE-REAR)*(x-BACK)/(RIDGE_X-BACK)
    return RIDGE+(LIP-RIDGE)*(x-RIDGE_X)/(5.2-RIDGE_X)


def bow(grow=0):
    k = 1+grow/1.45
    return [(FRONT+x*k, BOW_Y+y*k) for x, y in BOW]


def sash(m, wall, s, z, w, h, on=False, stone=True):
    """One tall double-hung window. The lit pane is the same at both scales."""
    if m.detail:
        wall.panel(s, z-.06, w+.16, h+.12, BLACK, .03)
        wall.panel(s, z, w, h, LAMP if on else DARK, .06)
        wall.panel(s, z+h*.49, w, .07, BLACK, .085)
        if stone:
            wall.box(s, z-.2, w+.3, .2, .14, STONE, .06)
            wall.box(s, z+h+.06, w+.3, .16, .24, STONE, .05)
    else:
        wall.panel(s, z, w, h, LAMP if on else DARK, .06)
        if stone:
            wall.panel(s, z+h+.06, w+.3, .24, STONE, .06)


def shell(m):
    base = -.4
    # Party wall and exposed end wall follow the shallow roof pitch.
    side = [(BACK, base), (FRONT, base), (FRONT, EAVE), (5.2, LIP),
            (RIDGE_X, RIDGE), (BACK, REAR)]
    for y, turn in ((SOUTH, 1), (NORTH, -1)):
        pts = [(x, y, z) for x, z in side][::turn]
        for i in range(1, len(pts)-1):
            m.tri(pts[0], pts[i], pts[i+1], WALL)
    m.quad((BACK, NORTH, base), (BACK, SOUTH, base), (BACK, SOUTH, REAR), (BACK, NORTH, REAR), WALL)
    m.quad((FRONT, SOUTH, base), (FRONT, NORTH, base), (FRONT, NORTH, EAVE), (FRONT, SOUTH, EAVE), WALL)
    m.quad((FRONT, SOUTH, EAVE), (FRONT, NORTH, EAVE), (5.2, NORTH, LIP), (5.2, SOUTH, LIP), SLATE)
    for a, b in ((BACK, RIDGE_X), (RIDGE_X, 5.2)):
        m.quad((a, SOUTH, roof_z(a)), (b, SOUTH, roof_z(b)), (b, NORTH, roof_z(b)),
               (a, NORTH, roof_z(a)), MEMBRANE)
    my, w = (SOUTH+NORTH)/2, NORTH-SOUTH
    # Upper gutter, main cornice and rear gutter.
    m.box(5.38, my, LIP-.2, .5, w, .24, BLACK)
    m.box(BACK-.06, my, REAR-.2, .24, w, .22, BLACK)
    m.box(5.55, (.22+NORTH)/2, EAVE-.38, .46, NORTH-.22, .4, BLACK)


def bow_front(m):
    ring = bow()
    m.prism(ring, -.4, EAVE-.38, WALL, cap=False)
    m.prism(bow(.2), EAVE-.38, EAVE+.02, BLACK, bottom=True)
    # The bow carries on through the slate as a panelled dormer.
    top = bow(-.1)
    m.prism(top, EAVE+.02, 12.38, BLACK if not m.detail else metal("44484d"), cap=False)
    m.prism(bow(.14), 12.38, 12.6, BLACK, cap=MEMBRANE, bottom=True)
    if m.detail:
        m.prism(bow(.07), 1.34, 1.6, STONE)
        m.prism(bow(.06), 5.5, 5.68, STONE)
        m.prism(bow(.1), EAVE-.62, EAVE-.5, WALL, bottom=True)
        m.prism(bow(.05), -.4, .22, STONE)
    walls, upper = m.walls(ring), m.walls(top)
    lights = {(0, 4), (1, 7)}
    for i, w in BOW_WINDOWS:
        q = walls[i]
        s = q.length/2
        for floor, (z, h) in enumerate(((2.25, 2.4), (6.2, 2.3))):
            sash(m, q, s, z, w, h, (floor, i) in lights)
        r = upper[i]
        sash(m, r, r.length/2, 10.35, w*.92, 1.75, i == 4, stone=False)
        if m.detail:
            # Basement light and first-floor flower box.
            q.panel(s, .36, w, .78, BLACK, .03)
            q.panel(s, .42, w-.12, .66, DARK, .06)
            q.box(s, 1.83, w+.2, .26, .27, BLACK, .18)
            q.box(s, 2.1, w+.08, .2, .13, "6f8754", .18)


def entrance(m):
    q = m.wall((FRONT, .22), (FRONT, NORTH))
    s, floor = 1.15, 1.5
    q.panel(s, floor, 1.78, 3.5, BLACK, .05)
    q.panel(s, floor+2.88, 1.5, .5, warm("d9a45c"), .09)
    for k in (-1, 1):
        q.panel(s+k*.38, floor+.05, .72, 2.72, RED, .09)
        q.panel(s+k*.38, floor+1.25, .4, 1.2, glass("9c9276"), .115)
        if m.detail:
            q.panel(s+k*.38, floor+.75, .46, .3, "8d1f1c", .115)
            q.panel(s+k*.38, floor+.2, .46, .42, "8d1f1c", .115)
            # Scrolled brackets, reduced to two stepped blocks.
            q.box(s+k*.98, floor+2.95, .2, .3, .6, BLACK, .16)
            q.box(s+k*.98, floor+3.3, .24, .62, .36, BLACK, .32)
    q.box(s, 5.14, 2.18, .96, .3, BLACK, .48)
    if m.detail:
        q.box(s, 5.44, 2.0, .8, .1, MEMBRANE, .4)
        q.box(s, 4.98, .16, .16, .18, lit("ffd08a"), .45)
    m.light(FRONT+.7, .22+s, 4.6, 3.2, "ffc27a")
    # Six risers between solid cheeks.
    n = 6 if m.detail else 3
    for i in range(n):
        m.box(FRONT+.15+1.9*(n-i)/n/2, .22+s, i*floor/n, .3+1.9*(n-i)/n, 1.72, floor/n, STEP, bottom=False)
    for y in (.22+s-.98, .22+s+.98):
        a, b = y-.12, y+.12
        x0, x1, x2 = FRONT, FRONT+.45, FRONT+2.2
        p = [(x0, -.1), (x2, -.1), (x2, .42), (x1, 1.72), (x0, 1.72)]
        for yy, turn in ((a, 1), (b, -1)):
            pts = [(x, yy, z) for x, z in p][::turn]
            for i in range(1, 4):
                m.tri(pts[0], pts[i], pts[i+1], STEP)
        for (u, z), (v, t) in zip(p[1:], p[2:]):
            m.quad((u, a, z), (u, b, z), (v, b, t), (v, a, t), STEP)
        if m.detail:
            m.rail([(x2-.1, y, .4), (x2-.1, y, 1.5), (x1, y, 2.62), (x0+.08, y, 2.66)], .035, BLACK, 5)
    if m.detail:
        q.box(1.115, 1.34, 2.22, .1, .16, STONE, .03)
    sash(m, q, s, 6.2, .92, 2.3)


def rear_and_side(m):
    q = m.wall((BACK, NORTH), (BACK, SOUTH))
    for i, s in enumerate((1.35, 4.05)):
        sash(m, q, s, 1.62, .92, 2.65, i == 0, stone=False)
        sash(m, q, s, 6.2, .9, 2.0, i == 1)
        sash(m, q, s, 9.95, .9, 1.75, False)
        if m.detail:
            q.panel(s, .15, .9, 1.0, DARK, .05)
    # Timber parlour deck over the yard.
    x0, x1, y0, y1 = -8.75, BACK, SOUTH+.05, NORTH-.05
    m.box((x0+x1)/2, (y0+y1)/2, 1.32, x1-x0, y1-y0, .16, WOOD)
    railing(m, [(x1, y0), (x0, y0), (x0, y1), (x1, y1)], 1.48, .98, WOOD)
    for y in (y0+.12, y1-.12):
        m.box(x0+.12, y, -.4, .16, .16, 1.72, "d9d5ca", bottom=False)

    side = m.wall((BACK, SOUTH), (FRONT, SOUTH))
    for s, z, h, on in ((4.75, 2.3, 2.2, True), (4.75, 6.3, 2.0, False),
                        (1.7, 6.3, 2.0, False), (4.75, 10.1, 1.6, False)):
        sash(m, side, s, z, .84, h, on)


def railing(m, path, z, h, paint):
    for (a, b), (c, d) in zip(path, path[1:]):
        ln = abs(c-a)+abs(d-b)
        dx, dy = abs(c-a), abs(d-b)
        x, y = (a+c)/2, (b+d)/2
        m.box(x, y, z+h-.09, dx+.09, dy+.09, .09, paint)
        if m.detail:
            m.box(x, y, z+.08, dx+.05, dy+.05, .06, paint)
            n = max(2, round(ln/.3))
            for i in range(n+1):
                t = i/n
                m.box(a+(c-a)*t, b+(d-b)*t, z, .045, .045, h-.09, paint, top=False, bottom=False)
        else:
            for px, py in ((a, b), (x, y), (c, d)):
                m.box(px, py, z, .1, .1, h-.09, paint, top=False, bottom=False)


def roofscape(m):
    # Four chimney stacks at the laser-return positions.
    for x, y, w, d, top in ((-4.0, -2.62, 1.5, .62, 14.3), (3.1, -2.62, 1.1, .62, 14.3),
                            (-4.0, 2.14, 1.15, .56, 14.1), (2.85, 2.14, .75, .56, 14.5)):
        m.box(x, y, 12.6, w, d, top-12.72, WALL, bottom=False)
        m.box(x, y, top-.12, w+.14, d+.1, .12, STONE)
        if m.detail:
            for k in (-1, 1):
                m.column(x+k*w*.24, y, top, .11, .06, "8c5a47", 8)
    # Raised timber deck. Its rail is open where the stair hatch lands.
    x0, x1, y0, y1, z = -3.45, 2.45, -1.75, 1.5, 13.5
    m.box((x0+x1)/2, (y0+y1)/2, 13.02, x1-x0, y1-y0, z-13.02, WOOD, bottom=False)
    railing(m, [(x0, .95), (x0, y0), (x1, y0), (x1, y1), (.2, y1)], z, 1.05, BLACK)
    if m.detail:
        for i in range(1, 11):
            y = y0+(y1-y0)*i/11
            m.box((x0+x1)/2, y, z, x1-x0-.1, .025, .012, "8b6a4b", bottom=False)
    # Long glazed stair hatch.
    m.box(-1.5, 1.55, 12.9, 3.15, 1.1, .95, metal("d2d3cf"), bottom=False)
    m.box(-1.5, 1.55, 13.85, 2.85, .8, .05, glass("566b77"), bottom=False)
    # Skylight and small mechanical curb beside the south wall.
    m.box(-1.8, -2.25, 12.9, 1.3, .55, .8, metal("babdbb"), bottom=False)
    if m.detail:
        m.box(-1.8, -2.25, 13.7, 1.08, .36, .04, glass("5a6f7c"), bottom=False)
        # Low outdoor seating and planters.
        m.box(1.95, -.1, z, .7, 2.4, .42, "8c8f8c", bottom=False)
        m.box(2.2, -.1, z+.42, .2, 2.4, .32, "e4e0d5", bottom=False)
        m.box(1.0, 1.15, z, 1.2, .4, .5, "7b5a42", bottom=False)
        m.box(1.0, 1.15, z+.5, 1.1, .32, .22, "6f8754", bottom=False)
        m.box(.75, -.1, z, .6, 1.0, .36, WOOD, bottom=False)


def build(m):
    shell(m)
    bow_front(m)
    entrance(m)
    rear_and_side(m)
    roofscape(m)
