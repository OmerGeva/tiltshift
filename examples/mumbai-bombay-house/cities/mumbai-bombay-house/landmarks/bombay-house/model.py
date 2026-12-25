"""Bombay House, 24 Homi Mody Street, Fort, Mumbai (George Wittet, 1924).

The long front on Homi Mody Street is on the negative Y side. Plan extents and
angle follow one machine-inferred footprint. Heights and openings are judged by
eye from photographs. Sign lettering is left out.
"""
from math import cos, pi, sin

from art import (clay, glass, leaf, metal, pavers,
                 turf, warm)

PLACE = dict(
    name="Bombay House",
    at=[72.83274345, 18.93163359],
    angle=-9.33,
    group="attraction",
    view=[0, -3, 10.5, 18.75, 60, 24],
    detail=60,
    replace=[[[-37.2, -8], [-32.6, -12.65], [31.2, -12.65], [37.2, -6.6],
              [37.2, 12.65], [-37.2, 12.65]]],
    lot=dict(ground=[[-38.3, -13.7], [-2.7, -13.7], [-2.7, -15.4], [1.5, -15.4], [1.5, -13.7],
                     [38.3, -13.7], [38.3, 12.9], [-38.3, 12.9]], surface="plaza"),
)

STONE = "b99b76"
PALE = "c9ae89"                   # dressed sills, hoods and balconies
JOINT = "8d7254"
RECESS = "a98b68"
FRAME = "ece6d8"
PANE = glass("4d5d66")
ROOM = warm("4d5d66")             # the same glass by day, occupied at night
FAN = warm("77624a")
TIMBER = "74482c"
DECK = "8f8a80"
ROOF = clay("83736a")
PLASTER = "c3b7a2"
SLAB = "9d968a"
IRON = metal("33342f")
BRONZE = "a8834f"

HX, HY = 37.32, 12.74             # half of the footprint
RW, RE = 4.6, 6.0                 # radii of the two street corners
BAND, CORNICE, TOP = 6.5, 18.55, 19.6
DOOR = -.7                        # middle of the straight south front

# Sill height, height and width of the windows on each floor.
FLOORS = [(2.3, 2.95, 1.4), (7.6, 2.5, 1.32), (11.7, 2.45, 1.32), (15.6, 2.15, 1.32)]


def outline(d=0, west=4, east=5):
    """Footprint grown by d. The two south corners are quarter circles."""
    ring = []
    for i in range(west + 1):
        a = pi + pi / 2 * i / west
        ring.append((-HX + RW + (RW + d) * cos(a), -HY + RW + (RW + d) * sin(a)))
    for i in range(east + 1):
        a = 1.5 * pi + pi / 2 * i / east
        ring.append((HX - RE + (RE + d) * cos(a), -HY + RE + (RE + d) * sin(a)))
    return ring + [(HX + d, HY + d), (-HX - d, HY + d)]


def ring_of(m, d=0):
    return outline(d, 8, 10) if m.detail else outline(d)


def occupied(face, bay, floor):
    return (face * 31 + bay * 17 + floor * 23 + bay * floor * 7) % 11 in (1, 4, 8)


def window(m, w, s, floor, lit, dress=True):
    z, h, width = FLOORS[floor]
    w.panel(s, z - .06, width + .12, h + .12, FRAME, .09)
    w.panel(s, z, width - .1, h, ROOM if lit else PANE, .14)
    if not m.detail:
        return
    for i in (1, 2, 3):
        w.panel(s - width / 2 + width * i / 4, z, .1 if i == 2 else .045, h, FRAME, .18)
    w.panel(s, z + h * .66, width - .1, .1, FRAME, .185)
    for k in (.22, .44, .83):
        w.panel(s, z + h * k, width - .1, .045, FRAME, .185)
    if dress:
        w.box(s, z - .24, width + .5, .34, .18, PALE)


def bay(m, w, s, face, number, kind="plain", ground=True):
    """One column of windows, with the dressed stone that belongs to it."""
    if m.detail:
        w.panel(s, 6.95, 1.95, 7.75, RECESS, .035)
    for floor in range(4):
        if floor or ground:
            window(m, w, s, floor, occupied(face, number, floor))
    if m.detail:
        w.panel(s, .45, 1.35, .75, "4a4238", .2)            # basement grilles
        for i in range(5):
            w.panel(s - .5 + i * .25, .45, .05, .75, "cfc8ba", .23)
        w.panel(s, 10.55, 1.5, .85, PALE, .07)                # fluted panel
        for i in range(6):
            w.panel(s - .6 + i * .24, 10.65, .09, .65, JOINT, .1)
        if ground:
            w.box(s, 5.45, .42, .4, .85, PALE)
    if kind == "plain":
        if m.detail:                                          # eared surround
            for side in (-1, 1):
                w.panel(s + side * .87, 12.6, .22, 1.65, PALE, .08)
            w.box(s, 14.2, 2.0, .24, .24, PALE)
            w.box(s, 14.2, .4, .5, .55, PALE)
        return
    # Hood on consoles over the second floor, and a balcony over the ground floor.
    w.box(s, 14.62, 2.7, 1.5, .3, PALE)
    if m.detail:
        w.box(s, 14.42, 2.4, 1.1, .2, PALE)
        for side in (-1, 1):
            w.box(s + side * .98, 13.6, .3, .8, .82, PALE)
            w.panel(s + side * .98, 7.3, .3, 6.3, PALE, .06)
            w.box(s + side * 1.25, 5.0, .34, .9, 1.45, PALE)
            w.box(s + side * 1.25, 5.75, .34, 1.7, .7, PALE)
    w.box(s, 6.45, 3.4, 2.3, .3, PALE)
    for side in (-1, 1):
        w.box(s + side * 1.58, 6.75, .24, .24, .85, PALE, out=1.0)
        w.box(s + side * 1.58, 7.5, .18, 1.1, .14, PALE, out=.5)
    w.box(s, 7.5, 3.4, .26, .16, PALE, out=1.0)
    if m.detail:
        for i in range(9):
            w.box(s - 1.28 + i * .32, 6.75, .13, .13, .75, PALE, out=1.0, top=False)
    else:
        w.panel(s, 6.75, 2.9, .75, RECESS, 1.0)


def rustic(m, w, a, b, out=.14):
    """A shallow pier with sunk joints, from the band to the cornice."""
    s, width = (a + b) / 2, b - a
    w.box(s, BAND, width, 2 * out, CORNICE - BAND, STONE, top=False)
    if m.detail:
        for i in range(20):
            w.panel(s, 7.35 + i * .54, width, .07, JOINT, out + .03)


def rust_window(m, w, s, face, number):
    for floor in range(4):
        window(m, w if not floor else Raised(w), s, floor, occupied(face, number, floor), False)
    if m.detail:
        w.panel(s, .45, 1.35, .75, "4a4238", .2)


class Raised:
    """The same wall, seen from the face of a rusticated pier."""
    def __init__(self, wall, by=.14):
        self.wall, self.by = wall, by

    def panel(self, s, z, w, h, tint, out=.035):
        self.wall.panel(s, z, w, h, tint, out + self.by)


def canopy(m, w, s, width=2.9, depth=2.3, spring=3.75):
    """Barrel-vaulted porch, its fanlight and the doors behind it."""
    n = 14 if m.detail else 6
    r = width / 2
    w.panel(s, .06, width - .5, spring - .1, "2f2822", .2)
    w.panel(s, .06, width - 1.0, 2.75, TIMBER, .24)
    w.panel(s, 2.95, width - 1.0, .62, FAN, .24)
    arc = [(s + r * cos(pi * i / n), spring + r * sin(pi * i / n)) for i in range(n + 1)]
    for (a, za), (b, zb) in zip(arc, arc[1:]):
        m.quad(w.pt(a, za, depth), w.pt(a, za, 0), w.pt(b, zb, 0), w.pt(b, zb, depth), BRONZE)
        m.tri(w.pt(s, spring, depth), w.pt(a, za, depth), w.pt(b, zb, depth), BRONZE)
        k = .84
        p, q = [(s + (u - s) * k, spring + .06 + (v - spring) * k) for u, v in ((a, za), (b, zb))]
        m.tri(w.pt(s, spring + .06, depth + .04), w.pt(*p, depth + .04), w.pt(*q, depth + .04), FAN)
    if m.detail:
        for i in range(1, 8):
            a = pi * i / 8
            m.beam(w.pt(s + .3 * cos(a), spring + .06 + .3 * sin(a), depth + .06),
                   w.pt(s + r * .84 * cos(a), spring + .06 + r * .84 * sin(a), depth + .06), .03, IRON, 3)
    # Soffit, eaves and slim posts.
    m.quad(w.pt(s - r, spring, 0), w.pt(s + r, spring, 0), w.pt(s + r, spring, depth), w.pt(s - r, spring, depth), PALE)
    w.box(s, spring - .2, width + .1, .16, .22, BRONZE, out=depth)
    for side in (-1, 1):
        w.box(s + side * r, spring - .2, .14, depth, .22, BRONZE, out=depth / 2)
        w.box(s + side * (r - .08), 0, .16, .16, spring - .2, BRONZE, out=depth - .1, top=False)
    m.light(*w.xy(s, depth * .6), 3.3, 5, "ffc27a")


def entrance(m, w, s, face, number, grand=False):
    bay(m, w, s, face, number, "balcony" if grand else "hood", ground=False)
    canopy(m, w, s, 3.1 if grand else 2.7, 2.5 if grand else 2.1)
    if grand and m.detail:                                    # wall lanterns
        for side in (-1, 1):
            w.box(s + side * 1.95, 2.5, .22, .3, .7, warm("e8c890"))


def shell(m):
    ring = ring_of(m)
    m.prism(ring, 0, TOP - .3, STONE, cap=False)
    m.prism(ring_of(m, .16), 0, 1.7, STONE)
    m.prism(ring_of(m, .22), BAND - .3, BAND + .25, PALE, bottom=True)
    m.prism(ring_of(m, .28), CORNICE - .35, CORNICE, PALE, cap=False, bottom=True)
    # The cornice is open in the middle, where the roof deck sits a little lower.
    outer, inner = ring_of(m, .95), ring_of(m, -.35)
    m.sides(outer, CORNICE + .3, outer, TOP, PALE)
    m.sides(ring_of(m, .3), CORNICE, outer, CORNICE + .3, RECESS)
    m.cap(outer, TOP, PALE, [inner])
    m.sides(inner[::-1], TOP - .3, inner[::-1], TOP, PALE)
    m.cap(inner, TOP - .3, DECK)
    if m.detail:                                              # modillions
        def row(w, n):
            for i in range(n):
                w.box(w.length * (i + .5) / n, CORNICE - .05, .34, .62, .3, PALE, out=.5, top=False)
        row(m.wall((-HX + RW, -HY), (HX - RE, -HY)), 62)
        row(m.wall((HX, -HY + RE), (HX, HY)), 19)
        row(m.wall((-HX, HY), (-HX, -HY + RW)), 20)
        for r, x, start, n in ((RW, -HX + RW, pi, 7), (RE, HX - RE, 1.5 * pi, 9)):
            for i in range(n):
                a = start + pi / 2 * (i + .5) / n
                m.box(x + (r + .5) * cos(a), -HY + r + (r + .5) * sin(a), CORNICE - .05,
                      .62, .34, .3, PALE, a, top=False)
        # Channelled ground floor, drawn behind every window surround.
        base = outline(.03, 8, 10)
        for i in range(9):
            z = 2.05 + i * .47
            m.sides(base[:-1], z, base[:-1], z + .08, JOINT)


def corners(m):
    def bow(r, x, a, number):
        cx, cy = x + (r + .1) * cos(a), -HY + r + (r + .1) * sin(a)
        dx, dy = -sin(a) * 1.5, cos(a) * 1.5
        w = m.wall((cx - dx, cy - dy), (cx + dx, cy + dy))
        bay(m, w, 1.5, 5, number)
    bow(RW, -HX + RW, 1.25 * pi, 0)
    bow(RE, HX - RE, 1.5 * pi + pi * .13, 1)
    bow(RE, HX - RE, 1.5 * pi + pi * .37, 2)


def south(m):
    w = m.wall((-HX, -HY), (HX, -HY))
    mid = HX + DOOR
    for side in (-1, 1):
        rustic(m, w, *sorted((mid + side * 3.95, mid + side * 5.35)))
        rustic(m, w, *sorted((mid + side * 27.0, mid + side * 32.0)))
        rust_window(m, w, mid + side * 29.4, 0, 20 + side)
        bay(m, w, mid + side * 2.8, 0, 10 + side)
        for i in range(8):
            bay(m, w, mid + side * (6.55 + 2.7 * i), 0, 10 + side * (2 + i),
                "balcony" if i in (2, 5) else "plain")
    entrance(m, w, mid, 0, 10, True)


def ends(m):
    w = m.wall((HX, -HY), (HX, HY))                           # east
    rustic(m, w, RE + .1, 8.4)
    for i, y in enumerate((9.7, 12.4, 17.7, 20.4)):
        bay(m, w, y, 1, i)
    entrance(m, w, 15.05, 1, 5)
    rustic(m, w, 21.7, 25.35)
    rust_window(m, w, 23.5, 1, 6)
    w = m.wall((-HX, HY), (-HX, -HY))                         # west
    end = 2 * HY
    rustic(m, w, end - 8.6, end - RW - .1)
    for i, y in enumerate((10.3, 16.7)):
        bay(m, w, end - y, 2, i)
    entrance(m, w, end - 13.5, 2, 3)
    rustic(m, w, .1, end - 18.4)
    rust_window(m, w, 3.6, 2, 5)


def north(m):
    w = m.wall((HX, HY), (-HX, HY))
    for i in range(22):
        for floor in range(4):
            window(m, w, 3.0 + i * 3.27, floor, occupied(3, i, floor))


def attic(m, x0, x1, front, number):
    """Set-back fourth floor under a low pitched roof."""
    back, eave, ridge, mid = 11.3, 22.15, 24.3, .5
    base = TOP - .3
    m.prism([(x0, front), (x1, front), (x1, back), (x0, back)], base, eave, PLASTER, cap=False)
    slope = [(front - .7, eave - .05), (mid, ridge), (back + .7, eave - .05)]
    for (a, za), (b, zb) in zip(slope, slope[1:]):
        m.quad((x0 - .3, a, za + .2), (x1 + .3, a, za + .2), (x1 + .3, b, zb + .2), (x0 - .3, b, zb + .2), ROOF)
        m.quad((x0 - .3, b, zb), (x1 + .3, b, zb), (x1 + .3, a, za), (x0 - .3, a, za), SLAB)
        for x, flip in ((x0 - .3, False), (x1 + .3, True)):
            q = [(x, a, za), (x, a, za + .2), (x, b, zb + .2), (x, b, zb)]
            m.quad(*(q[::-1] if flip else q), FRAME)
    for y, flip in ((front - .7, False), (back + .7, True)):
        q = [(x0 - .3, y, eave - .05), (x1 + .3, y, eave - .05), (x1 + .3, y, eave + .15), (x0 - .3, y, eave + .15)]
        m.quad(*(q[::-1] if flip else q), FRAME)
    for x, flip in ((x0, True), (x1, False)):
        t = [(x, front, eave), (x, back, eave), (x, mid, ridge)]
        m.tri(*(t[::-1] if flip else t), PLASTER)
    for w, k in ((m.wall((x0, front), (x1, front)), 0), (m.wall((x1, back), (x0, back)), 7)):
        n = round(w.length / 2.9)
        for i in range(n):
            s = w.length * (i + .5) / n
            w.panel(s, base + .85, 2.35, 1.5, FRAME, .04)
            w.panel(s, base + .93, 2.2, 1.34, ROOM if (i * 5 + k + number) % 7 in (1, 3) else PANE, .08)
            if m.detail:
                for t in (-.37, .37):
                    w.panel(s + t, base + .93, .06, 1.34, FRAME, .11)


def roof(m):
    base = TOP - .3
    attic(m, -32.4, DOOR - 4.6, -10.9, 0)
    attic(m, DOOR - 4.0, 31.6, -7.2, 3)
    # Landscaped terrace behind a timber trellis.
    x0, x1 = DOOR - 4.2, 30.6
    m.quad((x0 + .3, -11.1, base + .1), (x1, -11.1, base + .1), (x1, -8.4, base + .1), (x0 + .3, -8.4, base + .1),
           turf("6c8a4b"))
    w = m.wall((x0, -11.95), (x1, -11.95))
    n = 16
    step = w.length / n
    if m.detail:
        for i in range(n + 1):
            w.box(i * step, TOP, .13, .13, 1.55, FRAME)
        for z in (TOP + .1, TOP + 1.42):
            w.box(w.length / 2, z, w.length, .07, .09, FRAME)
        for i in range(n):
            for j in range(6):
                a = i * step + step * j / 6
                b = a + step / 6
                for u, v in ((a, b), (b, a)):
                    for lo, hi in ((.19, .8), (.8, 1.42)):
                        p = [w.pt(u - .04, TOP + lo), w.pt(u + .04, TOP + lo), w.pt(v + .04, TOP + hi), w.pt(v - .04, TOP + hi)]
                        m.quad(*p, FRAME)
        for i in range(16):
            w.box(1.1 + i * step, base + .1, 1.7, .6, .75, leaf("577a43"), out=-.6)
    else:
        w.box(w.length / 2, TOP, w.length, .1, 1.55, "bfb39d")
    # Stone attic over the west door, with its plain roundel.
    m.box(-HX + 1.6, .75, base, 3.0, 5.2, 3.3, STONE)
    m.box(-HX + 1.6, .75, base + 3.3, 3.4, 5.6, .28, PALE)
    w = m.wall((-HX + .1, 3.35), (-HX + .1, -1.85))
    w.panel(2.6, base + 1.95, 2.3, .5, PANE, .06)
    w.box(2.6, base + 2.5, 2.7, .8, .14, PALE)
    if m.detail:
        c = [w.pt(2.6 + .62 * cos(pi * i / 8), base + 1.05 + .62 * sin(pi * i / 8), .08) for i in range(16)]
        for i in range(1, 15):
            m.tri(c[0], c[i], c[i + 1], PALE)
    # Stair and lift tower in two stages, and the tank room north of it.
    m.box(-28.6, 2.6, base, 6.4, 6.6, 6.7, PLASTER)
    m.box(-28.6, 2.6, base + 6.7, 7.3, 7.5, .3, SLAB)
    m.box(-28.2, 2.6, base + 7.0, 5.0, 5.2, 2.3, PLASTER)
    m.box(-28.2, 2.6, base + 9.3, 6.5, 6.7, .3, SLAB)
    m.box(-30.7, 8.7, base, 5.4, 5.0, 5.0, PLASTER, top=SLAB)
    w = m.wall((-30.7, 5.2), (-30.7, 0))
    w.panel(2.6, base + 7.7, 1.7, .9, PANE, .05)


def build(m):
    m.quad((-38.3, -13.7, .05), (38.3, -13.7, .05), (38.3, 12.9, .05), (-38.3, 12.9, .05), pavers("a79c8c"))
    shell(m)
    corners(m)
    south(m)
    ends(m)
    north(m)
    roof(m)
