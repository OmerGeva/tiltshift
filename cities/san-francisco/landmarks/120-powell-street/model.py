"""120 Powell Street, the narrow north annex of the Hotel Union Square.

Metres. -X faces Powell Street, +Y the 150 Powell Street party wall. Heights
are 2023 survey elevations less the map's ground at the lot centre. Plan, roof
levels, escape landings and rooftop masses are measured. Joinery, mouldings
and the shopfront are original estimates. See source.json.
"""
from math import cos, pi, sin

from art import brick, glass, metal, warm, window

PLACE = dict(name="120 Powell Street", at=[-122.4076131, 37.7859816], angle=9.2,
             group="building", order=99, view=[-15, 0, 13, 20.3, 50, 108], detail=60,
             # The survey outline, drawn in slightly so no neighbour qualifies.
             replace=[[[-19.3, -3.3], [-0.3, -3.3], [1.9, -2.5], [9.8, -2.5],
                       [10.2, -3.3], [20.9, -3.3], [20.9, 3.0], [-19.3, 3.0]]])

GROUND = 14.25


def e(elevation):
    return elevation-GROUND


W, E, S, N = -19.6, 21.2, -3.7, 3.33
NOTCH = (2.0, 9.9, -2.65)                 # light well, open to the south
BASE, ROOF, CURB, FRONT = -3.0, e(38.1), e(38.88), e(38.72)
SILLS = [e(z) for z in (21.1, 24.1, 27.5, 30.95, 34.3)]      # floors 2 to 6
HEADS = [e(z) for z in (23.35, 26.6, 30.05)]                 # floors 2 to 4
DECKS = [e(z) for z in (20.98, 23.55, 27.05, 30.3, 34.05)]   # escape landings
SPRING, RISE, SIXTH = e(32.55), .8, e(36.25)
BAYS = ((.85, 3.2), (3.83, 6.18))         # north then south, from the north end
DEEP = .36

WHITE, INNER, TRIM = "e9e9e6", "d3d7d8", "f1f1ee"
BAND, IRON = "d5d8d8", "e3e6e6"
BLACK, RUST, SHOP = metal("2d2d30"), brick("80594d"), glass("3e4d54")
SIDE, ROOFING, COPING = "d2cfc6", "b4b7b6", "e2e2dd"
PANE, ROOM = glass("5a6f7b"), window("65737a")
PLANT, STEEL, DECK, TAN = "c3c7c6", "9da4a5", "6f7578", "b5a184"

# Occupied rooms, the same at both detail levels: (floor from second, bay, sash)
LIT = {(0, 1, 0), (0, 1, 1), (2, 0, 1), (3, 1, 0), (4, 0, 0)}
LIT_WELL = {(1, 1), (3, 0)}


def shell(m):
    """Party walls, the light well and one roof plane."""
    a, b, y = NOTCH
    ring = [(W, S), (a, S), (a, y), (b, y), (b, S), (E, S), (E, N), (W, N)]
    for p, q in zip(ring, ring[1:]):
        m.quad((*p, BASE), (*q, BASE), (*q, ROOF), (*p, ROOF), SIDE)
    m.cap(ring, ROOF, ROOFING)
    # A low roof closes the bottom of the well at the survey's 20.4 m.
    m.box((a+b)/2, (S+y)/2, BASE, b-a, y-S, e(20.4)-BASE, "a4a7a5", bottom=False)
    t, h = .28, CURB-ROOF
    for x0, x1, v in ((W+.4, a, S+t/2), (a, b, y+t/2), (b, E, S+t/2), (W+.4, E, N-t/2)):
        m.box((x0+x1)/2, v, ROOF, x1-x0, t, h, COPING, bottom=False)
    m.box(E-t/2, (S+N)/2, ROOF, t, N-S-2*t, h, COPING, bottom=False)
    for x in (a-t/2, b+t/2):
        m.box(x, (S+y)/2+t/2, ROOF, t, y-S-t, h, COPING, bottom=False)
    # Bathroom and corridor windows in the well.
    w = m.wall((a, y), (b, y))
    for n, z in enumerate(SILLS):
        for j in range(3):
            w.panel(1.35+j*2.6, z+.3, 1.0, 1.55, ROOM if (n, j) in LIT_WELL else PANE, .04)


def arch(s, half, i, n):
    """A flattened arch: points from the south springing to the north one."""
    t = pi*i/n
    return s+half*cos(t), SPRING+RISE*sin(t)


def sash(m, f, s0, s1, z0, z1, floor, bay, back):
    """A pair of sashes in one opening. Dark panes, with small lit rooms."""
    mid, gap = (s0+s1)/2, .09
    for k, (p, q) in enumerate(((s0+gap, mid-gap), (mid+gap, s1-gap))):
        lit = (floor, bay, k) in LIT
        f.panel((p+q)/2, z0+.08, q-p, z1-z0-.16, ROOM if lit else PANE, back+.05)
        if m.detail:
            f.box((p+q)/2, z0+(z1-z0)*.5, q-p, .06, .075, TRIM, back+.08)
    if m.detail:
        f.box(mid, z0, .16, .1, z1-z0, TRIM, back+.07)


def street_front(m):
    f = m.wall((W, N), (W, S))
    n, L = (12 if m.detail else 6), f.length
    foot, crown = SILLS[0]-.25, SPRING+RISE
    # Street wall around the two tall recesses.
    for a, b in ((0, BAYS[0][0]), (BAYS[0][1], BAYS[1][0]), (BAYS[1][1], L)):
        f.panel((a+b)/2, foot, b-a, SILLS[4]-foot, WHITE, 0)
    for bay, (a, b) in enumerate(BAYS):
        mid, half = (a+b)/2, (b-a)/2
        for i in range(n):
            (s0, z0), (s1, z1) = arch(mid, half, i, n), arch(mid, half, i+1, n)
            m.quad(f.pt(s1, z1), f.pt(s0, z0), f.pt(s0, SILLS[4]), f.pt(s1, SILLS[4]), WHITE)
            m.quad(f.pt(s1, z1, -DEEP), f.pt(s0, z0, -DEEP), f.pt(s0, z0), f.pt(s1, z1), INNER)
            # Arched glazing for the fifth floor.
            tint = ROOM if (3, bay, 0 if (s0+s1)/2 < mid else 1) in LIT else PANE
            if abs(s0-s1) > .01:
                m.quad(f.pt(s1, SPRING-.02, -DEEP+.05), f.pt(s0, SPRING-.02, -DEEP+.05),
                       f.pt(s0, max(z0-.1, SPRING-.02), -DEEP+.05),
                       f.pt(s1, max(z1-.1, SPRING-.02), -DEEP+.05), tint)
            if m.detail:
                def hood(s, z, d):
                    k = 1+d/half
                    return mid+(s-mid)*k, SPRING+(z-SPRING)*(1+d/RISE)
                p, q = hood(s0, z0, .17), hood(s1, z1, .17)
                m.quad(f.pt(s1, z1, .07), f.pt(s0, z0, .07), f.pt(*p, .07), f.pt(*q, .07), TRIM)
                m.quad(f.pt(*q, .07), f.pt(*p, .07), f.pt(*p), f.pt(*q), TRIM)
        # Recess back, jambs and floor.
        f.panel(mid, foot, b-a, crown-foot, INNER, -DEEP)
        m.quad(f.pt(a, foot), f.pt(a, foot, -DEEP), f.pt(a, SPRING, -DEEP), f.pt(a, SPRING), INNER)
        m.quad(f.pt(b, foot, -DEEP), f.pt(b, foot), f.pt(b, SPRING), f.pt(b, SPRING, -DEEP), INNER)
        m.quad(f.pt(a, foot), f.pt(b, foot), f.pt(b, foot, -DEEP), f.pt(a, foot, -DEEP), TRIM)
        for k, top in enumerate((*HEADS, SPRING)):
            sash(m, f, a+.12, b-.12, SILLS[k], top, k, bay, -DEEP)
            f.box(mid, SILLS[k]-.16, b-a, .2, .16, TRIM, -DEEP+.1)
            if m.detail and k:
                f.box(mid, HEADS[k-1], b-a, .12, .13, TRIM, -DEEP+.06)
                f.box(mid, HEADS[k-1]+.24, b-a-.4, .05, .3, TRIM, -DEEP+.03)
        if m.detail:
            f.box(mid, SPRING-.05, .16, .1, RISE-.03, TRIM, -DEEP+.07)
    # Sixth floor: a string course, paired sashes and the stripped upper wall.
    f.panel(L/2, SILLS[4], L, FRONT-SILLS[4], WHITE, 0)
    f.box(L/2, SILLS[4]-.32, L, .2, .24, TRIM, .1)
    for bay, (a, b) in enumerate(BAYS):
        f.box((a+b)/2, SILLS[4]-.06, b-a+.1, .16, .1, TRIM, .08)
        f.panel((a+b)/2, SILLS[4]+.04, b-a, SIXTH-SILLS[4], INNER, .015)
        sash(m, f, a+.08, b-.08, SILLS[4]+.06, SIXTH, 4, bay, .02)
    f.box(L/2, e(36.62), L, .34, .2, TRIM, .17)
    if m.detail:
        for i, z in enumerate((36.95, 37.3, 37.65, 38.0)):
            f.box(L/2, e(z), L, .1 if i % 2 else .16, .13, BAND, .05 if i % 2 else .08)
    else:
        f.box(L/2, e(37.3), L, .12, .5, BAND, .06)
    m.box(W+.2, (N+S)/2, ROOF, .4, L, FRONT-ROOF, BAND, top=COPING, bottom=False)


def shopfront(m):
    """Black bracketed cornice, exposed brick, blank fascia and dark glazing."""
    f = m.wall((W, N), (W, S))
    L = f.length
    f.panel(L/2, BASE, L, SILLS[0]-.25-BASE, BLACK, 0)
    f.panel(L/2, e(19.15), L-.3, .95, RUST, .03)
    f.box(L/2, e(20.42), L, .6, .2, BLACK, .3)
    f.box(L/2, e(20.12), L, .36, .3, BLACK, .18)
    for i in range(12 if m.detail else 6):
        k = 12 if m.detail else 6
        f.box((i+.5)*L/k, e(20.0), .2, .5, .42, BLACK, .25)
    # Blank sign panel, with no lettering.
    f.box(L/2, e(18.05), L-.24, .16, 1.0, "3a3b3f", .08)
    for s, w in ((1.85, 2.75), (5.35, 2.5)):
        f.panel(s, e(15.25), w, 2.6, SHOP, .05)
    f.panel(3.67, e(14.7), .7, 3.15, warm("8b8379"), .05)
    if m.detail:
        for s in (.24, 1.16, 2.1, 3.25, 4.1, 5.35, L-.24):
            f.box(s, e(14.6), .12, .12, 3.4, "55585b", .07)
        f.box(L/2, e(17.25), L-.3, .1, .1, "55585b", .06)


def fire_escape(m):
    """Five landings at surveyed levels, steep flights and a roof ladder."""
    f = m.wall((W, N), (W, S))
    a, b, out, rail = 1.93, 5.15, 1.1, .82
    for z in DECKS:
        f.box((a+b)/2, z-.06, b-a, out, .08, IRON, out/2)
        for h in (rail, .42) if m.detail else (rail,):
            f.box((a+b)/2, z+h, b-a, .06, .06, IRON, out)
            for s in (a, b):
                f.box(s, z+h, .06, out, .06, IRON, out/2)
        for s in (a, b):
            f.box(s, z, .07, .07, rail, IRON, out)
        if m.detail:
            for s in (a+.1, b-.1):
                m.beam(f.pt(s, z-.62, .02), f.pt(s, z-.06, out-.12), .035, IRON, 4)
            for i in range(1, 16):
                s = a+(b-a)*i/16
                m.wire(f.pt(s, z, out), f.pt(s, z+rail, out), .016, IRON)
            for s in (a, b):
                for d in (.28, .55, .82):
                    m.wire(f.pt(s, z, d), f.pt(s, z+rail, d), .016, IRON)
    lo, hi = 2.95, 4.25                       # flights rise toward the south
    for z, top in zip(DECKS, DECKS[1:]):
        for d in (.5, .98):
            m.beam(f.pt(lo, z, d), f.pt(hi, top, d), .05, IRON, 4)
        if m.detail:
            for i in range(1, 11):
                f.box(lo+(hi-lo)*i/11, z+(top-z)*i/11, .16, .46, .035, IRON, .74)
            m.wire(f.pt(lo-.3, z+.75, .98), f.pt(hi-.3, top+.6, .98), .02, IRON)
    # Gooseneck ladder over the parapet.
    top = e(39.45)
    for s in (4.35, 4.8):
        f.box(s, DECKS[-1], .07, .07, top-DECKS[-1], IRON, .42)
        f.box(s, top-.07, .07, 1.2, .07, IRON, -.18)
        f.box(s, ROOF, .07, .07, top-ROOF-.07, IRON, -.75)
    if m.detail:
        for i in range(15):
            f.box(4.575, DECKS[-1]+.4+i*.33, .4, .035, .035, IRON, .42)


def screen(m, x0, x1, y0, y1, z, tint, wall=.1):
    """Four thin upright panels around an open terrace."""
    for y in (y0, y1):
        m.box((x0+x1)/2, y, ROOF, x1-x0, wall, z-ROOF, tint, bottom=False)
    for x in (x0, x1):
        m.box(x, (y0+y1)/2, ROOF, wall, y1-y0-wall, z-ROOF, tint, bottom=False)


def rooftop(m):
    # Raised room across the full width of the lot.
    x0, x1, top = -7.05, -.75, e(40.32)
    m.box((x0+x1)/2, (S+N)/2, ROOF, x1-x0, N-S-.04, top-ROOF, SIDE, top=ROOFING, bottom=False)
    for y in (S+.16, N-.16):
        m.box((x0+x1)/2, y, top, x1-x0, .26, .22, COPING, bottom=False)
    east = m.wall((x1, S), (x1, N))
    east.panel(2.1, ROOF+.05, .95, 2.0, "7b8386", .03)
    east.panel(4.7, ROOF+.8, 1.5, .95, PANE, .03)
    # Open terrace behind a 2.3 m screen, dark deck inside.
    m.box(-9.95, -.65, ROOF, 5.0, 5.75, .06, DECK, bottom=False)
    screen(m, -12.45, -7.3, -3.35, 2.45, e(40.42), "c9ccc9")
    m.box(-8.35, .1, ROOF+.06, 1.1, 2.0, 1.45, PLANT, bottom=False)
    m.box(-8.3, -2.2, ROOF+.06, 1.0, 1.3, 1.9, STEEL, bottom=False)
    # Front terrace with a waist-high guard.
    m.box(-16.1, -.55, ROOF, 4.6, 3.7, .07, TAN, bottom=False)
    for x, y, w, d in ((-16.1, -2.4, 4.7, .06), (-16.1, 1.3, 4.7, .06),
                       (-18.45, -.55, .06, 3.7), (-13.75, -.55, .06, 3.7)):
        m.box(x, y, e(39.08), w, d, .07, STEEL)
        if m.detail:
            m.box(x, y, ROOF+.5, w, d, .04, STEEL)
    for x in (-18.45, -16.1, -13.75):
        for y in (-2.4, 1.3):
            m.box(x, y, ROOF, .07, .07, e(39.08)-ROOF, STEEL, bottom=False)
    # Stair housing at the party wall, with a flue at its street end.
    m.box(-15.85, 2.45, ROOF, 3.9, 1.15, e(39.82)-ROOF, PLANT, bottom=False)
    m.box(-17.65, 2.45, e(39.82), .5, .6, e(40.95)-e(39.82), STEEL, bottom=False)
    # Sloped skylight, high side north.
    a, b, c, d = 8.45, 11.75, -.75, 1.75
    lo, hi = e(38.55), e(40.15)
    m.quad((a, c, ROOF), (b, c, ROOF), (b, c, lo), (a, c, lo), PLANT)
    m.quad((b, d, ROOF), (a, d, ROOF), (a, d, hi), (b, d, hi), PLANT)
    m.quad((b, c, ROOF), (b, d, ROOF), (b, d, hi), (b, c, lo), PLANT)
    m.quad((a, d, ROOF), (a, c, ROOF), (a, c, lo), (a, d, hi), PLANT)
    m.quad((a, c, lo), (b, c, lo), (b, d, hi), (a, d, hi), glass("7e959c"))
    if m.detail:
        for x in (a+.06, (2*a+b)/3, (a+2*b)/3, b-.06):
            m.beam((x, c, lo+.03), (x, d, hi+.03), .04, COPING, 4)
        for x, y in ((3.4, 1.6), (6.4, -1.2), (18.6, .8), (19.4, -1.9)):
            m.column(x, y, ROOF, .12, .55, STEEL, 8)
    # Low equipment toward the rear.
    m.box(14.85, 2.0, ROOF, 2.5, 1.9, e(39.0)-ROOF, STEEL, bottom=False)
    m.box(15.9, -2.95, ROOF, 1.9, .85, e(38.65)-ROOF, PLANT, bottom=False)


def build(m):
    shell(m)
    shopfront(m)
    street_front(m)
    fire_escape(m)
    rooftop(m)
