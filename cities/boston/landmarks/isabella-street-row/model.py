"""10-34 Isabella Street. Eleven brick rowhouses with patinated copper oriels.

Zero is the Isabella Street sidewalk. North (+Y) is the street front. The rear
yards sit about 2.2 m lower, so rear walls continue below zero.
"""
from art import brick, glass, metal, warm, window

PLACE = dict(name="Isabella Street row", at=[-71.0703265, 42.3486155], angle=0,
             group="building", view=[17, 6, 7, 19.35, 47, 196], detail=52,
             replace=[[0, 0, 92.6, 13]])

BRICK = [brick(c) for c in ("a0614f", "98594a", "a76a57")]
CORBEL = "7f4a3e"
STONE = "6d5148"
BUFF = "b99a76"
IRON = "2d3236"
SASH = "343a3d"
DOOR = "2f3437"
BULKHEAD = "858a8c"
CHIMNEY = brick("8c5648")
SILL = "8d7566"
DECK = "a9835f"
GLASS = glass("3f4d58")
ROOMS = (warm("4a5156"), window("505860"), warm("565650"))
DARK, PALE, WHITE = "565b60", "b3b2ac", "d5d5cf"

# Patina: main face, projecting mouldings, recessed spandrels
GREEN = ("6fa08d", "8ab8a3", "527f70")
SAGE = ("8d9f7c", "a7b592", "6b7d60")
OCHRE = ("9c8a5b", "b3a174", "77694a")
SLATE = ("5e786f", "78948a", "465c55")

# number, west, east, front wall y, rear wall y, front/back roof z, roof tint,
# oriels as (centre, width at wall, width at face, depth, patina), door positions
HOUSES = [
    (34, -46.48, -27.80, 6.01, -7.03, 17.70, 17.10, PALE,
     [(-41.40, 4.5, 2.3, 1.32, SLATE), (-32.50, 3.3, 2.1, 1.32, SLATE)], [-36.8]),
    (30, -27.80, -21.80, 6.02, -6.65, 14.10, 13.60, DARK,
     [(-26.05, 3.0, 1.75, 1.08, SLATE)], [-23.1]),
    (26, -21.80, -9.67, 6.02, -6.64, 14.20, 13.90, DARK,
     [(-20.02, 3.1, 1.92, 1.08, GREEN), (-11.40, 3.1, 1.92, 1.08, GREEN)], [-15.7]),
    (24, -9.67, -3.80, 6.02, -6.54, 14.00, 13.50, DARK, [], [-5.0]),
    (22, -3.80, 2.40, 6.02, -6.65, 14.00, 13.45, DARK, [], [1.1]),
    (20, 2.40, 8.80, 6.42, -6.54, 13.75, 13.15, DARK,
     [(4.35, 3.15, 1.92, .95, GREEN)], [7.35]),
    (18, 8.80, 15.10, 6.41, -6.54, 13.40, 12.85, DARK,
     [(10.40, 3.1, 2.15, .92, SAGE)], [13.65]),
    (16, 15.10, 21.40, 6.41, -6.54, 13.30, 12.80, DARK,
     [(17.00, 3.1, 1.7, .92, SAGE)], [20.0]),
    (14, 21.40, 27.55, 6.41, -6.40, 13.20, 12.70, DARK,
     [(23.05, 3.1, 2.15, 1.1, OCHRE)], [26.15]),
    (12, 27.55, 33.80, 6.41, -6.54, 13.15, 12.60, WHITE,
     [(29.35, 3.4, 2.1, .92, SAGE)], [32.35]),
    (10, 33.80, 46.62, 6.41, -6.35, 13.05, 12.50, DARK,
     [(35.55, 3.35, 2.0, .92, GREEN), (41.70, 3.4, 2.3, .92, GREEN)], [38.55, 44.9]),
]
ARCHED = {14, 18, 20}
ESCAPES = {10, 12}


def room(house, level, bay, rear=0):
    """Stable, scattered occupancy shared by both detail levels."""
    n = (house * 37 + level * 101 + bay * 59 + rear * 23 + house * level * 7) % 17
    return ROOMS[n % 3] if n < 3 else GLASS


def slab(m, x0, x1, y0, y1, bottom, back, front, tint):
    """A straight strip whose top falls from the street towards the yard."""
    v = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    top = [(*p, z) for p, z in zip(v, (back, back, front, front))]
    for i in range(4):
        j = (i + 1) % 4
        m.quad((*v[i], bottom), (*v[j], bottom), top[j], top[i], tint)
    m.quad(*top, tint)


def pane(m, w, s, z, width, h, fill, out=.06, stone=None, rail=True):
    if m.detail:
        w.panel(s, z - .05, width + .16, h + .1, SASH, out)
        out += .03
    w.panel(s, z, width, h, fill, out)
    if m.detail:
        if rail:
            w.panel(s, z + h * .49, width, .07, SASH, out + .02)
        if stone:
            w.box(s, z + h + .04, width + .42, .16, .27, stone, .05)
            w.box(s, z - .18, width + .3, .2, .13, stone, .07)


def oriel(m, house, n, spec, y, base, top, floors):
    c, wide, face, depth, (main, trim, dark) = spec

    def ring(grow=0.):
        return [(c - wide / 2 - grow, y), (c + wide / 2 + grow, y),
                (c + face / 2 + grow * .6, y + depth + grow),
                (c - face / 2 - grow * .6, y + depth + grow)]
    body = ring()
    copper = metal(main)
    small = [(c + (px - c) * .72, y + (py - y) * .55) for px, py in body]
    m.prism(small, base - .42, base, metal(dark), cap=False, roof=body, bottom=True)
    m.prism(body, base, top, copper, cap=DARK)
    m.prism(ring(.17), top - .3, top + .05, trim, cap=DARK, bottom=m.detail)
    walls = [m.wall(body[i], body[(i + 1) % 4]) for i in (1, 2, 3)]
    for level, (z, h) in enumerate(floors, 2):
        for k, w in enumerate(walls):
            width = min(1.32, w.length - .62) if k == 1 else w.length - .5
            pane(m, w, w.length / 2, z, width, h, room(house, level, n * 3 + k), .05)
        if m.detail:
            for lo, thick, grow, tint in ((z - .3, .13, .09, trim), (z + h + .17, .15, .11, trim)):
                m.prism(ring(grow), lo, lo + thick, tint, bottom=True)
            for w in walls:
                w.panel(w.length / 2, z - .62, w.length - .4, .3, dark, .03)
                for i in range(max(2, round(w.length / .42))):
                    p = .36 + (w.length - .72) * i / (max(2, round(w.length / .42)) - 1)
                    w.panel(p, z - .57, .13, .2, trim, .05)
                for p in (.11, w.length - .11):
                    w.panel(p, z - .05, .13, h + .15, trim, .03)
    if m.detail:
        for w in walls:
            count = max(3, round(w.length / .27))
            for i in range(count):
                w.panel(w.length * (i + .5) / count, top - .47, .12, .16, trim, .06)


def entrance(m, w, s, house, arched):
    """Recessed double doors, transom and stone surround. No house number."""
    stone = STONE if house % 4 else BUFF
    if arched:
        w.arch(s, 0, 1.94, 3.45, stone, .07)
        w.arch(s, .12, 1.5, 3.1, DOOR, .1)
        w.arch(s, 2.36, 1.3, .8, ROOMS[0], .13, n=8)
    else:
        w.panel(s, 0, 1.94, 3.4, stone, .07)
        w.panel(s, .12, 1.5, 2.95, DOOR, .1)
        w.panel(s, 2.45, 1.32, .52, ROOMS[0], .13)
    if m.detail:
        w.box(s, 3.42, 2.3, .42, .3, stone, .12)
        w.box(s, -.05, 1.9, .75, .17, "aaa198", .3)
        for d in (-1, 1):
            w.panel(s + d * .36, 1.15, .42, 1.0, GLASS, .13)
            w.panel(s + d * .36, .34, .46, .6, "454b4e", .13)
            if not arched:
                w.box(s + d * 1.0, 3.02, .28, .34, .42, stone, .12)
        m.light(*w.xy(s, 1.0), 2.9, 3.2, "ffbd7d")


def chain(w, s, z, h):
    """Moulded brick links between oriel and window, as an original pattern."""
    links = 3
    for i in range(links):
        c = z + h * (i + .5) / links
        r = h / links * .43
        for d in (-1, 1):
            w.panel(s + d * .12, c - r * .6, .075, r * 1.2, CORBEL, .035)
            w.panel(s, c + d * r * .75 - .04, .2, .08, CORBEL, .035)


def escape(m, w, s, z, width):
    """Shallow iron balcony."""
    w.box(s, z - .1, width, .95, .09, IRON, .5)
    a, b = s - width / 2, s + width / 2
    for h in (.52, .98):
        m.rail([w.pt(a, z + h, .04), w.pt(a, z + h, .95), w.pt(b, z + h, .95), w.pt(b, z + h, .04)],
               .025, IRON, 4)
    n = round(width / .24)
    for i in range(n + 1):
        p = a + width * i / n
        m.wire(w.pt(p, z, .95), w.pt(p, z + .98, .95), .012, IRON)


def front(m, house, x0, x1, y, zf, bays, doors):
    w = m.wall((x1, y), (x0, y))
    at = lambda x: x1 - x
    five = house == 34
    top = zf + .38
    count = 4 if five else 3
    first, pitch = 4.85, (zf - 1.5 - 1.55 - 4.85) / (count - 1)
    floors = [(first + pitch * i, 1.55 if i == count - 1 else 1.75) for i in range(count)]
    # Oriel windows stand slightly taller than the ones in the brick wall.
    step = .08 if five else .15
    tall = [(first + (pitch + step) * i, 1.85) for i in range(count)]
    # cornice: brick corbel table under a thin copper edge
    if m.detail:
        w.box(w.length / 2, zf - .52, w.length, .2, .2, CORBEL, .06)
        n = round(w.length / .46)
        for i in range(n):
            w.box(w.length * (i + .5) / n, zf - .82, .17, .16, .3, CORBEL, .05)
    w.box(w.length / 2, zf - .1, w.length, .5, .48,
          (bays[0][4][2] if bays else STONE), .02, top=DARK)
    if m.detail:
        w.box(w.length / 2, -.3, w.length, .1, .95, "755047", .03)

    for i, spec in enumerate(bays):
        oriel(m, house, i, spec, y, 4.12, top + (.12 if not five else -.55), tall)
        for j, d in enumerate((-.62, .62)):
            pane(m, w, at(spec[0]) + d, 1.25, .86, 2.05, room(house, 1, i * 2 + j), stone=STONE)
            if m.detail:
                w.panel(at(spec[0]) + d, .02, .8, .42, GLASS, .1)
    for i, x in enumerate(doors):
        entrance(m, w, at(x), house, house in ARCHED)
        stone = BUFF if house == 12 else STONE
        columns = [x - 1.15, x + 1.15] if house in (26, 34) else [x]
        for level, (z, h) in enumerate(floors, 2):
            for j, c in enumerate(columns):
                pane(m, w, at(c), z, 1.02, h, room(house, level, 9 + i * 2 + j), stone=stone)
            if m.detail and house in ESCAPES:
                escape(m, w, at(x), z - .08, 2.05)
            elif m.detail and bays and len(columns) == 1:
                chain(w, at(x) + 1.05, z + .1, h - .1)
    if not bays:
        # 22 and 24 have no oriel. Paired upper windows are estimated.
        c = x0 + 1.95
        for j, d in enumerate((-.75, .75)):
            for level, (z, h) in enumerate([(1.25, 2.05)] + floors, 1):
                pane(m, w, at(c + d), z, .98, h, room(house, level, j), stone=STONE)
            if m.detail:
                w.panel(at(c + d), .02, .8, .42, GLASS, .1)


def rear(m, house, x0, x1, y, zb):
    w = m.wall((x0, y), (x1, y))
    n = max(2, round(w.length / 2.25))
    count = 5 if house == 34 else 4
    pitch = (zb - .75) / count
    for level in range(count):
        for i in range(n):
            pane(m, w, w.length * (i + .5) / n, .95 + pitch * level, .98, 1.6,
                 room(house, level, i, 1), stone=SILL)
    if m.detail:
        w.box(w.length / 2, zb - .16, w.length, .2, .22, CORBEL, .05)


def bulkhead(m, x0, x1, y0, y1, z, h, light=False):
    x, y, w, d = (x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0
    m.box(x, y, z - .3, w, d, h + .3, BULKHEAD, top=DARK, bottom=False)
    if m.detail:
        m.box(x, y, z + h, w + .16, d + .16, .1, "6d7274")
        if light:
            m.box(x, y, z + h + .1, w * .6, d * .6, .2, "d3d8d8", top=glass("7f929b"))
        m.quad((x0 + .3, y0 - .03, z + .1), (x0 + 1.1, y0 - .03, z + .1),
               (x0 + 1.1, y0 - .03, z + 1.95), (x0 + .3, y0 - .03, z + 1.95), "545c60")


def deck(m, x0, x1, y0, y1, z):
    x, y = (x0 + x1) / 2, (y0 + y1) / 2
    m.box(x, y, z - .15, x1 - x0, y1 - y0, .4, DECK, bottom=False)
    if m.detail:
        ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
        m.edge(ring, z + 1.2, .035, IRON, 4)
        for i in range(9):
            px = x0 + (x1 - x0) * i / 8
            for py in (y0, y1):
                m.wire((px, py, z + .25), (px, py, z + 1.2), .018, IRON)


def chimney(m, x, y, z, h, w=.85, d=1.2):
    m.box(x, y, z - .5, w, d, h + .5, CHIMNEY, bottom=False)
    if m.detail:
        m.box(x, y, z + h, w + .14, d + .14, .13, CORBEL)
        for s in (-1, 1):
            m.column(x, y + s * d * .24, z + h + .13, .13, .32, "9b6b55", 7)


def rooftop(m):
    # Bulkheads, checked against 2025 imagery, 2021 lidar and city roof parts.
    for v in ((-17.45, -14.1, -1.6, 3.3, 14.05, 2.8, True),
              (-9.35, -7.8, -1.6, .8, 13.75, 2.35, True),
              (.55, 2.12, -1.6, 1.0, 13.7, 2.4, False),
              (6.35, 8.55, -1.6, 1.05, 13.4, 2.35, True),
              (12.0, 14.85, -.57, 1.56, 13.1, 2.15, True),
              (18.7, 21.15, -1.6, 1.55, 13.0, 2.15, True),
              (25.05, 27.3, -1.6, 1.55, 12.95, 2.0, True),
              (31.2, 33.55, -1.6, 1.55, 12.85, 2.1, False),
              (37.25, 39.35, -1.05, 1.6, 12.8, 2.0, True),
              (43.75, 46.15, -1.33, 1.17, 12.8, 1.95, True),
              (-39.05, -35.35, -6.7, -3.6, 17.2, 2.4, False)):
        bulkhead(m, *v)
    # Party-wall stacks, grouped where lidar shows them.
    for x, y, z, h in ((-43.1, 3.05, 17.55, 1.5), (-30.75, 3.15, 17.55, 1.6),
                       (-27.55, -4.2, 17.15, 2.15), (-3.8, 2.6, 13.9, 1.95),
                       (-9.67, -5.4, 13.95, 1.8), (2.4, -4.5, 13.55, 1.45),
                       (2.55, 3.0, 13.85, 2.1), (8.85, 4.0, 13.5, 1.75),
                       (8.8, -5.0, 13.2, 2.0), (15.1, 4.0, 13.3, 1.1),
                       (15.1, -4.6, 12.9, 1.9), (21.4, 3.6, 13.2, 1.35),
                       (21.35, -4.3, 12.85, 2.65), (27.7, -4.65, 12.7, 2.55),
                       (33.8, 4.2, 13.0, 1.65), (35.35, -5.0, 12.6, 2.4),
                       (40.0, 4.0, 13.0, 1.15), (39.3, -5.9, 12.6, 1.5),
                       (45.75, 3.7, 12.95, 1.3)):
        chimney(m, x, y, z, h)
    deck(m, 3.5, 6.25, -.9, 4.2, 13.6)
    deck(m, 41.6, 45.9, -5.6, -2.75, 12.65)
    if not m.detail:
        return
    for x, y, z in ((-20.3, 4.75, 14.15), (-16.8, 4.75, 14.15), (-11.3, 4.75, 14.15), (-29.1, -.6, 17.4)):
        m.box(x, y, z - .1, 1.25, 1.1, .4, "aeb4b5", top=glass("91a7af"), bottom=False)
    for x, y, z in ((-17.0, -2.7, 14.0), (-15.8, -2.7, 14.0), (-14.6, -2.7, 14.0),
                    (-17.0, -4.0, 13.95), (-15.8, -4.0, 13.95), (4.3, -3.6, 13.3),
                    (7.7, -3.6, 13.3), (36.3, -4.2, 12.65), (37.5, -4.2, 12.65),
                    (37.5, -3.2, 12.65), (-1.6, -3.4, 13.6)):
        m.box(x, y, z - .1, .82, .82, .95, "b9bebc", bottom=False)
        m.column(x, y, z + .85, .3, .05, "565e61", 10)
    for i, (house, x0, x1, _, _, zf, zb, *_) in enumerate(HOUSES):
        m.column(x0 + 1.5, -3.2 + (i % 3) * .8, (zf + zb) / 2 - .3, .11, 1.0, "777e80", 7)


def rear_balconies(m):
    # Timber platforms visible in overhead imagery, extent and levels estimated.
    for x, width in ((5.55, 5.0), (-11.6, 3.2), (-20.0, 1.8)):
        for z in (4.4, 7.55, 10.7):
            m.box(x, -7.18, z, width, 1.25, .16, DECK)
            if m.detail:
                m.rail([(x - width / 2, -6.65, z + 1.05), (x - width / 2, -7.75, z + 1.05),
                        (x + width / 2, -7.75, z + 1.05), (x + width / 2, -6.65, z + 1.05)], .04, DECK, 4)
                n = round(width / .3)
                for i in range(n + 1):
                    p = x - width / 2 + width * i / n
                    m.wire((p, -7.75, z + .1), (p, -7.75, z + 1.05), .018, DECK)
        for d in (-1, 1) if m.detail else ():
            m.box(x + d * (width / 2 - .08), -7.72, -2.4, .13, .13, 14.1, DECK)


def build(m):
    for i, (house, x0, x1, yf, yb, zf, zb, roof, bays, doors) in enumerate(HOUSES):
        tint = BRICK[i % 3]
        m.quad((x1, yf, -.6), (x0, yf, -.6), (x0, yf, zf), (x1, yf, zf), tint)
        m.quad((x0, yb, -2.6), (x1, yb, -2.6), (x1, yb, zb), (x0, yb, zb), tint)
        m.quad((x0, yb, zb), (x1, yb, zb), (x1, yf, zf), (x0, yf, zf), roof)
        front(m, house, x0, x1, yf, zf, bays, doors)
        rear(m, house, x0, x1, yb, zb)
    # Shared party walls own the steps between neighbouring houses.
    ends = [None, *HOUSES, None]
    for a, b in zip(ends, ends[1:]):
        near = [h for h in (a, b) if h]
        x = b[1] if b else a[2]
        inset = .16 if not a else -.16 if not b else 0
        slab(m, x + inset - .17, x + inset + .17, min(h[4] for h in near) - .02,
             max(h[3] for h in near) + .02, -2.6,
             max(h[6] for h in near) + .5, max(h[5] for h in near) + .5, BRICK[1])
    rooftop(m)
    rear_balconies(m)
