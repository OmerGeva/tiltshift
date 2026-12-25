"""Sultan Mosque, Singapore. The Muscat Street entrance is on the negative Y side.

Plan size follows one machine-inferred footprint. Heights are visual estimates.
"""
from math import cos, pi, sin, tau

from art import brass, circle, glass, metal, rectangle, standing_seam, warm, washed

HALF, END, BLOCK, FACE = 15.5, 22.34, 7.5, 26.63
WING = (15.5, -3.55, 20.77, 8.3)

PLACE = dict(
    name="Sultan Mosque",
    at=[103.8590289, 1.3022552],
    angle=66.98,
    group="attraction",
    view=[0, 0, 11, 19.6, 58, -38],
    detail=52,
    # The building outline plus the footprint's position error. Nearby footprints
    # sit about 4 m toward +X of official shapes, so the margin is mostly on -X.
    replace=[[[-25.5, -28.5], [7.5, -28.5], [7.5, -22.34], [15.5, -22.34],
              [15.5, -3.55], [20.77, -3.55], [20.77, 8.3], [15.5, 8.3],
              [15.5, 25.5], [7.5, 25.5], [7.5, 30], [-22.5, 30],
              [-22.5, -15], [-25.5, -15]]],
    lot=dict(
        ground=[[-26, -31.4], [8.7, -31.4], [8.7, -25], [18.1, -25],
                [18.1, -4.7], [21.9, -4.7], [21.9, 9.5], [18.1, 9.5],
                [18.1, 26], [8.7, 26], [8.7, 30.5], [-23, 30.5],
                [-23, -14.5], [-26, -14.5]],
        surface="plaza",
    ),
)

WHITE = "f0ebdf"
TRIM = "ddd6c8"
PANEL = "e5dfd2"
OCHRE = "c69a58"
ROSE = "b98275"
TIMBER = "bb8a60"
GREY = "8b8984"
AWNING = "d8d0c0"
TILE = standing_seam("4b7f6c")
DECK = "55595a"
GOLD = brass("ecbd43")
BLACK = glass("252a30")
PANE = glass("4a5357")
LIT = warm("d7a35d")
IRON = metal("34383a")


def ogee(wall, s, z, w, h, tint, out):
    """A pointed arch drawn as one fan, with a slightly reversed tip."""
    m, r = wall.model, w / 2
    spring = h - w * .68
    side = [(r, 0), (r, spring)]
    if m.detail:
        side += [(r * .9, spring + w * .23), (r * .62, spring + w * .42), (r * .25, spring + w * .55)]
    ring = side + [(0, h)] + [(-x, y) for x, y in side[::-1]]
    points = [wall.pt(s + x, z + y, out) for x, y in ring]
    centre = wall.pt(s, z + spring, out)
    for a, b in zip(points, points[1:] + points[:1]):
        m.tri(centre, a, b, tint)


def opening(wall, s, z, w, h, on=False, shutter=True):
    """Timber shutters below a small glazed head. A few rooms are occupied."""
    if wall.model.detail:
        ogee(wall, s, z - .1, w + .34, h + .34, ROSE if w < 1.5 else GREY, .05)
    ogee(wall, s, z, w, h, LIT if on else PANE, .1)
    if shutter:
        wall.panel(s, z, w * .92, h * .6, TIMBER, .15)
        if wall.model.detail:
            wall.panel(s, z + .1, .05, h * .56, GREY, .19)
    elif wall.model.detail:
        # Timber lattice and the pierced screen under each prayer hall window.
        wall.panel(s, z, w, h * .2, TRIM, .15)
        for i in (-1, 0, 1):
            wall.panel(s + i * w * .25, z + h * .2, .09, h * (.5 if i else .72), TIMBER, .16)
        wall.panel(s, z + h * .5, w, .1, TIMBER, .17)


def crest(m, wall, z, start=0, stop=None):
    """Leaf-shaped cresting. The overview keeps its height as one low band."""
    stop = wall.length if stop is None else stop
    length, mid = stop - start, (start + stop) / 2
    if not m.detail:
        a, b, top = (start, -.02), (stop, -.02), z + .82
        c, d = (stop, -.22), (start, -.22)
        for (i, j), (k, l) in ((a, b), (c, d)):
            m.quad(wall.pt(i, z, j), wall.pt(k, z, l), wall.pt(k, top, l), wall.pt(i, top, j), TRIM)
        m.quad(*(wall.pt(i, top, j) for i, j in (a, b, c, d)), TRIM)
        return
    wall.box(mid, z, length, .3, .26, TRIM, -.12)
    n = max(1, round(length / .88))
    shape = [(-.17, .2), (.17, .2), (.37, .56), (0, 1.0), (-.37, .56)]
    for i in range(n):
        s = start + length * (i + .5) / n
        for out, order in ((-.04, 1), (-.2, -1)):
            p = [wall.pt(s + x, z + y, out) for x, y in shape[::order]]
            for j in (1, 2, 3):
                m.tri(p[0], p[j], p[j + 1], TRIM)


def pinnacle(m, x, y, z, h=2.7, r=.24):
    """A miniature minaret with a rose tip."""
    if m.detail:
        m.column(x, y, z, r, h * .58, WHITE, 6, cap=False)
        m.column(x, y, z + h * .56, r * 1.4, h * .07, ROSE, 6)
        m.lathe(x, y, [(r * .95, z + h * .63), (r * 1.15, z + h * .73), (0, z + h)], ROSE, 6)
    else:
        m.column(x, y, z, r, h * .6, WHITE, 4, cap=False, phase=pi / 4)
        m.column(x, y, z + h * .6, r * 1.3, h * .4, ROSE, 4, 0, phase=pi / 4)


def finial(m, x, y, z, h, crescent=False):
    n = 8 if m.detail else 4
    m.column(x, y, z, h * .055, h, GOLD, n, h * .02)
    if m.detail:
        for t, r in ((.12, .12), (.34, .085), (.55, .06)):
            m.ellipsoid(x, y, z + h * t, h * r, h * r, h * r * .7, GOLD, 8, 4)
    if crescent:
        # An open crescent facing the street, kept small as an architectural finial.
        r, c = h * .115, z + h * .9
        n = 9 if m.detail else 4
        arc = [(x + r * sin(tau * (.1 + .8 * i / n)), y, c + r * cos(tau * (.1 + .8 * i / n)))
               for i in range(n + 1)]
        m.rail(arc, .085, GOLD, 4 if m.detail else 3)


def small_dome(m, x, y, z, r, tip):
    n = 16 if m.detail else 6
    profile = [(r, 0), (r * 1.06, .3), (r * .98, .62), (r * .72, 1.0), (r * .3, 1.32), (r * .1, 1.6)]
    if not m.detail:
        profile = [profile[i] for i in (0, 2, 3, 5)]
    m.lathe(x, y, [(a, z + b * r) for a, b in profile], GOLD, n)
    finial(m, x, y, z + 1.45 * r, tip - z - 1.45 * r)


def great_dome(m, y):
    n = 40 if m.detail else 18
    m.column(0, y, 17.5, 3.75, 1.35, ROSE, n, cap=False)
    m.column(0, y, 18.85, 3.82, .75, BLACK, n, cap=False)
    profile = [(3.78, 19.6), (4.13, 20.45), (4.32, 21.5), (4.3, 22.5), (4.08, 23.6),
               (3.62, 24.65), (2.95, 25.5), (2.15, 26.15), (1.5, 26.5)]
    if not m.detail:
        profile = [profile[i] for i in (0, 2, 4, 6, 8)]
    m.lathe(0, y, profile, GOLD, n)
    # Flared petal collar and concave spire.
    m.lathe(0, y, [(1.72, 26.38), (1.55, 26.62), (.85, 27.0), (.42, 27.75), (.2, 28.3)], GOLD,
            16 if m.detail else 8)
    finial(m, 0, y, 27.9, 3.5, True)
    if m.detail:
        for i in range(20):
            a = tau * i / 20
            m.ellipsoid(1.72 * cos(a), y + 1.72 * sin(a), 26.36, .16, .16, .16, GOLD, 5, 3)


def minaret(m, x, y):
    n = 20 if m.detail else 8
    turn = pi / 8
    base = circle(x, y, 2.05, 8, turn)
    m.prism(base, 0, 12.4, WHITE)
    for z in (.7, 6.35, 11.9) if m.detail else (6.35,):
        m.prism(circle(x, y, 2.17, 8, turn), z, z + .22, OCHRE if z == 6.35 else TRIM)
    if m.detail:
        for wall in m.walls(circle(x, y, 2.25, 8, turn)):
            crest(m, wall, 12.35)
        m.prism(circle(x, y, 2.3, 8, turn), 12.12, 12.4, TRIM)
        m.column(x, y, 20.65, 1.24, .25, GREY, n, cap=False)
    else:
        m.prism(circle(x, y, 2.2, 8, turn), 12.35, 13.17, TRIM)
    m.column(x, y, 12.4, 1.42, 8.5, WHITE, n, 1.16, cap=False)
    m.lathe(x, y, [(1.2, 20.9), (1.5, 21.3), (2.0, 21.75)] if m.detail else [(1.17, 20.7), (2.05, 21.75)], TRIM, 8)
    # Octagonal calling balcony, open lantern, wide eave and gold cap.
    rail = circle(x, y, 2.05, 8, turn)
    if not m.detail:
        m.prism(rail, 21.75, 22.9, WHITE)
    else:
        m.prism(rail, 21.75, 21.95, TRIM)
        for wall in m.walls(rail):
            wall.box(wall.length / 2, 21.95, wall.length, .14, .95, WHITE)
            wall.panel(wall.length / 2, 22.12, wall.length * .62, .56, GREY, .09)
            wall.panel(wall.length / 2, 22.22, wall.length * .34, .36, TRIM, .12)
    m.column(x, y, 21.95, .62, 2.6, BLACK, 8, cap=False)
    for px, py in circle(x, y, 1.12, 8 if m.detail else 4, turn):
        m.column(px, py, 21.95, .15, 2.6, WHITE, 6 if m.detail else 4, cap=False)
    if m.detail:
        m.prism(circle(x, y, 1.3, 8, turn), 24.0, 24.55, WHITE)
    m.prism(circle(x, y, 1.98, 8, turn), 24.5, 24.68, TRIM, bottom=True)
    m.prism(circle(x, y, 1.98, 8, turn), 24.68, 25.15, TRIM, roof=circle(x, y, 1.08, 8, turn))
    small_dome(m, x, y, 25.15, 1.0, 28.9)
    m.light(x, y, 23.2, 2.6, "ffd08a")


def cupola(m, x, y):
    """Open gold-capped kiosk beside each great dome."""
    m.box(x, y, 12.7, 2.5, 2.5, .5, TRIM)
    m.column(x, y, 13.2, .5, 1.7, PANE, 6, cap=False)
    for px, py in circle(x, y, 1.0, 8 if m.detail else 4, pi / 8):
        m.column(px, py, 13.2, .15, 1.75, WHITE, 6 if m.detail else 4, cap=False)
    m.column(x, y, 14.9, 1.48, .2, TRIM, 12 if m.detail else 6, 1.35)
    if m.detail:
        m.lathe(x, y, [(.6, 14.88), (1.48, 14.9)], TRIM, 12)
    small_dome(m, x, y, 15.1, 1.1, 18.6)


def bands(wall, levels, out=.06):
    for z, h, tint in levels:
        if not wall.model.detail and tint != OCHRE:
            continue
        wall.panel(wall.length / 2, z, wall.length, h, tint, out)


def hall(m):
    m.box(0, 0, 0, 2 * HALF, 2 * END, 11.45, WHITE, top=DECK, bottom=False)
    # Green central roof with flat decks beside it and one hipped end.
    s, n, w = -17.3, 17.3, 7.6
    m.box(0, 0, 11.45, 2 * w, n - s, .75, WHITE, top=False, bottom=False)
    e, r, hip = 12.2, 15.3, 14.0
    m.quad((w + .3, s, e), (w + .3, n, e), (0, hip, r), (0, s, r), TILE)
    m.quad((-w - .3, n, e), (-w - .3, s, e), (0, s, r), (0, hip, r), TILE)
    m.tri((w + .3, n, e), (-w - .3, n, e), (0, hip, r), TILE)
    m.tri((-w - .3, s, e), (w + .3, s, e), (0, s, r), WHITE)
    if m.detail:
        m.beam((0, s, r), (0, hip, r), .13, TILE, 4)
        for x in (-w - .3, w + .3):
            m.beam((x, n, e), (0, hip, r), .11, TILE, 4)

    lit_low, lit_high = {(0, 2), (0, 5), (1, 1), (1, 6)}, {(0, 1), (0, 11), (1, 4), (1, 13)}
    for k, wall in enumerate((m.wall((HALF, -END), (HALF, END)), m.wall((-HALF, END), (-HALF, -END)))):
        bands(wall, [(0, .75, GREY), (6.2, .3, OCHRE), (6.75, .13, GREY)])
        bay = (wall.length - 3.6) / 9
        for i in range(9):
            c = 1.8 + bay * (i + .5)
            hidden = k == 0 and WING[1] - .2 < c - END < WING[3] + .2
            if not hidden:
                if m.detail:
                    wall.box(c - bay / 2, 0, .42, .3, 10.7, TRIM, .1)
                opening(wall, c, 1.15, 2.75, 4.35, (k, i) in lit_low, False)
                for j, d in enumerate((-.95, .95)):
                    opening(wall, c + d, 7.35, 1.15, 2.55, (k, 2 * i + j) in lit_high)
        # Sloping sunshade directly under the parapet, stopped at the minarets.
        spans = [(1.6, wall.length - 1.6)]
        if k == 0:
            spans = [(1.6, END + WING[1]), (END + WING[3], wall.length - 1.6)]
        for a, b in spans:
            shade(m, wall, a, b, 10.75)
        crest(m, wall, 11.45, 1.8, wall.length - 1.8)
        for i in range(1, 9):
            pinnacle(m, *wall.xy(1.8 + bay * i, -.1), 11.45, 2.65)

    for y, a, b in ((-END, -HALF, -BLOCK), (-END, BLOCK, HALF), (END, HALF, BLOCK), (END, -BLOCK, -HALF)):
        wall = m.wall((a, y), (b, y))
        bands(wall, [(0, .75, GREY), (6.2, .3, OCHRE)])
        crest(m, wall, 11.45)
        near = abs(a) < abs(b)
        for i, d in enumerate((1.45, 3.85)):
            s = d if near else wall.length - d
            opening(wall, s, 1.2, 1.6, 4.2, i == 1 and a < 0 and y < 0, False)
            opening(wall, s, 7.35, 1.15, 2.55, i == 0 and a > 0 and y < 0)
        shade(m, wall, *((.5, 5.3) if near else (wall.length - 5.3, wall.length - .5)), 10.75)


def shade(m, wall, a, b, z):
    m.quad(wall.pt(a, z - .5, 1.35), wall.pt(b, z - .5, 1.35), wall.pt(b, z + .2, 0), wall.pt(a, z + .2, 0), AWNING)
    m.quad(wall.pt(a, z - .62, 1.35), wall.pt(b, z - .62, 1.35), wall.pt(b, z - .5, 1.35), wall.pt(a, z - .5, 1.35), GREY)
    m.quad(wall.pt(a, z - .62, 0), wall.pt(b, z - .62, 0), wall.pt(b, z - .62, 1.35), wall.pt(a, z - .62, 1.35), TRIM)
    for s, flip in ((a, False), (b, True)):
        p = [wall.pt(s, z - .62, 0), wall.pt(s, z - .62, 1.35), wall.pt(s, z - .5, 1.35), wall.pt(s, z + .2, 0)]
        m.quad(*(p[::-1] if flip else p), TRIM)


def side_wing(m):
    """Low north-east link shown by the footprint and roof photographs."""
    w, s, e, n = WING
    m.prism(rectangle((w + e) / 2, (s + n) / 2, e - w, n - s), 0, 10.4, WHITE, DECK)
    for k, wall in enumerate((m.wall((w, s), (e, s)), m.wall((e, s), (e, n)), m.wall((e, n), (w, n)))):
        bands(wall, [(0, .75, GREY), (6.2, .3, OCHRE)])
        crest(m, wall, 10.4)
        count = 3 if k == 1 else 1
        for i in range(count):
            s0 = wall.length * (i + .5) / count
            opening(wall, s0, 1.15, 2.5, 4.2, k == 1 and i == 0, False)
            for j, d in enumerate((-.85, .85)):
                opening(wall, s0 + d, 7.15, 1.05, 2.3, k == 1 and i == 2 and j == 0)
    for y in (s, (s + n) / 2, n):
        pinnacle(m, e - .1, y, 10.4, 2.8, .28)
    m.box(18.1, 2.4, 10.4, 2.8, 3.2, 1.5, WHITE, top=TRIM, bottom=False)


def frontispiece(m, sign):
    """Portal block and domed tower. sign -1 is the Muscat Street entrance."""
    outer, inner = sign * FACE, sign * 17.25
    depth, mid = abs(outer - inner), (outer + inner) / 2
    m.box(0, mid, 0, 2 * BLOCK, depth, 12.7, WHITE, top=DECK, bottom=False)
    # The tower stands forward of the paired side bays.
    front, back, half = sign * (FACE + .28), sign * 17.15, 4.55
    m.box(0, (front + back) / 2, 0, 2 * half, abs(front - back), 17.5, WHITE, top=DECK, bottom=False)
    great_dome(m, sign * 22.0)

    def across(a, b, y):
        return m.wall((a, y), (b, y)) if sign < 0 else m.wall((-a, y), (-b, y))

    tower = across(-half, half, front)
    c = tower.length / 2
    bands(tower, [(0, .7, GREY), (13.15, .18, GREY), (15.6, .16, OCHRE), (16.95, .3, TRIM)])
    # Interlaced surround reduced to a plain double border.
    for s in (-1, 1):
        tower.panel(c + s * 3.45, 3.9, .5, 9.0, GREY, .07)
        if m.detail:
            tower.panel(c + s * 3.45, 3.98, .3, 8.84, WHITE, .1)
            for i in range(11):
                tower.panel(c + s * 3.45, 4.2 + i * .8, .16, .5, GREY, .13)
    tower.panel(c, 12.4, 7.4, .5, GREY, .07)
    if m.detail:
        tower.panel(c, 12.48, 7.24, .3, WHITE, .1)
        for i in range(9):
            tower.panel(c + (i - 4) * .8, 12.57, .5, .14, GREY, .13)
        tower.panel(c, 7.0, 6.1, 5.1, OCHRE, .06)
        tower.panel(c, 7.12, 5.85, 4.9, PANEL, .08)
    for i in (-1, 0, 1):
        opening(tower, c + i * 1.8, 7.35, 1.4, 4.05, i == 0 or (i == 1 and sign < 0))
        if m.detail:
            for d in (-.86, .86):
                tower.box(c + i * 1.8 + d, 7.35, .15, .15, 2.9, TRIM, .2)
    # Central balcony.
    tower.box(c, 6.75, 3.3, 1.25, .25, TRIM, .62)
    tower.box(c, 7.9, 3.3, .1, .12, IRON, 1.2)
    for s in (-1, 1):
        tower.box(c + s * 1.6, 7.9, .1, 1.2, .12, IRON, .62)
        if m.detail:
            tower.box(c + s * 1.3, 6.1, .25, .8, .65, TRIM, .4)
    if m.detail:
        for i in range(12):
            tower.box(c - 1.6 + i * 3.2 / 11, 7.0, .06, .06, .92, IRON, 1.2)
    for i in (-1, 0, 1):
        ogee(tower, c + i * 2.05, .15, 1.55, 3.5, LIT if i == 0 else PANE, .1)

    # Paired bays each side. The plaster signs stay blank.
    for s in (-1, 1):
        a, b = sorted((s * half, s * BLOCK))
        wall = across(a, b, outer)
        h = wall.length / 2
        bands(wall, [(0, .7, GREY), (6.2, .3, OCHRE), (10.95, .16, GREY)])
        wall.panel(h, 1.4, 1.75, 4.2, GREY, .05)
        wall.panel(h, 1.5, 1.55, 4.0, PANEL, .08)
        for j, d in enumerate((-.62, .62)):
            opening(wall, h + d, 7.3, .85, 2.9, s == sign and j == 0)
        crest(m, wall, 12.7)
        cupola(m, s * 6.02, sign * 22.45)

        flank = (m.wall((s * BLOCK, sign * END), (s * BLOCK, outer)) if s * sign > 0 else
                 m.wall((s * BLOCK, outer), (s * BLOCK, sign * END)))
        bands(flank, [(0, .7, GREY), (6.2, .3, OCHRE), (10.95, .16, GREY)])
        for j, d in enumerate((-.85, .85)):
            opening(flank, flank.length / 2 + d, 7.3, .95, 2.9, s > 0 and j == 0)
        if m.detail:
            flank.panel(flank.length / 2, 1.4, 2.3, 4.2, GREY, .05)
            flank.panel(flank.length / 2, 1.5, 2.1, 4.0, PANEL, .08)
        ends = ((s * BLOCK, inner), (s * BLOCK, outer))
        crest(m, m.wall(*(ends if s * sign > 0 else ends[::-1])), 12.7)

        # Octagonal piers continue above the roof as pinnacles.
        x = s * (BLOCK - .08)
        m.column(x, outer - sign * .08, 0, .5, 13.4, WHITE, 8, phase=pi / 8)
        pinnacle(m, x, outer - sign * .08, 13.3, 3.2, .36)
        pinnacle(m, x, sign * 18.55, 12.7, 2.8, .28)
        x = s * half
        m.column(x, front, 0, .42, 18.2, WHITE, 8, phase=pi / 8)
        pinnacle(m, x, front, 18.1, 3.3, .34)
        pinnacle(m, x, back, 17.5, 3.1, .3)
        side = ((x, back), (x, front))
        wall = m.wall(*(side if s * sign > 0 else side[::-1]))
        bands(wall, [(13.15, .18, GREY), (15.6, .16, OCHRE), (16.95, .3, TRIM)])
        crest(m, wall, 17.5)
    crest(m, tower, 17.5)
    crest(m, across(half, -half, back) if sign > 0 else m.wall((half, back), (-half, back)), 17.5)


def porch(m):
    """Curved canopy over the entrance steps."""
    inner, outer = -FACE - .3, -30.45
    mid, depth = (inner + outer) / 2, inner - outer
    m.box(0, mid, 0, 8.4, depth, .14, TRIM, bottom=False)
    for x in (-3.5, -1.35, 1.35, 3.5):
        m.column(x, outer + .5, .14, .2, 3.5, "8fa394", 8 if m.detail else 4)
    m.box(0, mid, 3.6, 9.2, depth, .22, GREY)
    # A shallow cushion roof closes against the building.
    n = 12 if m.detail else 6
    lower = [(-4.0 * cos(pi * i / n), 3.82 + 2.15 * sin(pi * i / n) ** .8) for i in range(n + 1)]
    cy = outer + .5
    for (x1, z1), (x2, z2) in zip(lower, lower[1:]):
        # Front slope, then the vault back to the wall.
        a, b = (x1 * .86, cy + 1.1, z1), (x2 * .86, cy + 1.1, z2)
        m.quad((x1, cy, 3.82), (x2, cy, 3.82), b, a, AWNING_GREY)
        m.quad(a, b, (x2 * .86, inner, z2), (x1 * .86, inner, z1), AWNING_GREY)
    m.light(0, outer + 1.2, 3.2, 5, "ffc67a")


AWNING_GREY = "a9a9ad"


def build(m):
    hall(m)
    side_wing(m)
    for sign in (-1, 1):
        frontispiece(m, sign)
        for x in (-1, 1):
            minaret(m, x * 14.7, sign * 21.55)
    porch(m)
    m.light(0, -28.65, 9, 7, "ffcf8f")
