"""3 Park Avenue and the school at its foot. Local axes follow the streets."""
from math import cos, sin, radians
from art import brick, glass, metal, window

PLACE = dict(name="3 Park Avenue", at=[-73.9810746, 40.7465102], angle=-29,
             group="tower", view=[-3, 0, 82, 17.25, 54, 83], detail=72,
             replace=[[7.6, .2, 12, 12]])

clay = brick("bd714a")
pier = brick("d28b55")
school = brick("aa6544")
bronze = metal("473936")
pane = glass("425363")
roof = metal("827970")
plant = metal("c2bdb0")
lights = [window("ffcf8d"), window("ffe6b8")]


def school_base(m):
    outline = [(4, -25.5), (36.5, -25.5), (36.5, 26), (.5, 25),
               (-3, 28), (-29, 3), (-25.5, -2.5), (-30, -8),
               (-12.5, -25.5), (-7.8, -21), (-3.5, -24), (0, -20), (4, -23)]
    m.prism(outline, 0, 48.2, school, cap=roof)
    # Stepped service terraces facing the back of the lot.
    for lo, hi, h in [(-18.5, -7, 50), (-7, 7.5, 53), (7.5, 25, 49.8)]:
        m.box(28, (lo+hi)/2, 48.2, 16.8, hi-lo, h-48.2, clay, top=roof, bottom=False)
    walls = m.walls(outline)
    for side, count in [(0, 12), (2, 13), (7, 9)]:
        w = walls[side]
        step = w.length/count
        for row in range(8):
            for i in range(count):
                key = (i*37 + row*19 + i*row*11 + side*23) % 61
                if key > (19 if side in (0, 2) else 10):
                    continue
                x, z = step*(i+.5), 13+row*4.25
                if m.detail:
                    w.panel(x, z-.2, 1.68, 2.74, bronze, .07)
                w.panel(x, z, 1.35, 2.36, lights[0] if key == 2 else pane, .14)
        w.panel(w.length/2, .2, w.length-.5, 10.5, bronze, .06)
        for i in range(5):
            s = .75 + (w.length-1.5)*i/4
            w.box(s, 0, 1.5, 1.2, 11, clay, .42)
            if i < 4:
                w.panel(s+(w.length-1.5)/8, .3, (w.length-1.5)/4-1.5,
                        4.6, glass("39454a"), .16)
        if m.detail:
            for z in (11, 44, 46.5):
                w.panel(w.length/2, z, w.length, .22, brick("874934"), .09)
    # Park Avenue lobby and cantilevered canopy.
    w = walls[4]
    for x in (3.7, 32.3):
        for i in range(8):
            w.panel(x, 13+4.2*i, 1.55, 2.8, pane, .12)
    for x in (11.4, 18, 24.6):
        w.panel(x, 12, .68, 34, bronze, .1)
    w.panel(18, .15, 21, 10, glass("789399"), .32)
    for i in range(4):
        w.box(8.1+i*6.6, 0, 1.1, 1.7, 11.4, metal("9a9188"), 1)
    w.box(18, 8.5, 22, 6, .48, plant, 3)
    if m.detail:
        for i in range(12):
            w.panel(8.9+i*1.65, .35, .12, 8, bronze, .46)
        for i in range(3):
            m.light(*w.xy(11.4+6.6*i, 2.5), 7.9, 8, "ffd3a2", True)
    for y, z in [(-12, 50), (0, 53), (15, 49.8)]:
        m.box(30, y, z, 7, 8, 2.4, roof, top=plant, bottom=False)
        m.column(30, y, z+2.4, 2.8, .6, bronze, 12)
        if m.detail:
            m.column(30, y, z+3, .7, .3, plant, 10)
            for i in range(4):
                m.box(35, y-3+i*2, z, 1.5, 1.6, 1.3, plant)


def tower_face(m, w, side):
    # The projecting bays stop below the screen. Four tapered ribs continue up.
    w.box(17.6, 48, 24.6, 3.9, 106, clay, 1.9)
    for x in (5.9, 13.7, 21.5, 29.3):
        w.box(x, 48, 1.44, 4.65, 106, pier, 2.25, top=False)
        def section(depth):
            return [w.xy(x-.72, depth), w.xy(x+.72, depth),
                    w.xy(x+.72, 0), w.xy(x-.72, 0)]
        m.prism(section(4.575), 154, 168.6, pier, roof=section(1.55))
    for bay in range(3):
        x = 9.8+7.8*bay
        w.panel(x, 51, 6.4, 100.8, bronze, 3.94)
        for floor in range(29):
            z = 51.45 + floor*3.46
            w.panel(x, z, 6.32, 2.55, pane, 4.04)
            for col in range(5):
                key = (side*71 + bay*13 + floor*47 + col*31 +
                       floor*col*5 + bay*floor*17 + floor**2*7) % 101
                if key < 13:
                    w.panel(x+(col-2)*1.26, z+.04, 1.14, 2.45, lights[key%2], 4.15)
        if m.detail:
            for i in (-1.5, -.5, .5, 1.5):
                w.panel(x+i*1.26, 51, .13, 100.8, metal("786359"), 4.2)
            w.panel(x, 152, 6.35, .22, pier, 4)
    for x in (3.92, 31.28):
        for floor in range(29):
            w.panel(x, 51.45+floor*3.46, 2.65, 2.55, glass("303e50"), .12)
    w.box(17.6, 162.7, 35.2, .55, 5.9, clay, -.275)
    if m.detail:
        w.box(17.6, 168.6, 35.3, .68, .15, metal("dfaa77"), -.275)


def build(m):
    school_base(m)
    a = radians(44.5)
    def local(x, y):
        return (-3.3+x*cos(a)-y*sin(a), .4+x*sin(a)+y*cos(a))

    core = [local(-17.6, -17.6), local(17.6, -17.6),
            local(17.6, 17.6), local(-17.6, 17.6)]
    m.prism(core, 48, 162.7, clay, cap=roof)
    for side, wall in enumerate(m.walls(core)):
        tower_face(m, wall, side)
    m.box(*local(-5, 0), 162.7, 9, 10, 3.7, roof, a, top=plant)
    for x in (-14, 14):
        for i in range(6):
            p = local(x, -12+i*4.8)
            m.box(*p, 162.7, 4, 4, 2.75, plant, a, bottom=False)
            if m.detail:
                m.column(*p, 165.45, 1.46, .24, bronze, 12)
                m.column(*p, 165.69, .42, .15, roof, 8)
