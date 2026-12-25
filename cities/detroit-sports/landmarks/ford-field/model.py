"""Covered downtown football stadium with a barrel roof and warehouse edge.

Local +X follows the long axis of the playing field, 26.5 degrees north of
east. The fixed roof hides the field and the seating bowl from outside.
"""
from math import sin, cos, radians
from art import (brick, curtain, edges, floodlit, glass, lit, metal, warm)

PLACE = dict(
    name="Ford Field",
    at=[-83.04575942, 42.33998684],
    angle=26.5,
    group="stadium",
    view=[-8, -30, 12, 17.0, 57, 48],
    anchor=[10, -15, 51],
    detail=60,
    replace=[],
)

BRICK = brick("a4604d")
OLD_BRICK = brick("97523f")
STONE = "d8cdb5"
MEMBRANE = "eef0ee"
SEAM = "d3d8d8"
ROOF = "dfe0dc"
PANEL = "bcc5b9"
MULLION = "98a39b"
STEEL = metal("a9b1b6")
DARK = glass("34434f")
BLUE = glass("4c6b7e")
FASCIA = floodlit("2f3f8e")
ROOM = warm("73634d")

BASE = -1.4
WEST, EAST = -74.4, 94.3
# Roof elevation along the short axis, read from the survey in 10 m steps.
CROWN = [(100, 32.1), (90, 34.2), (80, 36.9), (70, 39.3), (60, 41.5), (50, 43.4),
         (40, 45.1), (30, 46.5), (20, 47.6), (10, 48.5), (0, 49.2), (-10, 49.6),
         (-20, 49.7), (-30, 49.6), (-40, 49.2), (-50, 48.6), (-60, 47.7),
         (-70, 46.5), (-80, 45.1), (-90, 43.5), (-100.5, 42.6)]


def rect(x0, x1, y0, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def block(m, x0, x1, y0, y1, z, top, paint, cap=ROOF):
    m.prism(rect(x0, x1, y0, y1), z, top, paint, cap)


def occupied(i, floor, salt):
    """The same few rooms stay on in both detail levels."""
    h = (i*374761 + floor*668265 + salt*982451 + 12345) & 0xffffff
    h = ((h ^ (h >> 9))*48271) & 0xffffff
    return (h >> 7) % 100 < 13


def main_roof(m):
    line = CROWN if m.detail else CROWN[::2]
    x0, x1 = WEST-.5, EAST+.5
    for (a, za), (b, zb) in zip(line, line[1:]):
        m.quad((x0, b, zb), (x1, b, zb), (x1, a, za), (x0, a, za), MEMBRANE)
        # White fascia over a set-back wall of translucent panels.
        d = 4.7
        m.quad((x0, a, za-d), (x0, b, zb-d), (x0, b, zb), (x0, a, za), FASCIA)
        m.quad((x1, b, zb-d), (x1, a, za-d), (x1, a, za), (x1, b, zb), FASCIA)
        m.quad((WEST, a, 23), (WEST, b, 23), (WEST, b, zb-d+.1), (WEST, a, za-d+.1), PANEL)
        m.quad((EAST, b, 23), (EAST, a, 23), (EAST, a, za-d+.1), (EAST, b, zb-d+.1), PANEL)
    for y, z, bottom, w in ((100, 32.1, 19, m.wall((x1, 100), (x0, 100))),
                            (-100.5, 42.6, 27, m.wall((x0, -100.5), (x1, -100.5)))):
        w.panel(w.length/2, bottom, w.length, z-4-bottom, PANEL, 0)
        w.panel(w.length/2, z-4, w.length, 4, FASCIA, 0)
    if not m.detail:
        return
    # Raised membrane joints, with a wider one near the crest.
    def seam(x, w):
        for (a, za), (b, zb) in zip(CROWN, CROWN[1:]):
            m.quad((x-w, b, zb+.09), (x+w, b, zb+.09), (x+w, a, za+.09), (x-w, a, za+.09), SEAM)
    for i in range(1, 8):
        seam(x0+(x1-x0)*i/8, .24)
    m.quad((x0, -15.6, 49.8), (x1, -15.6, 49.8), (x1, -14.6, 49.8), (x0, -14.6, 49.8), SEAM)
    # Gridded end walls.
    for side, x in ((-1, WEST), (1, EAST)):
        for i in range(1, len(CROWN)-1):
            y, z = CROWN[i]
            w = m.wall((x, y+.5), (x, y-.5)) if side < 0 else m.wall((x, y-.5), (x, y+.5))
            w.panel(.5, 25, .22, z-4.8-25, MULLION, .1)
        for z in (32.5, 36, 39.5, 43):
            ys = [y for y, top in CROWN if top-5.2 > z]
            w = m.wall((x, ys[0]), (x, ys[-1])) if side < 0 else m.wall((x, ys[-1]), (x, ys[0]))
            w.panel(w.length/2, z, w.length, .2, MULLION, .07)
    for y0, z0, z1, a, b in ((100, 20.3, 28, x1, x0), (-100.5, 29, 38.5, x0, x1)):
        w = m.wall((a, y0), (b, y0))
        for j in range(1, 17):
            w.panel(w.length*j/17, z0, .22, z1-z0, MULLION, .08)


def street_wall(m, a, b, count, salt, grade=0.):
    """Brick piers, two rows of windows and leaning ribbed metal panels."""
    w = m.wall(a, b)
    step = w.length/count
    wide = step-2.7
    for i in range(count):
        s = step*(i+.5)
        for f, (z, h) in enumerate(((grade+.2, 5.1-grade), (7.6, 3.1), (12, 2.8))):
            on = occupied(i, f, salt)
            if m.detail or on:
                w.panel(s, z, wide, h, DARK, .1)
            if on:
                w.panel(s-wide*.24, z+.3, wide*.42, h-.6, ROOM, .16)
        lo, hi, out = 16.7, 24.9, 1.45
        p, q = s-wide/2-.25, s+wide/2+.25
        m.quad(w.pt(p, lo, .35), w.pt(q, lo, .35), w.pt(q, hi, out), w.pt(p, hi, out), STEEL)
        m.quad(w.pt(p, hi, out), w.pt(q, hi, out), w.pt(q, hi, -.6), w.pt(p, hi, -.6), ROOF)
        if m.detail:
            m.tri(w.pt(p, lo, .35), w.pt(p, hi, out), w.pt(p, hi, 0), STEEL)
            m.tri(w.pt(q, lo, .35), w.pt(q, hi, 0), w.pt(q, hi, out), STEEL)
            for k in range(1, 8):
                t = k/8
                d = .35+(out-.35)*t+.06
                w.panel((p+q)/2, lo+(hi-lo)*t, q-p, .16, "7f888e", d)
            for z in (7.6, 12):
                for k in (1, 2):
                    w.panel(s-wide/2+wide*k/3, z, .16, 3, "5d666b", .2)
            w.box(s, 15.75, .55, .5, .4, lit("fff0cf"), .55)
    if not m.detail:
        # The dark rows stay behind the lit rooms, crossed by the piers.
        for z, h in ((grade+.2, 5.1-grade), (7.6, 3.1), (12, 2.8)):
            w.panel(w.length/2, z, w.length-2, h, DARK, .05)
    for z, h in ((5.6, .55), (11, .45), (15.2, 1.4)):
        w.panel(w.length/2, z, w.length, h, STONE, .13)
    for i in range(count+1):
        s = min(max(step*i, 1.1), w.length-1.1)
        if m.detail:
            w.box(s, BASE, 2.2, .9, 25.3, BRICK, .35, STONE)
            for z in (17.6, 20.1, 22.6):
                w.panel(s, z, 2.2, .5, STONE, .84)
        else:
            w.panel(s, BASE, 2.2, 25.3, BRICK, .3)


def wing(m, side):
    """End-zone wing. The two sides mirror about the roof's center line."""
    def fx(x):
        return x if side < 0 else 20-x
    south = -76 if side < 0 else -66
    ring = [(-113, south), (-74.4, south), (-74.4, 98), (-104, 58.5), (-113, 56.5)]
    ring = [(fx(x), y) for x, y in ring]
    if side > 0:
        ring = ring[::-1]
    m.prism(ring, BASE, 24.3, BRICK, ROOF)
    def strip(a, b, y0, y1, z, top):
        lo, hi = sorted((fx(a), fx(b)))
        block(m, lo, hi, y0, y1, z, top, "cbd0cf", ROOF)
    strip(-88, -74.4, south, 76, 24.3, 26.3)
    strip(-84, -74.4, -60, 36, 26.3, 28.9)
    strip(-84, -74.4, 45, 57, 26.3, 28.9)
    # Glass at the open north corner.
    a, b = (fx(-75), 97.2), (fx(-103.3), 59.4)
    w = m.wall(a, b) if side < 0 else m.wall(b, a)
    w.panel(w.length/2, 8, w.length-3, 13.2, curtain("4c6b7e"), .12)
    w.panel(w.length/2, 21.6, w.length, .9, STONE, .16)
    if side < 0:
        street_wall(m, (-113, 56.5), (-113, -75), 13, 1, .9)
    else:
        street_wall(m, (133, -66), (133, 56.5), 12, 4, 1.7)
    if m.detail:
        for j in range(9):
            y = -52+j*10.3
            m.box(fx(-81.5), y, 28.9, 3.4, 5.6, 1.1, STEEL, top="c8cdce")


def north_side(m):
    block(m, -72, 92, 99.5, 108, BASE, 20.2, BRICK)
    w = m.wall((92, 108), (-72, 108))
    for i in range(20):
        s = w.length*(i+.5)/20
        x = 92-s
        if -68 < x < -47 or -5 < x < 22 or 67 < x < 90:
            continue
        for f, z in enumerate((6.8, 12.4)):
            w.panel(s, z, 5.7, 3.1, DARK, .08)
            if occupied(i, f, 2):
                w.panel(s-1.2, z+.3, 2.5, 2.5, ROOM, .14)
    for z in (5.4, 11.2, 17.6):
        w.panel(w.length/2, z, w.length, .55, STONE, .12)
    # Three gate and stair towers project toward the sunken lot.
    for x0, x1, y1, top in ((-65, -50, 116, 21.5), (-2, 19, 121, 20.7), (70, 87, 115, 21.6)):
        block(m, x0, x1, 107.5, y1, BASE, top, BRICK)
        w = m.wall((x1, y1), (x0, y1))
        w.panel(w.length/2, .3, w.length-3, 4.1, DARK, .1)
        w.panel(w.length/2, 6.8, w.length*.52, 10.2, curtain("4c6b7e"), .1)
        w.panel(w.length/2, 18.3, w.length, 1.1, STONE, .12)
        w.box(w.length/2, 4.6, w.length-1, 2.6, .4, STEEL, 1.35)
        if m.detail:
            for j in range(6):
                w.panel(1.5+(w.length-3)*j/5, .3, .4, 4.1, "bfc4c2", .16)
            m.light(*w.xy(w.length/2, 2), 4.2, 8, "ffdca2")
    block(m, 1, 15, 107.3, 113.5, 20.7, 23.6, "c5c9c7")
    # Lower flat roofs at the northwest and northeast corners.
    block(m, -112, -92, 56.8, 93, BASE, 18.4, BRICK)
    m.prism([(100, 56.8), (133, 56.8), (133, 107), (96, 107), (94.8, 96)], BASE, 13.3, BRICK, ROOF)
    for a, b, z in (((-92, 93), (-112, 93), 8), ((-112, 93), (-112, 57.5), 8),
                    ((133, 57.5), (133, 107), 6.4), ((133, 107), (96, 107), 6.4)):
        w = m.wall(a, b)
        n = round(w.length/8)
        for i in range(n):
            s = w.length*(i+.5)/n
            w.panel(s, z, 5.2, 3.4, DARK, .08)
            if occupied(i, 1, n):
                w.panel(s+.8, z+.3, 2.2, 2.8, ROOM, .14)
        w.panel(w.length/2, z+4.2, w.length, .5, STONE, .12)


def rotunda(m):
    """Curved southwest entrance on Brush Street."""
    cx, cy = -66.2, -81.5
    n = 22 if m.detail else 11
    def arc(r, a0=171, a1=251, count=n):
        return [(cx+r*cos(radians(a0+(a1-a0)*i/count)), cy+r*sin(radians(a0+(a1-a0)*i/count)))
                for i in range(count+1)]
    inner = [(-69, -119), (-69, -99), (-74.3, -99), (-74.3, -75)]
    m.cap(arc(41.7)+inner, 26.1, ROOF)
    def band(r, z, top, paint, a0=171, a1=251, count=n):
        path = arc(r, a0, a1, count)
        for a, b in zip(path, path[1:]):
            m.quad((*a, z), (*b, z), (*b, top), (*a, top), paint)
    def shelf(r0, r1, z, paint, a0=171, a1=251, count=n, down=False):
        p, q = arc(r0, a0, a1, count), arc(r1, a0, a1, count)
        for a, b, c, d in zip(p, p[1:], q[1:], q):
            f = [(*d, z), (*c, z), (*b, z), (*a, z)]
            m.quad(*(f[::-1] if down else f), paint)
    band(40.6, BASE, 17.6, BLUE)
    band(41.1, 17.6, 23.1, BRICK)
    band(41.7, 23.1, 26.8, STONE)
    band(42.1, 26.1, 26.8, STONE)
    shelf(41.1, 42.1, 26.8, STONE)
    shelf(40.6, 41.1, 17.6, BRICK, down=True)
    shelf(41.1, 41.7, 23.1, STONE, down=True)
    # Occupied lobby bays, kept apart so the wall does not glow as one sheet.
    for i in (1, 4, 5, 8):
        band(40.72, 5.8, 8, ROOM, 171+80*i/11, 171+80*(i+.7)/11, 1)
    # Glazed gate canopy with an unlettered light strip.
    lo, hi = 175, 221
    k = 12 if m.detail else 6
    band(45, 4.6, 5.5, STEEL, lo, hi, k)
    shelf(40.4, 45, 5.5, "b9c4c8", lo, hi, k)
    shelf(40.4, 45, 4.6, "8f999c", lo, hi, k, True)
    band(45.07, 4.9, 5.15, lit("8fc4ea"), lo, hi, k)
    if m.detail:
        for z in (6.6, 8.1, 9.6, 11.1, 12.6, 14.1, 15.6):
            band(40.74, z, z+.27, "d6dcdc")
        for a in range(174, 251, 7):
            band(40.7, 5.6, 17.6, "7f919b", a, a+.35, 1)
        for i in range(5):
            a = lo+3+(hi-lo-6)*i/4
            x, y = cx+43.6*cos(radians(a)), cy+43.6*sin(radians(a))
            m.box(x, y, BASE, 1.6, 1.6, 6, BRICK, radians(a))
            if i < 4:
                band(40.72, .1, 3.3, "aab4b6", a+1.2, a+(hi-lo-6)/4-1.2, 3)
                for j in range(1, 8):
                    t = a+1.2+((hi-lo-6)/4-2.4)*j/8
                    band(40.8, .4, 2.9, DARK, t-.42, t+.42, 1)
                m.light(cx+43*cos(radians(a+5)), cy+43*sin(radians(a+5)), 4.3, 7, "ffdfae")
        for a in (180, 238):
            band(41.2, 19, 21.6, STONE, a, a+3.4, 1)
        for z in (18.9, 20.6, 22):
            for a in (171, 243):
                band(41.18, z, z+.42, STONE, a, a+7.5, 2)
    # Close the step above the wing and the corner beside the head house.
    m.quad((-74.4, -75, 24), (-107.1, -75, 24), (-107.1, -75, 26.1), (-74.4, -75, 26.1), STONE)
    block(m, -80, -69, -122.5, -118.5, BASE, 26, BRICK)
    block(m, -86, -72, -108, -100, 26.1, 30.4, "ced1cd")


def atrium(m):
    """Glass vault between the bowl and the old warehouse."""
    line = [(-100.5, 32), (-104.5, 36.4), (-109, 37.6), (-115, 38.9), (-120, 38), (-126, 36.3)]
    long = line+[(-134, 34.2)]
    paint = glass("587582")
    if m.detail:
        w = m.wall((-69, -100.5), (-69, -121.9))
        for i in range(1, 5):
            w.panel(w.length*i/5, 26.2, .24, 9.4, "8a9ea5", .08)
        for z in (29, 32):
            w.panel(w.length/2, z, w.length, .24, "8a9ea5", .11)
    for x0, x1, path in ((-69, -25, line), (-25, -8, long)):
        for (a, za), (b, zb) in zip(path, path[1:]):
            m.quad((x0, b, zb), (x1, b, zb), (x1, a, za), (x0, a, za), paint)
        for (a, za), (b, zb) in zip(path, path[1:]):
            if x0 == -69:
                m.quad((x0, a, 0), (x0, b, 0), (x0, b, zb), (x0, a, za), BLUE)
            else:
                m.quad((x1, b, 26), (x1, a, 26), (x1, a, za), (x1, b, zb), BLUE)
                if b < -126:
                    m.quad((x0, a, 26), (x0, b, 26), (x0, b, zb), (x0, a, za), BLUE)
        y, z = path[-1]
        m.quad((x0, y, 0), (x1, y, 0), (x1, y, z), (x0, y, z), BLUE)
        if m.detail:
            n = round((x1-x0)/4.4)
            for i in range(n+1):
                x = min(max(x0+(x1-x0)*i/n, x0+.12), x1-.12)
                for (a, za), (b, zb) in zip(path, path[1:]):
                    m.quad((x-.12, b, zb+.1), (x+.12, b, zb+.1),
                           (x+.12, a, za+.1), (x-.12, a, za+.1), "a7b7bb")
            w = m.wall((x0, y), (x1, y))
            for i in range(n+1):
                w.panel(min(max(w.length*i/n, .15), w.length-.15), 1, .24, z-1.4, "8a9ea5", .08)
            for k in range(1, 9):
                if k*4 < z:
                    w.panel(w.length/2, k*4, w.length, .24, "8a9ea5", .11)
            for (a, za) in path[1:-1]:
                m.box((x0+x1)/2, a, za, x1-x0, .3, .16, "b5c1c3", bottom=False)


def loft(m, a, b, z, top, floors, salt, bay=5.6, paint=OLD_BRICK):
    """Regular warehouse windows between brick piers."""
    w = m.wall(a, b)
    n = max(1, round(w.length/bay))
    step, rise = w.length/n, (top-z-1.6)/floors
    for f in range(floors):
        y = z+f*rise+1.1
        if not m.detail:
            w.panel(w.length/2, y, w.length-1.2, rise-1.7, DARK, .06)
        for i in range(n):
            s = step*(i+.5)
            if m.detail:
                w.panel(s, y, step-1.4, rise-1.7, DARK, .08)
                w.panel(s, y-.42, step-1.2, .4, STONE, .12)
                w.panel(s, y+(rise-1.7)*.58, step-1.4, .14, "8a8f8d", .13)
                w.panel(s, y, .16, rise-1.7, "8a8f8d", .14)
            if occupied(i, f, salt):
                w.panel(s-(step-1.4)*.25, y+.1, (step-1.4)*.46, rise-1.9, ROOM, .11)
    if not m.detail:
        for i in range(n+1):
            w.panel(min(max(step*i, .7), w.length-.7), z, 1.4, top-z, paint, .2)
    w.panel(w.length/2, top-1, w.length, .9, STONE, .24)


def warehouse(m):
    # Long six-storey edge behind the south sideline.
    block(m, -8, 134, -131, -100.3, BASE, 28.2, OLD_BRICK)
    loft(m, (48, -131), (134, -131), 0, 28.2, 6, 3)
    loft(m, (134, -131), (134, -91), 0, 28.2, 6, 7)
    block(m, 94, 134, -100.3, -65.8, BASE, 26, BRICK)
    loft(m, (134, -91), (134, -66), 0, 26, 5, 2, paint=BRICK)
    # Set-back rooms and roof levels, at their surveyed heights.
    block(m, -8, 5, -113, -100.4, 28.2, 32, "c9ccc8")
    block(m, 24, 48, -131, -115, 28.2, 31.8, OLD_BRICK)
    block(m, 24, 37.5, -142, -131, BASE, 31.8, OLD_BRICK)
    loft(m, (37.5, -142), (37.5, -131.1), 0, 31.8, 7, 5)
    loft(m, (25.5, -142), (37.5, -142), 0, 31.8, 7, 9)
    loft(m, (37.5, -131), (48, -131), 0, 31.8, 7, 12)
    block(m, -3, 20, -127, -115, 28.2, 35.4, "c4c8c5")
    block(m, 30, 55, -112, -102.5, 28.2, 30.2, "c9ccc8")
    block(m, 67, 93, -113, -104, 28.2, 31, "c9ccc8")
    block(m, 94, 115, -107, -91, 26, 33.8, BRICK)
    turret = rect(115, 133.8, -109, -91)
    m.prism(turret, 26, 35.9, BRICK, False)
    inside = rect(116.3, 132.5, -107.7, -92.3)
    m.cap(turret, 35.9, STONE, [inside])
    m.sides(inside[::-1], 32.5, inside[::-1], 35.9, OLD_BRICK)
    m.cap(inside, 32.5, ROOF)
    for a, b in list(edges(turret))[:2]:
        w = m.wall(a, b)
        w.panel(w.length/2, 34.7, w.length, .7, STONE, .12)
        for i in range(3):
            w.panel(w.length*(i+.5)/3, 29.2, 3.5, 3.4, DARK, .1)
    # Dark roof glazing beside the service rooms.
    for x, y, z, w, d in ((42, -107.2, 30.2, 17, 5.4), (76, -108.6, 31, 14, 5)):
        m.box(x, y, z, w, d, .7, glass("566f79"), bottom=False)
        if m.detail:
            for j in range(1, 7):
                m.box(x-w/2+w*j/7, y, z+.7, .16, d, .1, "aebabc", bottom=False)
    # The older warehouse block facing Brush and its tall head house.
    block(m, -80, -21, -167, -126, BASE, 29.3, OLD_BRICK)
    loft(m, (-80, -167), (-21, -167), 0, 29.3, 6, 1)
    loft(m, (-21, -167), (-21, -134.2), 0, 29.3, 6, 6)
    block(m, -86, -80, -167, -130, BASE, 21.5, OLD_BRICK)
    loft(m, (-86, -130), (-86, -167), 4.5, 21.5, 4, 4)
    loft(m, (-80.02, -130), (-80.02, -167), 22, 29.3, 1, 8)
    block(m, -81.5, -51, -135.5, -122, BASE, 41, OLD_BRICK, "c4c8c5")
    block(m, -80.6, -52, -134.6, -122.9, 41, 46.6, metal("bfc5c5"), ROOF)
    loft(m, (-81.5, -122), (-81.5, -135.5), 22, 41, 4, 5)
    loft(m, (-81.5, -135.5), (-51, -135.5), 30, 41, 2, 9)
    loft(m, (-51, -122), (-81.5, -122), 27, 41, 3, 2)
    block(m, -66, -47, -161, -139, 29.3, 33.8, "c5c9c6")
    # Low brick entry terrace.
    block(m, -100.5, -86, -168, -127, BASE, 4.9, BRICK, "c9b9a0")
    w = m.wall((-100.5, -127), (-100.5, -168))
    w.panel(w.length/2, 4.2, w.length, .6, STONE, .1)
    # South block across the service alley.
    block(m, -11.5, 25.3, -167.5, -134.1, BASE, 33.6, OLD_BRICK)
    for a, b, k in (((-11.5, -134.2), (-11.5, -167.5), 3), ((-11.5, -167.5), (25.3, -167.5), 8),
                    ((25.3, -167.5), (25.3, -142.1), 1)):
        loft(m, a, b, 0, 33.6, 7, k)
    # Low service wing and its equipment.
    block(m, 67, 104, -168, -131.3, BASE, 7.1, "bfb7a6")
    block(m, 77, 85, -160, -131.3, 7.1, 15, STEEL, "aeb5b7")
    if m.detail:
        for x, y, z, a, b, h in ((-38, -150, 29.3, 6, 4, 2), (-32, -141, 29.3, 4, 4, 1.7),
                                 (-74, -146, 29.3, 4, 6, 1.6), (2, -152, 33.6, 7, 4, 1.4),
                                 (15, -146, 33.6, 4, 5, 1.6), (60, -122, 28.2, 6, 4, 1.7),
                                 (104, -122, 28.2, 5, 5, 1.8), (118, -120, 28.2, 7, 4, 1.5),
                                 (103, -78, 26, 5, 8, 1.6)):
            m.box(x, y, z, a, b, h, STEEL, top="c9cecd")


def build(m):
    main_roof(m)
    for side in (-1, 1):
        wing(m, side)
    north_side(m)
    rotunda(m)
    atrium(m)
    warehouse(m)
