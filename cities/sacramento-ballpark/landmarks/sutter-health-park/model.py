"""Sutter Health Park, West Sacramento.

Coordinates below are metres in the survey's own frame, so each corner can be
checked against the lidar. build() finally moves everything to the plate.
Z=0 is the playing field, 6.53 m above the survey datum.
"""
from math import atan2, cos, hypot, pi, radians, sin

from art import (
    along, ashlar, brick, circle, clay, display, edges, glass, lit, metal,
    rectangle, seats, standing_seam, turf, window,
)

HOME = (-3.2, 22.3)
MOUND = (9.9, 35.4)
BASE = 27.43

PLACE = dict(name="Sutter Health Park", at=[-121.51403672, 38.58020089], angle=0,
             group="attraction", order=1, view=[14, 24, 6, 17.4, 53, -38], detail=70,
             anchor=[-38, -30, 22], replace=[],
             area=[(-79, -24), (-68, -49), (-20, -70), (30, -66), (92, -44), (112, 0), (116, 32),
                   (122, 92), (110, 112), (66, 138), (20, 140), (-34, 95), (-58, 60)])

CREAM = "ecdfc3"
PLAIN = "e9ddc5"
ROOF = "d8d3c6"
TAN = brick("b58d6c")
STONE = ashlar("8b867c")
GREEN = metal("2d5a4e")
SEAM = standing_seam("45685f")
STEEL = metal("9aa3a5")
DARK = glass("2b3a40")
CHAIRS = seats("36564b")
STEP = "bdb8ab"

# Field-side edge of the clubhouse roof, from left field round to first base.
INNER = [(-26.1, 92.9), (-30, 83.9), (-34.3, 73.2), (-38, 63.8), (-42.9, 50), (-45.9, 40), (-47.6, 32),
         (-48.6, 23), (-47.9, 15.4), (-45.8, 8.2), (-42.1, 1.4), (-37.9, -5), (-32.1, -11.4),
         (-25.7, -16.1), (-19.3, -19.3), (-12.9, -21.4), (-5.7, -22.4), (1, -22.6), (7.9, -21.4),
         (15, -19.8), (23.6, -17.3), (31.1, -15)]
# Rear edge of the curved band, where it faces the entry court.
COURT = [(-58.6, 15.9), (-55.7, 4.3), (-51.4, -3.6), (-46.4, -11.4), (-39.3, -19.3), (-30.7, -25.7),
         (-22.9, -29.1), (-15, -31.4), (-5.7, -33.2), (0, -33.6), (7.9, -32.9), (14.6, -31.8)]
TERRACE = [(17.9, -42.1), (41.6, -35.4), (38.6, -25.4), (33.6, -25.4)]
WEST = [(-65.7, 15.4), (-68.2, 8.2), (-61.4, -3.6), (-50, -16.8), (-59.6, -25.7), (-60, -29.6),
        (-66.8, -29.6), (-74.3, -20), (-69.6, -13.6), (-80.4, -2.9), (-79.3, 2.9), (-72.5, 20),
        (-65.7, 48.6), (-59.3, 65), (-51.8, 86.1)]
NORTH = [(-49.3, 84), (-36, 115), (-16.6, 106), (-23, 92.5), (-26.1, 92.9), (-30, 83.9)]

# Aisle lines: front corner, rear corner and height of the first row. The
# survey puts the last row 5.7-6 m above the field and 4.5 m at both far ends.
BOWL = [
    [((-5.9, 103), (-14.5, 106.5), 2.5, 4.7), ((-5.9, 94), (-20.4, 99.7), 1.7, 5.1),
     ((-5.9, 84.9), (-26.1, 92.9), 1.25, 5.9), ((-5.9, 74.3), (-30, 83.9), .9, 5.9),
     ((-9.3, 63.2), (-34.3, 73.2), .8, 5.9), ((-15.4, 55), (-38, 63.8), .9, 5.9)],
    [((-17.9, 55), (-38, 63.8), 1.72, 5.9), ((-21.9, 44.1), (-42.9, 50), 1.72, 5.9),
     ((-25.7, 33.6), (-46.8, 36), 1.72, 5.9)],
    [((-23.6, 31.5), (-46.8, 36), .85, 5.9), ((-23.2, 27), (-48, 28.6), .8, 5.9),
     ((-22.4, 22), (-48.6, 21.6), .8, 5.9), ((-21.2, 18), (-47.9, 15.4), .8, 5.9),
     ((-19.8, 14.9), (-45.8, 8.2), .8, 5.9), ((-17.6, 11.9), (-42.1, 1.4), .8, 5.9),
     ((-15, 9), (-37.9, -5), .8, 5.9), ((-12, 6.9), (-32.1, -11.4), .8, 5.9),
     ((-9, 5.3), (-25.7, -16.1), .8, 5.9), ((-6.2, 4.3), (-19.3, -19.3), .8, 5.9),
     ((-3.2, 3.9), (-12.9, -21.4), .8, 5.9), ((0, 3.8), (-5.7, -22.4), .8, 5.9),
     ((4.2, 2.6), (3, -22.2), .85, 5.8), ((5.4, 1.6), (11, -20.7), .9, 5.8)],
    [((5.4, -.4), (11, -20.7), 1.72, 5.8), ((16.5, 3.3), (22, -17.8), 1.72, 5.8),
     ((27.9, 7.1), (32.6, -13), 1.72, 5.7)],
    [((28.2, 9.4), (32.6, -13), .9, 5.7), ((36, 14.6), (41, -8.8), .75, 5.1),
     ((46.5, 17.8), (52, -5.5), .75, 5.1), ((57, 19.2), (62.5, -2.2), .8, 4.9),
     ((65, 19.2), (70, .1), .95, 4.9)],
]
FENCE = [(-5.7, 122.4), (-.8, 123.6), (5.8, 125.7), (15.3, 127.5), (25.2, 128.6), (35.6, 128.8),
         (45.7, 127.3), (56, 124.8), (66.1, 121.3), (75.7, 116.4), (83.6, 109.1), (90.9, 101.2),
         (94.9, 91), (98, 80.7), (100.4, 70.6), (102.8, 60.9), (105.3, 51.4), (102, 40.8),
         (99.2, 31.3), (96, 20.8)]
# The wall on the home side of the field, first base round to left field.
APRON = [(92, 19.4), (57, 19.2), (50, 19), (46.9, 17.9), (37.5, 15.1), (29.5, 11.9), (28, 9.6), (5.4, 2),
         (3, 3.4), (0, 3.8), (-6.2, 4.3), (-12, 6.9), (-17.6, 11.9), (-21.2, 18), (-22.4, 22),
         (-23.2, 27), (-24.2, 32.4), (-15.2, 55), (-12.3, 55), (-9.3, 63.2), (-5.9, 72.5), (-5.8, 103)]


def ring_arc(x, y, r, a, b, n):
    return [(x+r*cos(radians(a+(b-a)*i/n)), y+r*sin(radians(a+(b-a)*i/n))) for i in range(n+1)]


def solid(m, ring, z, top, tint, cap=None, roof=None, bottom=False):
    """A prism whose walls face out whichever way its plan was walked."""
    if sum(a[0]*b[1]-b[0]*a[1] for a, b in edges(ring)) < 0:
        ring = ring[::-1]
        roof = roof and roof[::-1]
    m.prism(ring, z, top, tint, cap, roof, bottom)


def strip(m, path, z, top, tint, cap=None, width=.35):
    """A low freestanding wall along an open line."""
    for a, b in zip(path, path[1:]):
        w = m.wall(a, b)
        m.box(*w.xy(w.length/2), z, w.length+width*.6, width, top-z, tint, w.angle, cap, bottom=False)


def field(m):
    n = 1 if m.detail else 2
    lawn = turf("4f8640")
    soil = clay("b0714b")
    with m.drape():
        m.cap(APRON+FENCE, .1, soil)
        # Outfield edge follows a warning track about 4.8 m wide.
        rim = []
        for x, y in FENCE[1:-1]:
            d = hypot(x-HOME[0], y-HOME[1])
            rim.append((x+(HOME[0]-x)*4.8/d, y+(HOME[1]-y)*4.8/d))
        rim[0] = (-1.7, 118.6)
        grass = [(91.5, 23.2), (70, 23.2), (51, 23), (40, 19.7), (25, 15), (11, 11), (3, 8.7), (-5, 8.6),
                 (-10.3, 11), (-15, 16), (-17.6, 23), (-17.2, 30), (-14, 38), (-10.5, 50),
                 (-6, 60), (-2, 70)] + rim
        m.cap(grass, .17, lawn)
        # Alternate mowing bands across the outfield.
        for i in range(0, 12, 2):
            x = -1+7.6*i
            top = min(y for a, b in zip(rim, rim[1:]) for y in (a[1], b[1])
                      if min(a[0], b[0])-1 <= x+7.6 and max(a[0], b[0])+1 >= x)-.6
            foot = 66.5 if x < 40 else 24.5
            m.cap([(x, foot), (x+7.6, foot), (x+7.6, top), (x, top)], .23, turf("5b9348"))
        dirt = [(-4.6, 20.4), (34.7, 20.4)]+ring_arc(*MOUND, 29, -31, 120, 24//n)+[(-4.6, 60.6)]
        m.cap(dirt, .29, soil)
        infield = [(1, 23.3), (18.8, 23.3), (18.8, 26.6), (22, 28.4), (23, 31), (23, 42.6), (20.6, 48.6),
                   (18, 49), (3.4, 48.6), (1.4, 46.4), (-2.1, 46), (-2.1, 26.4)]
        m.cap(infield, .35, turf("56903f"))
        m.cap(circle(*HOME, 4.1, 24//n), .41, soil)
        m.cap(circle(*MOUND, 2.75, 20//n), .41, clay("bd7f58"))
        chalk = "f7f3e6"
        for x, y in ((HOME[0]+BASE, HOME[1]), (HOME[0], HOME[1]+BASE), (HOME[0]+BASE, HOME[1]+BASE)):
            m.cap(rectangle(x, y, .8, .8), .47, chalk)
        m.cap(rectangle(HOME[0], HOME[1], .8, .8, pi/4), .47, chalk)
        m.cap(rectangle(45.8, HOME[1]-.1, 94, .24), .47, chalk)
        m.cap(rectangle(HOME[0]-.1, 73.5, .24, 98), .47, chalk)
        # Lawn seating beyond first base and round to right centre.
        m.cap([(71.2, 2.2), (92, 8.5), (106, 17), (116, 33), (118, 58), (113, 78), (103, 92), (97.5, 91),
               (100.3, 80.5), (106.5, 79.3), (112.6, 51), (104.2, 20.5), (96, 18.6), (67, 18.4)],
              .12, "8ab566")
        # Bullpens sit at field level behind the right-field wall.
        m.cap([(100.6, 71.5), (105.4, 51.4), (99.6, 31), (96.6, 21.4), (103.6, 21.6), (112, 51), (106, 78.4),
               (99.2, 78.4)], .12, lawn)
        # Fan court beside the scoreboard.
        m.cap([(-21, 109.5), (-6.4, 105), (-6.4, 121), (-7.2, 137), (-20, 134), (-31, 122)], .12, "b9b2a4")


def walls(m):
    pad = "2f5f50"
    strip(m, FENCE[:12], -.2, 2.42, pad, "e2c45d")
    strip(m, FENCE[11:14], -.2, 3.35, pad, "d8d3c4")
    strip(m, FENCE[13:], -.2, 1.5, pad, "e2c45d")
    strip(m, [(-5.8, 103), (-5.7, 122.4)], 0, 2.9, pad, "d8d3c4")
    strip(m, [(99.2, 78.6), (106.2, 78.6), (112.3, 51), (104, 21.2), (96.4, 20.6)], -.2, 3.5, "56675b", STEP)
    for x, y, a in ((103.1, 74.6, -.22), (107.6, 53.6, -.22), (107, 48, .27), (102, 24.6, .27)):
        m.box(x, y, 2.5, 5, 4.2, .22, "ece9df", a)
        if m.detail:
            for s in (-2, 2):
                m.box(x+s*cos(a), y+s*sin(a), 0, .2, .2, 2.5, STEEL, a, top=False, bottom=False)
    strip(m, APRON[0:6], -.1, 1.3, pad)
    strip(m, APRON[8:17], -.1, 1.3, pad)
    strip(m, APRON[18:], -.1, 1.35, pad)
    for x, y in ((-.8, 123.6), (96, 20.8)):
        m.column(x, y, -.2, .17, 15.5, "f3c43c", 6)
        if m.detail:
            wing = pi/4+(.78 if y > 50 else -.78)
            m.box(x+.45*cos(wing), y+.45*sin(wing), 3.4, .8, .07, 11.6, "e8b93a", wing)
    # Dugouts: a roof slab at the first row, open and dark towards the diamond.
    for a, b, c, d in (((-15.4, 55), (-23.6, 32.4), (-25.7, 33.6), (-17.9, 55)),
                       ((5.4, 2), (27.9, 9.5), (27.9, 7.1), (5.4, -.4))):
        slab = [a, b, c, d]
        if a[0] > 0:
            slab = slab[::-1]
        solid(m, slab, .2, 1.32, "26332f", cap=False)
        solid(m, slab, 1.32, 1.68, "cfc9ba")


def sections(block):
    """Add an aisle halfway along any section with more than 10 m of rear edge."""
    out = [block[0]]
    for last, nxt in zip(block, block[1:]):
        if hypot(nxt[1][0]-last[1][0], nxt[1][1]-last[1][1]) > 10:
            out.append((along(last[0], nxt[0], .5), along(last[1], nxt[1], .5),
                        (last[2]+nxt[2])/2, (last[3]+nxt[3])/2))
        out.append(nxt)
    return out


def bowl(m):
    for block in BOWL:
        block = sections(block)
        # Concrete apron over the survey terrain in front of the first rows.
        with m.drape():
            for (a, d, *_), (b, c, *_) in zip(block, block[1:]):
                m.cap([along(a, d, -.07), along(b, c, -.07), along(b, c, .16), along(a, d, .16)], .07, "a9a597")
        block = [(a, d, max(za, 1.05), zd) for a, d, za, zd in block]
        for k, ((a, d, za, zd), (b, c, zb, zc)) in enumerate(zip(block, block[1:])):
            depth = hypot(d[0]-a[0], d[1]-a[1])
            rows = max(5, round(depth/1.35)) if m.detail else 1
            for i in range(rows):
                s, t = i/rows, (i+1)/rows
                p, q, u, v = along(a, d, s), along(b, c, s), along(a, d, t), along(b, c, t)
                zp, zq, zu, zv = za+(zd-za)*s, zb+(zc-zb)*s, za+(zd-za)*t, zb+(zc-zb)*t
                if m.detail:
                    m.quad((*p, zp), (*q, zq), (*q, zv), (*p, zu), "a9a597")
                    m.quad((*p, zu), (*q, zv), (*v, zv), (*u, zu), CHAIRS)
                else:
                    m.quad((*p, zp), (*q, zq), (*v, zv), (*u, zu), CHAIRS)
            m.quad((*a, -.1), (*b, -.1), (*b, zb), (*a, za), "a9a597")
            if k == 0:
                m.quad((*d, .5), (*a, -.1), (*a, za), (*d, zd), PLAIN)
            if k == len(block)-2:
                m.quad((*b, -.1), (*c, .5), (*c, zc), (*b, zb), PLAIN)
            p, u, zp, zu = a, d, za, zd
            n = atan2(u[1]-p[1], u[0]-p[0])+pi/2
            dx, dy, up = .55*cos(n), .55*sin(n), ((zu-zp)/max(5, rows-4) if m.detail else 0)+.09
            m.quad((p[0]+dx, p[1]+dy, zp+up), (p[0]-dx, p[1]-dy, zp+up),
                   (u[0]-dx, u[1]-dy, zu+up), (u[0]+dx, u[1]+dy, zu+up), STEP)


def parapet(m, path, z, top, tint=PLAIN, width=.4):
    strip(m, path, z, top, tint, width=width)


def club(m):
    """The curved suite level floats above an open concourse."""
    deck = "bcb5a6"
    # Concourse slab: bowl edge out to the rear walls, with the entry plaza.
    rear = [(-14.5, 106.5), (-36, 115), (-45.2, 100.6), (-54, 101), (-74.3, 38), (-73, 20), (-79.8, 3),
            (-81, -3), (-70.4, -13.6), (-75, -20.4), (-67, -30.2), (-60, -31), (-47, -38), (-31.8, -46.4),
            (-21.6, -46), (0, -47), (19.3, -47), (43, -40.4), (62, -31), (88, -22.2), (86.2, -14.6),
            (77, -12), (74.8, -1)]
    bowl_edge = [q[1] for block in BOWL[::-1] for q in block[::-1]]
    edge = [q for i, q in enumerate(bowl_edge) if not i or q != bowl_edge[i-1]][:-1]
    solid(m, rear+edge, 3, 6.9, TAN, cap=deck)
    # Ground storey, set back behind the open concourse.
    back = [along(a, b, .42) for a, b in zip(INNER[7:19], COURT)]
    core = back+COURT[::-1]
    solid(m, core, 6.9, 11, PLAIN, cap=False)
    # Suite band.
    south = INNER[7:]+TERRACE[::-1]+COURT[::-1]
    solid(m, south, 11, 16.15, CREAM, cap=ROOF, bottom=True)
    west = WEST+NORTH[:1]+INNER[1:8]+COURT[:1]
    solid(m, west, 11, 16.25, CREAM, cap=ROOF, bottom=True)
    # West wing's masonry base stops before the arc of the concourse.
    base = WEST+[(-41, 88.5), (-44.6, 76), (-54, 52), (-59.5, 30), (-59.5, 16)]
    solid(m, base[::-1], 3.5, 11, TAN, cap=False)
    solid(m, NORTH[::-1], 11, 16.9, CREAM, cap=ROOF, bottom=True)
    solid(m, [(-49.3, 84), (-36, 115), (-26.6, 110.6), (-40, 80)][::-1], 3.5, 11, TAN, cap=False)
    solid(m, [(41.6, -35.4), (38.6, -25.4), (17, -31.4), (17.9, -42.1)], 6.5, 11, TAN, cap=False)
    # Continuous parapets are the strongest line on the skyline.
    parapet(m, INNER, 16.1, 17.2)
    parapet(m, COURT+TERRACE+[(31.1, -15)], 16.1, 17.2)
    parapet(m, WEST[:5], 16.2, 17.1)
    parapet(m, WEST[6:]+NORTH[:1], 16.2, 17.1)
    parapet(m, NORTH[:4], 16.85, 17.9)
    # Suite fronts, piers and columns along the bowl.
    lamp = 0
    for a, b in zip(INNER[::-1], INNER[-2::-1]):
        w = m.wall(a, b)
        if m.detail:
            w.box(w.length/2, 11, w.length, .5, 1.25, PLAIN, .25)
        w.panel(w.length/2, 12.5, w.length-.5, 2.35, DARK, .06)
        n = max(2, round(w.length/3.6))
        for i in range(n):
            s = w.length*(i+.5)/n
            lamp += 1
            if lamp % 5 in (1, 3):
                w.panel(s, 12.7, w.length/n*.62, 1.75, window("e9c88e"), .1)
            if m.detail:
                w.box(w.length*i/n, 12.25, .42, .5, 2.7, PLAIN, .25)
        x, y = w.xy(.3, -1.3)
        lone = not m.detail and lamp % 2
        if not lone:
            m.column(x, y, 5.9, .42, 5.1, PLAIN, 8 if m.detail else 4, cap=False)
        if m.detail:
            w.box(w.length/2, 14.95, w.length, 1.1, .22, "cfc6b2", .5)
            m.light(*w.xy(w.length/2, -3), 10.3, 9, "ffd9a0", True)
    for a, b in zip(back[1:], back[:-1]):
        w = m.wall(a, b)
        w.panel(w.length/2, 7, w.length*.72, 2.7, DARK, .06)
        if m.detail:
            w.panel(w.length*.32, 7.6, w.length*.2, 1.5, window("f1c988"), .1)


def frontage(m):
    """Street elevations: tan masonry, pale upper storey and punched windows."""
    street = WEST[8:]+NORTH[:2]
    k = 0
    for a, b in zip(street, street[1:]):
        w = m.wall(b, a) if (b[0]-a[0])*(-20-a[1])-(b[1]-a[1])*(-20-a[0]) < 0 else m.wall(a, b)
        # Outward is away from the diamond.
        x, y = w.xy(w.length/2, 1)
        cx, cy = w.xy(w.length/2, -1)
        if hypot(x-20, y-50) < hypot(cx-20, cy-50):
            w = m.wall(w.b, w.a)
        if m.detail:
            w.box(w.length/2, 10.8, w.length, .3, .35, STONE, .12)
        n = max(1, round(w.length/4.6))
        for i in range(n):
            k += 1
            s = w.length*(i+.5)/n
            bright = k % 7 in (2, 5)
            if m.detail or bright:
                w.panel(s, 12.4, 1.9, 1.7, window("e6bd7d") if bright else DARK, .08)
            if m.detail:
                w.box(s, 12.22, 2.3, .2, .16, PLAIN, .1)
    # A lower service range runs along the west side.
    annex = [(-53, 101), (-74.3, 38), (-69.2, 38), (-56, 78), (-52.6, 88), (-45.2, 100)]
    solid(m, annex, 3, 11.85, TAN, cap="aaa598")
    if m.detail:
        w = m.wall(annex[0], annex[1])
        for i in range(12):
            s = w.length*(i+.5)/12
            w.box(s-w.length/24, 3, .7, .4, 8.9, STONE, .15)
            w.panel(s, 6.3, 2.4, 2.8, window("dcae70") if i in (2, 7, 8) else DARK, .08)
        w.box(w.length/2, 11.5, w.length, .5, .6, PLAIN, .12)
    # Concession and service pavilions along Ballpark Drive.
    for ring, top in (([(-21.4, -44.5), (-10, -45.7), (0, -46), (17.4, -43.6), (15, -35.8), (0, -37),
                        (-10, -36.4), (-19.3, -35)], 11.8),
                      ([(42.5, -35.7), (57.5, -31.4), (56, -23.9), (40.4, -28.6)], 11.8),
                      ([(62.1, -30.4), (87.5, -21.8), (85.7, -15), (60, -22.9)], 11.8)):
        solid(m, ring, 3.5, top, TAN, cap=ROOF)
        parapet(m, ring+ring[:1], top, 12.75, PLAIN, .35)
        for a, b in edges(ring):
            if b[0]-a[0] < 7:
                continue
            w = m.wall(a, b)
            n = max(1, round(w.length/5))
            for i in range(n):
                k += 1
                s = w.length*(i+.5)/n
                if m.detail:
                    w.box(w.length*i/n+.3, 4, .75, .35, 7.9, STONE, .14)
                if m.detail or k % 5 == 1:
                    w.panel(s, 7.7, 2.2, 2.3, window("e2b679") if k % 5 == 1 else DARK, .07)
    # Metal awning below the terrace suites.
    lo, hi = [(19.3, -46.4), (42.7, -39.9)], [(18, -42.2), (41.6, -35.5)]
    m.quad((*lo[0], 10.35), (*lo[1], 10.35), (*hi[1], 11.4), (*hi[0], 11.4), SEAM)
    m.quad((*lo[0], 10.05), (*lo[1], 10.05), (*lo[1], 10.35), (*lo[0], 10.35), GREEN)
    if m.detail:
        for i in range(6):
            x, y = along(lo[0], lo[1], .02+i*.192)
            m.column(x, y, 5, .2, 5.2, GREEN, 6, cap=False)


def party_deck(m):
    """Right-field terrace: raked upper seats under a long ridged metal roof."""
    a, b = (32.9, -16.4), (74.6, -3.6)
    long = hypot(b[0]-a[0], b[1]-a[1])
    ux, uy = (b[0]-a[0])/long, (b[1]-a[1])/long

    def p(s, t, z):  # t runs back from the field
        return (a[0]+ux*s+uy*t, a[1]+uy*s-ux*t, z)

    # Upper seats step from 9.5 to 11 m.
    front, rear = -4.6, 0
    m.quad(p(0, front, 7.9), p(long, front, 7.9), p(long, front, 9.9), p(0, front, 9.9), CREAM)
    n = 4 if m.detail else 1
    for i in range(n):
        s, t = front+(rear-front)*i/n, front+(rear-front)*(i+1)/n
        z, top = 9.4+1.5*i/n, 9.4+1.5*(i+1)/n
        if m.detail:
            m.quad(p(0, s, z), p(long, s, z), p(long, s, top), p(0, s, top), "a9a597")
        m.quad(p(0, s, top), p(long, s, top), p(long, t, top), p(0, t, top), CHAIRS)
    m.quad(p(0, 0, 10.9), p(long, 0, 10.9), p(long, 8.6, 10.9), p(0, 8.6, 10.9), "b4ad9f")
    m.quad(p(0, 8.6, 7.9), p(0, front, 7.9), p(long, front, 7.9), p(long, 8.6, 7.9), PLAIN)
    for s in (0, long):
        q = [p(s, front, 7.9), p(s, 8.6, 7.9), p(s, 8.6, 10.9), p(s, 0, 10.9), p(s, front, 9.5)]
        q = q if s else q[::-1]
        for i in range(1, 4):
            m.tri(q[0], q[i], q[i+1], PLAIN)
    m.quad(p(long, 8.6, 6.9), p(0, 8.6, 6.9), p(0, 8.6, 13.9), p(long, 8.6, 13.9), PLAIN)
    # Roof with eaves at 14.8 and 14.1 m and its ridge at 16.05 m.
    e, r, g = -.2, 4, 9.2
    m.quad(p(-.4, e, 14.85), p(long+.5, e, 14.85), p(long+.5, r, 16.05), p(-.4, r, 16.05), SEAM)
    m.quad(p(-.4, r, 16.05), p(long+.5, r, 16.05), p(long+.5, g, 14.15), p(-.4, g, 14.15), SEAM)
    m.quad(p(-.4, g, 13.95), p(long+.5, g, 13.95), p(long+.5, e, 14.6), p(-.4, e, 14.6), "8b9690")
    m.quad(p(-.4, e, 14.5), p(long+.5, e, 14.5), p(long+.5, e, 14.87), p(-.4, e, 14.87), GREEN)
    m.quad(p(long+.5, g, 13.8), p(-.4, g, 13.8), p(-.4, g, 14.17), p(long+.5, g, 14.17), GREEN)
    m.tri(p(long+.5, e, 14.6), p(long+.5, g, 13.9), p(long+.5, r, 16.05), GREEN)
    m.tri(p(-.4, g, 13.9), p(-.4, e, 14.6), p(-.4, r, 16.05), GREEN)
    posts = 8 if m.detail else 5
    for i in range(posts):
        s = 1+(long-2)*i/(posts-1)
        m.beam(p(s, .2, 10.9), p(s, .2, 14.7), .14, GREEN, 4)
        if m.detail:
            m.beam(p(s, front+.4, 5), p(s, front+.4, 7.9), .24, PLAIN, 6)
            m.wire(p(s, .2, 13.5), p(s, 1.7, 15), .06, GREEN)
    if m.detail:
        for z in (10.4, 10.9):
            m.wire(p(0, front, z), p(long, front, z), .04, STEEL)
        for i in range(5):
            m.light(*p(4+i*8.8, 3, 14), 10, "ffd9a0", True)


def entry(m):
    """Clock tower, blank arched sign frame, gate piers and the corner shop."""
    x, y = -63.4, -26.25
    m.box(x, y, 4, 6.9, 6.9, 14.5, TAN, top=ROOF)
    for s in (-1, 1):
        m.box(x+s*3.1, y, 4, .95, 7.2, 14.5, STONE)
    m.box(x, y, 18.3, 7.2, 7.2, .4, STONE)
    for z in (18.8, 21.5, 24.1):
        for (a, b) in edges(rectangle(x, y, 6.5, 6.5)):
            m.beam((*a, z), (*b, z), .13, GREEN, 4)
    n = 4 if m.detail else 1
    for (a, b) in edges(rectangle(x, y, 6.5, 6.5)):
        m.beam((*a, 18.6), (*a, 24.3), .22, GREEN, 4)
        for i in range(1, n):
            q = along(a, b, i/n)
            m.wire((*q, 18.7), (*q, 24.1), .07, GREEN)
        if m.detail:
            for z in (20.2, 22.8):
                m.wire((*a, z), (*b, z), .07, GREEN)
    # Clock faces look out to the two streets.
    for a, b in (e for i, e in enumerate(edges(rectangle(x, y, 6.9, 6.9))) if i in (0, 3)):
        w = m.wall(a, b)
        if m.detail:
            w.clock(w.length/2, 19.6, 1.05, .1)
            for s in (-1.1, 1.1):
                w.panel(w.length/2+s, 12.4, 1.2, 2.2, window("e9c88e") if s > 0 else DARK, .08)
        else:
            w.panel(w.length/2, 18.7, 1.8, 1.8, lit("fff2d0"), .1)
    m.light(x, y, 21, 13, "ffdca8", True)
    # Shop with a hipped green roof.
    base = [(-45.3, -36.8), (-32.1, -44.8), (-25.4, -31.3), (-38.4, -24.8)]
    cx, cy = -35.3, -34.6
    solid(m, base, 5.5, 11.4, CREAM, cap=False)
    eave = [(cx+(p-cx)*1.08, cy+(q-cy)*1.08) for p, q in base]
    top = [(cx+(p-cx)*.2, cy+(q-cy)*.2) for p, q in base]
    solid(m, eave, 11.25, 11.6, GREEN, cap=False, bottom=True)
    solid(m, eave, 11.6, 14, SEAM, roof=top, cap="59645f")
    for j, (a, b) in enumerate(edges(base)):
        w = m.wall(a, b)
        for i in range(3):
            s = w.length*(i+.5)/3
            tint = window("f0cd92") if (i+j) % 3 == 0 else DARK
            if m.detail:
                w.arch(s, 7, 2.9, 3.5, tint, .08, 6)
                w.panel(s, 7, .1, 3.1, PLAIN, .13)
            else:
                w.panel(s, 7, 2.9, 3.2, tint, .08)
        if m.detail:
            w.box(w.length/2, 5.5, w.length+.3, .3, 1.1, STONE, .12)
    # Piers carry an open arched truss. The sign itself stays blank.
    arc = [(-55.6, -24.6), (-50.6, -29.3), (-45.4, -34.6), (-38.8, -39.4), (-31.4, -43), (-26, -45.2),
           (-20.8, -46.9), (-14.2, -48.2), (-7.9, -48.9)]
    for q in arc:
        m.beam((*q, 13.4), (*q, 16.6), .11, GREEN, 4 if m.detail else 3)
    for a, b in zip(arc, arc[1:]):
        for z in (14.1, 16.6):
            m.beam((*a, z), (*b, z), .12, GREEN, 4 if m.detail else 3)
        if m.detail:
            c = along(a, b, .5)
            m.wire((*a, 14.1), (*c, 16.6), .06, GREEN)
            m.wire((*c, 16.6), (*b, 14.1), .06, GREEN)
            m.wire((*a, 15.35), (*b, 15.35), .05, GREEN)
    for i in (0, 2, 4, 6, 8):
        a = atan2(arc[min(8, i+1)][1]-arc[max(0, i-1)][1], arc[min(8, i+1)][0]-arc[max(0, i-1)][0])
        m.box(*arc[i], 5, 1.9, 1.9, 8.5, STONE, a, top="a9a59b")
    # Curved canopy over the gate between the tower and shop.
    a, b = arc[0], arc[2]
    d = hypot(b[0]-a[0], b[1]-a[1])
    nx, ny = (b[1]-a[1])/d, -(b[0]-a[0])/d
    n = 8 if m.detail else 4
    for i in range(n):
        s, t = i/n, (i+1)/n
        p, q = along(a, b, s), along(a, b, t)
        zp, zq = 11.3+1.9*sin(pi*s), 11.3+1.9*sin(pi*t)
        f = [(p[0]+nx*2.4, p[1]+ny*2.4, zp), (q[0]+nx*2.4, q[1]+ny*2.4, zq),
             (q[0]-nx*2.4, q[1]-ny*2.4, zq), (p[0]-nx*2.4, p[1]-ny*2.4, zp)]
        m.quad(*f, SEAM)
        m.quad(*[(u, v, z-.3) for u, v, z in f[::-1]], PLAIN)
        for g, h in ((0, 1), (2, 3)):
            u, v = f[g], f[h]
            m.quad((*u[:2], u[2]-.3), (*v[:2], v[2]-.3), v, u, GREEN)
    if m.detail:
        for i in range(1, 16):  # gate pickets
            q = along(a, b, i/16)
            m.wire((*q, 6.8), (*q, 9.3), .05, "27302e")
        m.wire((*a, 9.3), (*b, 9.3), .06, "27302e")
        w = m.wall(arc[6], arc[8])
        for i in range(1, 12):
            m.wire(w.pt(w.length*i/12, 6.8), w.pt(w.length*i/12, 9.3), .05, "27302e")
    m.light(-50.5, -29.5, 10.4, 13, "ffcf91", True)
    m.light(-26, -45, 13, 10, "ffcf91")
    # Covered footbridge across the entry court.
    solid(m, [(-61.2, -5.3), (-54, -.9), (-52.6, -3.4), (-59.4, -7.6)], 11, 14.65, SEAM, bottom=True)


def outfield(m):
    # Clubhouse and batting building behind the left-field wall.
    solid(m, [(26.4, 132.2), (61.6, 132.2), (61.6, 157.2), (50.5, 157.2), (50.5, 159.6), (26.4, 159.6)],
            -.3, 5.35, TAN, cap=ROOF)
    parapet(m, [(26.4, 132.2), (61.6, 132.2), (61.6, 157.2), (50.5, 157.2), (50.5, 159.6), (26.4, 159.6),
                (26.4, 132.2)], 5.3, 6.55, PLAIN)
    lean = [(18.6, 132.2), (26.4, 132.2), (26.4, 159.4), (18.6, 159.4)]
    for i, (a, b) in enumerate(edges(lean)):
        za, zb = ((4.7, 6), (6, 6), (6, 4.7), (4.7, 4.7))[i]
        m.quad((*a, -.3), (*b, -.3), (*b, zb), (*a, za), TAN)
    m.quad((*lean[0], 4.7), (*lean[1], 6), (*lean[2], 6), (*lean[3], 4.7), SEAM)
    m.box(40.5, 146, 5.3, 9.5, 5.5, .9, "aeb4b2")
    two = [(66.3, 128.6), (78, 116.3), (92, 135), (83.3, 143.7)]
    solid(m, two, -.3, 5, TAN, cap=ROOF)
    parapet(m, two+two[:1], 5, 6.2, PLAIN)
    for a, b in ((two[0], two[1]), ((26.4, 132.2), (61.6, 132.2))):
        w = m.wall(a, b)
        n = round(w.length/5)
        for i in range(n):
            lamp = i % 4 == 1
            if m.detail or lamp:
                w.panel(w.length*(i+.5)/n, 2.7, 3.2, 1.8, window("e4bb80") if lamp else DARK, .08)
    # Solar arrays, drawn as plain dark rows.
    solar = glass("26384a")
    for x, w0 in ((31.5, 7.5), (54, 11)):
        for j in range(6 if m.detail else 1):
            if m.detail:
                m.box(x, 135.6+j*3.7, 5.55, w0, 2.3, .16, solar, bottom=False)
            else:
                m.box(x, 144.8, 5.55, w0, 20.6, .16, solar, bottom=False)
    a = atan2(116.3-128.6, 78-66.3)
    for j in range(5 if m.detail else 1):
        d = 5+j*3.2 if m.detail else 11.4
        m.box(72.1-d*sin(a)+0, 122.5+d*cos(a), 5.15, 10.5, 2 if m.detail else 14.8, .16, solar, a, bottom=False)
    # Shade frame over the left-field court.
    for x in (-3, 6.8, 16.6):
        for y in (143.6, 152):
            m.box(x, y, 1, .3, .3, 6.7, GREEN, top=False, bottom=False)
    m.box(6.8, 147.8, 7.6, 20.4, 9.2, .2, metal("3d7a69"))
    # Tensile tent on the terrace, eave near 9 m and crown near 11.
    tent = [(-21.5, 109.6), (-10.8, 111.8), (-7, 121.4), (-11.4, 130.4), (-18, 128), (-25, 118)]
    crown = [(-15.8+(x+15.8)*.24, 120+(y-120)*.36) for x, y in tent]
    solid(m, tent, 8.3, 11.1, "f1f0ea", roof=crown)
    m.cap(tent[::-1], 8.28, "d6d5ce")
    for x, y in tent:
        m.beam((x, y, 3.5), (x, y, 8.4), .12, STEEL, 4)


def scoreboard(m):
    a, b = (95.9, 129.2), (109.3, 117.9)
    w = m.wall(a, b)
    n = w.length
    frame = metal("35564e")
    for s in (.6, n-.6):
        w.box(s, -.5, .9, 1.6, 34.1, frame)
    w.box(n/2, 2.9, n+4.4, 1.3, 5.7, "26312f")
    w.panel(n/2, 3.5, n+3.2, 4.5, display("39464b"), .72)
    w.box(n/2, 9.4, n-2, 1.3, 21.6, "26312f")
    w.panel(n/2, 10.1, n-3, 20.2, display("48626e"), .72)
    w.box(n/2, 31, n-1.6, 1.2, 2.6, frame)
    # A plain rounded crest in place of the club mascot.
    for s, h in ((3.4, 34.3), (1.7, 35.2)):
        w.box(n/2, 33.6, s*2, .8, h-33.6, "7f9690")
    if m.detail:
        for j in range(8):
            z = 1+j*4
            for s in (.6, n-.6):
                e = -4
                m.wire(w.pt(s, z, 0), w.pt(s, z+4 if z < 29 else 33, e), .07, GREEN)
        for s in (.6, n-.6):
            m.beam(w.pt(s, 0, -4), w.pt(s, 33, -4), .2, frame, 4)
            for z in (9, 17, 25, 33):
                m.beam(w.pt(s, z, 0), w.pt(s, z, -4), .12, frame, 4)
    m.light(*w.xy(n/2, 3), 18, 24, "bcd8e8")


def billboard(m):
    """Curved roof board, blank, behind third base."""
    path = [(-56.4, 17), (-56.6, 25), (-56, 32), (-54.7, 39), (-52.8, 46), (-50, 54)]
    face = "9d2f37"
    for a, b in zip(path, path[1:]):
        w = m.wall(b, a)
        # Face the field to the east.
        if w.xy(0, 1)[0] < w.xy(0, 0)[0]:
            w = m.wall(a, b)
        w.box(w.length/2, 19.3, w.length+.05, .4, 7.05, face)
        w.box(w.length/2, 19.1, w.length, .9, .2, STEEL)
        n = 2 if m.detail else 1
        for i in range(n):
            s = w.length*(i+.5)/n
            m.beam(w.pt(s, 16.2, -.3), w.pt(s, 26, -.3), .14, STEEL, 4 if m.detail else 3)
            if m.detail:
                m.beam(w.pt(s, 16.2, -3.4), w.pt(s, 24.6, -.3), .11, STEEL, 4 if m.detail else 3)
        if m.detail:
            for s in (.25, .75):
                m.box(*w.xy(w.length*s, 1.1), 19.2, .5, .3, .25, lit("fff0cf"), w.angle)
    m.light(-53, 36, 20.5, 18, "ffe2b8")


# x, y of each pole, terrain below, surveyed top, heading of the lamp rack.
MASTS = [(2.9, -47.2, 6, 47.8, -8, 7.2), (-33.6, 117, 4, 44.3, 66, 5), (62.6, 145.5, 0, 37.5, -24, 5),
         (122.7, 82.6, 4, 35.5, -68, 5), (-71, 32.7, 4.6, 44.7, 102, 7.2), (89.5, -12, 6, 43.4, 28, 5.6)]


def masts(m):
    for x, y, ground, top, heading, tall in MASTS:
        a = radians(heading)
        m.column(x, y, ground-1.4, .55, top-ground+.8, STEEL, 10 if m.detail else 5, upper=.24)
        if (cos(a)*(40-y)-sin(a)*(50-x)) < 0:
            side = -1
        else:
            side = 1
        fx, fy = -sin(a)*side*.55, cos(a)*side*.55
        step = 1.15 if m.detail else 2.3
        for i in range(round(tall/step)):
            z = top-.72-i*step
            m.box(x+fx, y+fy, z, 5.1, .4, .72, "6c7678", a, bottom=False)
            # Separate lamps up close, one luminous bar per rack at a distance.
            count = 6 if m.detail else 1
            for j in range(count):
                s, half = (j-(count-1)/2)*.85, .29 if m.detail else 2.4
                u, v = (s-half, s+half) if side < 0 else (s+half, s-half)
                c, d = x+fx*1.45, y+fy*1.45
                p, q = (c+u*cos(a), d+u*sin(a)), (c+v*cos(a), d+v*sin(a))
                m.quad((*p, z+.08), (*q, z+.08), (*q, z+.64), (*p, z+.64), lit("fff6de"))
        m.light(x+fx*3, y+fy*3, top-tall/2, 26, "fff3d6", True)
    # A small lower rack is mounted on the right-field mast.
    m.box(122.9, 81.2, 20.2, 5.4, .5, 1.5, "6c7678", radians(-68))


def rooftop(m):
    """Solar rows and mechanical units."""
    solar = glass("26384a")
    def rows(x, y, angle, wide, deep, count, z):
        a = radians(angle)
        if not m.detail:
            m.box(x, y, z, wide, deep*count*.9, .14, solar, a, bottom=False)
            return
        for i in range(count):
            t = (i-(count-1)/2)*deep
            m.box(x-t*sin(a), y+t*cos(a), z, wide, deep*.62, .16, solar, a, bottom=False)
    rows(-31.5, 107.5, -25, 14, 2.1, 3, 17.1)
    rows(-42.6, 90, 65, 10, 2, 3, 17.1)
    rows(-49.5, 72.5, -22, 9, 2, 6, 16.45)
    rows(-55, 60, -19, 9, 2, 5, 16.45)
    rows(-70, -4.5, -45, 6, 2, 4, 16.45)
    for i, (a, b) in enumerate(zip(INNER[8:20], COURT[1:]+[(15, -31)])):
        x, y = along(a, b, .62)
        if m.detail or i % 3 == 0:
            m.box(x, y, 16.15, 1.5, 1.2, .8, "b9bdb9", atan2(b[1]-a[1], b[0]-a[0]), bottom=False)
    for x, y in ((25, -30), (33, -28.6), (-3, -41), (9, -40.5), (72, -22.5)):
        z = 16.15 if y > -35 and x < 40 else 11.85
        m.box(x, y, z, 2.4, 1.8, 1, "b9bdb9", .28)


def build(m):
    field(m)
    walls(m)
    bowl(m)
    club(m)
    frontage(m)
    party_deck(m)
    entry(m)
    outfield(m)
    scoreboard(m)
    billboard(m)
    masts(m)
    rooftop(m)
    if m.detail:
        # Wide soft pools keep the diamond readable after dark.
        for x, y, r in ((10, 36, 46), (50, 40, 46), (12, 84, 46), (55, 88, 50)):
            m.light(x, y, 9, r, "e6e9d2")
    else:
        for x, y in ((14, 42), (46, 84)):
            m.light(x, y, 9, 62, "e6e9d2")
    hx, hy = HOME
    m.faces = [tuple((x-hx, y-hy, z) for x, y, z in f[:3])+(f[3],) for f in m.faces]
    m.lights = [(x-hx, y-hy, *rest) for x, y, *rest in m.lights]
    m.wires = [((a[0]-hx, a[1]-hy, a[2]), (b[0]-hx, b[1]-hy, b[2]), r, t) for a, b, r, t in m.wires]
