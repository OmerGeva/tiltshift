"""The Artisan. A brick apartment court behind older E Street shopfronts."""
from math import cos, sin, pi
from art import rectangle, brick, glass, window, warm, metal, ashlar, washed

PLACE = dict(
    name="The Artisan",
    at=[-77.0249574, 38.8964784],
    angle=0,
    group="building",
    detail=56,
    replace=[[0, 0, 4, 4]],
    view=[-1, -10, 16, 19.45, 43, 26],
)

RED = brick("bd8c67")
BUFF = "e3d5b7"
STONE = ashlar("d9c9a8")
TAN = brick("9c8560")
CREAM = "ebe6d6"
PANE = glass("40586a")
SHOP = glass("2c3a42")
MAROON = "623b36"
GRAVEL = "c9b594"
DECK = "c8c0b0"
ROOF = 33.0

# Surveyed roof outline with the court joined to its opening on the south.
TOWER = [(-21.28, -18.39), (-11.1, -18.39), (-11.1, -16.2), (-5.42, -16.2),
         (-5.42, -4.8), (-9.6, -4.7), (-9.7, .43), (-8.6, 1.58), (-7.03, 1.58),
         (-7.03, -.23), (6.5, -.23), (6.5, 1.53), (7.7, 1.56), (9.2, .15),
         (9.2, -4.8), (4.71, -4.86), (4.71, -24.71), (20.2, -24.76),
         (20.21, 24.5), (2.96, 24.5), (2.96, 23.12), (-17.14, 23.12),
         (-17.14, 22.15), (-20.59, 22.15), (-20.59, -13.55), (-21.28, -13.55)]


def level(j):
    """Floor elevation. A tall ground floor carries ten even storeys."""
    return 0 if j == 0 else 4.8+2.82*(j-1)


def stack(m, w, s, size, lo, hi, key, infill, out=.05, split=2):
    """One vertical run of windows. The same rooms are lit at both scales."""
    a, b = level(lo)+.62, level(hi)+2.38
    w.panel(s, a, size, b-a, PANE, out)
    for j in range(lo, hi+1):
        if (7*key+5*j+key*j) % 11 == 3:
            k = -1 if (key+j) % 2 else 1
            w.panel(s+k*size/4, level(j)+.62, size/2, 1.76,
                    window("5b5a50"), out+.04)
        if j > lo:
            w.panel(s, level(j)-.44, size, 1.06, infill, out+.09)
    if m.detail:
        for k in range(1, split):
            w.panel(s+size*(k/split-.5), a, .1, b-a, BUFF, out+.13)


def pen(m, x0, x1, y0, y1, top, floor="6c6a64"):
    """Open rooftop screen with a dark well for plant."""
    t = .32
    x, y, wide, deep = (x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0
    h = top-ROOF
    for v in (y0+t/2, y1-t/2):
        m.box(x, v, ROOF, wide, t, h, "d8ccb4", top="f0eadc", bottom=False)
    for u in (x0+t/2, x1-t/2):
        m.box(u, y, ROOF, t, deep-2*t, h, "d8ccb4", top="f0eadc", bottom=False)
    m.cap(rectangle(x, y, wide-2*t, deep-2*t), ROOF+.14, floor)


def tower(m):
    m.prism(TOWER, -3, ROOF, RED, DECK)
    walls = m.walls(TOWER)
    for i, w in enumerate(walls):
        c = w.length/2
        # Buff courses above the base and under the top storey, then a deep cornice.
        for z, h in ((7.24, .4), (29.84, .34)):
            w.box(c, z, w.length+.3, .3, h, BUFF, .06)
        w.box(c, ROOF-.35, w.length+.5, .8, .5, BUFF, .14)
        w.box(c, ROOF+.15, w.length+.7, .9, .55, "ddcfb0", .16)
    # Wall number, lowest storey, spacing, width.
    plan = {2: (5, 2.8, 1.5), 3: (2, 3.7, 1.9), 4: (1, 4.2, 2.0),
            5: (1, 5.1, 2.4), 6: (1, 1.6, 1.0), 9: (1, 3.4, 2.0),
            12: (1, 2.0, 1.3), 13: (1, 5.0, 2.4), 14: (1, 4.5, 2.0),
            15: (2, 4.0, 1.9), 18: (1, 3.45, 1.9), 20: (1, 3.35, 1.9),
            22: (1, 3.4, 1.7), 23: (2, 3.6, 1.8), 25: (2, 4.8, 1.8)}
    for i, (lo, bay, size) in plan.items():
        w = walls[i]
        n = max(1, round(w.length/bay))
        for k in range(n):
            s = w.length*(k+.5)/n
            if size < w.length-.25:
                stack(m, w, s, size, lo, 10, 13*i+k, BUFF if k % 3 == 1 else RED)
    # West wing above the lower roofs: paired sashes between brick piers.
    w = walls[0]
    for k, (s, size) in enumerate(((1.35, 1.1), (3.5, 1.5), (5.3, 1.5), (7.1, 1.5), (9.1, 1.1))):
        stack(m, w, s, size, 5, 10, 90+k, BUFF if 0 < k < 4 else RED)
    if m.detail:
        for s in (.35, 2.4, 8.15, 9.85):
            w.box(s, 16.5, .5, .24, 13.3, RED, .12)
    # Recessed balconies are strongest on the court side of the east wing.
    w = walls[15]
    for s in (1.985, 13.895):
        for j in range(4, 11):
            z = level(j)
            w.panel(s, z+.08, 2.35, 2.42, "4b3b32", .2)
            if m.detail:
                w.box(s, z-.06, 2.6, .62, .16, BUFF, .3)
                for h in (.45, .75, 1.05):
                    w.panel(s, z+h, 2.5, .055, "37413f", .6)


def street_wing(m):
    w = m.wall((4.71, -24.72), (20.2, -24.76))
    # Two-storey stone shopfront under a dark canopy.
    w.box(w.length/2, -3, w.length, .3, 10.24, STONE, .08)
    for k, s in enumerate((2.3, 5.95, 9.6, 13.2)):
        w.panel(s, .55, 2.75, 3.1, warm("5a5145") if k == 2 else SHOP, .26)
        w.panel(s, 4.95, 2.35, 1.72, PANE, .26)
        if m.detail:
            for d in (-.7, .7):
                w.panel(s+d, .55, .09, 3.1, BUFF, .31)
            w.panel(s, 4.95, .1, 1.72, BUFF, .31)
    w.box(w.length/2, 3.83, w.length-.4, 1.05, .3, "39423f", .7)
    if m.detail:
        w.box(w.length/2, 4.55, w.length+.1, .5, .22, BUFF, .22)
        w.box(w.length/2, 7.12, w.length+.2, .6, .36, BUFF, .22)
        m.light(14.4, -26.1, 3.4, 3.2, "ffc988")
    # Side windows leave plain masonry around the shallow surveyed oriel.
    for k, (s, size) in enumerate(((1.25, 1.05), (3.35, 1.45), (12.45, 1.5), (14.45, 1.05))):
        stack(m, w, s, size, 2, 10, 41+k, BUFF)
    ring = [(9.42, -24.7), (10.03, -25.46), (15.17, -25.46), (15.6, -24.72)]
    m.prism(ring, 7.5, 28.9, BUFF, "eee5cf", bottom=True)
    f = m.wall(ring[1], ring[2])
    for k, s in enumerate((.92, 2.57, 4.22)):
        stack(m, f, s, 1.32, 2, 9, 61+k, "efe5cd", split=1)
    for k, (a, b) in enumerate(((ring[0], ring[1]), (ring[2], ring[3]))):
        side = m.wall(a, b)
        stack(m, side, side.length/2, .6, 2, 9, 71+k, "efe5cd", split=1)
    f.box(f.length/2, 28.72, f.length+.55, .62, .36, "eee5cf", .1)
    stack(m, w, 7.8, 3.6, 10, 10, 77, BUFF, split=3)


def shopfront(m, w, bays, top, frame, key):
    """Glazed ground floor and a row of transoms in an existing old wall."""
    step = (w.length-.7)/bays
    for k in range(bays):
        s = .35+step*(k+.5)
        entry = k == bays//2
        w.panel(s, .22 if entry else .72, step-.42, 3.1 if entry else 2.6,
                warm("5d5344") if (k+key) % 3 == 1 else SHOP, .09)
        w.panel(s, 4.35, step-.42, 1.35, PANE, .09)
        if m.detail:
            for d in (range(1, 4)):
                w.panel(s+(step-.42)*(d/4-.5), 4.35, .08, 1.35, frame, .14)
            w.panel(s, 4.98, step-.42, .07, frame, .15)
            if entry:
                w.panel(s, .22, .09, 2.35, frame, .15)
                w.panel(s, 2.57, step-.42, .12, frame, .16)


def arched_shop(m):
    """915 E Street: tan brick over pale terracotta, with a bowed parapet."""
    x0, x1, y = -20.65, -11.1, -24.35
    m.prism([(x0, y), (x1, y), (x1, -18.39), (x0, -18.39)], -3, 14.3, TAN, GRAVEL)
    w = m.wall((x0, y), (x1, y))
    c = w.length/2
    w.panel(c, -3, w.length, 10.35, CREAM, .035)
    w.panel(c, -3, w.length, 3.62, "bd8476", .06)
    shopfront(m, w, 3, 7, CREAM, 0)
    for s in (c-1.4, c+1.4):
        w.box(s, 0, .38, .34, 3.5, "bd8476", .15)
    w.box(c, 3.52, w.length+.3, .95, .48, CREAM, .4)
    w.box(c, 5.98, w.length, .36, .24, CREAM, .15)
    w.box(c, 7.1, w.length+.12, .5, .34, CREAM, .2)
    # Narrow, triple and narrow openings across the two main floors.
    for k, (s, size) in enumerate(((1.75, 1.05), (c, 3.7), (w.length-1.75, 1.05))):
        w.panel(s, 7.9, size, 5.0, PANE, .05)
        w.panel(s, 10.05, size, .8, MAROON, .12)
        if k == 1:
            w.panel(s-1.2, 10.85, 1.1, 2.05, window("665c4c"), .08)
        if m.detail:
            for e in (-size/2, size/2) + ((-.62, .62) if k == 1 else ()):
                w.panel(s+e, 7.9, .13, 5.0, MAROON, .15)
            for z in (9.0, 11.9):
                w.panel(s, z, size, .09, MAROON, .14)
            w.box(s, 7.76, size+.25, .24, .15, CREAM, .1)
    if m.detail:
        for s in (.75, 2.75, w.length-2.75, w.length-.75):
            w.panel(s, 13.02, .36, .36, CREAM, .08)
        for k in range(17):
            w.box(.4+(w.length-.8)*k/16, 13.5, .24, .5, .27, CREAM, .28)
    w.box(c, 13.42, w.length+.1, .28, .2, CREAM, .1)
    w.box(c, 13.77, w.length+.34, .95, .5, CREAM, .3)
    # The parapet is an original shallow segmental curve.
    n = 12 if m.detail else 6
    pts = [(.45+(w.length-.9)*i/n, 14.9+1.05*sin(pi*i/n)) for i in range(n+1)]
    for (s, z), (t, h) in zip(pts, pts[1:]):
        m.quad(w.pt(s, 14.2), w.pt(t, 14.2), w.pt(t, h), w.pt(s, z), TAN)
        m.quad(w.pt(t, 14.2, -.4), w.pt(s, 14.2, -.4), w.pt(s, z, -.4), w.pt(t, h, -.4), TAN)
        m.quad(w.pt(s, z+.02, .14), w.pt(t, h+.02, .14), w.pt(t, h+.02, -.46), w.pt(s, z+.02, -.46), CREAM)
        m.quad(w.pt(s, z-.2, .14), w.pt(t, h-.2, .14), w.pt(t, h+.02, .14), w.pt(s, z+.02, .14), CREAM)
    for s in (.32, w.length-.32):
        w.box(s, 14.2, .64, .55, .95, CREAM, -.12)
    if m.detail:
        w.panel(c, 15.05, .4, .4, CREAM, .03)


def arcade_shop(m):
    """913 E Street: three round-headed bays between brick pilasters."""
    x0, x1, y = -11.1, -1.94, -24.35
    m.prism([(x0, y), (x1, y), (x1, -18.39), (x0, -18.39)], -3, 12.5, TAN, GRAVEL)
    w = m.wall((x0, y), (x1, y))
    c = w.length/2
    w.panel(c, -3, w.length, 10.2, "ded3b8", .035)
    shopfront(m, w, 3, 7, "ded3b8", 1)
    w.box(c, 5.95, w.length, .32, .26, BUFF, .12)
    w.box(c, 6.92, w.length+.05, .42, .33, BUFF, .16)
    for k in range(3):
        s = c+(k-1)*2.75
        w.arch(s, 7.3, 1.98, 3.42, BUFF, .05, 10 if m.detail else 5)
        w.arch(s, 7.3, 1.66, 3.24, TAN, .09, 10 if m.detail else 5)
        w.panel(s, 7.3, 1.62, 2.3, window("6a6354") if k == 2 else PANE, .13)
        if m.detail:
            w.panel(s, 8.42, 1.62, .1, BUFF, .18)
            w.box(s, 9.58, 1.95, .24, .16, BUFF, .1)
            w.box(s, 10.42, .25, .26, .42, BUFF, .12)
    for k in range(4):
        s = c+(k-1.5)*2.75
        w.box(s, 7.25, .46, .3, 3.5, TAN, .1)
        if m.detail:
            w.box(s, 10.5, .66, .42, .26, BUFF, .12)
    w.box(c, 10.78, w.length, .36, .24, BUFF, .12)
    if m.detail:
        for k in range(15):
            w.box(.35+(w.length-.7)*k/14, 11.17, .2, .55, .2, BUFF, .28)
    w.box(c, 11.36, w.length+.1, .9, .34, BUFF, .3)
    w.box(c, 12.42, w.length, .55, .26, BUFF, -.1)
    # Low roof hatch seen in the overhead reference.
    m.box(-9.6, -21.2, 12.5, 1.4, 2, .65, "aa9d85", top="746f66")


def small_shop(m):
    """911 E Street: a narrow pale front with two rows of dark red windows."""
    x0, x1, y = -1.94, 4.71, -23.82
    m.prism([(x0, y), (x1, y), (x1, -18.39), (x0, -18.39)], -3, 11.1, "c4bba5", GRAVEL)
    w = m.wall((x0, y), (x1, y))
    c = w.length/2
    w.panel(c, .45, w.length-.9, 2.75, SHOP, .06)
    w.panel(c, .3, 1.25, 2.6, warm("67513e"), .1)
    w.box(c, 3.35, w.length-.5, .9, .32, "8e3f37", .45)
    for j, z in enumerate((4.75, 7.75)):
        w.panel(c, z, w.length-1.1, 2.0, PANE, .05)
        if j:
            w.panel(c-1.86, z, 1.7, 2.0, window("65594a"), .08)
        w.box(c, z-.3, w.length-.6, .28, .2, CREAM, .1)
        for k in range(4 if m.detail else 0):
            w.panel(.55+(w.length-1.1)*k/3, z, .2, 2.0, MAROON, .13)
        if m.detail:
            for k in range(3):
                w.panel(.55+(w.length-1.1)*(k+.5)/3, z, .08, 2.0, MAROON, .12)
            w.panel(c, z+1.25, w.length-1.1, .1, MAROON, .14)
    w.box(c, 10.25, w.length, .6, .36, CREAM, .18)
    w.box(c, 11.02, w.length, .4, .2, CREAM, -.08)


def court(m):
    # A planted terrace, closed by the lower street buildings.
    low = [(-11.1, -18.39), (4.71, -18.39), (4.71, -12.5), (-5.42, -12.5),
           (-5.42, -16.2), (-11.1, -16.2)]
    m.prism(low, -3, 5.0, RED, "bdb3a1")
    m.cap([(-5.42, -12.5), (4.71, -12.5), (4.71, -4.86), (9.2, -4.8), (9.2, .15),
           (7.7, 1.56), (6.5, 1.53), (6.5, -.23), (-7.03, -.23), (-7.03, 1.58),
           (-8.6, 1.58), (-9.7, .43), (-9.6, -4.7), (-5.42, -4.8)], .16, "b8ad9b")
    m.column(-.35, -6.2, .16, 2.9, .5, "9c9484", 16 if m.detail else 8, cap="6f8f55")
    if m.detail:
        for x in (-3.9, -1.3, 1.3, 3.6):
            m.box(x, -17.2, 5.0, 1.6, .8, .7, "8a8172", top="65834e")
        for x, y in ((-7.4, -2.8), (7.1, -2.8)):
            m.box(x, y, .16, 2.4, 1.6, .55, "8a8172", top="65834e")


def roof(m):
    z = ROOF+.07
    # Gravel to the north, pale walking deck around the court.
    m.cap([(-20, 15.8), (19.6, 15.8), (19.6, 23.8), (3.55, 23.8), (3.55, 22.4),
           (-16.5, 22.4), (-16.5, 21.5), (-20, 21.5)], z, GRAVEL)
    pen(m, -20.2, -12.8, 10.2, 15.4, 36.9, GRAVEL)
    pen(m, -8.3, .9, 10.2, 15.4, 36.9)
    pen(m, .9, 5.5, 10.2, 15.4, 36.9, GRAVEL)
    pen(m, 5.5, 13.1, 10.2, 12.5, 36.4)
    pen(m, 13.1, 17.6, 6.4, 12.5, 36.4)
    pen(m, -20.2, -13.7, 2.8, 10.2, 36.4)
    # Tall lift and stair heads, one on each wing.
    for x, y in ((-16.4, -4.3), (15.2, -9.3)):
        m.box(x, y, ROOF, 6.2, 2.7, 4.98, "d8ccb4", top="f0eadc", bottom=False)
        m.cap(rectangle(x, y, 5.3, 1.8), ROOF+5.03, "59605f")
    if not m.detail:
        return
    # A low guard follows the setback of the roof terrace.
    steel = metal("77786f")
    west = [(-19.4, -16.4), (-12.8, -16.4), (-12.8, -14.4), (-7.3, -14.4), (-7.3, -6.6),
            (-11.3, -6.4), (-11.3, 1.2), (-9.3, 3.5), (-5.2, 3.5), (-5.2, 1.7),
            (4.7, 1.7), (4.7, 3.5), (8.5, 3.5), (11.0, .9), (11.0, -6.6),
            (6.6, -6.6), (6.6, -22.7), (18.4, -22.7), (18.4, 5.6)]
    for a, b in zip(west, west[1:]):
        w = m.wall(a, b)
        for h in (.48, .92):
            w.box(w.length/2, ROOF+h, w.length, .07, .07, steel)
        n = max(1, round(w.length/2.2))
        for k in range(n):
            w.box(w.length*k/n, ROOF, .07, .07, .92, steel)
    fan = "4b5355"
    for x, y in ((-16.4, 6.8), (-16.4, 4.5), (-4.6, 12.8), (15.3, 9.6)):
        m.box(x, y, ROOF+.14, 3.2, 1.7, 1.8, "aeb3ad", top=fan)
    # Small condensers sit in loose clusters, with seating on the south deck.
    for x, y, nx, ny in ((-10.2, 18.3, 2, 3), (-3.6, 18.7, 3, 3), (1.6, 18.7, 3, 3),
                         (8.2, 18.0, 3, 3), (14.6, 18.6, 4, 2), (15.6, -1.6, 2, 5),
                         (7.4, -19.0, 2, 4), (16.2, -18.6, 2, 5), (-18.4, -7.4, 5, 2)):
        for i in range(nx):
            for j in range(ny):
                m.box(x+1.15*i, y+1.2*j, z, .72, .72, .8, "8f9690", top=fan, bottom=False)
    for x in (11.4, 12.5, 13.6):
        m.box(x, -14.9, ROOF+.05, .65, 1.8, .4, "a9744c", bottom=False)
    for x, y in ((-9.9, -9.2), (8.2, -13.2), (11.8, -20.8)):
        m.column(x, y, ROOF+.05, .7, .7, "837c6e", 8, cap="6d8a50")


def build(m):
    tower(m)
    street_wing(m)
    arched_shop(m)
    arcade_shop(m)
    small_shop(m)
    court(m)
    roof(m)
