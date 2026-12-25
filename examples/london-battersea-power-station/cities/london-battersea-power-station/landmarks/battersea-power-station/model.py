"""Battersea Power Station, London. Local +Y faces the Thames."""
from math import cos, pi, sin, tau
from art import (brick, circle, glass, metal, pavers, rectangle,
                 warm, washed)

# Plan as adapted from one generalized building shape, squared up and centred
# between the four chimneys.
OUTLINE = [(-36.7, -84), (-12.4, -84), (-12.4, -73.5), (12.4, -73.5), (12.4, -84),
           (36.7, -84), (36.7, -82.3), (67.2, -82.3), (67.2, -61.3), (78.7, -61.3),
           (78.7, 73), (36.7, 73), (36.7, 85), (-36.7, 85), (-36.7, 72.3),
           (-53.8, 72.3), (-53.8, 61), (-79.9, 61), (-79.9, -54.4), (-53.8, -54.4),
           (-53.8, -73.3), (-36.7, -73.3)]
GROUND = [(-37.7, -85), (37.7, -85), (37.7, -83.3), (68.2, -83.3), (68.2, -62.3),
          (79.7, -62.3), (79.7, 74), (37.7, 74), (37.7, 86), (-37.7, 86), (-37.7, 73.3),
          (-54.8, 73.3), (-54.8, 62), (-80.9, 62), (-80.9, -55.4), (-54.8, -55.4),
          (-54.8, -74.3), (-37.7, -74.3)]

PLACE = dict(name="Battersea Power Station", at=[-0.1445757, 51.4817872], angle=-12.8,
             group="attraction", view=[0, 0, 40, 16.95, 60, 152], detail=130,
             replace=[OUTLINE], lot=dict(ground=GROUND, surface="plaza"))

BRICK = brick("9d6a52")
PIER = brick("aa755b")
DARK = brick("67443a")
COPING = "b08a72"
GRAVEL = "a08c72"
SEDUM = "7f8659"
LAWN = "6d8f4a"
HEDGE = "587046"
DECK = "a59c90"
PATH = pavers("c19a6c")
PANE = glass("3d4c56")
ROOM = warm("56626a")
VILLA_ROOM = warm("849da7")
VILLA = glass("7d98a4")
FRAME = metal("4b5358")
SKY = glass("6f95ba")
SHAFT = washed("f4e6bf")
BAND = washed("dfcfa2")

HALL, SWITCH, WALL, CROWN, TOP = 24, 25, 39, 51, 103


def occupied(*key):
    n = 17
    for k in key:
        n = (n*31+int(k)*7+11) % 997
    return n % 9 < 2


def block(m, x0, y0, x1, y1, z, top, paint, cap=None):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, paint, top=cap, bottom=False)


def sheet(m, x0, y0, x1, y1, z, paint):
    m.quad((x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z), paint)


def slot(m, wall, s, z, w, h, key, floors=3):
    """One tall window. A few single floors are occupied after dark."""
    wall.panel(s, z, w, h, PANE, .06)
    step = h/floors
    for f in range(floors):
        if occupied(key, s*3, f):
            wall.panel(s, z+f*step+.35, w*.86, step-.7, ROOM, .12)
        if m.detail and f:
            wall.panel(s, z+f*step-.12, w, .24, FRAME, .16)


def chimney(m, x, y, lift=False):
    n = 40 if m.detail else 12

    def flutes(r):
        ring = circle(x, y, r, n)
        if not m.detail:
            return ring
        return [p if i % 2 else (x+(p[0]-x)*.955, y+(p[1]-y)*.955) for i, p in enumerate(ring)]

    m.column(x, y, CROWN-.6, 5.9, 1.1, DARK, 20 if m.detail else 8, cap=COPING)
    if m.detail:
        for i in range(20):
            a = tau*i/20
            m.box(x+5.75*cos(a), y+5.75*sin(a), CROWN+.5, .55, .6, .55, DARK, a, bottom=False)
    m.prism(flutes(4.25), CROWN+.5, 95, SHAFT, cap=False, roof=flutes(3.55))
    k = 20 if m.detail else 12
    collar = ((95, 3.78, 3.6), (98.6, 3.6, .5), (99.1, 3.72, TOP-99.1))
    for z, r, h in collar if m.detail else ((95, 3.75, TOP-95),):
        m.column(x, y, z, r, h, SHAFT if h > 1 else BAND, k, cap=SHAFT)
    m.column(x, y, TOP, 2.95, .04, metal("35383a"), k)
    if lift:
        # The glass car is shown parked just above the northwest rim.
        m.column(x, y, TOP+.04, 2.5, 1.3, glass("4a5b66"), 12, cap=FRAME)


def tower(m, sx, y0, y1):
    """A wash tower. Broad shoulders and a taller ribbed middle."""
    x0, x1 = sorted((sx*12.4, sx*36.7))
    x, y, w, d = (x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0
    block(m, x0, y0, x1, y1, 0, 42.4, BRICK, COPING)
    m.box(x, y, 42.4, w-1.6, d-1.4, 3.1, BRICK, top=COPING, bottom=False)
    m.box(x, y, 0, 13.4, d+1.2, 48.6, PIER, top=COPING, bottom=False)
    m.box(x, y, 48.6, 12.2, 14.6, 1.2, BRICK, top=COPING, bottom=False)
    m.box(x, y, 49.8, 11.2, 12.8, CROWN-.6-49.8, PIER, top=COPING, bottom=False)
    for j, wall in enumerate(m.walls(rectangle(x, y, w, d))):
        s = wall.length/2
        if j % 2 == 0:
            for t in (-10.6, -9.3, -8, 8, 9.3, 10.6) if m.detail else (-9.3, 9.3):
                wall.panel(s+t, 35.4, .62 if m.detail else 1.9, 5.8, DARK, .05)
            for t in (-3, -1, 1, 3):
                wall.panel(s+t, 35, .85, 7.4, DARK, .67)
                wall.panel(s+t, 43.6, .85, 3.8, DARK, .67)
            if m.detail:
                for t in (-6, -4, -2, 0, 2, 4, 6):
                    wall.panel(s+t, 4, .26, 30.5, DARK, .66)
                for t in (-9.3, 9.3):
                    wall.panel(s+t, 4, .22, 30.8, DARK, .05)
                for t in (-3, -1, 1, 3):
                    wall.panel(s+t, 1.2, .8, 3.4, ROOM, .69)
        else:
            n = 9 if m.detail else 5
            for i in range(n):
                wall.panel(s+(i-(n-1)/2)*14.85/n, 35.4, 6.3/n, 5.8, DARK, .05)
            if m.detail:
                for t in (-4.8, 4.8):
                    wall.panel(s+t, 26, .24, 8.6, DARK, .05)
        if m.detail:
            wall.panel(s, 0, wall.length, 1.1, COPING, .05)
    if m.detail:
        # Corbelled fins climb the crown on its two long sides.
        for side in (-1, 1):
            for i in range(6):
                m.box(x+side*6.75, y+(i-2.5)*2.5, 45.5, 1, 1.1, 2.6, PIER, bottom=False)


def recess(m, y, side):
    """The entrance wall held back between each pair of towers."""
    wall = m.wall((12.4, y), (-12.4, y)) if side > 0 else m.wall((-12.4, y), (12.4, y))
    s = wall.length/2
    n = 18 if m.detail else 9
    for i in range(n):
        wall.panel(s+(i-(n-1)/2)*23.4/n, 33.4, 9.4/n, 4.2, DARK, .06)
    for r, (z, h) in enumerate(((3.6, 3), (11.6, 2.6), (15.6, 4), (21.2, 2.7), (25.2, 3.6), (30, 2.1))):
        for t in (-8.8, -2.5, 0, 2.5, 8.8):
            if r == 3 and abs(t) < 5:
                continue
            on = occupied(r, t+9, side+2)
            wall.panel(s+t, z, 1.8, h, ROOM if on else PANE, .06)
            if m.detail:
                wall.panel(s+t, z+h*.48, 1.8, .13, FRAME, .11)
        if r == 3:
            wall.panel(s, z, 6.8, h, PANE, .06)
    if m.detail:
        for t in (-5.6, 5.6):
            wall.arch(s+t, 11, 2.2, 17.4, PIER, .09, 8)
        for t in (-4.4, -1.5, 1.5, 4.4):
            wall.panel(s+t, .1, 2.2, 2.9, ROOM, .08)
    depth = 8.6 if side > 0 else 7
    wall.box(s, 8.6, 24.7, depth, .75, metal("5f6262"), depth/2)
    if m.detail:
        wall.box(s, 9.35, 24.5, .08, 1, glass("8ca4ab"), depth-.1)
    m.light(0, y+side*4, 5, 11, "ffb978")


def boiler(m):
    block(m, -34.5, -73.5, 34.5, 74, 0, WALL, BRICK, GRAVEL)
    for side in (-1, 1):
        a, b = ((34.5, -67), (34.5, 68)) if side > 0 else ((-34.5, 68), (-34.5, -67))
        wall = m.wall(a, b)
        bay = wall.length/14
        for i in range(15):
            s = min(max(i*bay, 1.6), wall.length-1.6)
            if m.detail:
                wall.box(s, HALL, 3.2, .7, 13.3, PIER, .35, COPING)
            else:
                wall.panel(s, HALL, 3.2, 13.3, PIER, .5)
        for i in range(14):
            c = (i+.5)*bay
            for t in (-1.68, 1.68):
                slot(m, wall, c+t, HALL+1.4, 2.3, 10.8, i+side*20+40)
            if m.detail:
                wall.box(c, HALL, .8, .5, 13, PIER, .25, COPING)
        wall.box(wall.length/2, 37.4, wall.length, 1, 1.6, BRICK, .1, COPING)
    recess(m, 74, 1)
    recess(m, -73.5, -1)


def villa_roof(m, x0, x1, y0, y1, z, count, key):
    """Gravel margin, planted trays, terraces and rooflights."""
    step = (y1-y0)/count
    for i in range(count):
        a, b = y0+i*step+.6, y0+(i+1)*step-.6
        sheet(m, x0+1.3, a, x1-1.3, b, z+.09, SEDUM)
        if m.detail and i not in (0, count-1):
            mid, w = (x0+x1)/2, (x1-x0)*.24
            sheet(m, mid-w, a+2, mid+w, b-2, z+.18, DECK)
            m.box(mid+(w-1.2)*(1 if (i+key) % 2 else -1), a+1.6, z+.09, 3, 1.5, 1, SKY, bottom=False)


def glazed(m, ring, z, h, floors, cap):
    """Curtain wall with floor edges and fins, under one flat roof."""
    m.prism(ring, z, z+h, VILLA, cap=cap)
    for wall in m.walls(ring):
        if m.detail:
            wall.panel(wall.length/2, z+h-.55, wall.length, .55, FRAME, .06)
        # Separate rooms are lit, the same ones at both levels of detail.
        n = max(1, round(wall.length/4.8))
        for i in range(n):
            for f in range(floors):
                if occupied(i, f+4, wall.a[0]+90, wall.a[1]+90):
                    wall.panel(wall.length*(i+.5)/n, z+f*h/floors+.4, wall.length/n-.6,
                               h/floors-1, VILLA_ROOM, .05)
        if m.detail:
            for f in range(1, floors):
                wall.panel(wall.length/2, z+f*h/floors-.16, wall.length, .32, FRAME, .06)
            for i in range(1, n):
                wall.panel(wall.length*i/n, z, .17, h-.55, metal("9aa7ab"), .09)


def penthouses(m):
    # Two long villa ranges and a lower pavilion at each end frame the garden.
    for sx in (-1, 1):
        x0, x1 = sorted((sx*20.5, sx*33))
        glazed(m, rectangle((x0+x1)/2, .5, 12.5, 133), WALL, 4.4, 1, DECK)
        a, b = sorted((sx*21, sx*31.2))
        glazed(m, rectangle((a+b)/2, .5, b-a, 128), 43.4, 6.6, 2, GRAVEL)
        villa_roof(m, a, b, -63.5, 64.5, 50, 12, sx)
        block(m, a+2, 4, b-2, 10, 50, 51.6, metal("7a7d7c"))
    for y, w in ((57, 20), (-60, 20)):
        glazed(m, rectangle(0, y, w, 13), WALL, 8.4, 2, GRAVEL)
        sheet(m, -w/2+1.2, y-5.3, w/2-1.2, y+5.3, 47.49, SEDUM)
        for sx in (-1, 1):
            m.box(sx*15.25, y, WALL, 10.5, 9.6, 5.6, VILLA, top=SEDUM, bottom=False)
        if m.detail:
            m.box(0, y, 47.4, 7.5, 5, .22, DECK, bottom=False)
            m.box(3, y, 47.4, 1.6, 5.6, 1, SKY, bottom=False)
    sheet(m, -20.5, -53.5, 20.5, 50.5, WALL+.08, pavers("cdbfa8"))
    for y0, y1 in ((-43, 7), (15, 40)):
        m.box(0, (y0+y1)/2, WALL, 19, y1-y0, 1.5, SKY, bottom=False)
        if m.detail:
            n = round((y1-y0)/4.2)
            for i in range(n+1):
                m.box(0, y0+(y1-y0)*i/n, WALL+1.5, 19, .16, .12, FRAME, bottom=False)
            for x in (-9.5, -4.75, 0, 4.75, 9.5):
                m.box(x, (y0+y1)/2, WALL+1.5, .16, y1-y0, .12, FRAME, bottom=False)
    for sx in (-1, 1):
        for i in range(8):
            y = -46+i*12.4
            if not m.detail:
                sheet(m, sx*14.6-1.9, y-4, sx*14.6+1.9, y+4, WALL+.5, HEDGE)
            else:
                block(m, sx*14.6-1.9, y-4, sx*14.6+1.9, y+4, WALL, WALL+.8, HEDGE)
                m.tree(sx*14.6, y-2, WALL+.8, 3, "")
                m.tree(sx*14.6, y+2, WALL+.8, 2.5, "")
    # Long rooflights over the two entrance atria.
    for y in (69.5, -70.2):
        m.box(0, y, WALL, 23, 4, .5, SKY, bottom=False)


def halls(m):
    """Turbine halls, their planted roofs and the brick blocks at each end."""
    # West.
    block(m, -53.8, -73.3, -34.5, 72.3, 0, HALL, BRICK, GRAVEL)
    m.box(-44, 0, HALL, 7, 62, .7, glass("8296a0"), bottom=False)
    for y0, y1 in ((-60, -34), (34, 64)):
        sheet(m, -52, y0, -37, y1, HALL+.1, LAWN)
    if m.detail:
        for i in range(16):
            m.tree(-38.3, -56+i*7.5, HALL, 3, "")
        for i in range(8):
            m.tree(-49.5+(i % 3)*2.6, (-58 if i < 4 else 38)+(i % 4)*6.5, HALL, 3.4, "")
    # East. A path winds between lawns.
    block(m, 34.5, -73.5, 55, 73, 0, HALL, BRICK, GRAVEL)
    block(m, 36.7, -82.3, 67.2, -61.3, 0, HALL, BRICK, GRAVEL)
    sheet(m, 36.5, -60, 53.6, 60, HALL+.08, "667c4b")
    n = 28 if m.detail else 12

    def bend(i, off):
        t = i/n
        return (45.2+4.2*sin(t*5*pi)+off, -60+120*t, HALL+.17)
    for i in range(n):
        m.quad(bend(i, -1.1), bend(i, 1.1), bend(i+1, 1.1), bend(i+1, -1.1), PATH)
    for y in (-48, -24, 0, 24, 48) if m.detail else ():
        x = 45.2-(5 if sin((y+60)/120*5*pi) > 0 else -4.4)
        m.cap([(x+2.9*cos(tau*k/12), y+6.2*sin(tau*k/12)) for k in range(12)], HALL+.24, LAWN)
    if m.detail:
        for i in range(26):
            y = -57+i*4.6
            x = 45.2+4.2*sin((y+60)/120*5*pi)
            m.tree(x+(3.6 if i % 2 else -3.6), y, HALL, 2.8+(i*7 % 4)*.45, "")
    # Taller stair block at the northeast corner, with its framed square opening.
    block(m, 42.5, 60.5, 55, 73.6, HALL, 27.5, BRICK, GRAVEL)
    north = m.wall((55, 73.6), (42.5, 73.6))
    north.panel(6.25, 19.4, 4.6, 4.6, COPING, .05)
    north.panel(6.25, 19.9, 3.6, 3.6, PANE, .1)
    for t in (-2.2, -.75, .75, 2.2) if m.detail else ():
        north.panel(6.25+t, 7, .75, 10, PANE, .05)
    block(m, 42.5, 73, 55, 73.6, 0, HALL, BRICK, False)
    faces = [(m.wall((42.5, 73), (36.7, 73)), 2, 0), (m.wall((-36.7, 72.3), (-53.8, 72.3)), 4, 1),
             (m.wall((-53.8, -73.3), (-36.7, -73.3)), 4, 2), (m.wall((36.7, -82.3), (67.2, -82.3)), 7, 3),
             (m.wall((67.2, -82.3), (67.2, -61.3)), 5, 4), (m.wall((-53.8, 72.3), (-53.8, 61)), 3, 5),
             (m.wall((-53.8, -54.4), (-53.8, -73.3)), 4, 6)]
    for wall, count, key in faces:
        for i in range(count):
            for f in range(4):
                s = wall.length*(i+.5)/count
                on = occupied(key, i, f+3)
                if on or m.detail or f == 1:
                    wall.panel(s, 3.4+f*4.7, 1.5, 2.5, ROOM if on else PANE, .06)
        wall.panel(wall.length/2, HALL-.9, wall.length, .9, COPING, .05)


def switch_house(m, x0, x1, y0, y1, sx, box_ring, count):
    block(m, x0, y0, x1, y1, 0, SWITCH, BRICK, GRAVEL)
    ring = rectangle((x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0)
    for j, wall in enumerate(m.walls(ring)):
        if j == (3 if sx > 0 else 1):
            continue
        n = count if j % 2 else (4 if wall.length < 30 else 5)
        for i in range(n):
            s = wall.length*(i+.5)/n
            slot(m, wall, s, 5, 1.7, 15.8, j*30+i+sx*7+9, 4)
            if m.detail and j % 2:
                wall.panel(s, 1, 2.6, 2.7, PANE, .06)
        wall.panel(wall.length/2, SWITCH-1, wall.length, 1, COPING, .05)
        if m.detail:
            wall.panel(wall.length/2, 22, wall.length, .3, DARK, .05)
    glazed(m, box_ring, SWITCH, 8, 2, GRAVEL)


def switch_houses(m):
    # Both glass boxes run flush along the street. The eastern one steps back
    # around two courts, the western one carries angled rooms over the garden.
    east = [(57.5, -58), (77, -58), (77, 62), (57.5, 62), (57.5, 34), (65, 34), (65, 18),
            (57.5, 18), (57.5, -14), (65, -14), (65, -30), (57.5, -30)]
    switch_house(m, 55, 78.7, -61.3, 73, 1, east, 22)
    villa_roof(m, 65.3, 76.7, -57, 61, 33, 10, 0)
    west = rectangle(-69.7, 3.3, 17, 111)
    switch_house(m, -79.9, -53.8, -54.4, 61, -1, west, 20)
    villa_roof(m, -77.6, -62, -51, 57.5, 33, 9, 1)
    for i in range(8):
        y = -46+i*14
        m.prism([(-61.2, y-6), (-57.6, y-6), (-55.4, y+6), (-61.2, y+6)], SWITCH, SWITCH+4.4,
                glass("46565f"), cap=metal("51585a"))
    if m.detail:
        for x, y in ((61, 48), (61, 2), (61, -44)):
            m.box(x, y, 33, 5, 7, 1.7, PIER, top=GRAVEL, bottom=False)


def build(m):
    boiler(m)
    halls(m)
    switch_houses(m)
    for sx in (-1, 1):
        for y0, y1 in ((68, 85), (-84, -67)):
            tower(m, sx, y0, y1)
            chimney(m, sx*24.55, (y0+y1)/2, sx < 0 < y0)
    penthouses(m)
