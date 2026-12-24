"""238 Marlborough Street, the five-storey house in a row of nine.

Party walls, depth, roof heights, stair penthouse and light well follow
Boston 3D. The front bay, storey heights and trim are estimates.
Local +Y faces Marlborough Street. The adjoining houses stay in the survey.
"""
from art import brick, glass, leaf, metal, shingle, warm
from architecture import steps
from details import pediment

PLACE = dict(name="238 Marlborough Street", at=[-71.0817044, 42.35180463], angle=19.93,
             group="building", detail=60,
             view=[0, 3.5, 10.2, 19.95, 57, 137],
             buildingCut=[[0, 1.42, 8.4, 16.16]])

W = 4.2                      # half the width, to the outside of the party walls
BACK, FRONT = -6.6, 9.4
EAVE = 14.3                  # brick ends under the slate
BRICK = brick("b65f50")
REAR = brick("ac6c5a")
STONE = "93705f"             # unpainted brownstone
DARK = "6f5145"
SLATE = shingle("68737b")
COPPER = "79b7a0"
ROOF = "777b7b"
WOOD = "b2967a"
IRON = "2e3436"
DOOR = "6b2a29"
PANE = glass("43525c")
LAMP = warm("ffcf91")
BAY = [(.55, FRONT), (-.85, 10.85), (-2.55, 10.85), (-3.95, FRONT)]
BAY_TOP = [(.42, 8.62), (-.98, 10.36), (-2.42, 10.36), (-3.82, 8.62)]
# Party wall outline in Y and Z, from the street round to the rear.
PROFILE = [(FRONT, EAVE), (8.3, 21.4), (-5.2, 21.95), (BACK, 17.8)]
WELL = (-1.2, 1.1, -1.97, 18.3)   # y0, y1, inner x, floor
# Occupied rooms as (face, column, floor). Shared by both detail levels.
OCCUPIED = {("bay", 1, 0), ("bay", 2, 0), ("wall", 0, 2), ("top", 1, 0),
            ("rear", 0, 1), ("rear", 2, 3)}


def pane(*key):
    return LAMP if key in OCCUPIED else PANE


def roof(y):
    return 21.4+(8.3-y)*.55/13.5


def window(w, s, z, width, h, tint, out=.03, stone=STONE):
    m = w.model
    if m.detail:
        w.panel(s, z-.05, width+.14, h+.1, IRON, out)
        w.box(s, z-.2, width+.32, .2, .16, stone, out)
        w.box(s, z+h+.05, width+.36, .16, .27, stone, out)
    w.panel(s, z, width, h, tint, out+.035)
    if m.detail:
        w.panel(s, z+h*.5, width, .07, IRON, out+.06)


def dormer(w, s, z, width, h, tint, paint, inset, peak=True):
    """A framed opening standing out of the slate."""
    m = w.model
    w.box(s, z-.12, width+.42, inset+.14, h+.34, paint, .14-(inset+.14)/2)
    w.panel(s, z, width, h, tint, .175)
    if m.detail:
        w.panel(s, z+h*.5, width, .07, IRON, .2)
        w.box(s, z+h+.18, width+.66, inset+.28, .17, paint, .22-(inset+.28)/2)
        if peak:
            a, b, c = w.pt(s-width*.5-.24, z+h+.35, .2), w.pt(s+width*.5+.24, z+h+.35, .2), w.pt(s, z+h+.68, .2)
            d, e, f = (w.pt(u, v, -.38) for u, v in
                       ((s-width*.5-.24, z+h+.35), (s+width*.5+.24, z+h+.35), (s, z+h+.68)))
            m.tri(a, b, c, paint)
            m.quad(b, e, f, c, paint)
            m.quad(a, c, f, d, paint)


def shell(m):
    y0, y1, inner, floor = WELL
    m.prism([(-W, BACK), (W, BACK), (W, FRONT), *BAY, (-W, FRONT)], -.6, EAVE, BRICK, cap=False)
    # Upper party walls. The west one opens at the light well.
    east = [(W, y, z) for y, z in PROFILE]
    m.quad((W, BACK, EAVE), east[0], east[1], east[2], BRICK)
    m.tri((W, BACK, EAVE), east[2], east[3], BRICK)
    def west(points):
        for i in range(1, len(points)-1):
            m.tri(*[(-W, *points[j]) for j in (0, i, i+1)], BRICK)
    west([(FRONT, EAVE), (y1, EAVE), (y1, roof(y1)), (8.3, 21.4)])
    west([(y1, EAVE), (y0, EAVE), (y0, floor), (y1, floor)])
    west([(y0, EAVE), (BACK, EAVE), (BACK, 17.8), (-5.2, 21.95), (y0, roof(y0))])
    # Front and rear slate, rear brick above the eave line.
    m.quad((W, FRONT, EAVE), (-W, FRONT, EAVE), (-W, 8.3, 21.4), (W, 8.3, 21.4), SLATE)
    m.quad((-W, BACK, EAVE), (W, BACK, EAVE), (W, BACK, 17.8), (-W, BACK, 17.8), REAR)
    m.quad((-W, BACK, 17.8), (W, BACK, 17.8), (W, -5.2, 21.95), (-W, -5.2, 21.95), SLATE)
    # Gently falling roof around the well.
    for a, b, c, d in ((-W, W, y1, 8.3), (inner, W, y0, y1), (-W, W, -5.2, y0)):
        m.quad((a, c, roof(c)), (b, c, roof(c)), (b, d, roof(d)), (a, d, roof(d)), ROOF)
    m.quad((-W, y0, floor), (inner, y0, floor), (inner, y1, floor), (-W, y1, floor), ROOF)
    m.quad((inner, y0, floor), (-W, y0, floor), (-W, y0, roof(y0)), (inner, y0, roof(y0)), BRICK)
    m.quad((inner, y1, floor), (inner, y0, floor), (inner, y0, roof(y0)), (inner, y1, roof(y1)), BRICK)
    m.quad((-W, y1, floor), (inner, y1, floor), (inner, y1, roof(y1)), (-W, y1, roof(y1)), BRICK)


def fin(m, side):
    """The raised party wall and its verdigris copper coping."""
    a, b = sorted((side*W, side*(W-.34)))
    lift = [(FRONT+.36, EAVE-.1), (8.6, 21.95), (-5.3, 22.4), (BACK-.1, 17.95)]
    runs = [(PROFILE[i], PROFILE[i+1], lift[i], lift[i+1]) for i in range(3)]
    if side < 0:       # leave the well open to the lower roof next door
        y0, y1 = WELL[:2]
        def cut(y):
            t = (8.6-y)/13.9
            return (y, 21.95+.45*t)
        runs[1:2] = [(PROFILE[1], (y1, roof(y1)), lift[1], cut(y1)),
                     ((y0, roof(y0)), PROFILE[2], cut(y0), lift[2])]
    for i, (p, q, r, s) in enumerate(runs):
        tint = COPPER if i == 0 or m.detail else BRICK
        m.quad((b, *r), (a, *r), (a, *s), (b, *s), COPPER)
        m.quad((b, *p), (b, *r), (b, *s), (b, *q), tint)
        m.quad((a, *p), (a, *q), (a, *s), (a, *r), tint)
        m.quad((a, *p), (a, *r), (b, *r), (b, *p), tint)
        m.quad((a, *q), (b, *q), (b, *s), (a, *s), tint)


def street(m):
    path = [(W, FRONT), *BAY, (-W, FRONT)]
    faces = [m.wall(a, b) for a, b in zip(path, path[1:])]
    entry, bay = faces[0], faces[1:4]
    door = 1.95
    for w in faces[:4]:
        mid = w.length/2
        w.box(mid, EAVE-.05, w.length+.12, .5, .3, DARK, .02)
        w.box(mid, 1.35, w.length, .2, .24, STONE, .04)
        for z, h in ((5.32, .28), (6.2, .24), (9.42, .26), (10.2, .2), (13.12, .26)):
            w.panel(mid, z, w.length, h, STONE, .022)
        if m.detail:      # corbelled brick courses and the basement stone
            w.panel(mid, 13.62, w.length, .1, DARK, .026)
            w.panel(mid, 13.86, w.length, .1, DARK, .026)
            w.panel(mid, -.1, w.length, .42, STONE, .022)
    for i, w in enumerate(bay):
        front = i == 1
        for k, (z, h) in enumerate(((2.45, 2.6), (6.65, 2.5), (10.6, 2.3))):
            width = (1.14, 1.08, 1.02)[k] if front else .74
            if front and k == 0 and m.detail:
                for u in (-1, 1):
                    w.box(w.length/2+u*.74, 1.6, .18, .16, 3.9, STONE, .06)
                w.box(w.length/2, 5.5, 1.68, .24, .3, STONE, .08)
            window(w, w.length/2, z, width, h, pane("bay", i, k))
        if m.detail:
            window(w, w.length/2, .42, width, .72, PANE)
    for k, (z, h) in enumerate(((6.75, 2.4), (10.6, 2.3)), 1):
        window(entry, door, z, 1, h, pane("wall", 0, k))
    # Double doors, transom and a gabled brownstone surround.
    entry.panel(door, 1.5, 1.62, 3.2, DARK, .03)
    entry.panel(door, 1.55, 1.38, 2.3, DOOR, .07)
    entry.panel(door, 3.98, 1.38, .55, LAMP, .07)
    for u in (-1, 1):
        entry.box(door+u*1.02, 1.5, .4, .4, 3.3, STONE, .18)
        if m.detail:
            entry.box(door+u*1.02, 4.58, .5, .5, .22, DARK, .2)
            entry.panel(door+u*.345, 2.35, .4, 1.3, glass("3f2f30"), .1)
    entry.box(door, 4.8, 2.62, .56, .42, STONE, .24)
    pediment(entry, door, 5.42, 2.85, .72, STONE, DARK, .5)
    steps(entry, door, 1.5, 2, 2.35, 1.5, "8a7168", count=8, out=.05, base=-.4,
          rails=.24 if m.detail else 0)
    if m.detail:
        m.light(*entry.xy(door, 1.1), 3.4, 3.6, "ffc27a")
        for w, s in ((entry, .13), (faces[4], .04)):
            w.box(s, .1, .1, .1, EAVE, DARK, .07)


def slate_storeys(m):
    # The bay keeps its own faceted slate cap below the added storey.
    lower = [(.62, FRONT), (-.85, 10.93), (-2.55, 10.93), (-4.02, FRONT)]
    for a, b, c, d in zip(lower, lower[1:], BAY_TOP, BAY_TOP[1:]):
        m.quad((*a, 14.55), (*b, 14.55), (*d, 18.35), (*c, 18.35), SLATE)
    m.cap(BAY_TOP, 18.35, ROOF)
    for i, (a, b) in enumerate(zip(BAY, BAY[1:])):
        w = m.wall(a, b)
        dormer(w, w.length/2, 14.95, 1.04 if i == 1 else .68, 2.2, pane("attic", i, 0), "9a644b", .62)
        t = m.wall(BAY_TOP[i], BAY_TOP[i+1])
        t.box(t.length/2, 18.3, t.length+.08, .22, .16, COPPER, .02)
    base = m.wall((W, FRONT), (-W, FRONT))
    dormer(base, 1.95, 14.95, .98, 2.2, pane("attic", 3, 0), "9a644b", .62)
    top = m.wall((W, 8.72), (-W, 8.72))
    for i in range(3):
        dormer(top, W+(i-1)*2.18, 18.85, .92, 1.62, pane("top", i, 0), DARK, .5, peak=False)
    top.box(W, 21.32, 2*W-.68, .3, .2, COPPER, .35-.72)


def rear(m):
    w = m.wall((-W, BACK), (W, BACK))
    w.panel(W, -.4, 2*W, EAVE+.4, REAR, .015)
    for k, (z, h) in enumerate(((2.4, 2.3), (6.6, 2.2), (10.5, 2.1), (14.5, 1.9))):
        for i in range(3):
            window(w, W+(i-1)*2.45, z, .98, h, pane("rear", i, k), .03, "a99a88")
    if m.detail:
        w.box(W, 17.66, 2*W-.68, .3, .16, COPPER, .03)


def rooftop(m):
    # Stair penthouse from the survey, with the rooflight seen from above.
    m.box(2.87, -1.15, 21.6, 1.86, 2.9, 2.2, "7b8584")
    m.box(2.87, -1.15, 23.8, 1.05, 1.15, .16, glass("a5b9bf"))
    # Timber deck north, west and south of it.
    for x0, x1, y0, y1 in ((-1.75, 1.9, -4.6, 6.7), (1.9, 3.6, .4, 6.7)):
        m.box((x0+x1)/2, (y0+y1)/2, 21.55, x1-x0, y1-y0, .56, WOOD)
    m.box(2.6, 4.35, 22.11, 1.7, 1.5, .34, "d6d8d4")
    if m.detail:
        m.box(2.6, 4.35, 22.45, 1.36, 1.16, .05, glass("64767f"))
        for y in (2.2, 3.65, 5.1):
            m.box(-2.75, y, 21.5, .75, .95, 1.15, metal("c3c8c6"))
        m.box(1.92, -1.15, 22.12, .04, .85, 1.55, IRON)


def fire_balconies(m):
    """Small iron landings on the west side of the bay."""
    for z in (6.35, 10.3, 14.45):
        m.box(-3.68, 10.35, z, .72, .85, .07, IRON)
        for h in (.45, .9):
            m.rail([(-4.02, 10.75, z+h), (-3.34, 10.75, z+h), (-3.34, 10.2, z+h)], .022, IRON, 4)
        for x, y in ((-4.02, 10.75), (-3.68, 10.75), (-3.34, 10.75)):
            m.beam((x, y, z), (x, y, z+.9), .02, IRON, 4)


def build(m):
    shell(m)
    for side in (-1, 1):
        fin(m, side)
    street(m)
    slate_storeys(m)
    rear(m)
    rooftop(m)
    m.box(-1.75, 12.55, -.1, 4.1, .8, .95, leaf("55754a"))
    if m.detail:
        fire_balconies(m)
