"""Newhall Building, 260 California Street. Local metres, California Street front along -Y,
Battery Street front along -X. See source.json."""
from art import brick, glass, metal, warm, window

# Survey parcel outline, used only to remove the generated building.
SITE = [(-9.51, 13.3), (-9.83, -16.19), (5.85, -16.4), (5.95, -1.41), (5.87, 2.35), (13.88, 2.32), (13.92, 13.3)]
PLACE = dict(name="Newhall Building", at=[-122.3997973, 37.7935001], angle=9.583,
             group="building", order=90, view=[-2, -3, 23, 19.3, 42, 42], detail=60,
             replace=[SITE])

W, S, N = -9.55, -16.0, 12.6
PLAN = [(W, S), (6.8, S), (6.8, -3.6), (5.3, -3.6), (5.3, 1.6), (6.9, 1.6), (6.9, 7),
        (8.6, 7), (8.6, N), (W, N)]
CORNICE, ROOFLINE, ATTIC, PENT = 42.25, 45.2, 46.2, 48.9

BRICK, REAR = brick("984d40"), brick("a5695a")
CREAM, TRIM, SHADE, PALE = "e9e1d0", "d9cfba", "b9ad97", "efe9dc"
OCHRE, GRANITE = "dcb56f", "aaa69e"
DARK, SASH, STEEL, BRONZE = glass("3b4852"), "6b6458", metal("868d90"), metal("4a4740")
GREY, LIGHT, TAN = "9fa1a0", "c9cac6", "c3ae92"
SIGN = "48617f"
ROOM = window("70685a")

SILLS = [14.95, 18.5, 22.15, 25.8, 29.45]


class Front:
    """One street front: its wall, bay centres and which rooms are occupied."""
    def __init__(self, m, a, b, bays, pitch, width, seed):
        self.w = m.wall(a, b)
        self.n, self.width, self.seed = bays, width, seed
        mid = self.w.length / 2
        self.bays = [mid + pitch * (i - (bays - 1) / 2) for i in range(bays)]

    def pane(self, row, bay, half):
        """The same rooms glow at both detail levels."""
        return ROOM if (row * 7 + bay * 5 + half * 3 + self.seed + row * bay) % 9 == 0 else DARK


def band(fronts, z, h, out, tint, top=None):
    """A course round the street corner. The south front owns the corner."""
    south, west = (f.w for f in fronts)
    south.box((south.length - out) / 2, z, south.length + out, out, h, tint, out / 2, top)
    west.box(west.length / 2, z, west.length, out, h, tint, out / 2, top)


def segment(w, s, z, width, h, rise, tint, out, n):
    """A window or frame with a shallow curved head."""
    w.panel(s, z, width, h - rise, tint, out)
    def at(j):
        t = j / n * 2 - 1
        return w.pt(s - t * width / 2, z + h - rise * t * t, out)
    base = w.pt(s, z + h - rise, out)
    for j in range(n):
        w.model.tri(base, at(j), at(j + 1), tint)


def street_floors(m, f, doors, signs):
    """Ochre base with tall segmental openings holding a shop and a mezzanine."""
    w, n = f.w, 8 if m.detail else 4
    w.panel(w.length / 2, 9.7, w.length, .72, CREAM, .05)
    edges = [0] + [s + d for s in f.bays for d in (-f.width / 2, f.width / 2)] + [w.length]
    for a, b in zip(edges[::2], edges[1::2]):
        w.box((a + b) / 2, -2, b - a, .16, 3.3, GRANITE, .08)
    for i, s in enumerate(f.bays):
        segment(w, s, -.5, f.width, 9.85, .85, CREAM, .1, n)
        if m.detail:
            segment(w, s, -.5, f.width - .45, 9.5, .75, SHADE, .13, n)
        inner = f.width - .85
        segment(w, s, 5.95, inner, 2.85, .6, f.pane(1, i, 0), .17, n)
        door = i in doors
        shop = warm("8b7860") if (i + f.seed) % 3 == 0 else DARK
        w.panel(s, .1 if door else 1.1, inner, 3.6 if door else 2.75, shop, .17)
        if not door:
            w.box(s, -.5, inner, .2, 1.6, GRANITE, .13)
        w.box(s, 4.55, f.width - .35, .3, 1.2, SIGN if i in signs else TRIM, .16)
        w.box(s, 5.75, f.width - .2, .42, .2, CREAM, .2)
        if m.detail:
            if i not in signs:
                w.panel(s, 4.82, inner - .7, .62, SHADE, .33)
                w.panel(s, 4.9, inner - .86, .46, CREAM, .35)
            w.box(s, 3.85, inner, .2, .16, SASH, .2)
            w.box(s, 7.35, inner, .12, .1, SASH, .2)
            for d in (-inner / 6, inner / 6):
                w.box(s + d, 5.95, .14, .16, 2.7, TRIM, .22)
            w.panel(s, .1 if door else 1.1, .1, 3.6 if door else 2.75, SASH, .22)
            w.box(s, 9.2, .5, .42, 1.1, CREAM, .21)
    if m.detail:
        k = round(w.length / .62)
        for i in range(k):
            w.box(w.length * (i + .5) / k, 9.78, .4, .2, .5, TRIM if i % 2 else SHADE, .1)


def third_floor(m, f):
    w = f.w
    for i, s in enumerate(f.bays):
        w.panel(s, 11.3, f.width, 2.8, CREAM, .06)
        for h, d in enumerate((-.25, .25)):
            c = s + d * f.width
            w.panel(c, 11.6, 1.16, 2.3, f.pane(2, i, h), .1)
            if m.detail:
                w.panel(c, 12.75, 1.16, .08, SASH, .13)
        if m.detail:
            for d in (-.485, 0, .485):
                w.box(s + d * f.width, 11.3, .26, .2, 2.75, CREAM, .12)


def shaft(m, f):
    """Five floors of paired windows between terra cotta ribs, with arched heads on top."""
    w, wide, n = f.w, 1.2, 8 if m.detail else 4
    for i, s in enumerate(f.bays):
        w.panel(s, 14.6, f.width, 16.95, CREAM, .06)
        for h, d in enumerate((-.25, .25)):
            c = s + d * (f.width - .1)
            for r, z in enumerate(SILLS):
                tint = f.pane(3 + r, i, h)
                if r == 4:
                    w.arch(c, z, wide, 1.95, tint, .1, n)
                else:
                    w.panel(c, z, wide, 2.1, tint, .1)
                if m.detail:
                    w.panel(c, z + 1.02, wide, .08, SASH, .13)
                if r:
                    w.box(c, z - 1.3, wide + .1, .16, 1.15, TRIM, .1)
                    if m.detail:
                        w.panel(c, z - .72, wide - .2, .42, SHADE, .2)
                        w.panel(c, z - 1.2, wide - .3, .3, CREAM, .2)
                        w.panel(c, z - .6, .34, .2, CREAM, .22)
                        w.box(c, z - .16, wide + .16, .26, .12, CREAM, .15)
        for d in (-.5, 0, .5):
            w.box(s + d * (f.width - .24), 14.6, .24, .28, 16.4, CREAM, .16)


def arches(m, f):
    """Two floors under one round arch, the ornamental belt below and swags above."""
    w, n = f.w, 12 if m.detail else 6
    wide = f.width - .1
    for i, s in enumerate(f.bays):
        w.arch(s, 33.3, wide, 7.6, CREAM, .1, n)
        if m.detail:
            w.arch(s, 33.3, wide - .35, 7.42, SHADE, .13, n)
            w.arch(s, 33.3, wide - .55, 7.32, PALE, .16, n)
        inner = wide - 1.05
        w.arch(s, 37.1, inner, 3.25, f.pane(9, i, 0), .2, n)
        for h, d in enumerate((-.25, .25)):
            w.panel(s + d * inner, 33.55, inner / 2 - .12, 2.05, f.pane(8, i, h), .2)
        w.box(s, 35.75, inner + .1, .24, 1.3, TRIM, .16)
        if m.detail:
            w.panel(s, 36.45, inner - .2, .42, SHADE, .3)
            w.panel(s, 35.9, inner - .5, .3, CREAM, .3)
            for d in (-.17, .17):
                w.box(s + d * inner, 37.1, .15, .16, 2.75, CREAM, .25)
            w.panel(s, 38.35, inner, .09, SASH, .26)
            w.panel(s, 34.6, inner, .08, SASH, .23)
            w.box(s, 40.6, .4, .34, .75, CREAM, .17)
    # Carved shields where the arches meet, below the main cornice.
    pitch = f.bays[1] - f.bays[0]
    for s in [f.bays[0] - pitch / 2] + [b + pitch / 2 for b in f.bays]:
        w.box(s, 39.9, .75, .26, 1.3, CREAM, .13)
        if m.detail:
            w.box(s, 39.25, .4, .2, .7, TRIM, .1)
    if m.detail:
        k = round(w.length / .8)
        for i in range(k):
            w.panel(w.length * (i + .5) / k, 32.1, .46, .62, SHADE if i % 2 else TRIM, .27)


def crown(m, f):
    """Bracket rhythm below the cornice and grouped attic windows above it."""
    w = f.w
    k = round(w.length / (.9 if m.detail else 2.2))
    for i in range(k):
        w.box(w.length * (i + .5) / k, 41.05, .36 if m.detail else .6, .78, .62, TRIM, .39)
    for i, s in enumerate(f.bays):
        w.box(s, 44.72, 3.25, .5, .26, CREAM, -.05)
        w.box(s, 43.05, 3.25, .36, .2, CREAM, -.12)
        w.panel(s, 43.25, 3.0, 1.47, SHADE, -.26)
        for j in range(3):
            w.panel(s + (j - 1) * .95, 43.4, .74, 1.2, f.pane(10, i, j), -.22)
        if m.detail:
            for d in (-1.55, 1.55):
                w.box(s + d, 43.25, .18, .3, 1.47, CREAM, -.15)


def corner(m, fronts):
    """Bronze lanterns either side of the corner, and the plain entrance canopy."""
    south, west = (f.w for f in fronts)
    for w, s in ((south, .95), (west, west.length - .95)):
        w.box(s, 4.35, .42, .42, 1.05, warm("d6b27a"), .5)
        if m.detail:
            w.box(s, 5.4, .56, .56, .16, BRONZE, .5)
            w.box(s, 4.2, .5, .5, .15, BRONZE, .5)
            w.box(s, 5.56, .22, .22, .5, BRONZE, .5)
            w.box(s, 3.9, .18, .18, .3, BRONZE, .5)
            w.box(s, 4.6, .12, .35, .14, BRONZE, .2)
    x = south.length / 2 - 2.4
    south.box(x, 2.95, 7, 2.1, .55, SIGN, 1.25)
    if m.detail:
        for d in (-3.3, 3.3):
            south.box(x + d, -.6, .12, .12, 3.55, SIGN, 2.15)
        # Balcony over the Battery Street entrance.
        west_bay = fronts[1].bays[1]
        west.box(west_bay, 5.75, 2.9, .95, .12, BRONZE, .6)
        for z in (6.3, 6.75):
            path = [west.pt(west_bay - 1.4, z, .15), west.pt(west_bay - 1.4, z, 1.03),
                    west.pt(west_bay + 1.4, z, 1.03), west.pt(west_bay + 1.4, z, .15)]
            for a, b in zip(path, path[1:]):
                m.wire(a, b, .025, "4a4740")
        for i in range(9):
            a = west.pt(west_bay - 1.4 + .35 * i, 5.87, 1.03)
            m.wire(a, (*a[:2], 6.75), .018, "4a4740")


def rear(m):
    """Plain brick walls with punched windows, facing the low neighbor and the light court."""
    for i, bays, rows in ((8, 4, range(2, 10)), (3, 2, range(2, 10)), (5, 2, range(2, 10)), (7, 2, range(3, 10))):
        w = m.wall(PLAN[i], PLAN[(i + 1) % len(PLAN)])
        for b in range(bays):
            for r in rows:
                s, z = w.length * (b + .5) / bays, 11.6 + (r - 2) * 3.62
                w.panel(s, z, 1.25, 1.95, ROOM if (r * 5 + b * 3 + i) % 11 == 0 else DARK, .06)
                if m.detail:
                    w.panel(s, z - .16, 1.5, .16, TRIM, .07)
                    w.panel(s, z + .95, 1.25, .08, SASH, .09)


def roof(m):
    attic = [(W + .3, S + .3)] + [(x, S + .3 if y == S else y) for x, y in PLAN[1:-1]] + [(W + .3, N)]
    m.prism(attic, CORNICE, ROOFLINE, PALE, GREY)
    for i, (a, b) in enumerate(zip(attic, attic[1:] + attic[:1])):
        w = m.wall(a, b)
        w.box(w.length / 2, ROOFLINE, w.length, .35, ATTIC - ROOFLINE, PALE, -.175, top=CREAM)
        if i in (0, len(attic) - 1):
            w.box(w.length / 2, ATTIC - .22, w.length, .14, .22, CREAM, .07)
    # Twelfth-floor penthouse, set back behind terraces on both streets.
    pent = [(-5.9, -12.3), (6.45, -12.3), (6.45, -3.6), (5.2, -3.6), (5.2, 1.7), (6.45, 1.7), (6.45, 2.9), (-5.9, 2.9)]
    m.prism(pent, ROOFLINE, PENT, LIGHT, TAN)
    west, south = m.wall(pent[-1], pent[0]), m.wall(pent[0], pent[1])
    for w, bays in ((west, 5), (south, 3)):
        for b in range(bays):
            s = w.length * (b + .5) / bays
            w.panel(s, 45.6, w.length / bays - .7, 2.3, ROOM if b == 1 else DARK, .06)
            if m.detail:
                w.panel(s, 45.6, .09, 2.3, LIGHT, .1)
        w.box(w.length / 2, PENT - .15, w.length, .3, .25, PALE, .1)
    # Rooftop units at the heights and positions in the laser returns.
    m.box(4.55, -9.2, PENT, 4.0, 5.6, .7, LIGHT, bottom=False)
    m.box(4.7, -9.0, PENT + .7, .8, 3.0, .55, STEEL, bottom=False)
    m.box(-2.9, -1.5, PENT, .5, 7.6, .35, STEEL, bottom=False)
    m.box(5.8, 2.2, PENT, 1.3, 1.2, 1.55, STEEL, bottom=False)
    m.box(4.7, -13.1, ROOFLINE, 2.7, 1.6, 2.5, LIGHT, bottom=False)
    m.box(4.65, 5.0, ROOFLINE, 4.0, 4.2, 2.5, LIGHT, bottom=False)
    m.box(3.25, 8.75, ROOFLINE, 1.9, 3.3, 2.5, STEEL, bottom=False)
    m.box(5.6, 8.6, ROOFLINE, 2.1, 2.6, 1.3, STEEL, bottom=False)
    m.box(1.2, 9.0, ROOFLINE, 1.2, 3.8, .95, STEEL, bottom=False)
    m.box(-2.8, 10.2, ROOFLINE, 1.0, 2.4, .8, STEEL, bottom=False)
    if m.detail:
        for y in (4.0, 6.0):
            m.column(4.65, y, ROOFLINE + 2.5, .65, .22, BRONZE, 10)
        for i in range(4):
            m.box(-2.6 + i * 1.15, 6.6, ROOFLINE, .8, .8, .55, STEEL, bottom=False)


def low_wings(m):
    """Low rear wing in the court, and a plain joint against 220 Battery Street."""
    m.box(11.2, 9.1, -2, 5.2, 8.2, 12.7, REAR, top=LIGHT, bottom=False)
    m.box(10.3, 3.7, -2, 7.0, 2.6, 8.75, REAR, top=GREY, bottom=False)
    m.box(2.13, 12.98, -2, 23.3, .76, 11.0, "d5d2ca", top=GREY, bottom=False)


def build(m):
    last = len(PLAN) - 1
    for i, w in enumerate(m.walls(PLAN)):
        foot = 10.5 if i in (0, last) else -2
        if foot > 0:
            m.quad(w.pt(0, -2), w.pt(w.length, -2), w.pt(w.length, foot), w.pt(0, foot), OCHRE)
        m.quad(w.pt(0, foot), w.pt(w.length, foot), w.pt(w.length, CORNICE), w.pt(0, CORNICE),
               BRICK if i in (0, last - 1, last) else REAR)
    m.cap(PLAN, CORNICE, CREAM)
    south = Front(m, PLAN[0], PLAN[1], 3, 4.6, 3.5, 2)
    west = Front(m, PLAN[-1], PLAN[0], 6, 4.35, 3.3, 4)
    fronts = south, west
    street_floors(m, south, (0, 2), (0,))
    street_floors(m, west, (1,), (1, 5))
    for f in fronts:
        third_floor(m, f)
        shaft(m, f)
        arches(m, f)
        crown(m, f)
    band(fronts, 10.4, .4, .5, CREAM)
    band(fronts, 10.8, .42, .92, CREAM, TRIM)
    band(fronts, 14.1, .5, .42, CREAM)
    band(fronts, 31.55, 1.45, .22, CREAM)
    band(fronts, 33.0, .3, .42, CREAM)
    band(fronts, 41.2, .45, .3, CREAM)
    band(fronts, 41.67, .58, .98, CREAM, TRIM)
    corner(m, fronts)
    rear(m)
    roof(m)
    low_wings(m)
