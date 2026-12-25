"""The Moore Theatre and its hotel, Second Avenue at Virginia Street, Seattle.

X runs southeast along Second Avenue, -Y faces the avenue. Zero is the mean
sidewalk level on that front. The real sidewalks fall about 2.6 m to the southeast.
"""
from math import cos, pi, sin
from art import brick, ceramic, glass, metal, rectangle, warm, washed


PLACE = dict(name="Moore Theatre", at=[-122.34105808, 47.61168558], angle=-41.2,
             group="attraction", view=[0, -3, 9, 18.75, 57, 62], detail=60,
             replace=[[-32.65, -16.37, 32.65, 16.37]],
             lot=dict(ground=[-33.6, -17.35, 32.8, 16.5], surface="plaza"))

W, E, S, N = -32.65, 32.65, -16.375, 16.375
ROOF, LEDGE, TOP = 23.8, 24.25, 25.1
ROWS = (6.9, 10.1, 13.35, 16.7, 20.0)      # sill courses seen by the survey

WHITE = brick("ece8dc")
PALE = ceramic("f1ede2")
TERRA = ceramic("b9a286")
SHADE = ceramic("8f7a62")
RED = brick("925c49")
PAINT = "84544a"
STONE = "b8ada0"
FLAT = "d0cec6"
FLAT2 = "bdb9ae"
COPING = "a7a196"
DARK = metal("2b2c2e")
IRON = metal("34383a")
PARAPET = "c3bcae"
DECK = "938c80"
RUST = metal("8c5a47")
GLASS = glass("3b4a55")
SHOP = glass("45565d")
BLIND = "c9c3b3"
LIT = warm("77715f")
SIGN = washed("e7e3d6")


def occupied(face, row, bay):
    return (face*7+row*13+bay*5+row*bay*3) % 19 < 3


def window(m, wall, s, z, w=1.06, h=2.0, key=(0, 0, 0), out=0, sill=True):
    """Double-hung sash. The same rooms are lit in both levels of detail."""
    on = occupied(*key)
    wall.panel(s, z+.14, w, h, LIT if on else GLASS, out+.05)
    if not m.detail:
        return
    if not on and (key[1]*5+key[2]*3) % 4 == 0:
        wall.panel(s, z+.14+h*.55, w-.14, h*.45, BLIND, out+.075)
    wall.panel(s, z+.14+h*.49, w, .09, DARK, out+.1)
    if sill:
        wall.box(s, z-.06, w+.34, .3, .18, SHADE, out+.1)


def ell(d, inside=.35):
    """A band around the two street fronts, returning at the party walls."""
    return [(W-d, S-d), (E, S-d), (E, S+inside), (W+inside, S+inside), (W+inside, N), (W-d, N)]


def arch(m, wall, s, z, r, band, tint, out, n):
    """Raised terra-cotta ring. Its inner and outer edges have real depth."""
    def at(i, q, o):
        a = pi*i/n
        return wall.pt(s+q*cos(a), z+q*sin(a), o)
    for i in range(n):
        m.quad(at(i, r, out), at(i, r+band, out), at(i+1, r+band, out), at(i+1, r, out), tint)
        m.quad(at(i, r+band, out), at(i, r+band, 0), at(i+1, r+band, 0), at(i+1, r+band, out), tint)


def fan(m, wall, s, z, r, tint, out, n):
    for i in range(n):
        a, b = pi*i/n, pi*(i+1)/n
        m.tri(wall.pt(s, z, out), wall.pt(s+r*cos(a), z+r*sin(a), out),
              wall.pt(s+r*cos(b), z+r*sin(b), out), tint)


def mass(m):
    """Seven-storey street ranges around the lower auditorium and light courts."""
    base = 0
    # The numbers are the wall foot: hidden parts below a lower roof are left out.
    ring = [((W, S), base, WHITE), ((E, S), base, RED), ((E, N), base, RED),
            ((20.75, N), 5, WHITE), ((20.75, -8.05), 5, WHITE), ((8.75, -8.05), 5, WHITE),
            ((8.75, -6.55), 5, WHITE), ((16.45, -6.55), 5, WHITE), ((16.45, N), base, RED),
            ((3.05, N), 17.8, RED), ((3.05, -6.05), 17.8, RED), ((-13.05, -6.05), 17.8, RED),
            ((-13.05, N), base, RED), ((W, N), base, WHITE)]
    for i, (a, z, tint) in enumerate(ring):
        b = ring[(i+1) % len(ring)][0]
        m.quad((*a, z), (*b, z), (*b, ROOF), (*a, ROOF), tint)
    m.cap([p for p, _, _ in ring], ROOF, FLAT)

    # Auditorium and stage: two lower roofs that step down away from Virginia Street.
    for x0, x1, z in ((-13.05, -6.15, 20.3), (-6.15, 3.05, 17.8)):
        m.quad((x0, -6.05, z), (x1, -6.05, z), (x1, N, z), (x0, N, z), FLAT2)
        m.quad((x1, N, base), (x0, N, base), (x0, N, z), (x1, N, z), RED)
    m.quad((-6.15, -6.05, 17.8), (-6.15, N, 17.8), (-6.15, N, 20.3), (-6.15, -6.05, 20.3), RED)
    # Raised floor of the hotel light court, open to the alley.
    m.quad((8.75, -8.05, 5), (20.75, -8.05, 5), (20.75, N, 5), (8.75, N, 5), FLAT2)
    m.quad((20.75, N, base), (16.45, N, base), (16.45, N, 5), (20.75, N, 5), RED)


def crown(m):
    m.prism(ell(.18), 22.3, 22.52, TERRA, bottom=True)
    m.prism(ell(.1), 22.52, 23.55, TERRA, cap=False)
    m.prism(ell(.42), 23.55, 23.85, SHADE, bottom=True)
    m.prism(ell(.72), 23.85, LEDGE, TERRA, bottom=True)
    m.prism(ell(.02, .4), LEDGE, TOP, PALE, COPING)
    if m.detail:
        for wall, length in ((m.wall((W, S), (E, S)), E-W), (m.wall((W, N), (W, S)), N-S)):
            n = round(length/.92)
            for i in range(n):
                s = (i+.5)*length/n
                # The original circle frieze becomes a plain row of small bosses.
                p = [wall.pt(s+.3*cos(pi*k/3), 23.05+.3*sin(pi*k/3), .14) for k in range(6)]
                for k in range(1, 5):
                    m.tri(p[0], p[k], p[k+1], PALE)
                wall.panel(s, 23.3, .2, .25, SHADE, .16)


def roof(m):
    # Low walls along the parts hidden from the street.
    for x, y, w, d, z, h in ((-22.85, N-.15, 19.6, .3, ROOF, .72), (9.75, N-.15, 13.4, .3, ROOF, .72),
                             (26.7, N-.15, 11.9, .3, ROOF, .72), (E-.15, 3.7, .3, 24.75, ROOF, .72),
                             (-14.6, -6.2, 35.3, .3, ROOF, .5), (-1.55, N-.15, 9.2, .3, 17.8, .45), (-9.6, N-.15, 6.9, .3, 20.3, .35),
                             (20.9, 4, .3, 24, ROOF, .72), (16.3, 5, .3, 22.4, ROOF, .72)):
        m.box(x, y, z, w, d, h, PARAPET, top=COPING, bottom=False)
    # Lift tower on the avenue range is the highest measured point, 27.9 m.
    m.box(4.25, -10.05, ROOF, 5.4, 4.4, 4.1, STONE, top=FLAT2, bottom=False)
    m.box(22.95, 10.75, ROOF, 3.8, 2.8, 3.1, STONE, top=FLAT2, bottom=False)
    for x, y, r, z in ((-22.95, -.3, 1.2, 1.15), (28.6, 5.5, 1.2, 1.0)):
        m.prism(rectangle(x, y, 2*r, 2*r), ROOF, ROOF+z, glass("8c9a9c"), roof=rectangle(x, y, .2, .2), cap=False)
    m.column(-17.3, 5.1, ROOF, 1.05, 1.4, RUST, 12 if m.detail else 6)
    m.box(-20.9, 10.1, ROOF, 3.1, 3.1, .22, DARK, bottom=False)
    m.box(9.3, 5.2, ROOF, 4.6, 8.4, .3, FLAT2, bottom=False)
    for i in range(3):
        for j in range(2):
            m.box(8.15+j*2.3, 2.55+i*2.65, ROOF+.3, 2.0, 2.35, .18, RUST, bottom=False)
    if m.detail:
        m.box(6.7, -10.4, ROOF+4.1, .3, .3, .7, DARK)
        for x, y in ((-28, 3), (-26, -11.5), (-12.5, -11.6), (13, -12.2), (26, -9), (-9.5, 7)):
            z = 20.3 if y == 7 else ROOF
            m.column(x, y, z, .17, .8, metal("8f938f"), 6)
        for y in (0, 5.4, 10.8):
            m.box(-1.6, y, 17.8, 8.6, .12, .1, COPING, bottom=False)


def avenue(m):
    wall = m.wall((W, S), (E, S))
    # Two slightly projecting end pavilions frame the long hotel range.
    PAV = .16
    for a, b in ((0, 15.4), (52.1, E-W)):
        m.box(W+(a+b)/2, S-PAV/2+.02, 6.62 if a else 6.4, b-a, PAV+.04, 15.7, WHITE, top=False, bottom=False)
    groups = [((1.95,), PAV), ((5.7, 7.8, 9.9), PAV), ((13.6,), PAV),
              ((17.8, 20.2, 22.8, 25.2), 0), ((28.8, 30.55), 0), ((33.5, 35.25), 0), ((38.2, 39.95), 0),
              ((43.6, 45.7, 47.8, 49.9), 0), ((54.0,), PAV), ((57.5, 59.15, 60.8), PAV), ((63.9,), PAV)]
    bay = 0
    for g, (group, out) in enumerate(groups):
        mid, wide = (group[0]+group[-1])/2, group[-1]-group[0]+1.6
        for row, z in enumerate(ROWS):
            joined = len(group) > 1 and row in (1, 2) or row in (0, 4) and g > 2
            for i, s in enumerate(group):
                if g == 1 and row == 0:
                    continue        # the entrance arch
                window(m, wall, s, z, 1.08 if g < 4 else .96, 1.95, (0, row, bay+i), out,
                       not joined and row != 4)
            if joined and row == 2:
                wall.box(mid, z-.06, wide, .34, .2, SHADE, out+.09)
        bay += len(group)
    # Continuous courses found at 6.9, 10.1 and 20.0 m.
    wall.box(40.25, 6.55, 50.1, .52, .33, TERRA, .1)
    wall.box(33.75, 9.88, 36.7, .4, .2, SHADE, .1)
    wall.box(58.7, 9.88, 13.2, .4, .2, SHADE, .26)
    wall.box(7.8, 9.88, 6.6, .4, .2, SHADE, .26)
    m.prism(ell(.4), 19.72, 20.0, TERRA, bottom=True)

    # Theatre entrance. The name band is kept as a blank frieze.
    wall.box(7.8, 12.35, 7.9, .5, .72, TERRA, PAV+.12)
    wall.box(7.8, 13.07, 8.5, .95, .26, SHADE, PAV+.2)
    n = 14 if m.detail else 8
    wall.panel(7.8, 5.6, 4.6, 1.75, GLASS, PAV+.06)
    fan(m, wall, 7.8, 7.35, 2.3, GLASS, PAV+.06, n)
    arch(m, wall, 7.8, 7.35, 1.82, .5, SHADE, PAV+.2, n)
    arch(m, wall, 7.8, 7.35, 2.32, .52, PALE, PAV+.34, n)
    for s in (5.22, 10.38):
        wall.box(s, 5.3, .62, .5, 2.1, PALE, PAV+.1)
    if m.detail:
        for s in (6.65, 7.8, 8.95):
            wall.panel(s, 5.6, .13, 3.45 if s == 7.8 else 3.0, PALE, PAV+.1)
        for s in (6.1, 7.22, 8.38, 9.5):
            wall.panel(s, 6.0, .72, 1.9, BLIND, PAV+.08)
        for i in range(13):
            a = pi*(i+.5)/13
            x, y = wall.xy(7.8+2.6*cos(a), PAV+.36)
            m.box(x, y, 7.22+2.6*sin(a), .26, .14, .26, TERRA)
        for i in range(16):
            wall.box(4.05+i*.5, 12.9, .2, .72, .17, PALE, PAV+.14)

    # Painted corner base and the ticket hall below the marquee.
    wall.panel(1.85, 0, 3.7, 6.4, PAINT, .1)
    wall.box(7.7, 6.32, 15.4, .36, .2, TERRA, .1)
    wall.panel(7.8, .05, 7.7, 3.4, DARK, .12)
    wall.panel(13.6, 0, 3.6, 6.35, STONE, .1)
    wall.panel(2.2, .8, 2.3, 2.1, SHOP, .16)
    wall.panel(13.6, 1.1, 2.0, 1.5, LIT, .16)
    for i, s in enumerate((5.2, 6.95, 8.7, 10.45)):
        wall.panel(s, .1, 1.5, 2.55, warm("6f6757") if i in (1, 2) else SHOP, .17)
        if m.detail:
            wall.panel(s, .1, .08, 2.55, IRON, .21)
            wall.panel(s, 1.15, 1.5, .08, IRON, .22)

    # Mezzanine and shops under the hotel.
    for i, s in enumerate((17.0, 19.1, 21.5, 23.6, 26.0, 28.6, 30.7, 38.1, 40.2, 42.6, 44.7,
                           47.1, 49.2, 53.4, 55.3, 57.6, 59.3, 61.0, 62.7, 64.2)):
        window(m, wall, s, 3.75, 1.12, 1.75, (3, 1, i), 0, False)
    wall.box(40.25, 3.3, 50.1, .42, .32, STONE, .1)
    for i, s in enumerate((18.3, 23.0, 27.7, 31.4, 38.4, 43.0, 47.8, 52.6, 57.3, 62.0)):
        wide = 2.5 if i == 3 else 3.7
        wall.panel(s, .0, wide+.7, 3.3, DARK, .08)
        wall.panel(s, .55, wide, 2.45, warm("6f6757") if i in (1, 5, 8) else SHOP, .13)
        if m.detail:
            for t in (-wide/6, wide/6):
                wall.panel(s+t, .55, .09, 2.45, IRON, .17)
            wall.panel(s, 2.3, wide, .08, IRON, .18)
    # Gabled hotel portal between the paired bays.
    wall.panel(34.4, 0, 2.7, 3.2, STONE, .2)
    wall.panel(34.4, .1, 1.7, 2.6, warm("7c664c"), .24)
    for s in (33.0, 35.8):
        wall.box(s, 3.3, .62, .6, 2.5, PALE, .14)
    wall.panel(34.4, 3.6, 2.2, 2.15, PALE, .2)
    wall.panel(34.4, 3.75, 1.2, 1.7, GLASS, .27)
    fan(m, wall, 34.4, 5.45, .6, GLASS, .27, 8 if m.detail else 4)
    arch(m, wall, 34.4, 5.45, .62, 1.05, PALE, .42, 10 if m.detail else 6)
    a, b, c = wall.pt(32.75, 6.55, .47), wall.pt(36.05, 6.55, .47), wall.pt(34.4, 7.75, .47)
    m.tri(a, b, c, PALE)
    wall.box(34.4, 7.55, .3, .4, .55, TERRA, .28)
    if m.detail:
        for i in range(9):
            t = pi*(i+.5)/9
            x, y = wall.xy(34.4+1.15*cos(t), .46)
            m.box(x, y, 5.36+1.15*sin(t), .24, .14, .24, TERRA)
        # Downpipes mark the joints between the bays.
        for s in (15.62, 26.9, 51.85):
            wall.box(s, 6.9, .14, .16, 15.3, SHADE, .1)
    # A blank projecting blade at the second hotel pavilion.
    x, y = wall.xy(53.0, .85)
    m.box(x, y, 4.4, .22, 1.4, 1.6, DARK)
    for s in (20, 34.4, 47.8, 58):
        m.light(*wall.xy(s, 1.4), 2.5, 5.2, "ffc98e")


def marquee(m):
    # Deep wedge measured from X -28.8 to -20.8 and 4.2 m over the sidewalk.
    x0, x1, y0, y1 = -28.85, -20.8, S-4.25, S-.05
    low = [(x0+.25, y0+.45), (x1-.55, y0+.45), (x1-.55, y1), (x0+.25, y1)]
    high = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.sides(low, 3.25, high, 5.65, DARK)
    m.quad((x0+.1, y0+.2, 5), (x1-.2, y0+.2, 5), (x1-.2, y1, 5), (x0+.1, y1, 5), DECK)
    m.sides([(x0+.18, y1), (x1-.18, y1), (x1-.18, y0+.18), (x0+.18, y0+.18)], 5.0,
            [(x0, y1), (x1, y1), (x1, y0), (x0, y0)], 5.65, DARK)
    m.quad(*[(*p, 3.25) for p in low[::-1]], DARK)
    # Blank letterboard faces both street approaches.
    for side in (0, 1):
        wall = m.wall((x0, y1), (x0, y0)) if side == 0 else m.wall((x1, y0), (x1, y1))
        mid = wall.length/2
        lean = -.12 if side == 0 else -.26
        wall.box(mid, 3.5, 3.45, .34, 1.65, DARK, lean+.13)
        wall.panel(mid, 3.62, 3.2, 1.35, SIGN, lean+.34)
        if m.detail:
            for i in range(1, 4):
                wall.panel(mid, 3.62+i*.3375, 3.2, .035, STONE, lean+.37)
    if m.detail:
        for i in range(7):
            for j in range(3):
                x, y = x0+1.1+i*.98, y0+1.1+j*1.1
                m.quad((x-.1, y+.1, 3.22), (x+.1, y+.1, 3.22), (x+.1, y-.1, 3.22), (x-.1, y-.1, 3.22), LIT)
        m.edge([(x0+.25, y0+.45), (x1-.55, y0+.45), (x1-.55, y1), (x0+.25, y1)], 3.27, .06, SHADE, 4)
    m.light((x0+x1)/2, y0+1.8, 2.7, 7.5, "ffc98a")


def oriel(m, wall, s):
    def ring(k):
        return [wall.xy(s-1.3*k, 0), wall.xy(s-.75*k, .85*k), wall.xy(s+.75*k, .85*k), wall.xy(s+1.3*k, 0)]
    # Wall coordinates run left to right as seen from outside.
    m.prism(ring(1), 6.0, 9.3, TERRA, bottom=True)
    m.prism(ring(1.13), 9.3, 9.55, SHADE, bottom=True)
    for a, b in zip(ring(1), ring(1)[1:]):
        side = m.wall(a, b)
        side.panel(side.length/2, 7.15, side.length-.24, 1.9, GLASS, .04)
        if m.detail:
            side.panel(side.length/2, 8.05, side.length-.24, .09, TERRA, .07)
            side.box(side.length/2, 6.95, side.length+.05, .18, .13, SHADE, .06)


def virginia(m):
    wall = m.wall((W, N), (W, S))
    L = wall.length
    # Bay centres count from the Second Avenue corner.
    at = (2.2, 5.4, 7.3, 9.2, 12.5, 16.1, 18.9, 20.6, 22.3, 24.0, 26.6, 30.1)
    proud = ((0, 4.1), (10.8, 17.5), (28.2, L))
    for a, b in proud:
        x, y = wall.xy(L-(a+b)/2, .05)
        m.box(x, y, 6.62 if a else 6.4, .18, b-a, 15.7, WHITE, top=False, bottom=False)
    for row, z in enumerate(ROWS):
        for i, t in enumerate(at):
            out = .14 if any(a < t < b for a, b in proud) else 0
            if row == 0 and i in (4, 6, 7, 8, 9, 11):
                continue
            wide = i in (6, 7, 8, 9)
            window(m, wall, L-t, z, .98, 1.95, (1, row, i), out, row not in (1, 4) or not wide)
    wall.box(L-21.45, 9.88, 6.5, .36, .2, SHADE, .09)
    wall.box(L-21.45, 13.15, 6.5, .36, .2, SHADE, .09)
    for t in (12.5, 30.1):
        oriel(m, wall, L-t)
    for t in (19.7, 21.45, 23.2):
        wall.panel(L-t, 7.75, .55, 1.15, GLASS, .05)
        if m.detail:
            wall.box(L-t, 7.6, .85, .26, .15, SHADE, .08)
    wall.panel(L-2.1, 0, 4.2, 6.4, PAINT, .1)
    wall.box(L-2.1, 6.32, 4.2, .36, .2, TERRA, .1)
    wall.box(L-18.45, 5.05, 28.5, .16, .14, TERRA, .06)
    # Arched gallery entrance under the three small windows.
    s, n = L-21.45, 12 if m.detail else 7
    wall.panel(s, 0, 3.4, 3.7, DARK, .1)
    fan(m, wall, s, 3.7, 1.7, GLASS, .1, n)
    arch(m, wall, s, 3.7, 1.7, .55, TERRA, .32, n)
    wall.box(s, 5.6, .46, .5, .95, PALE, .15)
    for t in (-1.98, 1.98):
        wall.box(s+t, 0, .56, .42, 3.7, TERRA, .1)
    wall.panel(s, .1, 2.3, 2.5, warm("6d5a45"), .15)
    m.light(*wall.xy(s, 1.1), 2.4, 4.2, "ffc98e")
    for t in (7.0, 13.4, 27.0):
        wall.panel(L-t, .1, 1.3, 2.35, DARK, .1)
        if m.detail:
            wall.box(L-t, 2.5, 1.7, .3, .22, TERRA, .1)
    # Iron escape in front of the three bays nearest the corner pavilion.
    levels = (3.55, 6.85, 10.05, 13.3, 16.7, 20.0)
    for k, z in enumerate(levels):
        wall.box(L-7.4, z, 5.4, 1.15, .09, IRON, .72)
        if k:
            lo, hi = L-(5.7 if k % 2 else 9.0), L-(9.0 if k % 2 else 5.7)
            for out in ((.75, 1.2) if m.detail else (1.0,)):
                m.wire(wall.pt(lo, levels[k-1]+.1, out), wall.pt(hi, z, out), .055, IRON)
        if m.detail:
            for h in (.5, .98):
                m.wire(wall.pt(L-10.1, z+h, 1.28), wall.pt(L-4.7, z+h, 1.28), .025, IRON)
                for e in (4.7, 10.1):
                    m.wire(wall.pt(L-e, z+h, .1), wall.pt(L-e, z+h, 1.28), .025, IRON)
            for j in range(7):
                q = L-4.7-.9*j
                m.wire(wall.pt(q, z, 1.28), wall.pt(q, z+.98, 1.28), .022, IRON)
            for e in (5.0, 9.8):
                m.wire(wall.pt(L-e, z-1.1, .05), wall.pt(L-e, z, 1.2), .035, IRON)


def alley(m):
    wall = m.wall((E, N), (W, N))
    def s(x):
        return E-x
    # White brick turns the Virginia corner. Painted signs remain as blank panels.
    wall.panel(s(-32.3), 0, .7, 22.2, WHITE, .05)
    for x, z, w, h in ((-28.7, 10.7, 6.1, 6.6), (-17.0, 15.6, 6.6, 6.9), (-9.6, 14.6, 6.0, 5.2)):
        wall.panel(s(x), z, w, h, "3e3d3d", .06)
    spots = [(-21.5, 21.1), (-23.05, 21.1), (-24.65, 21.1), (-27.1, 20.6), (-28.7, 20.6), (-30.3, 20.6),
             (-27.2, 18.0), (-28.75, 18.0), (-30.4, 18.0)]
    for i, (x, z) in enumerate(spots):
        window(m, wall, s(x), z, .95 if i < 4 else .62, 1.6, (2, 1, i), 0)
    for row, z in enumerate(ROWS):
        for i, x in enumerate((5.6, 9.7, 13.9, 23.6, 27.2, 30.6)):
            window(m, wall, s(x), z, 1.0, 1.7, (2, row, i+3), 0)
    for x, z in ((-21.5, 16.85), (-23.4, 13.15), (-18.3, 8.65)):
        wall.arch(s(x), z, 1.35, 2.35, DARK, .07, 6)
    for x, w in ((-28, 1.4), (-2, 3.6), (9.5, 2.4), (27, 2.2)):
        wall.panel(s(x), 0, w, 2.7, DARK, .07)
    # Exit stairs, with landings at the surveyed levels.
    for x, z, w in ((-21.7, 16.75, 2.4), (-19.1, 15.0, 1.5), (-22.3, 13.05, 3.2), (-28.6, 8.4, 1.6),
                    (-18.3, 8.55, 2.4), (-23.7, 4.4, 1.6), (-12.6, 4.4, 1.6)):
        wall.box(s(x), z, w, 1.2, .1, IRON, .62)
        if m.detail:
            for h in (.5, 1.0):
                m.wire(wall.pt(s(x)-w/2, z+h, 1.2), wall.pt(s(x)+w/2, z+h, 1.2), .025, IRON)
    for a, za, b, zb in ((-20.6, 16.8, -19.5, 15.0), (-19.4, 15.0, -21.0, 13.1), (-23.8, 13.1, -28.0, 8.5),
                         (-28.0, 8.4, -24.4, 4.5), (-17.2, 8.6, -13.2, 4.5)):
        for out in ((.35, 1.05) if m.detail else (.7,)):
            m.wire(wall.pt(s(a), za, out), wall.pt(s(b), zb, out), .06, IRON)


def courts(m):
    """Hotel rooms facing the light court."""
    for face, wall in enumerate((m.wall((16.45, -6.55), (16.45, N)), m.wall((20.75, N), (20.75, -8.05)))):
        for row, z in enumerate(ROWS):
            for i in range(5):
                window(m, wall, 3+i*4.1, z, .95, 1.7, (4+face, row, i), 0, False)


def build(m):
    mass(m)
    crown(m)
    roof(m)
    avenue(m)
    marquee(m)
    virginia(m)
    alley(m)
    courts(m)
