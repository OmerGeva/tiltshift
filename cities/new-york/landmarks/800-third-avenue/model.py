from art import glass, metal, window, warm

PLACE = dict(name="North American Plywood Building", group="building",
             at=[-73.97135485, 40.75563498], angle=-29.15,
             view=[0, 2, 82, 17.32, 54, -37], replace=[[0, 2, 20, 32]])

# Walk the front from 49th to 50th. Both plans return around a west wing.
BASE = [(-24,-21), (15.2,-21), (15.2,26.1), (-11.8,26.1), (-11.8,-4), (-24,-4)]
SHAFT = [(-24,-14.9), (10,-14.9), (10,20.9), (-11.8,20.9), (-11.8,-4), (-24,-4)]
STEEL = metal("303644")
EDGE = metal("596574")
PANES = [glass(c) for c in ("46576b", "516478", "425365", "596979")]
ROOMS = [window(c) for c in ("a99880", "83909b", "b6a893")]


def facade(m, ring, groups, bottom, top, floors):
    pitch = (top-bottom)/floors
    for side, a in enumerate(ring):
        wall = m.wall(a, ring[(side+1)%6])
        bays = groups[side]
        span = wall.length/bays
        panel = span/4
        for row in range(floors):
            z = bottom + pitch*row
            if not m.detail:
                wall.panel(wall.length/2, z+.1, wall.length, pitch-.6, PANES[side%3], .06)
            for i in range(4*bays):
                # Adjacent desks share a room, with occasional half-drawn blinds.
                seed = (row+13)*(side+21)*137 + (i//2+9)*239 + int(bottom)*53
                key = (seed*seed//97) % 101
                occupied = key < 16 and (key != 4 or i%2)
                if occupied or m.detail:
                    paint = ROOMS[key%3] if occupied else PANES[(key+i//4)%4]
                    wall.panel((i+.5)*panel, z+.13, panel-.105, pitch-.73, paint, .12)
            if m.detail:
                wall.panel(wall.length/2, z+.025, wall.length, .065, EDGE, .15)
        for j in range(bays+1):
            width = .56 if ring is SHAFT else .82
            s = max(width/2, min(j*span, wall.length-width/2))
            wall.box(s, bottom, width, .38, top-bottom, STEEL, .12)
            if m.detail:
                wall.panel(s-width*.34, bottom, .09, top-bottom, EDGE, .33)


def build(m):
    lobby = [(-24,-21), (13.5,-21), (13.5,26.1), *BASE[3:]]
    m.prism(lobby, -.4, 6, glass("304354"), cap=False)
    m.prism(BASE, 6, 54.6, STEEL, cap="818991", bottom=True)
    front = m.wall(BASE[1], BASE[2])
    module = front.length/7
    for j in range(8):
        front.box(j*module, 0, 1, 1.15, 6, STEEL, -.48)
        if j == 7:
            break
        s = (j+.5)*module
        front.panel(s, .45, module-1, 4.6, window("928671") if j==3 else PANES[1], -1.64)
        if m.detail:
            for k in (-1,0,1):
                front.box(s+k*1.35, .1, .11, .16, 5, STEEL, -1.54)
            front.box(s, 3.3, module-1, .16, .13, EDGE, -1.54)
            front.box(s, 5.84, 2, .26, .12, warm("ffda96"), -.75)
    facade(m, BASE, [6,7,4,5,2,3], 7.35, 53.4, 12)
    m.prism(SHAFT, 54.6, 164, STEEL, cap="889098")
    facade(m, SHAFT, [6,6,4,4,2,2], 54.6, 158.6, 28)

    core = [(-24,-14.9), (-3.8,-14.9), (-3.8,-7.1), (-4.75,-7.1),
            (-4.75,8.7), (-11.8,8.7), (-11.8,-4), (-24,-4)]
    m.prism(core, 164, 167.1, STEEL, cap="707987")
    m.box(-8.275, 7, 167.1, 7.05, 3.4, 1.4, EDGE, bottom=False)
    # Screen wraps the exposed deck, leaving the lift core solid.
    for i,(a,b) in enumerate(zip(SHAFT, SHAFT[1:]+SHAFT[:1])):
        wall = m.wall(a,b)
        if i < 4:
            start = 20.2 if i==0 else 0
            end = 12.2 if i==3 else wall.length
            wall.box((start+end)/2, 164, end-start, .38, 3.1, STEEL, -.19)
        n = round(wall.length/2)
        wall.row(n, 158.85, 7.65, wall.length/n-.24, metal("171f2b"), out=.09)
        if m.detail:
            for k in range(15):
                wall.panel(wall.length/2, 159+k*.49, wall.length, .085, EDGE, .14)
            wall.box(wall.length/2, 166.85, wall.length, .52, .28, EDGE, -.07)
    if m.detail:
        for y in (-9,-3,3,9,15):
            m.box(3, y, 164, 4, 4, .8, EDGE, bottom=False)
            m.column(3, y, 164.8, 1.55, .25, STEEL, 12)
