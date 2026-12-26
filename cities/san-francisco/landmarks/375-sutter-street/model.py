"""375 Sutter Street, a 1907 seven-storey brick shop and office building.

Metres. +X runs east along Sutter Street and +Y points toward it. Heights are
survey elevations less 25.0 m. The width, depth, roof levels and rooftop
blocks are measured. Storey heights, joinery and ornament are original
estimates. Signs are left blank. See source.json.
"""
from art import Wall, brick, glass, metal, warm, washed, window

PLACE = dict(
    name="375 Sutter Street", at=[-122.4064624, 37.7893269], angle=9.1,
    group="building", order=92, detail=54, view=[0, 2, 13, 19.65, 56, 205],
    replace=[[[-7.4, -9.9], [7.2, -9.9], [7.2, 9.9], [-7.4, 9.9]]])

W, E, S, N = -7.78, 7.6, -10.8, 10.2      # party walls, rear wall, pier faces
BASE = -3.0
ROOF, CROWN, SIDE = 26.1, 27.6, 26.75
BELT = 9.05                              # top of the two-storey stone base
PIER, BAY = 1.04, 2.545
PITCH = PIER+BAY
BAYS = [(PIER+i*PITCH, PIER+i*PITCH+BAY) for i in range(4)]   # from the east
SILLS = (9.35, 12.65, 15.95, 19.25, 23.0)
HIGH = 2.1

BRICK = brick("a5968a")
DARK = "82756b"
STONE = "d2c8b7"
JOINT = "a99f90"
TRIM = "c6bcab"
PAINT = "d9d6cf"                          # painted metal cornice
SHADOW = "aba79f"
IRON = "3a3f45"
STEEL = metal("4a5058")
SIDEWALL = brick("cdb795")
DECK = "b9b7b0"
PANE = glass("4d626b")
SHOP = glass("36444b")
SIGN = "b5653a"

# Occupied upper rooms as (floor, bay, sash). Both detail levels use the same.
ROOMS = {(0, 0, 1), (0, 2, 0), (1, 3, 1), (2, 1, 0), (3, 2, 1), (4, 0, 0)}


def grade(x):
    return .12-.07*x


def grid(m, w, cols, rows, z0, z1, tint, pane, depth):
    """A wall with openings on shared grid lines. Reveals appear up close."""
    s = sorted({0, w.length, *[v for c in cols for v in c]})
    z = sorted({z0, z1, *[v for r in rows for v in r]})
    for lo, hi in zip(z, z[1:]):
        r = rows.index((lo, hi)) if (lo, hi) in rows else None
        if r is None:
            m.quad(w.pt(0, lo), w.pt(w.length, lo), w.pt(w.length, hi), w.pt(0, hi), tint)
            continue
        for p, q in zip(s, s[1:]):
            if (p, q) not in cols:
                m.quad(w.pt(p, lo), w.pt(q, lo), w.pt(q, hi), w.pt(p, hi), tint)
                continue
            d = -depth if m.detail else 0
            m.quad(w.pt(p, lo, d), w.pt(q, lo, d), w.pt(q, hi, d), w.pt(p, hi, d),
                   pane(r, cols.index((p, q))))
            if m.detail:
                m.quad(w.pt(p, lo), w.pt(p, lo, d), w.pt(p, hi, d), w.pt(p, hi), DARK)
                m.quad(w.pt(q, lo, d), w.pt(q, lo), w.pt(q, hi), w.pt(q, hi, d), DARK)
                m.quad(w.pt(p, hi, d), w.pt(q, hi, d), w.pt(q, hi), w.pt(p, hi), DARK)
                m.quad(w.pt(p, lo), w.pt(q, lo), w.pt(q, lo, d), w.pt(p, lo, d), TRIM)


def base(m):
    """Stone-faced shopfront of 1983, with one entrance and three displays."""
    w = Wall(m, (E, N+.12), (W, N+.12))
    rows = [(BASE, 3.7), (5.65, 8.0)]
    show = {(0, 0), (0, 2), (1, 1)}
    grid(m, w, BAYS, rows, BASE, BELT-.45, STONE,
         lambda r, c: warm("6d6a62") if (r, c) in show else SHOP, .42)
    for i, (p, q) in enumerate(BAYS):
        s, wide = (p+q)/2, q-p
        w.panel(s, 3.7, wide, 1.1, IRON, .03)        # dark metal fascia
        x, _ = w.xy(s)
        floor = grade(x)
        if i != 1:                                    # granite display plinth
            w.box(s, BASE, wide, .4, floor+.95-BASE, "4a3b38", -.16)
        if not m.detail:
            continue
        for z, h in ((3.6, .1), (5.65, .1), (7.9, .1)):
            w.panel(s, z, wide, h, IRON, -.3)
        for edge in (p+.05, q-.05):
            w.panel(edge, 5.65, .1, 2.35, IRON, -.29)
            w.panel(edge, floor+.95 if i != 1 else floor, .1, 3.7-floor-(.95 if i != 1 else 0),
                    IRON, -.29)
        if i == 1:                                    # paired doors
            w.panel(s, BASE, wide, floor+.12-BASE, "4a3b38", -.36)
            w.panel(s, floor, .09, 3.7-floor, IRON, -.29)
            w.panel(s, 2.5, wide, .1, IRON, -.28)
    # Dark granite foot under the piers follows the sloping sidewalk.
    for i in range(5):
        s = i*PITCH+PIER/2
        w.box(s, BASE, PIER+.04, .1, grade(w.xy(s)[0])+.75-BASE, "4a3b38", .02)
    if m.detail:
        for z in (1.65, 2.75, 3.7, 4.78, 5.65, 6.8, 8.0):
            for i in range(5):
                w.panel(i*PITCH+PIER/2, z-.02, PIER, .04, JOINT, .015)
        for p, q in BAYS:
            for f in (1/3, 2/3):
                for z, h in ((4.8, .85), (8.0, .6)):
                    w.panel(p+f*(q-p), z, .035, h, JOINT, .015)
    # Moulded belt that divides stone and brick.
    w.box(w.length/2, BELT-.45, w.length, .5, .2, TRIM, .05)
    w.box(w.length/2, BELT-.25, w.length, .72, .3, TRIM, .1)

    # Projecting entrance canopy with uninscribed side panels.
    s = sum(BAYS[1])/2
    w.box(s, 2.95, 2.4, 2.3, .58, STEEL, 1.15)
    x = E-s
    for side in (-1, 1):
        a = (x+side*1.215, N+.35)
        b = (x+side*1.215, N+2.3)
        a, b = (a, b) if side > 0 else (b, a)
        # Outward faces of the two long sides.
        m.quad((*a, 3.02), (*b, 3.02), (*b, 3.46), (*a, 3.46), SIGN)
    w.panel(s, 3.02, 2.2, .44, SIGN, 2.32)
    m.light(x, N+1.5, 2.8, 5, "ffc98c")


def blade(m):
    """Blank vertical banner on the east pier."""
    x = E-.52
    m.box(x, N+.85, 10.6, .16, .95, 4.1, SIGN)
    for z in (10.45, 14.7):
        m.box(x, N+.7, z, .12, 1.4, .12, IRON)


def shaft(m):
    """Five brick storeys. Recessed bays each hold a pair of sash windows."""
    back = .2
    w = Wall(m, (E, N-back), (W, N-back))
    sash = [c for p, q in BAYS for c in ((p+.12, (p+q)/2-.09), ((p+q)/2+.09, q-.12))]
    rows = [(z, z+HIGH) for z in SILLS]

    def pane(r, c):
        return window("74868b") if (r, c//2, c % 2) in ROOMS else PANE
    grid(m, w, sash, rows, BELT, 25.35, BRICK, pane, .3)
    for i in range(5):
        # Joined into the wall, so the pier has no hidden back face.
        s = i*PITCH+PIER/2
        w.box(s, BELT, PIER, back, 25.35-BELT, BRICK, back/2, top=False)
    for f, z in enumerate(SILLS):
        for b, (p, q) in enumerate(BAYS):
            s, wide = (p+q)/2, q-p
            if f:
                w.box(s, z-.2, wide, .2, .2, TRIM, .1)
            if not m.detail:
                if f < 4:                             # broad tone of the corbels
                    w.panel(s, z+HIGH+.25, wide, .12, DARK, .03)
                continue
            for c in sash[2*b:2*b+2]:
                mid, span = sum(c)/2, c[1]-c[0]
                w.panel(mid, z+1.03, span, .08, IRON, -.2)
                for e in (c[0]+.035, c[1]-.035):
                    w.panel(e, z, .07, HIGH, IRON, -.21)
                w.panel(mid, z+HIGH-.08, span, .08, IRON, -.205)
            if f < 4:
                # Two rows of projecting headers across the spandrel.
                for lift in (.25, .72):
                    w.box(s, z+HIGH+lift+.13, wide, .1, .07, BRICK, .05)
                    n = 11
                    for k in range(n):
                        w.panel(p+(k+.5)*wide/n, z+HIGH+lift, wide/n*.5, .13, DARK, .02)
            else:
                # Stone surround on the top storey.
                w.box(s, z+HIGH, wide, .2, .22, TRIM, .1)
                w.box(s, z, .18, .14, HIGH, TRIM, .07)
    f = Wall(m, (E, N), (W, N))
    f.box(f.length/2, 22.05, f.length, .42, .22, TRIM, .02)
    f.box(f.length/2, 22.27, f.length, .62, .3, TRIM, .07)
    for i in range(5):                                # simple pier capitals
        f.box(i*PITCH+PIER/2, 24.75, PIER+(.1 if 0 < i < 4 else 0), .3, .55, TRIM, .03)


def cornice(m):
    f = Wall(m, (E, N), (W, N))
    mid, full = f.length/2, f.length
    f.box(mid, 25.3, full, .5, .35, PAINT, -.1)
    f.box(mid, 25.65, full, .4, .75, SHADOW, -.1)
    f.box(mid, 26.4, full, .85, .25, PAINT, .1)
    f.box(mid, 26.65, full, 1.1, .35, PAINT, .13)
    f.box(mid, 27.0, full, .8, .6, PAINT, .1)
    for i in range(5):                                # large scroll brackets
        s = min(max(i*PITCH+PIER/2, .3), full-.3)
        f.box(s, 25.45, .5, .55, .95, PAINT, .25)
        if m.detail:
            f.box(s, 25.3, .4, .3, .3, PAINT, .2)
            f.box(s, 26.1, .56, .66, .3, PAINT, .3)
    if m.detail:
        n = 24
        for i in range(n):
            s = full*(i+.5)/n
            f.box(s, 26.15, .26, .5, .25, PAINT, .3)
        for i in range(30):                           # upright leaf-like blocks
            s = full*(i+.5)/30
            f.box(s, 27.05, .2, .1, .42, TRIM, .53)


def side_walls(m):
    e = Wall(m, (E, S), (E, N-.2))
    cols = [(y-S-.45, y-S+.45) for y in (-6.6, -2.4, 1.6)]
    rows = [(z, z+1.75) for z in (12.8, 16.1, 19.4, 22.7)]
    on = {(0, 2), (2, 0), (3, 1)}
    grid(m, e, cols, rows, BASE, ROOF, SIDEWALL,
         lambda r, c: window("74868b") if (r, c) in on else PANE, .25)
    s = Wall(m, (W, S), (E, S))
    cols = [(2.2, 3.5), (7.0, 8.3), (11.8, 13.1)]
    on = {(1, 1), (3, 0), (4, 2)}
    grid(m, s, cols, [(z, z+1.75) for z in (6.2, 9.5, 12.8, 16.1, 19.4, 22.7)], BASE, ROOF,
         SIDEWALL, lambda r, c: window("74868b") if (r, c) in on else PANE, .25)
    for w, c, rs in ((e, [(y-S) for y in (-6.6, -2.4, 1.6)], rows),
                     (s, [2.85, 7.65, 12.45], [(z,) for z in (6.2, 9.5, 12.8, 16.1, 19.4, 22.7)])):
        if m.detail:
            for x in c:
                for r in rs:
                    w.panel(x, r[0]+.84, .9, .07, IRON, -.18)
                    w.box(x, r[0]-.12, 1.2 if w is e else 1.5, .14, .12, TRIM, .07)
    m.quad((W, N-.2, BASE), (W, S, BASE), (W, S, ROOF), (W, N-.2, ROOF), SIDEWALL)
    # Closes the narrow wedge beside the low eastern neighbour.
    m.prism([(E, S+.4), (E+.36, S+.4), (E+.04, N-.3), (E, N-.3)], BASE, 8.8, SIDEWALL, cap=DECK)


def slab(m, x0, x1, y0, y1, z, top, tint, cap=None):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, tint, top=cap, bottom=False)


def roof(m):
    m.cap([(W, S), (E, S), (E, N-.5), (W, N-.5)], ROOF, DECK)
    # Broad raised cap behind the cornice, then stepped side parapets.
    slab(m, W, E, 8.5, N-.3, ROOF-.7, CROWN, PAINT, "cfccc4")
    for x0, x1 in ((W, W+.45), (E-.5, E)):
        slab(m, x0, x1, 5.8, 8.5, ROOF, CROWN, SIDEWALL, TRIM)
        slab(m, x0, x1, S+.6, 5.8, ROOF, SIDE, SIDEWALL, TRIM)
    slab(m, W, E, S, S+.6, ROOF, SIDE, SIDEWALL, TRIM)

    # Lift and stair head against the taller western neighbour.
    house = "c9c5bb"
    slab(m, -7.33, -4.05, -1.8, 3.2, ROOF, 28.9, house, "d8d6cf")
    slab(m, -7.33, -5.1, 3.2, 4.8, ROOF, 28.75, house, "d8d6cf")
    slab(m, -7.33, -4.05, -5.5, -1.8, ROOF, 27.45, house, DECK)
    slab(m, -6.6, -4.05, -6.7, -5.5, ROOF, 28.5, house, "d8d6cf")

    # Raised plant platform inside a tall open screen.
    screen, floor = "d3d1ca", 27.9
    m.cap([(-4.05, -6.1), (1.95, -6.1), (1.95, 5.8), (0, 5.8), (0, 4.0), (-4.05, 4.0)],
          floor, "a3a49f")
    slab(m, 1.95, 2.3, -6.1, 6.1, ROOF, 29.7, screen)
    slab(m, -4.05, 2.3, -6.45, -6.1, ROOF, 29.7, screen)
    slab(m, -4.05, .2, 4.0, 4.35, ROOF, 29.7, screen)
    slab(m, 0, 1.95, 5.8, 6.1, ROOF, 29.7, screen)
    m.quad((0, 5.8, ROOF), (0, 4.35, ROOF), (0, 4.35, floor), (0, 5.8, floor), screen)
    slab(m, -4.05, -2.4, -6.1, 4.0, ROOF, 29.2, screen, "bfc1bd")
    plant = metal("aeb3b2")
    slab(m, -2.3, .9, 1.6, 3.6, floor, 29.3, plant)
    slab(m, -1.05, 1.0, -2.0, .5, floor, 31.35, plant)
    slab(m, -1.6, .6, -2.7, -2.0, floor, 30.3, plant)
    slab(m, -1.0, .5, -5.0, -2.9, floor, 29.45, plant)
    # Steel stair from the roof up to the platform.
    steps = 8 if m.detail else 3
    for i in range(steps):
        a, b = -2.4+2.4*i/steps, -2.4+2.4*(i+1)/steps
        slab(m, a, b, 4.5, 5.7, ROOF, ROOF+(floor-ROOF)*(i+1)/steps, STEEL)
    if m.detail:
        m.rail([(-2.4, 5.75, 27.1), (0, 5.75, 28.9)], .035, STEEL, 4)
        for x, y, z in ((-1.6, 2.6, 29.3), (.1, 2.6, 29.3), (0, -.7, 31.35), (-.25, -4, 29.45)):
            m.column(x, y, z, .52, .1 if z < 31 else .04, IRON, 12)
        for x, y in ((4.6, -7.6), (5.2, 2.6), (-3.0, -8.6), (4.2, -2.2), (-2.6, 7.1)):
            m.column(x, y, ROOF, .16, .6, plant, 8)
        m.box(4.9, .4, ROOF, 1.3, 1.6, .3, plant, top=glass("6f868e"), bottom=False)


def escape(m):
    """Iron fire escape on the west bay."""
    f = Wall(m, (E, N), (W, N))
    p, q = BAYS[3]
    s, wide = (p+q)/2, q-p+.3
    for i, z in enumerate(SILLS):
        z -= .22
        f.box(s, z, wide, .85, .08, IRON, .5)
        if not m.detail:
            f.panel(s, z+.86, wide, .07, IRON, .92)
            continue
        for lift in (.5, .92):
            f.box(s, z+lift, wide, .05, .05, IRON, .9)
            for e in (s-wide/2, s+wide/2):
                f.box(e, z+lift, .05, .8, .05, IRON, .5)
        for k in range(12):
            f.panel(s-wide/2+wide*k/11, z, .035, .95, IRON, .9)
        if i < 4:
            top = SILLS[i+1]-.22
            lean = .75 if i % 2 else -.75
            for d in (.45, .8):
                m.beam(f.pt(s-lean, z+.08, d), f.pt(s+lean, top, d), .035, IRON, 4)
            for k in range(1, 9):
                t = k/9
                f.box(s-lean+2*lean*t, z+.08+(top-z-.08)*t, .2, .35, .03, IRON, .625)


def build(m):
    base(m)
    shaft(m)
    cornice(m)
    side_walls(m)
    roof(m)
    escape(m)
    blade(m)
