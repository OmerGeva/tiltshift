"""Plaza Cinema, Dadar. N. C. Kelkar Road lies on the negative Y side.

The street front crosses the auditorium grid at an angle, so rear parts are
written on the hall's own axes (u along the hall, v away from the street).
"""

from math import cos, hypot, pi, radians, sin
from art import glass, metal, standing_seam, warm

SKEW = radians(-23)


def hall(u, v):
    return (u * cos(SKEW) - v * sin(SKEW), u * sin(SKEW) + v * cos(SKEW))


LEFT, RIGHT = hall(-20.91, -23.8), hall(23.39, -5.0)
X0, X1, FRONT = LEFT[0], RIGHT[0], (LEFT[1] + RIGHT[1]) / 2
LENGTH = X1 - X0
# Four broad piers make three equal bays and two short ends.
BAY = 12.9
PIERS = [LENGTH / 2 + BAY * (i - 1.5) for i in range(4)]
HALF = 1.35
SWELL = 0.9

BACK = [hall(23.39, 16.77), hall(-17.42, 16.77), hall(-17.42, -2.62), hall(-20.91, -2.62)]
OUTLINE = [(X0, FRONT - 0.95), (X1, FRONT - 0.95), *BACK]
# Paving stops at the walls on both flanks, with a narrow strip in front.
LOT = [(X0 - 0.25, FRONT - 1.4), (X1 + 0.3, FRONT - 1.4), hall(23.65, 17),
       hall(-17.65, 17), hall(-17.65, -2.4), hall(-21.15, -2.4)]

PLACE = dict(
    name="Plaza Cinema",
    at=[72.84292861, 19.02188075],
    angle=277.2,
    view=[0, -3, 6, 19.85, 58, 58],
    replace=[OUTLINE],
    lot=dict(ground=LOT, surface="plaza"),
)

WHITE = "ece9e2"
SHADE = "d2cdc4"
PLASTER = "ddd8cd"
DECK = "aaa59b"
SCREEN = "5d5356"
BAR = "2e2427"
DARK = glass("2b3238")
SHUTTER = "4b4744"
BANDS = [5.6, 9.5, 13.4]
RISE = 1.95
TOP = BANDS[-1] + RISE


def swell(s):
    """Bays bow out to the street. The piers stay flat."""
    knots = [-HALF] + PIERS + [LENGTH + HALF]
    for a, b in zip(knots, knots[1:]):
        a, b = a + HALF, b - HALF
        if a < s < b:
            depth = SWELL if b - a > 8 else 0.4
            return depth * (1 - cos(2 * pi * (s - a) / (b - a))) / 2
    return 0


def front(s, out=0.0):
    return (X0 + s, FRONT - swell(s) - out)


def stations():
    stops = [0, 1.6, PIERS[0] - HALF]
    for i, p in enumerate(PIERS):
        stops.append(p + HALF)
        if i < 3:
            n = 8
            a, b = p + HALF, PIERS[i + 1] - HALF
            stops += [a + (b - a) * j / n for j in range(1, n + 1)]
    return stops + [LENGTH - 1.6, LENGTH]


S = stations()


def band(m, z, top, out, back, tint, under=SHADE):
    """A curved strip with its face, soffit, upper ledge and closed ends."""
    a = [front(s, out) for s in S]
    b = [front(s, back) for s in S]
    for i in range(len(S) - 1):
        m.quad((*a[i], z), (*a[i + 1], z), (*a[i + 1], top), (*a[i], top), tint)
        m.quad((*a[i], top), (*a[i + 1], top), (*b[i + 1], top), (*b[i], top), tint)
        m.quad((*b[i], z), (*b[i + 1], z), (*a[i + 1], z), (*a[i], z), under)
    m.quad((*b[0], z), (*a[0], z), (*a[0], top), (*b[0], top), tint)
    m.quad((*a[-1], z), (*b[-1], z), (*b[-1], top), (*a[-1], top), tint)


def flat(m, s, z, w, h, out, tint):
    a, b = front(s - w / 2, out), front(s + w / 2, out)
    m.quad((*a, z), (*b, z), (*b, z + h), (*a, z + h), tint)


# Original crossing strokes, as fractions of a panel (x0, z0, x1, z1).
STROKES = [
    [(0, .22, 1, .38), (.18, 0, .42, 1), (.95, .1, .55, 1), (0, .8, 1, .62)],
    [(0, .5, 1, .3), (.7, 0, .6, 1), (.05, 1, .45, 0), (0, .68, 1, .86)],
    [(0, .15, 1, .55), (.35, 0, .2, 1), (.6, 1, .9, 0), (0, .9, 1, .7)],
]


def lattice(m, s, z, w, h, out, seed):
    a, b = front(s - w / 2, out), front(s + w / 2, out)
    dx, dy = b[0] - a[0], b[1] - a[1]
    long = hypot(dx, dy)
    nx, ny = dy / long, -dx / long
    m.quad((*a, z), (*b, z), (*b, z + h), (*a, z + h), SCREEN)
    if not m.detail:
        return

    def at(f, g):
        return (a[0] + dx * f + nx * 0.05, a[1] + dy * f + ny * 0.05, z + h * g)

    r = 0.075
    for x0, z0, x1, z1 in STROKES[seed % 3]:
        if abs(x1 - x0) > abs(z1 - z0):
            k = r / h
            m.quad(at(x0, z0 - k), at(x1, z1 - k), at(x1, z1 + k), at(x0, z0 + k), BAR)
        else:
            if z0 > z1:
                x0, z0, x1, z1 = x1, z1, x0, z0
            k = r / w
            m.quad(at(x0 - k, z0), at(x0 + k, z0), at(x1 + k, z1), at(x1 - k, z1), BAR)
    for g in (0.03, 0.97):
        k = 0.03
        m.quad(at(0, g - k), at(1, g - k), at(1, g + k), at(0, g + k), BAR)


def screens(m):
    seed = 0
    low = [PIERS[i] + BAY * f for i in range(3) for f in (.175, .39, .61, .825)]
    low += [PIERS[0] - 2.5, PIERS[3] + 2.4]
    high = [PIERS[i] + BAY * f for i in range(3) for f in (.283, .5, .717)]
    for z in BANDS:
        for s in low:
            lattice(m, s, z + 0.1, 1.5, RISE - 0.2, 0.09, seed)
            seed += 1
    for z in BANDS[:2]:
        for s in high:
            lattice(m, s, z + RISE - 0.1, 1.5, RISE + 0.2, 0.12, seed)
            seed += 2
        for s in PIERS:
            lattice(m, s - 0.67, z + RISE - 0.1, 1.33, RISE + 0.2, 0.12, seed)
            lattice(m, s + 0.67, z + RISE - 0.1, 1.33, RISE + 0.2, 0.12, seed + 1)
            seed += 1


def openings(m):
    """Low strip windows sit in the lower recess, between the screens."""
    gaps = [PIERS[i] + BAY * f for i in range(3) for f in (.18, .392, .608, .82)]
    lights = {1, 6, 11}
    z = BANDS[0] + RISE + 0.12
    for i, s in enumerate(gaps):
        flat(m, s, z, 1.75, 1.05, -0.8, warm("9a8d78") if i in lights else DARK)
        if m.detail:
            flat(m, s, z, 0.07, 1.05, -0.76, WHITE)
    # A single lit room upstairs, otherwise blank wall as on the street.
    flat(m, gaps[8], z + 3.9, 1.2, 1.05, -0.8, warm("9a8d78"))


def street(m):
    """Shuttered ground floor beneath the long plain canopy."""
    # Lobby doors in the middle bay, dark shutters elsewhere.
    for i in range(3):
        for j in range(4):
            s = PIERS[i] + BAY * (j + 0.5) / 4
            door = i == 1 and j in (1, 2)
            flat(m, s, 0.15, 2.55, 3.1, -2.12 + swell(s) * -1,
                 warm("a08f74") if door else SHUTTER)
            if m.detail and not door:
                for k in range(1, 6):
                    flat(m, s, 0.15 + k * 0.52, 2.55, 0.05, -2.08 - swell(s), "6b6662")
            if m.detail and door:
                for d in (-1.27, 0, 1.27):
                    flat(m, s + d, 0.15, 0.09, 3.1, -2.07 - swell(s), SHADE)
    for s in [0.7, *PIERS, LENGTH - 0.7]:
        x, y = front(s, -0.55)
        m.box(x, y, 0, 0.75, 0.6, 4.05, WHITE, top=False, bottom=False)
    for s in (PIERS[0] + BAY / 2, PIERS[1] + BAY / 2, PIERS[2] + BAY / 2):
        x, y = front(s, -0.6)
        m.light(x, y, 3.6, 4.2, "ffcf94")


def wedge(m):
    """Foyer block between the bowed front and the auditorium."""
    recess = [front(s, -0.85) for s in S]
    rear = [hall(23.39, 1.2), hall(-17.42, 1.2), hall(-17.42, -2.62), hall(-20.91, -2.62)]
    m.prism(recess + rear, 4.0, 14.45, PLASTER, cap=DECK)
    base = [(X0 + 0.1, FRONT + 2.2), (X1 - 0.6, FRONT + 2.2)]
    m.prism(base + rear, 0, 4.0, "a8a197", cap=False)
    # Soffit over the recessed pavement front.
    m.quad((X0, FRONT + 2.3, 4.0), (X1, FRONT + 2.3, 4.0),
           (X1, FRONT + 0.5, 4.0), (X0, FRONT + 0.5, 4.0), SHADE)
    # Parapets on the two open sides.
    for a, b in ((recess[-1], rear[0]), (rear[3], recess[0])):
        w = m.wall(a, b)
        w.box(w.length / 2, 14.45, w.length, 0.24, TOP - 14.45, WHITE, out=-0.12)
    band(m, 4.0, 5.5, 0.35, -0.85, "dcd8d0")
    for z in BANDS:
        band(m, z, z + RISE, 0, -0.85, WHITE)
        if m.detail:
            for edge in (z, z + RISE - 0.1):
                band(m, edge, edge + 0.1, 0.14, 0, "f7f5ef")
    # Stepped parapet near the south end.
    a, b = PIERS[3] - 4.2, PIERS[3] + 1.3
    x, y = (front(a)[0] + front(b)[0]) / 2, FRONT + 0.33
    m.box(x, y, 14.6, b - a, 0.7, TOP + 1.25 - 14.6, WHITE)
    # North flank openings, seen from the side approach.
    w = m.wall(rear[3], recess[0])
    for z in (6.4, 10.3):
        for i in range(4):
            s = w.length * (i + 0.7) / 4.6
            lamp = (z, i) == (10.3, 2)
            w.panel(s, z, 1.6, 1.35, warm("9a8d78") if lamp else DARK, 0.05)
            if m.detail:
                w.box(s, z + 1.42, 2.0, 0.5, 0.1, WHITE, out=0.25)


def auditorium(m):
    """Plain rear hall with a low sheet roof. Its details are estimates."""
    u0, u1, v0, v1 = -17.42, 23.39, 1.2, 16.77
    eave, ridge = 12.7, 15.1
    ring = [hall(u0, v0), hall(u1, v0), hall(u1, v1), hall(u0, v1)]
    m.prism(ring, 0, eave, PLASTER, cap=False)
    mid = (v0 + v1) / 2
    r0, r1 = (*hall(u0 - 0.3, mid), ridge), (*hall(u1 + 0.3, mid), ridge)
    a, b = (*hall(u0 - 0.3, v0 - 0.02), eave), (*hall(u1 + 0.3, v0 - 0.02), eave)
    c, d = (*hall(u1 + 0.3, v1 + 0.5), eave - 0.1), (*hall(u0 - 0.3, v1 + 0.5), eave - 0.1)
    roof = standing_seam("8b9294")
    m.quad(a, b, r1, r0, roof)
    m.quad(c, d, r0, r1, roof)
    m.tri((*ring[1], eave), (*ring[2], eave), (*hall(u1, mid), ridge - 0.02), PLASTER)
    m.tri((*ring[3], eave), (*ring[0], eave), (*hall(u0, mid), ridge - 0.02), PLASTER)
    # Buttress piers and exit doors along the rear and south walls.
    for a, b, n in ((ring[2], ring[3], 7), (ring[1], ring[2], 3)):
        w = m.wall(a, b)
        for i in range(n + 1):
            w.box(0.3 + (w.length - 0.6) * i / n, 0, 0.55, 0.36, eave - 0.3, SHADE, out=0.18)
        for i in range(n):
            s = w.length * (i + 0.5) / n
            if i % 3 == 1:
                w.panel(s, 0.1, 1.8, 2.4, "5e4b42", 0.05)
                lamp = n == 7 and i == 4
                w.panel(s, 3.1, 1.3, 0.55, warm("9a8d78") if lamp else DARK, 0.05)
            if m.detail:
                w.panel(s, 9.9, 1.5, 0.7, "777a78", 0.05)
                for k in range(3):
                    w.panel(s, 10.0 + k * 0.21, 1.4, 0.07, "4e5253", 0.08)
    if m.detail:
        for i in range(4):
            u = u0 + 6 + i * 9.5
            x, y = hall(u, mid)
            m.column(x, y, ridge - 0.25, 0.42, 0.75, metal("a9afae"), 8)


def rooftop(m):
    """Open pavilion, tanks and cooling units above the parapet."""
    # The pavilion follows the hall axes and recedes from the skewed front.
    u0, u1, v0, v1 = -9.6, -3.4, -14.2, -1.8
    z, high, low = 14.45, 19.2, 18.0
    a = SKEW

    def block(u, v, zz, w, d, h, tint, top=None):
        m.box(*hall(u, v), zz, w, d, h, tint, a, top)

    for u in (u0, u1):
        block(u, v0, z, 0.75, 0.75, high - z, WHITE, False)
    block((u0 + u1) / 2, v0, high, u1 - u0 + 0.75, 0.85, 0.75, WHITE)
    for v in (-8, v1):
        block(u1, v, z, 0.6, 0.6, low - z + 0.1, WHITE, False)
    # Solid far side with a shallow store room.
    for u, turn in ((u0 - 0.14, 1), (u0 + 0.14, -1)):
        n, f = hall(u, v0 + 0.3), hall(u, v1)
        side = [(*f, z), (*n, z), (*n, high + 0.24), (*f, low + 0.36)]
        m.quad(*side[::turn], WHITE)
    block((u0 + u1) / 2, v1, z, u1 - u0, 0.28, low - z, PLASTER)
    p = [(*hall(u0 - 0.7, v0 + 0.3), high + 0.45), (*hall(u1 + 0.9, v0 + 0.3), high - 0.05),
         (*hall(u1 + 0.9, v1 + 0.5), low + 0.0), (*hall(u0 - 0.7, v1 + 0.5), low + 0.5)]
    m.quad(*p, standing_seam("7d878b"))
    q = [(x, y, h - 0.12) for x, y, h in p]
    m.quad(*q[::-1], "5b5148")
    for i in range(4):
        j = (i + 1) % 4
        m.quad(q[i], q[j], p[j], p[i], "c9c2b5")
    if m.detail:
        for i in range(1, 7):
            f = i / 7
            left = tuple(s + (t - s) * f for s, t in zip(q[0], q[3]))
            right = tuple(s + (t - s) * f for s, t in zip(q[1], q[2]))
            m.beam((*left[:2], left[2] - 0.06), (*right[:2], right[2] - 0.06), 0.06, "4a4340", 4)
    # Dish on the portal, kept simple at a distance.
    x, y = hall(u1 - 1.6, v0)
    m.column(x, y, high + 0.75, 0.05, 0.4, "77736e", 4, cap=False)
    m.column(x, y, high + 1.15, 0.12, 0.2, "dcdad4", 10 if m.detail else 6, upper=0.65)
    # Two black water tanks at the north end.
    n = 16 if m.detail else 8
    for s in (5.2, 7.6):
        x, y = front(s, -2.7)
        m.box(x, y, 14.45, 2.1, 2.1, 0.75, SHADE)
        m.column(x, y, 15.2, 1.05, 1.35, "27272a", n, cap=False)
        m.column(x, y, 16.55, 1.05, 0.3, "303034", n, upper=0.4)
        if m.detail:
            for k in range(3):
                m.column(x, y, 15.45 + k * 0.38, 1.09, 0.08, "3a3a3e", n)
    # Cooling units step along the south half, facing the road.
    for i, s in enumerate((30.6, 32.4, 34.2, 35.9)):
        x, y = front(s, -1.7 - swell(s))
        h = 1.6 if i == 3 else 0.85
        m.box(x, y, 14.45, 1.1, 0.5, 0.95, "77736e")
        m.box(x, y, 15.4, 1.05, 0.48, h, "d9d9d4")
        if m.detail:
            for k in range(2 if i == 3 else 1):
                c = (x - 0.12, y - 0.26, 15.82 + k * 0.78)
                pts = [(c[0] + 0.31 * cos(t * pi / 5), c[1], c[2] + 0.31 * sin(t * pi / 5))
                       for t in range(10)]
                for t in range(10):
                    m.tri(c, pts[t], pts[(t + 1) % 10], "3d4144")
    # Access hatch behind the stepped parapet.
    x, y = hall(16.5, -1.6)
    m.box(x, y, 14.45, 3.2, 2.6, 2.05, PLASTER, a, DECK)


def build(m):
    m.cap(LOT, 0.05, "aaa59c")
    wedge(m)
    auditorium(m)
    openings(m)
    screens(m)
    street(m)
    rooftop(m)
