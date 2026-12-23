"""Ribbed office slab between two lower showroom wings on Broadway."""
from random import Random

from art import glass, metal, rectangle, window

PLACE = dict(name="World Apparel Center", at=[-73.98756841, 40.75421927],
             angle=-28.95, group="tower", view=[0, 0, 78, 17.3, 52, -49],
             detail=65, replace=[[0, 0, 8, 8]], anchor=[0, 0, 156.5])

FIN = metal("d5d3c8")
EDGE = metal("a7adb0")
SILL = metal("333f4b")
ROOF = metal("92989b")
PANE = glass("537481")
LIGHT = window("91afad")


def elevation(m, wall, face, start, end, floors, crown=False):
    rooms = Random(1411 + face)
    length = wall.length
    bays = round(length / 1.65)
    pitch = (length - .56) / bays
    step = (end - start) / floors
    mid = length / 2
    wall.panel(mid, start, length, end-start, SILL, 0)
    for row in range(floors):
        z = start + row * step + .78
        tint = glass("66858c") if (row + face) % 7 == 2 else PANE
        wall.panel(mid, z, length-.42, 1.95, tint, .09)
        for bay in range(bays):
            # Pairs of offices share a switch, with an occasional dark desk.
            if bay % 2 == 0:
                occupied = rooms.random() < .14
            if occupied and rooms.random() < .86:
                wall.panel(.28 + (bay+.5)*pitch, z, pitch-.25, 1.95, LIGHT, .18)
        if m.detail:
            wall.panel(mid, z-.12, length-.4, .12, EDGE, .12)
    if crown:
        wall.panel(mid, end, length, 153-end, metal("45525b"), 0)
        if m.detail:
            for i in range(12):
                wall.panel(mid, end+.25+i*.44, length-.3, .11, EDGE, .1)
    top = 153 if crown else end
    for i in range(bays+1):
        s = .28+i*pitch
        width = .56 if i in (0, bays) else .32
        if m.detail:
            wall.box(s, start, width, .53, top-start, FIN, .26)
        else:
            wall.panel(s, start, width, top-start, FIN, .39)
    wall.box(mid, top-.37, length, .64, .37, FIN, .27)


def build(m):
    # The stepped perimeter leaves a shallow reveal at each wing junction.
    footprint = [(-25.25,-29.85), (25.25,-29.85), (25.25,-15.9),
                 (29.2,-15.9), (29.2,15.9), (25.25,15.9),
                 (25.25,29.85), (-25.25,29.85), (-25.25,15.9),
                 (-29.2,15.9), (-29.2,-15.9), (-25.25,-15.9)]
    for face, wall in enumerate(m.walls(footprint)):
        mid = wall.length/2
        wall.panel(mid, -.6, wall.length, 6.6, glass("253b48"), 0)
        for i in range(round(wall.length/4)):
            wall.box(i*4+.35, 0, .48, .55, 6, SILL, .12)
        wall.box(mid, 5.55, wall.length, .8, .45, SILL, .25)
        if face in (3, 9):
            elevation(m, wall, face, 6, 147.4, 41, True)
        else:
            elevation(m, wall, face, 6, 47.5, 12)
        if face == 3:
            wall.panel(mid, .15, 18, 5.2, window("e4ceaa"), .5)
            for i in range(-6, 7):
                wall.box(mid+i*1.5, 0, .33 if i%3 == 0 else .09, .32, 5.4, SILL, .68)
            for sign in (-1, 1):
                wall.box(mid+sign*10.5, 0, 3, .6, 5.45, metal("baa68a"), .56)
            wall.box(mid, 5.18, 19, 3.6, .31, FIN, 1.9)
            wall.box(mid, 5.04, 18.6, .19, .14, window("ffe4b8"), 3.5)

    tower = m.walls(rectangle(0, 0, 58.4, 31.8))
    for face in (0, 2):
        elevation(m, tower[face], 12+face, 47.5, 147.4, 29, True)
    for side in (-1, 1):
        m.cap(rectangle(0, side*22.875, 50.5, 13.95), 47.5, ROOF)
        if m.detail:
            for i in range(4):
                m.box(-19+i*12, side*23, 47.5, 9, 1.4, .2, EDGE)
    # Lower east roof behind a three-sided mechanical screen.
    m.cap(rectangle(-8.3, 0, 41.8, 31.8), 153, ROOF)
    m.wall((12.6, -15.9), (12.6, 15.9)).panel(15.9, 147.4, 31.8, 5.6, EDGE, 0)
    m.cap(rectangle(20.9, 0, 16.6, 31.8), 147.4, SILL)
    for x, w, d in [(-14.5, 4.8, 8.7), (-6.4, 5.9, 11.8)]:
        m.box(x, 0, 153, w, d, 3.5, EDGE, top=FIN, bottom=False)
        if m.detail:
            for y in (-2, 2):
                m.column(x, y, 156.5, 1.62, .22, SILL, 12)
                m.column(x, y, 156.72, .44, .16, EDGE, 8)
    if m.detail:
        for y in (-10, -5, 0, 5, 10):
            m.box(20, y, 147.4, 9, 3, 2.3, EDGE, top=ROOF)
            m.box(20, y, 149.7, 8, 2.1, .2, SILL)
