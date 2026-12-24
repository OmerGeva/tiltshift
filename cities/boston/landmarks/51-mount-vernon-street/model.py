"""51 Mount Vernon Street, a brick rowhouse on Beacon Hill, with its low
rear ell and garden court. Plan and roof planes follow Boston 3D sheet
BOS_H_4. Heights come from USGS lidar, less 31.0 m, the street at the door.
The facade composition is an estimate. source.json has the details.
"""
from math import cos, sin, radians
from art import brick, ashlar, shingle, metal, glass, window, warm, pavers

TURN = 2.1
# The assigned survey block spans the court and the ell of No. 49 as well.
COURT = [(-6.58, -6.7), (7.1, -6.5), (6.78, 6.2), (-6.42, 6.2)]


def plan(x, y):
    """Metres east and north of the survey point to the house's own axes."""
    a = radians(TURN)
    x, y = x+1.96, y+14.47
    return x*cos(a)+y*sin(a), y*cos(a)-x*sin(a)


PLACE = dict(name="51 Mount Vernon Street", at=[-71.06568791, 42.35845897], angle=TURN,
             group="building", view=[0, -1, 9.5, 20.0, 54, 24], anchor=[0, 0, 21.6], detail=60,
             replace=[[plan(*p) for p in COURT]],
             buildingCut=[[0, 0, 9.06, 14.9], [-2.45, -7.8, 3.1, 1.2]])

W, F, R = 4.485, -7.41, 7.41      # half the width, street wall, rear wall
EAVE, RIDGE = 14.6, 18.65
RED = brick("a65a49")
OLD = brick("9c5a4a")
PARTY = brick("8f5548")
STONE = ashlar("b79a86")
GRANITE = ashlar("a9a7a2")
TRIM = "eee6d6"
SLATE = shingle("5d6570")
FLAT = "777a7c"
LEAD = "66717a"
IRON = "2f3336"
DARK = glass("3c4c59")


def pane(key, theme=0):
    """A few rooms are occupied, the same ones at both levels of detail."""
    if key in (2, 7, 13, 18, 24):
        return warm("5b5a52") if key % 2 else window("4d5860")
    return DARK


def opening(m, w, s, z, wide, h, key, trim=TRIM, arch=False):
    fill = pane(key)
    if not m.detail:
        w.panel(s, z, wide, h, fill, .06)
        return
    (w.arch if arch else w.panel)(s, z-.04, wide+.2, h+.16, trim, .03)
    (w.arch if arch else w.panel)(s, z+.06, wide, h-.06, fill, .06)
    w.panel(s, z+h*.5, wide, .07, trim, .085)
    w.panel(s, z+.06, .05, h-.16, trim, .08)
    w.box(s, z-.14, wide+.36, .2, .13, trim, .06)
    if not arch:
        w.box(s, z+h+.02, wide+.4, .14, .27, trim, .03)


def front(m):
    w = m.wall((-W, F), (W, F))
    # Granite base and stone belt over the ground floor.
    w.box(W, .0, 2*W, .16, .55, GRANITE, .05)
    w.box(W, 3.42, 2*W, .16, .24, TRIM, .05)
    for i, x in enumerate((-3.25, -1.45, .5)):
        opening(m, w, x+W, .98, 1.08, 2.05, i, arch=True)
    # Panelled door in a stone surround with a shallow hood.
    d = 2.9+W
    w.panel(d, .25, 1.95, 2.95, STONE, .05)
    w.panel(d, .4, 1.12, 2.1, "2d3b35", .09)
    w.panel(d, 2.56, 1.12, .42, pane(7), .09)
    w.box(d, 3.12, 2.3, .62, .26, STONE, .25)
    for side in (-.86, .86):
        w.box(d+side, .25, .26, .34, 2.87, STONE, .13)
    w.box(d, -.6, 1.9, .5, .85, GRANITE, .25)
    w.box(d, -.6, 2.2, .45, .6, GRANITE, .72)
    if m.detail:
        w.panel(d, .62, .44, .8, "394a43", .1)
        w.panel(d, 1.58, .44, .72, "394a43", .1)
        m.light(*w.xy(d+1.2, .4), 2.6, 3.2, "ffc98a", True)
    # Two bays of windows beside the oriel, on three upper floors.
    for k, (z, h) in enumerate(((4.3, 2.35), (8.0, 2.1), (11.55, 1.75))):
        for i, x in enumerate((.72, 2.95)):
            opening(m, w, x+W, z, 1.08, h, 4+3*k+i+(k == 2))
    # Eaves course with a gutter.
    w.box(W, EAVE-.62, 2*W, .22, .34, TRIM, .08)
    w.box(W, EAVE-.28, 2*W, .5, .3, TRIM, .22)
    if m.detail:
        for i in range(24):
            w.box((i+.5)*2*W/24, EAVE-.42, .17, .16, .14, TRIM, .24)


def oriel(m):
    """Three upper storeys of canted bay. The lidar gives its roof and reach."""
    def ring(k=0):
        return [(-3.95-k, F+.02), (-3.3-k*.4, F-.8-k), (-1.6+k*.4, F-.8-k), (-.95+k, F+.02)]
    base = [(-3.6, F+.02), (-3.1, F-.18), (-1.8, F-.18), (-1.3, F+.02)]
    m.prism(base, 3.0, 3.75, STONE, roof=ring(), cap=False, bottom=True)
    m.prism(ring(), 3.75, 13.25, STONE, cap=False)
    m.prism(ring(.12), 13.25, 13.6, TRIM, cap=LEAD, bottom=True)
    for z in (7.32, 10.9):
        m.prism(ring(.07), z, z+.2, TRIM, bottom=m.detail)
    r = ring()
    for k, (z, h) in enumerate(((4.35, 2.45), (8.0, 2.25), (11.5, 1.5))):
        for i, (a, b) in enumerate(zip(r, r[1:])):
            wall = m.wall(a, b)
            wide = 1.24 if i == 1 else .7
            fill = pane(13 if (k, i) == (1, 1) else 24 if (k, i) == (0, 1) else 0)
            if m.detail:
                wall.panel(wall.length/2, z-.08, wide+.16, h+.16, TRIM, .025)
            wall.panel(wall.length/2, z, wide, h, fill, .05)
            if m.detail:
                wall.panel(wall.length/2, z+h*.5, wide, .07, TRIM, .07)


def roof(m):
    # Gable with a flat crown. Gable ends are the brick party walls.
    y1, y2, back = F+5.8, 1.6, 15.1
    m.quad((-W, F, EAVE), (W, F, EAVE), (W, y1, RIDGE), (-W, y1, RIDGE), SLATE)
    m.quad((-W, y1, RIDGE), (W, y1, RIDGE), (W, y2, RIDGE), (-W, y2, RIDGE), FLAT)
    m.quad((-W, y2, RIDGE), (W, y2, RIDGE), (W, R, back), (-W, R, back), SLATE)
    for x, s in ((-W, -1), (W, 1)):
        p = [(x, F, 0), (x, F, EAVE), (x, y1, RIDGE), (x, y2, RIDGE), (x, R, back), (x, R, 0)]
        for a, b in zip(p[1:4], p[2:5]):
            low, high = (*a[:2], 0), (*b[:2], 0)
            m.quad(*((low, high, b, a) if s > 0 else (high, low, a, b)), PARTY)
    # Broad front dormer, flush with the eaves and dying into the slope.
    a, b, y, end = -3.35, 3.4, F+.42, -4.06
    lo = EAVE+.7*.42
    m.quad((a, y, 16.15), (b, y, 16.15), (b, end, 16.97), (a, end, 16.97), LEAD)
    m.quad((a, y, lo), (b, y, lo), (b, y, 16.15), (a, y, 16.15), SLATE)
    m.tri((a, y, lo), (a, y, 16.15), (a, end, 16.97), SLATE)
    m.tri((b, y, lo), (b, end, 16.97), (b, y, 16.15), SLATE)
    w = m.wall((a, y), (b, y))
    for i in range(4):
        s = (i+.5)*w.length/4
        if m.detail:
            w.panel(s, 14.98, 1.28, 1.06, TRIM, .025)
        w.panel(s, 15.06, 1.1, .9, pane(18 if i == 2 else 0), .05)
        if m.detail:
            w.panel(s, 15.06, .06, .9, TRIM, .07)
    w.box(w.length/2, 16.03, w.length+.12, .16, .14, TRIM, .05)
    # Rear dormer carries a timber deck inside a solid rail.
    a, b, y0, deck, top = -2.95, 3.5, 3.25, 17.1, 18.05
    ring = [(a, y0), (b, y0), (b, 7.25), (a, 7.25)]
    m.prism(ring, 14.9, deck, SLATE, cap=pavers("b59b7c"))
    for (x, y, w, d) in ((a+.07, 5.25, .14, 4), (b-.07, 5.25, .14, 4), ((a+b)/2, 7.18, b-a-.28, .14)):
        m.box(x, y, deck, w, d, top-deck, "a48d72", bottom=False)
    back_wall = m.wall((b, 7.25), (a, 7.25))
    for i in range(3):
        opening(m, back_wall, 1.1+2.12*i, 15.35, 1.15, 1.35, 7 if i == 1 else 0)
    if m.detail:
        m.box(-1.2, 6.1, deck, 1.5, .5, .42, "8a7258", bottom=False)
        m.column(.8, 5.6, deck, .5, .7, "d8d0c2", 10)
        for x, y in ((2.9, 6.7), (-2.4, 6.7), (2.9, 4.2)):
            m.box(x, y, deck, .42, .42, .4, "6b625a", bottom=False)
            m.ellipsoid(x, y, deck+.68, .34, .34, .4, "5c7d4a", 7, 4)
    # Skylights between the ridge and the deck, one more on the crown.
    def on(y): return RIDGE-(y-y2)*(RIDGE-back)/(R-y2)
    for x, wide in ((-2.55, .62), (-1.2, .85), (.2, .85), (1.6, .85)):
        ya, yb = 1.85, 3.12
        p = [(x-wide/2, ya), (x+wide/2, ya), (x+wide/2, yb), (x-wide/2, yb)]
        m.sides(p, 17.6, p, 18.02, LEAD)
        lift = [(*q, on(q[1])+.16) for q in p]
        m.quad(*lift, TRIM)
        q = [(x+(px-x)*.82, 2.48+(py-2.48)*.86) for px, py in p]
        m.quad(*[(*k, on(k[1])+.2) for k in q], glass("6f8ea0"))
    m.box(-2.6, .5, RIDGE, .95, 1.1, .22, LEAD, top=glass("88a4b2"), bottom=False)
    m.box(1.2, .15, RIDGE, .8, .8, .5, metal("a7adb0"), bottom=False)
    if m.detail:
        m.column(1.2, .15, RIDGE+.5, .27, .2, metal("868d90"), 10)


def chimneys(m):
    # Survey positions in the two party walls. Pots reach the lidar maximum.
    for x, y, w, d, top, pots in ((-4.17, 3.25, .62, 1.95, 19.95, 3), (-3.6, 4.55, .5, 1.58, 19.95, 2),
                                  (-4.17, -3.82, .62, 2.1, 19.95, 3), (4.18, 3.14, .6, 1.8, 20.05, 3),
                                  (4.15, -3.4, .66, 1.82, 20.05, 3)):
        m.box(x, y, 14.8, w, d, top-14.8-.2, OLD, bottom=False, top=False)
        m.box(x, y, top-.2, w+.12, d+.14, .2, STONE)
        for i in range(pots):
            m.column(x, y+((i+.5)/pots-.5)*d*.9, top, .15, .55, "b9775a", 7 if m.detail else 5, .12, IRON)


def neighbours(m):
    """Close the exposed ends of the survey houses on either side.

    They stand on a lower datum in the generated tile, so their gables rise
    past this roof and lose their party walls to the cut.
    """
    for s, line in ((-1, [(F, 18.65), (-.12, 21.3), (R, 18.65)]),
                    (1, [(F, 16.6), (-1.35, 19.65), (.2, 20.45), (R, 16.6)])):
        x = s*(W+.028)
        for (y1, z1), (y2, z2) in zip(line, line[1:]):
            q = [(x, y1, 12), (x, y2, 12), (x, y2, z2), (x, y1, z1)]
            m.quad(*q, PARTY)
            m.quad(*q[::-1], PARTY)


def rear(m):
    m.quad((W, R, 0), (-W, R, 0), (-W, R, 15.1), (W, R, 15.1), OLD)
    w = m.wall((W, R), (-W, R))
    for k, z in enumerate((.7, 4.3, 8.0, 11.5)):
        for i, x in enumerate((3.3, 1.45)):
            opening(m, w, W-x, z, 1.05, 1.9, 18 if (k, i) == (1, 1) else 2 if (k, i) == (3, 0) else 0, STONE)
    w.box(W, 14.78, 2*W, .3, .26, TRIM, .12)
    # Stair wing in the corner, four storeys with a parapet.
    x1, x2, y2 = -4.42, .3, 9.1
    wing = [(x1, R), (x2, R), (x2, y2), (x1, y2)]
    m.prism(wing, 0, 14.25, OLD, cap=False)
    m.prism([(x1+.22, R+.02), (x2-.22, R+.02), (x2-.22, y2-.22), (x1+.22, y2-.22)], 13.4, 13.42, FLAT)
    inner = [(x1+.22, R), (x2-.22, R), (x2-.22, y2-.22), (x1+.22, y2-.22)]
    m.sides(inner[::-1], 13.4, inner[::-1], 14.25, OLD)
    m.cap(wing, 14.25, STONE, [inner[::-1]])
    w = m.wall((x2, y2), (x1, y2))
    for k, z in enumerate((7.3, 10.7)):
        for i in range(2):
            opening(m, w, 1.25+2.1*i, z, .95, 1.75, 13 if (k, i) == (0, 1) else 0, STONE)
    # Two-storey ell along the west side, the inner half slightly higher.
    ell = [plan(*p) for p in ((-2.05, -5.55), (-2.1, -2), (-6.5, -2), (-6.52, -5.6))]
    far = [plan(*p) for p in ((-2.1, -2), (-2.3, 6.2), (-6.4, 6.2), (-6.5, -2))]
    m.prism(ell, 0, 6.3, OLD, cap=FLAT)
    m.prism(far, 0, 4.9, OLD, cap=FLAT)
    for i, (r, top) in enumerate(((ell, 6.3), (far, 4.9))):
        side = m.wall(r[0], r[1])
        side.box(side.length/2, top-.2, side.length, .22, .24, "5d4a42", .09)
    side = m.wall(far[0], far[1])
    for i, s in enumerate((1.3, 3.5, 5.7, 7.2)):
        opening(m, side, s, 2.75, .85, 1.5, 24 if i == 1 else 0, STONE)
    for s, wide, key in ((1.3, .95, 0), (3.6, 1.6, 7), (6.2, 1.6, 0)):
        side.panel(s, .1, wide, 2.05, pane(key), .05)
        if m.detail:
            side.panel(s, .1, .07, 2.05, IRON, .07)
    # Low garden wall building across the end of the court.
    link = [plan(*p) for p in ((-2.3, 4.5), (2.84, 4.45), (2.8, 6.2), (-2.3, 6.2))]
    m.prism(link, 0, 2.3, OLD, cap=FLAT)
    yard = [plan(*p) for p in ((-2.05, -6.9), (2.84, -6.9), (2.84, 4.45), (-2.3, 4.5))]
    m.prism(yard, -.9, -.3, GRANITE, cap=pavers("a2604f"))
    deck = [plan(*p) for p in ((-2.05, .4), (.6, .4), (.6, 4.3), (-2.2, 4.3))]
    m.prism(deck, -.32, .02, "a98260", cap=pavers("b28e6c"))
    m.tree(*plan(1.3, -.6), -.3, 13.5, "")
    if m.detail:
        for x, y in ((2.2, 2.9), (2.3, 1.7), (2.2, -3.4), (1.2, -4.6), (2.2, -5.2)):
            m.ellipsoid(*plan(x, y), .25, .55, .5, .65, "567a48", 7, 4)
        c = plan(-.6, 2.3)
        m.column(*c, .02, .5, .72, "e9e6dc", 10)
    # Plain survey mass of the No. 49 ell, which shares the replaced record.
    other = [plan(*p) for p in ((7.1, -6.5), (6.82, 6.15), (2.86, 6.15), (3.1, -6.6))]
    m.prism(other, 0, 5.0, PARTY, cap=FLAT)


def build(m):
    m.quad((-W, F, 0), (W, F, 0), (W, F, EAVE), (-W, F, EAVE), RED)
    front(m)
    oriel(m)
    roof(m)
    chimneys(m)
    neighbours(m)
    rear(m)
