"""Carter, Dinsmore & Company's 1884 brick block beside the First Corps armory.

Local +y faces northwest to Columbus Avenue and +x faces the armory alley.
The rectangle, roof level and rooftop boxes follow Boston's 3D survey.
Facade spacing is original and estimated from written facts and by eye.
"""
from art import brick, ashlar, glass, warm, metal, lit, rectangle
from details import archway

W, D = 20.85, 30.63
ROOF = 24.2
PLACE = dict(name="162-172 Columbus Avenue", group="building",
             at=[-71.0706136, 42.3491887], angle=47.3,
             view=[0, 2, 12.5, 19.55, 47, 87], detail=90,
             replace=[[(-10.3, -15.2), (10.3, -15.2), (10.3, 15.2), (-10.3, 15.2)]])

RED = brick("b0705c")
SIDE = brick("a26c5d")
DEEP = brick("8c5649")
TRIM = "bd7f69"
STONE = ashlar("b58a72")
COPING = "d3c8bb"
INK = glass("3d4a55")
ROOM = warm("4b5963")
SASH = "38393d"
MEMBRANE = "59636b"
DECK = "c5c1b6"
STEEL = metal("aab2b5")
PALE = "d9dad5"
PIPE = "8a7068"
IRON = "4b5054"

BAYS = 4
PIER = 1.18
STEP = (W-PIER)/BAYS


def flat_arch(w, s, z, width, h, paint, out):
    """Side opening with a shallow segmental head at close range."""
    if not w.model.detail:
        w.panel(s, z, width, h, paint, out)
        return
    w.panel(s, z, width, h-.2, paint, out)
    n = 4
    for i in range(n):
        a, b = 2*i/n-1, 2*(i+1)/n-1
        w.model.quad(w.pt(s+a*width/2, z+h-.2, out), w.pt(s+b*width/2, z+h-.2, out),
                     w.pt(s+b*width/2, z+h-.2*b*b, out), w.pt(s+a*width/2, z+h-.2*a*a, out), paint)


def side_window(w, s, z, width, h, on):
    if w.model.detail:
        flat_arch(w, s, z-.05, width+.3, h+.24, DEEP, .035)
        w.box(s, z-.2, width+.4, .24, .17, STONE, .08)
    flat_arch(w, s, z, width, h, ROOM if on else INK, .08)
    if w.model.detail:
        w.panel(s, z, .07, h-.05, SASH, .12)
        w.panel(s, z+h*.52, width, .08, SASH, .125)


def front(m, w):
    n = 10 if m.detail else 6
    # Shop level, set between brick piers.
    w.box(W/2, 4.55, W+.2, .56, .62, STONE, .14)
    for i in range(BAYS):
        s = PIER/2+STEP*(i+.5)
        door = i == 1
        w.panel(s, .55, 3.55, 3.95, SASH, .045)
        w.panel(s, .7 if not door else .15, 3.35, 2.75 if not door else 3.3, INK, .09)
        w.panel(s, 3.6, 3.35, .78, INK, .09)
        # One occupied section at the entrance and another at the far shop.
        if i in (1, 3):
            w.panel(s+(1.1 if i == 3 else 0), .7 if i == 3 else .15, 1.04, 2.7 if i == 3 else 3.25, ROOM, .13)
        if m.detail:
            for x in (-.56, .56):
                w.panel(s+x, .55, .1, 3.83, SASH, .17)
            w.panel(s, 3.45, 3.4, .14, SASH, .175)
            if not door:
                w.box(s, .1, 3.5, .3, .5, STONE, .1)
        # Three storeys gathered below one round arch.
        w.arch(s, 5.42, 4.02, 12.93, DEEP, .045, n)
        w.arch(s, 5.55, 3.3, 12.4, INK, .1, n)
        for k, z in enumerate((9.35, 13.55)):
            w.panel(s, z, 3.3, .86, TRIM, .15)
            if m.detail:
                w.box(s, z+.79, 3.36, .22, .13, STONE, .16)
                for x in (-1.1, 0, 1.1):
                    w.panel(s+x, z+.17, .74, .42, DEEP, .19)
        for k, light, z, h in [(0, 1, 5.75, 3.4), (2, -1, 5.75, 3.4), (1, 0, 10.4, 3), (3, 1, 10.4, 3),
                               (0, 0, 14.6, 1.7), (2, 1, 14.6, 1.6)]:
            if k == i:
                w.panel(s+light*1.1, z, .92, h, ROOM, .15)
        if m.detail:
            for x in (-.55, .55):
                w.panel(s+x, 5.55, .13, 11.95, SASH, .21)
            for z in (7.7, 11.9, 16.2):
                w.panel(s, z, 3.26, .1, SASH, .2)
            archway(w, s, 16.3, 1.66, .24, .2, TRIM, STONE, .25, 12)
            archway(w, s, 16.3, 1.93, .2, .28, RED, STONE, .36, 12)
        # A triple arcade under the cornice, one group for each large arch.
        for j in (-1, 0, 1):
            x = s+j*1.36
            on = (i, j) in {(0, 1), (2, -1), (2, 0)}
            if m.detail:
                w.arch(x, 19.18, 1.22, 3.3, DEEP, .045, 8)
                archway(w, x, 21.83, .5, .17, .17, TRIM, STONE, .2, 8)
                w.panel(x, 20.72, .94, .08, SASH, .17)
            w.arch(x, 19.26, 1.0, 3.07, ROOM if on else INK, .1, 8 if m.detail else 4)
            if m.detail and j < 1:
                w.box(x+.68, 19.2, .19, .24, 2.62, TRIM, .11)
                w.box(x+.68, 21.72, .33, .3, .17, STONE, .14)
        w.box(s, 18.98, 4.24, .28, .2, STONE, .12)
    # Piers run from the pavement to the belt below the arcade.
    for i in range(BAYS+1):
        s = PIER/2+i*STEP
        w.box(s, -1, PIER*.72, .42, 5.56, RED, .13)
        w.box(s, 5.15, PIER*.62, .42, 13.28, RED, .13)
        if m.detail:
            w.box(s, -.98, PIER*.86, .56, 1.65, STONE, .15)
            w.box(s, 16.02, PIER*.78, .53, .28, STONE, .15)
    w.box(W/2, 18.41, W+.16, .52, .32, STONE, .14)
    w.box(W/2, 22.82, W+.12, .36, .26, TRIM, .1)
    w.box(W/2, 23.6, W+.42, .8, .34, STONE, .18)
    w.box(W/2, 23.94, W+.2, .5, .8, RED, 0, top=COPING)
    if m.detail:
        for i in range(32):
            w.box((i+.5)*W/32, 23.08, .3, .38, .53, TRIM, .17)
        for i in (0, 2, 4):
            s = PIER/2+i*STEP
            w.box(s, 3.58, .16, .22, .36, IRON, .4)
            w.box(s, 3.66, .12, .14, .22, lit("ffe0a8"), .57)
        for i in (1, 3):
            m.light(*w.pt(PIER/2+STEP*(i+.5), 3.1, 1.2), 5.5, "ffc27c")


def shell(m):
    ring = rectangle(0, 0, W, D)
    m.prism(ring, -1, ROOF, SIDE, cap=MEMBRANE)
    walls = m.walls(ring)
    front(m, walls[2])
    # The other parapets carry a pale coping, as in the overhead photographs.
    for i in (0, 1, 3):
        w = walls[i]
        w.box(w.length/2, ROOF-.05, w.length+.1, .42, .4, SIDE, -.13, top=COPING)
    # Sparse openings on the alley, starting close to the front corner.
    levels = ((6.2, 2.7), (10.6, 2.7), (15, 2.7), (19.9, 2.85))
    alley = walls[1]
    for k, s in enumerate((5.4, 21.4, 26.7)):
        for j, (z, h) in enumerate(levels):
            if k == 0 and j == 0:
                continue
            side_window(alley, s, z, 1.24, h, (k, j) in {(1, 1), (2, 2)})
    if m.detail:
        for s in (18.9, 24.2):
            alley.box(s, 1, .15, .18, 22.9, PIPE, .09)
    lot = walls[3]
    for k in range(6):
        for j, (z, h) in enumerate(levels):
            side_window(lot, 3+k*4.85, z, 1.32, h, (k, j) in {(1, 0), (4, 1), (2, 3), (5, 2)})
    if m.detail:
        for s in (5.4, 24.8):
            lot.box(s, .6, .15, .18, 23.3, PIPE, .09)
    rear = walls[0]
    for k in range(4):
        for j, (z, h) in enumerate(levels):
            side_window(rear, 3+k*4.95, z, 1.4, h, (k, j) in {(0, 2), (3, 0), (2, 1)})
    rear.panel(8, .1, 1.5, 2.5, IRON, .07)
    rear.panel(15.4, .1, 2.8, 3.1, IRON, .07)


def unit(m, x, y, z, w, d, top, paint=STEEL, fan=True):
    m.box(x, y, z, w, d, top-z, paint, bottom=False)
    if m.detail and fan:
        m.column(x, y, top+.015, min(w, d)*.34, .035, IRON, 8)


def rooftop(m):
    # Raised southwest section and two brick stair and lift enclosures.
    m.prism([(-9.8, -14.58), (-3.5, -14.58), (-3.5, -3.04), (-6.56, -3.04), (-6.56, -1.85), (-9.8, -1.85)],
            ROOF, 25.7, DEEP, cap=DECK)
    m.box(-5.03, -1.66, ROOF, 3.02, 2.74, 1.3, DEEP, top=MEMBRANE, bottom=False)
    m.box(-5.88, 6.52, ROOF, 3.6, 2.43, 2.5, SIDE, top=PALE, bottom=False)
    m.box(-7.12, 3.55, ROOF, 1.12, 3.5, 2.4, SIDE, top=COPING, bottom=False)
    m.box(6.44, -7.37, ROOF, 3.4, 2.42, 2.7, SIDE, top=PALE, bottom=False)
    m.box(7.45, -10.35, ROOF, 4.0, .97, 2.3, SIDE, top=COPING, bottom=False)
    # Pale terrace membrane beside the raised section. Its extent is by eye.
    m.prism([(-3.5, -14.5), (3.7, -14.5), (3.7, -6.4), (-3.5, -3.3)], ROOF, ROOF+.14, DECK)
    # Fans and condensers from the survey, all at their recorded tops.
    unit(m, 4.86, 3.73, ROOF+.35, 1.35, 2.2, 26.5)
    unit(m, 1.2, -12.52, ROOF, .72, 1.08, 26.0)
    unit(m, 2.5, -12.45, ROOF, .8, 1.0, 26.0)
    unit(m, 4.66, -.5, ROOF, 1.15, 1.05, 26.0)
    unit(m, 1.73, 5.45, ROOF, .93, .77, 25.5)
    unit(m, 4.4, 1.44, ROOF, 1.02, .92, 25.4)
    unit(m, 6.61, -12.72, ROOF, 1.2, 1.08, 25.6)
    # The raised unit that shows above the alley parapet.
    m.box(9.7, 2.24, 25.45, 1.15, .84, 1.75, STEEL)
    for x in (9.25, 10.15):
        m.box(x, 2.24, ROOF, .12, .7, 1.25, IRON, bottom=False)
    # Bent white duct between the enclosure and the equipment yard.
    m.box(-5.53, 3.7, ROOF+.35, 2.05, .98, .85, PALE)
    m.box(-3.82, 3.97, ROOF+.35, .5, 1.55, .85, PALE)
    m.beam((-3.65, 4.5, 24.85), (3.1, 4.7, 24.85), .3, PALE, 6 if m.detail else 4)
    m.beam((3.1, 4.7, 24.85), (4.5, 3.7, 24.85), .3, PALE, 4)
    # Slender flue seen from the street in photographs. Height is an estimate.
    m.column(8.5, -1.9, ROOF, .16, 2.45, IRON, 7)
    m.column(8.5, -1.9, 26.6, .27, .28, IRON, 7)
    if m.detail:
        for x, y in ((7.5, 5.9), (8.8, 5), (7.1, 4.1), (8.5, 3.4), (7.4, .7)):
            unit(m, x, y, ROOF+.12, .82, .82, 25.2, PALE)
        for i in range(5):
            unit(m, -.9+i*1.03, -14, ROOF+.14, .76, .7, 25.12, PALE)
        for x, y in ((-6.7, 12.6), (7, 13), (-8.4, 9), (-7, 8.8)):
            m.column(x, y, ROOF, .17, .55, PALE, 7)
        # Metal rail around the raised section.
        for a, b in (((-9.7, -14.4), (-3.7, -14.4)), ((-9.7, -14.4), (-9.7, -2)),
                     ((-3.7, -14.4), (-3.7, -3.1))):
            for z in (26.15, 26.6):
                m.wire((*a, z), (*b, z), .03, IRON)
            for i in range(5):
                p = tuple(u+(v-u)*i/4 for u, v in zip(a, b))
                m.wire((*p, 25.7), (*p, 26.6), .03, IRON)
        for y in (6.0, 7.1):
            m.column(-5.88, y, 26.71, .34, .1, IRON, 8)
        m.column(6.44, -7.37, 26.91, .5, .1, IRON, 8)


def build(m):
    shell(m)
    rooftop(m)
