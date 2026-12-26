"""Mumbai General Post Office, 1913, John Begg.

The street front faces -Y. The origin is the entrance hall, just ahead of the
dome. Overall length and the height of the dome are published figures. The
depth, setbacks, storey levels and turret sizes are original estimates.
"""
from math import cos, pi, sin

from art import (ashlar, brass, clay, edges, glass, metal, rectangle, warm)

PLACE = dict(
    name="Mumbai General Post Office",
    at=[72.8370388889, 18.9387666667],
    angle=-15.3,
    group="attraction",
    view=[0, 4, 11, 17.95, 58, 38],
    detail=90,
    replace=[[[-79.5, -4], [-62, -4], [-62, -2], [-15.5, -2], [-15.5, -5], [15.5, -5],
              [15.5, -2], [62, -2], [62, -4], [79.5, -4], [79.5, 22], [62, 22],
              [62, 19], [35.3, 19], [35.3, 21], [-35.3, 21], [-35.3, 19], [-62, 19],
              [-62, 22], [-79.5, 22]]],
    lot=dict(surface="plaza",
             ground=[[-81, -5.5], [-16.5, -5.5], [-9, -12.4], [9, -12.4], [16.5, -5.5],
                     [81, -5.5], [81, 23.3], [-81, 23.3]]),
)

BASALT = ashlar("857d6f")
DARK = ashlar("6e685c")
KURLA = ashlar("cdac79")            # yellow stone dressings
PALE = ashlar("ddc79d")
TILE = clay("b9674a")
DECK = "a89f90"
DOME = "ebe2cf"
DOME_BAND = "d3c8b2"
TURRET = ashlar("8b8475")
GOLD = brass("d49a4c")
PANE = glass("3a444c")
LAMP = warm("4a4c49")               # reads as the same glass by day
SHADOW = "3b362f"
FRAME = "efeae0"
IRON = metal("3a3835")

HALF = 79.5
EAVE = 19.6
PARAPET = 21.5
DOME_Y = 8


def lit(i, f=0):
    """The same scattered rooms stay occupied at both detail levels."""
    return (i * 7 + f * 5 + i * f) % 11 < 3


def fan(w, s, z, width, h, tint, out):
    """A pointed Mughal arch as one flat face."""
    n = 4 if w.model.detail else 1
    rise = width * .46
    left = [(-width / 2 * cos(pi / 2 * i / n) ** .8, h - rise + rise * (i / n) ** .72 if i else h - rise)
            for i in range(n)]
    pts = [(-width / 2, 0)] + left + [(0, h)] + [(-a, b) for a, b in left[::-1]] + [(width / 2, 0)]
    c = w.pt(s, z + h * .4, out)
    for (a, b), (d, e) in edges(pts):
        w.model.tri(c, w.pt(s + d, z + e, out), w.pt(s + a, z + b, out), tint)


def bulb(m, x, y, z, r, h, tint, n=8, spike=1.5):
    """A small onion dome with its finial."""
    if m.detail:
        m.lathe(x, y, [(r * .86, z), (r * 1.06, z + h * .3), (r * .8, z + h * .7), (0, z + h)], tint, n)
    else:
        m.lathe(x, y, [(r, z), (r * .86, z + h * .55), (0, z + h)], tint, 5)
    m.column(x, y, z + h * .93, r * .15, spike, tint, 4 if m.detail else 3, 0, cap=False)


def turret(m, x, y, z, r, top, tint=TURRET, crown=True):
    """An octagonal shaft, projecting collar, open crown and onion dome."""
    n = 8 if m.detail else 5
    m.column(x, y, z, r, top - z, tint, n, cap=False, phase=pi / n)
    m.column(x, y, top, r * 1.28, .4, KURLA, n, phase=pi / n)
    neck = r * 1.1
    m.column(x, y, top + .4, r * .74, neck, KURLA, n, cap=False, phase=pi / n)
    if m.detail and crown:
        for i in range(4):
            a = pi / 4 + i * pi / 2
            m.column(x + r * .98 * cos(a), y + r * .98 * sin(a), top + .4, r * .17, neck * 1.25,
                     KURLA, 4, r * .06, cap=False)
    bulb(m, x, y, top + .4 + neck, r * .84, r * 1.5, tint, n, r)


def pinnacle(m, x, y, z):
    n = 6 if m.detail else 3
    if not m.detail:
        m.column(x, y, z, .5, 4.1, TURRET, n, .2, cap=False)
        return
    m.column(x, y, z, .42, 2.7, TURRET, n, cap=False)
    m.column(x, y, z + 2.7, .56, .2, KURLA, n)
    m.column(x, y, z + 2.9, .4, 1.2, TURRET, n, 0)


def arched(w, s, z, width, h, on, mull=True):
    if w.model.detail:
        fan(w, s, z - .22, width + .7, h + .62, KURLA, .06)
    fan(w, s, z, width, h, LAMP if on else PANE, .12)
    if w.model.detail and mull:
        for t in (-width / 6, width / 6):
            w.panel(s + t, z, .11, h * .8, FRAME, .16)
        w.panel(s, z + h * .55, width, .13, FRAME, .17)


def bay(w, s, width, i, back=False):
    """Ground arch, tall piano nobile arch, slots and the shaded top loggia."""
    m = w.model
    if m.detail:
        arched(w, s, 1.3, 2.7, 3.5, lit(i, 2), False)
    else:
        w.panel(s, 1.3, 2.5, 3.2, LAMP if lit(i, 2) else PANE, .12)
    arched(w, s, 7.1, 2.8, 6, lit(i))
    if m.detail and not back:
        for t in (-1.95, 1.95):
            w.panel(s + t, 7.1, .42, 3.7, KURLA, .06)
            w.panel(s + t, 7.4, .24, 1.2, SHADOW, .1)
            w.panel(s + t, 9.2, .24, 1.2, SHADOW, .1)
    if m.detail:
        for t in (-1.3, 0, 1.3):
            w.panel(s + t, 14.2, .5, .62, SHADOW, .07)
    w.panel(s, 16.3, width - 1.2, 2.7, SHADOW, .05)
    if lit(i, 3):
        w.panel(s - .9, 16.6, 1.2, 1.9, LAMP, .1)
    if m.detail:
        k = 4
        for j in range(k):
            t = (j - (k - 1) / 2) * (width - 1.3) / (k - 1)
            w.box(s + t, 16.3, .26, .3, 2.8, KURLA, .15)


def bands(w, margin=0):
    """Continuous string courses, the deep stone eave and pierced parapet."""
    m = w.model
    s, n = w.length / 2, w.length - 2 * margin
    if m.detail:
        for z in (.55, 1.75, 2.95, 4.15):
            w.panel(s, z, n, .42, KURLA, .025)
        w.panel(s, 5.9, n, .4, KURLA, .1)
        w.panel(s, 13.75, n, .2, KURLA, .04)
        w.panel(s, 20.35, n, .5, SHADOW, .02)
        posts = max(2, round(n / 1.5))
        w.row(posts, 20.3, .6, .75, PALE, margin, .05)
    w.panel(s, 15.85, n, .42, KURLA, .1)
    w.box(s, 19.1, n, 1.25, .32, PALE, .5)


def front(m, a, b, n, seed, back=False, piers=True):
    w = m.wall(a, b)
    bands(w)
    step = w.length / n
    for i in range(n):
        bay(w, (i + .5) * step, step, seed + i, back)
    if piers:
        for i in range(1, n):
            if m.detail:
                w.box(i * step, 0, .95, .8, 16.1, DARK, .3)
            x, y = w.xy(i * step, -.25)
            pinnacle(m, x, y, PARAPET - .3)


def ridge(m, x0, x1, y0, y1, z, h, across=False):
    """A terracotta gabled roof with a stone gable at either end."""
    if across:
        c = (x0 + x1) / 2
        m.quad((x0, y1, z), (x0, y0, z), (c, y0, z + h), (c, y1, z + h), TILE)
        m.quad((x1, y0, z), (x1, y1, z), (c, y1, z + h), (c, y0, z + h), TILE)
        m.tri((x0, y0, z), (x1, y0, z), (c, y0, z + h), PALE)
        m.tri((x1, y1, z), (x0, y1, z), (c, y1, z + h), PALE)
        if m.detail:
            m.box(c, (y0 + y1) / 2, z + h - .1, .45, y1 - y0, .28, PALE)
    else:
        c = (y0 + y1) / 2
        m.quad((x0, y0, z), (x1, y0, z), (x1, c, z + h), (x0, c, z + h), TILE)
        m.quad((x1, y1, z), (x0, y1, z), (x0, c, z + h), (x1, c, z + h), TILE)
        m.tri((x0, y1, z), (x0, y0, z), (x0, c, z + h), PALE)
        m.tri((x1, y0, z), (x1, y1, z), (x1, c, z + h), PALE)
        if m.detail:
            m.box((x0 + x1) / 2, c, z + h - .1, x1 - x0, .45, .28, PALE)


def block(m, x0, x1, y0, y1, top, deck=DECK, wall=BASALT, z=0):
    m.box((x0 + x1) / 2, (y0 + y1) / 2, z, x1 - x0, y1 - y0, top - z, wall, top=deck, bottom=False)


def parapet(m, x0, x1, y0, y1, z, top, t=.5):
    """A thin upstand on all four sides of a flat roof."""
    for x, y, w, d in ((0, y0 + t / 2, 1, 0), (0, y1 - t / 2, 1, 0), (x0 + t / 2, 0, 0, 1), (x1 - t / 2, 0, 0, 1)):
        m.box((x0 + x1) / 2 if w else x, (y0 + y1) / 2 if d else y, z,
              x1 - x0 if w else t, y1 - y0 - 2 * t if d else t, top - z, BASALT, top=PALE, bottom=False)


def wing(m, q):
    """Two tiled ranges beside a sunken second-floor court."""
    x0, x1 = sorted((q * 35.3, q * 62))
    seed = 3 if q < 0 else 20
    block(m, x0, x1, -2, 19, 13.2)
    block(m, x0, x1, -2, 7.4, EAVE + .4, z=13.2)
    block(m, x0, x1, 12.4, 19, EAVE + .4, z=13.2)
    for y in (-1.75, 18.75):
        m.box((x0 + x1) / 2, y, EAVE + .4, x1 - x0, .5, PARAPET - EAVE - .4, BASALT, top=PALE, bottom=False)
    ridge(m, x0, x1, -1.2, 7.6, EAVE + .5, 3.3)
    ridge(m, x0, x1, 12.2, 18.2, EAVE + .5, 2.4)
    front(m, (x0, -2), (x1, -2), 5, seed)
    front(m, (x1, 19), (x0, 19), 5, seed + 7, True)
    if m.detail:
        for a, b in (((x1, 7.4), (x0, 7.4)), ((x0, 12.4), (x1, 12.4))):
            w = m.wall(a, b)
            for i in range(5):
                fan(w, (i + .5) * w.length / 5, 14, 1.7, 3.6, PANE, .06)


def pavilion(m, q):
    x0, x1 = sorted((q * 62, q * HALF))
    seed = 11 if q < 0 else 31
    block(m, x0, x1, -4, 22, 20.4)
    parapet(m, x0, x1, -4, 22, 20.4, PARAPET + .3)
    ridge(m, x0 + 3.3, x1 - 3.3, -2.9, 20.9, 20.6, 4.9, True)
    front(m, (x0, -4), (x1, -4), 3, seed)
    front(m, (x1, 22), (x0, 22), 3, seed + 4, True)
    side = ((x1, -4), (x1, 22)) if q > 0 else ((x0, 22), (x0, -4))
    front(m, *side, 5, seed + 8)
    for x in (x0 + .5, x1 - .5):
        for y in (-3.5, 21.5):
            turret(m, x, y, 0, 1.55, 25.2)


def tower(m, q):
    """The tall square towers that flank the domed centre."""
    x, y, r, top = q * 30.5, 1.9, 4.8, 28.9
    m.box(x, y, 0, 2 * r, 2 * r, top, BASALT, top=DECK, bottom=False)
    ring = rectangle(x, y, 2 * r, 2 * r)
    for j, w in enumerate(m.walls(ring)):
        s = r
        if j == 0:
            for f, z in enumerate((1.5, 7.2, 13)):
                arched(w, s, z, 2.2, 3.4, lit(f + (q > 0) * 3, 4), f == 1)
                if m.detail:
                    for t in (-.8, 0, .8):
                        w.panel(s + t, z + 4.4, .42, .75, SHADOW, .07)
        fan(w, s, 22.6, 1.7, 3.3, PANE, .08)
        if m.detail:
            w.panel(s, 21.6, 2.5, .3, KURLA, .08)
            for z in (5.9, 11.9, 18.2):
                if j == 0:
                    w.panel(s, z, 2 * r, .38, KURLA, .06)
        w.box(s, 21, 2 * r, .5, .32, KURLA, .12)
        w.box(s, 26.7, 2 * r + .6, .95, .35, PALE, .2)
        if m.detail:
            for t in (-2.4, -.8, .8, 2.4):
                w.box(s + t, 27.9, .7, .35, 1.7, KURLA, -.2)
    for x1, y1 in ring:
        turret(m, x1, y1, 0, 1.15, 28.2, crown=False)
        if m.detail:
            for z in (5.9, 11.9, 18.2, 24):
                m.column(x1, y1, z, 1.27, .35, KURLA, 8, phase=pi / 8, cap=False)
    # Set-back octagon with a scalloped collar and ribbed dome.
    n = 12 if m.detail else 7
    m.column(x, y, top, 3.6, 1.5, TURRET, n)
    m.column(x, y, top + 1.5, 3.85, .28, KURLA, n)
    if m.detail:
        for i in range(8):
            a = pi / 8 + i * pi / 4
            m.column(x + 3.5 * cos(a), y + 3.5 * sin(a), top + 1.6, .32, 1.3, KURLA, 5, .08, cap=False)
    m.lathe(x, y, [(3, top + 1.7), (3.2, top + 2.5), (2.75, top + 3.9), (1.6, top + 5), (0, top + 5.5)], DARK, n)
    m.column(x, y, top + 5.2, .32, 2.2, DARK, 5, .03, cap=False)


def link(m, q):
    x0, x1 = sorted((q * 15.5, q * 25.7))
    front(m, (x0, -2), (x1, -2), 2, 41 if q < 0 else 47)
    m.box((x0 + x1) / 2, -1.75, EAVE, x1 - x0, .5, PARAPET - EAVE, BASALT, top=PALE, bottom=False)
    ridge(m, x0, x1, -1.2, 6.4, EAVE + .5, 2.9)


def recess(w, s, width, base, top, i, main=False):
    """A giant pointed arch filled with yellow stone, slots and glazing."""
    m = w.model
    h = top - base
    fan(w, s, base, width + 1, h + .6, PALE, .08)
    fan(w, s, base, width, h, KURLA if main else DARK, .14)
    # The lunette follows the arch and stays legible from a distance.
    k = width * .74
    fan(w, s, top - k * .62 - .5, k, k * .62, LAMP if main or lit(i) else PANE, .2)
    if m.detail:
        for t in (-k / 6, k / 6):
            w.panel(s + t, top - k * .62 - .5, .16, k * .47, FRAME, .25)
        w.panel(s, top - k * .4, k * .82, .16, FRAME, .26)
        count = 5 if main else 4
        for j in range(count):
            t = (j - (count - 1) / 2) * width * .8 / count
            w.panel(s + t, top - k * .62 - 2.1, .6, .85, SHADOW, .19)
    arched(w, s, base + 1, 2.8, 4.1, lit(i, 1))
    if m.detail and main:
        for t in (-3.1, 3.1):
            for z in (base + 1, base + 3.1):
                w.panel(s + t, z, .75, 1.5, SHADOW, .19)


def center(m):
    x0, x1, y0 = -15.5, 15.5, -5
    # Low link and rear hall, up to the terrace around the dome.
    block(m, -35.3, 35.3, -2, 21, EAVE + .2)
    block(m, x0, x1, y0, -2, EAVE + .2)
    w = m.wall((x0, y0), (x1, y0))
    if m.detail:
        for z in (.55, 1.75, 2.95, 4.15):
            w.panel(15.5, z, 31, .42, KURLA, .025)
        w.panel(15.5, 5.9, 31, .4, KURLA, .07)
    for i, s in enumerate((4.9, 26.1)):
        recess(w, s, 7, 6.6, 16.3, 5 + i * 3)
        arched(w, s, 1.3, 2.8, 3.6, i == 0, False)
        w.panel(s, 16.95, 9.2, 2.1, SHADOW, .05)
        w.box(s, 19.1, 9.8, 1.5, .34, PALE, .6)
        w.box(s, EAVE + .2, 9.8, .5, 2.2, BASALT, -.25, PALE)
        if m.detail:
            for j in range(6):
                t = (j - 2.5) * 1.72
                w.box(s + t, 16.9, .3, .7, 2.25, KURLA, .32)
    # Taller frontispiece between octagonal turrets.
    m.box(0, y0 - .3, 0, 10.6, 2.2, 23.6, BASALT, top=PALE, bottom=False)
    f = m.wall((-5.3, y0 - 1.4), (5.3, y0 - 1.4))
    recess(f, 5.3, 7.6, 7.3, 19.2, 4, True)
    f.box(5.3, 21, 10.6, 1.3, .36, PALE, .4)
    if m.detail:
        for j in range(8):
            f.box(5.3 + (j - 3.5) * 1.15, 20, .3, .8, 1, KURLA, .3)
        f.row(9, 22, 1, .62, KURLA, .9, .05)
    for x in (-5.5, 5.5):
        turret(m, x, y0 - 1.1, 0, 1.4, 26)
        if m.detail:
            for z in (5.9, 12.6, 19.6):
                m.column(x, y0 - 1.1, z, 1.52, .4, KURLA, 8, phase=pi / 8, cap=False)
    for x in (x0 + .3, x1 - .3):
        turret(m, x, y0 + .3, 0, 1.4, 25)
    # Side returns of the projecting centre.
    for a, b in (((x0, -2), (x0, y0)), ((x1, y0), (x1, -2))):
        m.wall(a, b).box(1.5, 19.1, 3, 1, .32, PALE, .3)
    # Rear facade, kept simpler where photographs are scarce.
    front(m, (35.3, 21), (-35.3, 21), 13, 52, True)
    m.box(0, 20.75, EAVE + .2, 70.6, .5, PARAPET - EAVE - .2, BASALT, top=PALE, bottom=False)
    for x in (-35.05, 35.05):
        m.box(x, 14, EAVE + .2, .5, 13, PARAPET - EAVE - .2, BASALT, top=PALE, bottom=False)
    for x in (-15, 15):
        turret(m, x, 20.4, EAVE, 1.3, 25)
    porch(m)
    dome(m)


def porch(m):
    """A broad arched carriage porch with a balcony and corner kiosks."""
    y0, y1, w = -11.4, -6.4, 14
    h = 6.3
    m.box(0, (y0 + y1) / 2, h - 1.3, w, y1 - y0, 1.3, BASALT, top=DECK)
    for x in (-5.9, 5.9):
        for y in (y0 + 1,):
            m.box(x, y, 0, 2.2, 2, h - 1.3, BASALT, bottom=False, top=False)
        m.box(x, y1 + .1, 0, 2.2, 1.2, h - 1.3, DARK, bottom=False, top=False)
    f = m.wall((-w / 2, y0), (w / 2, y0))
    m.box(0, y1 + .02, .02, 5.4, .3, 4.6, warm("6a5843"), bottom=False)
    # Spandrels leave a wide, open segmental arch.
    n = 8 if m.detail else 4
    for i in range(n):
        a, b = (-4.8 + 9.6 * j / n for j in (i, i + 1))
        za, zb = (h - 1.3 - 1.9 * (abs(t) / 4.8) ** 2 for t in (a, b))
        for y, flip in ((y0, 0), (y0 + 2, 1)):
            q = [(a, y, za), (b, y, zb), (b, y, h - 1.3), (a, y, h - 1.3)]
            m.quad(*(q[::-1] if flip else q), KURLA if m.detail else BASALT)
        m.quad((a, y0 + 2, za), (b, y0 + 2, zb), (b, y0, zb), (a, y0, za), DARK)
    f.box(w / 2, h, w + .8, .9, .3, PALE, .2)
    for a in (f, m.wall((w / 2, y0), (w / 2, y1)), m.wall((-w / 2, y1), (-w / 2, y0))):
        a.box(a.length / 2, h, a.length, .4, 1.3, BASALT, -.2, PALE)
    for x in (-6.2, -3.2, 3.2, 6.2):
        m.box(x, y0 + .7, h, 1.3, 1.3, 2.3, BASALT, bottom=False)
        m.box(x, y0 + .7, h + 2.3, 1.9, 1.9, .22, PALE)
        bulb(m, x, y0 + .7, h + 2.5, .55, 1.2, TURRET, 6, .7)
    m.light(0, y0 - .5, 2.6, 9, "ffc983")


def dome(m):
    """Pale masonry dome on a low round drum, with a gilded finial."""
    n = 36 if m.detail else 18
    x, y = 0, DOME_Y
    m.column(x, y, EAVE, 11.7, 3.4, BASALT, n, cap=PALE)
    m.column(x, y, 23, 11.2, 2, DOME_BAND, n, cap=False)
    m.column(x, y, 25, 11.5, .4, DOME, n)
    if m.detail:
        for i in range(18):
            a = 2 * pi * (i + .5) / 18
            u, v = -sin(a), cos(a)
            p = [(x + 11.235 * cos(a) + t * u, y + 11.235 * sin(a) + t * v) for t in (-.5, .5)]
            m.quad((*p[0], 23.3), (*p[1], 23.3), (*p[1], 24.7), (*p[0], 24.7),
                   LAMP if i % 5 == 1 else PANE)
    steps = 9 if m.detail else 5
    m.dome(x, y, 25.4, 11.15, 10.9, DOME, n, steps)
    # Lotus collar, two bulbs and the needle, top at 41 m.
    m.lathe(x, y, [(1.9, 36), (1.5, 36.7), (.55, 37.1), (1, 37.8), (.35, 38.6), (.6, 39.1), (.16, 39.7), (.03, 41)],
            GOLD, 10 if m.detail else 6)
    # Flagstaff behind the front balustrade, plain bands only.
    m.wire((0, -3.8, 23.6), (0, -3.8, 33.2), .1, IRON)
    for i, c in enumerate(("e58a35", "f4f1e6", "3d8152")):
        z = 32.7 - i * .62
        for a, b in ((0, 2.7), (2.7, 0)):
            m.quad((a, -3.8, z - .62), (b, -3.8, z - .62), (b, -3.8, z), (a, -3.8, z), c)


def build(m):
    center(m)
    for q in (-1, 1):
        link(m, q)
        tower(m, q)
        wing(m, q)
        pavilion(m, q)
        m.light(q * 48, -5, 3, 11, "ffcf95")
        m.light(q * 30.5, -5, 4, 10, "ffcf95")
