"""10-22 Holyoke Street. Seven attached bowfront houses under one slate mansard.

The frame follows the row: +x runs southeast from number 22 to number 10 and
+y faces the street. Bay, dormer and roof positions come from the Boston 3D
survey. Cornice, entry hood and chimney heights are checked against USGS lidar.
"""
from math import asin, cos, radians, sin
from art import ashlar, brick, clay, glass, metal, shingle, warm
from details import shrub

PLACE = dict(name="10–22 Holyoke Street", at=[-71.0779382, 42.3445757], angle=-42.75,
             group="building", view=[1, 2, 7, 19.35, 56, 190], detail=52,
             replace=[[0, 0, 42, 9]])

WEST, EAST, PITCH = -22.6, 22.54, 6.4486
FRONT, REAR = 6.3, -6.11
PARLOR, SECOND, LEDGE, EAVE, ROOF = 3.35, 7.55, 12.45, 15.3, 15.64
BOW = (1.7, 1.15)        # half width and depth of the street bows
BACK = (1.82, .95)
FACETS = (1, 42, 12, -12, -42, -1)

# number, entry x, street bow x, rear bow x, brick, door, roof
HOUSES = [
    (22, -21.02, -18.05, -18.10, "ad7768", "33443f", "59636c"),
    (20, -15.08, -11.70, -12.05, "a56e61", "5c2f2c", "566069"),
    (18, -8.60, -5.30, -5.67, "ab7466", "2c3540", "5a646d"),
    (16, -2.32, .90, .55, "a36d61", "4a2e27", "747d82"),
    (14, 4.43, 7.70, 7.40, "ad7565", "146a68", "687279"),
    (12, 10.72, 13.97, 13.60, "a56f64", "2f3b34", "59646d"),
    (10, 17.35, 20.20, 19.85, "aa7365", "3b2b2a", "727b80"),
]
TRIM = "8d836f"
STONE = ashlar("9c8b77")
STEP = "a39480"
SLATE = shingle("5b6976")
IRON = "2b3033"
SASH = "343a3c"
PANE = glass("536a78")
ROOM = warm("76655c")
COPPER = "8aa196"
CEDAR = "b08a6b"
WHITE = "dfe2df"


def path(x0, x1, bow, y, shape, off=0.):
    """One house front, outward on the right. Works for street and garden."""
    half, depth = shape
    r = (half*half+depth*depth)/(2*depth)
    side = 1 if y > 0 else -1
    middle = abs(y)+depth-r
    end = asin(half/r) if not off else None
    if end is None:
        c = (abs(y)+off-middle)/(r+off)
        end = asin((1-c*c)**.5)
    turns = [end, *(radians(a) for a in FACETS[1:-1]), -end]
    arc = [(bow+side*(r+off)*sin(a), side*(middle+(r+off)*cos(a))) for a in turns]
    ends = ((x1, y+side*off), (x0, y+side*off))
    return [ends[0], *arc, ends[1]] if side > 0 else [ends[1], *arc, ends[0]]


def band(m, line, low, high, paint):
    for a, b in zip(line, line[1:]):
        m.quad((*a, low), (*b, low), (*b, high), (*a, high), paint)


def course(m, inner, outer, low, high, paint):
    """A projecting molding with a soffit and a top."""
    band(m, outer, low, high, paint)
    for a, b, c, d in zip(inner, inner[1:], outer[1:], outer):
        m.quad((*a, low), (*b, low), (*c, low), (*d, low), paint)
        m.quad((*d, high), (*c, high), (*b, high), (*a, high), paint)


def lamp_on(number, floor, bay):
    return (((number*73856093) ^ ((floor+36)*19349663) ^ ((bay+1)*83492791)) >> 7) % 100 < 27


def opening(w, s, z, width, height, on, head=True):
    """Two-over-two sash with a painted stone head and sill."""
    if w.model.detail:
        w.panel(s, z, width, height, SASH, .035)
        w.panel(s, z+.07, width-.14, height-.14, ROOM if on else PANE, .06)
        w.panel(s, z+height*.5-.035, width-.1, .07, SASH, .08)
        if head:
            w.box(s, z+height, width+.3, .16, .3, TRIM, .02)
            w.box(s, z-.13, width+.24, .22, .13, TRIM, .02)
    else:
        w.panel(s, z, width, height, ROOM if on else PANE, .05)
        if head:
            w.panel(s, z+height, width+.26, .28, TRIM, .05)


def stoop(m, x, i, door):
    """Steep brownstone steps to the raised parlor floor."""
    wide, top, foot = 1.5, FRONT+1.05, 10.45
    n = 14 if m.detail else 3
    m.box(x, FRONT+.525, 0, wide, 1.05, PARLOR, STEP, bottom=False)
    run, rise = (foot-top)/n, PARLOR/(n+1)
    for j in range(n):
        m.box(x, top+(j+.5)*run, 0, wide, run, PARLOR-(j+1)*rise, STEP, bottom=False)
    for side in (-1, 1):
        q = x+side*(wide/2+.1)
        a, b = q-.11, q+.11
        low = [(FRONT, 0), (foot, 0), (foot, .42), (top, PARLOR+.24), (FRONT, PARLOR+.24)]
        for face, order in ((b, low), (a, low[::-1])):
            p = [(face, y, z) for y, z in order]
            for k in range(1, 4):
                m.tri(p[0], p[k], p[k+1], STONE)
        for (y, z), (v, h) in zip(low[1:], low[2:]):
            m.quad((a, y, z), (b, y, z), (b, v, h), (a, v, h), STEP)
        m.box(q, foot+.12, 0, .34, .34, 1.02, STONE, bottom=False)
        if m.detail:
            m.column(q, foot+.12, 1.02, .2, .24, STONE, 6, .04)
            m.rail([(q, foot, 1.3), (q, top, PARLOR+1.12), (q, FRONT+.1, PARLOR+1.12)], .03, IRON, 4)
            for j in range(9):
                f = j/8
                y = foot+(top-foot)*f
                z = .42+(PARLOR-.18)*f
                m.beam((q, y, z), (q, y, z+.88), .016, IRON, 3)
    # Double doors, pilasters, and a deep bracketed hood.
    w = m.wall((x+1, FRONT), (x-1, FRONT))
    w.panel(1, PARLOR, 1.72, 3.0, TRIM, .04)
    w.panel(1, PARLOR+.05, 1.3, 2.1, door, .07)
    w.panel(1, PARLOR+2.24, 1.3, .5, ROOM if i % 3 else PANE, .07)
    w.box(1, 6.62, 2.0, .92, .34, TRIM, .46)
    w.box(1, 6.96, 2.12, 1.02, .12, "675d51", .51)
    if m.detail:
        w.panel(1, PARLOR+.05, .035, 2.1, IRON, .09)
        for s in (-.33, .33):
            for z, h in ((.24, .64), (1.05, .92)):
                w.panel(1+s, PARLOR+z, .4, h, TRIM if i == 3 else "77695c", .085)
                w.panel(1+s, PARLOR+z+.05, .32, h-.1, door, .1)
        for s in (-.86, .86):
            w.box(1+s, PARLOR, .22, .2, 2.62, TRIM, .1)
            w.box(1+s, 5.95, .2, .62, .67, TRIM, .3)
    m.light(x, FRONT+.65, 6.2, 2.6, "ffc98a")


def facade(m, i, house):
    number, entry, bow, _, wall, door, _ = house
    x0, x1 = WEST+i*PITCH, WEST+(i+1)*PITCH
    line = path(x0, x1, bow, FRONT, BOW)
    band(m, line, 0, LEDGE, brick(wall))
    walls = [m.wall(a, b) for a, b in zip(line, line[1:])]
    # Two tall sashes on each bow, plus one over the hood.
    for floor, z, h in ((0, .85, 1.78), (1, 4.0, 2.45), (2, 8.15, 2.15)):
        for bay, k in enumerate((2, 4)):
            w = walls[k]
            opening(w, w.length/2, z, .8, h, lamp_on(number, floor, bay))
    w = walls[-1]
    opening(w, w.a[0]-entry, 8.15, .92, 2.15, lamp_on(number, 2, 2))
    if m.detail:
        course(m, line, path(x0, x1, bow, FRONT, BOW, .07), 3.02, 3.2, TRIM)
    # Painted cornice, stepping out over two rows of small blocks.
    lower = path(x0, x1, bow, FRONT, BOW, .09)
    crown = path(x0, x1, bow, FRONT, BOW, .3)
    course(m, line, lower, 11.2, 12.02, TRIM)
    course(m, line, crown, 12.02, LEDGE, "7e7462")
    if m.detail:
        for a, b in zip(lower, lower[1:]):
            w = m.wall(a, b)
            n = max(1, round(w.length/.24))
            w.row(n, 11.76, .18, .12, "c0b59d", out=.05)
            w.row(n, 11.4, .12, .12, "655c4e", out=.02)
            w.panel(w.length/2, 11.63, w.length, .05, "bcb199", .03)
    m.cap([*crown, (x0, 6.0), (x1, 6.0)], LEDGE+.01, "646b6c")
    # Slate slope with a three-sided bay dormer and a single one over the entry.
    m.quad((x1, 6.2, LEDGE), (x0, 6.2, LEDGE), (x0, 5.85, EAVE), (x1, 5.85, EAVE), SLATE)
    bay = [(bow+1.36, 5.8), (bow+1.36, 6.1), (bow+.8, 7.02), (bow-.8, 7.02), (bow-1.36, 6.1), (bow-1.36, 5.8)]
    small = [(entry+.76, 5.8), (entry+.76, 6.64), (entry-.76, 6.64), (entry-.76, 5.8)]
    for ring, out in ((bay, .13), (small, .12)):
        band(m, ring, LEDGE, 15.12, TRIM)
        x = (ring[0][0]+ring[-1][0])/2
        lid = [(x+(p-x)*(1+out), q+(out if q > 6.05 else 0)) for p, q in ring]
        band(m, lid, 15.05, EAVE+.05, "7e7462")
        m.cap(lid, EAVE+.05, "676f74")
        m.cap(lid[::-1], 15.05, TRIM)
        for k, w in enumerate([m.wall(a, b) for a, b in zip(ring[1:], ring[2:])]):
            if ring is small and k:
                break
            if ring is bay and k > 2:
                break
            width = .98 if ring is small or k == 1 else .56
            opening(w, w.length/2, LEDGE+.55, width, 1.78,
                    lamp_on(number, 3, k if ring is bay else 3), False)
    if m.detail:
        m.beam((x0+.05, FRONT+.12, 0), (x0+.05, FRONT+.12, 12), .05, "665f55", 5)


def garden_side(m, i, house):
    number, _, _, bow, wall, _, _ = house
    x0, x1 = WEST+i*PITCH, WEST+(i+1)*PITCH
    line = path(x0, x1, bow, REAR, BACK)
    band(m, line, 0, EAVE+.1, brick(wall))
    walls = [m.wall(a, b) for a, b in zip(line, line[1:])]
    for floor, z, h in ((0, .8, 1.75), (1, 4.05, 2.1), (2, 8.15, 1.95), (3, 12.35, 1.75)):
        for bay, k in enumerate((2, 4)):
            w = walls[k]
            opening(w, w.length/2, z, .82, h, lamp_on(number, floor+4, bay))
        w = walls[0]
        opening(w, w.length/2, z, .92, h, lamp_on(number, floor+4, 2))
    trim = path(x0, x1, bow, REAR, BACK, .1)
    if m.detail:
        course(m, line, trim, EAVE-.18, EAVE+.1, TRIM)
    else:
        band(m, trim, EAVE-.18, EAVE+.1, TRIM)


def chimney(m, x, y, top, long=1.1):
    m.box(x, y, 15.2, .62, long, top-15.2, brick("a06c5e"), bottom=False)
    if m.detail:
        m.box(x, y, top-.22, .76, long+.14, .14, "9a7868")
        for j in (-1, 1):
            m.column(x, y+j*long*.24, top, .13, .3, clay("b1785a"), 8, .11)


def skylight(m, x, y, w, d, z=ROOF, on=False):
    m.box(x, y, z-.2, w, d, .42, WHITE, bottom=False)
    m.box(x, y, z+.22, w-.2, d-.2, .04, ROOM if on else glass("7896a2"), bottom=False)


def deck(m, ring, z=ROOF+.12, open_edges=()):
    m.prism(ring, z-.35, z+.05, CEDAR)
    loop = list(zip(ring, ring[1:]+ring[:1]))
    for j, (a, b) in enumerate(loop):
        if j in open_edges:
            continue
        w = m.wall(a, b)
        m.beam((*a, z+1.05), (*b, z+1.05), .035, IRON, 4)
        if m.detail:
            m.beam((*a, z+.16), (*b, z+.16), .02, IRON, 3)
            for k in range(max(2, round(w.length/.3))):
                p = w.xy(w.length*k/max(2, round(w.length/.3)))
                m.beam((*p, z), (*p, z+1.05), .014, IRON, 3)


def seat(m, x, y, w, d, tint="d5cfc3"):
    m.box(x, y, ROOF+.17, w, d, .42, tint, bottom=False)


def roof(m):
    for i, house in enumerate(HOUSES):
        x0, x1 = WEST+i*PITCH, WEST+(i+1)*PITCH
        paint = house[-1]
        m.quad((x1, 5.85, EAVE), (x0, 5.85, EAVE), (x0, 0, ROOF), (x1, 0, ROOF), paint)
        m.quad((x1, 0, ROOF), (x0, 0, ROOF), (x0, REAR, EAVE+.1), (x1, REAR, EAVE+.1), paint)
        rear = path(x0, x1, house[3], REAR, BACK)[1:-1]
        m.cap(rear, EAVE+.1, paint)
        if i:
            for a, b, za, zb in ((5.8, 0, EAVE, ROOF), (0, REAR, ROOF, EAVE+.1)):
                m.beam((x0, a, za+.03), (x0, b, zb+.03), .1, "8b9294", 4)
    for x, y, top in ((-16.15, 3.1, 17.2), (-9.72, 2.2, 17.05), (-3.35, 3.15, 17.0), (-3.75, -3.3, 17.3),
                      (3.1, 2.9, 17.0), (3.15, -3.5, 17.0), (9.35, 3.1, 16.8), (9.6, -4.5, 16.8),
                      (15.95, 2.7, 17.4), (16.1, -5.0, 17.4), (22.2, 3.3, 16.85), (22.2, -3.6, 16.9)):
        chimney(m, x, y, top)
    # 22, 20 and 18: small skylights, a long hatch and a rear terrace.
    skylight(m, -21.2, -.8, 1.1, 1.1)
    skylight(m, -15.2, .7, 1.15, 3.2, ROOF+.25)
    skylight(m, -11.05, 1.7, 1.3, .95, ROOF, True)
    deck(m, [(-15.6, -5.8), (-10.5, -5.8), (-10.5, -1.25), (-15.6, -1.25)])
    skylight(m, -8.4, -.8, 1.05, 1.4)
    skylight(m, -6.0, -4.15, 1.05, 1.5)
    # 16: roof access and a grey rear platform.
    skylight(m, -2.3, .1, .85, 2.6, ROOF, True)
    m.box(-1.95, -3.8, ROOF-.3, 1.2, 2.0, 1.75, "9aa19f", bottom=False)
    m.box(.95, -3.7, ROOF-.3, 3.6, 3.7, .55, "a9afab", bottom=False)
    m.box(.75, .2, ROOF-.1, 1.5, 1.4, .85, metal("aab2b3"), bottom=False)
    # 14: the terrace approved in 2021, set back from the street.
    deck(m, [(4.45, -4.1), (8.95, -4.1), (8.95, 2.1), (4.45, 2.1)])
    m.box(3.95, -.8, ROOF-.2, .85, 2.3, .95, "8b9293", bottom=False)
    # 12: a low penthouse with copper-green sloping sides.
    x0, x1, y0, y1, top = 11.15, 14.35, -2.0, .5, 17.5
    low, z = [(9.95, -4.4), (14.9, -2.3), (14.9, 1.75), (9.95, 1.75)], ROOF-.05
    high = [(x0, -2.9), (x1, y0), (x1, y1), (x0, y1)]
    m.sides(low, z, high, top, COPPER)
    m.cap(high, top, "8d989b")
    deck(m, [(12.1, -5.7), (15.5, -5.7), (15.5, -2.5), (12.4, -3.7)], open_edges=(2,))
    # 10: narrow stair house beside an angled terrace.
    m.box(17.0, -.6, ROOF-.3, 1.05, 4.4, 1.7, WHITE, top="c5cbca", bottom=False)
    deck(m, [(17.6, -5.1), (18.8, -5.1), (20.0, -3.1), (20.0, 1.0), (19.0, 2.1), (17.6, 2.1)], open_edges=(5,))
    if m.detail:
        for x, y, w, d in ((-13.9, -4.4, 1.6, .7), (-11.9, -3.2, .7, 1.5), (6.7, -3.4, 2.4, .7),
                           (8.3, .3, .7, 1.8), (18.9, .9, 1.0, .7), (19.5, -1.5, .6, 1.8)):
            seat(m, x, y, w, d)
        for x, y in ((6.6, -.8), (18.7, -1.4)):
            m.box(x, y, ROOF+.55, 1.1, 1.1, .07, "eeeae0")
            m.box(x, y, ROOF+.17, .16, .16, .4, IRON, bottom=False)
        m.column(-14.6, -5.0, ROOF+.17, .04, 2.1, IRON, 6)
        m.column(-14.6, -5.0, ROOF+1.95, 1.05, .42, "ece9df", 8, .05)
        for x, y in ((-20.2, -2.2), (-6.5, .4), (-6.8, 1.9), (-4.7, -4.4), (5.9, 3.6), (12.2, 3.2)):
            m.column(x, y, 15.35, .11, .72, metal("959da0"), 7)
        for x in (.4, 1.1):
            m.column(x, .2, ROOF+.75, .3, .04, "545d61", 10)


def yards(m):
    """Small planted forecourts behind iron fences."""
    for i, house in enumerate(HOUSES):
        x0, x1 = WEST+i*PITCH, WEST+(i+1)*PITCH
        entry = house[1]
        left = entry+.98
        m.box((left+x1)/2, 8.4, 0, x1-left-.16, 4.05, .4, "59694a", bottom=False)
        if m.detail:
            for z in (.3, .98):
                m.beam((left, 10.45, z), (x1-.05, 10.45, z), .022, IRON, 4)
            for j in range(18):
                x = left+(x1-.05-left)*j/17
                m.beam((x, 10.45, .2), (x, 10.45, 1.1), .014, IRON, 3)
            for j in range(3):
                shrub(m, left+.75+j*1.45, 9.55-(j % 2)*.35, .38, .46+.07*((i+j) % 3),
                      ("536f45", "647f4d", "486544")[(i+j) % 3], 7)


def build(m):
    for i, house in enumerate(HOUSES):
        facade(m, i, house)
        garden_side(m, i, house)
        stoop(m, house[1], house[0]//2 % 7, house[5])
    # Exposed party walls follow the mansard profile.
    for x, side in ((EAST, 1), (WEST, -1)):
        ring = [(REAR, 0), (FRONT, 0), (FRONT, LEDGE), (6.2, LEDGE), (5.85, EAVE+.04), (0, ROOF+.04), (REAR, EAVE+.14)]
        points = [(x, y, z) for y, z in ring[::side]]
        for a, b in zip(points[1:], points[2:]):
            m.tri(points[0], a, b, brick("a87164"))
    roof(m)
    yards(m)
