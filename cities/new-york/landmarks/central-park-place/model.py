"""Central Park Place, with folded window bays around an offset octagonal crown."""
from art import glass, metal, rectangle, window

PLACE = dict(name="Central Park Place", at=[-73.9830131, 40.76710638],
             angle=-28.98, group="tower", anchor=[-6.7, 2.4, 192],
             view=[-2, 1, 97, 17.24, 59, -24], detail=65,
             replace=[[0, 0, 6, 6]])

MINT = metal("aec8c1")
EDGE = metal("d5e2d8")
FRAME = metal("597575")
PANE = glass("506976")
DECK = metal("819591")

# Counterclockwise outlines starting at the southwest bay.
SOUTH = [(-14.6,-9.6), (-13,-11.2), (-11.3,-11.2), (-9.9,-9.7),
         (-9.9,-8.5), (-3.4,-8.5), (-3.4,-9.7), (-2,-11.1),
         (-.6,-11.1), (.8,-9.7), (.8,-7.5), (5,-7.5)]
EAST = [(8.8,.3), (10.4,1.7), (10.4,3.3), (8.8,4.7)]
NORTH = [(5,14), (-2.9,14), (-2.9,13), (-10.2,13), (-10.2,14), (-14.6,14)]
LOW = SOUTH + [(5,-9.6), (9,-9.6), (9,-6.7), (10.2,-6.7), (11.4,-5.4),
               (11.4,-3.8), (10.2,-2.3), (9.4,-2.3), (9.4,.8),
               *EAST[1:3], (9.4,4.2), (9.4,7.2), (10.1,7.2),
               (11.4,8.6), (11.4,10.2), (10.1,11.7), (9,11.7), (9,14)] + NORTH
HIGH = SOUTH + [(5,-6.3), (6.8,-6.3), (6.8,-2.1), (8.8,-2.1)] + EAST + [
    (8.8,7.3), (7,7.3), (7,10.7), (5,10.7)] + NORTH
TOP = [(-14.6,-6.3), (5,-6.3), (5,-2.1), (8.8,-2.1)] + EAST + [
    (8.8,7.3), (5,7.3), (5,11.2), (-14.6,11.2)]


def apartments(m, ring, base, top, rows, first):
    m.prism(ring, base, top, MINT, DECK)
    step = (top-base)/rows
    for side, wall in enumerate(m.walls(ring)):
        span = wall.length
        if span < 1.25:
            continue
        folded = span < 2.5
        n = max(1, round(span/2.4))
        pitch = span/n
        width = pitch - (.13 if folded else .55)
        if not m.detail and span >= 1.85:
            for i in range(rows):
                wall.panel(span/2, base+(i+.25)*step, span-.22, step*.53, PANE, .06)
        for j in range(n):
            x = (j+.5)*pitch
            for i in range(rows):
                floor = first+i
                seed = (floor*71 + side*43 + j*137 + 11*floor*side + floor*floor*3) % 101
                occupied = seed < 16
                if m.detail or occupied:
                    tint = window("6b7b7c") if occupied else PANE
                    wall.panel(x, base+(i+.23)*step, width, step*.61, tint, .13)
            if m.detail and not folded:
                wall.panel(x, base, .076, top-base, FRAME, .19)
        if folded:
            wall.panel(.045, base, .09, top-base, EDGE, .17)
        if m.detail:
            wall.panel(span/2, top-.32, span, .26, EDGE, .09)


def podium(m):
    site = rectangle(0, 0, 30.36, 29.42)
    m.prism(site, 0, 6.18, FRAME, False)
    m.prism(site, 6.4, 23.2, MINT, DECK)
    for k, wall in enumerate(m.walls(site)):
        for j in range(9):
            x = (j+.5)*wall.length/9
            wall.panel(x, .35, 2.91, 4.55, window("48606a") if j%4==1 else PANE, .12)
            if m.detail:
                wall.panel(x, .35, .11, 4.55, EDGE, .21)
            for i in range(5):
                tint = window("718080") if (i*3+j*5+k)%8==0 else PANE
                wall.panel(x, 7.2+i*3.25, 1.05 if j in (2,6) else 2.34, 1.85, tint, .11)
        if m.detail:
            wall.box(wall.length/2, 23.94, wall.length, .1, .1, FRAME, -.18)
            for j in range(13):
                wall.box((j+.5)*wall.length/13, 23.2, .09, .09, .75, FRAME, -.18)
    m.box(0, 0, 6.18, 30.66, 29.75, .22, EDGE)
    m.box(-5, -16.35, 3.88, 5.3, 3.55, .41, metal("268375"))
    for x in (-7.45, -2.55):
        m.box(x, -17.85, 0, .14, .14, 3.88, FRAME)


def build(m):
    podium(m)
    apartments(m, LOW, 23.2, 93.4, 22, 6)
    apartments(m, HIGH, 93.4, 166, 23, 28)
    apartments(m, TOP, 166, 174, 2, 51)
    apartments(m, rectangle(-4.8, 2.45, 19.6, 17.5), 174, 177, 1, 53)
    apartments(m, rectangle(-6.8, 2.45, 15.6, 17.5), 177, 180.8, 1, 54)

    # Stacked open balconies flanking the highest east-facing bay.
    for y in (-4.25, 9.35):
        for i in range(4):
            z = 118.6+i*12.63
            m.box(8, y, z, 2.55, 3.85, .31, FRAME)
            m.box(9.19, y, z+.31, .14, 3.85, .86, MINT)

    crown = [(-14.6,-1.5), (-10.5,-5.6), (-2.9,-5.6), (1.2,-1.5),
             (1.2,6.4), (-2.9,10.4), (-10.5,10.4), (-14.6,6.4)]
    m.prism(crown, 180.8, 191.4, EDGE, DECK)
    for j, w in enumerate(m.walls(crown)):
        if j%2:
            w.panel(w.length/2, 181, w.length-.28, 2.3, FRAME, .09)
            w.panel(w.length/2, 183.6, w.length-.28, 6.9, metal("8baaaa"), .09)
            if m.detail:
                for i in range(1, 6):
                    w.panel(w.length*i/6, 183.6, .1, 6.9, MINT, .18)
        else:
            for z in (181.3, 184.7, 187.8):
                w.row(2, z, 2.22, 2.1, FRAME, out=.11)
    m.box(-6.7, 2.4, 191.4, 6, 5, .14, FRAME, bottom=False)
