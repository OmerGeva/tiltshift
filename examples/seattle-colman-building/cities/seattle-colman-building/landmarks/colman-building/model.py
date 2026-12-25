"""Colman Building, 811 First Avenue, Seattle. 1889 base, 1904 brick storeys.

First Avenue is on the negative Y side, Marion Street at +X, Columbia Street
at -X and Post Avenue at +Y. Zero is the First Avenue sidewalk.
"""
from math import cos, pi, sin
from zlib import crc32

from art import ashlar, brick, glass, metal, standing_seam, warm

PLACE = dict(
    name="Colman Building", at=[-122.33558961, 47.60348817], angle=121.8,
    group="attraction", view=[0, -2, 12, 18.35, 58, -56], detail=95,
    replace=[[-36.6, -17.0, 36.6, 17.45]],
    lot=dict(ground=[-37.7, -18.1, 37.7, 18.4], surface="plaza"),
)

BRICK, ALLEY, SHADE = brick("9c5443"), brick("8f4e3f"), brick("8a4436")
BUFF = "b3a995"
STONE, TRIM = ashlar("ad9c80"), ashlar("cdb78f")
MARBLE = metal("29443d")
COPPER, COPPER_DARK = standing_seam("3f6656"), metal("2d4b40")
CAST = "b09c76"
IRON = metal("25292a")
ROOF, PALE, GREY = "c9c8c1", "d3d1ca", metal("9b9f9f")
FRAME = "24282a"
PANE, SHOP = glass("4c5a62"), glass("46545a")
LAMP, SHOP_LAMP = warm("56605f"), warm("6a6a5c")
AWNING = "4c5c6d"

E, BACK = 36.6, 17.45              # end walls and the Post Avenue wall
END, MID, BAY = -16.65, -16.35, -17.0    # First Avenue planes
J1, J0 = 19.6, 2.7                 # plan jogs, end pavilion and entrance bay
WELL, WELLS = 6.52, ((-20.0, -11.7), (11.7, 20.0))
WELL_Y = -.85
SHAFT = (-3.4, 3.6, 3.7, 10.1, 11.2)
DECK, PARAPET = 26.57, 28.08
DEPTH = .34

SECOND = (6.4, 10.7)
SHAFT_Z = (11.6, 22.6)
ATTIC = (23.6, 26.7)
UPPER = [(12.25, 14.75), (15.95, 18.45), (19.65, 22.15)]


def occupied(i, floor, face):
    return crc32(bytes((i, floor, face))) % 100 < 18


def plan(o=0.):
    """Street outline, counterclockwise from the Post / Columbia corner."""
    x, a, b = E + o, J1 + o, J0 + o
    return [(-x, BACK), (-x, END - o), (-a, END - o), (-a, MID - o), (-b, MID - o), (-b, BAY - o),
            (b, BAY - o), (b, MID - o), (a, MID - o), (a, END - o), (x, END - o), (x, BACK)]


def slab(w, a, b, z, top, out, tint, inner=-DEPTH, sides=True, cap=True, under=True):
    """The visible faces of a block set on a wall."""
    m = w.model
    p = w.pt
    m.quad(p(a, z, out), p(b, z, out), p(b, top, out), p(a, top, out), tint)
    if sides:
        m.quad(p(a, z, inner), p(a, z, out), p(a, top, out), p(a, top, inner), tint)
        m.quad(p(b, z, out), p(b, z, inner), p(b, top, inner), p(b, top, out), tint)
    if cap:
        m.quad(p(a, top, out), p(b, top, out), p(b, top, inner), p(a, top, inner), tint)
    if under:
        m.quad(p(a, z, inner), p(b, z, inner), p(b, z, out), p(a, z, out), tint)


def sash(m, w, s, z, top, width, lit, shop=False):
    pane = (SHOP_LAMP if lit else SHOP) if shop else (LAMP if lit else PANE)
    if not m.detail:
        w.panel(s, z, width, top - z, pane, .05)
        return
    h = top - z
    w.panel(s, z, width, h, FRAME, -.26)
    g, bar = width - .3, z + h * .70
    w.panel(s, z + .14, g, bar - z - .22, pane, -.22)
    w.panel(s, bar + .06, g, top - bar - .18, pane, -.22)


def zone(m, w, z, top, tint, centres, width, rows, face, lintel=TRIM, first=0):
    """One material zone: piers run through and windows sit back in depth."""
    if not m.detail:
        w.panel(w.length / 2, z, w.length, top - z, tint, 0)
    else:
        at = 0
        for c in centres:
            slab(w, at, c - width / 2, z, top, 0, tint, cap=False, under=False)
            at = c + width / 2
        slab(w, at, w.length, z, top, 0, tint, cap=False, under=False)
        for c in centres:
            low = z
            for a, b in rows:
                if a - low > .02:
                    slab(w, c - width / 2, c + width / 2, low, a, -.05, tint, sides=False, under=low > z)
                low = b
            if top - low > .02:
                slab(w, c - width / 2, c + width / 2, low, top, -.05, tint, sides=False, cap=False)
    for i, c in enumerate(centres):
        for j, (a, b) in enumerate(rows):
            sash(m, w, c, a, b, width, occupied(i, first + j, face))
            if lintel and top - b > .4:
                w.panel(c, b, width, .5, lintel, .03 if m.detail else .05)
            if m.detail:
                slab(w, c - width / 2 - .06, c + width / 2 + .06, a - .15, a, .1, TRIM, inner=-.2, sides=False)


def upper(m, w, centres, width, face, stone=False):
    zone(m, w, *SECOND, STONE, centres, width, [(7.15, 10.0)], face, None)
    zone(m, w, *SHAFT_Z, TRIM if stone else BRICK, centres, width, UPPER, face, first=1)
    zone(m, w, *ATTIC, TRIM if stone else BRICK, centres, width, [(23.95, 26.35)], face, None, 4)
    if m.detail:
        # Paired brick pilasters with pale capitals divide the attic windows.
        gaps = [(a + b) / 2 for a, b in zip(centres, centres[1:])]
        for c in gaps:
            for q in (-.36, .36):
                slab(w, c + q - .2, c + q + .2, 23.75, 26.25, .12, SHADE, inner=0, cap=False, under=False)
            slab(w, c - .66, c + .66, 26.25, 26.6, .18, TRIM, inner=0)


def fronts(m):
    f = 3.93
    spots = [
        (m.wall((-E, END), (-J1, END)), [2.65 + f * i for i in range(4)], 2.15, 0),
        (m.wall((-J1, MID), (-J0, MID)), [2.25 + f * i for i in range(4)], 1.95, 1),
        (m.wall((-J0, BAY), (J0, BAY)), [J0], 2.0, 2),
        (m.wall((J0, MID), (J1, MID)), [2.86 + f * i for i in range(4)], 1.95, 3),
        (m.wall((J1, END), (E, END)), [2.56 + f * i for i in range(4)], 2.15, 4),
    ]
    for w, centres, width, face in spots:
        upper(m, w, centres, width, face, face == 2)
    for w, centres, width, face in spots:
        street(m, w, face)
    length = BACK - END
    pitch = 3.62
    south = m.wall((-E, BACK), (-E, END))
    south_at = [2.35 + pitch * i for i in range(7)] + [length - 3.0]
    north = m.wall((E, END), (E, BACK))
    north_at = [length - s for s in south_at[::-1]]
    upper(m, south, south_at, 2.05, 5)
    upper(m, north, north_at, 2.05, 6)
    # Rough stone base on Columbia Street and the marble return at its corner.
    split = length - 5.6
    a = m.wall((-E, BACK), (-E, BACK - split))
    zone(m, a, 0, 6.4, STONE, south_at[:7], 2.05, [(1.25, 5.35)], 7, None)
    b = m.wall((-E, BACK - split), (-E, END))
    zone(m, b, 0, 6.4, MARBLE, [2.6], 2.3, [(.8, 3.3), (4.25, 5.5)], 8, None)
    # Storefronts on Marion Street under separate sloping awnings.
    zone(m, north, 0, 6.4, STONE, north_at, 2.3, [(.55, 5.3)], 9, None)
    for s in north_at[1:]:
        q = north.pt
        m.quad(q(s - 1.3, 3.3, 1.25), q(s + 1.3, 3.3, 1.25), q(s + 1.3, 5.2, .1), q(s - 1.3, 5.2, .1), AWNING)
        m.quad(q(s - 1.3, 5.19, .1), q(s + 1.3, 5.19, .1), q(s + 1.3, 3.29, 1.25), q(s - 1.3, 3.29, 1.25), AWNING)


def returns(m):
    """Short side walls where the entrance bay and end pavilions step forward."""
    skip = DEPTH if m.detail else 0
    for x, y, shaft in ((J0, BAY, TRIM), (J1, END, BRICK)):
        if y + skip >= MID:
            continue
        for z, top, tint in ((0, 11.6, STONE), (11.6, 26.98, shaft)):
            for side in (-1, 1):
                # The bay faces outward. The pavilions face the entrance.
                out = side if x == J0 else -side
                p, q = (side * x, y + skip), (side * x, MID)
                if out < 0:
                    p, q = q, p
                m.quad((*p, z), (*q, z), (*q, top), (*p, top), tint)


def street(m, w, face):
    """Shopfront, canopy line, gridded clerestory and a blank sign panel."""
    n = 1 if face == 2 else 4
    post = {0: MARBLE, 2: STONE}.get(face, CAST)
    span = w.length / n
    if not m.detail:
        w.panel(w.length / 2, 0, w.length, 6.4, post, 0)
    thick = 1.25 if face == 2 else .75 if face == 0 else .55
    if m.detail:
        slab(w, 0, w.length, 5.6, 6.4, .02, MARBLE if face == 0 else TRIM, sides=False, cap=False)
        slab(w, 0, w.length, 3.4, 4.2, -.04, IRON if face else MARBLE, sides=False)
        slab(w, 0, w.length, 0, .55, -.04, post, sides=False, under=False)
    for i in range(n + 1):
        a, b = max(0, span * i - thick / 2), min(w.length, span * i + thick / 2)
        if face == 2:
            a, b = (0, 1.2) if i == 0 else (w.length - 1.2, w.length)
        if m.detail:
            slab(w, a, b, 0, 5.6, .1, post, cap=False, under=False)
            if face in (1, 3, 4):
                slab(w, a - .06, b + .06, 0, .85, .2, post, inner=.1, under=False)
                slab(w, a - .06, b + .06, 5.15, 5.5, .22, post, inner=.1)
    for i in range(n):
        s = span * (i + .5)
        g = 2.8 if face == 2 else span - thick
        lit = face == 2 or (i * 3 + face * 5) % 7 < 2
        glazing = SHOP_LAMP if lit else SHOP
        out = -.22 if m.detail else .05
        w.panel(s, .55 if face != 2 else .1, g, 2.85 if face != 2 else 3.3, glazing, out)
        w.panel(s, 4.2, g, 1.4, SHOP, out)
        if m.detail:
            for k in range(1, 6):
                w.panel(s - g / 2 + g * k / 6, 4.2, .055, 1.4, IRON, -.18)
            w.panel(s, 4.87, g, .055, IRON, -.175)
            for k in (1, 2):
                w.panel(s - g / 2 + g * k / 3, .55, .09, 2.85, post if face != 0 else CAST, -.17)


def belts(m):
    """Stringcourses that wrap the three street fronts."""
    for z, top, out, tint in ((6.12, 6.42, .16, TRIM), (10.62, 10.98, .2, TRIM), (10.98, 11.62, .06, BRICK),
                              (11.4, 11.62, .2, TRIM), (22.6, 23.6, .06, TRIM), (23.32, 23.62, .28, TRIM)):
        if not m.detail and tint is TRIM and top - z < .31:
            continue
        band(m, plan(out), z, top, tint)
    band(m, plan(.06), 26.6, 26.98, TRIM)


def band(m, ring, z, top, tint, inner=None, cap=None):
    # The Post Avenue closing edge stays open against the brick wall.
    hole = inner or plan(-DEPTH)
    for i in range(len(ring) - 1):
        a, b, c, d = ring[i], ring[i + 1], hole[i + 1], hole[i]
        m.quad((*a, z), (*b, z), (*b, top), (*a, top), tint)
        m.quad((*a, top), (*b, top), (*c, top), (*d, top), cap or tint)
        m.quad((*d, z), (*c, z), (*b, z), (*a, z), tint)
    for i, j in ((0, 0), (-1, -1)):
        a, d = ring[i], hole[j]
        q = [(*d, z), (*a, z), (*a, top), (*d, top)]
        m.quad(*(q if i == 0 else q[::-1]), tint)


def cornice(m):
    inner = plan(-.75)
    band(m, plan(.38), 26.95, 27.22, COPPER_DARK, inner)
    band(m, plan(1.0), 27.38, 27.68, COPPER, inner)
    band(m, plan(1.15), 27.68, PARAPET, COPPER, inner)
    band(m, plan(.2), 27.2, 27.4, COPPER_DARK, inner)
    # Parapet seen from the roof.
    for a, b in zip(inner, inner[1:]):
        m.quad((*b, DECK), (*a, DECK), (*a, PARAPET), (*b, PARAPET), PALE)
    if m.detail:
        ring = plan(.2)
        for a, b in zip(ring, ring[1:]):
            w = m.wall(a, b)
            if w.length < 2:
                continue
            n = round(w.length / 1.22)
            for i in range(n):
                s = w.length * (i + .5) / n
                slab(w, s - .17, s + .17, 26.82, 27.38, .68, COPPER_DARK, inner=0, cap=False)


def shell(m):
    d = DEPTH if m.detail else 0
    front = plan(-d)
    # Backing behind the three street fronts. Their finish is drawn separately.
    if m.detail:
        for a, b in zip(front, front[1:]):
            m.quad((*a, 0), (*b, 0), (*b, PARAPET - .9), (*a, PARAPET - .9), FRAME)
    x = E
    s0, s1, n0, n1 = WELLS[0][0], WELLS[0][1], WELLS[1][0], WELLS[1][1]
    # Alley wall. Light wells open above the original two storeys.
    m.quad((x, BACK, 0), (-x, BACK, 0), (-x, BACK, WELL), (x, BACK, WELL), ALLEY)
    for a, b in ((-x, s0), (s1, n0), (n1, x)):
        m.quad((b, BACK, WELL), (a, BACK, WELL), (a, BACK, DECK + .3), (b, BACK, DECK + .3), ALLEY)
    for a, b in WELLS:
        m.quad((a, WELL_Y, WELL), (b, WELL_Y, WELL), (b, BACK, WELL), (a, BACK, WELL), GREY)
        m.quad((a, BACK, WELL), (a, WELL_Y, WELL), (a, WELL_Y, DECK), (a, BACK, DECK), BUFF)
        m.quad((a, WELL_Y, WELL), (b, WELL_Y, WELL), (b, WELL_Y, DECK), (a, WELL_Y, DECK), BUFF)
        m.quad((b, WELL_Y, WELL), (b, BACK, WELL), (b, BACK, DECK), (b, WELL_Y, DECK), BUFF)
        for q in (a, b):
            m.box(q + (-.12 if q == a else .12), (WELL_Y + BACK) / 2, DECK, .24, BACK - WELL_Y, .3, PALE, bottom=False)
    p = plan(-.75)
    roof = [(-x + .75, BACK)] + p[1:-1] + [(x - .75, BACK), (n1, BACK), (n1, WELL_Y), (n0, WELL_Y), (n0, BACK),
                                       (s1, BACK), (s1, WELL_Y), (s0, WELL_Y), (s0, BACK)]
    a, b, c, e, floor = SHAFT
    hole = [(a, c), (a, e), (b, e), (b, c)]
    m.cap(roof, DECK, ROOF, holes=[hole])
    for u, v in zip(hole, hole[1:] + hole[:1]):
        m.quad((*u, floor), (*v, floor), (*v, DECK), (*u, DECK), BUFF)
    m.cap(hole[::-1], floor, GREY)


def alley(m):
    w = m.wall((E, BACK), (-E, BACK))

    def pair(u, z, h, i, floor, width=1.05, gap=.72):
        for k, q in enumerate((-gap, gap)):
            s = E - (u + q)
            lit = occupied(i * 2 + k, floor, 10)
            if m.detail:
                w.panel(s, z - .1, width + .2, h + .2, FRAME, .03)
                w.panel(s, z + h + .1, width + .3, .26, SHADE, .05)
                w.panel(s, z - .24, width + .3, .14, TRIM, .05)
                w.panel(s, z, width, h * .52, LAMP if lit else PANE, .06)
                w.panel(s, z + h * .52 + .07, width, h * .48 - .07, LAMP if lit else PANE, .06)
            else:
                w.panel(s, z, width, h, LAMP if lit else PANE, .05)

    wings = [-33.4, -28.6, -23.4, -8.9, -4.6, -.2, 4.3, 8.8, 23.4, 28.2, 34.2]
    for i, u in enumerate(wings):
        for j, z in enumerate((7.6, 11.6, 15.35, 19.1, 23.0)):
            pair(u, z, 2.15, i, j)
    for i, u in enumerate([-33.4, -28.6, -23.4, -15.8, -8.9, -4.6, -.2, 4.3, 8.8, 15.8, 23.4, 28.2, 34.2]):
        pair(u, 3.25, 2.5, i, 6)
        s = E - u
        w.panel(s, .05, 2.7, 2.35, SHOP if i % 5 else SHOP_LAMP, .05)
        if m.detail:
            slab(w, s - 1.55, s + 1.55, 2.4, 2.75, .12, CAST, inner=0)
            for q in (-1.45, 0, 1.45):
                w.panel(s + q, .05, .2, 2.35, CAST, .09)
    # Tall flue on the Marion Street wing.
    m.box(31.5, BACK + .42, 0, 1.15, .84, 23.8, ALLEY, bottom=False)
    # Windows of the light wells.
    n = 4
    for a, b in WELLS:
        for face, x in enumerate((a, b)):
            q = m.wall((x, WELL_Y), (x, BACK)) if face == 0 else m.wall((x, BACK), (x, WELL_Y))
            for j in range(5):
                for i in range(n):
                    s = q.length * (i + .5) / n
                    lit = occupied(i + 5 * face, j, 12 + int(a > 0))
                    q.panel(s, 7.6 + 3.8 * j, 1.3, 2.05, LAMP if lit else PANE, .05)
                    if m.detail:
                        q.panel(s, 8.6 + 3.8 * j, 1.3, .08, FRAME, .07)
    if m.detail:
        for u in (-26.0, 1.95):
            escape(m, w, E - u)


def escape(m, w, s):
    """Iron landings and stair flights on Post Avenue."""
    levels = [7.35, 11.35, 15.1, 18.85, 22.75]
    for z in levels:
        slab(w, s - 1.9, s + 1.9, z - .09, z, 1.15, IRON, inner=.02)
        for h in (.5, 1.0):
            m.beam(w.pt(s - 1.9, z + h, 1.12), w.pt(s + 1.9, z + h, 1.12), .03, IRON, 3)
        for q in (-1.9, 0, 1.9):
            m.beam(w.pt(s + q, z, 1.12), w.pt(s + q, z + 1, 1.12), .03, IRON, 3)
    for i, (a, b) in enumerate(zip(levels, levels[1:])):
        t = 1 if i % 2 else -1
        for o in (.35, .85):
            m.beam(w.pt(s - 1.5 * t, a, o), w.pt(s + 1.5 * t, b, o), .05, IRON, 4)


def canopy(m):
    """Iron and glass awning on First Avenue, broken by the entrance vault."""
    y, z = END - .12, 3.55
    for a, b, tip in ((-E + .2, -2.35, -20.05), (2.35, E + .9, -20.05)):
        c, w = (a + b) / 2, b - a
        m.box(c, (y + tip) / 2, z, w, y - tip, .1, IRON if not m.detail else metal("5d6d6b"))
        m.box(c, tip, z - .16, w, .14, .42, IRON)
        for x in (a, b):
            m.box(x, (y + tip) / 2, z - .14, .12, y - tip, .36, IRON)
        if m.detail:
            n = round(w / 1.4)
            for i in range(1, n):
                m.box(a + w * i / n, (y + tip) / 2, z + .1, .07, y - tip, .09, IRON, bottom=False)
            k = 5
            for i in range(k):
                x = a + w * (i + .5) / k
                m.beam((x, tip + .1, z + .2), (x, END if abs(x) > J1 else MID, 6.0), .045, IRON, 3)
    n = 10 if m.detail else 6
    r, tip = 2.2, -20.6
    arc = [(r * cos(pi * i / n), 3.45 + 1.4 * sin(pi * i / n)) for i in range(n + 1)]
    for (a, za), (b, zb) in zip(arc, arc[1:]):
        m.quad((a, tip, za), (a, BAY, za), (b, BAY, zb), (b, tip, zb), IRON)
        m.quad((a, tip, za - .05), (b, tip, zb - .05), (b, BAY, zb - .05), (a, BAY, za - .05), IRON)
        m.tri((0, tip + .1, 3.45), (b, tip + .1, zb), (a, tip + .1, za), SHOP)
        if m.detail:
            m.beam((a, tip, za), (b, tip, zb), .07, IRON, 4)
            m.beam((0, tip, 3.45), (b, tip, zb), .025, IRON, 3)
    m.beam((-r, tip, 3.45), (r, tip, 3.45), .08, IRON, 4)
    if m.detail:
        m.light(0, -19, 3.2, 5, "ffbf84")


def rooftop(m):
    # Two joined penthouses. The taller one is the elevator house.
    m.box(-.2, -1.5, DECK, 8.3, 10.7, 31.55 - DECK, "a3a097", top=ROOF, bottom=False)
    m.box(-7.6, 8.35, DECK, 8.5, 18.15, 29.72 - DECK, ALLEY, top=ROOF, bottom=False)
    if m.detail:
        ring = [(-4.35, -6.85), (3.95, -6.85), (3.95, 3.85), (-4.35, 3.85)]
        m.edge(ring, 31.6, .1, GREY, 4)
        m.edge([(-11.85, -.7), (-3.35, -.7), (-3.35, 17.4), (-11.85, 17.4)], 29.77, .1, PALE, 4)
    for wall, n in ((m.wall((-11.85, 17.425), (-11.85, -.725)), 6), (m.wall((-3.35, 3.85), (-3.35, 17.425)), 4)):
        for i in range(n):
            wall.panel(wall.length * (i + .5) / n, 27.35, .9, 1.65, LAMP if i == 2 else PANE, .05)
    post = m.wall((-3.35, 17.425), (-11.85, 17.425))
    for s in (1.4, 4.25, 7.1):
        post.panel(s, 27.35, 1.5 if s == 4.25 else .9, 1.65, PANE, .05)
    # Glazed skylights above the two stair halls.
    for x in (-22.9, 23.5):
        y, a, b = -4.7, 3.0, 2.2
        m.box(x, y, DECK, 2 * a, 2 * b, .75, GREY, top=False, bottom=False)
        z, top = DECK + .75, DECK + 1.9
        low = [(x - a, y - b, z), (x + a, y - b, z), (x + a, y + b, z), (x - a, y + b, z)]
        p, q = (x - 1.5, y, top), (x + 1.5, y, top)
        g = glass("8fa3a6")
        m.quad(low[0], low[1], q, p, g)
        m.quad(low[2], low[3], p, q, g)
        m.tri(low[1], low[2], q, g)
        m.tri(low[3], low[0], p, g)
        if m.detail:
            for i in range(1, 5):
                u = x - 1.5 + 3 * i / 5
                v = x - a + 2 * a * i / 5
                m.beam((v, y - b, z + .03), (u, y, top + .03), .04, GREY, 3)
                m.beam((v, y + b, z + .03), (u, y, top + .03), .04, GREY, 3)
    m.box(10.75, 9.45, DECK, 1.35, 1.4, 30.5 - DECK, SHADE, bottom=False)
    m.box(32.5, 13.5, DECK, 3.2, 2.4, 1.85, GREY, bottom=False)
    m.box(-9.5, -11.6, DECK, 7.4, 2.7, 1.2, GREY, bottom=False)
    if m.detail:
        for x, y, w, d, h in ((4.9, -8.4, 1.5, 1.3, 1.6), (33, -12.5, 2, 1.5, 1.4), (-1, -12.6, 6, 1.2, 1.4),
                              (15, -9, 1.6, 1.6, .9), (-30, 6, 1.3, 1.3, .8), (28, 6, 1.4, 1.4, .8)):
            m.box(x, y, DECK, w, d, h, GREY, bottom=False)


def build(m):
    shell(m)
    fronts(m)
    returns(m)
    belts(m)
    cornice(m)
    alley(m)
    canopy(m)
    rooftop(m)
