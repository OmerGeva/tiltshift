"""Three Lincoln Center. Local north follows Amsterdam Avenue."""
from art import ashlar, glass, metal, rectangle, warm, window

PLACE = dict(name="Three Lincoln Center", at=[-73.984296, 40.774458],
             angle=-29.2, group="building", view=[0, 0, 92, 17.35, 62, 154],
             anchor=[0, 0, 184], detail=48, replace=[[0, 0, 12, 22]])

STONE = ashlar("d6c9bb")
FRAME = metal("393942")
ROSE = metal("ba9187")
SILVER = metal("c8cacc")
BASE = rectangle(.56, -.75, 22.72, 38.1)
SHAFT = [(-10.8, -19.8), (8.6, -19.8), (11.92, -16.48),
         (11.92, 18.3), (-7.48, 18.3), (-10.8, 14.98)]


def podium(m):
    # Two walls abut the retained survey podium.
    m.prism(BASE, -.6, 41.6, STONE, cap="998f85")
    for side, w in enumerate(m.walls(BASE)):
        if side < 2:
            continue
        count = 4 if side == 2 else 7
        bay = (w.length - 1.6) / count
        for j in range(count):
            s = .8 + (j + .5)*bay
            door = side == 2 and j == 0
            w.panel(s, .2, bay-.65, 5.2, FRAME)
            for k in (-1, 0, 1):
                w.panel(s+k*1.3, .35, 1.19, 4.4,
                        warm("856655") if door else glass("434854"), .09)
            for floor in range(9):
                z = 6.5 + floor*3.8
                width = bay*(.69 if floor < 6 else .85)
                height = 2.55 if floor < 6 else 1.85
                tint = window("555051") if (j*7+floor*3+side)%9 == 0 else glass("393b41")
                w.panel(s, z, width, height, tint, .06)
                if m.detail:
                    for k in (-1, 1):
                        w.panel(s+k*width/6, z, .1, height, FRAME, .12)
                    w.box(s, z-.14, width+.16, .27, .14, "b6a398")
        for z in (5.6, 28.9, 40.9):
            w.box(w.length/2, z, w.length, .38, .28, metal("a89688"))
    m.box(8.7, 19.75, 4.7, 6.2, 3.4, .45, FRAME)
    if m.detail:
        m.box(8.7, 21.48, 4.85, 6.2, .15, .25, SILVER)
        for x in (6.1, 11.3):
            m.beam((x, 18.4, 6.8), (x, 21.2, 5.15), .055, FRAME, 6)


def apartments(m):
    # The diagonal corner windows start several courses above the stone.
    m.prism(BASE, 41.6, 62.6, glass("42515d"), cap="85868a")
    m.prism(SHAFT, 62.6, 176.1, glass("42515d"), cap="939497")
    for ring, first, last in ((BASE, 0, 7), (SHAFT, 7, 44)):
        for side, w in enumerate(m.walls(ring)):
            length = w.length
            n = round(length / 3.15)
            step = length/n
            for floor in range(first, last):
                z = 41.6 + floor*3
                w.panel(length/2, z, length, .92, ROSE, .052)
                if m.detail:
                    w.panel(length/2, z+.71, length, .21, SILVER, .075)
                    w.panel(length/2, z+2.52, length, .085, FRAME, .085)
                for j in range(n):
                    seed = (floor*157 + j*67 + side*37 + floor*j*13) % 101
                    if seed < 16:
                        tint = warm("655450") if seed < 6 else window("505860")
                    elif m.detail:
                        tint = glass(("51616b", "354756", "485562")[seed % 3])
                    else:
                        continue
                    w.panel((j+.5)*step, z+1.02, step-.18, 1.84, tint, .05)
            if m.detail:
                for j in range(n*2):
                    w.panel((j+.5)*step/2, 41.6+3*first, .065, 3*(last-first), FRAME, .1)
            if first:
                if length > 30:
                    w.panel(step*4, 62.6, .46, 113.5, FRAME, .14)
                w.box(length/2, 173.6, length, .26, 1.95, ROSE)
                w.box(length/2, 175.55, length, .35, .55, SILVER)


def crown(m):
    # L-shaped mechanical room beside the open screened roof well.
    core = [(-8.2, -10.3), (-.4, -10.3), (-.4, -8.4), (3.5, -8.4),
            (3.5, 1.3), (8, 1.3), (8, 15.1), (-6.6, 15.1), (-8.2, 13.6)]
    screen = [(-8.2, -10.3), (-8.2, -16.2), (6.3, -16.2), (8, -14.5),
              (8, 1.3), (7.6, 1.3), (7.6, -14.3), (6.1, -15.8),
              (-7.8, -15.8), (-7.8, -10.3)]
    m.prism(core, 176.1, 183.4, metal("79777b"), cap="b9b7b2")
    m.prism(screen, 176.1, 183.2, metal("928b88"))
    if m.detail:
        for w in m.walls(core):
            if w.length > 6:
                for i in range(6):
                    w.panel(w.length/2, 178+i*.56, w.length-1.4, .31, FRAME, .08)
        for x in (-5, 0, 5):
            m.box(x, -13, 176.1, 4, 4, .65, FRAME)
            m.column(x, -13, 176.75, 1.65, .46, SILVER, 12)
            m.column(x, -13, 177.21, 1.36, .1, FRAME, 12)


def build(m):
    podium(m)
    apartments(m)
    crown(m)
