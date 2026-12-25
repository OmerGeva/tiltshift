"""333 Pine Street, the Old Chamber of Commerce Building. Local metres, Pine Street front along +Y. See source.json."""
from art import ashlar, glass, metal, warm, window

HX, HY = 6.02, 16.87          # Survey outline, half width and half depth.
PLAN = [(-HX, -HY), (HX, -HY), (HX, HY), (-HX, HY)]
PLACE = dict(name="333 Pine Street", at=[-122.4017079, 37.7917762], angle=9.1,
             group="building", order=90, view=[0, 3, 11, 19.6, 46, 207], detail=50,
             replace=[PLAN])

WALL, SIDE, TRIM = ashlar("d3cfc4"), "cbc7bc", "dedacf"
SHADE, REVEAL = "aaa69b", "b9b5aa"
ROOF, COPING, PLANT, STEEL = "c5c7c8", "d8d5cb", "a4a8a9", metal("8d9395")
DARK, SASH = glass("3b4850"), "45413b"
ROOM = window("5d6460")

BELT, ROOFLINE, EAVE, PARAPET = 6.3, 21.7, 21.85, 23.42
INSET = .2                    # Upper side bays sit behind the pilasters.
FLOORS = [(6.95, 2.4), (10.75, 2.4), (14.5, 2.3), (18.2, 1.95)]
BAYS = [4.95 * (i - 2.5) for i in range(6)]
# Occupied rooms, shared by both detail levels.
FRONT_LIT = {(0, 1), (1, 3), (2, 0), (2, 1), (3, 2)}
SIDE_LIT = {(0, 1), (0, 4), (1, 2), (2, 0), (2, 5), (3, 3)}


def course(m, z, h, out, tint, top=None, bottom=True):
    """Moulding across the front and both flanks, with butted corners."""
    x0 = HX - INSET - .04
    for s in (-1, 1):
        m.box(s * (x0 + HX + out) / 2, 0, z, HX + out - x0, 2 * HY, h, tint, top=top, bottom=bottom)
    m.box(0, HY + out / 2, z, 2 * (HX + out), out, h, tint, top=top, bottom=bottom)


def shell(m):
    for a, b in ((PLAN[0], PLAN[1]), (PLAN[1], PLAN[2]), (PLAN[3], PLAN[0])):
        w = m.wall(a, b)
        w.panel(w.length / 2, -3, w.length, BELT + 2.7, SIDE, 0)
    x = HX - INSET
    m.prism([(-x, -HY), (x, -HY), (x, HY), (-x, HY)], BELT - .3, ROOFLINE, SIDE, cap=ROOF)
    w = m.wall(PLAN[2], PLAN[3])
    # Pine Street face, one skin above the belt and piers around the open porch.
    w.panel(HX, BELT - .3, 2 * HX, ROOFLINE - BELT + .3, WALL, .02)
    for s in (1.61, 2 * HX - 1.61):
        w.panel(s, -3, 3.22, BELT + 2.7, WALL, .02)
    w.panel(HX, 4.5, 5.6, BELT - 4.8, WALL, .02)
    return w


def porch(m, w):
    """Recessed entrance with two plain columns and a blank name panel."""
    back = HY - 1.5
    m.quad((2.8, HY, -3), (2.8, back, -3), (2.8, back, 4.5), (2.8, HY, 4.5), REVEAL)
    m.quad((-2.8, back, -3), (-2.8, HY, -3), (-2.8, HY, 4.5), (-2.8, back, 4.5), REVEAL)
    m.quad((2.8, back, -3), (-2.8, back, -3), (-2.8, back, 4.5), (2.8, back, 4.5), REVEAL)
    m.quad((-2.8, back, 4.5), (-2.8, HY, 4.5), (2.8, HY, 4.5), (2.8, back, 4.5), REVEAL)
    m.box(0, HY - .73, -3, 5.6, 1.5, 3.04, SHADE, bottom=False)
    for i, s in enumerate((-1.05, 0, 1.05)):
        w.panel(HX + s, .1, .96, 2.45, warm("8a7452") if i == 1 else DARK, -1.42)
        w.panel(HX + s, 2.68, .96, 1.1, DARK, -1.42)
    w.box(HX, 3.82, 5.6, .5, .68, TRIM, -.18)
    for s in (-2.05, 2.05):
        m.column(s, HY - .42, .3, .27, 3.2, TRIM, 14 if m.detail else 6, .235, cap=False)
        m.box(s, HY - .42, .04, .72, .66, .28, TRIM, bottom=False)
        m.box(s, HY - .42, 3.5, .72, .62, .32, TRIM)
        if m.detail:
            w.box(HX + s * .8, 2.0, .16, .16, .36, warm("ffcf8a"), -1.32)
    if m.detail:
        for s in (-1.58, -.53, .53, 1.58):
            w.box(HX + s, .05, .09, .1, 3.75, SASH, -1.38)
        w.box(HX, 2.55, 3.25, .1, .12, SASH, -1.36)
    # Flat surround and the unlettered lintel.
    for s in (-2.98, 2.98):
        w.box(HX + s, -.6, .36, .16, 5.1, TRIM, .06)
    w.box(HX, 4.5, 6.32, .2, .22, TRIM, .08)
    w.panel(HX, 3.93, 3.3, .44, COPING, .1)


def front(m, w):
    """Four wide window groups in one tall moulded frame."""
    for s in (-3.2, 3.2):
        w.box(HX + s, BELT, .42, .18, 14.35, TRIM, .07)
        if m.detail:
            w.box(HX + s * .872, BELT, .16, .14, 14.05, TRIM, .06)
    w.box(HX, 20.65, 6.82, .22, .3, TRIM, .09)
    for r, (z, h) in enumerate(FLOORS):
        w.panel(HX, z - .1, 5.16, h + .2, SASH, .05)
        for i in range(4):
            s = HX + 1.26 * (i - 1.5)
            w.panel(s, z, 1.13, h, ROOM if (r, i) in FRONT_LIT else DARK, .1)
            if m.detail:
                w.panel(s, z + h * .66, 1.13, .07, SASH, .14)
        w.box(HX, z - .28, 5.5, .28, .2, TRIM, .1)
        if m.detail:
            for i in range(3):
                w.box(HX + 1.26 * (i - 1), z, .13, .2, h, TRIM, .1)
            w.box(HX, z + h + .06, 5.4, .16, .14, TRIM, .07)


def flank(m, w, turn):
    """Six bays. Tall banking windows below, triple sashes between pilasters above."""
    mid = w.length / 2
    # Pilasters and broad corner piers, flush with the lower wall.
    gap = 1.45
    stops = [-HY] + [b + d for b in BAYS for d in (-gap, gap)] + [HY]
    for a, b in zip(stops[::2], stops[1::2]):
        w.box(mid + (a + b) / 2, BELT, b - a, INSET, ROOFLINE - BELT - .6, SIDE, -INSET / 2)
    for i, b in enumerate(BAYS):
        s = mid + b
        k = i if turn else 5 - i
        w.panel(s, .55, 2.7, 4.35, TRIM, .05)
        w.panel(s, 1.35, 2.3, 3.35, ROOM if k in (1, 4) else DARK, .1)
        w.panel(s, .68, 2.3, .55, REVEAL, .1)
        w.panel(s, 3.66, 2.3, .15, SASH, .14)
        if m.detail:
            for d in (-.68, .68):
                w.panel(s + d, 1.35, .1, 3.35, SASH, .15)
            w.box(s, 1.2, 2.55, .24, .15, TRIM, .12)
            w.box(s, 4.85, 2.85, .24, .16, TRIM, .12)
            for j in range(6):
                w.panel(s + .38 * (j - 2.5), .75, .16, .4, SHADE, .14)
        for r, (z, h) in enumerate(FLOORS):
            w.panel(s, z - .1, 2.3, h + .2, TRIM, .05 - INSET)
            w.panel(s, z, 2.06, h, ROOM if (r, k) in SIDE_LIT else DARK, .1 - INSET)
            w.box(s, z - .28, 2.6, .24, .2, TRIM, .1 - INSET)
            if m.detail:
                for d in (-.62, .62):
                    w.panel(s + d, z, .12, h, TRIM, .15 - INSET)
                w.panel(s, z + h * .5, 1.12, .07, SASH, .15 - INSET)
                if r:
                    w.panel(s, z - 1.02, 2.2, .56, TRIM, .04 - INSET)
                    w.panel(s, z - .94, 2.04, .4, SIDE, .07 - INSET)


def crown(m):
    """Stepped belt, bracketed cornice and the high plain parapet."""
    course(m, 5.05, .16, .1, TRIM)
    course(m, 5.72, .26, .24, TRIM)
    course(m, 5.98, .32, .5, TRIM)
    course(m, 20.95, .25, .16, TRIM)
    course(m, 21.42, .43, .95, TRIM)
    if m.detail:
        for i in range(17):
            m.box(-6.4 + .8 * i, HY + .42, 21.17, .32, .82, .25, SHADE, top=False)
        for i in range(41):
            for s in (-1, 1):
                m.box(s * (HX + .42), -16.4 + .81 * i, 21.17, .82, .32, .25, SHADE, top=False)
    t, o = .75, .12
    for s in (-1, 1):
        m.box(s * (HX + o - t / 2), 0, ROOFLINE - .1, t, 2 * (HY + o), PARAPET - ROOFLINE + .1, COPING, bottom=False)
        m.box(0, s * (HY + o - t / 2), ROOFLINE - .1, 2 * (HX + o - t), t, PARAPET - ROOFLINE + .1, COPING, bottom=False)
    w = m.wall((HX, HY + o), (-HX, HY + o))
    for s in (1.45, 2 * HX - 1.45):
        w.box(s, EAVE, 2.7, .14, 1.4, TRIM, .05)
        if m.detail:
            w.panel(s, EAVE + .35, 2.1, .7, REVEAL, .15)
            w.panel(s, EAVE + .43, 1.94, .54, TRIM, .18)
    if m.detail:
        w.box(HX, PARAPET - .2, 6.3, .12, .2, TRIM, .05)


def roof(m):
    z = ROOFLINE
    # Stair and lift head near Pine Street, with its small cap.
    m.box(-2.78, 12.2, z, 4.05, 3.6, 3.45, SIDE, top=ROOF, bottom=False)
    m.box(-2.76, 12.2, 25.15, .85, .7, .55, STEEL, bottom=False)
    m.box(-.1, 12, z, 1.3, 1.5, 1.3, PLANT, bottom=False)
    # Two ranks of low condensers on frames.
    for x, w, top in ((-.6, 2.7, 22.82), (2.95, 2.4, 22.64)):
        if m.detail:
            m.box(x, 6.45, z, w, 5.75, .22, SHADE, bottom=False)
            for i in range(2):
                for j in range(5):
                    a, b = x + w * (i - .5) * .5, 6.45 + 1.13 * (j - 2)
                    m.box(a, b, z + .22, w * .5 - .2, .92, top - z - .22, PLANT, bottom=False)
                    m.column(a, b, top, .32, .05, "596064", 8)
        else:
            m.box(x, 6.45, z, w, 5.75, top - z, PLANT, bottom=False)
    m.box(2.87, 2.15, z, 1.7, 2.6, 1.35, STEEL, bottom=False)
    m.box(-.4, -8.4, z, 8.7, .75, 1.05, PLANT, bottom=False)
    m.box(-1.5, -10.8, z, 2.1, 3.4, 1.3, STEEL, bottom=False)
    m.box(-2.1, -13.3, z, 1.25, 1.5, 2.75, PLANT, bottom=False)
    # Bare flagpole standing just inside the Pine Street parapet.
    m.column(.03, 16.15, z, .11, 34.2 - z, "c2c2bb", 8 if m.detail else 4, .06)


def blade(m):
    """Projecting clock and an entirely blank sign cabinet, near the lane corner."""
    x, y = 4.45, HY + 1.15
    m.box(x, y - .25, 6.62, .5, 1.75, .35, TRIM)
    m.box(x, y, 6.97, .42, 2.1, 1.35, "8c969f")
    m.box(x, y, 7.17, .5, 1.8, .95, "5e686e")
    n = 16 if m.detail else 8
    m.beam((x - .22, y, 8.82), (x + .22, y, 8.82), .52, "3d3f41", n)
    for s in (-1, 1):
        w = m.wall((x + s * .22, y - s), (x + s * .22, y + s))
        c = w.pt(1, 8.82, .04)
        ring = [(c[0], *p) for p in _disc(c[1], c[2], .43, n, s)]
        for i in range(1, n - 1):
            m.tri(ring[0], ring[i], ring[i + 1], "eceae2")
        if m.detail:
            w.panel(1, 8.8, .05, .34, "2f3336", .08)
            w.panel(1.1, 8.79, .22, .05, "2f3336", .08)


def _disc(y, z, r, n, s):
    from math import cos, sin, tau
    return [(y + s * r * cos(tau * i / n), z + r * sin(tau * i / n)) for i in range(n)]


def rear(m, w):
    """Lane side. Its window layout is an estimate."""
    for r, (z, h) in enumerate(FLOORS):
        for i, s in enumerate((2.4, 6.02, 9.64)):
            w.panel(s, z - .1, 1.8, h + .2, TRIM, .05)
            w.panel(s, z, 1.6, h, ROOM if (r, i) in {(0, 2), (2, 1)} else DARK, .1)


def build(m):
    w = shell(m)
    porch(m, w)
    front(m, w)
    flank(m, m.wall(PLAN[1], PLAN[2]), True)
    flank(m, m.wall(PLAN[3], PLAN[0]), False)
    rear(m, m.wall(PLAN[0], PLAN[1]))
    crown(m)
    roof(m)
    blade(m)
