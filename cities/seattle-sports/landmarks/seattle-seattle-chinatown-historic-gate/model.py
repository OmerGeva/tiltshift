"""Historic Chinatown Gate over South King Street, Seattle.

Local X runs north along the span. Local -Y faces east, into Chinatown.
"""
from math import cos, pi, sin, tau
from art import clay, masonry, metal, rectangle, washed

# Two pier pads, joined by a hairline so the lot stays one outline without
# paving South King Street, which runs through the opening.
PADS = [[-8.1, -2.5], [-5.6, -2.5], [-5.6, -.04], [5.6, -.04], [5.6, -2.5], [8.1, -2.5],
        [8.1, 2.5], [5.6, 2.5], [5.6, .04], [-5.6, .04], [-5.6, 2.5], [-8.1, 2.5]]

PLACE = dict(name="Historic Chinatown Gate", at=[-122.3273519, 47.5983561], angle=90,
             group="attraction", view=[0, 0, 7.2, 20.35, 62, -122], detail=30,
             replace=[[-7.5, -2.1, 7.5, 2.1]])

TILE = clay("c9803f")
RIB = clay("d38c49")
CREST = clay("b96b35")
RED = washed("b5303a")
POST = washed("a92b35")
FASCIA = washed("8f2630")
RAFTER = washed("d9b767")
TEAL = washed("3f9c8b")
DEEP = washed("25645f")
BLUE = washed("2a5679")
GREEN = washed("2f6f62")
GOLD = washed("cfa65a")
CREAM = washed("d9d8cb")
SHADE = metal("2d3d40")
STONE = masonry("aaa9a2")
TROUGH = metal("8f9491")
PANEL = washed("26303f")

COLUMN_X, COLUMN_Y = 6.8, 1.45
POST_X = 4.1

# Each returns a map point for a distance along an eave and out from it.
# The four keep the same handedness, so faces always look outward.
SIDES = dict(east=lambda a, d: (a, -d), west=lambda a, d: (-a, d),
             north=lambda a, d: (d, a), south=lambda a, d: (-d, -a))


def slope(m, side, rows, lift, ribs, ends=(True, True), n=8, under=None):
    """A concave sheet of tile. Rows run from the eave up to the ridge, each
    (start, stop, distance out, height, share of the corner lift)."""
    at = SIDES[side]
    n = n if m.detail else 4

    def point(row, t, up=0.):
        a, b, out, z, share = row
        s = 2*t-1
        bend = s**4 if ends[0 if s < 0 else 1] else 0
        return (*at(a+(b-a)*t, out), z+lift*share*bend+up)

    for low, high in zip(rows, rows[1:]):
        for i in range(n):
            t, u = i/n, (i+1)/n
            m.quad(point(low, t), point(low, u), point(high, u), point(high, t), TILE)
    eave = rows[0]
    for i in range(n):
        t, u = i/n, (i+1)/n
        # Red rafter line below the tile edge, then the pale sloping soffit.
        m.quad(point(eave, t, -.23), point(eave, u, -.23), point(eave, u), point(eave, t), FASCIA)
        if under:
            m.quad(point(under, t), point(under, u), point(eave, u, -.23), point(eave, t, -.23), CREAM)
    if not m.detail:
        return
    length = eave[1]-eave[0]
    count = round(length/ribs)
    for i in range(count):
        a = eave[0]+length*(i+.5)/count
        path = []
        previous = None
        for row in rows:
            if not row[0] <= a <= row[1]:
                # Finish the short course where it meets the corner ridge.
                j = 0 if a < row[0] else 1
                k = (a-previous[j])/(row[j]-previous[j])
                path.append(point([u+(v-u)*k for u, v in zip(previous, row)], j))
                break
            path.append(point(row, (a-row[0])/(row[1]-row[0])))
            previous = row
        for p, q in zip(path, path[1:]):
            # Two faces make one round cover tile.
            k = .075
            x, y = at(k, 0)
            top = [(*c[:2], c[2]+.09) for c in (p, q)]
            m.quad((p[0]-x, p[1]-y, p[2]), (*top[0],), (*top[1],), (q[0]-x, q[1]-y, q[2]), RIB)
            m.quad((*top[0],), (p[0]+x, p[1]+y, p[2]), (q[0]+x, q[1]+y, q[2]), (*top[1],), RIB)
        t = (i+.5)/count
        x, y, z = point(eave, t, -.17)
        dx, dy = at(0, .035)
        angle = 0 if side in ("east", "west") else pi/2
        m.box(x+dx, y+dy, z, .11, .07, .1, RAFTER, angle, bottom=False)


def hip(m, path, figures=3):
    """Raised corner ridge with a few plain blocks for the roof guardians."""
    m.rail(path, .12, CREST, 6 if m.detail else 4)
    (x, y, z), (u, v, w) = path[-1], path[-2]
    if m.detail:
        for i in range(figures):
            t = .07+.2*i
            px, py, pz = x+(u-x)*t, y+(v-y)*t, z+(w-z)*t
            m.column(px, py, pz+.05, .1, .2, CREST, 6, .07)
            m.ellipsoid(px, py, pz+.32, .1, .08, .1, CREST, 6, 4)


def finial(m, x, y, z, height, face):
    """Curled ridge end. A plain scroll, without copying the dragon carving."""
    k = height
    m.box(x, y, z, .62*k, .3, .55*k, CREST, bottom=False)
    m.box(x+face*.1*k, y, z+.55*k, .34*k, .25, .24*k, CREST, bottom=False)
    n = 10 if m.detail else 6
    m.beam((x-face*.13*k, y-.14, z+.77*k), (x-face*.13*k, y+.14, z+.77*k), .23*k, CREST, n)
    for v, f in ((-.14, 1), (.14, -1)):
        ring = [(x-face*.13*k+.23*k*cos(tau*i/n), z+.77*k+.23*k*sin(tau*i/n)) for i in range(n)][::f]
        for (a, b), (c, d) in zip(ring[1:-1], ring[2:]):
            m.tri((ring[0][0], y+v, ring[0][1]), (a, y+v, b), (c, y+v, d), CREST)


def upper_roof(m):
    gable, brow = 4.35, 1.9
    long = [(-6.16, 6.16, 2.97, 10.62, 1), (-5.2, 5.2, 2.4, 10.76, .3), (-gable, gable, brow, 10.93, 0),
            (-gable, gable, 1.4, 11.28, 0), (-gable, gable, .8, 11.95, 0), (-gable, gable, .14, 12.86, 0)]
    short = [(-2.97, 2.97, 6.16, 10.62, 1), (-2.4, 2.4, 5.2, 10.76, .3), (-brow, brow, gable, 10.93, 0)]
    for side in ("east", "west"):
        slope(m, side, long, .27, .31, under=(-4.5, 4.5, 1.5, 10.28, 0), n=12)
    for side in ("north", "south"):
        slope(m, side, short, .27, .31, under=(-1.5, 1.5, 4.5, 10.28, 0), n=6)
    # Gable triangles follow the same concave line as the tile.
    outline = [(r[2], r[3]) for r in long[2:]]
    for s in (-1, 1):
        for (a, b), (c, d) in zip(outline, outline[1:]):
            q = [(s*gable, -a*s, b), (s*gable, a*s, b), (s*gable, c*s, d), (s*gable, -c*s, d)]
            m.quad(*q, CREST)
        for t in (-1, 1):
            m.rail([(s*gable, t*a, b+.05) for a, b in outline], .12, CREST, 6 if m.detail else 4)
            hip(m, [(s*gable, t*brow, 10.98), (s*5.2, t*2.4, 10.89), (s*6.2, t*3.01, 10.95)])
        finial(m, s*3.75, 0, 12.95, .86, s)
    m.box(0, 0, 12.7, 2*gable, .3, .4, CREST, bottom=False)
    if m.detail:
        m.box(0, 0, 13.1, 2*gable, .38, .07, RIB)
        for i in range(17):
            m.box(-4+i*.5, 0, 12.84, .06, .36, .2, RIB, top=False, bottom=False)
    # The dark pearl in its open ring marks the middle and the highest point.
    m.column(0, 0, 13.1, .2, .16, CREST, 8)
    m.ellipsoid(0, 0, 13.53, .22, .2, .22, FASCIA, 8, 6)
    n = 16 if m.detail else 8
    points = [(.34*sin(tau*i/n), 0, 13.54+.34*cos(tau*i/n)) for i in range(n)]
    m.rail(points, .045, BLUE, 4, True)
    if m.detail:
        for i in range(-5, 6):
            a = i*tau/14
            m.beam((.34*sin(a), 0, 13.52+.34*cos(a)), (.45*sin(a+.1), 0, 13.52+.42*cos(a+.1)), .025, BLUE, 3)


def lower_roof(m, s):
    """One of the two shoulder roofs. Its ridges ring a shallow flat well."""
    inner, crest, back, end = 4.35, 1.2, 6.85, 9.02
    span = [(inner, end, 2.97, 8.6, 1), (inner, 7.75, 1.95, 8.93, .25), (inner, back, crest, 9.78, 0)]
    for side in ("east", "west"):
        # Local distance runs north on the east face and south on the west.
        flip = (side == "east") != (s > 0)
        rows = [(-b, -a, o, z, k) if flip else (a, b, o, z, k) for a, b, o, z, k in span]
        under = (inner, 6.95, 1.5, 8.22, 0)
        under = (-under[1], -under[0], *under[2:]) if flip else under
        slope(m, side, rows, .32, .31, ends=(flip, not flip), under=under)
    cross = [(-2.97, 2.97, end, 8.6, 1), (-1.95, 1.95, 7.75, 8.93, .25), (-crest, crest, back, 9.78, 0)]
    slope(m, "north" if s > 0 else "south", cross, .32, .31, under=(-1.5, 1.5, 6.95, 8.22, 0), n=6)
    middle = s*(inner+back)/2
    m.box(middle, 0, 9.42, back-inner, 2*crest, .06, TROUGH, bottom=False)
    for t in (-1, 1):
        m.box(middle, t*crest, 9.42, back-inner+.2, .22, .5, CREST, bottom=False)
        hip(m, [(s*back, t*crest, 9.86), (s*7.75, t*1.95, 9.05), (s*9.06, t*3.01, 8.98)])
        finial(m, s*6.2, t*crest, 9.85, .72, s)
        # Close the cut end of the tile beside the tall post.
        a, b, c = (s*inner, t*2.97, 8.34), (s*inner, t*crest, 8.12), (s*inner, t*crest, 9.78)
        d, e = (s*inner, t*1.95, 8.93), (s*inner, t*2.97, 8.6)
        for tri in ((a, b, c), (a, c, d), (a, d, e)):
            m.tri(*(tri if s*t < 0 else tri[::-1]), GREEN)
    m.box(s*back, 0, 9.42, .22, 2*crest, .5, CREST, bottom=False)


def bracket(m, x, y, z, height, out, reach=1.):
    """Stepped timber-style bracket. Each tier reaches farther than the last."""
    dx, dy = out
    along = dx != 0
    tiers = 4 if m.detail else 2
    for i in range(tiers):
        t = (i+1)/tiers
        rise = height/tiers
        far = .22+(reach-.22)*t
        w, d = .17, far
        cx, cy = x+dx*far/2, y+dy*far/2
        m.box(cx, cy, z+i*rise, d if along else w, w if along else d, rise*.9, DEEP if i % 2 else TEAL)
        if m.detail:
            wide = .44+.27*i
            m.box(x+dx*.1, y+dy*.1, z+i*rise+.05, .15 if along else wide, wide if along else .15, rise*.55, TEAL)
            for q in (-1, 1):
                u = q*(wide/2-.08)
                m.box(x+dx*.1+(0 if along else u), y+dy*.1+(u if along else 0), z+(i+.6)*rise,
                      .19, .19, rise*.4, DEEP, bottom=False)
    if m.detail:
        m.box(x+dx*reach, y+dy*reach, z+height-.3, .22, .22, .34, BLUE)


def beam_face(m, x0, x1, z, h, y, t, bays):
    """Painted beam. Plain cartouches stand in for the decorative artwork."""
    middle, width = (x0+x1)/2, x1-x0
    m.box(middle, t*y, z, width, .42, h, GREEN)
    a, b = ((x0, t*(y+.21)), (x1, t*(y+.21))) if t < 0 else ((x1, t*(y+.21)), (x0, t*(y+.21)))
    face = m.wall(a, b)
    for k in (0, h-.12):
        face.panel(width/2, z+k, width, .12, BLUE, .02)
    s = 0
    for share, tint in bays:
        w = width*share
        face.panel(s+w/2, z+.24, w-.2, h-.48, tint, .02)
        if m.detail:
            face.panel(s+w/2, z+.31, w-.36, h-.62, GREEN if tint != GREEN else DEEP, .035)
            count = max(1, round(w/.62))
            for i in range(count):
                u = s+.2+(w-.4)*(i+.5)/count
                r = .15
                c = z+h/2
                m.quad(face.pt(u-r*1.35, c, .05), face.pt(u, c-r, .05), face.pt(u+r*1.35, c, .05),
                       face.pt(u, c+r, .05), CREAM if i % 2 else GOLD)
        s += w


def lattice(m, y, t):
    """Open red screens between the two beams. The sky shows through."""
    low, high = 6.65, 7.75
    for x in (-2.4, -.82, .82, 2.4):
        m.box(x, t*y, low, .3, .3, high-low, RED, top=False, bottom=False)
    if not m.detail:
        return
    for a, b in ((-3.84, -2.55), (-2.25, -.97), (.97, 2.25), (2.55, 3.84)):
        w = b-a
        for k in (.17, .39, .61, .83):
            m.box(a+w*k, t*y, low, .055, .07, high-low, RED, top=False, bottom=False)
        for z in (.12, .38, .64, .9):
            m.box((a+b)/2, t*y, low+z*(high-low)-.03, w, .07, .055, RED)


def plaque(m, t):
    """A blank panel in its blue frame. No lettering."""
    y = t*1.93
    m.box(0, y, 6.35, 1.42, .16, 2.55, BLUE)
    face = m.wall((-.71, y-.08), (.71, y-.08)) if t < 0 else m.wall((.71, y+.08), (-.71, y+.08))
    face.panel(.71, 6.53, 1.1, 2.19, GOLD, .02)
    face.panel(.71, 6.62, .92, 2.01, PANEL, .035)


def frame(m):
    n = 20 if m.detail else 10
    for x in (-COLUMN_X, COLUMN_X):
        for y in (-COLUMN_Y, COLUMN_Y):
            m.column(x, y, 0, .52, .5, STONE, n, .48)
            m.column(x, y, .5, .36, 6.15, RED, n, cap=False)
            if m.detail:
                m.column(x, y, .5, .42, .12, GOLD, n)
                m.column(x, y, 5.3, .4, .12, GOLD, n)
            s = 1 if x > 0 else -1
            # Scrolled beam ends outside, carved corbels in the opening.
            m.box(x+s*.62, y, 5.92, .55, .16, .5, TEAL)
            m.box(x-s*.75, y, 5.26, .85, .26, .3, CREST)
            if m.detail:
                m.box(x+s*.98, y, 6.06, .22, .16, .3, TEAL)
                m.box(x-s*1.35, y, 5.4, .4, .24, .16, CREST)
    for x in (-COLUMN_X, COLUMN_X):
        m.box(x, 0, 5.7, .36, 2*COLUMN_Y-.4, .85, GREEN)
    m.box(0, 0, 5.5, 2*COLUMN_X-.7, 2*COLUMN_Y-.4, .16, DEEP)
    if m.detail:
        # Coffers on the underside, seen from the street.
        for i in range(-4, 5):
            m.box(i*1.4, 0, 5.43, .13, 2*COLUMN_Y-.42, .08, BLUE, top=False)
        for x in (-2.8, 0, 2.8):
            m.box(x, 0, 5.46, 1.1, 1.3, .05, GOLD, top=False)
    m.box(0, 0, 8.9, 2*POST_X-.4, 2*COLUMN_Y-.3, 1.36, SHADE, top=False)
    for s in (-1, 1):
        m.box(s*5.45, 0, 6.66, 2.3, 2.3, 1.6, SHADE, top=False)
    for t in (-1, 1):
        ends = [(.075, GOLD), (.12, CREST), (.61, BLUE), (.12, CREST), (.075, GOLD)]
        beam_face(m, -COLUMN_X+.3, COLUMN_X-.3, 5.55, 1.1, COLUMN_Y, t, ends)
        beam_face(m, -POST_X+.25, POST_X-.25, 7.75, 1.1, COLUMN_Y, t,
                  [(.07, GOLD), (.18, CREST), (.5, BLUE), (.18, CREST), (.07, GOLD)])
        lattice(m, COLUMN_Y, t)
        plaque(m, t)
        for x in (-POST_X, POST_X):
            m.box(x, t*COLUMN_Y, 6.6, .52, .52, 2.4, POST)
        for i in range(6):
            bracket(m, -POST_X+i*2*POST_X/5, t*COLUMN_Y, 8.95, 1.35, (0, t), .95)
        for x in (-COLUMN_X, -5.3, 5.3, COLUMN_X):
            bracket(m, x, t*COLUMN_Y, 6.65, 1.6, (0, t), .95)
    for s in (-1, 1):
        for y in (-COLUMN_Y, 0, COLUMN_Y):
            bracket(m, s*POST_X, y, 8.95, 1.35, (s, 0), 1.35)
            bracket(m, s*COLUMN_X, y, 6.65, 1.6, (s, 0), 1.35)


def build(m):
    frame(m)
    upper_roof(m)
    for s in (-1, 1):
        lower_roof(m, s)
    # Soft uplight at the piers and across each painted face.
    for t in (-1, 1):
        for x in (-COLUMN_X, COLUMN_X):
            m.light(x, t*2.3, 1.2, 3.2, "ffc487")
        for x in (-3.2, 3.2):
            m.light(x, t*3, 7.6, 4.6, "ffcf96")
