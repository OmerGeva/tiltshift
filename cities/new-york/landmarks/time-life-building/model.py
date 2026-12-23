"""Time & Life Building, looking across the Sixth Avenue plaza."""
from math import sin
from art import ashlar, curtain, glass, metal, rectangle, water, warm

PLACE = dict(name="Time & Life Building", at=[-73.98106656, 40.76062805],
             angle=-29.04, group="tower", detail=85, anchor=[4, -11, 181],
             view=[4, -10, 93, 17.1, 49, -30], replace=[[0, 0, 8, 8]])

STONE = ashlar("e2d9c6")
STEEL = metal("a5afb0")
SASH = metal("45515b")
ROOF = "b5b6ae"


def elevation(m, w, bays, base, floors, top):
    length = w.length
    step = (length - 1) / bays
    pitch = (top - base) / floors
    w.panel(length/2, base, length, top-base, curtain("537083"), 0)
    if base > 0 and base < 10:
        w.panel(length/2, 0, length, base, glass("436272"), -.68)
        for i in range(bays):
            x = .5 + step*(i+.5)
            if i % 3 == 1:
                w.panel(x, .2, 3.6, 3.4, warm("846e59"), -.59)
            if m.detail:
                w.box(x, 3.65, step-.9, .23, .19, STEEL, -.55)
                for j in (-1, 0, 1):
                    w.box(x+j*1.55, 0, .12, .2, base, SASH, -.54)
    for i in range(bays+1):
        x = .5 + i*step
        foot = 0 if base < 10 else base
        w.box(x, foot, 1, 1.42, top-foot, STONE, -.16)
        if m.detail and i < bays:
            for j in range(1, 5):
                w.panel(x+j*step/5, base, .115, top-base, SASH, .14)
    for j in range(floors):
        z = base+j*pitch
        w.panel(length/2, z, length, 1.03, metal("89969e"), .065)
        if m.detail:
            w.panel(length/2, z+1.03, length, .13, STEEL, .095)
    w.box(length/2, top-.55, length, .46, .55, STEEL)


def plaza(m):
    m.box(60, -9, -.45, 18, 43, .59, "ddd9ce")
    if m.detail:
        for j in range(7):
            def edge(i, d):
                return (51+i, -28+j*6+sin(i*.76)+d, .19)
            for i in range(18):
                m.quad(edge(i, 0), edge(i+1, 0), edge(i+1, 2.1), edge(i, 2.1), "949694")
    for y in (-21, 2):
        m.box(66, y, .14, 2.4, 15, .57, "575e60")
        m.box(66, y, .71, 1.86, 14.5, .09, water("57949c"))
        m.box(68, y, .14, 1.1, 15, .84, "507349")
        if m.detail:
            for i in range(9):
                m.column(66, y-6+i*1.5, .8, .09, .44, "d9f2ed", 6)


def build(m):
    # The two lower shells meet along the north and west faces of the slab.
    slab = rectangle(3.8, -11.1, 93.8, 31.6)
    wing = [(-53, -36), (-43.1, -36), (-43.1, 4.7), (41.6, 4.7),
            (41.6, 11.2), (70.3, 11.2), (70.3, 24.8), (-53, 24.8)]
    for i, w in enumerate(m.walls(slab)):
        elevation(m, w, (12, 4, 12, 4)[i], 7.6 if i < 2 else 29.2,
                  46 if i < 2 else 40, 179.1)
    m.cap(slab, 179.1, ROOF)
    for i, w in enumerate(m.walls(wing)):
        if i not in (1, 2):
            elevation(m, w, max(1, round(w.length/7.8)), 7.6, 6, 29.2)
    # Returns beyond the shared edges, at the loading end and the plaza.
    for a, b in [((-43.1, -36), (-43.1, -26.9)), ((50.7, 4.7), (41.6, 4.7))]:
        w = m.wall(a, b)
        w.panel(w.length/2, 0, w.length, 29.2, curtain("537083"), 0)
    m.cap(wing, 29.2, ROOF)
    m.box(45, 28, 4.5, 15, 7, .55, STEEL)
    m.box(52.5, -11, 4.1, 5, 14, .45, STEEL)
    plaza(m)

    hall = [(-2.5, 15.4), (-.5, 8.7), (24.7, 8.6), (25.9, 15),
            (23.8, 21), (20.3, 21.8), (6.2, 21.8), (-.1, 21.2)]
    m.prism(hall, 29.2, 36.6, metal("778994"), ROOF)
    m.prism([(-52.9, -36), (-48.4, -36), (-48.4, 8.3), (-43.1, 8.3),
             (-43.1, 14.1), (-52.9, 14.1)], 29.2, 33.4, STONE, ROOF)
    for x, y, z, width, depth, h in [
            (35, 18, 29.2, 7, 4, 2.9), (-19.4, -9.7, 179.1, 11, 7.2, 1.9),
            (-8.4, -9.7, 179.1, 10.8, 7.2, 7.1), (29, -9.7, 179.1, 12.6, 7, 1.8)]:
        m.box(x, y, z, width, depth, h, SASH, top=STEEL, bottom=False)
        if m.detail:
            for w in m.walls(rectangle(x, y, width, depth)):
                for j in range(int(h/.45)):
                    w.panel(w.length/2, z+.45*j, w.length, .14, STEEL, .07)
