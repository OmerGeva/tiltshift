"""245 Park Avenue, looking across the renovated west entrance."""
from random import Random

from art import glass, metal, rectangle, window

PLACE = dict(name="245 Park Avenue", at=[-73.97468722, 40.75461943],
             angle=-28.89, group="tower", detail=95, view=[0, 0, 105, 17.2, 44, 55],
             anchor=[-3.5, 0, 198], replace=[[0, 0, 9, 9]])

BRONZE = metal("453935")
EDGE = metal("99785c")
PANE = glass("455869")
ROOF = "8d8981"
CLAY = "ede2d4"


def occupied(face, floor, bay):
    return Random(face * 10000 + floor * 100 + bay).random() < .115


def tower(m, index, x, y, width, depth, roof):
    # The broad sides of the middle shaft have blank returns at the wings.
    core = index == 1
    bottom = 38.3 if index == 0 else 35.7
    m.box(x, y, bottom, width, depth, roof-bottom, PANE, top=ROOF, bottom=False)
    for side, wall in enumerate(m.walls(rectangle(x, y, width, depth))):
        if (index, side) in ((0, 1), (2, 3)):
            continue
        mid = wall.length / 2
        if core and side % 2:
            wall.panel(mid, bottom, wall.length, roof-bottom, BRONZE, .08)
            continue
        bays = round(wall.length / 3.25)
        pitch = wall.length / bays
        for floor in range(39):
            z = 38.4 + floor * 3.7
            if m.detail:
                wall.panel(mid, z, wall.length, 1.51, metal("86766a"), .06)
            for i in range(bays):
                if occupied(4*index+side, floor, i):
                    wall.panel((i+.5)*pitch, z+1.56, pitch-.64, 2.05,
                               window("667785"), .11)
        wall.panel(mid, 182.7, wall.length, roof-182.7, BRONZE, .09)
        for i in range(bays+1):
            s = .25 + (wall.length-.5)*i/bays
            if m.detail:
                wall.box(s, bottom, .53, .52, roof-bottom, BRONZE, .17)
                wall.panel(s, bottom, .12, roof-bottom, EDGE, .46)
                if i < bays:
                    wall.panel((i+.5)*pitch, bottom, .12, 182.7-bottom, BRONZE, .14)
            else:
                wall.panel(s, bottom, .57, roof-bottom, BRONZE, .2)
        if m.detail:
            for i in range(7):
                wall.panel(mid, 183+i*.54, wall.length, .13, EDGE, .12)
        wall.box(mid, roof-.58, wall.length, .66, .58, EDGE, .12)


def podium(m):
    m.box(0, 0, -1, 110.5, 51.7, 36.7, glass("39454d"), top=ROOF)
    for side, wall in enumerate(m.walls(rectangle(0, 0, 110.5, 51.7))):
        n = (34, 16, 34, 16)[side]
        pitch = wall.length/n
        for i in range(n):
            pale = side == 3 or side == 0 and i < 5 or side == 2 and i >= n-5
            frame = CLAY if pale else metal("79685a")
            s = (i+.5)*pitch
            wall.panel(s, 7.8, pitch, 27.9, frame, .07)
            for level in range(5):
                z = 8.4 + level*5.45
                paint = window("778585") if occupied(side+12, level, i) else PANE
                wall.panel(s, z, pitch-.68, 4.52, paint, .12)
                if m.detail:
                    wall.panel(s, z, .12, 4.52, BRONZE, .17)
                    wall.panel(s, z, pitch-.68, .77, EDGE if pale else BRONZE, .2)
                    if pale:
                        for j in range(3):
                            wall.panel(s, z+.1+j*.23, pitch-.68, .1, CLAY, .24)
            if m.detail:
                wall.box(s-pitch/2+.17, 7.8, .36, .48, 27.9, frame, .12)
            if i % 2 == 0:
                if m.detail:
                    wall.box(i*pitch+.3, -.4, .6, .9, 8.2, frame, .16)
                else:
                    wall.panel(i*pitch+.3, -.4, .6, 8.2, frame, .16)
            if i % 3 == 1:
                wall.panel(s, .5, pitch-.8, 5.8, window("948778"), .13)
        wall.box(wall.length/2, 7.2, wall.length, 1.1, .61, BRONZE, .35)
    m.box(-57.2, 0, 6.6, 4.2, 25, .52, EDGE)
    m.box(-33.2, .25, 35.7, 31.5, 32.2, 2.6, BRONZE, top=ROOF, bottom=False)


def build(m):
    podium(m)
    tower(m, 0, -29.9, .15, 24.8, 26.6, 188.1)
    tower(m, 1, -3.5, .55, 28, 41.6, 187)
    tower(m, 2, 27.05, .05, 33.1, 30, 188.2)
    # Open rectangular mechanical enclosure above the central roof.
    for sign in (-1, 1):
        m.box(-3.5, .55+sign*20.3, 187, 28, 1, 10.9, BRONZE, top=EDGE, bottom=False)
        m.box(-3.5+sign*13.5, .55, 187, 1, 39.6, 10.9, BRONZE, top=EDGE, bottom=False)
        if m.detail:
            for j in range(8):
                m.box(-3.5, .55+sign*20.84, 187.5+j*1.3, 27.8, .24, .35, EDGE)
        for j in range(3):
            x, y = -3.5+sign*5.8, (j-1)*10
            m.box(x, y, 187, 8, 8, 5, metal("938e86"), bottom=False)
            if m.detail:
                m.column(x, y, 192, 3.2, .65, BRONZE, 12)
                m.column(x, y, 192.65, 1, .3, EDGE, 8)
