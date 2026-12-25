"""Benaroya Hall, Seattle, 1998. LMN Architects.

The origin is on the Third Avenue wall line, at sidewalk level. Third Avenue is
on the negative Y side, University Street at negative X and Union Street at
positive X. The block falls about 7.5 m to Second Avenue. A lot is flat, so
everything here stands at the Third Avenue level and the terrace storey below
it is left out. Wall lines, roofs and canopies follow the 2021 federal lidar.
"""
from math import cos, hypot, pi, radians, sin

from art import ashlar, clear_glass, glass, metal, warm

SOUTH, NORTH = -52.0, 51.5         # ends of the Third Avenue wing
WING = 7.65                        # depth of that wing beside the court
EAST, WEST = 8.4, 57.0             # flanks of the main hall
FRONT, BACK = -21.8, 27.3          # its south shoulder and north wall
C, R = (-28.06, 32.77), 24.13      # rotunda roof
DRUM = 23.25                       # rotunda glass
RECITAL = 71.35                    # Second Avenue wall of the recital hall
GRADE = 0                          # Third Avenue sidewalk


def around(r, a, b, n):
    """Points on the rotunda. Zero degrees faces University Street."""
    out = []
    for i in range(n + 1):
        t = radians(a + (b - a) * i / n)
        out.append((C[0] - r * cos(t), C[1] - r * sin(t)))
    return out


OUTLINE = ([(SOUTH, 0), (NORTH, 0), (NORTH, RECITAL), (28.7, RECITAL), (28.7, 59.5), (17, WEST),
            (FRONT, WEST)] + around(R, -105, 70, 14) + [(-36, WING), (SOUTH, WING)])

PLACE = dict(
    name="Benaroya Hall",
    at=[-122.33659862, 47.60822578],
    angle=121.75,
    group="attraction",
    view=[-6, 34, 6, 18.05, 55, -35],
    anchor=[-8, 32.7, 25],
    detail=95,
    replace=[OUTLINE],
    lot=dict(ground=[[-54, -1.2], [52.7, -1.2], [52.7, 72.6], [-54, 72.6]], surface="plaza"),
)

STONE = ashlar("d6c4a1")
SMOOTH = "d2c09d"
CAP = "e0d2b6"
GRANITE = ashlar("8f8d88")
SHELL = metal("aaa69d")            # panels on the auditorium box
SEAM = "8b8881"
ROOF = "84847d"
LOWROOF = "8e8d86"
STEEL = metal("8f9594")
DARK = metal("4b5052")
PANE = glass("3a4b55")
SHADE = glass("2b3942")
LAMP = warm("4a4d49")              # the same glass by day, an occupied bay at night
SHOP = warm("56544c")
BULB = warm("f4e3bd")
SIGN = "262a2d"
VENT = metal("9a9c98")


def parapet(m, ring, roof, top, t=.34, tint=CAP):
    """A stone upstand with a level cap, open to the roof inside."""
    n = len(ring)
    inner = []
    for i in range(n):
        (ax, ay), (bx, by), (cx, cy) = ring[i - 1], ring[i], ring[(i + 1) % n]
        u = (bx - ax, by - ay)
        v = (cx - bx, cy - by)
        k, q = hypot(*u), hypot(*v)
        a, b = (-u[1] / k, u[0] / k), (-v[1] / q, v[0] / q)
        s = t / max(.35, 1 + a[0] * b[0] + a[1] * b[1])
        inner.append((bx + (a[0] + b[0]) * s, by + (a[1] + b[1]) * s))
    for i in range(n):
        j = (i + 1) % n
        m.quad((*ring[i], top), (*ring[j], top), (*inner[j], top), (*inner[i], top), tint)
        m.quad((*inner[j], roof), (*inner[i], roof), (*inner[i], top), (*inner[j], top), SMOOTH)
    return inner


def block(m, ring, low, roof, top, wall=STONE, cover=ROOF):
    m.sides(ring, low, ring, top, wall)
    m.cap(parapet(m, ring, roof, top), roof, cover)


def joints(m, w, rows, a=None, b=None, out=.02, tint="b7a585"):
    """Broad shadow joints in the stone. The material supplies the fine ones."""
    if m.detail:
        a, b = a or 0, b or w.length
        for z in rows:
            w.panel((a + b) / 2, z, b - a, .055, tint, out)


def glazing(m, w, s, z, width, h, across, up, tint, out=.05, bar=.07):
    w.panel(s, z, width, h, tint, out)
    if m.detail:
        for i in range(1, across):
            w.panel(s - width / 2 + width * i / across, z, bar, h, STEEL, out + .03)
        for i in range(1, up):
            w.panel(s, z + h * i / up, width, bar, STEEL, out + .035)


def third_avenue(m):
    """Eight bays of tall lobby glass over the shopfronts."""
    w = m.wall((SOUTH, 0), (NORTH, 0))
    pitch, start = 11.75, 4.75
    for i in range(8):
        s = start + pitch * (i + .5)
        for k in (-1, 0, 1):
            x = s + 3.42 * k
            # Tall lobby windows. A few bays are lit, unevenly.
            on = (i * 5 + k * 3 + 1) % 7 in (0, 3)
            glazing(m, w, x, 4.85, 3.06, 5.65, 2, 5, LAMP if on else PANE)
            shop = (i * 3 + k + 2) % 5 in (0, 2)
            door = k == 0
            glazing(m, w, x, .12 if door else .75, 3.0, 3.05 if door else 2.42, 4 if door else 2,
                    1, SHOP if shop else SHADE)
            if m.detail and door:
                w.panel(x, 2.5, 3.0, .12, STEEL, .1)
        for k in (-.5, .5):
            w.box(s + 3.42 * k, 4.6, .3, .42, 5.9, STEEL, .16)
        w.box(s, 10.5, 10.05, .24, .24, STEEL, .06)
        w.box(s, 4.5, 10.05, .24, .35, STEEL, .06)
        if m.detail:
            for k in (-1, 1):
                # Tie rods and their brackets carry the canopy from the piers.
                p = w.pt(s + k * 5.55, 10.2, .1)
                m.beam(p, w.pt(s + k * 5.55, 4.5, 2.05), .045, STEEL, 4)
                w.box(s + k * 5.55, 10.0, .42, .3, .42, DARK, .14)
    for i in range(9):
        s = start + pitch * i
        wide = 1.7 if 0 < i < 8 else 4.4
        s = s if 0 < i < 8 else (2.6 if i == 0 else w.length - 2.6)
        w.box(s, 0, wide, .22, .95, GRANITE, .1)
    joints(m, w, (11.35, 12.35), out=.03)
    canopy(m, w)
    for s in (3.05, w.length - 3.05):
        marquee(m, w, s)


def canopy(m, w):
    """A narrow glass and steel canopy, with a deeper one at each entrance."""
    length = w.length - 7.4
    mid = w.length / 2
    w.box(mid, 4.02, length, .24, .2, STEEL, 2.15)
    w.box(mid, 4.0, length, .16, .24, STEEL, .25)
    m.quad(w.pt(mid - length / 2, 4.2, .1), w.pt(mid - length / 2, 4.2, 2.1),
           w.pt(mid + length / 2, 4.2, 2.1), w.pt(mid + length / 2, 4.2, .1), clear_glass("a9bcc0"))
    if m.detail:
        n = 48
        for i in range(n + 1):
            w.box(mid - length / 2 + length * i / n, 4.03, .08, 1.95, .13, STEEL, 1.15)
    for a, b in ((-46.2, -29.2), (29.8, 43.6)):
        s, width = (a + b) / 2 - SOUTH, b - a
        w.box(s, 4.72, width, 1.75, .16, STEEL, 2.85, top="858a88")
        # The blank header stands where the hall's name is mounted.
        w.box(s, 4.25, width - .6, .14, .5, metal("a5a59f"), 2.35)
        for x in (-1, 1):
            w.box(s + x * (width / 2 - .5), 4.2, .26, 3.3, .3, STEEL, 1.75)
        if m.detail:
            for i in range(15):
                w.box(s - width / 2 + width * (i + .5) / 15, 4.62, .1, 1.7, .1, DARK, 2.85)
    for i in range(8):
        m.light(*w.pt(10.6 + 11.75 * i, 3.6, 1.2), 4.2, "ffcf94")


def marquee(m, w, s):
    """The leaning sign frame at each corner, left blank."""
    half = 1.75
    low, high = (.45, 5.3), (1.5, 11.1)
    def at(x, t, out=0.0):
        return w.pt(s + x, low[1] + (high[1] - low[1]) * t, low[0] + (high[0] - low[0]) * t + out)
    m.quad(at(-half, 0), at(half, 0), at(half, 1), at(-half, 1), SIGN)
    m.quad(at(half, 0, -.16), at(-half, 0, -.16), at(-half, 1, -.16), at(half, 1, -.16), STEEL)
    for x in (-half, half):
        m.beam(at(x, -.03), at(x, 1.03), .13, STEEL, 5 if m.detail else 4)
        for t in (.12, .9):
            z = low[1] + (high[1] - low[1]) * t
            m.beam(at(x, t), w.pt(s + x, z, 0), .07, STEEL, 4)
    for t in (0, 1):
        m.beam(at(-half, t), at(half, t), .11, STEEL, 4)
    for i in range(6):
        t = .1 + .16 * i
        m.beam(at(-half * .92, t, .1), at(half * .92, t, .1), .035, BULB, 3)
    w.box(s, 4.3, 3.7, .12, .72, metal("a5a59f"), .42)


def wing(m):
    """The Third Avenue lobby wing, its return to the court and Union Street."""
    ring = [(SOUTH, 0), (NORTH, 0), (NORTH, RECITAL), (28.7, RECITAL), (28.7, 59.5), (27.3, 59.9),
            (17, WEST), (17, 8.9), (-21.9, 8.9), (-21.9, WING), (SOUTH, WING)]
    low = GRADE
    m.sides(ring, low, ring, 13.22, STONE)
    m.cap(parapet(m, ring, 12.3, 13.22), 12.3, LOWROOF)
    third_avenue(m)
    # The University Street end has a tall window facing the steps.
    w = m.wall((SOUTH, WING), (SOUTH, 0))
    glazing(m, w, 3.8, 4.85, 4.3, 5.65, 3, 5, PANE)
    joints(m, w, (.1, 11.35), out=.03)
    # The court side, opposite the rotunda.
    w = m.wall((-24, WING), (SOUTH, WING))
    for i in range(3):
        glazing(m, w, 12.6 + 5.4 * i, 4.85, 4.3, 5.65, 3, 5, LAMP if i == 1 else PANE)
        glazing(m, w, 12.6 + 5.4 * i, .3, 4.3, 3.2, 3, 1, SHADE)
    # Union Street is mostly plain stone, with a few high windows.
    w = m.wall((NORTH, 0), (NORTH, RECITAL))
    joints(m, w, (4.4, 8.6), out=.03)
    glazing(m, w, 4.2, 4.85, 4.6, 5.65, 3, 5, PANE)
    for i, s in enumerate((17, 24, 31)):
        glazing(m, w, s, 5.4, 3.0, 2.0, 3, 2, LAMP if i == 1 else SHADE)


def recital(m):
    """The recital hall's raised roof and its Second Avenue front."""
    block(m, [(28.9, 15.1), (51.45, 15.1), (51.45, 50.1), (49.2, 50.1), (49.2, 65.25),
              (31, 65.25), (31, 50.1), (28.9, 50.1)], 12.3, 17.55, 18.2)
    w = m.wall((NORTH, RECITAL), (28.7, RECITAL))
    for i in range(3):
        s = 6.1 + 5.3 * i
        glazing(m, w, s, 1.6, 3.7, 8.2, 3, 6, LAMP if i == 2 else PANE)
        for k in (-1, 1):
            w.box(s + 2.1 * k, 1.2, .35, .3, 9.1, SMOOTH, .14)
    joints(m, w, (.4, 11.1), out=.03)
    w = m.wall((28.7, RECITAL), (28.7, 59.5))
    for i in range(2):
        glazing(m, w, 3.2 + 4.8 * i, 2.0, 3.8, 5.0, 3, 3, LAMP if i == 0 else PANE)
        glazing(m, w, 3.2 + 4.8 * i, 8.0, 3.8, 1.8, 3, 1, PANE)
    joints(m, w, (.4, 11.1), out=.03)
    # The equipment court is open to the sky behind its own stone screen.
    ring = [(31, EAST), (49.2, EAST), (49.2, 15.1), (31, 15.1)]
    m.sides(ring, 12.3, ring, 18.15, STONE)
    m.cap(parapet(m, ring, 12.32, 18.15), 12.32, "66675f")
    for x, y, a, b, h in ((43.7, 12.4, 3.6, 3.9, 4.9), (37.3, 12.4, 3.5, 3.9, 4.9), (40.5, 12.6, 2.2, 3.2, 1.9)):
        m.box(x, y, 12.33, a, b, h, VENT, bottom=False)
        if m.detail and h > 3:
            for k in (-.9, .9):
                m.column(x + k, y, 12.33 + h, .72, .25, DARK, 10)
    # Roof fan housing and small hatches, open-topped in the survey.
    m.box(33.3, 32.5, 17.5, 4.9, 4.8, 4.2, VENT, bottom=False)
    m.box(33.3, 32.5, 21.7, 4.2, 4.1, .06, DARK, bottom=False)
    m.box(40.2, 50.7, 17.5, 2.0, 2.1, 1.35, VENT, bottom=False)
    # The low link between the two halls.
    m.box(28.1, 32.6, 12.3, 1.8, 12.6, 4.5, SHELL, bottom=False, top=ROOF)


def flank(m, y, side):
    """The shoulders beside the auditorium. The south ends stand taller."""
    inner = 15.4 if side < 0 else 50.0
    a, b = (y, inner) if side < 0 else (inner, y)
    m.box((-9.5 + BACK) / 2, (a + b) / 2, GRADE, BACK + 9.5, b - a, 17.0 - GRADE, STONE, bottom=False, top=ROOF)
    block(m, [(FRONT, a), (-9.5, a), (-9.5, b), (FRONT, b)], GRADE, 17.15, 18.2)
    m.box((-9.5 + BACK) / 2, y - side * .14, 17.0, BACK + 9.5, .28, .22, CAP, bottom=False)


def second_avenue(m):
    w = m.wall((BACK, WEST), (FRONT, WEST))
    joints(m, w, (.4, 4.4, 8.4, 12.4, 15.4), out=.03)
    # Four slots light the stair. The stacked bay marks the lobby end.
    for i in range(4):
        w.panel(13.2 + 1.35 * i, 9.2, .62, 4.9, LAMP if i == 2 else SHADE, .05)
    for i in range(3):
        z = 1.7 + 4.75 * i
        w.box(42.2, z, 4.1, .16, 3.8, SMOOTH, .05)
        glazing(m, w, 42.2, z + .35, 3.2, 3.1, 2, 2, LAMP if i == 1 else PANE, .15)
        w.panel(47.6, z + .9, .75, 1.5, LAMP if i == 0 else SHADE, .05)
    # Shoulder wall facing the rotunda roof.
    m.wall((FRONT, WEST), (FRONT, 50)).panel(3.5, 17.2, 6.6, .5, SMOOTH, .02)


def auditorium(m):
    """A panelled box whose roof climbs toward University Street."""
    lo, hi = 15.4, 50.0
    south, z0, z1 = -29.25, 24.65, 17.9
    m.quad((south, hi, 17), (south, lo, 17), (south, lo, 25.2), (south, hi, 25.2), SHELL)
    m.quad((south, lo, 25.2), (south + .4, lo, 25.2), (south + .4, hi, 25.2), (south, hi, 25.2), SEAM)
    m.quad((south + .4, lo, z0), (south + .4, hi, z0), (south + .4, hi, 25.2), (south + .4, lo, 25.2), SEAM)
    m.quad((south + .4, lo, z0), (BACK, lo, z1), (BACK, hi, z1), (south + .4, hi, z0), ROOF)
    for y, side in ((lo, -1), (hi, 1)):
        p = [(south, y, 17), (BACK, y, 17), (BACK, y, z1 + .35), (south, y, 25.2)]
        m.quad(*(p if side < 0 else p[::-1]), SHELL)
        q = [(south + .4, y, z0), (BACK, y, z1), (BACK, y, z1 + .35), (south + .4, y, 25.12)]
        inner = [(a, b - side * .3, c) for a, b, c in q]
        m.quad(*(inner[::-1] if side < 0 else inner), SEAM)
        t = [(south, y, 25.2), (BACK, y, z1 + .35), (BACK, y - side * .3, z1 + .35), (south, y - side * .3, 25.2)]
        m.quad(*(t if side < 0 else t[::-1]), SEAM)
    m.quad((BACK, lo, 12.3), (BACK, hi, 12.3), (BACK, hi, z1 + .35), (BACK, lo, z1 + .35), SHELL)
    if not m.detail:
        return
    w = m.wall((south, hi), (south, lo))
    for i in range(1, 10):
        w.panel(w.length * i / 10, 17.1, .06, 8.05, SEAM, .02)
    w.panel(w.length / 2, 21.1, w.length, .06, SEAM, .022)
    for a, b in (((south, lo), (BACK, lo)), ((BACK, hi), (south, hi))):
        w = m.wall(a, b)
        for i in range(1, 15):
            s = w.length * i / 15
            x = s if a[0] < b[0] else w.length - s
            top = 25.2 + (z1 + .35 - 25.2) * x / w.length
            w.panel(s, 17.05, .06, top - 17.1, SEAM, .02)


def rotunda(m):
    """The glass lobby. Heavy columns divide it into thirteen bays."""
    bays, spread = 13, 105.6
    step = 2 * spread / bays
    k = 3 if m.detail else 2
    n = bays * k
    ring = around(DRUM, -spread, spread, n)
    roof = around(R, -108, 108, 52 if m.detail else 26)

    def strip(path, z, top, tint):
        for a, b in zip(path, path[1:]):
            m.quad((*a, z), (*b, z), (*b, top), (*a, top), tint)

    def hoop(r0, r1, z, top, tint):
        """A ring that stands proud of the glass, with its top and soffit."""
        a, b = around(r0, -spread, spread, n), around(r1, -spread, spread, n)
        strip(b, z, top, tint)
        for i in range(n):
            m.quad((*a[i + 1], top), (*a[i], top), (*b[i], top), (*b[i + 1], top), tint)
            m.quad((*b[i + 1], z), (*b[i], z), (*a[i], z), (*a[i + 1], z), tint)

    hoop(DRUM - .1, DRUM + .5, 0, .35, GRANITE)
    for i in range(n):
        bay, part = divmod(i, k)
        a, b = ring[i], ring[i + 1]
        # Balconies behind the glass. Rooms vary by bay and by level.
        for level, (z, top) in enumerate(((.35, 2.95), (4.15, 7.75), (7.75, 11.45), (11.45, 14.7), (14.7, 16.72))):
            on = (bay * 5 + level * 3) % 7 in ((0, 2, 5) if 0 < level < 4 else (1, 4))
            tint = LAMP if on else (SHADE if level in (0, 4) else PANE)
            m.quad((*a, z), (*b, z), (*b, top), (*a, top), tint)
    hoop(DRUM - .1, DRUM + .3, 2.95, 4.15, SMOOTH)
    if m.detail:
        hoop(DRUM - .1, DRUM + .16, 14.6, 14.78, STEEL)
        for z in (1.65, 5.35, 6.55, 7.75, 8.98, 10.21, 11.45, 12.5, 13.55, 15.7):
            strip(around(DRUM + .05, -spread, spread, n), z - .035, z + .035, STEEL)
        for i in range(bays * 5 + 1):
            if i % 5:
                t = -spread + step * i / 5
                a, b = around(DRUM + .06, t - .085, t + .085, 1)
                for z, top in ((.35, 2.95), (4.15, 16.72)):
                    m.quad((*a, z), (*b, z), (*b, top), (*a, top), STEEL)
    for i in range(bays + 1):
        x, y = around(DRUM + .42, -spread + step * i, 0, 1)[0]
        m.column(x, y, 0, .34, 16.72, DARK, 8 if m.detail else 5, cap=False)
    # A thin projecting roof, a little higher at the rim.
    strip(roof, 16.72, 17.27, metal("b3b0a6"))
    soffit = around(DRUM - .3, -108, 108, len(roof) - 1)
    rim = around(R - .4, -108, 108, len(roof) - 1)
    for i in range(len(roof) - 1):
        m.quad((*roof[i + 1], 16.72), (*roof[i], 16.72), (*soffit[i], 16.72), (*soffit[i + 1], 16.72), "c8c1b1")
        m.quad((*roof[i], 17.27), (*roof[i + 1], 17.27), (*rim[i + 1], 17.05), (*rim[i], 17.05), "a3a197")
    m.cap(rim, 17.05, ROOF)
    # Smoke vents and small equipment behind the parapet of the box.
    for y0, a, d, h in ((42.0, 5.6, 4.5, 4.4), (23.2, 5.6, 4.5, 4.4), (32.6, 9.6, 3.1, 1.75)):
        m.box(south_of_box(d), y0, 17.0, d, a, h, VENT, bottom=False)
        if m.detail and h > 3:
            m.box(south_of_box(d), y0, 17.0 + h, d - .6, a - .6, .05, DARK, bottom=False)
    for y0 in (37.4, 28.5):
        m.box(-34.8, y0, 17.05, 2.4, 2.1, 1.1, VENT, bottom=False)


def south_of_box(depth):
    return -29.3 - depth / 2


# Crown peaks in the Second Avenue garden, from the survey: X, Y and the height
# above Third Avenue. Only the part above that level is drawn.
GARDEN = [(-49.6, 52.2, 2.9), (-37.6, 70.0, 5.8), (-32.8, 67.8, 7.5), (-21.6, 65.8, 6.1),
          (-12.8, 65.4, 3.6), (-5.6, 64.0, 5.0), (0, 63.9, 7.2), (5.6, 63.0, 8.4),
          (8.4, 69.4, 4.3), (13.6, 67.6, 4.3), (21.2, 68.6, 5.6), (22.4, 62.8, 9.2)]


def garden(m):
    for x, y, top in GARDEN:
        m.tree(x, y, 0, top, "maple")


def build(m):
    wing(m)
    recital(m)
    flank(m, EAST, -1)
    flank(m, WEST, 1)
    second_avenue(m)
    auditorium(m)
    rotunda(m)
    garden(m)
