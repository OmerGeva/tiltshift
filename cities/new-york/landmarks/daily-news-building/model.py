"""Daily News Building: Hood's striped tower, printing plant and 1950s annex."""
from math import cos, sin, tau

from art import Wall, ashlar, brick, glass, lit, metal, pavers, window

PLACE = dict(name="Daily News Building", at=[-73.9731647, 40.7497573],
             angle=-29.06, group="tower", replace=[[0, 0, 16, 16]],
             view=[-6, 0, 62, 17.55, 54, 165], detail=60)

WHITE = brick("ddd6c8")
BROWN = brick("7e5949")
STONE = ashlar("b9b4a9")
ALUMINUM = "c3c7c6"
BLACK = metal("2b2d30")
BRONZE = metal("8a6a43")
ROOF = "a39c90"
TAN = "c3ab8a"
PANES = [glass("43535a"), glass("536a6d"), glass("809793"), glass("3b474e")]
LIT = window("75695a")
# Glass and spandrel together, for one strip per bay in the distance.
STRIPS = {"tower": "62493f", "annex": "61534c", "plant": "60483e"}

# Plan lines, in metres along and across 42nd Street.
A, B, C, D, E, F, G = -48, -42.8, -23.85, -18.7, -12.95, -7.57, -1.05
P, H, I, J = 40.85, 44.92, 47.98, 51.8
S = -29.67

# x, y, x, y, roof height, walls, roof
BLOCKS = [
    (A, 23, D, 28.7, 39.7, BROWN, ROOF),
    (A, 4.06, B, 23, 125.2, BROWN, ROOF),
    (A, -1.15, B, 4.06, 62.2, BROWN, ROOF),
    (A, -26, B, -1.15, 39.5, BROWN, ROOF),
    (C, 4.06, D, 23, 126, BROWN, ROOF),
    (B, 18, C, 23, 133.2, BROWN, ROOF),
    (B, -16.6, C, -11.7, 140, BROWN, TAN),
    (B, -22.5, C, -16.6, 103.9, BROWN, ROOF),
    (B, -26, C, -22.5, 50.9, BROWN, ROOF),
    (C, -22.5, E, -13.95, 45.6, BROWN, ROOF),
    (C, -26, E, -22.5, 39.4, BROWN, ROOF),
    (A, S, E, -26, 28.8, BROWN, ROOF),
    (E, S, F, -22.3, 45.6, WHITE, ROOF),
    (F, -26, G, -22.3, 49.2, WHITE, ROOF),
    (F, S, G, -26, 39, BROWN, TAN),
    (G, S, H, -22.3, 39, BROWN, TAN),
    (H, S, J, 0, 39, BROWN, TAN),
    (C, -13.95, H, 0, 57.7, BROWN, TAN),
    (E, -22.3, H, -13.95, 57.7, BROWN, TAN),
    (C, 0, D, 4.06, 71.9, BROWN, ROOF),
    (D, 0, I, 18, 71.9, BROWN, "aaa59b"),
    (D, 18, P, 29.84, 13.7, STONE, ROOF),
]
COOLING = (3.5, 13.65, 25.55, 35.65)
CORE = (B, -11.7, C, 18, 148)


def height(x, y):
    return max((b[4] for b in BLOCKS + [CORE]
                if b[0] < x < b[2] and b[1] < y < b[3]), default=0)


def occupied(side, bay, floor):
    value = side*173 + bay*131 + floor*317
    return (value*value//41 + value*7) % 23 < 4


def pane(side, bay, floor):
    value = side*59 + bay*83 + floor*47
    return PANES[(value*value//13 + value) % 4]


# First sill, storey height, window height
FLOORS = {
    "tower": [(9.35+3.9*j, 2.3) for j in range(8)] +
             [(40.6+3.55*j, 1.95) for j in range(30)],
    "annex": [(6.9+3.88*j, 2.5) for j in range(17)],
    "added": [(40+3.72*j, 2.4) for j in range(5)],
    "plant": [(8.4+3.85*j, 2.5) for j in range(8)],
}


def pier(m, w, left, right, low, high, tint, out):
    """Set into the wall so the parapet has a back. Only the face shows far away."""
    a, b, c, d = w.xy(left, out), w.xy(right, out), w.xy(right, -.4), w.xy(left, -.4)
    solid = m.detail or high > 140
    for p, q in ((a, b), (b, c), (d, a))[:3 if solid else 1]:
        m.quad((*p, low), (*q, low), (*q, high), (*p, high), tint)
    if not solid:
        return
    m.quad((*c, high-1.4), (*d, high-1.4), (*d, high), (*c, high), tint)
    m.quad(*[(*p, high) for p in (a, b, c, d)], tint)


def facade(m, side, a, b, count, kind="tower", ends=(1, 1), blank=None, entry=None):
    """Lay out bays on one wall. Each runs from the roof next door to its own."""
    w = Wall(m, a, b)
    aluminum = kind in ("annex", "added")
    out = .42 if aluminum else .3
    if kind == "plant":
        # Three windows between broad piers.
        unit, broad, thin = w.length/count, 2, .5
        wide = (unit-broad-2*thin)/3
        bays, posts = [], []
        for g in range(count):
            for k in range(3):
                bays.append((g*unit+broad/2+wide/2+k*(wide+thin), wide))
                posts.append((g*unit-broad/2, g*unit+broad/2) if not k else
                             (bays[-1][0]-wide/2-thin, bays[-1][0]-wide/2))
        posts.append((w.length-broad/2, w.length+broad/2))
    else:
        edge = .12 if aluminum else .35
        pitch = (w.length-2*edge)/count
        thick = .62 if aluminum else pitch*.45
        bays = [(edge+(i+.5)*pitch, pitch-thick) for i in range(count)]
        posts = [(edge+i*pitch-thick/2, edge+i*pitch+thick/2) for i in range(count+1)]
    posts[0] = (-out if ends[0] else 0, posts[0][1])
    posts[-1] = (posts[-1][0], w.length+out if ends[1] else w.length)
    lows = [height(*w.xy(s, .8)) for s, _ in bays]
    tops = [height(*w.xy(s, -.8)) for s, _ in bays]
    step = 3 if kind == "plant" else 2
    full = []
    for i, (left, right) in enumerate(posts):
        near = [k for k in (i-1, i) if 0 <= k < len(bays)]
        low, high = min(lows[k] for k in near), max(tops[k] for k in near)
        if high <= low+.1:
            continue
        ground = low == 0
        whole = i % step == 0 or i == len(bays)
        if ground and whole:
            full.append((left, right))
        if ground and entry and entry[0] < (left+right)/2 < entry[1]:
            low = 16
        elif ground:
            low = -3 if whole and not (kind == "annex") else 5.6 if kind == "annex" else 7.7
        m_top = high+(.75 if aluminum else 1.05)
        pier(m, w, left, right, low, m_top if high < 148 else 148.8,
             ALUMINUM if aluminum else WHITE, out)
    for i, (s, wide) in enumerate(bays):
        low, high = lows[i], tops[i]
        if high <= low+.1:
            continue
        first = low if low else 6
        if entry and entry[0] < s < entry[1] and not low:
            first = 16.8
        rows = [(j, z, h) for j, (z, h) in enumerate(FLOORS[kind])
                if z > first+.3 and z+h < high-(3.4 if high == 148 else .7)
                and not (blank and blank(i, z))]
        if not m.detail and rows:
            z0, z1 = rows[0][1], rows[-1][1]+rows[-1][2]
            w.panel(s, z0, wide, z1-z0, STRIPS["annex" if aluminum else kind], .05)
        for j, z, h in rows:
            on = occupied(side, i, j)
            if m.detail or on:
                w.panel(s, z, wide, h, LIT if on else pane(side, i, j), .09)
        if m.detail and high < 148:
            # Little stepped brick parapets between the pier ends.
            w.box(s, high, wide*.98, .34, .4, BROWN, -.17)
            if not aluminum:
                w.box(s, high-.75, wide*.36, .2, 1.45, "996f58", .1)
    return w, full


def shops(w, full, m, docks=()):
    """Broad openings and a dark ornamental band between the long piers."""
    for i, ((_, left), (right, _)) in enumerate(zip(full, full[1:])):
        s, wide = (left+right)/2, right-left
        if wide < .5 or wide > 9:
            continue
        w.panel(s, 6.25, wide, 1.1, BLACK, .16)
        w.panel(s, .7, wide, 5.45,
                "4c4d4c" if i in docks else LIT if i % 4 == 1 else PANES[1], .1)
        if m.detail:
            w.panel(s, 0, wide, .7, STONE, .13)
            for k in (-1, 1) if i not in docks else ():
                w.panel(s+k*wide*.17, .7, .11, 5.45, BLACK, .15)
            if i in docks:
                for k in range(3):
                    w.panel(s, 1.6+k*1.4, wide, .12, "717270", .14)


def entrance(m, w):
    """Granite frontispiece. The carved scene and lettering are left out."""
    s = w.length/2
    w.box(s, -3, 11.7, .95, 20, STONE, .45)
    w.box(s, 17, 8.6, .8, .75, STONE, .4)
    for k in (-1, 0, 1):
        w.panel(s+k*2.55, 6.3, 2.1, 8.4, "a19c92", .97)
    w.box(s, 4.15, 7.4, 2, .95, BLACK, 1.1)
    w.panel(s, .1, 6.6, 4.05, BRONZE, .97)
    for k in (-1, 0, 1):
        w.panel(s+k*2.05, .2, 1.65, 3.5, LIT, 1.02)
    for k in (-1, 1):
        x, y = w.xy(s+k*6.35, .7)
        m.column(x, y, 1, .42, 14.2, lit("a58f68"), 8)
        m.column(x, y, 15.2, .5, 1.5, BLACK, 8)
        m.column(x, y, -3, .55, 4, BLACK, 8)
        if m.detail:
            for j in range(6):
                w.box(s+k*6.2, 3+j*2.1, 1.35, 1.1, .2, BLACK, .72)


def podium(m):
    """Low storefront wing and the sheltered corner on Second Avenue."""
    w = Wall(m, (P, 29.84), (D, 29.84))
    n = 13
    pitch = (w.length-.7)/n
    w.panel(w.length/2, .45, w.length-.7, 10.2, metal("4a4744"), .05)
    for i in range(n):
        s = .35+(i+.5)*pitch
        w.panel(s, .7, pitch*.88, 5.7, LIT if i % 5 == 2 else PANES[1], .1)
        w.panel(s, 7.1, pitch*.88, 3.2, LIT if i % 7 == 4 else PANES[0], .1)
        if m.detail:
            w.panel(s, 7.1, .1, 3.2, BLACK, .15)
            w.box(s-pitch/2, .2, .26, .3, 10.5, metal("5e5854"), .15)
    side = Wall(m, (P, 18), (P, 29.84))
    side.panel(8.3, .7, 4.6, 5.6, PANES[1], .1)
    if m.detail:
        for z in (.55, 1.1):
            for a, b in (((D, 29.5), (P-.35, 29.5)), ((P-.35, 29.5), (P-.35, 18.6))):
                m.wire((*a, 13.7+z), (*b, 13.7+z), .035, "8b8d8c")

    with m.drape():
        m.cap([(P, 18), (I, 18), (I, 0), (J+.6, 0), (J+.6, 30.6), (P, 30.6)],
              .09, pavers("d5cec2"))
    # The canopy wraps the corner. Set-back glass sits between the columns.
    m.box((P+J-1.2)/2, 19.1, 4.55, J-1.2-P, 2.2, 1.25, BLACK)
    m.box((I+J-1.2)/2, 9, 4.55, J-1.2-I, 18, 1.25, BLACK)
    for wall, n in ((Wall(m, (I, 0), (I, 18)), 7), (Wall(m, (I, 18), (P, 18)), 3)):
        pitch = wall.length/n
        wall.panel(wall.length/2, 3.5, wall.length, 1.05, BRONZE, .1)
        for i in range(n):
            wall.panel((i+.5)*pitch, .1, pitch*.7, 3.4,
                       LIT if (i+n) % 3 == 0 else PANES[0], .1)
            wall.box(i*pitch+.1, -3, .55, .5, 7.55, WHITE, .3)


def core(m):
    """A tall screen hides the plant deck, stair heads and antennas."""
    x0, y0, x1, y1, top = CORE
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    t = .6
    inner = [(x0+t, y0+t), (x1-t, y0+t), (x1-t, y1-t), (x0+t, y1-t)]
    rim = top-.5
    m.sides(ring, -3, ring, rim, BROWN)
    m.sides(inner[::-1], 140.5, inner[::-1], rim, "a18c78")
    m.cap(ring, rim, WHITE, holes=(inner[::-1],))
    m.cap(inner, 140.5, "77736c")
    # North machine deck, then the surveyed L-shaped enclosure above it.
    m.box(-33.32, 10.7, 140.5, 17.75, 13.4, 5.3, "8f8a80", bottom=False)
    m.box(-38.2, 12.4, 145.8, 5.5, 4.5, 3, WHITE, top=ROOF, bottom=False)
    m.box(-36, 8, 145.8, 5, 4.2, 3, WHITE, top=ROOF, bottom=False)
    m.box(-36.5, 3.4, 140.5, 3.6, 5, 8.3, WHITE, top=ROOF, bottom=False)
    m.box(-33.2, -.65, 140.5, 2.5, 3.7, 8.3, WHITE, top=ROOF, bottom=False)
    m.box(-30.2, -3.9, 140.5, 4.35, 4.25, 5.4, "9c978c", bottom=False)
    if m.detail:
        dish(m, -28.5, 8.5, 145.8, 1.7)
        dish(m, -27.6, 1.6, 140.5, 1.9)
        dish(m, -31.5, -8.3, 140.5, 1.8)
        m.column(-39.6, -3.4, 140.5, 1.2, 3.1, "9a6a4c", 10, upper=1.1)
    for x, y in ((-41.2, 16.4), (-25.2, 16.4), (-25.2, -10.1)):
        m.beam((x, y, 141), (x, y, 153), .07, "aaaeaf", 3)
    if m.detail:
        for x in range(4):
            m.box(-39.3+x*4, -14.6, 140, 2.5, 2.1, .12, "9c7d60", bottom=False)
        m.box(-33.3, -12.6, 140, 16.6, 1.2, 1.3, "d9d2c4", bottom=False)


def dish(m, x, y, z, r):
    m.beam((x, y, z), (x, y, z+1.5), .14, "8d9293", 4)
    ring = []
    for i in range(10):
        a = tau*i/10
        # Tilted toward the southern sky.
        ring.append((x+r*cos(a)+.2, y+r*.78*sin(a)-.35, z+1.95+r*.62*sin(a)))
    for p, q in zip(ring, ring[1:]+ring[:1]):
        m.tri((x, y, z+1.45), p, q, "e8e9e6")
        m.tri((x, y, z+1.45), q, p, "b9bcba")


def roofs(m):
    # Stair and machine rooms on the 1950s wings.
    m.box(35.52, -2.95, 57.7, 7.2, 5.86, 7.2, WHITE, top=ROOF, bottom=False)
    for x, y, w, d, h in ((-6.8, -11.3, 3.1, 4.3, 3), (21, -11.2, 3.1, 6.2, 3)):
        m.box(x, y, 57.7, w, d, h, "ded8cb", bottom=False)
    for x in COOLING:
        m.box(x, 8.5, 71.9, 3.5, 3.7, 3.3, metal("a4aaaa"), bottom=False)
        m.column(x, 8.5, 75.2, 1.45, .55, metal("848c8d"), 10, cap="3b4041")
    if m.detail:
        for x in COOLING:
            m.box(x, 8.5, 75.8, 2.7, .24, .08, "b9bebd", bottom=False)
            m.box(x, 8.5, 75.8, .24, 2.7, .08, "b9bebd", bottom=False)
            m.box(x, 12.2, 71.9, 3.1, 3.4, 2.1, "b7b1a5", bottom=False)
        m.beam((COOLING[0], 5.9, 72.6), (COOLING[-1], 5.9, 72.6), .24, "c3c6c4", 4)
        m.box(-15.6, 9, 71.9, 2.6, 9, 1.8, "aaa79e", bottom=False)
        dish(m, 8.6, 7.6, 71.9, 1.7)
        dish(m, 48.2, -13.4, 39, 1)
        m.box(8.6, -8.6, 57.7, 4.2, 3.1, 1.3, "85837d", bottom=False)
        m.box(40.7, -26.7, 39, 6.2, 2.6, 2.2, "b8b3a8", bottom=False)


def build(m):
    for x0, y0, x1, y1, top, tint, roof in BLOCKS:
        m.prism([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], -3, top, tint, cap=roof)
    core(m)

    # 42nd Street base and the notched north face.
    front = (D, 28.7), (A, 28.7)
    w, full = facade(m, 0, *front, 11, entry=(8, 21.3))
    shops(w, full, m)
    entrance(m, w)
    facade(m, 1, (D, 23), (C, 23), 2, ends=(1, 0))
    facade(m, 1, (C, 23), (B, 23), 7, ends=(0, 0))
    facade(m, 2, (B, 23), (A, 23), 2, ends=(0, 1))
    facade(m, 1, (C, 18), (B, 18), 7)
    # West face, stepping toward 41st Street.
    for k, (a, b, n) in enumerate(((28.7, 23, 2), (23, 4.06, 7), (4.06, -1.15, 2),
                                   (-1.15, -26, 9), (-26, S, 1))):
        w, full = facade(m, 3+k, (A, a), (A, b), n, ends=(k == 0, k == 4))
        shops(w, full, m)
    for k, (a, b, n) in enumerate(((23, 18, 2), (18, -11.7, 11), (-11.7, -16.6, 2),
                                   (-16.6, -22.5, 2), (-22.5, -26, 1))):
        facade(m, 9+k, (B, a), (B, b), n, ends=(k == 0, k == 4))
        facade(m, 15+k, (C, b), (C, a), n, ends=(k == 4, k == 0))
    # East projection. Lift bays are solid brick in the upper storeys.
    facade(m, 21, (D, 4.06), (D, 23), 7, ends=(1, 1),
           blank=lambda i, z: i in (2, 4) or i == 3 and (z < 92 or 96 < z < 107))
    facade(m, 22, (D, 23), (D, 28.7), 2, ends=(0, 1))
    facade(m, 23, (C, 4.06), (D, 4.06), 2)
    facade(m, 24, (A, 4.06), (B, 4.06), 2)
    facade(m, 25, (A, -1.15), (B, -1.15), 2)
    # South terraces.
    for k, y in enumerate((-11.7, -16.6, -22.5, -26)):
        facade(m, 26+k, (B, y), (C, y), 7, ends=(k < 3, k < 3))
    facade(m, 30, (A, -26), (B, -26), 2, ends=(1, 0))
    facade(m, 31, (C, -26), (E, -26), 4, ends=(0, 0))
    facade(m, 32, (C, -22.5), (E, -22.5), 4, ends=(0, 0))
    w, full = facade(m, 33, (A, S), (E, S), 13, ends=(1, 0))
    shops(w, full, m)

    # Printing plant, blank stair tower and north return on Second Avenue.
    w, full = facade(m, 34, (F, S), (J, S), 7, "plant", ends=(0, 1))
    shops(w, full, m, docks=(0, 1, 2, 3))
    w, full = facade(m, 35, (J, S), (J, 0), 3, "plant")
    shops(w, full, m)
    Wall(m, (J, 0), (I, 0)).box((J-I)/2, -3, J-I, .3, 42.6, WHITE, .1)
    stair = Wall(m, (E, S), (F, S))
    if m.detail:
        for j in range(10):
            stair.panel(4, 5+j*3.85, .55, 1.3, PANES[3], .06)

    # Aluminum fins on the annex and the storeys above the plant.
    facade(m, 36, (I, 18), (D, 18), 25, "annex", ends=(1, 0))
    facade(m, 37, (I, 0), (I, 18), 7, "annex")
    facade(m, 38, (D, 0), (I, 0), 25, "annex", ends=(0, 1))
    facade(m, 39, (E, -22.3), (H, -22.3), 22, "added")
    facade(m, 40, (H, -22.3), (H, 0), 8, "added", ends=(1, 0))
    facade(m, 41, (E, -13.95), (E, -22.3), 3, "added", ends=(0, 1))
    facade(m, 42, (C, -13.95), (E, -13.95), 4, "added", ends=(0, 0))
    podium(m)
    roofs(m)
