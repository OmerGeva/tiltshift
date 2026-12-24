"""New Guild Co-op · Austin, Texas."""
from math import cos, pi, sin
from art import glass, lit, metal, shingle, warm
from details import shrub

# Local axes follow the house. The street front faces -Y (West 23rd Street).
PLACE = dict(name="New Guild Co-op", at=[-97.7435034, 30.2868708], angle=-4.35,
             group="building", view=[-1.5, -5, 4.2, 20.1, 52, 47], detail=60,
             replace=[[0, 0, 3, 3]], anchor=[-1, -8, 13.2])

STUCCO = "ece7dc"
SHADE = "d8d1c4"
TEAL = "2f7f73"
ROOF = shingle("9c9691")
FLAT = "b9b5ae"
SOFFIT = "cfc9ba"
WOOD = "ad8660"
IRON = metal("343a3b")
DARK = glass("56666c")
ROOM = warm("8e8064")
BASE = -.7


def gable(m, x0, x1, y0, y1, ridge, slope, walls, *, along="x", at=None, ends=(True, True)):
    """A pitched roof with a real overhang above stucco walls.

    The rectangle is the eave line and `walls` the wall line. `at` moves the
    ridge off centre. `ends` selects the exposed gables, low side first.
    """
    turn = along == "y"
    a0, a1, b0, b1 = (y0, y1, x0, x1) if turn else (x0, x1, y0, y1)
    wx0, wx1, wy0, wy1 = walls
    u0, u1, v0, v1 = (wy0, wy1, wx0, wx1) if turn else (wx0, wx1, wy0, wy1)
    mid = (b0+b1)/2 if at is None else at
    pitch = slope if isinstance(slope, tuple) else (slope, slope)

    def pt(u, v, z):
        return (v, u, z) if turn else (u, v, z)

    def face(a, b, c, d, tint):
        m.quad(*((d, c, b, a) if turn else (a, b, c, d)), tint)

    def top(v):
        return ridge-(mid-v)*pitch[0] if v < mid else ridge-(v-mid)*pitch[1]

    t = .2
    face(pt(a0, b0, top(b0)), pt(a1, b0, top(b0)), pt(a1, mid, ridge), pt(a0, mid, ridge), ROOF)
    face(pt(a0, mid, ridge), pt(a1, mid, ridge), pt(a1, b1, top(b1)), pt(a0, b1, top(b1)), ROOF)
    # Eave boards, then the underside and rake at each exposed gable.
    face(pt(a0, b0, top(b0)-t), pt(a1, b0, top(b0)-t), pt(a1, b0, top(b0)), pt(a0, b0, top(b0)), TEAL)
    face(pt(a1, b1, top(b1)-t), pt(a0, b1, top(b1)-t), pt(a0, b1, top(b1)), pt(a1, b1, top(b1)), TEAL)
    face(pt(a0, mid, ridge-t), pt(a1, mid, ridge-t), pt(a1, b0, top(b0)-t), pt(a0, b0, top(b0)-t), SOFFIT)
    face(pt(a0, b1, top(b1)-t), pt(a1, b1, top(b1)-t), pt(a1, mid, ridge-t), pt(a0, mid, ridge-t), SOFFIT)
    for end, show in zip((0, 1), ends):
        if not show:
            continue
        a, u = (a0, u0) if not end else (a1, u1)
        for p, q in ((b0, mid), (mid, b1)):
            ring = [pt(a, p, top(p)-t-.06), pt(a, p, top(p)), pt(a, q, top(q)), pt(a, q, top(q)-t-.06)]
            face(*(ring if not end else ring[::-1]), TEAL)
        # The triangle of wall under the ridge.
        low = min(top(v0), top(v1))-t
        ring = [pt(u, v0, low), pt(u, v0, top(v0)-t), pt(u, mid, ridge-t), pt(u, v1, top(v1)-t), pt(u, v1, low)]
        for i in range(1, 4):
            tri = (ring[0], ring[i], ring[i+1])
            m.tri(*(tri if (not end) != turn else tri[::-1]), STUCCO)
    return min(top(v0), top(v1))-t


def ring(x0, x1, y0, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def opening(w, s, z, width, height, panes=1, lights=(), shutters=False):
    """Teal casing around tall sashes, one lit room pane at a time."""
    w.panel(s, z, width, height, TEAL, .05)
    step = (width-.16)/panes
    for i in range(panes):
        u = s-width/2+.08+step*(i+.5)
        paint = ROOM if i in lights else DARK
        w.panel(u, z+.12, step-.13, height-.24, paint, .085)
        if w.model.detail:
            w.box(u, z+height*.52, step-.1, .05, .075, TEAL, .1)
    if w.model.detail:
        w.box(s, z-.1, width+.16, .2, .1, TEAL, .1)
        w.box(s, z+height, width+.12, .14, .1, TEAL, .07)
    if shutters:
        for side in (-1, 1):
            u = s+side*(width/2+.27)
            w.panel(u, z-.04, .46, height+.08, TEAL, .09)
            if w.model.detail:
                for k in (.3, .68):
                    w.box(u, z+height*k, .46, .04, .07, "266a60", .11)


def bracket(w, s, z, reach):
    """Timber knee brace under a gable overhang."""
    w.box(s, z-.95, .16, .14, .95, TEAL, .07)
    w.box(s, z-.16, .16, reach, .16, TEAL, reach/2)
    w.model.beam(w.pt(s, z-.8, .1), w.pt(s, z-.12, reach-.1), .07, TEAL, 4)


def flight(m, x0, x1, y, z0, z1, width):
    """One straight wooden stair, with rails where they are readable."""
    n = 9 if m.detail else 3
    for i in range(n):
        x = x0+(x1-x0)*(i+.5)/n
        z = z0+(z1-z0)*(i+.5)/n
        m.box(x, y, z-.12, abs(x1-x0)/n+.04, width, .12, WOOD)
    for v in ((-1, 1) if m.detail else (-1,)):
        yy = y+v*width/2
        m.beam((x0, yy, z0+.95), (x1, yy, z1+.95), .045, WOOD, 4)
        m.beam((x0, yy, z0-.16), (x1, yy, z1-.16), .09, WOOD, 4)


def porch(m):
    """Broad arched loggia cut into the front gable."""
    x0, x1, y, back, top, crown = -5.4, .9, -17.95, -16.47, 3.95, 3.4
    left, right, r = -4.8, .3, .95
    front = m.wall((x0, y), (x1, y))
    a, b = left-x0, right-x0
    front.panel(a/2, BASE, a, top-BASE, STUCCO, 0)
    front.panel((b+front.length)/2, BASE, front.length-b, top-BASE, STUCCO, 0)
    front.panel((a+b)/2, crown, b-a, top-crown, STUCCO, 0)
    n = 7 if m.detail else 4
    for corner, centre, sign in ((a, a+r, -1), (b, b-r, 1)):
        pts = [(centre+sign*r*cos(pi/2*i/n), crown-r+r*sin(pi/2*i/n)) for i in range(n+1)]
        for p, q in zip(pts, pts[1:]):
            tri = [front.pt(corner, crown), front.pt(*p), front.pt(*q)]
            m.tri(*(tri if sign < 0 else tri[::-1]), STUCCO)
            # Reveal of the curved head.
            quad = [front.pt(*p), front.pt(*q), front.pt(*q, -.32), front.pt(*p, -.32)]
            m.quad(*(quad if sign > 0 else quad[::-1]), SHADE)
    # Jambs, ceiling, floor and the thickness of the west pier.
    for x, flip in ((left, False), (right, True)):
        q = [(x, y, BASE), (x, y+.32, BASE), (x, y+.32, crown-r), (x, y, crown-r)]
        m.quad(*(q[::-1] if flip else q), SHADE)
    m.quad((x0, back, 3.6), (x1, back, 3.6), (x1, y+.02, 3.6), (x0, y+.02, 3.6), SHADE)
    m.box((x0+x1)/2, (y+back)/2+.1, BASE, x1-x0-.1, back-y-.2, .62-BASE, "a9685a")
    # Side opening on the west leaves a corner pier and a spandrel.
    side = m.wall((x0, back), (x0, y))
    m.box(x0+.16, y+.31, BASE, .3, .58, top-BASE, STUCCO, top=False)
    side.panel(side.length/2, 3.1, side.length, top-3.1, STUCCO, 0)
    side.box(side.length/2, BASE, side.length, .28, 1.4-BASE, STUCCO, -.15)
    m.box(right+.3, (y+back)/2, BASE, .58, back-y-.04, top-BASE, STUCCO, top=False)
    # Low front parapet, stopping at the entry steps.
    m.box((left-1.17)/2, y+.16, BASE, -1.17-left, .3, 1.4-BASE, STUCCO)
    # Recessed wall with its window and dark timber entry.
    inner = m.wall((x0, back), (x1, back))
    inner.panel(inner.length/2, .4, inner.length, 3.3, SHADE, 0)
    opening(inner, 2.45, 1.15, .95, 2.05)
    inner.panel(5.25, .62, 1.6, 2.35, "4e2e20", .05)
    inner.panel(5.3, .7, .98, 2.15, "7a4428", .08)
    if m.detail:
        inner.panel(5.3, 1.95, .28, .42, ROOM, .1)
        m.column(-2.25, -17.2, 3.18, .12, .28, lit("ffc478"), 6)
        m.wire((-2.25, -17.2, 3.46), (-2.25, -17.2, 3.6), .015, "343a3b")
    m.light(-2.25, -17.2, 3.1, 5.2, "ffb966")
    # Red masonry steps.
    n = 5 if m.detail else 2
    for i in range(n):
        h = .62*(n-i)/(n+.3)
        m.box(-.42, y-.17-i*1.6/n, BASE, 1.42, 1.6/n, h-BASE, "93463c")
    if m.detail:
        for x in (-1.08, .24):
            m.beam((x, y-1.55, 1.0), (x, y+.05, 1.55), .028, IRON, 4)
            for yy, z in ((y-1.55, 1.0), (y+.05, 1.55)):
                m.beam((x, yy, -.1), (x, yy, z), .028, IRON, 4)


def build(m):
    # Main house. Its long ridge is parallel to the street.
    main = (-5.55, 5.95, -16.4, 1.05)
    top = gable(m, -6.3, 6.8, -17.2, 1.7, 11.85, .471, main)
    m.prism(ring(*main), BASE, top, STUCCO, cap=False)
    south, east, north, west = m.walls(ring(*main))

    # Street gable: the upper rooms bridge the arched porch.
    front = (-5.4, .9, -17.95, -10.5)
    top = gable(m, -6.2, 1.7, -18.7, -10.6, 10.05, .47, front, along="y", ends=(True, False))
    m.prism(ring(*front), 3.95, top, STUCCO, cap=False)
    porch(m)
    street = m.wall((-5.4, -17.95), (.9, -17.95))
    mid = street.length/2
    opening(street, mid, 4.95, 2.75, 2.25, 3, (2,), shutters=True)
    opening(street, mid, 7.72, 1.08, 1.32)
    for s in (.35, mid, street.length-.35):
        bracket(street, s, 9.8-.47*abs(s-mid), .7)
    # Lower eaves to the right carry two more tripled windows.
    s = 6.45+2.55
    opening(south, s, 4.75, 2.55, 2.1, 3, (0,), shutters=True)
    opening(south, s, 1.45, 2.55, 2.0, 3, (), shutters=True)

    # Shallow west bay with its own gable.
    bay = (-6.95, -5, -15.05, -8.9)
    top = gable(m, -7.6, -4, -15.7, -8.3, 9.1, .48, bay, ends=(True, False))
    m.prism(ring(*bay), BASE, top, STUCCO, cap=False)
    w = m.walls(ring(*bay))[3]
    for s, lights in ((1.75, (0,)), (4.4, ())):
        opening(w, s, 4.8, 1.5, 2, 2, lights)
        opening(w, s, 1.4, 1.5, 2, 2, () if lights else (1,))
    for s in (.3, w.length-.3):
        bracket(w, s, 7.45, .58)

    # Single-storey west wing.
    wing = (-10.85, -5.5, -2.75, 2.95)
    top = gable(m, -11.4, -5.3, -3.3, 3.5, 5.15, .44, wing)
    m.prism(ring(*wing), BASE, top, STUCCO, cap=False)
    walls = m.walls(ring(*wing))
    opening(walls[0], 2.6, 1.15, 1.7, 1.55, 2)
    opening(walls[3], 2.85, 1.15, 1.9, 1.65, 2, (1,))
    opening(walls[2], 2.9, 1.15, 1.2, 1.55)

    # Remaining side windows of the main house.
    for s, z, lights in ((1.95, 4.75, ()), (6.4, 1.35, ()), (6.4, 4.75, (0,)), (3.7, 5.35, ())):
        if s == 1.95:
            continue
        opening(west, s, z, 1.35 if s > 4 else 1.1, 1.75, 1, lights)
    opening(west, 8.75, 8.55, 1.15, 1.35)
    opening(east, 8.65, 8.5, 1.7, 1.45, 2, (1,))
    for z, lights in ((1.35, ()), (4.75, (0,))):
        opening(east, 2.1, z, 1.3, 1.9, 1, lights)
    for s, z, lights in ((8.7, 4.75, ()), (3.4, 4.75, (0,)), (3.4, 1.2, ()), (8.7, 1.2, (0,))):
        opening(north, s, z, 1.25, 1.75, 1, lights)

    # Flat-roofed two-storey addition along the east side.
    m.prism(ring(5.9, 10.25, -11.75, 1.15), BASE, 7.12, STUCCO, cap=False)
    m.prism(ring(5.96, 10.7, -12.2, 1.6), 7.12, 7.35, TEAL, cap=FLAT, bottom=True)
    walls = m.walls(ring(5.9, 10.25, -11.75, 1.15))
    for z, light in ((1.3, False), (4.65, True)):
        opening(walls[0], 2.2, z, 1.3, 1.75, 1, (0,) if light else ())
        for i in range(4):
            opening(walls[1], 1.6+i*3.22, z, 1.3, 1.75, 1, (0,) if i == (2 if light else 0) else ())
        opening(walls[2], 2, z, 1.1, 1.65)

    # Attic stair dormer and the outside escape stair in the courtyard.
    m.prism(ring(-.2, 1.65, -4.4, .55), 7.4, 10.08, STUCCO, cap=False)
    m.prism(ring(-.4, 1.85, -4.6, .8), 10.08, 10.25, TEAL, cap=FLAT, bottom=True)
    door = m.wall((1.65, .55), (-.2, .55))
    door.panel(.92, 7.75, .95, 2, TEAL, .05)
    m.box(.7, 1.95, 7.55, 2.1, 1.9, .14, WOOD)
    flight(m, 1.75, 4.5, 2.35, 7.6, 4.5, 1.1)
    m.box(4.95, 2.95, 4.36, 1.0, 2.3, .14, WOOD)
    flight(m, 4.45, .9, 3.6, 4.4, .55, 1.1)
    for x, y, h in ((-.25, 2.8, 7.55), (1.65, 2.95, 7.55), (5.35, 4, 4.36), (4.5, 4, 4.36), (5.35, 1.95, 4.36)):
        m.box(x, y, -.2, .14, .14, h+.2, WOOD)
    if m.detail:
        # Guards run between posts at each landing.
        for path, z in (([(-.25, 1.1), (-.25, 2.8), (1.65, 2.95)], 7.69),
                        ([(4.5, 1.9), (5.35, 1.9), (5.35, 4), (4.5, 4)], 4.5)):
            for h in (.5, .98):
                m.rail([(*p, z+h) for p in path], .04, WOOD, 4)
            for x, y in path:
                m.box(x, y, z, .11, .11, 1.0, WOOD)

    # Rear block and its lean-to, joined to the house by a low passage.
    rear = (-7.9, 5.65, 9.3, 16.9)
    top = gable(m, -8.5, 5.9, 8.7, 17.5, 9.15, .67, rear)
    m.prism(ring(*rear), BASE, top, STUCCO, cap=False)
    a, b, c, d = m.walls(ring(*rear))
    for z, on in ((1.05, 1), (3.95, 3)):
        for i in range(5):
            opening(a, 1.4+i*2.6, z, 1.15, 1.6, 1, (0,) if i == on else ())
            opening(c, 1.4+i*2.6, z, 1.15, 1.6, 1, (0,) if i == 4-on else ())
        for s in (2.1, 5.5):
            opening(d, s, z, 1.15, 1.6, 1, (0,) if on == 1 and s < 3 else ())
    opening(d, 3.8, 6.65, .95, 1.05)

    lean = ring(5.65, 10.25, 9.7, 16.5)
    m.prism(lean, BASE, 5.72, STUCCO, cap=False)
    x0, x1, y0, y1, hi, lo = 5.6, 10.7, 9.3, 16.9, 6.55, 5.9
    m.quad((x0, y0, hi), (x1, y0, lo), (x1, y1, lo), (x0, y1, hi), FLAT)
    m.quad((x1, y0, 5.7), (x1, y1, 5.7), (x1, y1, lo), (x1, y0, lo), TEAL)
    m.quad((x0, y0, 5.7), (x1, y0, 5.7), (x1, y0, lo), (x0, y0, hi), TEAL)
    m.quad((x1, y1, 5.7), (x0, y1, 5.7), (x0, y1, hi), (x1, y1, lo), TEAL)
    m.quad((x0, y1, 5.7), (x1, y1, 5.7), (x1, y0, 5.7), (x0, y0, 5.7), SOFFIT)
    walls = m.walls(lean)
    for z in (1.05, 3.85):
        for s in (1.9, 4.9):
            opening(walls[1], s, z, 1.2, 1.5, 1, (0,) if z > 2 and s > 3 else ())
        opening(walls[2], 2.3, z, 1.2, 1.5)
    opening(walls[0], 3.6, 3.85, 1.0, 1.45)

    link = (5.6, 8.5, 1, 9.75)
    top = gable(m, 5.15, 8.95, 1.1, 9.68, 4.1, (.5, .3), link, along="y", at=7.1, ends=(False, False))
    m.prism(ring(*link), BASE, top, STUCCO, cap=False)
    walls = m.walls(ring(*link))
    for s in (2.6, 6.1):
        opening(walls[1], s, 1.05, 1.3, 1.4, 1, (0,) if s > 3 else ())
    opening(walls[3], 2.4, 1.05, 1.2, 1.4)

    # Brick stack near the east wall.
    m.box(5.35, -11.6, 9, .8, .62, 2.75, "b58a62")
    m.box(5.35, -11.6, 11.75, .96, .78, .16, "8f6b4c")

    # Courtyard sun deck, estimated from low survey returns.
    m.box(-2.1, 6.15, -.3, 6.6, 4.1, .75, WOOD)
    if m.detail:
        m.box(-2.1, 7.85, .45, 6, .45, .45, "93704e")
        m.box(-5.1, 6, .45, .45, 3.2, .45, "93704e")
        m.light(-2.1, 6, 2.2, 4.5, "ffb768")

    # Dry planting around the entrance.
    for x, y, r, tint in ((2.6, -17.8, .75, "8d9c86"), (4.1, -18, .9, "8a9a80"), (5.5, -17.7, .8, "7e9176"),
                          (-6.6, -17.8, .95, "4f7346"), (-2.1, -19, .5, "6f9068")):
        shrub(m, x, y, -.15, r, tint, 9 if m.detail else 6)
    if m.detail:
        # Agave rosette and a small prickly pear.
        for x, y, r in ((-3.1, -19.1, .95), (1.6, -18.7, .8)):
            for i in range(11):
                a = i*2*pi/11
                reach = r*(.75 if i % 2 else 1)
                m.beam((x, y, -.05), (x+reach*cos(a), y+reach*sin(a), .35+.55*(i % 2)), .075, "7f9c8c", 4, .012)
        for dx, z in ((-.25, 0), (.2, .05), (-.05, .45)):
            m.ellipsoid(-4.6+dx, -18.8, .2+z, .24, .1, .32, "7d9a55", 7, 4)
