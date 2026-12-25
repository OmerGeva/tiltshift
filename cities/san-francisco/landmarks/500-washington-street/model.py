"""500 Washington Street, the former Pacific Lumber Company headquarters. Local metres.

+Y runs north along Sansome Street, +X faces Sansome. A six-sided brick tower
stands on a two-storey base cut by a diagonal paseo. Five-storey wings fill part
of the two clipped corners, and the rest is a deep void under the upper floors.
Outline, levels and roof plan come from the surveys in source.json. Window
profiles, recess depth and shopfronts are original simplified forms.
"""
from math import hypot
from art import brick, edges, glass, metal, warm, window

PLACE = dict(name="500 Washington Street", at=[-122.402086, 37.7959704], angle=9.35,
             group="building", view=[0, 0, 15, 18.6, 56, 322], detail=60,
             replace=[[(-20.4, -20.2), (-9.9, -20.4), (-4.9, -15.2), (.4, -20.6),
                       (19.8, -20.6), (19.8, -1), (15, 4.2), (19.6, 9), (19.6, 20.1),
                       (-16.4, 20.3), (-16.4, 18.8), (-19.3, 18.8), (-19.3, -13.8), (-20.4, -15.1)]])

TOWER = [(0, -21), (20.2, -21), (20.2, -.7), (.5, 19.2), (-19.7, 19.2), (-19.7, -1.2)]
WEST = [(-20.9, -20.7), (-9.7, -20.8), (-4.9, -16), (15.4, 4.1), (20, 8.8), (20, 20.6),
        (-16.8, 20.8), (-16.8, 19.25), (-19.7, 19.25), (-19.7, -14.1), (-20.9, -15.3)]
CORNER = [(0, -21), (20.2, -21), (20.2, -.7)]
NE_WING = [(11.3, 8.3), (13.9, 11.1), (13.9, 19.2), (.5, 19.2)]
SW_WING = [(-8.9, -12.1), (-19.7, -1.2), (-19.7, -14.5), (-11.1, -14.5)]
# Open pockets under floor six: street corner pier, back wall, wing.
NE_VOID = [(19.2, .3), (11.3, 8.3), (7.8, 4.8), (15.7, -3.2)]
SW_VOID = [(-8.9, -12.1), (-1, -20), (2.5, -16.5), (-5.4, -8.6)]
PENT = [(1.8, -16.4), (15.5, -16.4), (15.5, -2.5), (-1.4, 14.5), (-15, 14.5), (-15, .5)]

BASE = 8.75
STOREY = 3.87
SOFFIT = 18.8
WING, WING_RIM = 20.4, 21.35
ROOF, RIM = 32.0, 33.0
PENT_ROOF, PENT_RIM = 36.45, 37.55
HIGH = 2.25                 # window opening
FOLD = .95                  # depth of the glass at each jamb

BRICK = brick("8a5a4e")
PIER = brick("7c5045")
SHADE = "513831"
COPING = "9c6557"
PANE = glass("33424e")
PANE2 = glass("40525f")
DARK = glass("232c33")
BRONZE = metal("5d4743")
TRIM = metal("b7b2ac")
CREAM = "d8cfbd"
SCREEN = metal("bdb1a6")
PLANT = metal("868b8c")
WARM = warm("d3a56c")
COOL = window("9aa39f")


def inset(ring, d):
    out = []
    for i, (x, y) in enumerate(ring):
        a, b = ring[i - 1], ring[(i + 1) % len(ring)]
        n = []
        for p, q in ((a, (x, y)), ((x, y), b)):
            u, v = q[0] - p[0], q[1] - p[1]
            k = hypot(u, v)
            n.append((-v / k, u / k))
        s = 1 + n[0][0] * n[1][0] + n[0][1] * n[1][1]
        out.append((x + d * (n[0][0] + n[1][0]) / s, y + d * (n[0][1] + n[1][1]) / s))
    return out


def ledge(k):
    return BASE + STOREY * k


def room(face, k, i):
    """A scattered set of occupied rooms, the same at both scales."""
    n = (face * 7919 + k * 10473 + (i // 2) * 12997 + 311) % 101
    if n < 11 or (face * 31 + k * 57 + i * 83 + k * i * 13) % 100 < 7:
        return WARM if (k + i) % 3 else COOL
    return None


def flat(m, w, z, top, tint=BRICK):
    w.panel(w.length / 2, z, w.length, top - z, tint, 0)


def folded(m, w, face, n, first, last, bottom, top):
    """Brick grid with a prow of glass folded into every deep opening."""
    margin = .75
    pitch = (w.length - 2 * margin) / n
    half = pitch / 2 - .27
    if not m.detail:
        flat(m, w, bottom, top)
    else:
        # Corner strips sit in the wall plane, the slim piers just behind it.
        for s in (margin / 2 + .13, w.length - margin / 2 - .13):
            w.panel(s, bottom, margin + .27, top - bottom, BRICK, 0)
        for i in range(1, n):
            w.panel(margin + i * pitch, bottom, .54, top - bottom, PIER, -.28)
    for i in range(n):
        s = margin + (i + .5) * pitch
        if m.detail:
            a, b = s - half, s + half
            # Brick bands between the openings, with splayed ends.
            stops = [bottom] + [z for k in range(first, last + 1)
                                for z in (ledge(k), ledge(k) + HIGH)] + [top]
            for z, h in zip(stops[::2], stops[1::2]):
                w.panel(s, z, 2 * half - .3, h - z, BRICK, 0)
                m.quad(w.pt(a, z, -.28), w.pt(a + .15, z, 0), w.pt(a + .15, h, 0), w.pt(a, h, -.28), PIER)
                m.quad(w.pt(b - .15, z, 0), w.pt(b, z, -.28), w.pt(b, h, -.28), w.pt(b - .15, h, 0), PIER)
            for s0, flip in ((a, False), (b, True)):
                p, q = (s0, 0 if i == 0 and not flip or i == n - 1 and flip else -.28), (s0, -FOLD)
                if not flip:
                    p, q = q, p
                m.quad(w.pt(q[0], stops[1], q[1]), w.pt(p[0], stops[1], p[1]),
                       w.pt(p[0], stops[-2], p[1]), w.pt(q[0], stops[-2], q[1]), PIER)
        for k in range(first, last + 1):
            z, light = ledge(k), room(face, k, i)
            if m.detail:
                h = z + HIGH
                l, c, r = (a, -FOLD), (s, -.3), (b, -FOLD)
                for e, (p, q) in enumerate(((l, c), (c, r))):
                    lit = light if light and (k + i + e) % 3 else None
                    m.quad(w.pt(p[0], z, p[1]), w.pt(q[0], z, q[1]), w.pt(q[0], h, q[1]),
                           w.pt(p[0], h, p[1]), lit or (PANE, PANE2)[e])
                m.quad(w.pt(a, z, -FOLD), w.pt(a, z, 0), w.pt(b, z, 0), w.pt(b, z, -FOLD), COPING)
                m.quad(w.pt(a, h, 0), w.pt(a, h, -FOLD), w.pt(b, h, -FOLD), w.pt(b, h, 0), SHADE)
                w.panel(s, z, .09, HIGH, TRIM, -.27)
            else:
                w.panel(s, z, 2 * half - .1, HIGH, PANE, .05)
                if light:
                    w.panel(s - half / 2, z + .1, half - .15, HIGH - .2, light, .1)


def paired(m, w, face, n, first, last, start=0, stop=None, wide=2.1):
    """Flush pairs of panes on the clipped sides."""
    stop = w.length if stop is None else stop
    for i in range(n):
        s = start + (stop - start) * (i + .5) / n
        for k in range(first, last + 1):
            z, light = ledge(k) + .1, room(face, k, i)
            if m.detail:
                w.panel(s, z - .06, wide + .14, 2.12, TRIM, .03)
                for e in (-1, 1):
                    lit = light if light and (k + i) % 2 == (e > 0) else None
                    w.panel(s + e * wide / 4, z, wide / 2 - .07, 2.0, lit or PANE, .06)
            else:
                w.panel(s, z, wide, 2.0, PANE, .05)
                if light:
                    e = 1 if (k + i) % 2 else -1
                    w.panel(s + e * wide / 4, z, wide / 2 - .07, 2.0, light, .1)


def rim(m, ring, deck, top, width, tint, wall, roof, holes=()):
    inner = inset(ring, width)
    m.cap(ring, top, tint, [inner[::-1]])
    m.sides(inner[::-1], deck, inner[::-1], top, wall)
    m.cap(inner, deck, roof, holes)


def tower(m):
    walls = m.walls(TOWER)        # south, east, north-east, north, west, south-west
    folded(m, walls[0], 0, 8, 0, 5, 8.2, RIM)
    folded(m, walls[1], 1, 8, 0, 5, 8.2, RIM)
    folded(m, walls[3], 3, 8, 0, 5, BASE - .5, RIM)
    folded(m, walls[4], 4, 8, 0, 5, BASE - .5, RIM)
    for f in (2, 5):
        flat(m, walls[f], SOFFIT, RIM)
        paired(m, walls[f], f, 8, 3, 5, .8, walls[f].length - .8)
        if m.detail:
            w = walls[f]
            for k in (4, 5):
                w.panel(w.length / 2, ledge(k) - .85, w.length, .07, SHADE, .025)
    rim(m, TOWER, ROOF, RIM, .55, COPING, BRICK, CREAM)


def wing(m, ring, outer, face):
    m.cap(ring, WING, "95655a")
    for j, i in enumerate(outer):
        w = m.wall(ring[i], ring[(i + 1) % 4])
        if w.length < 5:
            flat(m, w, BASE, WING_RIM)
            paired(m, w, face + j, 1, 0, 2, wide=2.2)
        else:
            folded(m, w, face + j, round(w.length / 2.6), 0, 2, BASE - .5, WING_RIM)
        w.box(w.length / 2, WING, w.length, .4, WING_RIM - WING, BRICK, -.21, top=COPING)


def void(m, ring, w, start, face):
    """The open pocket: soffit, side returns and a glazed back wall."""
    m.cap(ring[::-1], SOFFIT, SHADE)
    a, b, c, d = ring            # a and b on the facade, c and d behind them
    for p, q, tint in ((a, d, BRICK), (d, c, BRICK), (c, b, BRICK)):
        m.wall(p, q).panel(hypot(q[0] - p[0], q[1] - p[1]) / 2, BASE,
                           hypot(q[0] - p[0], q[1] - p[1]), SOFFIT - BASE, tint, 0)
    back = m.wall(d, c)
    for k in range(3):
        n = 4
        for i in range(n):
            s = back.length * (i + .5) / n
            h = min(HIGH, SOFFIT - ledge(k) - .15)
            back.panel(s, ledge(k) + .1, back.length / n - .45, h - .1,
                       room(face, k, i) or DARK, .05)
    # Brick pier at the street corner, in the plane of the tower above.
    w.panel(start, BASE - .55, 1.42, SOFFIT - BASE + .55, BRICK, 0)


def shops(m, w, n, face, top=8.2, margin=0):
    """Two storeys of glass between brick piers, joined by a bronze band."""
    pitch = (w.length - .9) / n
    for i in range(n + 1):
        w.box(.45 + i * pitch, -1, .9, .8, top + 1, PIER, -.4, top=False)
    for i in range(n):
        s, wide = .45 + (i + .5) * pitch, pitch - .9
        light = (face * 5 + i * 3) % 4
        for z, h, on in ((.35, 3.55, light == 1), (5.2, 2.8, light == 3)):
            w.panel(s, z, wide, h, PANE2, -.62)
            if on:
                w.panel(s - wide / 4, z + .1, wide / 2 - .15, h - .2, WARM, -.58)
        w.panel(s, -1, wide, 1.35, SHADE, -.6)
        if m.detail:
            p = [w.xy(s - wide / 2, -.6), w.xy(s - wide / 2 + .7, -.12),
                 w.xy(s + wide / 2 - .7, -.12), w.xy(s + wide / 2, -.6)]
            for a, b in zip(p, p[1:]):
                m.quad((*a, 3.9), (*b, 3.9), (*b, 5.2), (*a, 5.2), BRONZE)
            for z, up in ((3.9, False), (5.2, True)):
                q = [(*v, z) for v in p]
                m.quad(*(q if up else q[::-1]), BRONZE)
            for e in (-.5, 0, .5):
                w.panel(s + e * wide * .66, .35, .07, 3.55, BRONZE, -.55)
            w.panel(s, 5.2, .07, 2.8, BRONZE, -.55)
            m.quad(w.pt(s - wide / 2, top, 0), w.pt(s - wide / 2, top, -.8),
                   w.pt(s + wide / 2, top, -.8), w.pt(s + wide / 2, top, 0), SHADE)
        else:
            w.panel(s, 3.9, wide, 1.3, BRONZE, -.15)


def base(m):
    # Street corner block under the tower.
    w = m.walls(CORNER)
    shops(m, w[0], 4, 0)
    shops(m, w[1], 4, 1)
    arcade = [w[2], m.wall(WEST[1], WEST[2]), m.wall(WEST[2], WEST[3]), m.wall(WEST[3], WEST[4])]
    # Paseo walls, a low glazed storey under brick.
    for f, side in enumerate(arcade):
        flat(m, side, -1, BASE, PIER)
        n = max(1, round(side.length / 4.6))
        for i in range(n):
            s = side.length * (i + .5) / n
            side.panel(s, .3, side.length / n - 1.1, 3.1, DARK, .05)
            if (f + i) % 3 == 0:
                side.panel(s, .45, 1.2, 2.7, WARM, .09)
            if m.detail:
                side.panel(s, 3.4, side.length / n - 1.1, .45, BRONZE, .06)
    # Floor and ceiling of the covered part.
    lane = [(-4.9, -16), (0, -21), (20.2, -.7), (15.4, 4.1)]
    m.cap(lane[::-1], 8.2, SHADE)
    m.cap(lane, BASE, "b9b3aa")
    for a, b in ((lane[0], lane[1]), (lane[2], lane[3])):
        side = m.wall(a, b)
        side.panel(side.length / 2, 8.2, side.length, BASE - 8.2, BRICK, .01)
    m.cap([(-9.7, -20.8), (0, -21), (20.2, -.7), (20, 8.8)], .05, "8d8178")
    # Bronze beam across each mouth.
    for a, b in (((-9.7, -20.6), (0, -20.8)), ((20, -.7), (19.8, 8.8))):
        side = m.wall(a, b)
        side.box(side.length / 2, 4.0, side.length, .5, 1.15, BRONZE, -.25)
    # Low west and north block.
    walls = m.walls(WEST)
    for i in (0, 4):
        shops(m, walls[i], 3, 2 + i, 8.0)
        flat(m, walls[i], 8.0, 9.5)
    for i in (5, 6, 7, 8, 9, 10):
        flat(m, walls[i], -1, 9.3 if i != 8 else BASE)
    m.cap(WEST, BASE, "b9b3aa")
    for i in (0, 1, 3, 4, 5, 9, 10):
        w, h = walls[i], 9.5 if i in (0, 4) else 9.3
        w.box(w.length / 2, BASE, w.length, .36, h - BASE, BRICK, -.19, top=COPING)
    for x, y, s in ((-2.3, -19.6, 0), (18.7, 4.0, 0)):
        m.light(x, y, 3.2, 5.5, "ffc98d")


def penthouse(m):
    # Two triangular wells hold the cooling plant beside a solid north-west room.
    north = [(-8.9, 9.6), (-7, 9.6), (-3.9, 12.6), (-5, 14), (-8.9, 14)]
    west = [(-14.5, 5.2), (-13, 3), (-10, 5.8), (-10, 8.2), (-14.5, 8.2)]
    m.sides(PENT, ROOF, PENT, PENT_RIM, SCREEN)
    rim(m, PENT, PENT_ROOF, PENT_RIM, .45, "cfc6b8", SCREEN, CREAM, [north[::-1], west[::-1]])
    for well in (north, west):
        m.sides(well[::-1], ROOF + .05, well[::-1], PENT_ROOF, SCREEN)
        m.cap(well, ROOF + .05, "5a5d5d")
    for x, y, w, d in ((-7.2, 12.1, 2.6, 3.0), (-12.2, 6.8, 3.6, 2.0)):
        m.box(x, y, ROOF + .05, w, d, 3.6, PLANT, bottom=False)
        if m.detail:
            for e in (-.75, .75):
                c = (x, y + e) if d > w else (x + e, y)
                m.column(*c, 35.65, .55, .22, metal("4a5052"), 8)
    # Steel platform with an air unit near the middle of the roof.
    m.box(1.9, -2.6, 37.1, 3.6, 3.5, .18, PLANT)
    m.box(1.6, -2.4, 37.28, 2.2, 1.7, .85, metal("a6aaa8"), bottom=False)
    for x in (.3, 3.5):
        for y in (-4.1, -1.1):
            m.box(x, y, PENT_ROOF, .16, .16, .65, PLANT, top=False, bottom=False)
    for x, y, h in ((.3, -.9, 40.0), (3.2, -4.3, 39.3)):
        m.box(x, y, 37.28, .14, .14, h - 37.28, PLANT, bottom=False)
    if m.detail:
        for x, y in ((-7.1, 4.4), (-5.1, 6.4), (-.4, 4.9), (.8, 2.8), (-5.5, 0), (6.2, -6.8),
                     (12.2, -13.4), (8.9, -13.4), (5, -15), (7.7, -15)):
            m.column(x, y, PENT_ROOF, .42, .6, metal("c9c6bd"), 8)
        for w in (m.wall(PENT[5], PENT[0]),):
            for s in (7.6, 15.6):
                w.panel(s, 32.9, 2.3, 2.6, metal("9d948c"), .04)


def build(m):
    base(m)
    tower(m)
    # Ring sides that face the street: chamfer, long face, party side.
    wing(m, NE_WING, (0, 1, 2), 6)
    wing(m, SW_WING, (1, 2, 3), 9)
    ne, sw = m.wall(TOWER[2], TOWER[3]), m.wall(TOWER[5], TOWER[0])
    void(m, NE_VOID, ne, .71, 12)
    void(m, SW_VOID, sw, sw.length - .71, 13)
    penthouse(m)
