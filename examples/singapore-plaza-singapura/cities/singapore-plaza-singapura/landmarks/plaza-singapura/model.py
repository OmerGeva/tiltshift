"""Plaza Singapura, 68 Orchard Road, Singapore. The mall without the Atrium offices."""
from math import cos, pi, sin
from art import Model, ashlar, curtain, glass, metal, standing_seam, warm

# Joined outline of three roof polygons, squared to their shared axis.
OUTLINE = [(-19.8, -86.8), (22.4, -86.8), (30.4, -86.8), (30.4, 9.4), (24, 9.4), (24, 53),
           (39.8, 53), (39.8, 70.1), (22.6, 70.1), (22.6, 81.6), (.7, 81.6), (.7, 93),
           (-13.8, 93), (-13.8, 98.5), (-26, 98.5), (-26, 53.2), (-19.8, 53.2)]

PLACE = dict(name="Plaza Singapura", at=[103.845028, 1.300828], angle=-21.7,
             group="attraction", view=[8, -62, 14, 18.25, 57, -20], detail=70,
             replace=[OUTLINE],
             lot=dict(ground=[(-20.6, -90), (33, -90), (33, 10), (24.6, 10), (24.6, 52.4),
                              (40.4, 52.4), (40.4, 70.7), (23.2, 70.7), (23.2, 82.2), (1.3, 82.2),
                              (1.3, 93.6), (-13.2, 93.6), (-13.2, 99.1), (-26.6, 99.1),
                              (-26.6, 48), (-20.6, 48)], surface="plaza"))

WHITE = metal("f1f0ec")
SOFFIT = metal("cdd1d3")
CREAM = ashlar("dcd6c9")
TRIM = metal("b9b7b0")
BASE = ashlar("b79c8c")
DARK = glass("26343e")
PANE = glass("3f5663")
FRAME = metal("57636a")
ROOF = "b4b5b1"
DECK = "9c9f9e"
SHADE = "4a4e50"
UNIT = metal("9da4a6")
ROOM = warm("8f7b57")
SHOP = warm("a78e65")

ROOF_Z, REAR_Z, WING_Z = 34, 24.6, 15.2
FLOORS = (.35, 7.4, 11.9, 16.4, 20.9, 25.4, 29.9)
FRONT = -86.8

# The white screen over the Orchard Road front, as (along, up) in metres.
# Its edges are drawn freehand to give the character of the interlaced ribbons.
FOOT = [(0, 7), (2.6, 7), (6.2, 12.2), (10, 12.6), (13.4, 7), (16.2, 7), (19.2, 12.4),
        (25, 14.7), (30.2, 13.2), (34, 7), (37.4, 7), (40, 14.6), (42.2, 18.6)]
CREST = [(42.2, 34.4), (38.4, 38), (31, 36.9), (21, 35.4), (10, 35), (0, 34.3)]
EYES = [
    [(14.8, 22.6), (20, 26.2), (27, 27.5), (34, 25.8), (38.7, 21.9), (33, 18.4), (26, 17.3), (19.4, 18.8)],
    [(25.2, 30.2), (32, 33.6), (38.2, 35.4), (40.7, 32.4), (40.6, 27.4), (36.6, 28.4), (31, 30)],
    [(3.6, 24.2), (8, 28.6), (14.4, 31), (21.6, 31), (16.6, 27.4), (12.6, 23.6), (7.4, 21.8)],
    [(5.6, 16), (9, 19.2), (13.2, 20.1), (17.6, 17), (13.4, 15.2), (9, 14.9)],
    [(1, 14.6), (1.1, 19), (2.8, 21), (3.8, 17.4), (2.6, 13.4)],
]


def smooth(points, n, closed=False):
    """Catmull-Rom samples through a few hand-placed points."""
    count = len(points)
    def at(i):
        return points[i % count] if closed else points[max(0, min(count-1, i))]
    out = []
    for i in range(count if closed else count-1):
        p, q, r, s = (at(i+k) for k in (-1, 0, 1, 2))
        for j in range(n):
            t = j/n
            out.append(tuple(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)
                             for a, b, c, d in zip(p, q, r, s)))
    return out if closed else out+[points[-1]]


def screen(m, face):
    n = 4 if m.detail else 2
    foot, crest = smooth(FOOT, n), smooth(CREST, n)
    holes = [smooth(eye, n, True)[::-1] for eye in EYES]
    flat = Model()
    flat.cap(foot+crest, 0, WHITE, holes)
    for a, b, c, _ in flat.faces:
        m.tri(*(face.pt(x, z, 1.3) for x, z, _ in (a, b, c)), WHITE)
    # Deep edges make the ribbons read from the pavement and from above.
    paths = [foot] + (holes if m.detail else holes[:3])
    for path, closed in zip(paths, [False]+[True]*len(EYES)):
        for (a, z), (b, w) in zip(path, path[1:]+(path[:1] if closed else [])):
            m.quad(face.pt(a, z, .1), face.pt(b, w, .1), face.pt(b, w, 1.3), face.pt(a, z, 1.3), SOFFIT)
    for (a, z), (b, w) in zip(crest, crest[1:]):
        m.quad(face.pt(a, z, 1.3), face.pt(b, w, 1.3), face.pt(b, w, -1.6), face.pt(a, z, -1.6), WHITE)
        m.quad(face.pt(a, z, -1.6), face.pt(b, w, -1.6), face.pt(b, ROOF_Z, -1.6), face.pt(a, ROOF_Z, -1.6), SOFFIT)
    # Both returns close the screen where it folds around the corners.
    m.quad(face.pt(42.2, 18.6, 1.3), face.pt(42.2, 18.6, -1.6), face.pt(42.2, 34.4, -1.6), face.pt(42.2, 34.4, 1.3), WHITE)
    m.quad(face.pt(0, 7, -1.6), face.pt(0, 7, 1.3), face.pt(0, 34.3, 1.3), face.pt(0, 34.3, -1.6), WHITE)


def rooms(m, face, bays, floors, height, seed, start=0, end=None, out=.12, share=3):
    """The same occupied bays at both levels. Dark panes stay part of the wall."""
    end = face.length if end is None else end
    step = (end-start)/bays
    for f, z in enumerate(floors):
        for i in range(bays):
            if (i*7+f*5+i*f*3+seed) % 11 < share:
                face.panel(start+step*(i+.5), z+.7, step-.35, height, ROOM, out)


def street_front(m):
    face = m.wall((-19.8, FRONT), (22.4, FRONT))
    rooms(m, face, 14, FLOORS[1:], 2.5, 2, share=4)
    for i in range(12):
        s = 42.2*(i+.5)/12
        face.panel(s, .5, 3.1, 3.9, SHOP if i % 5 in (1, 3) else PANE, .1)
    if m.detail:
        for z in FLOORS[2:]:
            face.box(21.1, z-.25, 42, .22, .5, FRAME, .16)
        for i in range(1, 14):
            face.box(42.2*i/14, 7, .13, .2, 27, FRAME, .16)
    screen(m, face)
    # Continuous white fascia over the shops, rounded into the lower wing.
    edge = [(-19.8, -86.8), (-19.8, -89.1), (24.6, -89.1), (28, -88.6), (30.6, -87.2), (32, -84.6),
            (32, -62.8), (30.4, -62.8), (30.4, -86.8)]
    m.prism(edge, 5.1, 6.6, WHITE, bottom=True)


def lower_wing(m):
    """Three glazed shop floors beside the ribbons, under the curling canopy."""
    ring = [(22.4, -86.8), (30.4, -86.8), (30.4, -62.8), (22.4, -62.8)]
    m.prism(ring, 0, WING_Z, DARK, cap=ROOF)
    for k, (a, b, bays) in enumerate(((ring[0], ring[1], 3), (ring[1], ring[2], 8))):
        face = m.wall(a, b)
        rooms(m, face, bays, (.1, 6.4, 10.6), 2.9, 3+k, share=5)
        if m.detail:
            for i in range(bays+1):
                face.box(face.length*i/bays, .1, .14, .2, WING_Z-.1, FRAME, .1)
            face.box(face.length/2, 10.7, face.length, .24, .4, FRAME, .14)
        face.box(face.length/2, WING_Z-.4, face.length, .4, .8, WHITE, .16)
    n = 14 if m.detail else 7
    inner = smooth([(22.2, -87.9, 25.4), (22.9, -84.6, 21.6), (24.1, -78, 18.6), (25, -70, 17.7), (25, -62.8, 17.5)], n//2)
    outer = smooth([(22.4, -88.1, 26.6), (28.2, -87.4, 21.9), (32.2, -80, 19), (32.6, -71, 17.9), (32.6, -62.8, 17.6)], n//2)
    def shift(p, q, t, dz=0):
        return tuple(a+(b-a)*t+(dz if i == 2 else 0) for i, (a, b) in enumerate(zip(p, q)))
    for i in range(len(inner)-1):
        a, b, c, d = inner[i], outer[i], outer[i+1], inner[i+1]
        for lo, hi, tint in ((0, .2, WHITE), (.2, .74, PANE), (.74, 1, WHITE)):
            p, q, r, s = shift(a, b, lo), shift(a, b, hi), shift(d, c, hi), shift(d, c, lo)
            m.quad(p, q, r, s, tint)
            under = [(*v[:2], v[2]-.7) for v in (s, r, q, p)]
            m.quad(*under, tint if tint is PANE else SOFFIT)
        for p, q in ((b, c), (d, a)):
            m.quad((*p[:2], p[2]-.7), (*q[:2], q[2]-.7), q, p, WHITE)
        if m.detail and i % 2 == 0:
            m.beam(shift(a, b, .2, .06), shift(d, c, .74, .06), .1, WHITE, 4)
            m.beam(shift(a, b, .74, .06), shift(d, c, .2, .06), .1, WHITE, 4)
    for y in (-79, -66):
        m.column(31.2, y, 0, .45, 17.4, WHITE, 10 if m.detail else 6, cap=False)


def main_block(m):
    ring = [(-19.8, -86.8), (22.4, -86.8), (22.4, -62.8), (30.4, -62.8), (30.4, 9.4), (24, 9.4), (24, 34), (-19.8, 34)]
    m.prism([(-19.8, -86.8), (22.4, -86.8), (22.4, -80), (-19.8, -80)], 0, ROOF_Z, DARK, cap=ROOF)
    m.prism([(-19.8, -80), (22.4, -80)]+ring[2:], 0, ROOF_Z, CREAM, cap=ROOF)
    for x in (-19.7, 22.3):
        m.box(x, -82.6, ROOF_Z-.2, .7, 5.2, 1.3, WHITE)
    walls = [m.wall((22.4, -80), (22.4, -62.8)), m.wall(ring[2], ring[3]), m.wall(ring[3], ring[4]), m.wall(ring[4], ring[5]),
             m.wall(ring[5], ring[6]), m.wall(ring[6], ring[7]), m.wall(ring[7], (-19.8, -80))]
    for k, face in enumerate(walls):
        mid, length = face.length/2, face.length
        if k != 5:
            face.box(mid, 0, length, .3, 5.2, BASE, .1)
        face.box(mid, ROOF_Z-.2, length, .7, 1.3, WHITE, -.1)
        if length < 15 or k == 5:
            continue
        # Mostly closed shop walls. Long glazed strips sit in a few recessed groups.
        n = max(2, round(length/19))
        for i in range(n):
            mid, wide = length*(i+.5)/n, length/n-5
            for f, z in enumerate((21.6, 26.2, 30.2)):
                if (i*2+f+k) % 4 == 0:
                    continue
                face.panel(mid, z, wide, 2.2, PANE, .08)
                parts = max(2, round(wide/3.4))
                for j in range(parts):
                    if (j*5+f*7+i*3+k) % 11 < 2:
                        face.panel(mid-wide/2+wide*(j+.5)/parts, z+.12, wide/parts-.3, 1.96, ROOM, .16)
                if m.detail:
                    for j in range(1, parts):
                        face.box(mid-wide/2+wide*j/parts, z, .12, .12, 2.2, FRAME, .16)
                    face.box(mid, z-.3, wide+.5, .5, .3, WHITE, .16)
            if m.detail:
                face.panel(mid, .4, 4.6, 3.8, SHADE, .3)
                for dz in (.9, 1.8, 2.7, 3.6):
                    face.panel(mid, dz, 4.4, .1, FRAME, .34)
        if m.detail:
            for i in range(1, n):
                face.box(length*i/n, 5.2, .9, .5, ROOF_Z-5.4, TRIM, .06)
            for z in (9.7, 14.2, 18.7):
                face.panel(length/2, z, length, .16, TRIM, .06)


def main_roof(m):
    # Glazed vault above the long central hall. Its exact plan is estimated.
    x, w, a, b, n = 3, 8, -48, -12, 10 if m.detail else 6
    m.box(x, (a+b)/2, ROOF_Z, 2*w+1.2, b-a+1.2, .9, WHITE, bottom=False)
    arc = [(x-w*cos(pi*i/n), ROOF_Z+.9+2.7*sin(pi*i/n)) for i in range(n+1)]
    for (p, z), (q, t) in zip(arc, arc[1:]):
        m.quad((p, a, z), (q, a, t), (q, b, t), (p, b, z), curtain("86a7b4"))
    for y, sign in ((a, 1), (b, -1)):
        for (p, z), (q, t) in zip(arc, arc[1:]):
            tri = [(x, y, ROOF_Z+.9), (q, y, t), (p, y, z)]
            m.tri(*(tri if sign > 0 else tri[::-1]), PANE)
    if m.detail:
        for i in range(10):
            y = a+(b-a)*i/9
            for (p, z), (q, t) in zip(arc, arc[1:]):
                m.quad((p, y-.12, z+.08), (q, y-.12, t+.08), (q, y+.12, t+.08), (p, y+.12, z+.08), WHITE)
    for x, y, w, d, h in ((0, -69, 25, 12, 2.4), (-14, -30, 7, 26, 2.8), (22.5, -28, 9, 22, 2.6),
                          (-9, 10, 12, 18, 3), (12, 20, 15, 11, 2.4), (-14, 27, 6, 7, 3.4)):
        m.box(x, y, ROOF_Z, w, d, h, TRIM, top=standing_seam("a6aaa9"), bottom=False)
        if m.detail:
            for side in m.walls([(x-w/2, y-d/2), (x+w/2, y-d/2), (x+w/2, y+d/2), (x-w/2, y+d/2)]):
                for z in (.5, 1.2, 1.9):
                    side.panel(side.length/2, ROOF_Z+z, side.length-.8, .25, SHADE, .05)
    for i in range(5):
        x, y = 6+4.2*i, 4
        m.box(x, y, ROOF_Z, 3.2, 4.4, 2, UNIT, bottom=False)
        if m.detail:
            for dy in (-1.05, 1.05):
                m.column(x, y+dy, ROOF_Z+2, .8, .25, SHADE, 10)
    if m.detail:
        for x in (-16.5, 18.5):
            m.box(x, -58, ROOF_Z, 1, 14, .8, UNIT, bottom=False)
        for i in range(6):
            m.box(-15.5+5.4*i, -53.5, ROOF_Z, 1.8, 1.8, 1.1, UNIT, bottom=False)


def car_park(m):
    ring = [(-19.8, 34), (24, 34)]+OUTLINE[5:]
    m.prism(ring, 0, REAR_Z, SHADE, cap=DECK)
    for k, face in enumerate(m.walls(ring)):
        if k == 0:  # shared with the main block
            continue
        mid, length = face.length/2, face.length
        # Seven open decks behind pale parapets. No glowing floors.
        for f in range(1, 9):
            z = f*3.075-.4
            face.box(mid, z, length+.3, .35, 1.35, CREAM if f < 8 else WHITE, .12)
        if m.detail and length > 8:
            n = max(1, round(length/8))
            for i in range(n+1):
                face.box(.3+(length-.6)*i/n, 0, .55, .3, REAR_Z, TRIM, .02)
        if length > 14:
            for f in (1, 3, 5):
                s = length*((k*3+f*2) % 7+.7)/8
                face.panel(s, f*3.075+1.3, 1.6, .5, ROOM, .05)
    for x, y, w, d, h in ((-15, 42, 8, 6, 4), (32, 61.5, 7, 9, 4), (-20, 88, 7, 8, 3.6)):
        m.box(x, y, REAR_Z, w, d, h, CREAM, top=ROOF, bottom=False)
    for i in range(4):
        m.box(1+5*i, 41, REAR_Z, 3.4, 4.6, 1.9, UNIT, bottom=False)
        if m.detail:
            for dy in (-1.1, 1.1):
                m.column(1+5*i, 41+dy, REAR_Z+1.9, .85, .22, SHADE, 10)
    if m.detail:
        # Broad pour joints keep the large flat roof legible without inventing traffic.
        for y in (50, 58, 66):
            m.box(2, y, REAR_Z, 40, .16, .06, "c0c2bf", bottom=False)
        for x in (-12, 0, 12):
            m.box(x, 64, REAR_Z, .16, 30, .07, "c0c2bf", bottom=False)


def build(m):
    main_block(m)
    street_front(m)
    lower_wing(m)
    main_roof(m)
    car_park(m)
    for x in (-12, 2, 16):
        m.light(x, -89.6, 4.4, 7, "ffd59a")
    m.light(31.8, -74, 14.5, 9, "dfe6ff")
