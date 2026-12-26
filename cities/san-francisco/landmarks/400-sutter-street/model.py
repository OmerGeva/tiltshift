"""400 Sutter Street, a white four-storey corner building of 1907.

Local metres: -Y faces Sutter Street, +X faces Stockton Street. The object is
turned 9.23 degrees to the block grid. See source.json for evidence.
"""
from art import ashlar, glass, metal, window

# DataSF footprint, counterclockwise from the southwest corner.
PLAN = [(-9.95, -14.1), (9.93, -14.1), (9.94, 14.1), (-9.91, 14.1)]
PLACE = dict(name="400 Sutter Street", at=[-122.4072312, 37.7896268], angle=9.23,
             group="building", view=[1, -2, 8, 19.75, 52, -42], detail=60, replace=[PLAN])

W, E, S, N = -9.95, 9.15, -14.2, 13.6
ROOF, DEEP = 15.9, .34
WALL, TRIM, SIDE = ashlar("e9e6dd"), "f1eee6", "d9d6cc"
SHADE, DARK, FRAME = "c9c6bc", "343a40", "555d62"
PANE, SHOP = glass("43525b"), glass("354650")
UNIT, UNIT_TOP = metal("a9afb0"), "c0c4c3"

# Upper windows: sill height and glass height for floors 2, 3 and 4.
FLOORS = [(6.35, 2.05), (9.3, 2.1), (12.05, 2.1)]
WIDE, NARROW = 2.3, 1.02
# Sutter has five pairs. Stockton alternates four pairs with three single sashes.
SUTTER = [(1.0 + 3.42 * (i + .5), WIDE) for i in range(5)]
STOCKTON, _s = [], .1
for _i in range(7):
    _cell = 2.6 if _i % 2 else 4.95
    STOCKTON.append((_s + _cell / 2, NARROW if _i % 2 else WIDE))
    _s += _cell
# Occupied rooms: floor, bay, sash (-1 left, 1 right, 0 single), interior tint.
LIT_S = {(0, 3, 1): "7a6b52", (1, 1, -1): "6f654f", (2, 4, -1): "75674f"}
LIT_E = {(0, 5, 0): "6f654f", (1, 2, 1): "7a6b52", (1, 6, -1): "6a614e", (2, 0, -1): "75674f"}


def ring(out):
    """The plan pushed out over the two streets only."""
    return [(W + .01, S - out), (E + out, S - out), (E + out, N - .01), (W + .01, N - .01)]


def shell(m):
    core = [(W, S + DEEP), (E - DEEP, S + DEEP), (E - DEEP, N), (W, N)]
    m.sides(core, -1, core, ROOF, SIDE)
    m.cap([(W, S), (E, S), (E, N), (W, N)], ROOF, "d3d2cc")
    # Belt course over the shops, then the architrave and deep cornice.
    for out, a, b in ((.3, 4.86, 5.12), (.58, 5.12, 5.5), (.16, 14.42, 14.66),
                      (.34, 15.08, 15.38), (.72, 15.38, 15.88)):
        m.prism(ring(out), a, b, TRIM, bottom=True)
    # The gutter edge rises outward from the roof, as in the laser profile.
    o, x, y = .86, E - .65, S + .75
    a, b, c = (W, S - o), (E + o, S - o), (E + o, N)
    p, q, r = (W, y), (x, y), (x, N)
    for u, v, j, k in ((a, b, p, q), (b, c, q, r)):
        m.quad((*u, 15.88), (*v, 15.88), (*v, 16.4), (*u, 16.4), TRIM)
        m.quad((*u, 16.4), (*v, 16.4), (*k, ROOF + .04), (*j, ROOF + .04), TRIM)
    m.prism([(W, S - o), (E + o, S - o), (E + o, N), (W, N)], 15.87, 15.88, TRIM, cap=False, bottom=True)
    m.quad((W, S - o, 15.88), (W, S - o, 16.4), (W, y, ROOF), (W, y, ROOF - .02), TRIM)
    m.quad((E + o, N, 15.88), (x, N, ROOF - .02), (x, N, ROOF), (E + o, N, 16.4), TRIM)
    # Low copings on the west and north party walls.
    m.box(W + .2, (S + N) / 2 + .4, ROOF, .4, N - S - .8, .35, TRIM, bottom=False)
    m.box((W + x) / 2 + .2, N - .2, ROOF, x - W - .4, .4, .35, TRIM, bottom=False)


def upper(m, w, bays, lit):
    """Piers and spandrels stand in front of recessed sashes."""
    L, back = w.length, -DEEP + .03
    at = 0
    for s, width in bays + [(L, 0)]:
        end = s - width / 2
        w.box((at + end) / 2, 5.5, end - at, DEEP, 8.92, WALL, -DEEP / 2)
        at = s + width / 2
    for i, (s, width) in enumerate(bays):
        low = 5.5
        for f, (z, h) in enumerate(FLOORS):
            w.box(s, low, width, DEEP, z - low, WALL, -DEEP / 2)
            low = z + h
            w.panel(s, z, width, h, PANE, back)
            wide = width > 2
            for side in ((-1, 1) if wide else (0,)):
                tint = lit.get((f, i, side))
                if tint:
                    w.panel(s + side * .59, z + .1, .88, h - .2, window(tint), back + .025)
            if wide:
                w.box(s, z, .22, .16, h, TRIM, -.2)
            if m.detail:
                w.box(s, z - .16, width + .3, .3, .16, TRIM, .02)
                w.panel(s, z + h * .5, width, .07, FRAME, back + .05)
                for e in (-1, 1):
                    w.panel(s + e * (width / 2 - .035), z, .07, h, FRAME, back + .05)
        w.box(s, low, width, DEEP, 14.42 - low, WALL, -DEEP / 2)
    # Shallow giant pilasters flank every paired bay.
    for s, width in bays:
        if width < 2:
            continue
        for e in (-1, 1):
            p = s + e * (width / 2 + .32)
            w.box(p, 5.5, .46, .12, 8.92, TRIM, .06)
            if m.detail:
                w.box(p, 13.72, .6, .26, .2, TRIM, .13)
                w.box(p, 13.92, .52, .2, .5, TRIM, .1)
                w.box(p, 5.5, .58, .28, .62, TRIM, .14)
                w.box(p, 6.12, .5, .2, .22, TRIM, .1)


def shops(m, w, bays, doors, lit):
    L, back, top = w.length, -DEEP + .03, 3.95
    at = 0
    for s, width in bays + [(L, 0)]:
        end = s - width / 2
        w.box((at + end) / 2, -1, end - at, DEEP, 5.86, WALL, -DEEP / 2)
        at = s + width / 2
    for i, (s, width) in enumerate(bays):
        w.box(s, top, width, DEEP, 4.86 - top, WALL, -DEEP / 2)
        w.panel(s, -1, width, 1.42 if i not in doors else 1.1, DARK, back + .04)
        w.panel(s, .1, width, top - .1, SHOP, back)
        if i in lit:
            w.panel(s + lit[i], .75, 1.05, 2.0, window("7d7059"), back + .025)
        if m.detail:
            w.box(s, 2.98, width, .1, .12, FRAME, back + .07)
            n = 2 if i in doors else 3
            for k in range(n + 1):
                w.box(s - width / 2 + .05 + (width - .1) * k / n, .1, .08, .1, top - .1, FRAME, back + .07)
            if i in doors:
                for e in (-.13, .13):
                    w.box(s + e, .95, .04, .06, .7, metal("b9bdbd"), back + .13)


def fronts(m):
    south, east = m.wall((W, S), (E, S)), m.wall((E, S), (E, N))
    upper(m, south, SUTTER, LIT_S)
    upper(m, east, STOCKTON, LIT_E)
    shops(m, south, [(s, 2.75) for s, _ in SUTTER], (0, 4), {1: .8, 3: -.8})
    wide = [(s, 3.1) for s, b in STOCKTON if b > 2]
    wide[-1] = (wide[-1][0], 2.1)
    shops(m, east, wide, (3,), {1: -.9})
    # Blank fascia panels on the two streets at the corner.
    south.box(SUTTER[4][0], 4.08, 2.6, .12, .6, DARK, .06)
    east.box(STOCKTON[0][0], 4.08, 2.9, .12, .6, DARK, .06)
    # A blank blade panel by the northern Stockton bay, from laser returns.
    east.box(23.2, 6.9, .14, .9, 4.0, DARK, .72)
    for z in (7.3, 10.4):
        east.box(23.2, z, .07, .3, .07, FRAME, .15)
    # Small dark windows on the north light court.
    north = m.wall((E, N), (W, N))
    for s in (2.6, 16.4):
        for z, h in FLOORS:
            north.panel(s, z, 1.5, h - .3, PANE, .03)
            if m.detail:
                north.box(s, z - .12, 1.7, .16, .12, TRIM, .08)


def box(m, x0, x1, y0, y1, z, top, paint=UNIT, cap=UNIT_TOP):
    m.box((x0 + x1) / 2, (y0 + y1) / 2, z, x1 - x0, y1 - y0, top - z, paint, top=cap, bottom=False)


def rooftop(m):
    # Stair and lift penthouses against the north wall.
    box(m, -5, 1.1, 10, 13.2, ROOF, 18.62, SIDE, "d8d7d1")
    box(m, 1.1, 5.25, 9.75, 13.2, ROOF, 20.58, SIDE, "d8d7d1")
    box(m, 2, 3.5, 7.6, 9.75, ROOF, 17.5)
    # Long duct, make-up air unit, condensers and the low cross duct.
    box(m, -7.85, -6.35, 5.5, 11, ROOF, 18.82)
    box(m, -3.75, 1.1, 1.25, 3.5, ROOF + .3, 18.38)
    box(m, 1.35, 2.35, .7, 2.2, ROOF, 17.6)
    box(m, 1.35, 2.35, 2.5, 4.1, ROOF, 17.8)
    box(m, -7.5, -6.3, .5, 2.2, ROOF, 17.5)
    box(m, -8.5, -.75, -4.6, -3.4, ROOF + .3, 17.15)
    box(m, -8.5, -7, -3.1, -1.6, ROOF, 17.2)
    # Three antenna frames, each with three panels.
    for pts in ([(4.55, -3.9), (4.7, -5.3), (4.95, -6.65)], [(2.25, -7.6), (1.6, -8.4), (.9, -9.15)],
                [(-1.2, -9.3), (-1.75, -8.4), (-2.3, -7.45)]):
        (x0, y0), (x1, y1) = pts[0], pts[-1]
        ang = .18 if x0 > 4 else (.82 if x0 > 0 else -1.03)
        for x, y in pts:
            m.box(x, y, 16.9, .34, .34, 1.95, "e2e2dd", ang)
            if m.detail:
                m.beam((x, y, ROOF), (x, y, 16.9), .05, "8c9395", 4)
        for z in (16.75, 17.05) if m.detail else (16.75,):
            m.beam((x0, y0, z), (x1, y1, z), .05, "8c9395", 4)
    if m.detail:
        # Guard rail set back from the cornice.
        path = [(7.15, 13.1), (7.15, 6), (7.15, -.5), (7.15, -6.5), (7.15, -12), (2, -12), (-3.5, -12), (-9.1, -12)]
        for z in (16.5, 17.05):
            m.rail([(*p, z) for p in path], .03, "8f9698", 3)
        for x, y in path:
            m.beam((x, y, ROOF), (x, y, 17.05), .03, "8f9698", 3)
        for x in (-2.5, -.2):
            m.column(x, 2.38, 18.38, .75, .08, metal("596166"), 12)
        for z in (16.7, 17.1, 17.5, 17.9):
            m.box(-1.32, 2.38, z, 4.9, 2.3, .05, metal("7e8789"), bottom=False)
        m.box(-2, 9.98, ROOF, .95, .06, 2.05, FRAME, bottom=False)


def build(m):
    shell(m)
    fronts(m)
    rooftop(m)
