"""One Churchill Place, Canary Wharf, 2004.

Local +X runs along the north and south fronts, +Y up the long side walls.
The footprint is the generalized OS rectangle. Height is the published 156 m.
Floor levels, bay sizes, recess depths and the roof layout are estimates.
"""
from art import ashlar, glass, lit, metal, turf, warm, window

W, D = 32.8, 35.85                # half width and half depth
NX, NY = W - 5.2, D - 5.2         # stepped north corners
STEP = 2.6
AT, AD = 12.4, 3.0                # half width and depth of the south atrium slot
PT, PD = 9.6, 1.5                 # the flush glass panel on the north front
SOFFIT, BAND, FIRST, CROWN, DECK, TOP = 6.5, 28.5, 30.0, 140.5, 151.5, 156.0
LOW = 153.0                       # top of the two recessed centre bays
FLOORS = 25
RISE = (CROWN - FIRST) / FLOORS

PLACE = dict(
    name="One Churchill Place",
    at=[-0.0143422, 51.5051578],
    angle=-10.08,
    group="attraction",
    view=[0, 0, 74, 16.75, 58, 28],
    detail=52,
    replace=[[[-W, -D], [W, -D], [W, D], [-W, D]]],
    lot=dict(ground=[-W - 1, -D - 1, W + 1, D + 1], surface="plaza"),
)

PANE = glass("41616c")
DIM = glass("36505b")
SPANDREL = metal("a3b6b4")
PALE = glass("8fb0b0")            # opaque crown glass
ATRIUM = glass("557f8f")
STEEL = metal("c3cccd")
BRONZE = metal("77736f")
LOUVRE = metal("4b4f53")
FRAME = metal("565a5f")
STONE = ashlar("d5ccbb")
ROOM = warm("41616c")
WHITE = window("6b848a")
ROOF = "8b9190"
PLANT = metal("9aa2a4")

RING = [(-W, -D), (-AT, -D), (-AT, -D + AD), (AT, -D + AD), (AT, -D), (W, -D),
        (W, NY), (W - STEP, NY), (W - STEP, NY + STEP), (NX, NY + STEP), (NX, D),
        (PT, D), (PT, D - PD), (-PT, D - PD), (-PT, D),
        (-NX, D), (-NX, NY + STEP), (-W + STEP, NY + STEP), (-W + STEP, NY), (-W, NY)]
KIND = ["south", "reveal", "atrium", "reveal", "south",
        "side", "notch", "notch", "notch", "notch",
        "north", "reveal", "panel", "reveal", "north",
        "notch", "notch", "notch", "notch", "side"]


def noise(*key):
    """A repeatable value from 0 to 1 for the occupied rooms."""
    v = 17
    for k in key:
        v = (v * 7919 + k * 104729 + 1299709) % 1000003
    return v / 1000003


def inset(t):
    """Move every wall of the square-cornered ring inward by t."""
    out = []
    n = len(RING)
    for i, (x, y) in enumerate(RING):
        (a, b), (c, d) = RING[i - 1], RING[(i + 1) % n]
        ux, uy = (x > a) - (x < a), (y > b) - (y < b)
        vx, vy = (c > x) - (c < x), (d > y) - (d < y)
        out.append((x - (uy + vy) * t, y + (ux + vx) * t))
    return out


def rooms(w, side, first, last, base, rise, height, share):
    """Individual lit rooms. The same ones burn at both detail levels."""
    n = max(1, round(w.length / 4.5))
    bay = w.length / n
    for f in range(first, last):
        busy = share * (1.75 if noise(side, f // 2, 5) > .62 else .62)
        for i in range(n):
            if noise(side, f, i) < busy:
                w.panel((i + .5) * bay, base + f * rise, bay - .75, height,
                        WHITE if noise(side, i, f, 3) > .55 else ROOM, .05)


def storeys(m, w, kind):
    """Glass and spandrel courses, each a face of its own."""
    def course(z0, z1, tint):
        w.panel(w.length / 2, z0, w.length, z1 - z0, tint, 0)
    low = (BAND - SOFFIT) / 4
    if not m.detail:
        # The same courses from a distance, laid over one sheet of glass.
        course(SOFFIT, CROWN, PANE)
        for z in [SOFFIT + i * low for i in range(4)] + [FIRST + f * RISE for f in range(FLOORS)]:
            w.panel(w.length / 2, z, w.length, 1.45, SPANDREL, .05)
        w.panel(w.length / 2, BAND, w.length, FIRST - BAND,
                LOUVRE if kind in ("side", "panel") else SPANDREL, .05)
    for i in range(4 if m.detail else 0):
        z = SOFFIT + i * low
        course(z, z + 1.45, SPANDREL)
        course(z + 1.45, z + low, PANE)
    if m.detail:
        course(BAND, FIRST, LOUVRE if kind in ("side", "panel") else SPANDREL)
    for f in range(FLOORS if m.detail else 0):
        z = FIRST + f * RISE
        course(z, z + 1.45, SPANDREL)
        course(z + 1.45, z + RISE, PANE)
    if kind in ("side", "notch"):
        course(CROWN, CROWN + 2.4, DIM)
        course(CROWN + 2.4, 149.5, PANE)
        course(149.5, TOP, PALE)
    elif kind == "panel":
        course(CROWN, LOW, PALE)
    else:
        course(CROWN, CROWN + 1.4, SPANDREL)
        course(CROWN + 1.4, 145.2, PANE)
        course(145.2, TOP, PALE)


def side_wall(m, w, side):
    """The broad east and west fronts, with the open rail screen at the top."""
    rooms(w, side, 0, FLOORS, FIRST + 1.5, RISE, RISE - 1.6, .27)
    rooms(w, side + 20, 0, 4, SOFFIT + 1.5, 5.5, 3.8, .2)
    mid = w.length / 2
    for i in range(5 if m.detail else 3):
        z = 143.2 + i * (1.45 if m.detail else 2.9)
        w.box(mid, z, w.length, .5, .32, STEEL, .45)
    # The blank sign panel at the southern end.
    south = w.length - 11.5 if side == 1 else 11.5
    w.box(south, 146.1, 15, .35, 4.7, metal("d9dfdf"), .95)
    n = round(w.length / 4.5)
    if m.detail:
        for i in range(n + 1):
            w.panel(min(w.length - .1, max(.1, i * w.length / n)), SOFFIT, .2, TOP - SOFFIT, STEEL, .13)
            w.box(min(w.length - .2, max(.2, i * w.length / n)), 141, .22, .5, 8.6, STEEL, .3)
            for f in range(FLOORS):   # bright sill line under each run of glass
                if i < n:
                    w.panel((i + .5) * w.length / n, FIRST + f * RISE + 1.4, w.length / n - .2, .1, STEEL, .08)
        for i in range(n * 3):
            if i % 3:
                w.panel(i * w.length / n / 3, SOFFIT, .09, TOP - SOFFIT, STEEL, .1)
    if side == 1:                 # two levels of plant louvre by the southwest corner
        w.panel(w.length - 7, 25, 11, 8.6, LOUVRE, .16)
        if m.detail:
            for i in range(9):
                w.panel(w.length - 7, 25.5 + i * .92, 11, .2, STEEL, .2)


def fins(m, w, tint, pitch):
    """Close vertical fins on the four end pavilions."""
    n = round(w.length / pitch)
    if not m.detail:
        n = (n + 1) // 2
    for i in range(n + 1):
        s = .15 + (w.length - .3) * i / n
        w.box(s, SOFFIT, .26 if m.detail else .4, .7, TOP - SOFFIT, tint, .35)


def atrium(m, w):
    """Five stacked six-storey winter gardens above the louvred portal."""
    mid, span = w.length / 2, w.length
    lift = (LOW - FIRST) / 5
    w.panel(mid, SOFFIT, span, 12, PANE, 0)
    w.panel(mid, SOFFIT + 12, span, FIRST - SOFFIT - 12, LOUVRE, 0)
    for k in range(5):
        z = FIRST + k * lift
        w.panel(mid, z, span, 1.0, metal("d2dada"), 0)
        w.panel(mid, z + 1, span, lift - 1, ATRIUM, 0)
        for i in range(4):
            for j in range(5):
                if noise(9, k, i, j) < .2:
                    w.panel((i + .5) * span / 4, z + 2.4 + j * 4.3, span / 4 - 1.3, 1.5, ROOM, .05)
        if m.detail:
            for j in range(1, 12):
                w.panel(mid, z + 1 + j * (lift - 1) / 12, span, .1, STEEL, .09)
    if m.detail:
        for i in range(1, 16):
            w.panel(i * span / 16, FIRST, .1, LOW - FIRST, STEEL, .11)
        for i in range(1, 30):
            if i % 10:
                w.panel(i * span / 30, SOFFIT + 12, .16, 9, BRONZE, .1)
        for i in range(1, 4):
            w.panel(mid, SOFFIT + i * 4 - .6, span, .9, SPANDREL, .07)
    for i in (1, 2):              # tall steel tubes, then the frame round the portal
        w.box(i * span / 3, 0, .6, .6, LOW, STEEL, .3)
    w.box(mid, 27.6, span, AD + .8, 1.9, FRAME, AD / 2 + .4)
    for s in (.5, span - .5):
        w.box(s, 0, 1, AD + .8, 27.6, FRAME, AD / 2 + .4)


def roof(m):
    """Screen walls round a sunken deck. The layout inside is an estimate."""
    inner = inset(.45)
    n = len(RING)
    m.cap(inner, DECK, ROOF)
    for i in range(n):
        j = (i + 1) % n
        h = LOW if KIND[i] in ("atrium", "panel") else TOP
        a, b, c, d = RING[i], RING[j], inner[j], inner[i]
        m.quad((*c, DECK), (*d, DECK), (*d, h), (*c, h), PLANT)
        m.quad((*a, h), (*b, h), (*c, h), (*d, h), STEEL)
        if h == LOW:              # close the ends of the taller side walls
            m.quad((*a, LOW), (*d, LOW), (*d, TOP), (*a, TOP), PALE)
            m.quad((*c, LOW), (*b, LOW), (*b, TOP), (*c, TOP), PALE)
    # Plant enclosure over the northern cores and planted strips to the south.
    m.box(0, 10, DECK, 42, 26, 3.6, PLANT, top="a7adac")
    m.box(0, -12.5, DECK, 30, 10, 2.6, metal("868e91"), top="9da4a4")
    for x in (-24.5, 24.5):
        m.box(x, -17, DECK, 9, 28, .35, turf("728157"), bottom=False)
    for x in (-13, 0, 13):
        m.box(x, 10, DECK + 3.6, 8.5, 17, .7, LOUVRE, bottom=False)
        if m.detail:
            for y in (4.5, 10, 15.5):
                m.column(x, y, DECK + 4.3, 2, .15, "33383b", 10)
    # Window-cleaning cradle arm and two short aerials, seen above the parapet.
    m.box(-26, 8, DECK, 2.4, 3.2, 4.6, STEEL, bottom=False)
    m.beam((-26, 8, DECK + 4.6), (-26, 21, 157.6), .28, STEEL, 4)
    for x, y in ((-20, 24), (21, 24)):
        m.beam((x, y, DECK), (x, y, 158.2), .13, STEEL, 4)
    for x in (-1, 1):             # red obstruction lights at the corners
        for y in (-D + .8, NY - .8):
            m.box(x * (W - .8), y, TOP, .5, .5, .7, lit("e5413a"), bottom=False)


def build(m):
    # Recessed lobby and the stone-faced colonnade below the first floor.
    m.prism([(-W + 3, -D + 4.5), (W - 3, -D + 4.5), (W - 3, NY - 3), (NX - 3, D - 3),
             (-NX + 3, D - 3), (-W + 3, NY - 3)], 0, SOFFIT, DIM, cap=False)
    m.cap(RING[::-1], SOFFIT, metal("b9bdbb"))
    for y in [-D + .8 + i * (NY + D - 1.6) / 11 for i in range(12)]:
        for x in (-W + .75, W - .75):
            m.box(x, y, 0, 1.4, 1.5, SOFFIT, STONE, top=False, bottom=False)
    for x in (-26, -19.2, 19.2, 26):
        m.box(x, -D + .75, 0, 1.4, 1.4, SOFFIT, STONE, top=False, bottom=False)
    for x in (-25, -15, -5, 5, 15, 25):
        m.box(x, D - 2.4, 0, 1.4, 1.4, SOFFIT, STONE, top=False, bottom=False)
    lobby = m.wall((-W + 3, -D + 4.5), (W - 3, -D + 4.5))
    for i in range(9):
        if i % 3 != 1:
            lobby.panel(4 + i * (lobby.length - 8) / 8, .5, 4.4, 4.6, WHITE, .06)

    sides = iter((2, 1))
    for i, kind in enumerate(KIND):
        w = m.wall(RING[i], RING[(i + 1) % len(RING)])
        if kind == "atrium":
            atrium(m, w)
            continue
        if kind == "reveal":
            w.panel(w.length / 2, SOFFIT, w.length, TOP - SOFFIT, PANE, 0)
            if m.detail:
                for f in range(FLOORS + 1):
                    w.panel(w.length / 2, FIRST + f * RISE, w.length, 1.3, SPANDREL, .05)
            continue
        storeys(m, w, kind)
        if kind == "side":
            side_wall(m, w, next(sides))
        elif kind in ("south", "north"):
            rooms(w, 30 + i, 0, FLOORS, FIRST + 1.5, RISE, RISE - 1.6, .24)
            fins(m, w, STEEL if kind == "south" else BRONZE, 1.65)
        elif kind == "panel":
            rooms(w, 30 + i, 0, FLOORS, FIRST + 1.5, RISE, RISE - 1.6, .2)
            w.box(w.length / 2, 146.2, 14, .3, 4.5, metal("d9dfdf"), .3)
            if m.detail:
                for k in range(1, 12):
                    w.panel(k * w.length / 12, SOFFIT, .1, LOW - SOFFIT, STEEL, .1)
        elif m.detail:            # stepped corners catch the light on slim edges
            w.panel(w.length / 2, SOFFIT, .12, TOP - SOFFIT, STEEL, .1)
            for k in range(5):    # the crown rails return round the steps
                w.panel(w.length / 2, 143.2 + k * 1.45, w.length, .32, STEEL, .12)
            w.panel(.1, SOFFIT, .18, TOP - SOFFIT, STEEL, .1)
    roof(m)
