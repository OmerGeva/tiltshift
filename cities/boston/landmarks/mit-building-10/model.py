"""MIT Building 10. A stepped dome behind the ten-column Killian Court portico.

Local axes follow the building. The dome axis is the origin and the portico
faces -y. Heights are the 2021 USGS survey elevations less GRADE.
"""
from math import cos, sin, tau
from art import circle, rectangle, ashlar, washed, glass, warm, metal

GRADE = 3.05  # Map ground at the dome axis, NAVD 88 metres.

PLACE = dict(name="MIT Great Dome", group="civic", order=30,
             at=[-71.09206109, 42.35975396], angle=24.25,
             view=[0, -9, 15, 18.0, 59, 4], detail=88, anchor=[0, 0, 46.5],
             # One survey outline joins the whole Main Group. Clip only this
             # building out of it so Buildings 3, 4 and 13 stay in place.
             buildingCut=[[-.05, -26.9, 50.6, 18.8], [.2, 1.9, 37.9, 39.2],
                          [21.7, -.1, 5.6, 37.4]],
             clear=[[-.3, -28.6, 51.5, 21.4], [0, 1.6, 40, 40]])

STONE = ashlar("ddd2bd")
SMOOTH = "e6dcc9"
PALE = "efe7d7"
DRUM = washed("e0d6c3")
SHADOW = "b9ad99"
STEP = "b3aca0"
DOME = washed("ded4c2")
COPPER = metal("84998b")
ROOF = "596166"
TERRACE = "cbbda6"
IRON = metal("4b5353")
BRONZE = "6b4032"
DARK = glass("3d4b57")
SKY = glass("7b949b")
ROOM = warm("56616a")

PORTICO = -.32          # centre of the front, measured from its two ends
FLOOR = 5.20-GRADE
WALL = -32.25
PITCH = 4.5


def stylobate(m):
    """Broad steps on three sides, from the court up to the portico floor."""
    n = 9 if m.detail else 3
    for i in range(n):
        out = 2.85*(1-(i+1)/n)
        low = -.9 if not i else FLOOR*i/n
        front = -35.95-out
        m.box(PORTICO, (front+WALL)/2, low, 43.3+2*out*.8, WALL-front,
              FLOOR*(i+1)/n-low, SHADOW if i % 2 else STEP,
              top="d8cfbf" if i == n-1 else "cfc6b6", bottom=False)


def fluted(x, y, r):
    points = []
    for i in range(32):
        a = tau*i/32
        k = r if i % 2 else r*.91
        points.append((x+k*cos(a), y+k*sin(a)))
    return points


def column(m, x, y):
    n = 16 if m.detail else 8
    if not m.detail:
        m.column(x, y, FLOOR, .8, 14.6, SMOOTH, n, .68, cap=False)
        m.box(x, y, 16.0, 2.0, 1.6, .9, PALE)
        return
    m.box(x, y, FLOOR, 1.98, 1.98, .24, PALE, bottom=False)
    m.lathe(x, y, [(.98, FLOOR+.24), (.98, FLOOR+.44), (.84, FLOOR+.5), (.9, FLOOR+.66), (.78, FLOOR+.72)], PALE, n)
    # A little entasis, then a slimmer neck.
    rings = [(FLOOR+.72, .78), (7.4, .765), (15.95, .66)]
    for (z, r), (h, s) in zip(rings, rings[1:]):
        m.sides(fluted(x, y, r), z, fluted(x, y, s), h, SMOOTH)
    m.column(x, y, 15.95, .72, .4, PALE, n, .84)
    for side in (-1, 1):
        # Scroll bolsters run front to back, with a small dark eye.
        m.beam((x+side*.82, y-.8, 16.24), (x+side*.82, y+.8, 16.24), .39, PALE, 10)
        for end in (-1, 1):
            q = [(x+side*.82+.37*cos(tau*i/10), y+end*.8, 16.24+.37*sin(tau*i/10)) for i in range(10)]
            e = [(x+side*.82+.15*cos(tau*i/6), y+end*.825, 16.24+.15*sin(tau*i/6)) for i in range(6)]
            if end > 0:
                q, e = q[::-1], e[::-1]
            for ring, paint in ((q, PALE), (e, SHADOW)):
                for i in range(1, len(ring)-1):
                    m.tri(ring[0], ring[i], ring[i+1], paint)
    m.box(x, y, 16.34, 1.72, 1.56, .34, PALE)
    m.box(x, y, 16.68, 1.96, 1.72, .22, PALE)


def hall(m):
    """The glazed lobby wall behind the columns. Nine bays, five fully open."""
    w = m.wall((PORTICO-21.4, WALL), (PORTICO+21.4, WALL))
    mid = w.length/2
    for j in range(9):
        s = mid+(j-4)*PITCH
        if 2 <= j <= 6:
            w.panel(s, FLOOR, 3.5, 14.5, SHADOW, .05)
            w.panel(s, FLOOR, 3.1, 14.2, glass("49575f"), .1)
            lights = {2: (7,), 3: (4, 6), 4: (4, 5), 5: (4, 8), 6: (6,)}[j]
            rise = 14.2/10
            for k in lights:
                for c in ((-1,) if (j+k) % 3 == 0 else (0, 1)):
                    w.panel(s+c*1.03, FLOOR+k*rise+.05, .96, rise-.1, ROOM, .13)
            if 3 <= j <= 5:
                w.box(s, FLOOR, 2.9, .5, 4.5, PALE, .12)
                w.panel(s, FLOOR, 2.1, 3.9, BRONZE, .41)
                if m.detail:
                    w.panel(s, FLOOR+.3, .1, 3.5, IRON, .45)
                    for c in (-.52, .52):
                        w.panel(s+c, FLOOR+1.3, .6, 2.2, DARK, .45)
                    w.box(s, FLOOR+4.5, 3.3, .8, .26, PALE, .2)
            if m.detail:
                for c in (-.515, .515):
                    w.panel(s+c, FLOOR+(4.9 if 3 <= j <= 5 else 0), .11,
                            14.2-(4.9 if 3 <= j <= 5 else 0), IRON, .2)
                for k in range(4 if 3 <= j <= 5 else 1, 10):
                    w.panel(s, FLOOR+k*rise-.05, 3.1, .3 if k == 5 else .1, IRON, .18)
        else:
            for z, wide, high, on in ((3.1, 2.3, 8.7, j == 7), (13.6, 1.9, 2.5, j == 1)):
                w.panel(s, z-.2, wide+.5, high+.45, PALE, .05)
                w.panel(s, z, wide, high, ROOM if on and high < 4 else DARK, .1)
                if on and high > 4:
                    w.panel(s, z+4.4, wide-.1, 1.7, ROOM, .13)
                if m.detail:
                    n = 6 if high > 4 else 2
                    for k in range(1, n):
                        w.panel(s, z+high*k/n-.045, wide, .09, IRON, .16)
                    for c in (-1, 1):
                        w.panel(s+c*wide/6, z, .08, high, IRON, .18)


def portico(m):
    stylobate(m)
    hall(m)
    for j in range(10):
        k = j-4.5
        # The row bows out slightly toward the court.
        column(m, PORTICO+k*PITCH, -34.12-.24*(1-(k/4.5)**2))
    width = 42.9
    for z, h, front, extra, paint in ((16.9, .95, -35.2, 0, SMOOTH), (17.85, .14, -35.32, .24, PALE),
                                      (17.99, 1.28, -35.18, -.04, STONE), (19.27, .3, -35.42, .44, PALE),
                                      (19.57, .4, -35.75, 1.1, PALE)):
        m.box(PORTICO, (front+WALL+.1)/2, z, width+extra, WALL+.1-front, h, paint)
    m.box(PORTICO, -35.67, 19.97, 44, .16, .2, COPPER)
    # A long glazed strip lights the porch below. Laser returns reach its floor.
    m.box(PORTICO, -33.7, 19.97, 42.4, 2.1, .12, glass("59686d"), bottom=False)
    if m.detail:
        for i in range(43):
            m.box(PORTICO+(i-21)*1.02, -35.3, 19.05, .5, .3, .22, PALE)
        for i in range(10):
            m.box(PORTICO+(i-4.5)*PITCH, -35.7, 20.17, .34, .22, .3, COPPER)
        m.box(PORTICO, -33.7, 20.3, 38.4, .12, .12, "dcdad2")
        for i in range(17):
            m.box(PORTICO+(i-8)*2.4, -33.7, 20.09, .42, .42, .4, "dcdad2")
        for i in range(18):
            m.box(PORTICO+(i-8.5)*2.4, -33.7, 20.09, .1, 2.1, .08, IRON, bottom=False)
    # Three hanging lights inside the porch.
    for j in (-2, 0, 2):
        m.light(PORTICO+j*PITCH, -33.1, 8.6, 9.5, "ffca8a")


def attic(m):
    """The wide block behind the porch, with its five light wells."""
    x, w = -.05, 50.78
    a, b = -32.25, -17.95
    y, d = (a+b)/2, b-a
    ring = rectangle(x, y, w, d)
    m.sides(ring, -.9, ring, 22.35, STONE)
    wells = [rectangle(.4+(i-2)*4.2, -21.05, 3.62, 3.6) for i in range(5)]
    m.cap(ring, 22.35, TERRACE, holes=[r[::-1] for r in wells])
    for r in wells:
        m.sides(r[::-1], 16.75, r[::-1], 22.35, SHADOW)
        m.cap(r, 16.75, DARK)
    m.box(x, y, -.92, w+.5, d+.5, 1.5, SHADOW, bottom=False)
    for z, over, h, paint in ((17.9, .3, .2, PALE), (19.3, .6, .28, PALE), (19.58, 1.1, .4, PALE)):
        # Bands stop short of the taller podium at the rear.
        m.box(x, y-.2, z, w+over, d-.4+over, h, paint)
    # Solid parapets are higher over the centre of the front.
    m.box(x, a+.4, 22.35, w, .8, 1.75, STONE, bottom=False)
    m.box(x, a+.36, 24.1, w+.2, 1.0, .18, PALE)
    m.box(.7, a+.42, 24.28, 32.2, .85, .55, STONE)
    m.box(.7, a+.38, 24.83, 32.5, 1.05, .2, PALE)
    for side in (-1, 1):
        u = x+side*(w/2-.35)
        m.box(u, y+.4, 22.35, .7, d-.8, 1.75, STONE, bottom=False)
        m.box(u, y+.45, 24.1, .9, d-.9, .18, PALE)
        m.box(x+side*22.35, b-.25, 22.35, 5.3, .5, .85, PALE, bottom=False)
    # Skylights and plant on the roof terrace.
    for side in (-1, 1):
        m.quad((-11.6, -27+side*1.2, 22.8), (11.6, -27+side*1.2, 22.8), (11.6, -27, 23.35), (-11.6, -27, 23.35), SKY) if side < 0 else \
            m.quad((11.6, -27+side*1.2, 22.8), (-11.6, -27+side*1.2, 22.8), (-11.6, -27, 23.35), (11.6, -27, 23.35), SKY)
    m.box(0, -27, 22.35, 23.2, 2.4, .45, PALE, top=False, bottom=False)
    m.box(-19.2, -23.6, 22.35, 3.8, 3.2, 1.0, COPPER, bottom=False)
    m.box(20.4, -21.4, 22.35, 3.6, 2.8, .95, "777b78", bottom=False)
    if not m.detail:
        return
    for i in range(24):
        u = -11.5+i
        m.box(u, -27, 23.3, .09, .16, .13, "d9dcd6")
        for side in (-1, 1):
            m.beam((u, -27+side*1.2, 22.84), (u, -27, 23.39), .045, "d9dcd6", 3)
    for u, v in ((13.4, -24.4), (13.4, -26.8), (13.4, -29.2), (18.4, -26.8), (9, -29.2), (-9.5, -29.2), (-14, -29.2), (-14, -24.6)):
        m.box(u, v, 22.35, 2.5, 1.5, .4, PALE, bottom=False)
        m.box(u, v, 22.75, 2.3, 1.3, .16, SKY, bottom=False)
    m.box(-8, -24.2, 22.35, 5.8, 1.0, .85, "dfddd5", bottom=False)
    m.box(-.6, -24.3, 22.35, 3.4, 1.4, .8, "7e817c", bottom=False)
    # End bays stand plain beside the porch, with a pier at each corner.
    w0 = m.wall((-25.44, a), (25.34, a))
    for s in (.85, 49.93):
        w0.box(s, .6, 1.3, .3, 17.3, SMOOTH, .15)
        w0.box(s, 17.0, 1.55, .42, .5, PALE, .2)


def podium(m):
    """The square block that carries the drum, and its link to Building 13."""
    x, y, w, d = -.04, .72, 38.58, 37.28
    m.box(x, y, -.9, w, d, 23.65, STONE, top=ROOF, bottom=False)
    walls = m.walls(rectangle(x, y, w, d))
    for i, wall in enumerate(walls):
        s = wall.length/2
        wall.box(s, 22.75, wall.length, .55, .85, STONE, -.28)
        wall.box(s, 23.6, wall.length+.1, .75, .2, PALE, -.24)
        if i in (0, 2):
            continue
        # The two courtyard sides. Window rhythm is estimated.
        for z, h, paint in ((.55, .25, PALE), (17.9, .2, PALE), (19.4, .45, PALE)):
            wall.box(s, z, wall.length, .5, h, paint, .1)
        for j in range(7):
            c = 2.9+j*(wall.length-5.8)/6
            for k, (z, h) in enumerate(((1.5, 2.9), (5.9, 3.1), (10.3, 3.1), (14.4, 2.5))):
                on = (3*j+5*k+i) % 9 == 0
                if m.detail:
                    wall.panel(c, z-.18, 2.3, h+.36, PALE, .04)
                wall.panel(c, z, 1.85, h, ROOM if on else DARK, .09)
                if m.detail:
                    wall.panel(c, z, .09, h, IRON, .14)
                    wall.panel(c, z+h*.5, 1.85, .09, IRON, .13)
    m.box(.05, 20.47, -.9, 37.6, 2.25, 21.35, STONE, top="d7d5cd", bottom=False)
    # Plant at the southeast corner of the podium roof.
    m.box(14.3, -16.35, 22.75, 6.2, 2.1, 1.75, "e1e0da", bottom=False)
    if m.detail:
        m.box(15.6, 16.4, 22.75, 2, 2, .9, "a9adaa", bottom=False)
        m.box(-16.2, 16.9, 22.75, 1.4, 1.4, .8, "d5d3ca", bottom=False)
        for i in range(3):
            m.column(12.3+i*2, -16.35, 24.5, .62, .2, IRON, 10)


def dome(m):
    n = 72 if m.detail else 32
    # Outer screen wall, then a sunken gutter inside it.
    m.lathe(0, 0, [(18.45, 22.7), (18.45, 24.2)], DRUM, n)
    m.lathe(0, 0, [(18.45, 24.2), (18.45, 31.35)], DRUM, n)
    m.lathe(0, 0, [(18.45, 31.35), (18.62, 31.45), (18.62, 31.75), (18.5, 31.8)], PALE, n)
    m.lathe(0, 0, [(18.5, 31.8), (18.5, 32.65)], SHADOW, n)
    m.lathe(0, 0, [(18.5, 32.65), (18.85, 32.95), (18.85, 33.4), (18.6, 33.75), (17.65, 33.75), (17.65, 31.75)], PALE, n)
    m.lathe(0, 0, [(17.65, 31.75), (16.9, 31.75)], ROOF, n)
    m.lathe(0, 0, [(16.9, 31.75), (16.9, 36.1)], SMOOTH, n)
    m.lathe(0, 0, [(16.9, 36.1), (17.12, 36.3), (17.12, 36.62)], PALE, n)
    m.lathe(0, 0, [(17.12, 36.62), (16.75, 36.86)], COPPER, n)
    # Five low steps. The survey fixes each tread and riser.
    steps = [(16.75, 36.86), (16.0, 36.86), (16.0, 37.26), (15.45, 37.26), (15.45, 37.98), (14.75, 37.98),
             (14.75, 38.57), (14.05, 38.57), (14.05, 39.1), (13.25, 39.1), (13.25, 39.7), (12.15, 39.72)]
    for a, b in zip(steps, steps[1:]):
        m.lathe(0, 0, [a, b], STEP if a[1] != b[1] and b[0] == a[0] else "c5bdb0", n)
    shell = [(12.15, 39.72), (11.25, 40.49), (10.25, 41.27), (9.25, 41.94), (8.25, 42.53), (7.25, 43.02),
             (6.25, 43.46), (5.25, 43.83), (4.5, 44.05)]
    m.lathe(0, 0, shell if m.detail else shell[::2], DOME, n)
    m.lathe(0, 0, [(4.5, 44.05), (4.4, 44.48), (4.12, 44.55)], COPPER, n)
    m.cap(circle(0, 0, 4.12, n), 44.5, glass("9fb6b4"))
    if not m.detail:
        return
    # Steel frame over the 27 foot oculus.
    for i in range(-3, 4):
        half = (4.1**2-(i*1.08)**2)**.5
        m.box(i*1.08, 0, 44.5, .1, 2*half, .07, "e4e8e2", bottom=False)
        m.box(0, i*1.08, 44.5, 2*half, .1, .05, "e4e8e2", bottom=False)
    # A blank stone tablet over the centre of the front.
    w = m.wall((-3.3, -18.52), (3.3, -18.52))
    w.box(3.3, 25.6, 6.0, .7, 2.5, DRUM, -.1)
    w.panel(3.3, 25.9, 5.3, 1.9, washed("cfc4b0"), .3)
    # Low blocks around the drum hint at the carved band without copying it.
    for i in range(72):
        a = tau*(i+.5)/72
        m.box(18.5*cos(a), 18.5*sin(a), 32.02, .16, .85, .4, PALE, a)


def build(m):
    podium(m)
    dome(m)
    attic(m)
    portico(m)
