"""Bryant–Denny Stadium · University of Alabama, Tuscaloosa.

Local metres about the bowl centre, before the 2 degree clockwise turn.
Rings and heights are fitted to the 2015 USGS lidar returns. See source.json.
"""
from math import atan2, cos, hypot, pi, sin, tau
from art import (along, ashlar, brick, circle, curtain, display, glass, lit,
                 metal, rectangle, seats, turf, window)

PLACE = dict(name="Bryant–Denny Stadium", at=[-87.5504488817565, 33.20765489168684],
             angle=-2, group="attraction", view=[0, 0, 14, 17.12, 50, 152],
             detail=140, replace=[], anchor=[0, 128, 47])

CONCRETE = "b9b2a5"
SHADE = "8d8880"
DARK = "3b3d40"
STONE = ashlar("ddd6c6")
BRICK = brick("9b5342")
ALUMINUM = seats("bfc2c3")
CRIMSON = seats("8f2f3b")
STEEL = metal("777e83")
FIELD = 1.05

# Quarter rings, east axis to north axis. Front row, then top of the lower bowl.
FRONT = [(53, 0), (51.5, 20), (47.5, 38), (42, 50), (36.5, 57.5), (33, 61.5), (27, 62), (14, 62), (0, 62)]
LOWER = [(87, 0), (85.5, 20), (82, 40), (76.5, 58), (68, 75), (59, 86), (46, 97.5), (24, 98.5), (0, 98.5)]
# Sideline upper decks, middle to end. Deck front, canopy lip, canopy back.
DECK = [(88, 0), (86.5, 20), (83, 40), (77.5, 58), (69, 75.5), (61, 86.5)]
LIP = [(97, 0), (95.8, 20), (92.3, 40), (87.3, 58), (79.5, 74), (67.5, 91)]
BACK = [(111.3, 0), (110.5, 20), (107.3, 40), (101.8, 60), (94.5, 76), (79, 98.5)]


def smooth(p, t, closed=True):
    """Catmull–Rom position on a list of control points."""
    n, i = len(p), int(t // 1)
    f = t-i
    g = (lambda j: p[j % n]) if closed else (lambda j: p[max(0, min(n-1, j))])
    a, b, c, d = (g(i+j) for j in (-1, 0, 1, 2))
    return tuple(.5*(2*q+(r-o)*f+(2*o-5*q+4*r-s)*f*f+(3*q-o-3*r+s)*f**3) for o, q, r, s in zip(a, b, c, d))


def whole(q):
    return (q[:8]+[(-x, y) for x, y in q[:0:-1]]+[(-x, -y) for x, y in q[:8]]+[(x, -y) for x, y in q[:0:-1]])


def side(q, s, k):
    """Samples of one sideline curve, south to north. s is -1 for west."""
    p = [(s*x, -y) for x, y in q[:0:-1]]+[(s*x, y) for x, y in q]
    return [smooth(p, i/k, False) for i in range(10*k+1)]


def face(m, a, b, c, d, paint, toward):
    """A quad whose normal points along a hint. The first edge stays first."""
    u = [q-p for p, q in zip(a, c)]
    v = [q-p for p, q in zip(b, d)]
    n = (u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0])
    if sum(p*q for p, q in zip(n, toward)) < 0:
        a, b, c, d = b, a, d, c
    m.quad(a, b, c, d, paint)


def strip(m, a, za, b, zb, paint, toward, closed=False):
    """Join two sampled curves. toward is 'up', 'down', 'in' or 'out'."""
    n = len(a)
    for i in range(n if closed else n-1):
        j = (i+1) % n
        x, y = (a[i][0]+a[j][0])/2, (a[i][1]+a[j][1])/2
        hint = {"up": (0, 0, 1), "down": (0, 0, -1), "in": (-x, -y, 0), "out": (x, y, 0)}[toward]
        face(m, (*a[i], za), (*a[j], za), (*b[j], zb), (*b[i], zb),
             paint(i) if callable(paint) else paint, hint)


def push(p, d):
    """Move sampled points away from the centre by d metres."""
    return [(x*(1+d/hypot(x, y)), y*(1+d/hypot(x, y))) for x, y in p]


def aisle(m, a, b, za, zb, width=1.0, lift=.16, tint="8f8c86"):
    dx, dy = b[0]-a[0], b[1]-a[1]
    r = hypot(dx, dy)
    u, v = -dy/r*width/2, dx/r*width/2
    face(m, (a[0]-u, a[1]-v, za+lift), (a[0]+u, a[1]+v, za+lift),
         (b[0]+u, b[1]+v, zb+lift), (b[0]-u, b[1]-v, zb+lift), tint, (0, 0, 1))


def portal(m, a, b, za, zb, t, w=1.9, d=3.2):
    """A vomitory: a low concrete surround with a dark mouth toward the field."""
    x, y = along(a, b, t)
    z = za+(zb-za)*t
    angle = atan2(b[1]-a[1], b[0]-a[0])
    m.box(x, y, z-1.0, d, w, 2.0, CONCRETE, angle, bottom=False)
    x, y = x-(d/2+.05)*cos(angle), y-(d/2+.05)*sin(angle)
    m.box(x, y, z-1.1, .06, w*.72, 1.85, DARK, angle, bottom=False)


def field(m):
    ring = [smooth(whole(FRONT), i/2) for i in range(64)] if m.detail else whole(FRONT)
    m.cap(ring, FIELD, turf("55824a"))
    white, h = "f3f1e6", FIELD+.07
    m.cap(rectangle(0, 0, 52.4, 113.4), h, white)
    for i in range(10):
        m.cap(rectangle(0, (i-4.5)*9.144, 48.77, 9.144), h+.07, turf("5e9450" if i % 2 else "528746"))
    for s in (-1, 1):
        m.cap(rectangle(0, s*50.292, 48.77, 9.144), h+.07, turf("8c2a38"))
        # The gooseneck post, crossbar and uprights.
        m.beam((0, s*56.9, FIELD), (0, s*56.9, FIELD+3.05), .16, "e5c04a", 4)
        m.wire((0, s*56.9, FIELD+3.05), (0, s*54.9, FIELD+3.1), .13, "e5c04a")
        m.wire((-2.82, s*54.9, FIELD+3.1), (2.82, s*54.9, FIELD+3.1), .12, "e5c04a")
        for x in (-2.82, 2.82):
            m.wire((x, s*54.9, FIELD+3.1), (x, s*54.9, FIELD+12.2), .1, "e5c04a")
    for i in range(-10, 11, 1 if m.detail else 2):
        m.cap(rectangle(0, i*4.572, 48.77, .24), h+.13, white)
    if m.detail:
        for i in range(-49, 50):
            if i % 5:
                for x in (-23.7, -6.1, 6.1, 23.7):
                    m.cap(rectangle(x, i*.9144, .7, .14), h+.13, white)
        for s in (-1, 1):   # team benches on the sidelines
            m.cap(rectangle(s*31.5, 0, 7, 46), FIELD+.09, "cfcabd")
            for y in (-13, 0, 13):
                m.box(s*32.4, y, FIELD+.1, .6, 9, .6, "8f2f3b", bottom=False)


def lower_bowl(m):
    k = 2 if m.detail else 1
    n = 32*k
    a = [smooth(whole(FRONT), i/k) for i in range(n)]
    b = [smooth(whole(LOWER), i/k) for i in range(n)]
    low, high = 2.4, 14.2
    strip(m, a, FIELD-.4, a, low, BRICK, "in", True)
    cuts = (0, .34, .8, 1)
    for t, u in zip(cuts, cuts[1:]):
        p = [along(q, r, t) for q, r in zip(a, b)]
        q = [along(q, r, u) for q, r in zip(a, b)]

        def paint(i):
            j = (i+.5)/k
            club = abs(j-16) < 1 and t > 0           # west chairbacks
            south = abs(j-24) < 2 and t > .7         # south zone band
            return CRIMSON if club or south else ALUMINUM
        strip(m, p, low+(high-low)*t, q, low+(high-low)*u, paint, "up", True)
    if m.detail:
        for i in range(n):
            aisle(m, a[i], b[i], low, high)
            if i % 2:
                portal(m, a[i], b[i], low, high, .52)
        # Field tunnels at the corners and the centre of the north end.
        for i in (10, 16, 22, 42, 54):
            x, y = a[i]
            angle = atan2(b[i][1]-y, b[i][0]-x)
            m.box(x, y, FIELD, 7, 5, 3.6, CONCRETE, angle, bottom=False)
            m.box(x-3.55*cos(angle), y-3.55*sin(angle), FIELD, .06, 3.9, 2.8, DARK, angle, bottom=False)
    # Three recessed suite levels climb to the front edge of the upper tier.
    back = push(b, 2.6)
    strip(m, b, high, back, high, SHADE, "up", True)
    strip(m, back, high, back, 26, curtain("46525c"), "in", True)
    edge = push(b, .5)
    for z in ((18.0, 22.0) if m.detail else (20,)):
        strip(m, edge, z, edge, z+.85, CONCRETE, "in", True)
        strip(m, edge, z+.85, back, z+.85, SHADE, "up", True)
    strip(m, edge, 25.2, edge, 27.2, CONCRETE, "in", True)
    strip(m, edge, 25.2, back, 25.2, SHADE, "down", True)
    # Unlettered ribbon boards along both sidelines.
    for c in (0, 16):
        r = push([b[(c*k+i) % n] for i in range(-3*k, 3*k+1)], .38)
        strip(m, r, 25.65, r, 26.75, display("7c3140"), "in")


def sideline(m, s):
    """Upper deck, pitched canopy and outer frame. West is s=-1."""
    k = 2 if m.detail else 1
    front, lip, back = (side(q, s, k) for q in (DECK, LIP, BACK))
    n = len(front)
    plane, crest, eave = (45.4, 47.8, 41.9) if s < 0 else (46.6, 49.2, 43.0)
    top = eave-3
    rear = push(back, -2.4)
    # The seats pass under the canopy, so only their front third sees the sky.
    strip(m, front, 27.0, rear, top, CRIMSON if s < 0 else ALUMINUM, "up")
    strip(m, front, 25.2, rear, top-1.6, SHADE, "down")
    strip(m, front, 25.2, front, 27.9, CONCRETE, "in")
    strip(m, rear, top-1.6, rear, eave-.5, SHADE, "in")
    # A sloping metal roof and the raised light rack along its inner lip.
    strip(m, lip, plane, back, eave, metal("d6d5cf"), "up")
    strip(m, lip, plane-.9, back, eave-.9, "5d5f60", "down")
    strip(m, back, eave-.9, back, eave, CONCRETE, "out")
    rack = push(lip, 1.9)
    strip(m, lip, plane-.9, lip, crest-1.55, STEEL, "in")
    strip(m, lip, crest-1.55, lip, crest-.35, lit("fff6df"), "in")
    strip(m, lip, crest-.35, lip, crest, STEEL, "in")
    strip(m, lip, crest, rack, crest, "c9cac6", "up")
    strip(m, rack, plane-.6, rack, crest, STEEL, "out")
    for i in (0, n-1):
        toward = (0, 1 if i else -1, 0)
        face(m, (*front[i], 20), (*rear[i], 20), (*rear[i], top), (*front[i], 27.9), CONCRETE, toward)
        face(m, (*lip[i], plane-.9), (*back[i], eave-.9), (*back[i], eave), (*lip[i], plane), CONCRETE, toward)
        face(m, (*lip[i], plane-.9), (*rack[i], plane-1.3), (*rack[i], crest), (*lip[i], crest), STEEL, toward)
    # Deep concrete floors in front of a shaded concourse, above a brick base.
    wall, out = push(back, -5), push(back, -1.4)
    strip(m, wall, -3, wall, eave-1, "55524e", "out")
    strip(m, push(back, -1.0), -3, push(back, -1.0), 6.4, BRICK, "out")
    levels = (6.4, 13.0, 19.6, 26.2, 32.8)
    for z in levels:
        strip(m, out, z, out, z+1.75, CONCRETE, "out")
        if m.detail:
            strip(m, wall, z+1.75, out, z+1.75, SHADE, "up")
            strip(m, wall, z, out, z, SHADE, "down")
    for i in range(0, n, 1):
        x, y = push([back[i]], -1.5)[0]
        a = atan2(y, x)
        m.box(x, y, -3, 1.7, 1.15, eave+2.1, CONCRETE, a, top=False, bottom=False)
        if m.detail:
            m.beam((*rack[i], plane-1.3), (*rear[i], eave-1.5), .3, STEEL, 4)
            aisle(m, front[i], rear[i], 27, top)
            if i and i < n-1:
                portal(m, front[i], rear[i], 27, top, .2)
    if m.detail:
        base = push(back, -.9)
        for p, q in zip(base, base[1:]):
            w = m.wall(p, q) if s > 0 else m.wall(q, p)
            for j in (.27, .73):
                w.arch(w.length*j, .5, 3, 4.9, glass("3c4347"), .08, 6)
    for i in range(k, n-1, 2*k):
        m.light(*push([lip[i]], -17)[0], 31, 27, "fff3d8")
    for y in (-38, 0, 38):   # light thrown from the racks onto the grass
        m.light(s*15, y, FIELD+2, 34, "c9ccc0")


def end_deck(m, s, inner, rim, top, columns):
    """An open concrete rake on exposed ribs. s is 1 at the north end."""
    zi, k = 26.6, len(inner)
    pole = 56.0 if s > 0 else 58.4
    out = push(rim, .35)
    strip(m, inner, zi, rim, top-1.0, ALUMINUM, "up")
    strip(m, inner, zi-1.6, out, top-2.6, "9c968b", "down")
    strip(m, inner, zi-1.6, inner, zi+1, CONCRETE, "in")
    strip(m, rim, top-1.0, rim, top, CONCRETE, "in")
    strip(m, out, top-2.6, out, top, CONCRETE, "out")
    strip(m, rim, top, out, top, "ccc5b7", "up")
    for i in (0, k-1):
        face(m, (*inner[i], zi-1.6), (*out[i], top-2.6), (*out[i], top), (*inner[i], zi+1), CONCRETE,
             (rim[i][0], 0, 0))
    # Cantilever ribs, splayed at the two chamfered corners.
    spots = [(j, f) for j in range(k-1) for f in ((0, .33, .67) if j != 1 else [i/9 for i in range(9)])]+[(k-2, 1)]
    for j, f in spots:
        a, b = along(inner[j], inner[j+1], f), along(rim[j], rim[j+1], f)
        p, q = along(a, b, .38), along(a, b, .985)
        zp, zq = (zi-1.6+(top-1-zi)*t for t in (.38, .985))
        angle = atan2(q[1]-p[1], q[0]-p[0])
        u, v = -sin(angle)*.48, cos(angle)*.48
        for e in (-1, 1):
            face(m, (p[0]+e*u, p[1]+e*v, zp), (q[0]+e*u, q[1]+e*v, zq),
                 (q[0]+e*u, q[1]+e*v, zq-.9), (p[0]+e*u, p[1]+e*v, zp-3.4), CONCRETE, (e*u, e*v, 0))
        face(m, (p[0]-u, p[1]-v, zp-3.4), (p[0]+u, p[1]+v, zp-3.4), (q[0]+u, q[1]+v, zq-.9),
             (q[0]-u, q[1]-v, zq-.9), SHADE, (0, 0, -1))
        if m.detail:
            face(m, (q[0]-u, q[1]-v, zq-.9), (q[0]+u, q[1]+v, zq-.9), (q[0]+u, q[1]+v, zq),
                 (q[0]-u, q[1]-v, zq), CONCRETE, (q[0], q[1], 0))
        x, y = along(a, b, .47)
        m.box(x, y, -3, 1.1, 1.1, zi+(top-1-zi)*.47-.2, CONCRETE, angle, top=False, bottom=False)
        if m.detail:
            aisle(m, a, b, zi, top-1)
    if m.detail:
        for i in range(8):
            portal(m, (-38.5+i*11, s*98.5), (-38.5+i*11, rim[1][1]), zi, top-1, .15)
    # Flagpoles on the rim, with plain crimson flags.
    for i in range(7):
        t = (i-3)/3
        x = t*61.5
        y = rim[1][1] if abs(x) < rim[2][0] else along(rim[2], rim[3], (abs(x)-abs(rim[2][0]))/(abs(rim[3][0])-abs(rim[2][0])))[1]
        m.beam((x, y, top-1), (x, y, pole), .14, "c8cac8", 4 if m.detail else 3)
        for toward in ((1, 0),):
            face(m, (x, y, pole-1.9), (x+2.8, y, pole-1.9), (x+2.8, y, pole-.2), (x, y, pole-.2),
                 "9b2d3a", (0, s, 0))


def tower(m, x, y, w, d, top, s):
    """A brick stair tower with open landings and a pale stone crown."""
    m.box(x, y, -3, w, d, top-4.6, BRICK, bottom=False, top=False)
    m.box(x, y, top-7.6, w+.5, d+.5, 7.6, STONE, bottom=False)
    m.box(x, y, -3, w+.5, d+.5, 5.2, STONE, bottom=False)
    a = (x+w/2*s, y+s*d/2)
    wall = m.wall(a, (x-w/2*s, a[1]))
    wall.panel(w/2, 2.2, w*.44, top-9.8, DARK, .06)
    n = 5
    for i in range(n):
        wall.box(w/2, 4.6+i*(top-12)/n, w*.44, .5, 2.0, STONE, .2)
    if m.detail:
        for z in (11.5, 20.5):
            for t in (.14, .86):
                wall.panel(w*t, z, w*.27, .55, STONE, .09)


def ramp(m, x, y, r, n=20):
    """A round pedestrian ramp: broad parapets, shaded gaps and slim posts."""
    n = n if m.detail else 10
    top = 28
    m.column(x, y, -3, r-3.2, top+1.6, "5a5752", n, cap=False)
    step = 4.7
    for i in range(6):
        z = 2.4+i*step+.1
        m.column(x, y, z, r, 1.9, CONCRETE, n, cap=False)
        if m.detail or i == 5:
            c = circle(x, y, r, n)
            m.cap(c, z+.6 if i < 5 else z+.9, SHADE)
            m.cap(c[::-1], z, SHADE)
    if m.detail:
        for px, py in circle(x, y, r-.35, 14):
            m.box(px, py, -3, .55, .55, top+1, CONCRETE, atan2(py-y, px-x), top=False, bottom=False)


def north_entry(m):
    # Building beneath the rake, brick wings, glazed lobby and two towers.
    m.box(4, 116, -3, 82, 27, 27, BRICK, bottom=False, top="aaa396")
    m.box(3, 124.6, -3, 38, 14.8, 31.9, CONCRETE, bottom=False, top="aaa396")
    w = m.wall((22, 132), (-16, 132))
    glaze = curtain("51636d")
    w.panel(19, 14.5, 37, 11.6, glaze, .06)
    w.box(19, 26.3, 38.3, .9, 2.7, CONCRETE, .25)
    for i in range(4):
        w.box(.9+i*12.07, 14.5, 1.5, .8, 11.8, CONCRETE, .3)
    if m.detail:
        for i in range(3):
            for j in range(1, 6):
                w.box(.9+i*12.07+j*2.01, 14.5, .13, .15, 11.6, "2f3a40", .15)
            for z in (17.4, 20.3, 23.2):
                w.box(6.9+i*12.07, z, 10.6, .15, .16, "2f3a40", .15)
    # Stepped brick parapet above the glass.
    m.box(3, 130.7, 28.9, 32, 1.4, 2.3, BRICK, bottom=False)
    m.box(3, 130.7, 31.2, 13, 1.4, 2.6, BRICK, bottom=False)
    # The projecting stone portal, left blank.
    m.box(3, 134.4, -3, 38, 4.8, 17.5, STONE, bottom=False)
    m.box(3, 135.1, -3, 27, 4.8, 20, STONE, bottom=False)
    w = m.wall((16.5, 137.5), (-10.5, 137.5))
    w.panel(13.5, 2.6, 18.5, 9.2, curtain("5a6b74"), .07)
    if m.detail:
        for i in range(10):
            w.box(4.25+i*2.055, 2.6, .13, .16, 9.2, "2f3a40", .16)
        for z in (5.4, 8.6):
            w.box(13.5, z, 18.5, .16, .15, "2f3a40", .16)
        for i in range(5):
            m.box(3, 138+i*.9+.45, -2.5, 27, .9, 5.0-i*.55, "c8c1b3", bottom=False)
    tower(m, -23, 134.6, 14, 10.6, 36.5, 1)
    tower(m, 31, 134, 14, 10.6, 36.5, 1)
    m.light(3, 141, 7, 16, "ffd9a0")


def south_entry(m):
    # Brick arches carry a tall row of stone piers between two towers.
    m.box(-1, -115.5, -3, 100, 29, 30, BRICK, bottom=False, top="aaa396")
    w = m.wall((-38, -130), (36, -130))
    w.panel(37, 11.6, 74, 14.4, "4a4c4e", .06)
    w.box(37, 25.6, 74, 1.5, 1.6, STONE, .5)
    w.box(37, 10.6, 74, 1.3, 1.1, STONE, .4)
    bays = 14
    for i in range(bays+1):
        w.box(37+(i-bays/2)*5.15, 11.7, 1.35, 1.1, 13.9, STONE, .55)
    lights = (1, 4, 5, 9, 12)
    for i in range(bays):
        s = 37+(i-bays/2+.5)*5.15
        if i % 2 == 0:
            w.arch(s+2.57, -.5, 6.2, 9.4, STONE, .10, 12 if m.detail else 4)
            w.arch(s+2.57, -.5, 5.1, 8.8, glass("3a444a"), .16, 12 if m.detail else 4)
        if i in lights:
            w.panel(s, 17.4, 2.4, 2.4, window("66594a"), .12)
    tower(m, -45, -129.3, 11.5, 10.6, 38, -1)
    tower(m, 43, -130.6, 11.5, 11.6, 38, -1)
    m.light(0, -138, 7, 16, "ffd9a0")


def east_entry(m):
    """Brick wing on the east sideline and its smaller lift tower."""
    m.prism([(107.5, -47), (114, -47), (119.3, -16), (109.5, -16)], -3, 34, BRICK, cap="aaa396")
    m.prism([(113, -47), (120, -47), (123.5, -17), (118.5, -17)], -3, 16.5, BRICK, cap="aaa396")
    m.prism([(108, -47.3), (114.4, -47.3), (119.7, -15.7), (110, -15.7)], 31.8, 34.5, STONE, cap="aaa396")
    m.box(115, -3, -3, 7, 8, 35.4, BRICK, bottom=False)
    m.box(115, -3, 29.4, 7.5, 8.5, 3, STONE, bottom=False)
    m.box(119.5, -7, -3, 7, 14, 9, STONE, bottom=False)
    w = m.wall((120, -47), (123.5, -17))
    occupied = {(1, 0), (3, 1), (4, 0), (6, 1), (7, 0)}
    if not m.detail:
        w.panel(w.length/2, 1, w.length-3, 11, "5d4640", .05)
    for i in range(8):
        s = 2.4+i*(w.length-4.8)/7
        for j in range(2):
            on = (i, j) in occupied
            if on or m.detail:
                w.panel(s, 2.2+j*6.6, 2.1, 4.3, window("6b6256") if on else glass("414c52"), .1)
    if m.detail:
        w.box(w.length/2, 7.4, w.length, .3, .6, STONE, .1)
        v = m.wall((114, -47), (119.3, -16))
        for i in range(8):
            for z in (19.6, 25.7):
                v.panel(2.4+i*(v.length-4.8)/7, z, 2.1, 4, glass("414c52"), .1)


def corners(m):
    # Open terraces join the tiers. Each carries a blank video board.
    for (sx, sy), drum in zip(((-1, 1), (1, 1), (-1, -1), (1, -1)),
                             ((-60, 113.2, 15.6), (63.5, 110.3, 16.4), (-64, -107, 16.2), (58.8, -114, 16.2))):
        p = [(48, 100), (60, 88), (67, 92), (74.5, 98), (66, 106), (56, 104)]
        p = [(sx*x, sy*y) for x, y in p]
        if sx*sy < 0:
            p = p[::-1]
        m.prism(p, -3, 26.9, "8b867d", cap=CONCRETE)
        ramp(m, *drum)
        a, b = (sx*62.2, sy*81.2), (sx*49.6, sy*93.7)
        x, y = (a[0]+b[0])/2, (a[1]+b[1])/2
        angle = atan2(b[1]-a[1], b[0]-a[0])
        r = hypot(x, y)
        nx, ny = -x/r, -y/r
        m.box(x, y, 17.4, 16.6, 1.4, 10.2, "3c4044", angle)
        t = (cos(angle)*7.8, sin(angle)*7.8)
        nx, ny = (-sin(angle), cos(angle))
        if nx*x+ny*y > 0:
            nx, ny = -nx, -ny
        x, y = x+nx*.78, y+ny*.78
        face(m, (x-t[0], y-t[1], 18), (x+t[0], y+t[1], 18), (x+t[0], y+t[1], 27), (x-t[0], y-t[1], 27),
             display("70404a"), (nx, ny, 0))


def build(m):
    field(m)
    lower_bowl(m)
    for s in (-1, 1):
        sideline(m, s)
    end_deck(m, 1, [(-57, 90), (-44, 98.5), (44, 98.5), (57, 90)],
             [(-75, 113.5), (-51, 129.3), (51, 129.3), (75, 114)], 46.8, 1)
    end_deck(m, -1, [(-59, -89.5), (-45, -98.7), (45, -98.7), (57, -91)],
             [(-77, -115.5), (-51, -133.6), (50, -133.6), (73.5, -119.5)], 49.0, 1)
    corners(m)
    north_entry(m)
    south_entry(m)
    east_entry(m)
