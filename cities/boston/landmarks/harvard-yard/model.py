"""The two greens of Harvard Yard in a frame parallel to the old dormitories."""
from math import cos, pi, radians, sin

from shapely import LineString, Polygon, get_parts, union_all
from art import (ashlar, brass, brick, circle, glass, metal, pavement,
                 rectangle, shingle, standing_seam, warm, washed, window)

# One anchor for each active MassGIS record listed in source.json. Small masks
# target the survey cursor, even when the footprint includes a courtyard.
ANCHORS = [
    (-127.4, 112.2), (-68.2, 109.9), (-148.4, 90), (32.8, 121.5),
    (-107.2, 87.9), (-134.5, 67.9), (13.6, 98.4), (70.8, 95.5),
    (-149.8, 46.8), (-108.3, 46.3), (-19.3, 64.3), (-131.5, 20.6),
    (41.4, 60.8), (132.8, 59.6), (-130.5, -24.9), (-32.3, -4),
    (97, 11.8), (-148.4, -62.7), (-112.2, -63.8), (-25.1, -62.7),
    (131.6, -37.6), (-75.2, -103.9), (-128.5, -121), (133.6, -77.9),
    (34.7, -104.4), (-26.5, -130.5), (88, -123.9),
]

WALKS = [
    (5.2, [(-154,0), (-111,-1), (-71,-3), (-40,-4)]),
    (3.6, [(-25,-4), (-10,-4), (40,-7), (84,12), (111,16), (148,22)]),
    (4.8, [(42,44), (40,-7), (36,-55)]),
    (3.6, [(-69,107), (-71,-3), (-75,-102)]),
    (3.2, [(-109,118), (-93,91), (-95,-1), (-97,-83), (-113,-109)]),
    (3.1, [(-44,117), (-38,92), (-46,10), (-46,-29), (-43,-87), (-51,-118)]),
    (3.1, [(-113,87), (-93,91), (-38,92), (-22,94)]),
    (3.1, [(-109,47), (-71,50), (-18,53)]),
    (3.1, [(-110,24), (-71,-3), (-42,-27), (-17,-56)]),
    (3.1, [(-105,-55), (-71,-3), (-32,25), (0,31), (42,33), (79,37), (134,45)]),
    (3.1, [(-110,65), (-71,-3), (-41,-66)]),
    (3.1, [(-102,-89), (-71,-3), (-28,80)]),
    (3.1, [(-110,-66), (-73,-63), (-32,-62)]),
    (3.1, [(-121,-109), (-95,-88), (-43,-87), (-9,-91), (5,-97)]),
    (3.2, [(-137,110), (-133,80), (-133,0), (-134,-92)]),
    (3.3, [(-6,125), (-6,28), (-10,-4), (-9,-91), (-3,-138)]),
    (3.4, [(-18,18), (40,-7), (95,-30), (135,-44)]),
    (3.4, [(-23,-41), (40,-7), (79,37), (75,83)]),
    (3.2, [(11,49), (40,-7), (77,-64), (81,-99), (98,-122)]),
    (3.6, [(-12,25), (36,-55), (77,36)]),
    (4.2, [(-20,-56), (36,-55), (77,-56), (108,-48), (154,-51)]),
    (3.1, [(19,125), (37,97), (76,79), (79,37), (75,2), (77,-64)]),
    (3.2, [(-7,80), (43,79), (105,79), (127,59)]),
    (3.1, [(86,-55), (105,-72), (124,-72), (153,-72)]),
    (3.1, [(106,-51), (105,-72), (97,-96), (79,-100)]),
    (3.4, [(114,79), (117,35), (116,-19), (137,-56)]),
]


def walk_cut(width, pts):
    poly = LineString(pts).buffer(width/2-.15, cap_style="flat", join_style="bevel")
    return list(poly.exterior.coords)[:-1]


PLACE = dict(name="Harvard Yard", at=[-71.1167155741, 42.3744274079],
             angle=-11.5, group="attraction", order=40, detail=275,
             view=[-4, -4, 11, 16.96, 48, 127],
             replace=[[x, y, 3, 3] for x, y in ANCHORS],
             clear=[[40, 37, 19, 14], [37, -57, 33, 15]] +
                   [walk_cut(width, pts) for width, pts in WALKS],
             area=[(-149, 115), (-151, -101), (-106, -128),
                   (97, -145), (153, -43), (154, 74), (63, 130)])

RUSSET = brick("a45742")
RED = brick("aa5843")
OXBLOOD = brick("90473d")
LIME = ashlar("e0d4bc")
GRANITE = ashlar("c0b5a7")
IVORY = "f5efda"
SLATE = shingle("525c63")
LEAD = standing_seam("697478")
COPPER = standing_seam("73938b")
GLAZING = glass("40586a")


def offset(x, y, u, v, a=0):
    return x+u*cos(a)-v*sin(a), y+v*cos(a)+u*sin(a)


def spread(n, span):
    return [(i-(n-1)*.5)*span/max(1, n-1) for i in range(n)]


def roof(m, x, y, z, w, d, rise, color, angle=0, hip=.92, gable=None):
    """Long ridge with adjustable hips. Side polygons own the gable ends."""
    if d > w:
        w, d, angle = d, w, angle+pi/2
    corners = [(*p, z) for p in rectangle(x, y, w, d, angle)]
    dx = max(.15, (w-hip*d)/2)
    left, right = [(*offset(x, y, u, 0, angle), z+rise) for u in (-dx, dx)]
    a, b, c, e = corners
    m.quad(a, b, right, left, color)
    m.quad(c, e, left, right, color)
    m.tri(b, c, right, gable or color)
    m.tri(e, a, left, gable or color)


def occupied(seed, face, floor, bay):
    # Keep every occupied pane in the reduced mesh too.
    n = (bay*31 + face*17 + floor*7 + seed*19 + bay*floor*3) % 29
    if n < 5:
        return warm("947759") if n % 2 else window("8e8270")
    return None


def panes(m, ring, z, height, floors, seed, spacing=3.15, trim="dbcab0",
          entrance=True, skip=()):
    for j, wall in enumerate(m.walls(ring)):
        if j in skip:
            continue
        count = max(1, round((wall.length-1.4)/spacing))
        if entrance and count >= 6:
            count |= 1
        stride = (wall.length-1.15)/count
        door = entrance and wall.length >= 19
        for f in range(floors):
            sill = z+1.25+f*(height-1.9)/floors
            h = min(2.7, (height-1.9)/floors*.59)
            for k in range(count):
                s = .575+(k+.5)*stride
                if door and f == 0 and k == count//2:
                    if m.detail:
                        wall.panel(s, z+.1, 2.55, 3.28, LIME, .09)
                    wall.panel(s, z+.1, 1.79, 2.78, "443a31", .16)
                    if m.detail:
                        wall.panel(s, z+3.14, 2.98, .26, IVORY, .21)
                    continue
                color = occupied(seed, j, f, k)
                if not color and not m.detail:
                    continue
                width = min(1.55, stride*.46)
                if m.detail and (count >= 6 or seed in (13, 17, 18)):
                    wall.panel(s, sill-.15, width+.25, h+.30, trim, .056)
                wall.panel(s, sill, width, h, color or GLAZING, .12)


def hall(m, seed, x, y, w, d, z, h, rise, floors, a, body=RUSSET, tile=SLATE,
         *, dormers=False, stepped=False, hip=.95, spacing=3.15, skip=()):
    a = radians(a)
    ring = rectangle(x, y, w, d, a)
    m.prism(ring, z-2, z+h, body, cap=False)
    lip = .68 if m.detail else 0
    if m.detail:
        m.box(x, y, z+h-.45, w+lip, d+lip, .45, LIME, a, top=False, bottom=False)
    roof(m, x, y, z+h, w+lip, d+lip, rise, tile, a, hip, body if hip == 0 else None)
    panes(m, ring, z, h-.48, floors, seed, spacing, skip=skip)
    if not m.detail:
        return
    m.box(x, y, z-1.36, w+.27, d+.27, 2.08, GRANITE, a, top=LIME, bottom=False)
    if h > 12:
        m.box(x, y, z+h-1.16, w+.23, d+.23, .18, "d6b895", a, bottom=False)
    if d > w:
        a, w, d = a+pi/2, d, w
    if dormers or stepped:
        for side in (-1, 1):
            for u in spread(max(2, round((w-6)/6)), w-min(11, d*.7)):
                xx, yy = offset(x, y, u, side*(d/2-1.27), a)
                rz = z+h+.24
                m.box(xx, yy, rz, 1.91, 2.76, 1.76, LIME, a, top=False, bottom=False)
                roof(m, xx, yy, rz+1.76, 2.08, 2.92, .7, tile, a, 0, LIME)
                wall = m.walls(rectangle(xx, yy, 1.91, 2.76, a))[0 if side < 0 else 2]
                wall.panel(.955, rz+.16, 1.18, 1.34, GLAZING, .06)
    if stepped:
        for u in spread(4, w-8):
            for side in (-1, 1):
                xx, yy = offset(x, y, u, side*(d/2-2), a)
                m.box(xx, yy, z+h-1, 4.2, 4.55, 3.5, body, a, top=False, bottom=False)
                roof(m, xx, yy, z+h+2.5, 4.46, 4.85, 3.3, tile, a, 0, body)
                wall = m.walls(rectangle(xx, yy, 4.2, 4.55, a))[0 if side < 0 else 2]
                wall.panel(2.1, z+h+.12, 1.43, 2.4, GLAZING, .085)
    if h > 8 and rise >= 2.8:
        for u in spread(2 if w < 40 else 4, w-min(12, d*.8)):
            xx, yy = offset(x, y, u, d*.13, a)
            m.box(xx, yy, z+h+.3, 1.22, 1.69, rise+.92, body, a, bottom=False)
            m.box(xx, yy, z+h+rise+1.22, 1.4, 1.91, .21, "795647", a, bottom=False)


def stair(m, x, y, side, z, h, span, run, steps):
    n = steps if m.detail else min(steps, 4)
    for i in range(n):
        u, v = x-side*span/2, x+side*span/2
        a, b = y+side*i*run/n, y+side*(i+1)*run/n
        high = z+h*(1-i/n)
        low = high-h/n if i+1 < n else z-1.3
        m.quad((u,a,high), (v,a,high), (v,b,high), (u,b,high), "ede2cd")
        m.quad((u,b,high), (v,b,high), (v,b,low), (u,b,low), "cbbfae")
    for sign in (-1, 1):
        u = x+sign*(span/2+.45)
        front = y+side*run
        for dx in (-.45, .45):
            m.quad((u+dx, y, z-1), (u+dx, front, z-1),
                   (u+dx, front, z+.4), (u+dx, y, z+h+.4), LIME)
        m.quad((u-.45, y, z+h+.4), (u+.45, y, z+h+.4),
               (u+.45, front, z+.4), (u-.45, front, z+.4), IVORY)


def columns(m, x, y, z, height, n, width, radius):
    for u in spread(n, width):
        sides = 10 if m.detail else 5
        m.column(x+u, y, z, radius, height, "efe6d2", sides, radius*.84, cap=False)
        if m.detail:
            for h in (z, z+height-.61):
                m.box(x+u, y, h, radius*2.52, radius*2.52, .61, IVORY, bottom=False)
            m.column(x+u, y, z+height-1.03, radius*.82, .43, LIME, sides, radius*1.31)


def widener(m):
    # The north flight rises to the colonnade. The upper roof is a folded
    # outer rim around a lighter deck and two recessed courts.
    x, y, z = 35.7, -104, 1.0
    w, d = 60.7, 76
    base = rectangle(x, y, w, d)
    m.prism(base, z-3, z+5.05, GRANITE, cap=False)
    m.box(x, y, z+5, w+.9, d+.9, .58, LIME, bottom=False)
    m.prism(base, z+5.55, z+20.65, brick("9e5544"), cap=False)
    for j, wall in enumerate(m.walls(base)):
        count = (15, 19, 15, 19)[j]
        for i in range(count):
            s = (i+.5)*wall.length/count
            if m.detail:
                wall.panel(s, z+1.6, 1.72, 2.22, GLAZING, .09)
            if j == 2 and 3 <= i < 12:
                if m.detail:
                    wall.panel(s, z+5.6, 2.44, 11.8, "493f38", .12)
                continue
            for floor in range(3):
                pane = occupied(43, j, floor, i)
                if pane or m.detail:
                    level = z+6.1+floor*4.56
                    if m.detail:
                        wall.panel(s, level-.15, 2.37, 3.88, LIME, .07)
                    wall.panel(s, level, 1.99, 3.48, pane or GLAZING, .15)
    m.box(x, y, z+19.9, w+.46, d+.46, .55, GRANITE, bottom=False)
    m.box(x, y, z+20.44, w+1.62, d+1.62, 1.05, LIME, bottom=False)
    m.box(x, y, z+21.49, w+.76, d+.76, 1.22, "b6a68d", top="c1b9a3", bottom=False)
    outer = rectangle(x, y, w+1, d+1)
    inner = rectangle(x, y, w-9.6, d-10.6)
    m.sides(outer, z+22.7, inner, z+24.8, COPPER)
    m.sides(inner, z+22.69, inner, z+24.8, "908979")
    wells = [rectangle(x+u, y-5, 9.6, 30) for u in (-14.3, 14.3)]
    m.cap(inner, z+24.75, "dcd8c8", holes=wells)
    for hole in wells:
        m.sides(hole[::-1], z+22.77, hole[::-1], z+24.75, GRANITE)
        m.cap(hole, z+22.75, "6c7779")
    # Reading room and long skylights above the stacks.
    m.box(x, y-4, z+24.76, 16.6, 34.6, .82, GRANITE, top="b3b3ac", bottom=False)
    for v in (-13, -1, 11):
        roof(m, x, y-4+v, z+25.58, 12.5, 8, 1.48, glass("78939a"))
        if m.detail:
            for u in spread(5, 7.5):
                for sign in (-1, 1):
                    m.beam((x+u, y-4+v, z+27.11), (x+u, y-4+v+4*sign, z+25.62),
                           .092, "c6d1cc", 4)
    if m.detail:
        for u in (-20, -12, 12, 20):
            for v in (23.2, 28.3):
                m.box(x+u, y+v, z+24.78, 3.9, 2.24, .75, metal("999d9a"),
                      top="818887", bottom=False)
    m.box(x, -63.6, z-2.4, 36.4, 5.2, 7.98, LIME, top="eee3cd", bottom=False)
    stair(m, x, -61, 1, z-.3, 5.88, 33, 10.8, 27)
    columns(m, x, -62.12, z+5.58, 12.97, 12, 33, .84)
    m.box(x, -63.32, z+18.44, 36.65, 6.25, 2.18, LIME)
    m.box(x, -63.2, z+20.62, 37.72, 6.86, .66, IVORY, top="81978e")
    if m.detail:
        for u in spread(24, 35):
            m.box(x+u, -60.03, z+20, .48, .49, .6, IVORY)
    for u in spread(5, 29):
        m.light(x+u, -59.55, z+7, 8.4, "ffdea0")


def memorial_church(m):
    # East-west nave, projecting four-column porch and a nested square belfry.
    x, y = 42.2, 49.2
    m.box(42, 62.5, -1.8, 62, 21.2, 15.6, RUSSET, top=False, bottom=False)
    m.box(42, 62.5, 13.61, 63.1, 22.1, .68, IVORY, top=False)
    roof(m, 42, 62.5, 14.29, 63.1, 22.1, 6.4, LEAD, hip=.18, gable=LIME)
    for j, wall in enumerate(m.walls(rectangle(42, 62.5, 62, 21.2))):
        count = 12 if j in (0, 2) else 3
        for k in range(count):
            s = wall.length*(k+.5)/count
            if j == 0 and abs(s-31) < 5:
                if k == 5:
                    wall.arch(31, 2.1, 3.65, 6.54, IVORY, .14, 6)
                    wall.arch(31, 2.1, 2.91, 6.11, "3e4b4f", .22, 6)
                continue
            color = window("968876") if (k+j*3)%5 == 2 else GLAZING
            if m.detail:
                wall.arch(s, 3.65, 2.77, 6.43, IVORY, .075, 7)
                wall.arch(s, 3.94, 2.23, 5.94, color, .16, 6)
                wall.panel(s, 4, .118, 5.67, IVORY, .24)
            else:
                wall.panel(s, 4, 2.27, 5.8, color, .11)
    m.box(x, 47.5, -1.4, 17.8, 9.12, 3.53, LIME, bottom=False)
    stair(m, x, 42.94, -1, 0, 2.13, 17.2, 4.24, 11)
    columns(m, x, 44.2, 2.13, 10.61, 4, 14.6, .91)
    m.box(x, 49, 12.72, 18.5, 12.1, 1.72, LIME)
    m.box(x, 49, 14.44, 19.53, 12.7, .55, IVORY)
    m.tri((x-9.76,42.61,14.99), (x+9.76,42.61,14.99), (x,42.61,19.25), IVORY)
    for sign in (-1, 1):
        a = x+sign*9.76
        m.quad((a,42.65,14.99), (a,56,14.99), (x,56,19.26), (x,42.65,19.26), LEAD)
    m.box(x, y, 16.2, 10.85, 10.85, 8.55, RUSSET, top=False, bottom=False)
    for i, (bottom, top, width) in enumerate([(24.75, 34.6, 10.5), (34.6, 42.45, 8.47),
                                               (42.45, 48.1, 6.38)]):
        ring = rectangle(x, y, width, width)
        m.prism(ring, bottom, top, washed("f5efda"))
        m.box(x, y, bottom-.28, width+1.12, width+1.12, .72, IVORY)
        for wall in m.walls(ring):
            wall.arch(width/2, bottom+1.11, width*.35, top-bottom-2,
                      "44473e" if i else "59584e", .1, 6)
            if m.detail:
                for u in (.105, .895):
                    wall.box(u*width, bottom+.6, .49, .6, top-bottom-.6, IVORY, .18)
                if i < 2:
                    for j in range(4):
                        wall.panel(width/2, bottom+1.55+.72*j, width*.35, .16, "aca89c", .2)
        m.box(x, y, top-.53, width+.92, width+.92, .65, IVORY)
    m.column(x, y, 48.21, 3.23, 2, LIME, 8, 2.87, cap=False, phase=pi/8)
    m.column(x, y, 50.21, 2.87, 24.7, washed("d6dad8"), 8, .27, phase=pi/8)
    m.column(x, y, 74.91, .26, 5.65, brass("e3ae47"), 6, .145)
    m.ellipsoid(x, y, 76, .71, .71, .68, brass("ecc65a"), 8 if m.detail else 5, 4 if m.detail else 2)
    m.tri((x,y,80.41), (x-2.26,y,79.91), (x,y,79.59), brass("e7b845"))
    for u in (-6.8, 6.8):
        m.light(x+u, 42.5, 4.5, 8, "ffdfae")
    m.light(x, y-6, 24.7, 8.6, "e8cca3")


def halls(m):
    # id, centre, plan, foundation relative to the Yard datum, eaves, rise,
    # storeys and departure from the Yard grid. Split the north courts into
    # their actual wings so their interiors stay open.
    for args in (
        (1, -127.5, 112.2, 25.2, 13.5, -.4, 11.9, 4, 3, -.7),
        (2, -68.2, 109.9, 43.2, 11.2, .1, 12.2, 3.8, 3, -.7),
        (3, -148.4, 90, 8.7, 31.2, -.3, 8.9, 2.9, 2, -.6),
        (4, 32.8, 121.5, 40.2, 8.7, -1.2, 15.3, 3.2, 4, -2),
        (5, -107.2, 87.9, 15.6, 33.5, .2, 11.5, 4, 3, -1.6),
        (7, -134.5, 67.9, 15.9, 10.9, .4, 7.6, 3, 2, -.8),
        (8, 8.5, 103.4, 8.7, 21, -.4, 10.9, 4, 3, -.6),
        (8, 18.6, 90.5, 18.7, 9.1, -.4, 10.9, 4, 3, -.6),
        (9, 57.5, 105.5, 8.4, 20.9, -.7, 12.6, 3.3, 3, -1.4),
        (9, 76.8, 90.1, 41.2, 10, -.7, 12.6, 3.3, 3, -1.4),
        (10, -149.8, 46.8, 7.7, 31.4, .6, 8.8, 2.9, 2, -2.8),
        (11, -108.3, 46.3, 14.6, 33.3, .5, 12.4, 4, 3, -2.8),
        (12, -19.3, 65.1, 16.8, 67.3, .1, 15.2, 6.2, 4, -1.3),
        (13, -131.7, 20.6, 34.1, 16.8, .4, 11.6, 4.8, 3, -1.5),
        (15, 132.7, 59.5, 46.3, 25.6, 0, 14.6, 3.8, 3, -1.2),
        (16, -130.5, -24.9, 28.9, 13.4, -.1, 11.2, 3.6, 3, -.4),
        (17, -32.4, -4.1, 16.7, 44.7, -.2, 12.8, 4.7, 3, -1.5),
        (18, 97, 12, 23.6, 54.9, .7, 15.2, 9.3, 3, -2.2),
        (19, -148.3, -62.7, 10.8, 54.3, -.7, 10.3, 4.8, 3, .7),
        (20, -113.2, -63.4, 16.8, 51.6, -.5, 16.1, 5.8, 4, -1.6),
        (21, -25.4, -62.6, 17.3, 43.8, -.1, 16.2, 7.7, 4, -1.1),
        (22, 131.6, -37.6, 46.8, 22.7, 1.8, 15, 5.3, 4, -1.5),
        (24, -75.1, -104, 41.1, 16.9, -.7, 14.4, 3.9, 4, -.9),
        (25, -128.9, -121.2, 18.3, 40, -1.2, 13.1, 4.6, 4, 43.7),
        (26, 134.4, -79.1, 18.6, 35.4, 3, 10.6, 4.2, 3, -1.3),
        (29, -26.5, -130.6, 37.1, 22.6, -.3, 17.5, 4.5, 4, -1.9),
        (31, 89.1, -123.9, 18.4, 37.7, 2.1, 13, 3.5, 3, -2.9),
    ):
        i = args[0]
        body = {15: LIME, 17: ashlar("dacdb9"), 18: RED, 20: OXBLOOD,
                21: OXBLOOD, 29: LIME, 31: GRANITE}.get(i, (RED, RUSSET, OXBLOOD)[i%3])
        tile = {1: COPPER, 15: COPPER, 16: COPPER, 18: shingle("af5b41"),
                22: LEAD, 24: LEAD, 31: LEAD}.get(i, SLATE)
        hall(m, *args, body, tile, dormers=i in (2, 4, 5, 11, 12, 16, 19, 24),
             stepped=i in (20, 21), hip=0 if i in (2, 3, 10, 12, 19) else .82,
             spacing=4.4 if i in (15, 18, 22) else 3.08)

    # Harvard Hall cupola.
    m.column(-131.7, 20.6, 15, 2.68, 2.05, IVORY, 8)
    m.column(-131.7, 20.6, 17, 1.87, 3, "534f4b", 8)
    if m.detail:
        for x, y in circle(-131.7, 20.6, 1.97, 8):
            m.column(x, y, 17, .23, 3.3, IVORY, 5, cap=False)
    m.column(-131.7, 20.6, 20.3, 2.51, .45, IVORY, 8)
    m.dome(-131.7, 20.6, 20.75, 2.2, 1.88, LEAD, 10 if m.detail else 6, 4 if m.detail else 2)
    m.column(-131.7, 20.6, 22.5, .16, 1.96, brass("e8bf78"), 5)
    # Sever's round projections and recessed west door.
    for x, y in [(85.7, 25.3), (84.6, -1.8), (109.1, 24.1), (108, -2.8)]:
        m.column(x, y, -.6, 3.27, 16.55, RED, 10 if m.detail else 6, cap=False)
        if m.detail:
            for f in range(3):
                for k, face in enumerate(m.walls(circle(x, y, 3.27, 10))):
                    if (x < 90) == (abs(k-4.5) <= 2):
                        face.panel(face.length/2, 2.1+f*4.65, .98, 2.49, GLAZING, .11)
        m.column(x, y, 15.95, 3.56, 5.1, shingle("ae5a43"), 10 if m.detail else 6, .25)
    m.box(85.6, 12.5, .08, 2.8, 8.8, 7.21, OXBLOOD)
    wall = m.wall((84.14, 16.9), (84.14, 8.1))
    wall.arch(4.4, .65, 5.5, 5.6, "b76e53")
    wall.arch(4.4, .65, 4.17, 4.86, "422e27", .19)
    # University Hall's projecting granite centre.
    m.box(-32.4, -4.1, -1, 19.25, 12.2, 13.8, LIME, top=False, bottom=False)
    roof(m, -32.4, -4.1, 12.8, 19.55, 12.55, 3.5, SLATE, hip=0, gable=LIME)
    for j in (1, 3):
        face = m.walls(rectangle(-32.4, -4.1, 19.25, 12.2))[j]
        face.arch(6.1, .1, 3, 4.3, "524338")
        if m.detail:
            for f in (5.58, 9.13):
                face.row(3, f, 2.55, 1.48, GLAZING, out=.12)


def paving(m, geom, z, tint):
    for poly in get_parts(geom):
        if poly.geom_type == 'Polygon' and poly.area > .08:
            m.cap(list(poly.exterior.coords)[:-1], z, tint,
                  holes=[list(r.coords)[:-1] for r in poly.interiors])


def greens(m):
    # The walks are interpreted links between measured entrance axes. Union
    # them before cutting the grass so each crossing has one surface.
    boundary = Polygon([(-154,119), (-16,130), (59,129), (110,90),
                        (153,75), (157,-97), (104,-100), (100,-143),
                        (-1,-146), (-46,-143), (-46,-110), (-51,-121),
                        (-107,-115), (-147,-137), (-154,-89)])
    paths = union_all([LineString(pts).buffer(width/2, quad_segs=2) for width, pts in WALKS]
                      +[Polygon(rectangle(36, -53, 37, 8)), Polygon(rectangle(42, 38, 20, 7)),
                        Polygon(circle(-71, -3, 6.7, 12)), Polygon(circle(40, -7, 5.5, 12))])
    paths = boundary.intersection(paths).simplify(.14)
    with m.drape():
        paving(m, boundary.difference(paths), .13, "97b57f")
        paving(m, paths, .155, pavement("d3c1a9"))
        for x, y in [(-137, 3), (-92, -5), (-65, -5), (-47, -2), (-77, 45),
                     (-93, 87), (-46, 87), (-82,-85), (-43,-82), (2, 27),
                     (31, 29), (55, 30), (76, 19), (76, -31), (13, -51),
                     (59, -51), (0, -9), (25, -10), (54, -9), (-9, 48)]:
            m.light(x, y, 4.1, 9.9, "ffcb8d", True)
            if m.detail:
                m.column(x, y, .08, .125, 3.87, "4b524e", 5, .08)
                m.column(x, y, 3.9, .22, .49, warm("ecdcaf"), 6, .31)
                m.column(x, y, 4.39, .37, .28, "404843", 6, .04)
        # The west gate. The road and trees outside the fence remain in the pack.
        for y in (-6, -3.6, 3.6, 6):
            h = 4.35 if abs(y) < 5 else 3
            m.box(-155, y, .05, 1.34, 1.37, h, OXBLOOD, bottom=False)
            m.box(-155, y, h, 1.68, 1.71, .33, LIME)
            m.column(-155, y, h+.33, .7, .54, GRANITE, 4, .23, phase=pi/4)
        for y1, y2 in [(-87, -6.4), (6.4, 114)]:
            m.box(-155, (y1+y2)/2, .1, .62, y2-y1, .86, RED, top=LIME, bottom=False)
            if m.detail:
                for y in range(round(y1)+3, round(y2), 7):
                    m.box(-155, y, .96, .84, .92, 1.66, RUSSET, top=IVORY, bottom=False)
                for z in (1.36, 2.38):
                    m.box(-155, (y1+y2)/2, z, .12, y2-y1, .12, "454743")


def build(m):
    greens(m)
    halls(m)
    widener(m)
    memorial_church(m)
