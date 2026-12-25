"""Ingraham Building, 1927, at SE 2nd Avenue and SE 1st Street, Miami.

The origin is the center of the main block. The entrance is on the west (-X)
and SE 1st Street is on the south (-Y). The court opens to the east. Wall
lines, roofs and heights follow the 2019 federal lidar.
"""
from math import cos, pi, sin

from art import ashlar, brass, brick, glass, metal, rectangle, shingle, warm

EAST, NORTH, REAR = 20.9, 22.875, 28.3      # rear is the low north wing
WEST, SOUTH = -EAST, -NORTH
COURT_W, COURT = -3.25, 6.6                 # west end and half width

PLACE = dict(
    name="Ingraham Building",
    at=[-80.189954144, 25.773740773],
    angle=2.1,
    group="attraction",
    view=[-15, 0, 26, 18.3, 56, 106],
    detail=60,
    replace=[[WEST, SOUTH, EAST, REAR]],
    lot=dict(ground=[WEST - 1, SOUTH - 1, EAST + 1, REAR + .6], surface="plaza"),
)

STONE = ashlar("d9d0bd")
TRIM = ashlar("e6decc")
SHADE = ashlar("b5a993")
JOINT = "aaa08d"
BUFF = brick("ccb58f")
TILE = shingle("8a8073")
SOFFIT = "4d4a3b"
RAFTER = "6a6249"
DECK = "dcdad2"
GRAVEL = "aeaca5"
PANE = glass("3f4b54")
LAMP = warm("3f4b54")
SHOP = warm("55534a")
IRON = metal("292b2a")
BRASS = brass("b98c45")
AWNING = "23694f"

CORNICE = 11.0
BELT4, BELT12 = 14.55, 38.7
SOFFIT_Z, EAVE, RIDGE, ROOF = 46.95, 47.2, 49.6, 48.9
UPPER = 54.2
MAST = 66.6
FLOORS = [BELT4 + .75 + i * 3.45 for i in range(7)]     # stories 5 to 11


def occupied(face, bay, floor):
    """A fixed scatter of lit rooms, without rows or columns."""
    n = face * 374761 + bay * 668265 + floor * 224682
    n = (n ^ n >> 7) * 127413 % 1000003
    return (n ^ n >> 9) % 100 < 17


def pane(w, s, z, width, h, lit=False, out=.07):
    m = w.model
    w.panel(s, z, width, h, LAMP if lit else PANE, out)
    if m.detail:
        w.panel(s, z + h / 2 - .035, width, .07, SHADE, out + .03)
        w.panel(s, z - .14, width + .22, .14, TRIM, out + .03)


def round_pane(w, s, z, width, h, lit=False, out=.07):
    w.arch(s, z, width, h, LAMP if lit else PANE, out, 8 if w.model.detail else 2)
    if w.model.detail:
        w.panel(s, z + h * .47, width, .07, SHADE, out + .03)


def strip(m, z, h, out, tint, faces="WS"):
    """A molding on the two street walls. The west one turns the corner."""
    if "W" in faces:
        m.box(WEST - out / 2 + .05, -out / 2, z, out + .1, 2 * NORTH + out, h, tint)
    if "S" in faces:
        m.box(out / 2 + .05, SOUTH - out / 2 + .05, z, 2 * EAST + out - .1, out + .1, h, tint)


def awning(m, w, s, width, top=4.25, drop=1.15, out=1.35):
    a, b = s - width / 2, s + width / 2
    p, q = w.pt(a, top, .1), w.pt(b, top, .1)
    c, d = w.pt(b, top - drop, out), w.pt(a, top - drop, out)
    m.quad(d, c, q, p, AWNING)
    if m.detail:                         # underside, clear of the top sheet
        m.quad(*[(x, y, z - .08) for x, y, z in (p, q, c, d)], "184b39")
    w.panel(s, top - drop - .28, width, .29, AWNING, out)
    m.tri(d, p, w.pt(a, top - drop, .1), AWNING)
    m.tri(q, c, w.pt(b, top - drop, .1), AWNING)


def shops(m, w, a, b, bays, face):
    """Dark metal shopfront, blank fascia and plain green awnings."""
    mid, width = (a + b) / 2, b - a
    w.panel(mid, .1, width, 4.9, IRON, .05)
    step = width / bays
    for i in range(bays):
        s = a + (i + .5) * step
        w.panel(s, .55, step - .45, 2.9, SHOP if (i + face) % 3 != 1 else PANE, .09)
        if m.detail:
            for t in (-step / 6, step / 6):
                w.panel(s + t, .55, .07, 2.9, IRON, .12)
            w.panel(s, .1, step - .45, .4, SHADE, .1)
    if m.detail:
        w.box(mid, 4.95, width + .2, .3, .16, metal("4e6157"), .1)
    awning(m, w, mid, width - .3)


def entrance(m, w, s):
    n = 14 if m.detail else 7
    w.arch(s, .1, 5.7, 9.0, TRIM, .06, n)
    if m.detail:
        # Joints between the radiating voussoirs.
        for i in range(1, 14):
            t = pi * i / 14
            c, d = cos(t), sin(t)
            pts = [(1.98, -.03), (2.82, -.03), (2.82, .03), (1.98, .03)]
            m.quad(*[w.pt(s + r * c - o * d, 6.25 + r * d + o * c, .09) for r, o in pts], JOINT)
    w.arch(s, .1, 3.9, 7.9, IRON, .1, n)
    w.arch(s, 5.55, 3.5, 2.25, LAMP, .14, n)
    w.panel(s, 2.75, 3.5, 2.0, LAMP, .14)
    w.panel(s, 4.85, 3.7, .62, metal("3b3d3b"), .18)          # blank sign panel
    for i in range(4):
        t = s + (i - 1.5) * .9
        w.panel(t, .15, .84, 2.4, BRASS, .15)
        if m.detail:
            w.panel(t, .55, .54, 1.75, PANE, .18)
    if m.detail:
        for t in (-.62, .62):
            w.panel(s + t, 2.75, .08, 2.0, BRASS, .18)
            w.panel(s + t, 5.55, .06, 1.95, IRON, .18)
        w.panel(s, 6.5, 3.4, .06, IRON, .18)
    # Plain oval shield over the keystone.
    ring = [(s + .72 * cos(2 * pi * i / 12), 9.35 + 1.05 * sin(2 * pi * i / 12)) for i in range(12)]
    hub = w.pt(s, 9.35, .62)
    for (a, b), (c, d) in zip(ring, ring[1:] + ring[:1]):
        m.tri(hub, w.pt(a, b, .12), w.pt(c, d, .12), SHADE)
    for t in (-4.8, 4.8):
        w.panel(s + t, .1, 1.5, 3.5, IRON, .06)
        w.panel(s + t, .15, .85, 2.35, BRASS, .1)
        w.panel(s + t, 2.75, 1.3, .65, LAMP, .1)
        if m.detail:
            w.panel(s + t, .55, .55, 1.75, PANE, .13)
            w.box(s + t, 5.7, 1.0, .12, 1.0, TRIM, .04)
    for t in (-6.35, -3.3, 3.3, 6.35):
        if m.detail:
            w.box(s + t, 3.55, .34, .34, .75, warm("a9b6a4"), .42)
            w.box(s + t, 3.2, .12, .45, .35, IRON, .22)
            w.box(s + t, 4.3, .42, .42, .12, IRON, .42)
    m.light(*w.xy(s, 1.5), 3.6, 7, "ffcf91")


def courses(m, w):
    """Heavy rustication on the base, long light joints above."""
    if not m.detail:
        return
    mid, length = w.length / 2, w.length
    for i in range(1, 19):
        z = i * .57
        w.panel(mid, z, length, .055, JOINT, .025)
    for i in range(9, 18):
        z = i * .57 + .055
        n = round(length / 1.45)
        for j in range(n):
            w.panel((j + (.25 if i % 2 else .75)) * length / n, z, .05, .515, JOINT, .025)
    for i in range(50):
        z = CORNICE + .75 + i * .69
        if min(abs(z - BELT4), abs(z - BELT12)) > .3 and z < 45.4:
            w.panel(mid, z, length, .04, JOINT, .02)


def street_wall(m, w, bays, face, door=None):
    """One limestone front with pairs of windows in every bay."""
    courses(m, w)
    margin = 3.2
    pitch = (w.length - 2 * margin) / (bays - 1)
    at = [margin + i * pitch for i in range(bays)]
    for i, s in enumerate(at):
        blank = door is not None and abs(i - door) <= 1
        if not blank:
            w.panel(s, 5.55, 1.0, 1.75, IRON, .06)
            if m.detail:
                w.box(s, 7.25, 1.25, .3, .16, IRON, .1)
                w.box(s, 5.4, 1.25, .3, .16, IRON, .1)
                for t in (-.3, 0, .3):
                    w.panel(s + t, 5.55, .06, 1.7, metal("55584f"), .1)
        for k, t in enumerate((-.98, .98)):
            lit = occupied(face, 2 * i + k, 2)
            if not blank:
                pane(w, s + t, 8.0, 1.25, 1.85, lit)
            round_pane(w, s + t, CORNICE + .8, 1.25, 2.3, occupied(face, 2 * i + k, 3))
            for f, z in enumerate(FLOORS):
                pane(w, s + t, z, 1.2, 2.05, occupied(face, 2 * i + k, f + 4))
        # Two-story arch over a pair of round-headed lights.
        w.arch(s, BELT12 + .35, 4.0, 6.35, TRIM, .035, 14 if m.detail else 4)
        w.arch(s, BELT12 + .35, 3.35, 6.0, SHADE, .06, 12 if m.detail else 4)
        for k, t in enumerate((-.82, .82)):
            lit = occupied(face, 2 * i + k, 12)
            round_pane(w, s + t, BELT12 + .5, 1.3, 4.95, lit, .1)
            if m.detail:
                w.panel(s + t, BELT12 + 2.3, 1.3, .55, SHADE, .14)
        if m.detail:
            for t in (-1.6, 0, 1.6):
                x, y = w.xy(s + t, .12)
                m.column(x, y, BELT12 + .4, .13, 3.9, TRIM, 6, cap=False)
                w.box(s + t, BELT12 + 4.25, .42, .34, .3, TRIM, .14)
            ring = [(s + .33 * cos(pi * j / 4), BELT12 + 5.65 + .33 * sin(pi * j / 4)) for j in range(8)]
            for j in range(1, 7):
                m.tri(*[w.pt(*ring[q], .1) for q in (0, j, j + 1)], TRIM)
            if i:
                w.panel(s - pitch / 2, 45.85, 1.0, .34, IRON, .04)


def brick_wall(m, w, at, face, low=CORNICE + .8, quoins=(True, True)):
    """Buff brick with limestone corner strips on the two secondary fronts."""
    for side, s in zip(quoins, (1.15, w.length - 1.15)):
        if side:
            w.panel(s, 0, 2.3, SOFFIT_Z, STONE, .04)
            if m.detail:
                for i in range(1, 66):
                    w.panel(s, i * .69, 2.3, .045, JOINT, .06)
    for i, s in enumerate(at):
        for k, t in enumerate((-.98, .98)):
            b = 2 * i + k
            rows = [low] + FLOORS + [BELT12 + .55]
            for f, z in enumerate(rows):
                pane(w, s + t, z, 1.2, 2.0 if f < 8 else 1.7, occupied(face, b, f + 3))
            if m.detail:
                w.arch(s + t, BELT12 + 2.8, 1.65, 2.6, TRIM, .05, 8)
            round_pane(w, s + t, BELT12 + 2.95, 1.15, 2.15, occupied(face, b, 12))
            w.panel(s + t, 45.35, 1.0, 1.0, PANE, .07)
    for z in (BELT4, BELT12):
        w.box(w.length / 2, z, w.length, .3, .3, TRIM, .05)


def body(m):
    # The arms stop under the eaves. Court walls farther in rise to the deck.
    shell = [((WEST, NORTH), (WEST, SOUTH), STONE, SOFFIT_Z), ((WEST, SOUTH), (EAST, SOUTH), STONE, SOFFIT_Z),
             ((EAST, SOUTH), (EAST, -COURT), BUFF, SOFFIT_Z), ((12.5, -COURT), (COURT_W, -COURT), BUFF, ROOF),
             ((COURT_W, -COURT), (COURT_W, COURT), BUFF, ROOF), ((COURT_W, COURT), (12.5, COURT), BUFF, ROOF),
             ((EAST, COURT), (EAST, NORTH), BUFF, SOFFIT_Z), ((EAST, NORTH), (WEST, NORTH), BUFF, SOFFIT_Z),
             ((EAST, -COURT), (12.5, -COURT), BUFF, SOFFIT_Z), ((12.5, COURT), (EAST, COURT), BUFF, SOFFIT_Z)]
    walls = []
    for a, b, tint, top in shell:
        w = m.wall(a, b)
        w.panel(w.length / 2, 0, w.length, top, tint, 0)
        walls.append(w)
    west, south, east_s, court_s, court_w, court_n, east_n, north, arm_s, arm_n = walls

    street_wall(m, west, 9, 1, door=4)
    street_wall(m, south, 8, 2)
    mid = west.length / 2
    entrance(m, west, mid)
    shops(m, west, 1.7, mid - 7.2, 3, 1)
    shops(m, west, mid + 7.2, west.length - 1.7, 3, 2)
    shops(m, south, 1.7, 20.1, 4, 1)
    shops(m, south, 21.7, south.length - 1.7, 4, 3)

    brick_wall(m, east_s, [3.95, 8.14, 12.33], 3)
    brick_wall(m, east_n, [3.95, 8.14, 12.33], 4)
    pitch = (north.length - 8) / 7
    brick_wall(m, north, [4 + i * pitch for i in range(8)], 5)
    for face, w, n in ((6, court_s, 3), (7, court_n, 3), (8, court_w, 2), (9, arm_s, 2), (10, arm_n, 2)):
        for i in range(n):
            s = (i + .5) * w.length / n
            for f, z in enumerate([CORNICE + .8] + FLOORS + [39.25, 42.7]):
                pane(w, s, z, 1.9, 1.9, occupied(face, i, f))

    # Stone cornice over the third story and the two thin belts above it.
    strip(m, 9.95, .35, .22, TRIM)
    strip(m, 10.3, .3, .5, TRIM)
    strip(m, 10.6, .4, .85, TRIM)
    strip(m, BELT4, .3, .22, SHADE)
    strip(m, BELT12, .3, .28, TRIM)
    strip(m, 46.35, .6, .18, TRIM)
    if m.detail:
        for i in range(60):
            m.box(WEST - .2, SOUTH + (i + .5) * 2 * NORTH / 60, 10.08, .55, .3, .22, SHADE)
        for i in range(55):
            m.box(WEST + (i + .5) * 2 * EAST / 55, SOUTH - .2, 10.08, .3, .55, .22, SHADE)
    # Low infill at the back of the court.
    m.box((COURT_W + 14.5) / 2, 0, 0, 14.5 - COURT_W, 2 * COURT, 10.8, BUFF, top=GRAVEL, bottom=False)


OUTER = [(-23.25, -25.2), (23.3, -25.2), (23.3, -4.35), (12.5, -4.35)]
INNER = [(-17.15, -19.1), (17.1, -19.1), (17.1, -10.3), (12.5, -10.3)]
FACE = [(WEST, SOUTH), (EAST, SOUTH), (EAST, -COURT), (12.5, -COURT)]


def mirrored(path):
    return path + [(x, -y) for x, y in path[::-1]]


def roof(m):
    """Truncated hip of tile on deep eaves, open to the east like the plan."""
    outer, inner, face = mirrored(OUTER), mirrored(INNER), mirrored(FACE)
    for i in range(8):
        j = (i + 1) % 8
        if i == 3:                       # the mouth of the court
            continue
        (a, b), (c, d), (p, q) = [(r[i], r[j]) for r in (outer, inner, face)]
        m.quad((*a, SOFFIT_Z), (*b, SOFFIT_Z), (*b, EAVE), (*a, EAVE), "717055")
        m.quad((*a, EAVE), (*b, EAVE), (*d, RIDGE), (*c, RIDGE), TILE)
        m.quad((*b, SOFFIT_Z), (*a, SOFFIT_Z), (*p, SOFFIT_Z), (*q, SOFFIT_Z), SOFFIT)
        m.quad((*d, ROOF), (*c, ROOF), (*c, RIDGE), (*d, RIDGE), DECK)
        if m.detail:
            w = m.wall(p, q)
            n = max(2, round(w.length / 1.1))
            for k in range(n):
                w.box((k + .5) * w.length / n, SOFFIT_Z - .34, .24, 1.9, .34, RAFTER, .97)
    # Close the short returns that face the court.
    for side in (-1, 1):
        p = [(12.5, side * 4.35, SOFFIT_Z), (12.5, side * 4.35, EAVE),
             (12.5, side * 10.3, RIDGE), (12.5, side * 10.3, SOFFIT_Z)]
        m.quad(*(p if side < 0 else p[::-1]), BUFF)
    deck = INNER + [(12.5, -COURT), (COURT_W, -COURT)]
    m.cap(mirrored(deck), ROOF, DECK)

    # White flat-roofed upper story and two elevator or stair heads.
    ring = [(-16.6, -16.5), (5.1, -16.5), (5.1, -6.75), (-3.4, -6.75),
            (-3.4, 6.75), (5.1, 6.75), (5.1, 14.0), (-16.6, 14.0)]
    m.prism(ring, ROOF, UPPER, STONE, cap=DECK)
    m.box(11.5, 14.6, ROOF, 6.4, 4.8, 6.2, STONE, top=DECK, bottom=False)
    m.box(11.95, -14.35, ROOF, 5.9, 3.9, 6.25, STONE, top=DECK, bottom=False)
    m.box(-2.9, 0, UPPER - 5.3, 1.7, 1.9, 13.9, BUFF, bottom=False)
    for x, y, a, b, h in ((-12.3, -15.6, 2.2, 1.4, 1.45), (-8.5, -15.8, 1.6, 1.3, 1.8), (3.6, -11.6, 1.8, 2.4, 1.3),
                          (3.4, 10.4, 1.8, 2.2, 1.5), (-8, 11.6, 1.6, 1.4, 1.1)):
        m.box(x, y, UPPER, a, b, h, metal("aeb3b1"), bottom=False)
    if m.detail:
        for x, y in ((11.5, 12.2), (11.95, -12.4)):
            w = m.wall((x + 3, y), (x - 3, y)) if y < 0 else m.wall((x - 3, y), (x + 3, y))
            w.panel(3, ROOF + .1, 1.0, 2.1, IRON, .04)
            w.panel(5, ROOF + 1.2, 1.1, 1.3, PANE, .04)
        m.edge(ring, UPPER + .06, .1, TRIM, 4)


def penthouse(m):
    x, y, w, d = -10.0, .08, 13.2, 14.6
    m.box(x, y, UPPER - .1, w, d, 3.45, STONE, top=False, bottom=False)
    for face, side in enumerate(m.walls(rectangle(x, y, w, d))):
        for i in range(5):
            s = (i + .5) * side.length / 5
            side.arch(s, UPPER + .35, 1.75, 2.5, SHADE, .04, 8 if m.detail else 3)
            if m.detail:
                side.arch(s, UPPER + .5, 1.25, 2.1, LAMP if (i + face) % 4 == 1 else PANE, .08, 8)
        if m.detail:
            for i in range(20):
                side.box((i + .5) * side.length / 20, 57.2, .2, .6, .28, RAFTER, .3)
    eave = rectangle(x, y, 14.75, 16.35)
    m.prism(eave, 57.5, 57.7, SOFFIT, cap=False, bottom=True)
    m.prism(eave, 57.7, 60.2, TILE, roof=rectangle(x, y, .8, 2.4))

    # Lattice mast with a small aerial.
    legs = [(x - .45, y - .45), (x + .45, y - .45), (x, y + .5)]
    steel = metal("8f9694")
    n = 7 if m.detail else 3
    for k, (a, b) in enumerate(legs):
        m.beam((a, b, 59.9), (a, b, MAST), .055, steel, 3)
        for i in range(n):
            lo, hi = (60.2 + (MAST - 60.2) * j / n for j in (i, i + 1))
            m.wire((a, b, lo), (*legs[(k + 1) % 3], hi), .035, steel)
    m.beam((x - 1.4, y - .4, 65.6), (x + 1.4, y + .4, 65.6), .06, steel, 3)


def north_wing(m):
    """Three rusticated stories on the avenue, with a low roof behind."""
    mid, depth = (NORTH + REAR) / 2, REAR - NORTH
    m.box(-.3, mid, 0, 2 * EAST - .7, depth, 7.05, BUFF, top=GRAVEL, bottom=False)
    m.box(WEST + .65, mid, 0, 1.2, depth, 11.0, STONE, top=TRIM, bottom=False)
    m.box(WEST + .5, mid + .05, 11.0, 1.3, depth - .1, .25, TRIM)
    w = m.wall((WEST + .05, REAR), (WEST + .05, NORTH))
    w.panel(depth / 2, 7.4, 1.3, 1.9, PANE, .07)
    if m.detail:
        for i in range(1, 19):
            w.panel(depth / 2, i * .57, depth, .055, JOINT, .025)
        for i in range(9, 18):
            for j in range(4):
                w.panel((j + (.25 if i % 2 else .75)) * depth / 4, i * .57 + .055, .05, .515, JOINT, .025)
    w.panel(depth / 2, .1, 4.1, 4.9, IRON, .05)
    w.panel(depth / 2, .5, 3.6, 2.9, SHOP, .09)
    awning(m, w, depth / 2, 3.9)
    for x in (-9, 1, 11):
        m.box(x, mid, 7.05, 2.2, 1.5, .95, metal("aeb3b1"), bottom=False)


def build(m):
    body(m)
    north_wing(m)
    roof(m)
    penthouse(m)
    for x in (-15, -5, 5, 15):
        m.light(x, SOUTH - 1.2, 3, 5.5, "ffcf91")
    for y in (-15, 15):
        m.light(WEST - 1.2, y, 3, 5.5, "ffcf91")
