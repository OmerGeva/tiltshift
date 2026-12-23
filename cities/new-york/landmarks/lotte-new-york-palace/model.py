"""Villard courtyard and the bronze slab behind it on Madison Avenue."""
from art import ashlar, glass, metal, rectangle, standing_seam, window

PLACE = dict(name="Lotte New York Palace", at=[-73.9749206, 40.7579519],
             angle=-29.1, group="building", detail=78, replace=[[.8, 4, 8, 8]],
             view=[3, 4, 78, 17.2, 51, 131], anchor=[8, 4, 169.4])

BRONZE = metal("64534c")
EDGE = metal("998574")
STONE = ashlar("aa8067")
TRIM = "cca184"
IRON = metal("3b3939")
SLATE = glass("475566")


def tower(m):
    plan = rectangle(8.5, 4, 20.6, 60.4)
    m.prism(plan, -1, 161.2, BRONZE, cap="99918b")
    for face, wall in enumerate(m.walls(plan)):
        count = 17 if face % 2 else 6
        step = (wall.length - .8) / count
        for floor in range(51):
            z = 1 + floor * 3.12
            if z < (33 if face == 1 else 24 if face == 3 else 0):
                continue
            if not m.detail:
                wall.panel(wall.length/2, z, wall.length-.8, 2.45, SLATE, .06)
            for i in range(count):
                s = .4 + (i+.5)*step
                k = (floor*173 + i*97 + face*761 + i*floor*31) % 997
                on = (k*197 + k*k*13 + i*43) % 1009 < 107
                if m.detail or on:
                    tint = window("998574") if on else glass(("515963", "555f69", "485361")[k % 3])
                    wall.panel(s, z, step-.18, 2.45, tint, .14)
                    if m.detail:
                        wall.panel(s, z, .09, 2.45, BRONZE, .22)
        if m.detail:
            for i in range(count+1):
                wall.panel(.4+i*step, .3, .085, 160.8, EDGE, .16)
            wall.panel(wall.length/2, 160.6, wall.length, .32, EDGE, .1)
    for y in (-26.2, 34.2):
        m.box(8, y, 4.5, 11, 5, .45, BRONZE, top=EDGE)
        m.light(8, y, 4, 7, "ffd290")
    m.box(23.45, 4, -.8, 9.3, 59.6, 27.9, ashlar("897566"), top="978f87")
    m.box(25, 14, 27.1, 6, 35, 5.1, metal("766d66"))
    for y in (-13.6, 20.4):
        m.box(8.7, y, 161.2, 15.4, 8.3, 4, EDGE, top="aaa29a")
    m.box(10.5, 3.4, 161.2, 15.7, 25.5, 8.2, BRONZE, top="afa69e")
    if m.detail:
        for y in (-6, 12):
            for x in (6, 10, 14):
                m.box(x, y, 169.4, 3.4, 4, .22, EDGE)
                m.column(x, y, 169.62, 1.35, .18, IRON, 10)
        for y in range(-18, 30, 6):
            m.box(20.4, y, 27.1, 2, 3.4, .6, IRON)


def houses(m):
    plan = [(-33,-26.2), (-1.8,-26.2), (-1.8,34.2), (-33,34.2),
            (-33,16), (-10.6,16), (-10.6,-8.4), (-33,-8.4)]
    m.prism(plan, -1, 21, STONE, cap="806d60")
    for y in (-17.3, 25.1):
        m.prism(rectangle(-17.5,y,30.8,17.6), 21, 24, standing_seam("59857e"),
                roof=rectangle(-17.5,y,24,11), cap="776e67")
        if m.detail:
            for x in (-26, -12):
                m.box(x, y, 24, 1.7, 2, 1.8, STONE)
                m.box(x, y, 25.8, 2, 2.3, .35, TRIM)
    m.box(-6.2, 3.8, 21, 8.8, 24.4, 3, standing_seam("59857e"))
    for j, w in enumerate(m.walls(plan)):
        if j == 1:
            continue
        for z, depth, h in [(2,.38,.32), (7.5,.5,.4), (19.9,1,.75), (20.65,1.4,.35)]:
            w.box(w.length/2, z, w.length, depth, h, TRIM if z != 19.9 else "775745")
        n = [8,0,8,5,6,7,6,5][j]
        for i in range(n):
            s = (i+.5)*w.length/n
            entry = j == 5 and 2 <= i <= 4
            for k,(z,h,b) in enumerate([(2.6,4,1.85),(8.7,3.5,1.75),(14,3,1.65),(18.25,1.15,1.2)]):
                if entry and k == 0:
                    z,h,b = .5,6.4,2.5
                paint = window("ffcb88") if (entry and k == 0) or (i*7+j*5+k*3)%6 == 1 else glass("423c3d")
                if m.detail and k in (0,2):
                    w.arch(s,z,b+.45,h+.25,"87614b",.07,6)
                    w.arch(s,z,b,h,paint,.15,6)
                else:
                    w.panel(s,z,b,h,paint,.15)
                if m.detail and k < 3:
                    w.panel(s,z,.12,h,IRON,.24)
                    w.panel(s,z+h*.62,b,.11,IRON,.24)
                    w.box(s,z-.18,b+.38,.54,.18,TRIM)
                    if k == 1:
                        w.box(s,z+h+.12,b+.65,.7,.32,TRIM)
        if m.detail:
            for i in range(int(w.length)):
                w.box(i+.5,19.55,.34,.73,.44,TRIM)


def court(m):
    m.box(-21.8,3.8,-.6,22.4,24.4,.87,"ccb49d")
    for y in (-5,12.6):
        m.box(-22,y,.27,16,1.7,.46,TRIM)
        m.box(-22,y,.73,15.6,1.4,.84,"415442")
    for y in (-8,-2,.9,6.7,9.6,15.6):
        m.box(-32.4,y,.27,.86,.86,3.3,STONE)
        m.box(-32.4,y,3.57,1.12,1.12,.25,TRIM)
        if y in (.9,6.7):
            m.light(-32.4,y,4,6,"ffc17b",True)
    for y in (-3.6,11.2):
        for z in (.45,2.65):
            m.box(-32.4,y,z,.18,8.8,.16,IRON)
        if m.detail:
            for i in range(22):
                m.box(-32.4,y-4.2+.4*i,.61,.1,.1,2.42,IRON)
    for y in (-1,8.6):
        m.light(-12,y,3.8,9,"ffbc76",True)


def build(m):
    tower(m)
    houses(m)
    court(m)
