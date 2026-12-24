"""515 Park Avenue, with terraces receding toward the southeast lot line."""
from math import cos, sin, pi
from art import ashlar, brass, brick, glass, metal, rectangle, warm

PLACE = dict(name="515 Park Avenue", at=[-73.96916347, 40.76322868],
             angle=-29.02, group="tower", detail=90, replace=[[0, 0, 6, 6]],
             view=[0, 0, 81, 17.48, 41, 108], anchor=[5, -4, 163.2])

STONE = ashlar("ebdfc9")
TRIM = "f6ebd3"
FIELD = brick("bf9e79")
SHADE = "987c63"
BRONZE = brass("ac8552")


def portal(m):
    # Barrel canopy over the Park Avenue doors
    for side in (-1, 1):
        m.box(-9.18, side*3.55, 0, .58, 1.18, 7.6, STONE)
        m.column(-12.6, side*1.86, 0, .08, 3.55, BRONZE, 8)
        if m.detail:
            for k in (-1, 0, 1):
                m.box(-9.49, side*3.55+k*.29, .3, .12, .13, 6.9, TRIM)
            m.box(-9.38, side*2.64, 0, .86, 1.32, .63, STONE)
            m.box(-9.38, side*2.64, .63, .8, 1.24, .34, "42533a")
    m.box(-9.17, 0, 7.6, .95, 8.6, .5, TRIM)
    m.box(-9.04, 0, 0, .27, 5.7, 5.6, BRONZE)
    for y in (-1.89, -.63, .63, 1.89):
        m.box(-9.2, y, .24, .09, 1.1, 3.12, warm("534539"))
        m.box(-9.2, y, 3.56, .09, 1.1, 1.83, glass("554d43"))
    for i in range(10):
        def point(j, x, drop=0):
            a = (j-5)*pi/14
            return (x, 2.1*sin(a), 3.19+1.25*cos(a)-drop)
        m.quad(point(i, -13), point(i, -9.23), point(i+1, -9.23),
               point(i+1, -13), metal("676766"))
        m.quad(point(i, -13), point(i+1, -13), point(i+1, -13, .32),
               point(i, -13, .32), "757575")


def build(m):
    # West, east, south, north, roof, storeys, short and long facade bays
    tiers = [
        (-8.94, 8.94, -14.1, 14.1, 46.9, 12, 4, 6),
        (-5.4, 8.94, -14.1, 8.85, 103.7, 15, 3, 5),
        (-3.3, 8.94, -14.1, 6.85, 146.9, 12, 2, 5),
        (-1.3, 8.94, -12.4, 4.1, 154.2, 2, 1, 4),
        (.8, 8.94, -10, 1.4, 163.2, 1, 1, 2),
    ]
    z = floor = 0
    for t, (west, east, south, north, top, rows, short, long) in enumerate(tiers):
        x, y = (west+east)/2, (south+north)/2
        w, d = east-west, north-south
        plan = rectangle(x, y, w, d)
        step = (top-z)/rows
        m.box(x, y, z, w, d, top-z-.55, STONE if t>=3 else FIELD,
              top=False, bottom=False)
        m.box(x, y, top-.55, w+.85, d+.85, .55, TRIM)
        m.box(x, y, top-.84, w+.46, d+.46, .29, SHADE, top=False)
        for side, wall in enumerate(m.walls(plan)):
            n = long if side%2 else short
            pitch = (wall.length-1.8)/n
            for end in (0, wall.length):
                wall.box(end+(.77 if not end else -.77), z, 1.54, .29,
                         top-z-.84, STONE, .07, top=False)
            if not t:
                wall.panel(wall.length/2, 0, wall.length, 11.6, STONE, .045)
            for j in range(1, n):
                s = .9+j*pitch
                wall.box(s, top-min(2, rows)*step, .85, .25, min(2, rows)*step-.84, STONE, .09)
                if not t:
                    wall.box(s, 0, .92, .32, 12, STONE, .1)
                    wall.box(s, 11.1, 1.2, .48, 1.05, TRIM, .13)
            for i in range(rows):
                base = z+i*step
                if m.detail:
                    for s in (.77, wall.length-.77):
                        wall.box(s, base+.12, 1.66, .38, .19, TRIM, .1)
                for j in range(n):
                    if side==3 and floor+i<2 and j in (2, 3):
                        continue
                    s = .9+(j+.5)*pitch
                    width = min(pitch*.66, 3.36)
                    h = 2.22 if t<4 else 3.35
                    sill = base+(.64 if t<4 else 2.3)
                    key = (floor+i)*37+side*71+j*17
                    on = (key*key+31*key+side)%101 < 23 and t<4
                    pane = warm("69777b") if on else glass("526572")
                    wall.panel(s, sill, width, h, pane, .115)
                    if m.detail:
                        wall.panel(s, sill, .105, h, STONE, .17)
                        wall.panel(s, sill+h*.69, width, .095, STONE, .18)
                        wall.panel(s, sill-.22, width+.24, .22, TRIM, .15)
                        wall.panel(s, sill+h, width+.12, .15, SHADE, .14)
            if m.detail and t<4 and side>=2:
                for height in (.15, .88):
                    wall.box(wall.length/2, top+height, wall.length, .15, .12, STONE)
                for j in range(n*4+1):
                    wall.box(wall.length*j/(n*4), top, .12, .12, .88, STONE)
        floor += rows
        z = top
    portal(m)
