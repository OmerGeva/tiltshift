"""Sassoon Dock gatehouse and clock tower, Colaba, Mumbai.

A timber-fronted office range bridges two road passages between stone piers.
The Colaba Causeway front is on -Y. East in the city is close to -X here.
"""
from math import cos, pi, sin, tau

from art import ashlar, clay, glass, metal, rectangle, warm

PLACE = dict(
    name="Sassoon Dock Clock Tower",
    at=[72.82447261, 18.91437788],
    angle=159.45,
    group="attraction",
    view=[0, 0, 9.5, 19.7, 62, 178],
    detail=60,
    replace=[[(-14.6, -5.7), (14.6, -5.7), (14.6, 5.7), (-14.6, 5.7)]],
    lot=dict(ground=[-15.4, -6.5, 15.4, 6.5], surface="plaza"),
)

WHITE = "dedacf"
RED = "98392f"
TRIM = "a53e33"
STONE = ashlar("63635c")
DARK = "3c3e3c"
SOFFIT = "8b8680"
TILE = clay("99503d")
TILE_DARK = clay("834331")
GOLD = metal("d8b155")
STEEL = metal("34373a")
SASH = "d9d8d0"
PANE = glass("39434a")
LAMP = warm("39434a")
LOUVRE = "a3a49d"
DOOR = "cdc9bd"

END, PIER, DEEP = 14.5, 3.6, 5.5      # half length, pavilion width, half depth
INNER = END - PIER
TOWER = 2.0
FLOOR, EAVE = 5.6, 8.4
PAV = 9.8                             # pavilion wall head
BANDS = [10.4, 14.5, 18.0]
HEAD = 20.4                           # tower wall head


def hipped(m, x, y, z, w, d, h, tint, ridge=0):
    """A tiled roof with a closed underside. Ridge runs along X."""
    a = rectangle(x, y, w, d)
    r = ridge / 2
    m.quad(*[(*p, z) for p in a[::-1]], SOFFIT)
    e = [(*p, z) for p in a]
    if not r:
        for i in range(4):
            m.tri(e[i], e[(i + 1) % 4], (x, y, z + h), tint)
        return
    p, q = (x - r, y, z + h), (x + r, y, z + h)
    m.quad(e[0], e[1], q, p, tint)
    m.quad(e[2], e[3], p, q, tint)
    m.tri(e[1], e[2], q, tint)
    m.tri(e[3], e[0], p, tint)


def quoins(m, w, z, top):
    """Dark corner stones, alternately long and short."""
    for side in (0, 1):
        at = lambda width: width / 2 if not side else w.length - width / 2
        w.panel(at(.5), z, .5, top - z, STONE, .03)
        if m.detail:
            n = max(1, round((top - z) / .8))
            step = (top - z) / n
            for i in range(n):
                s = .5 + .12 if not side else w.length - .5 - .12
                w.panel(s, z + i * step, .24, step / 2, STONE, .03)


def hood(m, w, s, z, r, t, tint, out=.1):
    """A raised round arch over an opening."""
    n = 10 if m.detail else 5
    for i in range(n):
        a, b = pi * i / n, pi * (i + 1) / n
        ring = [w.pt(s + k * cos(c), z + k * sin(c), out)
                for k, c in ((r, a), (r + t, a), (r + t, b), (r, b))]
        m.quad(*ring, tint)
    if m.detail:
        for side in (-1, 1):
            w.panel(s + side * (r + t / 2), z - .28, t + .1, .28, tint, out)


def arched(m, w, s, z, width, h, lamp=False, tint=TRIM, door=False):
    n = 8 if m.detail else 5
    r, spring = width / 2, z + h - width / 2
    w.arch(s, z, width, h, SASH, .05, n)
    if door:
        w.panel(s, z, width - .2, spring - z - .1, DOOR, .08)
        w.arch(s, spring + .02, width - .26, r - .1, PANE, .08, n)
    else:
        w.arch(s, z + .1, width - .22, h - .21, LAMP if lamp else PANE, .08, n)
        if m.detail:
            w.panel(s, z + .1, .07, h - .3, SASH, .11)
            w.panel(s, spring - .04, width - .2, .08, SASH, .11)
            w.panel(s, z + (spring - z) / 2, width - .2, .06, SASH, .11)
    hood(m, w, s, spring, r + .08, .27, tint)


def oculus(m, w, s, z, r):
    n = 14 if m.detail else 8
    for i in range(n):
        a, b = tau * i / n, tau * (i + 1) / n
        for k, tint, out in ((r + .2, DARK, .06), (r, PANE, .1)):
            m.tri(w.pt(s, z, out), w.pt(s + k * cos(a), z + k * sin(a), out),
                  w.pt(s + k * cos(b), z + k * sin(b), out), tint)


def clock(m, w, s, z):
    n = 24 if m.detail else 12
    for radius, tint, out in ((1.22, TRIM, .08), (.97, DARK, .13)):
        for i in range(n):
            a, b = tau * i / n, tau * (i + 1) / n
            m.tri(w.pt(s, z, out), w.pt(s + radius * cos(a), z + radius * sin(a), out),
                  w.pt(s + radius * cos(b), z + radius * sin(b), out), tint)

    def ray(a, r0, r1, t, out):
        c, d = cos(a), sin(a)
        m.quad(*[w.pt(s + r * d + k * c, z + r * c - k * d, out)
                 for r, k in ((r0, -t), (r0, t), (r1, t), (r1, -t))], GOLD)
    for i in range(12 if m.detail else 4):
        ray(tau * i / (12 if m.detail else 4), .66, .9, .055, .17)
    ray(tau * (10 + 9 / 60) / 12, -.08, .48, .045, .19)
    ray(tau * 9 / 60, -.12, .68, .03, .21)


def shaft(m, x0, y0, x1, y1, z, top, tint):
    m.prism([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], z, top, tint, cap=False)


def ground_face(m, w, blank=False):
    """Red ground storey with stone dado, arched opening and round light."""
    mid = w.length / 2
    quoins(m, w, 0, 5.1)
    if m.detail:
        w.panel(mid, 2.25, w.length, .22, DARK, .05)
    if blank:                         # the tower's blocked arch and blank sign
        w.arch(mid, .5, 2.0, 2.75, DARK, .05, 8 if m.detail else 5)
        hood(m, w, mid, 2.25, 1.0, .24, STONE)
        w.panel(mid, 3.95, 2.7, .9, DARK, .05)
        w.panel(mid, 4.03, 2.54, .74, RED, .08)
    else:
        arched(m, w, mid, .1, 1.6, 3.0, tint=DARK, door=True)
        oculus(m, w, mid, 4.22, .36)


def pavilion(m, side, back):
    a, b = sorted((side * INNER, side * END))
    y0, y1 = (DEEP - PIER, DEEP) if back else (-DEEP, -DEEP + PIER)
    x, y = (a + b) / 2, (y0 + y1) / 2
    shaft(m, a, y0, b, y1, 0, FLOOR, RED)
    shaft(m, a, y0, b, y1, FLOOR, PAV, WHITE)
    face = m.wall((b, y1), (a, y1)) if back else m.wall((a, y0), (b, y0))
    outer = m.wall((b, y0), (b, y1)) if side > 0 else m.wall((a, y1), (a, y0))
    ground_face(m, face)
    arched(m, face, PIER / 2, 6.35, 1.3, 2.45, lamp=back and side > 0)
    quoins(m, face, FLOOR + .2, PAV)
    quoins(m, outer, 0, PAV)
    # belts are drawn as slabs, so their edges stay crisp on every side
    m.box(x, y, 5.12, PIER + .14, PIER + .14, .34, DARK)
    m.box(x, y, 5.46, PIER + .3, PIER + .3, .2, TRIM)
    if back and side < 0:             # the roofless pavilion with a plain parapet
        m.box(x, y, PAV, PIER + .2, PIER + .2, .16, TRIM)
        m.box(x, y, PAV + .16, PIER, PIER, 1.65, WHITE)
        return
    m.box(x, y, PAV, PIER + .3, PIER + .3, .2, TRIM)
    if m.detail:
        for s in (-1.4, -.47, .47, 1.4):
            for t in (-1, 1):
                m.box(x + s, y + t * 2.0, PAV + .02, .16, .5, .24, SASH)
                m.box(x + t * 2.0, y + s, PAV + .02, .5, .16, .24, SASH)
    hipped(m, x, y, PAV + .26, PIER + 1.1, PIER + 1.1, 1.35, TILE)


def gallery(m, side):
    """The office floor over one passage, with sliding sash windows."""
    a, b = sorted((side * TOWER, side * INNER))
    mid, width = (a + b) / 2, b - a
    for y, start, end in ((-DEEP + .25, a, b), (DEEP - .25, b, a)):
        back = y > 0
        w = m.wall((start, y), (end, y))
        w.panel(width / 2, FLOOR, width, EAVE - FLOOR, WHITE, 0)
        out = 1 if back else -1
        m.box(mid, y + out * .03, 4.95, width, .3, .55, DARK)
        m.box(mid, y + out * .08, 5.46, width, .36, .2, TRIM)
        # The west front has a longer band of sashes than the east.
        n = 8 if (side > 0) != back else 4
        sash = .86 if n == 8 else 1.15
        for i in range(n):
            s = width * (i + .5) / n
            on = (i * 3 + (side > 0) * 2 + back) % 7 == 1
            w.panel(s, 6.75, sash, 1.15, SASH, .04)
            w.panel(s, 6.83, sash - .14, .99, LAMP if on else PANE, .08)
            if m.detail:
                w.panel(s, 6.83, .07, .99, SASH, .11)
                for t in (-.25, .25):
                    w.panel(s + t * sash, 6.83, .035, .99, SASH, .11)
        if m.detail:
            for i in range(5):
                w.panel(.06 + (width - .12) * i / 4, FLOOR + .08, .1, EAVE - FLOOR - .08, SASH, .03)
    m.quad((a, DEEP - .25, 5.3), (b, DEEP - .25, 5.3), (b, -DEEP + .25, 5.3), (a, -DEEP + .25, 5.3), SOFFIT)
    if m.detail:
        for y in (-3.6, -1.8, 0, 1.8, 3.6):
            m.box(mid, y, 5.02, width, .22, .28, WHITE, top=False)


def roofs(m):
    for side in (-1, 1):
        a, b = sorted((side * TOWER, side * INNER))
        for t in (-1, 1):             # lean-to tiles, below a red clerestory strip
            low, high = t * (DEEP + .2), t * 3.9
            p = [(a, low, 8.35), (b, low, 8.35), (b, high, 9.15), (a, high, 9.15)]
            m.quad(*(p if t < 0 else p[::-1]), TILE_DARK)
            m.quad(*[(x, y, z - .1) for x, y, z in (p[::-1] if t < 0 else p)], SOFFIT)
            m.box((a + b) / 2, low, 8.24, b - a, .08, .13, SASH)
        # centre section of each end wall, between the front and back pavilions
        x0, x1 = sorted((side * (INNER - .2), side * (END - .25)))
        shaft(m, x0, -1.9, x1, 1.9, 0, FLOOR, RED)
        shaft(m, x0, -1.9, x1, 1.9, FLOOR, 9.0, WHITE)
        m.box((x0 + x1) / 2, 0, 9.0, x1 - x0 + .3, 3.8, .14, TILE_DARK)
        w = m.wall((x1, -1.9), (x1, 1.9)) if side > 0 else m.wall((x0, 1.9), (x0, -1.9))
        w.panel(1.9, 6.75, 1.3, 1.25, SASH, .04)
        w.panel(1.9, 6.84, 1.14, 1.07, PANE, .08)
    m.prism(rectangle(0, 0, 22.4, 7.8), 8.4, 9.62, TRIM, cap=False)
    hipped(m, 0, 0, 9.6, 23.0, 8.7, 1.95, TILE, 15.4)
    if m.detail:
        m.beam((-7.7, 0, 11.57), (7.7, 0, 11.57), .11, TILE_DARK, 5)


def centre(m):
    """The island between the passages, and the back pavilion above it."""
    shaft(m, -1.75, -1.7, 1.75, 1.7, 0, 5.3, RED)
    y0 = DEEP - PIER
    shaft(m, -TOWER, y0, TOWER, DEEP, 0, FLOOR, RED)
    shaft(m, -TOWER, y0, TOWER, DEEP, FLOOR, PAV, WHITE)
    w = m.wall((TOWER, DEEP), (-TOWER, DEEP))
    ground_face(m, w)
    quoins(m, w, FLOOR + .2, PAV)
    arched(m, w, TOWER, 6.35, 1.3, 2.45)
    y = (y0 + DEEP) / 2
    m.box(0, y, 5.12, 4.14, PIER + .14, .34, DARK)
    m.box(0, y, 5.46, 4.3, PIER + .3, .2, TRIM)
    m.box(0, y, PAV, 4.3, PIER + .3, .2, TRIM)
    hipped(m, 0, y, PAV + .26, 5.1, PIER + 1.1, 1.4, TILE)


def tower(m):
    y0, y1 = -DEEP - .1, -DEEP + 3.9
    y = (y0 + y1) / 2
    ring = [(-TOWER, y0), (TOWER, y0), (TOWER, y1), (-TOWER, y1)]
    m.prism(ring, 0, FLOOR, RED, cap=False)
    m.prism(ring, FLOOR, HEAD, WHITE, cap=False)
    walls = m.walls(ring)
    front = walls[0]
    ground_face(m, front, blank=True)
    m.box(0, y, 5.12, 4.14, 4.14, .34, DARK)
    m.box(0, y, 5.46, 4.32, 4.32, .2, TRIM)
    for z in BANDS:
        m.box(0, y, z - .14, 4.3, 4.3, .28, STONE)
    arched(m, front, 2, 6.35, 1.4, 2.7)
    arched(m, front, 2, 11.15, 1.25, 2.35, lamp=True)
    for i, w in enumerate(walls):
        if i:
            arched(m, w, 2, 11.75, 1.1, 1.9)
        quoins(m, w, FLOOR + .2 if i == 0 else 9.2, BANDS[0] - .14)
        for a, b in ((BANDS[0], BANDS[1]), (BANDS[1], BANDS[2]), (BANDS[2], HEAD + .14)):
            quoins(m, w, a + .14, b - .14)
        clock(m, w, 2, 16.25)
        for s in (1.13, 2, 2.87):     # three louvred openings on each belfry face
            w.arch(s, 18.35, .7, 1.8, SASH, .04, 6 if m.detail else 4)
            w.arch(s, 18.42, .52, 1.64, LOUVRE, .07, 6 if m.detail else 4)
            if m.detail:
                for k in range(5):
                    w.panel(s, 18.55 + k * .25, .5, .09, DARK, .09)
    m.box(0, y, HEAD, 4.4, 4.4, .24, STONE)
    if m.detail:
        for s in (-1.8, -.9, 0, .9, 1.8):
            for t in (-1, 1):
                m.box(s, y + t * 2.35, HEAD + .04, .18, .5, .24, STONE)
                m.box(t * 2.35, y + s, HEAD + .04, .5, .18, .24, STONE)
    hipped(m, 0, y, HEAD + .3, 5.3, 5.3, 1.0, TILE)
    if m.detail:                      # raking steel props beside the front pier
        for side in (-1, 1):
            for v in (y0 + .4, y0 + 2.2):
                m.beam((side * 3.5, v, 0), (side * 2.05, v, 4.7), .1, STEEL, 4)
                m.beam((side * 2.75, v, 0), (side * 2.05, v, 2.4), .07, STEEL, 4)


def build(m):
    for side in (-1, 1):
        for back in (False, True):
            pavilion(m, side, back)
        gallery(m, side)
        m.light(side * 6.45, 0, 4.6, 5, "ffc78a")
    roofs(m)
    centre(m)
    tower(m)
