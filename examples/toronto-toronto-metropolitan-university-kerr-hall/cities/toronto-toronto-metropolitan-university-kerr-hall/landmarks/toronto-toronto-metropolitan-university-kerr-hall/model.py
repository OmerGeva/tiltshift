"""Kerr Hall, the 1963 quadrangle of Toronto Metropolitan University."""
from math import cos, pi, sin, tau
from art import ashlar, brick, glass, lit, metal, pavers, rectangle, standing_seam, warm

# West, south, east, north of each block in metres. Gould Street is on -Y.
SW = (-81, -80.4, -27.5, -56.6)
W_LOW = (-81, -56.6, -56.8, -27.3)
W_MID = (-81, -27.3, -49.3, 2)
GYM = (-81, 2, -49.3, 48.5)
THEATRE = (-81, 48.5, -37.4, 80.5)
N_WEST = (-37.4, 56.3, -8.4, 80.5)
N_GATE = (-8.4, 56.3, 3.6, 80.5)
N_EAST = (3.6, 56.3, 80.7, 80.5)
E_NORTH = (57.2, 20.7, 80.7, 56.3)
E_MID = (55.7, -20.5, 82.4, 20.7)
E_SOUTH = (57.4, -56.6, 81, -20.5)
SE = (28.4, -80.5, 81, -56.6)
GATE_W = (-27.5, -78.1, -14.4, -64.2)
GATE_E = (15.3, -78.1, 28.4, -64.2)
PAVILION = (-14.4, -80.7, 15.3, -61.7)
BLOCKS = [SW, W_LOW, W_MID, GYM, THEATRE, N_WEST, N_GATE, N_EAST, E_NORTH,
          E_MID, E_SOUTH, SE, GATE_W, GATE_E, PAVILION]

PLACE = dict(name="Kerr Hall", at=[-79.379335, 43.658765], angle=16.45,
             group="attraction", view=[0, -12, 8, 17.35, 54, -48], detail=170,
             replace=[list(b) for b in BLOCKS],
             lot=dict(ground=[-83, -82.6, 84.2, 82.4], surface="lawn"))

BRICK = brick("8c705a")
STONE = ashlar("cdbd9f")
TRIM = ashlar("ddd0b7")
GRANITE = ashlar("5d4b43")
GRAVEL, WHITE, SLATE = "a39b90", "e4e3de", "858b8f"
PANE = glass("46565f")
PANEL = "c5c8c4"
FRAME = metal("e0ddd3")
COPPER = standing_seam("78b096")
PATINA = metal("35705c")
TEAL = glass("23807b")
STEEL = metal("b7bcbd")
DARK = "343434"
RED, PALE = metal("b8463a"), metal("e4e2dc")
PATH = pavers("a27461")


def block(m, b, top, wall, roof):
    w, s, e, n = b
    ring = [(w, s), (e, s), (e, n), (w, n)]
    m.prism(ring, 0, top, wall, cap=roof)
    if m.detail:
        # A low stone coping. It reads as a line from the air.
        for a, c in zip(ring, ring[1:]+ring[:1]):
            side = m.wall(a, c)
            side.box(side.length/2, top, side.length, .5, .28, TRIM, -.25)


def gate(m, b, top, roof, width=4.6, spring=3.1):
    """An open vaulted passage running south to north through a link."""
    w, s, e, n = b
    c, r = (w+e)/2, width/2
    crown = spring+r
    for a, z in ((w, c-r), (c+r, e)):
        m.prism([(a, s), (z, s), (z, n), (a, n)], 0, crown, BRICK, cap=False)
    m.prism([(w, s), (e, s), (e, n), (w, n)], crown, top, BRICK, cap=roof)
    k = 8 if m.detail else 3
    arc = [(c-r*cos(pi*i/k), spring+r*sin(pi*i/k)) for i in range(k+1)]
    for (x1, z1), (x2, z2) in zip(arc, arc[1:]):
        m.quad((x1, s, z1), (x2, s, z2), (x2, s, crown), (x1, s, crown), BRICK)
        m.quad((x2, n, z2), (x1, n, z1), (x1, n, crown), (x2, n, crown), BRICK)
        m.quad((x1, s, z1), (x1, n, z1), (x2, n, z2), (x2, s, z2), TRIM)
    # Paving runs through the arch and across the narrow strip on the street.
    lo, hi = (s, 82.2) if s > 0 else (-82.4, n)
    m.quad((c-r, lo, .1), (c+r, lo, .1), (c+r, hi, .1), (c-r, hi, .1), PATH)
    m.light(c, s-.6, 3.6, 6, "ffd095")
    m.light(c, n+.6, 3.6, 6, "ffd095")
    for side in (m.wall((w, s), (e, s)), m.wall((e, n), (w, n))):
        for f, z in enumerate((7.1, 10)):
            for t in (-3.6, 0, 3.6):
                pane(m, side, side.length/2+t, z, 1.15, 1.7, f*3+t > 5)


def pane(m, side, s, z, w, h, on):
    side.panel(s, z, w, h, warm("a99a7c") if on else PANE, .1)
    if m.detail:
        side.panel(s, z-.2, w+.3, .2, TRIM, .12)


FLOORS = (3.1, 6.9, 10.4)


def facade(m, a, b, seed, stone=False, pitch=4.45, skip=()):
    """Three ranks of classroom windows over a dark granite base."""
    side = m.wall(a, b)
    side.panel(side.length/2, 0, side.length, 2.15, GRANITE, .05)
    n = max(1, round((side.length-2)/pitch))
    step = (side.length-2)/n
    width = 1.55 if stone else 2.75
    for i in range(n):
        s = 1+step*(i+.5)
        if any(lo < s < hi for lo, hi in skip):
            continue
        if not stone:
            # Brick bays pair two floors in one pale frame with a metal spandrel.
            side.panel(s, 2.85, width+.34, 6.25, TRIM if m.detail else PANEL, .05)
            if m.detail:
                side.panel(s, 5.15, width, 1.75, PANEL, .1)
        for f, z in enumerate(FLOORS):
            on = (i*i*5+i*7+f*f*6+f*(3*i+4)+seed*3) % 13 < 2
            pane(m, side, s, z, width, 2.05 if stone or f < 2 else 1.85, on)
            if m.detail and not stone:
                side.panel(s, z, .09, 1.85, FRAME, .16)
        if m.detail and i % 2 == 0:
            side.panel(s, .65, 1.6, .85, metal("8b8983"), .1)


def entrance(m, a, b, s, width):
    side = m.wall(a, b)
    side.box(s, 0, width+1.1, .7, 4.5, TRIM, .3)
    side.panel(s, .25, width, 3.6, warm("9c8a6b"), .72)
    if m.detail:
        k = round(width/1.2)
        for i in range(k+1):
            side.panel(s-width/2+width*i/k, .25, .13, 3.6, DARK, .77)
        side.panel(s, 2.75, width, .12, DARK, .77)
        side.box(s, 0, width+2, 1.5, .24, TRIM, 1.1)
    m.light(*side.xy(s, 2), 3.2, 7, "ffd59c")


def pavilion(m):
    w, s, e, n = PAVILION
    cx, cy = (w+e)/2, (s+n)/2
    m.prism([(w, s), (e, s), (e, n), (w, n)], 0, 14.4, STONE, cap=False)
    m.box(cx, cy, 14.4, e-w+.9, n-s+.9, .4, TRIM)
    m.prism(rectangle(cx, cy, e-w+.3, n-s+.3), 14.8, 19.9, COPPER,
            roof=rectangle(cx, cy, 13.4, .3))
    facade(m, (w, s), (e, s), 2, True, 3.6)
    facade(m, (e, n), (w, n), 5, True, 3.6)
    # The clock cupola.
    m.box(cx, cy, 18.7, 3.3, 3.3, 2.1, PATINA, bottom=False)
    m.box(cx, cy, 20.8, 2.7, 2.7, 4.1, PATINA, bottom=False)
    m.box(cx, cy, 24.9, 3.4, 3.4, .3, COPPER)
    for (r1, z1), (r2, z2) in zip([(2.3, 25.2), (1.15, 26.2), (.55, 27.3)],
                                  [(1.15, 26.2), (.55, 27.3), (.12, 28.8)]):
        m.column(cx, cy, z1, r1, z2-z1, COPPER, 4, r2, cap=False, phase=pi/4)
    m.beam((cx, cy, 28.7), (cx, cy, 29.7), .09, PATINA, 4)
    for side in m.walls(rectangle(cx, cy, 2.7, 2.7)):
        def at(a, r, out=.09):
            return side.pt(1.35+r*sin(a), 23.65+r*cos(a), out)
        k = 20 if m.detail else 8
        for i in range(k):
            m.tri(at(0, 0), at(tau*(i+1)/k, .92), at(tau*i/k, .92), lit("f3ead2"))
        if m.detail:
            for a, r, t in ((tau*10/12+.15, .5, .07), (tau*2/12, .74, .05)):
                q = a+pi/2
                dx, dz = t*sin(q), t*cos(q)
                x, z = 1.35+r*sin(a), 23.65+r*cos(a)
                m.quad(side.pt(1.35-dx, 23.65-dz, .14), side.pt(x-dx, z-dz, .14),
                       side.pt(x+dx, z+dz, .14), side.pt(1.35+dx, 23.65+dz, .14), DARK)
            side.panel(1.35, 21.15, 1.7, 1.1, metal("2a5a4a"), .06)


def penthouse(m):
    """Teal glazed studio floor and the lattice broadcast mast above it."""
    tiers = [((59.3, -17.5, 77.2, 18.6), 14.1, 17.2), ((63.2, 0, 72.2, 9), 17.2, 19)]
    for (w, s, e, n), z, top in tiers:
        ring = [(w, s), (e, s), (e, n), (w, n)]
        m.prism(ring, z, top, TEAL, cap=SLATE if z < 17 else DARK)
        for side in m.walls(ring):
            if m.detail:
                side.box(side.length/2, top, side.length, .3, .25, FRAME, -.1)
                k = round(side.length/1.5)
                for i in range(k+1):
                    side.panel(side.length*i/k, z, .11, top-z, FRAME, .07)
                side.panel(side.length/2, (z+top)/2, side.length, .09, FRAME, .08)
    x, y = 67.7, 4.5
    level = [(19, 3.3), (21.5, 2.45), (24, 1.85), (27, 1.4), (30.5, 1.08), (34.5, .85), (39.5, .65)]
    for j, ((z1, r1), (z2, r2)) in enumerate(zip(level, level[1:])):
        tint = PALE if j % 2 else RED
        lo = [(px, py, z1) for px, py in rectangle(x, y, 2*r1, 2*r1)]
        hi = [(px, py, z2) for px, py in rectangle(x, y, 2*r2, 2*r2)]
        for i in range(4):
            k = (i+1) % 4
            m.beam(lo[i], hi[i], .13, tint, 4 if m.detail else 3)
            m.wire(lo[i], hi[k], .06, tint)
            m.wire(lo[k], hi[i], .06, tint)
            m.wire(hi[i], hi[k], .06, tint)
    m.beam((x-4, y, 39.3), (x+4, y, 39.3), .11, STEEL, 4)
    m.beam((x, y, 39.3), (x, y, 43.8), .07, PALE, 4)
    for dx, dy, h in ((-4, 0, 3.4), (.8, .8, 3.2), (-.8, -.8, 3.2), (4, 0, 4.2)):
        m.box(x+dx, y+dy, 38.4, .3, .22, h, PALE)
    m.box(x, y, 39.5, .3, .3, .35, lit("ff5a48"))


def unit(m, x, y, z, w, d, h, tint=STEEL):
    m.box(x, y, z, w, d, h, tint, bottom=False)


def rooftops(m):
    # Bulkheads that shape the skyline stay at both levels.
    unit(m, -56, 63, 13.8, 11.5, 18, 3.1, (BRICK))
    unit(m, -63, 23, 13.6, 9, 18, 2.3, BRICK)
    unit(m, -58.6, 27.6, 13.6, 5.6, 9, 2.3, BRICK)
    unit(m, -46, -67.3, 13.5, 11, 8, 2.8, metal("8e6852"))
    unit(m, 46.5, -67.4, 13.6, 9.5, 8.2, 2.7)
    unit(m, 55.5, -68, 13.6, 6.2, 7, 1.4, metal("7c8387"))
    unit(m, 50.6, 63.6, 13.6, 7.5, 6.2, 3)
    unit(m, 27, 66, 13.6, 13, 4, 2.4)
    unit(m, -.6, 62.4, 13.6, 10.5, 3.8, 2.5, PALE)
    if not m.detail:
        return
    unit(m, 63, 73.4, 13.6, 4.2, 6.4, 2.3)
    unit(m, 74, -41, 13.6, 6, 2.8, 1.6)
    for dx in (-2.3, 2.3):
        for dy in (-2, 2):
            m.column(46.5+dx, -67.4+dy, 16.3, 1.45, .35, PALE, 10, cap=DARK)
    m.box(40, 72.4, 14.2, 34, 1.1, .9, STEEL)
    m.box(56.8, 70.4, 14.2, 1.1, 5, .9, STEEL)
    m.box(39, 68.6, 14.1, 1, 7, .8, STEEL)
    m.box(66, 40, 14, .9, 24, .7, STEEL)
    for i, (x, y) in enumerate([(-68, -6), (-61, -18), (-70, -36), (-64, -46), (-70, -66), (-34, -72),
                                (-72, 40), (-54, 6), (-72, 70), (-44, 74), (-28, 66), (-16, 74), (12, 74),
                                (18, 61), (70, 60), (76, 50), (70, 30), (62, 48), (65, -30), (70, -38),
                                (63, -46), (69, -52), (66, -64), (74, -70), (36, -74), (-20, -70), (64, -68)]):
        z = 12.8 if -28 < x < -14 and y < 0 else 13.6
        if i % 3:
            unit(m, x, y, z, 1.7+i % 4*.4, 1.5, 1.1+i % 2*.4, STEEL)
        else:
            m.column(x, y, z, .6, 1.2, PALE, 8)


def quad(m):
    """Brick walks and planting round the central lawn. Layout is illustrative."""
    ring = [(-22, -53), (32, -53), (40, -43), (40, 40), (32, 50), (-24, 50), (-33, 40), (-33, -42)]
    inner = [(-20.3, -49.4), (30.3, -49.4), (36.4, -41.7), (36.4, 38.7), (30.3, 46.4),
             (-22.3, 46.4), (-29.4, 38.7), (-29.4, -40.7)]
    m.cap(ring, .06, PATH, holes=(inner,))
    for x, s, n in ((-20.95, -64.2, -53), (21.85, -64.2, -53), (-2.4, 50, 56.3)):
        m.quad((x-1.9, s, .06), (x+1.9, s, .06), (x+1.9, n, .06), (x-1.9, n, .06), PATH)
    for i in range(6):
        y = -30+i*12.5
        m.tree(-38.5-i % 2*2.4, y, 0, 11+i*5 % 4, "maple")
        m.tree(46+i % 2*2.6, y+3, 0, 10+i*3 % 4, "maple")
    for i in range(4):
        m.tree(-20+i % 2*2.5, -29+i*16, 0, 11.5+i % 3, "maple")
        m.tree(28-i % 2*2.4, -28+i*8, 0, 12+i % 3, "spruce")
    for x, y in ((-24, -30), (-23, -36.5), (19, -42), (47, -46)):
        m.tree(x, y, 0, 11, "spruce")
    for x in (12, 24, 46):
        m.tree(x, 41 if x < 40 else 47, 0, 9.5, "maple")
    for x, y in ((-28.6, -20), (-28.6, 18), (35.6, -18), (35.6, 20), (6, 45.8), (4, -53.8)):
        m.light(x, y, 3.6, 7, "ffd39a", True)
        if m.detail:
            m.column(x, y, 0, .07, 3.5, DARK, 5)


def build(m):
    for b, top, wall, roof in [
            (SW, 13.5, BRICK, WHITE), (W_LOW, 13.5, BRICK, WHITE), (W_MID, 13.5, BRICK, WHITE),
            (GYM, 13.6, BRICK, GRAVEL), (THEATRE, 13.8, BRICK, GRAVEL), (N_WEST, 13.6, BRICK, GRAVEL),
            (N_EAST, 13.6, BRICK, GRAVEL), (E_NORTH, 13.6, BRICK, GRAVEL), (E_MID, 14.1, STONE, STEEL),
            (E_SOUTH, 13.6, BRICK, GRAVEL), (SE, 13.6, BRICK, SLATE)]:
        block(m, b, top, wall, roof)
    gate(m, GATE_W, 12.8, GRAVEL)
    gate(m, GATE_E, 12.8, GRAVEL)
    gate(m, N_GATE, 13.6, GRAVEL)
    pavilion(m)
    penthouse(m)
    rooftops(m)
    quad(m)
    # Street fronts, then the walls round the quad.
    facade(m, (-81, -80.4), (-27.5, -80.4), 1)
    facade(m, (28.4, -80.5), (81, -80.5), 4, skip=[(10, 18)])
    facade(m, (81, -80.5), (81, -20.5), 7)
    facade(m, (82.4, -20.5), (82.4, 20.7), 3, True, 3.5, skip=[(16, 25)])
    facade(m, (80.7, 20.7), (80.7, 80.5), 9)
    facade(m, (80.7, 80.5), (3.6, 80.5), 6)
    facade(m, (-8.4, 80.5), (-37.4, 80.5), 8, skip=[(9, 21)])
    facade(m, (-81, 48.5), (-81, -80.4), 11, skip=[(107, 129)])
    facade(m, (-27.5, -56.6), (-56.8, -56.6), 2)
    facade(m, (-56.8, -56.6), (-56.8, -27.3), 5)
    facade(m, (-49.3, -27.3), (-49.3, 48.5), 1)
    facade(m, (-37.4, 56.3), (-8.4, 56.3), 3)
    facade(m, (3.6, 56.3), (57.2, 56.3), 10)
    facade(m, (57.2, 56.3), (57.2, 20.7), 4)
    facade(m, (55.7, 20.7), (55.7, -20.5), 6, True, 3.5, skip=[(16, 25)])
    facade(m, (57.4, -20.5), (57.4, -56.6), 12)
    facade(m, (57.4, -56.6), (28.4, -56.6), 8)
    # The auditorium has long blank walls on Gerrard Street.
    for a, b in (((-37.4, 80.5), (-81, 80.5)), ((-81, 80.5), (-81, 48.5))):
        side = m.wall(a, b)
        side.panel(side.length/2, 0, side.length, 2.15, GRANITE, .05)
        if m.detail:
            for i in range(1, 6):
                side.panel(side.length*i/6, 2.15, .55, 11, brick("7a604c"), .06)
    entrance(m, (28.4, -80.5), (81, -80.5), 14, 5.2)
    entrance(m, (82.4, -20.5), (82.4, 20.7), 20.6, 5.2)
    entrance(m, (55.7, 20.7), (55.7, -20.5), 20.6, 5.2)
    entrance(m, (-8.4, 80.5), (-37.4, 80.5), 15, 8.4)
