"""25 Jessie Street (One Ecker Square). Metres, +X toward First Street along
Jessie, +Y toward Jessie. Laser survey dimensions. See source.json."""
from art import edges, glass, metal, window

PLACE = dict(
    name='25 Jessie Street', at=[-122.3986531, 37.7896597], angle=45,
    group='building', order=94, view=[1, 0, 45, 18.15, 36, 0], detail=54,
    replace=[[[-13.3, -11.9], [16.2, -11.9], [16.2, 11.5], [-13.3, 11.5]]])

W, E, S, N = -12.75, 10.55, -11.38, 11.02      # office slab
CE, CS, CN = 15.75, -7.5, 7.1                 # service core
DECK, SOFFIT, ROOF = 7.75, 14.3, 80.4
FIRST, PITCH, FLOORS = 18.3, 3.806, 17         # head of each window band
PIERS_X = (W, -5.5, 1.95, E - 1.22)
PIERS_Y = (S, -4.35, 3.0, N - 1.22)
PIER = 1.22

WHITE = 'e7e3d9'
SHADE = 'd3cfc5'
SILL = 'b9b5aa'
DARK = glass('2f4557')
ROOM = window('536772')


def occupied(face, floor, bays):
    """The same few rooms are lit at both detail levels."""
    lights = set()
    for k in range(3):
        seed = (face * 53 + floor * 37 + k * 71 + floor * floor * 11 + face * floor * 7) % 97
        if seed < 48:
            start = (seed * 5 + k * 4 + floor * 3) % bays
            lights.update(range(start, min(bays, start + 1 + seed % 3)))
    return lights


def band(m, wall, face, floor, s0, s1):
    """A projecting ribbon window with clipped ends and a sloping sill."""
    top = FIRST + floor * PITCH
    lo, hi, out = top - 2.0, top - .28, .46
    cut = .4
    a, b = s0 + cut, s1 - cut
    q, p = m.quad, wall.pt
    q(p(a, hi, out), p(b, hi, out), p(s1, top), p(s0, top), WHITE)
    q(p(s0, lo - .5), p(s1, lo - .5), p(b, lo, out), p(a, lo, out), SILL)
    bays = max(2, round((b - a) / 1.35))
    lights = occupied(face, floor, bays)
    step = (b - a) / bays
    i = 0
    while i < bays:
        j = i + 1
        while j < bays and (j in lights) == (i in lights):
            j += 1
        q(p(a + i * step, lo, out), p(a + j * step, lo, out),
          p(a + j * step, hi, out), p(a + i * step, hi, out),
          ROOM if i in lights else DARK)
        i = j
    q(p(s0, lo - .5), p(a, lo, out), p(a, hi, out), p(s0, top), SHADE)
    q(p(b, lo, out), p(s1, lo - .5), p(s1, top), p(b, hi, out), SHADE)
    if m.detail:
        for i in range(1, bays):
            wall.panel(a + i * step, lo, .07, hi - lo, metal('66747c'), out + .05)
        wall.panel((a + b) / 2, lo - .02, b - a, .13, metal('c5c2b8'), out + .07)


def haunches(m, wall, lefts, z0, z1, feet):
    """Clipped corners of the concrete frame openings."""
    c, back = .62, -PIER
    for left, right in zip(lefts, lefts[1:]):
        for s, d in ((left + PIER, 1), (right, -1)):
            for z, e in ((z1, -1),) + (((z0, 1),) if feet else ()):
                corner, side, vert = (s, z), (s + d * c, z), (s, z + e * c)
                front = (corner, side, vert) if d * e > 0 else (corner, vert, side)
                m.tri(*[wall.pt(u, v) for u, v in front], WHITE)
                m.tri(*[wall.pt(u, v, back) for u, v in front[::-1]], WHITE)
                u, v = front[1:]
                m.quad(wall.pt(*v), wall.pt(*u), wall.pt(*u, back), wall.pt(*v, back), SHADE)


def arcade(m):
    spots = {(x, y) for x in PIERS_X for y in (PIERS_Y[0], PIERS_Y[-1])}
    spots |= {(PIERS_X[0], y) for y in PIERS_Y}
    for x, y in sorted(spots):
        for z, top in ((-1, DECK - 1.15), (DECK, SOFFIT)):
            m.box(x + PIER / 2, y + PIER / 2, z, PIER, PIER, top - z, WHITE, top=False, bottom=False)
    # Terrace level, then a set-back glazed lobby within the open frame.
    m.box((W + E) / 2, (S + N) / 2, DECK - 1.15, E - W, N - S, 1.15, WHITE, top='bcb5a7')
    for z, top in ((-1, DECK - 1.15), (DECK, SOFFIT)):
        x0, x1, y0, y1 = -6.2, E, CS, CN
        ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
        m.sides(ring, z, ring, top, glass('3b4c55'))
        if z == DECK:
            m.wall((x0, y0), (x1, y0)).panel(3.4, z + .7, 2.7, 2.5, ROOM, .06)
            m.wall((x0, y1), (x0, y0)).panel(9.8, z + .7, 2.7, 2.5, ROOM, .06)
            m.wall((x1, y1), (x0, y1)).panel(8.1, z + .7, 2.7, 2.5, ROOM, .06)
        else:
            m.wall((x1, y1), (x0, y1)).panel(8.4, .15, 4.2, 3, ROOM, .06)
            m.wall((x0, y1), (x0, y0)).panel(7.3, .15, 3.2, 3, ROOM, .06)
    # Planters on Elim and Ecker, and the two-storey wings beside the core.
    for a, b, h in ((-11.5, -5.5, 1.5), (-4.28, 1.95, 2.5), (3.17, 9.33, 1.9)):
        m.box((a + b) / 2, S + .75, -1, b - a, 1.1, h + 1, 'c9bda6',
              top='647451', bottom=False)
    for y0, y1 in ((S, CS), (CN, N)):
        m.box((E + CE) / 2, (y0 + y1) / 2, -1, CE - E, y1 - y0, DECK + 1, WHITE, top='b5b0a6')
    if m.detail:
        south, north, west = m.wall((W, S), (E, S)), m.wall((E, N), (W, N)), m.wall((W, N), (W, S))
        xs = [x - W for x in PIERS_X]
        ns = [E - x - PIER for x in PIERS_X[::-1]]
        ws = [N - y - PIER for y in PIERS_Y[::-1]]
        for wall, lefts in ((south, xs), (north, ns), (west, ws)):
            haunches(m, wall, lefts, 0, DECK - 1.15, False)
            haunches(m, wall, lefts, DECK, SOFFIT, True)
            for left, right in zip(lefts, lefts[1:]):       # terrace guard
                a, b = left + PIER, right
                for h in (.55, 1.05):
                    m.beam(wall.pt(a, DECK + h, -.45), wall.pt(b, DECK + h, -.45), .035, metal('75766f'), 3)
        # Open stair in the eastern Elim bay.
        for y in (S + 1.75, S + 3.3):
            m.beam((3.6, y, 1.9), (9.2, y, DECK - 1), .19, WHITE, 4)
        for i in range(10):
            t = (i + .5) / 10
            m.box(3.6 + 5.6 * t, S + 2.52, 1.95 + 4.75 * t, .5, 1.5, .1, SHADE)
        m.wall((E, S), (CE, S)).panel(3.7, 0, 1.2, 2.3, metal('8c8c84'), .05)
        for y0, y1 in ((S, CS), (CN, N)):
            m.wall((CE, y0), (CE, y1)).panel(1.8, 0, 2.1, 2.7, metal('777d7c'), .05)


def extrude(m, profile, y0, y1, tints):
    """Extrude an XZ outline, counterclockwise when viewed from -Y."""
    for (a, b), tint in zip(edges(profile), tints):
        if tint:
            m.quad((a[0], y0, a[1]), (a[0], y1, a[1]), (b[0], y1, b[1]), (b[0], y0, b[1]), tint)


def roofline(m):
    # Low parapet stops against the core.
    t, h = .45, .8
    outer = [(E, CS), (E, S), (W, S), (W, N), (E, N), (E, CN)]
    inner = [(E - t, CS), (E - t, S + t), (W + t, S + t), (W + t, N - t), (E - t, N - t), (E - t, CN)]
    for i in range(5):
        a, b, c, d = outer[i], outer[i + 1], inner[i + 1], inner[i]
        m.quad((*b, ROOF), (*a, ROOF), (*a, ROOF + h), (*b, ROOF + h), WHITE)
        m.quad((*d, ROOF), (*c, ROOF), (*c, ROOF + h), (*d, ROOF + h), SHADE)
        m.quad((*b, ROOF + h), (*a, ROOF + h), (*d, ROOF + h), (*c, ROOF + h), WHITE)

    # Core: a high split wedge. One slope faces the roof, the other First Street.
    crest = [(6.5, ROOF), (CE, ROOF), (CE, 85.3), (12.4, 88.3), (12.4, 91.1), (11.5, 91.1), (6.5, 86.0)]
    extrude(m, crest, CS, CN, [None, WHITE, 'cfcac0', WHITE, WHITE, 'd9d0bd', WHITE])
    def side(points, y, flip):
        points = [(x, y, z) for x, z in points]
        for i in range(1, len(points) - 1):
            tri = points[0], points[i], points[i + 1]
            m.tri(*(tri[::-1] if flip else tri), WHITE)
    for y, flip in ((CS, False), (CN, True)):
        side([(12.4, ROOF), (CE, ROOF), (CE, 85.3), (12.4, 88.3)], y, flip)
        side([(6.5, ROOF), (12.4, ROOF), (12.4, 91.1), (11.5, 91.1), (6.5, 86.0)], y, flip)

    # Mechanical enclosure: three slopes around an open equipment well.
    slope, deck, face = metal('aaa9a4'), 'c5c2ba', 'b7b3aa'
    x0, x1, top = -6.4, 6.5, 84.7
    y0, y1, low = -5.0, 4.7, 81.0
    m.quad((x0, -9, low), (x1, -9, low), (x1, y0, top), (x0, y0, top), slope)
    m.quad((x1, 8.6, low), (x0, 8.6, low), (x0, y1, top), (x1, y1, top), slope)
    m.quad((-10.3, y1, low), (-10.3, y0, low), (x0, y0, top), (x0, y1, top), slope)
    for a, b in (((x0, -9), (x1, -9)), ((x1, 8.6), (x0, 8.6)), ((-10.3, y1), (-10.3, y0))):
        m.quad((*a, ROOF), (*b, ROOF), (*b, low), (*a, low), face)
    for a, b in (((x0, y0), (x0, -9)), ((x0, 8.6), (x0, y1))):
        za, zb = (top, low) if a[1] == y0 else (low, top)
        m.quad((*a, ROOF), (*b, ROOF), (*b, zb), (*a, za), face)
    for a, b in (((-10.3, y0), (x0, y0)), ((x0, y1), (-10.3, y1))):
        za, zb = (low, top) if a[0] < x0 else (top, low)
        m.quad((*a, ROOF), (*b, ROOF), (*b, zb), (*a, za), face)
    well = [(-5.5, -4.5), (-5.5, 4.2), (.6, 4.2), (.6, -4.5)]
    m.cap([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], top, deck, [well])
    m.sides(well, ROOF, well, top, '99988f')
    m.box(-4.0, -.5, ROOF, 2.8, 4, 5.1, metal('d1d2cf'), bottom=False)
    m.box(-.3, -2.1, ROOF, 1.3, 2.2, 2.9, metal('a5aaa9'), bottom=False)
    if m.detail:
        for y in (-1.5, .5):
            m.column(-4.0, y, ROOF + 5.1, .82, .3, metal('8d9494'), 14, cap=metal('3e474a'))
        for y in (-3.6, -1.2, 1.2, 3.6):
            m.box(3.5, y, top, 5.4, .06, .05, 'aaa79e', bottom=False)


def build(m):
    arcade(m)
    plan = [(W, S), (E, S), (E, CS), (CE, CS), (CE, CN), (E, CN), (E, N), (W, N)]
    m.sides(plan, SOFFIT, plan, ROOF, WHITE)
    m.cap(plan, ROOF, 'aaa9a2')
    roofline(m)
    slab = [(W, S), (E, S), (E, N), (W, N)]
    m.cap(slab[::-1], SOFFIT, SHADE)
    for a, b in ((plan[2], plan[3]), (plan[3], plan[4]), (plan[4], plan[5])):
        m.quad((*a, DECK), (*b, DECK), (*b, SOFFIT), (*a, SOFFIT), WHITE)
    m.quad((CE, CS, -1), (CE, CN, -1), (CE, CN, DECK), (CE, CS, DECK), WHITE)

    faces = [(m.wall(plan[0], plan[1]), 1.05, 22.2), (m.wall(plan[7], plan[0]), 1.15, 21.35),
             (m.wall(plan[6], plan[7]), 1.1, 22.25), (m.wall(plan[1], plan[2]), 1.05, 3.65),
             (m.wall(plan[5], plan[6]), .25, 2.8)]
    for face, (wall, start, end) in enumerate(faces):
        for floor in range(FLOORS):
            band(m, wall, face, floor, start, end)
    for x, y in ((-9.2, -9), (-9.2, 0), (-9.2, 9)):
        m.light(x, y, .15, 7, 'ffcf96')
