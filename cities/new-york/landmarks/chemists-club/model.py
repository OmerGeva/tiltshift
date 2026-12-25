"""The Chemists' Club, 52 East 41st Street. The stone front faces local +Y."""
from art import ashlar, brick, glass, leaf, lit, metal, warm, window

PLACE = dict(name="The Chemists' Club", group="tower",
             at=[-73.9791264, 40.7516112], angle=-29.05,
             replace=[[0, 0, 5, 5]], anchor=[0, 0, 64.4],
             view=[0, 12, 29, 19.75, 45, 156], detail=90)

# Plan edges and the light court on the east side.
W, E, S, N = -9.05, 9.08, -16.36, 16.37
CX, C0, C1 = 5.2, 2.1, 7.8
STONE, RUSTIC = ashlar("dfd2ba"), ashlar("d0bea1")
TRIM, SHADE = "eadfc9", "b7a688"
RED, REAR, STUCCO = brick("704a42"), brick("a98872"), "cbbca4"
ROOF, COPING = "827c74", "a79c8c"
DARK, FRAME = glass("303b45"), metal("3c4146")
GREEN = metal("8fb3a0")

BAYS = (2.05, 5.35, 9.065, 12.78, 16.08)
PIERS = (.72, 3.62, 7.2, 10.93, 14.51, 17.41)
TYPICAL = [23.45+3.74*i for i in range(5)]
FLOORS = [.8, 5.4, 9.7, 14.1, 20.2, *TYPICAL, 42.4]


def pane(side, floor, bay):
    """Occupied rooms do not change with the detail level."""
    seed = (37*side+53*floor+29*bay+17*floor*bay+11*bay*bay) % 97
    return warm("91775a") if seed < 9 else window("6b6863") if seed < 18 else DARK


def opening(m, w, s, z, width, height, paint, frame=TRIM):
    if m.detail:
        w.panel(s, z-.1, width+.32, height+.26, frame, .045)
    w.panel(s, z, width, height, paint, .085)
    if m.detail:
        w.panel(s, z+height*.55, width, .08, FRAME, .12)
        w.box(s, z-.24, width+.42, .3, .15, TRIM, .06)


def rail(m, w, a, b, z, out):
    """An original pattern of upright bars and small fans."""
    mid, span = (a+b)/2, b-a
    w.box(mid, z+.98, span, .09, .09, GREEN, out)
    w.box(mid, z+.08, span, .07, .08, GREEN, out)
    n = round(span/1.02)
    for i in range(n+1):
        s = a+span*i/n
        w.box(s, z, .08, .08, 1.02, GREEN, out)
        if m.detail and i < n:
            c = s+span/n/2
            for d in (-.36, -.18, 0, .18, .36):
                w.panel(c+d*.78, z+.16, .055, .82-abs(d)*.75, GREEN, out+.01)
            w.panel(c, z+.18, .58, .1, GREEN, out+.025)


def front(m):
    w = m.wall((E, N), (W, N))
    L, mid = w.length, w.length/2
    # Broad stone fields. Each face has one owner.
    w.panel(mid, 0, L, 9.2, RUSTIC, 0)
    w.panel(mid, 9.2, L, 37.2, STONE, 0)
    if m.detail:
        w.box(mid, 0, L, .22, .62, SHADE, .11)
        for i in range(1, 14):
            w.panel(mid, .62+i*.6, L, .045, SHADE, .018)
    # Two rusticated storeys.
    for i, s in enumerate(BAYS):
        if i != 2:
            opening(m, w, s, 1.15, 1.45 if i in (0, 4) else 1.75, 3.05,
                    warm("ae845c") if i in (3, 4) else DARK, SHADE)
        opening(m, w, s, 5.85, 1.35 if i in (0, 4) else 1.7, 2.05,
                pane(0, 1, i), SHADE)
    # The entrance has a deep portal and a plain stone hood.
    w.panel(mid, .12, 2.9, 4.35, TRIM, .07)
    w.panel(mid, .15, 1.9, 3.25, glass("29231f"), .11)
    w.panel(mid, 2.72, 1.72, .5, warm("d49a5b"), .15)
    w.box(mid, 4.45, 3.7, .75, .32, TRIM, .35)
    if m.detail:
        for d in (-1.2, 1.2):
            w.box(mid+d, .12, .42, .3, 3.7, TRIM, .15)
            w.box(mid+d, 3.8, .34, .52, .65, SHADE, .26)
        for d in (-.93, 0, .93):
            w.panel(mid+d, .15, .07, 2.55, metal("a37a48"), .17)
        w.box(mid, 0, 3.1, .9, .14, SHADE, .45)
        for d in (-2.0, 2.0):
            w.box(mid+d, 2.35, .26, .3, .62, lit("ffc478"), .3)
            w.box(mid+d, 2.97, .38, .4, .1, FRAME, .3)
            for dd in (0, 3.2):
                p = mid+d+dd*(1 if d > 0 else -1)
                x, y = w.xy(p, .95)
                m.column(x, y, 0, .3, .62, "e5e2d8", 8, .4)
                m.ellipsoid(x, y, 1.0, .43, .43, .58, leaf("577448"), 7, 4)
    # Restaurant canopy on the west bay, without lettering.
    a, b = 14.98, 17.18
    arc = [(3.65, .08), (3.5, .62), (3.12, 1.02), (2.6, 1.18)]
    maroon = "713139"
    for (z1, o1), (z2, o2) in zip(arc, arc[1:]):
        m.quad(w.pt(a, z2, o2), w.pt(b, z2, o2), w.pt(b, z1, o1), w.pt(a, z1, o1), maroon)
    for s, flip in ((a, 0), (b, 1)):
        fan = [w.pt(s, 2.6, .08)]+[w.pt(s, z, o) for z, o in arc]
        for p, q in zip(fan[1:], fan[2:]):
            m.tri(fan[0], *((q, p) if flip else (p, q)), maroon)
    # Main balcony on paired consoles.
    w.box(mid, 8.95, L, .34, .3, TRIM, .17)
    w.box(mid, 9.25, 12.1, 1.3, .27, TRIM, .65)
    rail(m, w, mid-6, mid+6, 9.52, 1.23)
    if m.detail:
        for s in PIERS[1:5]:
            for d in (-.34, .34):
                w.box(s+d, 8.45, .34, .95, .8, SHADE, .48)
        for s in (mid-6, mid+6):
            m.beam(w.pt(s, 10.54, .1), w.pt(s, 10.54, 1.23), .045, GREEN, 4)
            for o in (.35, .7, 1.0):
                m.beam(w.pt(s, 9.55, o), w.pt(s, 10.54, o), .025, GREEN, 3)
        for s in (BAYS[0], BAYS[4]):
            w.panel(s-.1 if s < mid else s+.1, 9.55, 1.45, .72, GREEN, .15)
    # Double-height order. Pediments mark only the three middle bays.
    for s in PIERS:
        w.box(s, 9.52, .86, .34, 8.0, TRIM, .17)
        w.box(s, 17.42, 1.14, .5, .72, TRIM, .25)
        if m.detail:
            w.box(s, 9.52, 1.04, .46, .36, TRIM, .23)
            for d in (-.27, -.09, .09, .27):
                w.panel(s+d, 10.0, .07, 7.25, SHADE, .36)
            for d in (-.36, 0, .36):
                w.box(s+d, 17.5, .2, .2, .42, SHADE, .55)
    for i, s in enumerate(BAYS):
        opening(m, w, s, 9.85, 1.4 if i in (0, 4) else 1.65, 3.0, pane(0, 2, i))
        opening(m, w, s, 14.75, 1.32 if i in (0, 4) else 1.6, 2.65, pane(0, 3, i))
        if i in (1, 2, 3):
            w.box(s, 13.12, 2.55, .56, .18, TRIM, .28)
            p, q, r = w.pt(s-1.28, 13.3, .54), w.pt(s+1.28, 13.3, .54), w.pt(s, 13.93, .54)
            m.tri(p, q, r, TRIM)
            pp, qq, rr = w.pt(s-1.28, 13.3, .01), w.pt(s+1.28, 13.3, .01), w.pt(s, 13.93, .01)
            m.quad(q, qq, rr, r, TRIM)
            m.quad(r, rr, pp, p, TRIM)
            if m.detail:
                for d in (-1.02, 1.02):
                    w.box(s+d, 12.45, .24, .36, .67, SHADE, .18)
                m.tri(w.pt(s-.82, 13.38, .57), w.pt(s+.82, 13.38, .57),
                      w.pt(s, 13.78, .57), SHADE)
        elif m.detail:
            w.panel(s, 13.28, 1.3, .5, SHADE, .06)
        if m.detail:
            w.box(s, 14.18, 2.25, .2, .24, TRIM, .1)
    w.box(mid, 18.14, L, .36, .95, STONE, .18)
    w.box(mid, 19.09, L, .8, .28, TRIM, .4)
    w.box(mid, 19.37, L, 1.15, .24, TRIM, .575)
    if m.detail:
        for i in range(43):
            w.box(.35+i*(L-.7)/42, 18.86, .2, .22, .22, TRIM, .47)
        for s in PIERS[1:5]:
            m.box(*w.xy(s, .8), 19.78, .46, .28, .3, FRAME, w.angle)
    # Quiet fifth floor, then five floors of broad three-part windows.
    for i, s in enumerate(BAYS):
        opening(m, w, s, 20.5, 1.28, 2.15, pane(0, 4, i))
    w.box(mid, 23.05, 11.0, .24, .18, TRIM, .12)
    for s in PIERS[1:5]:
        w.panel(s, 20.0, .5 if s in PIERS[2:4] else .16, 25.0, TRIM, .055)
        if m.detail and s in PIERS[2:4]:
            w.panel(s, 20.65, .32, 1.9, SHADE, .09)
    for j, z in enumerate((*TYPICAL, 42.4)):
        top = j == 5
        for i, s in enumerate(BAYS):
            paint, h = pane(0, j+5, i), 2.45 if top else 2.72
            if i in (0, 4):
                opening(m, w, s, z+.45, 1.28, h-.25, paint)
                continue
            w.panel(s, z+.22, 2.65, h, DARK, .085)
            if paint != DARK:
                w.panel(s, z+.55, 1.4, h-.33, paint, .12)
            if m.detail:
                w.panel(s, z+.22, 2.65, .36, GREEN, .13)
                for d in (-1.29, -.76, .76, 1.29):
                    w.panel(s+d, z+.22, .1, h, "cfd0c0", .15)
                w.panel(s, z+1.75, 2.65, .08, "cfd0c0", .16)
                w.box(s, z+h+.28, 2.85, .18, .18, TRIM, .09)
    # Full-width upper balcony and its paired brackets.
    w.box(mid, 42.03, L, 1.25, .25, TRIM, .625)
    rail(m, w, .08, L-.08, 42.28, 1.17)
    if m.detail:
        for s in PIERS:
            for d in (-.24, .24):
                t = min(max(s+d, .15), L-.15)
                w.box(t, 41.45, .16, .95, .58, GREEN, .48)
                w.box(t, 40.95, .14, .3, .52, GREEN, .15)
    # Ornamental frieze is reduced to small raised lozenges.
    w.box(mid, 45.35, L, .16, .12, TRIM, .08)
    w.box(mid, 46.32, L, .62, .3, TRIM, .2)
    w.box(mid, 46.62, L, .34, .5, COPING, -.12)
    if m.detail:
        for i in range(17):
            w.panel(.7+i*(L-1.4)/16, 45.65, .46, .4, SHADE, .05)
        for i in range(14):
            w.box(.2+i*(L-.4)/13, 47.1, .3, .22, .24, COPING, -.05)


def envelope(m):
    # Brick sides and rear. The stone return stays above the shared east wall.
    ring = [(W, S), (E, S), (E, C0), (CX, C0), (CX, C1), (E, C1), (E, N), (W, N)]
    for i, w in enumerate(m.walls(ring)):
        if i == 6:
            continue
        paint = REAR if i in (0, 2, 3, 4) else RED
        # Both street corners finish in stone, so stop the brick short of them.
        a, b = (3, w.length) if i == 7 else (0, w.length-(.6 if i == 5 else 0))
        w.panel((a+b)/2, 0, b-a, 46.4, paint, 0)
    m.cap(ring, 46.4, ROOF)
    m.quad((E, C0, 0), (E, C1, 0), (E, C1, 17.2), (E, C0, 17.2), RED)
    m.cap([(CX, C0), (E, C0), (E, C1), (CX, C1)], 17.2, ROOF)
    side = m.wall((E, C1), (E, N))
    side.panel(side.length-.3, 0, .6, 46.4, STONE, 0)
    # The stone front also turns the narrow exposed corner beside 295 Madison.
    corner = m.wall((W, N), (W, N-3))
    corner.panel(1.5, 0, 3, 9.2, RUSTIC, 0)
    corner.panel(1.5, 9.2, 3, 37.2, STONE, 0)
    if m.detail:
        for i in range(25):
            side.panel(side.length-.75, 15.8+i*1.22, .3, .6, STONE, .03)
    # Rear storeys carry on level with the terrace deck.
    back = [(W, S), (E, S), (E, C0), (CX, C0), (CX, C1), (E, C1), (E, 12.1), (W, 12.1)]
    for i, w in enumerate(m.walls(back)):
        w.panel(w.length/2, 46.4, w.length, 3.3, STUCCO if i == 6 else REAR, 0)
    m.cap(back, 49.7, ROOF)
    front_tier = [(W, 10), (CX, 10), (CX, C1), (E, C1), (E, 12.1), (W, 12.1)]
    m.prism(front_tier, 49.7, 50.3, STUCCO, cap=ROOF)
    upper = [(W, -6), (E, -6), (E, C0), (CX, C0), (CX, 10), (W, 10)]
    m.prism(upper, 49.7, 61, STUCCO, cap=ROOF)
    west = [(W, -6), (-4.8, -6), (-4.8, 1.9), (-2.1, 1.9), (-2.1, 10), (W, 10)]
    m.prism(west, 61, 64.4, STUCCO, cap=ROOF)
    if m.detail:
        for path, z in ((upper, 61), (west, 64.4)):
            for w in m.walls(path):
                w.box(w.length/2, z, w.length, .24, .38, COPING, -.12)
        for a, b in (((W, S), (E, S)), ((E, S), (E, -6)), ((E, C1), (E, 12.1))):
            w = m.wall(a, b)
            w.box(w.length/2, 49.7 if b[1] < 0 else 50.3, w.length, .24, .55, COPING, -.12)
        w = m.wall((E, 12.1), (E, N-.4))
        w.box(w.length/2, 46.4, w.length, .26, .6, COPING, -.13)

    # Estimated secondary windows. Party walls stay blank, as photographed.
    south = m.wall((W, S), (E, S))
    for j, z in enumerate([*FLOORS[4:], 46.6]):
        for i in range(5):
            opening(m, south, 2+i*3.53, z+.5, 1.25, 1.8, pane(1, j, i), SHADE)
    court = m.wall((CX, C1), (CX, C0))
    for j, z in enumerate([*FLOORS[4:], 46.6, 50.5, 54.0, 57.5]):
        for i in range(2):
            opening(m, court, 1.55+i*2.6, z+.5, 1.15, 1.75, pane(2, j, i), SHADE)
    for k, (a, b, n) in enumerate((((CX, 10), (W, 10), 4), ((W, -6), (E, -6), 5),
                                   ((E, -6), (E, C0), 2))):
        w = m.wall(a, b)
        for j, z in enumerate((50.7, 54.1, 57.5)):
            for i in range(n):
                opening(m, w, w.length*(i+.5)/n, z+.45, 1.35, 1.85,
                        pane(3+k, j, i), SHADE)


def roof(m):
    # Round tank on the west tier, vents and a bank of cooling units.
    x, y = -5.0, 5.2
    m.column(x, y, 64.75, 2.15, 2.2, "a27f65", 20 if m.detail else 10, cap=False)
    m.column(x, y, 66.95, 2.25, .42, "8e735f", 20 if m.detail else 10, .15)
    m.box(1.2, -3.2, 61.35, 7.2, 3.7, 1.75, metal("6e7a80"), top=metal("89939a"))
    m.box(2.8, 1.3, 61, 2.0, 1.8, 2.1, "d6d2c6")
    if m.detail:
        for z in (65.2, 65.9, 66.6):
            m.column(x, y, z, 2.19, .07, FRAME, 20, cap=False)
        for a in (-1.5, 1.5):
            m.box(x, y+a, 64.4, 3.2, .3, .35, FRAME)
        for i in range(4):
            m.box(-1.45+i*1.77, -3.2, 63.1, .16, 3.3, .22, COPING)
            m.column(-.95+i*1.55, -3.2, 63.1, .55, .28, FRAME, 10)
        m.box(2.8, 1.3, 63.1, 2.2, 2.0, .12, COPING)
        for a, b in ((7.3, -2.2), (7.3, -4.4), (1.2, 7.3), (3.4, 6.2)):
            m.box(a, b, 61, .8, 1.0, .85, "bfc0b9")
        for a in (.2, 1.0, 1.8):
            m.beam((a, 3.4, 61.45), (a, 8.7, 61.45), .12, metal("a6aaa6"), 5)
        m.box(4.8, 14.0, 46.4, 1.9, 1.2, .9, "aaa99f")
        m.box(-4.0, -11.2, 49.7, 3.2, 2.5, 2.4, REAR, top=ROOF)
        m.box(4.0, -12.2, 49.7, 1.7, 1.3, 1.0, "a5a69f")


def build(m):
    envelope(m)
    front(m)
    roof(m)
    if m.detail:
        for x in (-2.0, 2.0):
            m.light(x, N+1.0, 2.7, 4.5, "ffc27b")
