"""King County Courthouse, Seattle. Built 1914-16, raised to full height 1929-31.

Third Avenue is on the negative Y side, James Street on negative X, City Hall
Park on positive X. Plan, cornice and roof levels follow the 2021 federal
lidar. Zero is the Third Avenue sidewalk at the middle of the front.
"""
from art import ashlar, brick, clear_glass, glass, metal, standing_seam, warm, washed

W, YI, XI = 36.35, 11.35, 13.9    # wall faces: outer, court side of the wings, link


def outline(d=0):
    """The H plan, grown outward by d."""
    w, y, x = W + d, YI - d, XI + d
    return [(-w, -w), (w, -w), (w, -y), (x, -y), (x, y), (w, y),
            (w, w), (-w, w), (-w, y), (-x, y), (-x, -y), (-w, -y)]


PLACE = dict(
    name="King County Courthouse",
    at=[-122.3305251, 47.6026448],
    angle=-58.2,
    group="attraction",
    view=[0, 0, 25, 18.15, 57, 14],
    detail=60,
    replace=[[[round(x, 2), round(y, 2)] for x, y in outline()]],
    lot=dict(ground=[-38.4, -38.4, 38.4, 38.4], surface="plaza"),
)

BRICK = brick("b3ad9d")
JOINT = "8f897b"
GRANITE = ashlar("aeaca4")
BASE = ashlar("a3a19a")
TERRA = "c9c3b2"
SHADE = "87837a"
COPPER = metal("547062")
TILE = standing_seam("64806f")
FRIEZE = "3f4c46"
BRONZE = metal("4a3b30")
RIB = metal("382d26")
SPANDREL = metal("6b4b3b")
FRAME = "4f463c"
PANE = glass("4d5f68")
DARK = glass("33404a")
LAMP = warm("56666c")
ROOF = "c9c7c0"
PALE = "dedbd2"
UNIT = "a9adad"
DOCK = "8c8b87"

GROUND, ORDER, SHAFT, ATTIC, EAVE = 6.9, 15.7, 17.1, 44.3, 52.9
STOREY = (ATTIC - SHAFT) / 6
CROWN, DECK = 57.1, 55.0


def occupied(*key):
    n = 17
    for k in key:
        n = (n * 31 + k * 7 + 5) % 1009
    return n % 13 < 2


def strip(m, w, s, z, width, h, tint, out):
    """A projecting pier: front and two returns, with no hidden faces."""
    w.panel(s, z, width, h, tint, out)
    if not m.detail:
        return
    for e, a, b in ((s - width / 2, 0, out), (s + width / 2, out, 0)):
        m.quad(w.pt(e, z, a), w.pt(e, z, b), w.pt(e, z + h, b), w.pt(e, z + h, a), tint)


def sash(m, w, s, z, width, h, lit):
    if m.detail:
        w.panel(s, z - .08, width + .2, h + .16, FRAME, .05)
        w.panel(s, z - .3, width + .5, .22, TERRA, .13)
    w.panel(s, z, width, h, LAMP if lit else PANE, .1)
    if m.detail:
        w.panel(s, z + h * .5, width, .08, FRAME, .14)


def curtain_bay(m, w, s, k, i, width, clear):
    """1967 bronze aluminum over the old openings, some later cleared."""
    w.panel(s, SHAFT + .45, width, ATTIC - SHAFT - .95, BRONZE, .12)
    if m.detail:
        for u in (-.5, -.25, 0, .25, .5):
            w.panel(s + u * (width - .1), SHAFT + .45, .08, ATTIC - SHAFT - .95, RIB, .17)
    for f in range(6):
        if f in clear:
            z = SHAFT + f * STOREY + 1.35
            if not m.detail and not any(occupied(k, i, f, side) for side in (-1, 1)):
                w.panel(s, z, width * .89, 1.9, PANE, .22)
                continue
            for side in (-1, 1):
                w.panel(s + side * width * .235, z, width * .42, 1.9,
                        LAMP if occupied(k, i, f, side) else PANE, .22)


def shaft_bay(m, w, s, k, i, double):
    for f in range(6):
        z = SHAFT + f * STOREY + 1.15
        if double:
            for side in (-1, 1):
                sash(m, w, s + side * .98, z, 1.45, 2.35, occupied(k, i, f, side))
        else:
            sash(m, w, s, z, 1.6, 2.35, occupied(k, i, f, 3))


def arch_bay(m, w, s, k, i):
    n = 10 if m.detail else 4
    z, width, h = 46.05, 2.7, 6.1
    if m.detail:
        w.arch(s, z, width + .55, h + .28, TERRA, .05, n)
    w.arch(s, z, width, h, LAMP if occupied(k, i, 9) else DARK, .1, n)
    if m.detail:
        for u in (-.25, 0, .25):
            w.panel(s + u * width, z, .07, h - (.12 if not u else .4), FRAME, .14)
        for j in (1.1, 2.2, 3.3, 4.55):
            w.panel(s, z + j, width, .08, FRAME, .15)
        w.box(s, z + h - .02, .42, .4, .55, TERRA)
        for u in range(7):
            w.panel(s + (u - 3) * .4, 45.2, .17, .75, TERRA, .32)
        w.box(s, 45.95, 3.05, .7, .18, TERRA)
    w.panel(s, 45.12, 2.95, .85, SHADE, .2)


def niche_bay(m, w, s, k, i):
    """Pedimented square window at each corner of the attic."""
    if m.detail:
        w.panel(s, 46.3, 2.3, 3.45, TERRA, .1)
        w.panel(s, 50.95, 1.7, 1.3, TERRA, .1)
        w.box(s, 45.95, 2.5, .5, .22, TERRA)
    w.panel(s, 46.65, 1.35, 2.6, LAMP if occupied(k, i, 8) else DARK, .15)
    if m.detail:
        w.box(s, 49.7, 2.7, .7, .24, TERRA)
    m.tri(w.pt(s - 1.35, 49.94, .3), w.pt(s + 1.35, 49.94, .3), w.pt(s, 50.6, .3), TERRA)


def order_bay(m, w, s, k, i, width):
    """Two tall storeys between the granite piers, with a bronze spandrel."""
    if m.detail:
        w.panel(s, GROUND + .55, width, ORDER - GROUND - .85, FRAME, .05)
    for f, (z, h) in enumerate(((GROUND + .75, 3.75), (GROUND + 5.5, 2.75))):
        n = 2 if width > 2.5 else 1
        if not m.detail and not any(occupied(k, i, f, j, 4) for j in range(n)):
            w.panel(s, z, width - .18, h, PANE, .1)
            continue
        for j in range(n):
            u = (j - (n - 1) / 2) * width / n
            w.panel(s + u, z, width / n - .18, h, LAMP if occupied(k, i, f, j, 4) else PANE, .1)
        if m.detail and not f:
            w.panel(s, z + h - .95, width - .1, .09, FRAME, .14)
    w.panel(s, GROUND + 4.6, width, .8, SPANDREL, .13)


def ground_bay(m, w, s, k, i, width, out=.3):
    if m.detail:
        w.panel(s, 1.35, width + .36, 4.1, SHADE, out + .05)
    w.panel(s, 1.55, width, 3.7, LAMP if occupied(k, i, 6) else DARK, out + .1)
    if m.detail:
        w.panel(s, 4.15, width, .1, FRAME, out + .14)
        w.panel(s, 1.55, .1, 3.7, FRAME, out + .14)


def pier(m, w, s, width=.95):
    """A flat engaged column with a base and a blank block capital."""
    strip(m, w, s, GROUND, width, ORDER - GROUND, GRANITE, .4)
    if m.detail:
        w.box(s, GROUND, width + .3, 1.0, .75, GRANITE, .05)
        w.box(s, ORDER - .6, width + .25, .95, .6, TERRA, .05)


def attic_pier(m, w, s, width):
    strip(m, w, s, ATTIC + .8, width, EAVE - ATTIC - .8, BRICK, .25)
    if m.detail:
        w.box(s, EAVE - .75, width + .2, .66, .7, TERRA)


def facade(m, k, a, b, bays, low=True):
    """bays holds (offset, kind, cleared floors) from left to right.

    Kinds: n corner bay, d paired windows, s single below an arch,
    c bronze panels, h half-width bronze panels.
    """
    w = m.wall(a, b)
    for i, (s, kind, *clear) in enumerate(bays):
        if kind in "ch":
            curtain_bay(m, w, s, k, i, 3.5 if kind == "c" else 2.1, clear[0])
        else:
            shaft_bay(m, w, s, k, i, kind == "d")
        (niche_bay if kind == "n" else arch_bay)(m, w, s, k, i)
        wide = 1.75 if kind == "n" else 2.95
        order_bay(m, w, s, k, i, wide)
        if low and not (k == 0 and i in (6, 7, 8)):
            ground_bay(m, w, s, k, i, wide)
    for (s, *_), (t, *_) in zip(bays, bays[1:]):
        pier(m, w, (s + t) / 2)
        attic_pier(m, w, (s + t) / 2, 1.0)
    if m.detail:
        for f in range(6):
            for z in (.72, 3.72):
                if not any(b[1] in "ch" for b in bays):
                    w.panel(w.length / 2, SHAFT + f * STOREY + z, w.length, .09, JOINT, .03)
    return w


def massing(m):
    m.prism(outline(.3), 0, GROUND - .55, BASE, cap=False)
    m.prism(outline(.65), GROUND - .55, GROUND, GRANITE)
    m.sides(outline(), GROUND, outline(), SHAFT, GRANITE)
    m.sides(outline(), SHAFT, outline(), EAVE, BRICK)
    # Entablature over the order, then the belt under the arcade.
    for z0, z1, out, tint in ((ORDER, 16.5, .4, GRANITE), (16.5, SHAFT, .85, TERRA),
                              (ATTIC, ATTIC + .45, .16, TERRA), (ATTIC + .45, ATTIC + .8, .5, TERRA)):
        m.prism(outline(out), z0, z1, tint, bottom=True)
    # Copper frieze and cornice. Only the outer rim is tiled. The pale roof slopes in behind it.
    a, b, c, d, rim, e = (outline(v) for v in (.12, .5, .8, 1.02, .55, -1.25))
    m.prism(a, EAVE, 54.35, FRIEZE, cap=False, bottom=True)
    m.sides(a, 54.35, b, 54.55, COPPER)
    m.sides(b, 54.55, b, 55.25, FRIEZE)
    m.sides(b, 55.25, c, 55.75, COPPER)
    m.sides(c, 55.75, d, 56.15, COPPER)
    m.sides(d, 56.15, d, CROWN, TILE)
    m.sides(d, CROWN, rim, 56.95, TILE)
    m.sides(rim, 56.95, e, 56.2, ROOF)
    for p, q in zip(e, e[1:] + e[:1]):
        m.quad((*q, DECK), (*p, DECK), (*p, 56.2), (*q, 56.2), PALE)
    m.cap(e, DECK, ROOF)
    if m.detail:
        for w in m.walls(outline(.5)):
            n = round(w.length / 1.55)
            for i in range(n):
                s = w.length * (i + .5) / n
                w.box(s, 55.15, .5, .62, .6, COPPER, .1, top=False)
        for w in m.walls(outline(.12)):
            n = round(w.length / 2.45)
            for i in range(n):
                w.panel(w.length * (i + .5) / n, 53.25, .7, .7, COPPER, .06)


def facades(m):
    low, every, none = (0, 1), range(6), ()
    pitch = (72.7 - 14.2) / 12
    third = "dccccccccccccc"[:13]
    cleared = {1: low, 2: low, 3: every, 4: every, 5: low, 6: none, 7: low, 8: every, 9: every, 10: low, 11: none, 12: none}
    front = [(2.6, "n")] + [(7.1 + pitch * i, third[i], cleared.get(i)) for i in range(13)] + [(70.1, "n")]
    cleared = {0: low, 1: low, 2: low, 3: every, 4: none, 5: low, 6: every, 7: every, 8: low, 9: none, 10: every, 11: low, 12: low}
    back = [(2.6, "n")] + [(7.1 + pitch * i, "c", cleared[i]) for i in range(13)] + [(70.1, "n")]
    end = [(2.5, "n"), (7.4, "d"), (12.5, "d"), (17.6, "d"), (22.5, "n")]
    link = [(2.35, "s"), (6.85, "d"), (11.35, "d"), (15.85, "d"), (20.35, "s")]
    side = [(2.6, "n"), (7.3, "c", low), (12.0, "c", low), (16.4, "h", low), (20.4, "s")]
    turn = [(22.45 - b[0], *b[1:]) for b in side[::-1]]
    p = outline()
    w = facade(m, 0, p[0], p[1], front)
    facade(m, 1, p[1], p[2], end)
    facade(m, 2, p[2], p[3], side)
    facade(m, 3, p[3], p[4], link, False)
    facade(m, 4, p[4], p[5], turn)
    facade(m, 5, p[5], p[6], end)
    facade(m, 6, p[6], p[7], back)
    facade(m, 7, p[7], p[8], end)
    facade(m, 8, p[8], p[9], side, False)
    facade(m, 9, p[9], p[10], link, False)
    facade(m, 10, p[10], p[11], turn, False)
    facade(m, 11, p[11], p[0], end)
    # Third Avenue doors, under a blank stone lintel.
    for i in (6, 7, 8):
        s = front[i][0]
        w.panel(s, .14, 3.3, 5.2, SHADE, .36)
        w.panel(s, .14, 2.9, 3.0, LAMP, .42)
        w.panel(s, 3.3, 2.9, 1.7, PANE, .42)
        for u in (-1.45, 0, 1.45) if m.detail else (0,):
            w.panel(s + u, .14, .12, 4.9, SPANDREL, .47)
    w.box(front[7][0], 0, 15.2, 1.2, .14, GRANITE, .7)
    w.box(front[7][0], 5.35, 15.2, .9, .8, GRANITE, .5)
    for i in (6, 8):
        m.light(*w.xy(front[i][0], 2), 3.4, 6, "ffcf96")


def courts(m):
    # James Street court: a low granite terrace that fills the ground floor.
    m.box(-25.1, 0, 0, 22.4, 2 * YI - .1, 6.75, BASE, top=DOCK, bottom=False)
    w = m.wall((-36.3, YI), (-36.3, -YI))
    for i in range(4):
        ground_bay(m, w, 3.35 + i * 5.33, 12, i, 2.6, 0)
    w.box(w.length / 2, 6.6, w.length, .5, .3, GRANITE)
    # Jefferson Street court: the first main entrance, now the loading side.
    m.quad((XI, -YI, .06), (W, -YI, .06), (W, YI, .06), (XI, YI, .06), DOCK)
    x0, x1, h = XI, 22.4, 7.9
    xc = (x0 + x1) / 2
    m.box(xc, 0, 0, x1 - x0, 2 * h, GROUND - .5, BASE, top=False, bottom=False)
    m.box(xc + .15, 0, GROUND - .5, x1 - x0 + .3, 2 * h + .6, .5, GRANITE)
    m.box((x0 + 21.1) / 2, 0, GROUND, 21.1 - x0, 2 * h - .6, ORDER - GROUND, GRANITE, top=False, bottom=False)
    m.box(xc, 0, ORDER, x1 - x0, 2 * h, .85, GRANITE)
    m.box(xc + .2, 0, 16.55, x1 - x0 + .4, 2 * h + .8, .4, TERRA, top=ROOF)
    w = m.wall((21.1, -h), (21.1, h))
    for i, s in enumerate((2.95, h, 2 * h - 2.95)):
        order_bay(m, w, s, 13, i, 3.7)
        w.panel(s, .1, 3.4, 4.9, "3a3d3f", 1.36)
    n = 14 if m.detail else 8
    for y in (-2.5, 2.5):
        m.column(21.75, y, GROUND, .6, ORDER - GROUND, GRANITE, n, .52, cap=False)
        if m.detail:
            m.box(21.75, y, GROUND, 1.4, 1.5, .8, GRANITE)
            m.box(21.75, y, ORDER - .55, 1.2, 1.7, .55, TERRA)
    for y in (-h + .75, h - .75):
        m.box(21.6, y, GROUND, 1.4, 1.5, ORDER - GROUND, GRANITE, top=False)
    front = m.wall((x1, -h), (x1, h))
    front.box(h, 17.95, 2 * h, .4, .25, TERRA, -.2)
    for s in (.5, 5.4, 10.4, 15.3):
        front.box(s, 16.95, .8, .55, 1.3, TERRA, -.2)
    if m.detail:
        for i in range(37):
            front.box(1.25 + i * .372, 16.95, .15, .15, 1.0, TERRA, -.2, top=False)
    else:
        front.panel(h, 16.95, 2 * h, 1.0, SHADE, -.2)


def rooftop(m):
    # Mechanical penthouse along the link, with raised clerestory and low gable.
    m.box(0, .25, DECK, 26.5, 43.4, 3.4, PALE, top=ROOF, bottom=False)
    m.box(0, .25, 58.4, 15.4, 53, .5, PALE, top=False, bottom=False)
    for y0, y1 in ((-26.25, -21.4), (21.9, 26.75)):
        m.box(0, (y0 + y1) / 2, DECK, 15.4, y1 - y0, 3.4, PALE, top=False, bottom=False)
    m.box(0, .25, 58.9, 15.1, 52.7, 1.9, DARK, top=False, bottom=False)
    x, s, n = 7.9, -26.45, 26.95
    m.box(0, .25, 60.8, 2 * x, 53.4, .6, PALE, top=False)
    for a, b in (((-x, s), (-x, n)), ((x, n), (x, s))):
        far = ((0, n), (0, s)) if a[0] < 0 else ((0, s), (0, n))
        m.quad((*a, 61.4), (*far[1], 62.1), (*far[0], 62.1), (*b, 61.4), ROOF)
    m.tri((-x, s, 61.4), (x, s, 61.4), (0, s, 62.1), PALE)
    m.tri((x, n, 61.4), (-x, n, 61.4), (0, n, 62.1), PALE)
    if m.detail:
        for side in m.walls([(-7.55, -26.1), (7.55, -26.1), (7.55, 26.6), (-7.55, 26.6)]):
            k = round(side.length / 3)
            for i in range(1, k):
                side.panel(side.length * i / k, 58.9, .14, 1.9, PALE, .04)
    # Rows of sloping skylight monitors.
    # The tall glazed edge faces James Street and the roof falls to the park.
    row = [-34.4, -30.6, -27, -23.3, -19.8, -16.1, 13.5, 17.1, 20.7, 24.3, 28, 31.6]
    for x, y in [(x, -23.75) for x in row] + [(x, 23.85) for x in (-34.4, -30.7, -16.1)] + [(-26.8, -18.2)]:
        a, b, c, d, lo, hi = x, x + 2.75, y - 2.35, y + 2.35, 55.75, 58.1
        m.quad((a, c, hi), (b, c, lo), (b, d, lo), (a, d, hi), PALE)
        m.quad((a, d, DECK), (a, c, DECK), (a, c, hi), (a, d, hi), DARK)
        m.quad((b, c, DECK), (b, d, DECK), (b, d, lo), (b, c, lo), PALE)
        m.quad((a, c, DECK), (b, c, DECK), (b, c, lo), (a, c, hi), PALE)
        m.quad((b, d, DECK), (a, d, DECK), (a, d, hi), (b, d, lo), PALE)
    # Cooling towers at both ends, each with two round fan stacks.
    for y in (-31.25, 31.1):
        m.box(0, y, DECK, 7.4, 4, 4.5, PALE, bottom=False)
        for x in (-1.8, 1.8):
            m.column(x, y, 59.5, 1.45, 1.05, UNIT, 16 if m.detail else 9, cap="5c6163")
    for y in (-28.1, 28.1):
        m.box(0, y, DECK, 4, 2.4, 4, UNIT, bottom=False)
    for x in (-22.5, 22.5):
        m.box(x, 23.9, DECK, 8.2, 2.6, 3.4, UNIT, bottom=False)
    m.box(-21.6, 17.6, DECK, 12, 7.2, 4.5, PALE, top=ROOF, bottom=False)
    m.box(10.3, 14.2, 58.4, 4.9, 5.4, 3.0, UNIT, bottom=False)
    for x in (-25.7, -23.7, -21.5, -19.7):
        m.column(x, 18.9, 59.5, .3, 5.6, UNIT, 8 if m.detail else 5)
        if m.detail:
            m.column(x, 18.9, 64.6, .42, .3, UNIT, 8)
    # Dish on a short post, the highest survey return on the roof.
    m.column(-3.9, 13.1, 61.7, .12, 2.7, UNIT, 5)
    n = 14 if m.detail else 8
    m.beam((-3.9, 13.35, 64.4), (-3.9, 12.95, 64.4), .15, PALE, n, 1.1)
    m.beam((-3.9, 12.95, 64.4), (-3.9, 13.3, 64.4), 1.1, UNIT, n, .1)


def build(m):
    m.quad((-37.5, -37.5, .04), (37.5, -37.5, .04), (37.5, 37.5, .04), (-37.5, 37.5, .04), "aeaca6")
    massing(m)
    facades(m)
    courts(m)
    rooftop(m)
