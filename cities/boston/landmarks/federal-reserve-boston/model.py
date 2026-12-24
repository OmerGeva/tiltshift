"""Federal Reserve Bank of Boston, 600 Atlantic Avenue.

Two blank aluminum cores carry a slab of offices above an open gap. Every
office floor has a sloping sunshade. A low wing with a garden terrace and a
cantilevered prow stands beside it. Local +X runs from the Atlantic Avenue
plaza toward the channel, +Y from Summer Street toward Congress Street.
Plan, roof levels and setbacks come from the Boston survey. Floor spacing,
the gap under the offices, window bands and garden planting are estimates.
"""
from math import cos, sin, pi, tau
import random
from art import ceramic, glass, lit
from details import shrub, cafe

PLACE = dict(name="Federal Reserve Bank of Boston", at=[-71.05421228, 42.35266325],
             angle=-29.1, group="tower", order=40,
             view=[24, 10, 76, 16.9, 60, -40], detail=60, anchor=[.6, 0, 184],
             replace=[[(-20, -13.6), (-14.5, -13.6), (-14.5, -30.7), (14.4, -30.7),
                       (14.4, -18.1), (100.1, -17.8), (100.1, -12.8), (110.7, -12.8),
                       (110.5, 29.2), (113, 36.9), (110.7, 38.2), (110.6, 47.8),
                       (100.1, 52.4), (100, 57.1), (34.6, 84.6), (34.9, 79.7),
                       (-2.3, 95.7), (-2.4, 59.8), (24.8, 48.2), (25, 4.2),
                       (14.2, 4.2), (14.2, 31), (-13.2, 31), (-13.2, 20.3),
                       (-14.5, 20.3), (-14.5, 3.7), (-20, 3.7)]],
             clear=[[(-20, -13.6), (-13.2, -30.7), (14.4, -30.7), (27, -18.1),
                     (100.1, -17.8), (110.7, -12.8), (113, 36.9), (100, 57.1),
                     (-2.3, 95.7), (-2.4, 59.8), (24.8, 48.2), (25, 4.2),
                     (14.2, 31), (-13.2, 31), (-20, 3.7)]])

# Satin panels. The metal material glows at night, too strongly for a tower.
ALU = ceramic("bfc5c6")
PALE = ceramic("cdd2d1")
SHADE = ceramic("cbd0cf")
SEAM = ceramic("a1a9ac")
SOFFIT = "8d9391"
GLASS = glass("3d5f63")
DARK = glass("2b3d44")
BLIND = glass("86aaa3")
ROOF = "e6e6e0"
GRAVEL = "c9cac4"
ROOM = lit("dfac6c")
STEEL = "7d878b"

BASE = -1.5      # below grade, to meet a sloping street
GAP = 30.0       # underside of the offices (estimate)
FIRST = 41.0     # top of the solid belt (estimate)
FLOOR = 4.2      # office storey (estimate)
SHADES = 25      # counted in photographs
CROWN = 158.4    # underside of the blank crown (estimate)

CORES = [(-12.76, 14.0, -30.3, -21.37), (-12.77, 13.74, 21.47, 30.6)]
WEST, EAST = -11.9, 12.74       # window planes
SOUTH, NORTH = -20.05, 19.92    # ends of the sunshades
OUT_W, OUT_E = -14.13, 15.15    # lips of the sunshades

WING = [(15.13, -12.72), (77.69, -12.51), (77.56, 61.17), (-1.82, 95.13),
        (-1.98, 60.06), (33.68, 44.79), (33.9, 3.8), (15.13, 3.84)]
WING_IN = [(15.13, -11.9), (77.0, -11.8), (76.9, 60.7), (-1.05, 94.0),
           (-1.05, 60.5), (34.4, 45.3), (34.65, 3.05), (15.13, 3.05)]
COURT = [(56.85, 5.0), (65.7, 5.0), (65.6, 20.25), (56.8, 20.1)]
TERRACE = [(27.0, -17.67), (99.8, -17.4), (99.69, 56.8), (35.0, 84.0),
           (35.4, 79.1), (36.2, 46), (36.2, 0), (27.0, 0)]
TERRACE_IN = [(27.75, -16.9), (99.1, -16.65), (98.95, 56.3), (38.6, 81.6),
              (37.4, 78.3), (36.9, 46), (36.9, 0), (27.75, 0)]
DOCK = [(99.75, -12.3), (110.27, -12.41), (110.08, 29.46), (111.27, 31.22),
        (112.3, 33.5), (112.62, 36.84), (110.28, 38.0), (110.25, 47.5), (99.72, 52.1)]


def block(x0, x1, y0, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def tray(m, ring, inner, low, deck, top, paint, floor, hole=None, bottom=False):
    """Walls that rise past a recessed roof, with a visible parapet cap."""
    m.sides(ring, low, ring, top, paint)
    m.cap(ring, top, PALE, [inner[::-1]])
    m.sides(inner[::-1], deck, inner[::-1], top, paint)
    m.cap(inner, deck, floor, [hole[::-1]] if hole else ())
    if bottom:
        m.cap(ring[::-1], low, SOFFIT)


def shade(m, x, lip, z):
    """One full-width awning. It leans outward and down from the wall."""
    a, b = SOUTH, NORTH
    if lip < x:
        a, b = b, a
    top, edge = z+1.95, z+.38
    m.quad((lip, a, edge), (lip, b, edge), (x, b, top), (x, a, top), SHADE)
    m.quad((lip, a, z), (lip, b, z), (lip, b, edge), (lip, a, edge), PALE)
    m.quad((x, a, z), (x, b, z), (lip, b, z), (lip, a, z), SOFFIT)
    for y, flip in ((a, False), (b, True)):
        pts = [(x, y, z), (lip, y, z), (lip, y, edge), (x, y, top)]
        m.quad(*(pts[::-1] if flip else pts), ALU)


def cores(m):
    for i, (x0, x1, y0, y1) in enumerate(CORES):
        ring = block(x0, x1, y0, y1)
        tray(m, ring, block(x0+.5, x1-.5, y0+.5, y1-.5), BASE, 180.1, 180.9, ALU, ROOF)
        if m.detail:
            for w in m.walls(ring):
                for j in range(1, 22):
                    w.panel(w.length/2, j*8.4-1.1, w.length, .1, SEAM, .02)
                n = round(w.length/2.95)
                for j in range(1, n):
                    w.panel(w.length*j/n, 0, .07, 180.2, SEAM, .035)
            cx, cy = (x0+x1)/2, (y0+y1)/2
            loop = [(cx+s*8.6+2.5*cos(t), cy+2.5*sin(t), 180.75)
                    for s, a in ((1, -pi/2), (-1, pi/2))
                    for t in (a+pi*k/5 for k in range(6))]
            m.rail(loop, .13, STEEL, 4, True)
    # Plant louvers near the top of the Congress Street end.
    x0, x1, _, y1 = CORES[1]
    w = m.wall((x1, y1), (x0, y1))
    w.panel(w.length*.5, 166.6, 11.6, 4.6, DARK, .06)
    for j in range(8):
        w.panel(w.length*.5, 162.6-j*3.5, 11.6, 1.7, DARK, .06)
    # A single low window toward Summer Street.
    x0, x1, y0, _ = CORES[0]
    m.wall((x0, y0), (x1, y0)).panel((x1-x0)*.5, 14.4, 4.3, 1.9, DARK, .06)
    m.box(4.9, 23.7, 180.1, 2.2, 1.4, 2.5, ALU)
    m.box(-6.7, -23.6, 180.1, 2, 1.1, 3.2, ALU)


def offices(m):
    core = block(WEST, EAST, -21.4, 21.5)
    m.sides(core, GAP, core, CROWN, GLASS)
    m.cap(core[::-1], GAP, SOFFIT)
    belt = block(OUT_W, OUT_E, SOUTH, NORTH)
    # The solid belt tapers back to the glass, like the sunshades above it.
    m.sides(belt, GAP, belt, FIRST-1.6, ALU)
    m.cap(belt[::-1], GAP-.03, SOFFIT)
    m.sides(belt, FIRST-1.6, block(WEST, EAST, SOUTH, NORTH), FIRST, SHADE)
    for k in range(1, SHADES+1):
        z = FIRST+k*FLOOR-1.95
        shade(m, WEST, OUT_W, z)
        shade(m, EAST, OUT_E, z)
    rng = random.Random(600)
    for side, w in enumerate((m.wall((EAST, SOUTH), (EAST, NORTH)),
                              m.wall((WEST, NORTH), (WEST, SOUTH)))):
        n = 20
        step = w.length/n
        for k in range(SHADES):
            z = FIRST+k*FLOOR+.05
            busy = rng.choice((.04, .1, .16, .3))
            drawn = rng.choice((.12, .3, .55, .75))
            for j in range(n):
                pick, blind = rng.random(), rng.random()
                if pick < busy:
                    w.panel((j+.5)*step, z+.1, step*.84, 1.95, ROOM, .05)
                elif blind < drawn and m.detail:
                    w.panel((j+.5)*step, z+.1, step*.9, 2.0, BLIND, .05)
        # Two tall plant floors with a slim spandrel between them.
        top = FIRST+SHADES*FLOOR
        w.panel(w.length/2, top, w.length+2.8, CROWN-top, DARK, .04)
        w.box(w.length/2, top+5.9, w.length+2.8, .5, 1.3, ALU, .2)
        if m.detail:
            for j in range(1, 28):
                w.panel(w.length*j/28, top, .13, CROWN-top, SEAM, .075)
            for k in range(SHADES):
                for s in (-.7, w.length+.7):
                    w.panel(s, FIRST+(k+1)*FLOOR-1.7, 1.3, 1.5, SEAM, .05)
    crown = [(-11.96, -21.4), (12.76, -21.4), (12.76, -19.66), (OUT_E, -19.66), (OUT_E, NORTH),
             (12.74, NORTH), (12.74, 21.46), (-11.75, 21.46), (-11.75, NORTH), (OUT_W, NORTH),
             (OUT_W, SOUTH), (-11.96, SOUTH)]
    inner = [(-11.4, -21.4), (12.2, -21.4), (12.2, -19.1), (14.6, -19.1), (14.6, 19.4),
             (12.2, 19.4), (12.2, 21.46), (-11.2, 21.46), (-11.2, 19.4), (-13.6, 19.4),
             (-13.6, -19.5), (-11.4, -19.5)]
    tray(m, crown, inner, CROWN, 166.9, 169.9, ALU, ROOF, bottom=True)
    if m.detail:
        for x, a, b in ((OUT_E, SOUTH, NORTH), (OUT_W, NORTH, SOUTH)):
            w = m.wall((x, a), (x, b))
            for j in range(1, 14):
                w.panel(w.length*j/14, CROWN, .08, 11.4, SEAM, .03)
                w.panel(w.length*j/14, GAP, .08, 9.3, SEAM, .03)
    # Cooling plant with three fans.
    m.box(.55, 0, 166.9, 8.8, 18.4, 4.2, "a9a89b", top="b8b6a8")
    for y in (-5.7, 0, 5.7):
        m.column(-.7, y, 171.1, 2.5, .5, "8c8a7f", 16 if m.detail else 8, cap="454b4c")
        if m.detail:
            for a in range(3):
                m.box(-.7, y, 171.64, 4.5, .3, .07, "9a9a90", a*pi/3)
    if m.detail:
        for x in (-12.4, -10.9, 11.7, 13.2):
            m.beam((x, -18.8, 167.8), (x, 18.8, 167.8), .11, STEEL, 4)
        for i in range(12):
            y = -18+36*i/11
            for x in (-12.4, 11.7):
                m.beam((x, y, 167.8), (x+1.5, y, 167.8), .08, STEEL, 4)


def lobby(m):
    """A glazed hall beneath a clad gallery, with the entrance box in front."""
    hall = block(-8.6, 12.4, -21.4, 21.5)
    m.sides(hall, BASE, hall, 9.8, GLASS)
    m.prism(block(-9.2, 13.2, -21.4, 21.5), 9.8, 23.6, ALU, cap=GRAVEL, bottom=True)
    m.prism([(13.2, -12.72), (27, -12.72), (27, 3.84), (13.2, 3.84)], 9.8, 14.6, ALU, bottom=True)
    link = [(13, -12.1), (28, -12.1), (28, 3.2), (13, 3.2)]
    m.sides(link, BASE, link, 9.8, GLASS)
    box = block(-19.4, -9.2, -13.2, 3.32)
    tray(m, box, block(-18.8, -9.2, -12.6, 2.7), 9.4, 23.3, 24.1, ALU, ROOF, bottom=True)
    # The ribbon window wraps the entrance box and carries on beside it.
    for a, b in (((-19.4, 3.32), (-19.4, -13.2)), ((-19.4, -13.2), (-9.2, -13.2)),
                 ((-9.2, 3.32), (-19.4, 3.32)), ((-9.2, 21.5), (-9.2, 3.32)),
                 ((-9.2, -13.2), (-9.2, -21.4)), ((13.2, -12.72), (27, -12.72)),
                 ((27, 3.84), (13.2, 3.84)), ((13.2, 3.84), (13.2, 21.5))):
        w = m.wall(a, b)
        w.panel(w.length/2, 12.3, w.length, 1.8, DARK, .05)
    for a, b, lights in (((-8.6, 21.5), (-8.6, -21.4), (2, 5, 6, 9)),
                         ((13, -12.1), (28, -12.1), (1,)),
                         ((12.4, 3.84), (12.4, 21.5), (2,))):
        w = m.wall(a, b)
        n = max(3, round(w.length/3.6))
        for j in range(n):
            if j in lights:
                w.panel(w.length*(j+.5)/n, .3, w.length/n*.86, 4.2, ROOM, .05)
            if m.detail:
                w.panel(w.length*j/n, 0, .16, 9.8, SEAM, .08)
    if m.detail:
        for y in (-7.4, -3.2):
            m.column(-10.6, y, BASE, 1.45, 4.6, PALE, 14)
        for i in range(4):
            for j in range(6):
                m.box(-17.6+i*2.3, -11.6+j*2.6, 9.33, .26, .26, .06, lit("fff0c8"), top=False)
        m.light(-14, -5, 6, 11, "ffcf92")


def ribbons(m, a, b, low, high, seed, share=.16):
    """Set-back glass between two aluminum bands, with occasional lit rooms."""
    w = m.wall(a, b)
    rng = random.Random(seed)
    n = max(2, round(w.length/3.6))
    for j in range(n):
        s = w.length*(j+.5)/n
        pick, blind = rng.random(), rng.random()
        if pick < share:
            w.panel(s, low+.15, w.length/n*.86, high-low-.3, ROOM, .05)
        elif blind < .3 and m.detail:
            w.panel(s, low+.15, w.length/n*.9, high-low-.3, BLIND, .05)


def wing(m):
    # Garden terrace, office bands and the recessed ground floor.
    ground = [(31, -13.4), (96.5, -13.2), (96.4, 53.2), (39, 77.3), (36.5, 46), (34, 3), (31, 3)]
    m.prism(ground, BASE, 10.6, "a5a9a6", cap=False)
    core = [(27.8, -16.9), (99.1, -16.7), (99, 56.1), (36.6, 82.1), (36.8, 46), (36.8, 0), (27.8, 0)]
    m.sides(core, 6.2, core, 16.2, GLASS)
    tray(m, TERRACE, TERRACE_IN, 16, 18.2, 19.8, ALU, "9c9d96", bottom=True)
    m.prism(TERRACE, 10.6, 14, ALU, bottom=True)
    m.prism([(27, -17.67), (99.8, -17.4), (99.8, -12.3), (27, -12.5)], 6.2, 9, ALU, bottom=True)
    for k, (a, b, lo, hi) in enumerate(((core[0], core[1], 14, 16), (core[0], core[1], 9, 10.6),
                                      (core[1], core[2], 14, 16), (core[2], core[3], 14, 16))):
        ribbons(m, a, b, lo, hi, 71+k)
    # The low receiving block toward the channel.
    m.prism(DOCK, BASE, 9.8, PALE, cap="8f979a")
    m.edge(DOCK, 9.85, .22, PALE, 4)
    w = m.wall(DOCK[1], DOCK[2])
    w.panel(19.5, 1.2, 14, 6.4, "8b979a", .05)
    for s in (30.5, 35.5):
        w.panel(s, 0, 3.7, 4.4, "9ca5a6", .05)
    if m.detail:
        for j in range(1, 14):
            w.panel(12.5+j, 1.2, .1, 6.4, "717e82", .09)
        for (a, b), lo, hi in ((((27, -17.67), (99.8, -17.4)), 16, 3.8), (((27, -17.67), (99.8, -17.4)), 10.6, 3.4),
                               (((27, -17.67), (99.8, -17.4)), 6.2, 2.8),
                               (((99.8, -17.4), (99.69, 56.8)), 16, 3.8), (((99.8, -17.4), (99.69, 56.8)), 10.6, 3.4),
                               (((99.69, 56.8), (35, 84)), 16, 3.8), (((99.69, 56.8), (35, 84)), 10.6, 3.4)):
            w = m.wall(a, b)
            n = round(w.length/3.6)
            for j in range(1, n):
                w.panel(w.length*j/n, lo, .08, hi, SEAM, .03)

    # Main roof. Its west end projects over the drum-like auditorium base.
    tray(m, WING, WING_IN, 14.5, 23.6, 24.7, ALU, ROOF, hole=COURT, bottom=True)
    m.sides(COURT[::-1], 18.2, COURT[::-1], 23.6, ALU)
    m.cap(COURT, 18.45, "667c4a")
    m.box(-.35, 77, 23.6, 1.3, 32.5, .05, STEEL, bottom=False)
    steps = 6 if m.detail else 3
    corner = [(6.6+3.4*cos(t), 82.6+3.4*sin(t)) for t in
              (pi*(.38+.62*k/steps) for k in range(steps+1))]
    drum = corner+[(3.2, 64.2), (36.5, 50), (38, 72.6)]
    m.sides(drum, BASE, drum, 14.5, ALU)
    if m.detail:
        for w in m.walls(drum):
            if w.length > 6:
                w.panel(w.length/2, 7, w.length, .1, SEAM, .02)
                for j in range(1, round(w.length/3)):
                    w.panel(j*w.length/round(w.length/3), 0, .08, 14.4, SEAM, .03)
        for a, b in ((WING[2], WING[3]), (WING[3], WING[4]), (WING[4], WING[5])):
            w = m.wall(a, b)
            n = round(w.length/3)
            for j in range(1, n):
                w.panel(w.length*j/n, 14.5, .08, 10.1, SEAM, .03)

    # Sloping glass over the hall that faces the tower.
    lo, hi = (25.4, 3.78), (33.88, 3.78)
    lo2, hi2 = (25.13, 48.4), (33.68, 44.8)
    m.quad((*hi, 24.5), (*hi2, 24.5), (*lo2, 9.53), (*lo, 9.53), GLASS)
    m.quad((*lo2, BASE), (*lo, BASE), (*lo, 9.53), (*lo2, 9.53), GLASS)
    m.quad((*lo, BASE), (*hi, BASE), (*hi, 24.5), (*lo, 9.53), DARK)
    for j in range(11):
        f = j/10
        a = (lo[0]+(lo2[0]-lo[0])*f, lo[1]+(lo2[1]-lo[1])*f)
        b = (hi[0]+(hi2[0]-hi[0])*f, hi[1]+(hi2[1]-hi[1])*f)
        if m.detail or j % 2 == 0:
            m.beam((*a, 9.6), (*b, 24.5), .24, PALE, 4)
            m.beam((*a, BASE), (*a, 9.6), .2, PALE, 4)
        if j in (2, 3, 7):
            m.wall(lo2, lo).panel(44.6*(1-f)-2.2, .4, 3.6, 4, ROOM, .06)

    # Raised plant on the roof.
    house = [(24.43, 57.28), (39.34, 51.2), (39.35, 63.43), (24.44, 69.51)]
    well = [(25.2, 57.8), (38.7, 52.3), (38.7, 63.0), (25.2, 68.4)]
    tray(m, house, well, 23.6, 27.7, 29.0, ALU, GRAVEL)
    m.box(45.4, 54.5, 23.6, 11, 9.5, 3.4, "a9b2b4", top="bcc4c5")
    m.box(45.4, 46.4, 23.6, 9, 6.7, 2.5, "a0a9ab", top="b3bbbc")
    m.prism(block(29.65, 39.18, -9.75, -2.86), 23.6, 25.8, PALE, cap=ROOF)
    if m.detail:
        for j in range(4):
            m.box(41.6+j*2.6, 54.5, 27, .16, 9.5, .14, "8e989b")
        for j in range(3):
            m.box(42.8+j*2.6, 46.4, 26.1, .16, 6.7, .14, "8e989b")
        m.box(54.6, 58.6, 23.6, 2.6, 2.2, 1.6, "9ea7a8")
    # Gridded skylight in the Summer Street terrace.
    sky = [(27.8, -16.8, 20.3), (47.1, -16.75, 20.3), (47, -12.75, 21.95), (27.8, -12.75, 21.95)]
    m.quad(*sky, glass("a9c3c6"))
    m.quad((47.1, -16.75, 18.2), (47, -12.75, 18.2), (47, -12.75, 21.95), (47.1, -16.75, 20.3), ALU)
    if m.detail:
        for j in range(12):
            x = 27.9+j*19.1/11
            m.beam((x, -16.8, 20.36), (x, -12.75, 22), .07, PALE, 4)
        for f in (.33, .67):
            m.beam((27.8, -16.8+4.05*f, 20.36+1.64*f), (47, -16.8+4.05*f, 20.36+1.64*f), .07, PALE, 4)


def garden(m):
    """Beds, evergreens and tables on the terrace. Planting is schematic."""
    soil, green = "876f55", "71864d"
    n = 16 if m.detail else 8
    for x, y, a, b, tint in ((89.4, 41, 6.6, 10.5, soil), (88.6, -7.2, 7.8, 5.9, soil),
                             (81.2, 27.5, 2.2, 6.2, green), (62, -14.7, 12, 1.4, green),
                             (86.4, 11.8, 6.1, 6.1, "c8b795")):
        ring = [(x+a*cos(tau*k/n), y+b*sin(tau*k/n)) for k in range(n)]
        m.prism(ring, 18.2, 18.55, "a8a79e", cap=tint)
    for x, y, h in ((89.5, 40.5, 8.2), (86.9, 36.2, 6.4), (85.8, -7.4, 8), (91.2, -6.8, 6.1), (81.2, 28, 5)):
        m.tree(x, y, 18.4, h, "pine")
    m.tree(61.2, 12, 18.3, 5.4, "pine")
    if m.detail:
        for i in range(13):
            t = i*2.4
            x, y = ((89.4+5.2*cos(t), 41+8.8*sin(t)) if i % 2 else (88.6+6.3*cos(t), -7.2+4.6*sin(t)))
            shrub(m, x, y, 18.5, .62, "6d8650" if i % 3 else "8c7a4e", 7)
        m.column(86.4, 11.8, 18.55, 2, .3, "8d8a68", 12, cap="7e8a55")
        for x, y in ((94.6, 8), (95.4, 12.6), (94.2, 17.5), (95.2, 22)):
            cafe(m, x, y, 18.2, None)


def build(m):
    cores(m)
    offices(m)
    lobby(m)
    wing(m)
    garden(m)
