"""Bender Arena at American University, with its attached west annex.

+Y runs along the hall, from the service road to the north end. The hall is a
windowless brick box. The annex carries the street-level doors and glazing.
"""
from art import brick, glass, metal, rectangle, warm, window
from architecture import mechanical

HALL = [(-25.6, -40.0), (25.6, -40.0), (25.6, 40.4), (-25.6, 40.4)]
ROOF = 14.33       # surveyed median roof elevation
WING = 8.6         # two storeys, estimated
UPPER = 12.9       # set-back third level, from the reported 51 ft
FOOT = -6.0        # walls continue below the sloping grade

PLACE = dict(
    name="Bender Arena",
    at=[-77.08998015, 38.93781857],
    angle=-33.758,
    group="stadium",
    detail=58,
    replace=[[-8, 1, 24, 50]],
    view=[-8, 4, 5, 17.95, 55, 152],
    anchor=[0, 0, 16],
)

tan = brick("bfa585")
red = brick("8c6453")
course = "6d4d41"
coping = metal("4d5052")
panel = metal("969b9d")
frame = metal("595f63")
white = "cdcfcb"
gravel = "bfc0bb"
dark = [glass("4f6b78"), glass("5a7480"), glass("48626f")]


def pane(i, floor, face):
    """A few occupied rooms, identical at both levels of detail."""
    k = (i*7+floor*5+face*3) % 11
    if k == 2:
        return warm("6f756f")
    if k == 6:
        return window("667780")
    return dark[k % 3]


def curb(m, ring, z, rise, wide, tint):
    """Raised roof edge as one closed profile, with its inner face."""
    x0, y0 = ring[0]
    x1, y1 = ring[2]
    inner = [(x0+wide, y0+wide), (x1-wide, y0+wide), (x1-wide, y1-wide), (x0+wide, y1-wide)]
    m.sides(ring, z, ring, z+rise, tint)
    m.cap(ring, z+rise, tint, [inner[::-1]])
    m.sides(inner[::-1], z, inner[::-1], z+rise, tint)


def glazed(m, w, s, width, lights, i, face, grade, door=False):
    """A tall metal bay between brick piers, with stacked windows."""
    w.panel(s, grade, width, 6.75-grade, panel, .05)
    left = s-width/2
    for j, (at, size) in enumerate(lights):
        u = left+width*at
        v = width*size
        w.panel(u, 4.15, v, 2.45, pane(i+j, 1, face), .11)
        low = grade+3.05 if door else grade+.45
        w.panel(u, low, v, 1.95-low, pane(i+j, 0, face), .11)
        if door:
            w.panel(u, grade+.05, v, 2.4, glass("536b75"), .11)
        if not m.detail:
            continue
        w.panel(u, 5.72, v, .09, frame, .16)
        if v > 1.1:
            w.panel(u, 4.15, .09, 2.45, frame, .17)
            w.panel(u, low, .09, 1.95-low, frame, .17)
            if door:
                w.panel(u, grade+.05, .1, 2.4, frame, .17)
        if not door:
            w.panel(u, .1, v, .09, frame, .16)
    if m.detail:
        for side in (-1, 1):
            w.box(s+side*(width/2+.05), grade, .13, .3, 6.9-grade, frame, .12)
    if door:
        w.box(s, grade+2.62, width+.7, 1.7, .32, coping, .86)


def hall(m):
    m.prism(HALL, FOOT, ROOF, tan, white)
    curb(m, HALL, ROOF, .5, .55, coping)
    faces = m.walls(HALL)
    north, south = faces[2], faces[0]
    if m.detail:
        for w in (north, south, faces[1], faces[3]):
            n = round(w.length/10.2)
            for j in range(1, n):
                w.panel(w.length*j/n, FOOT, .07, ROOF-FOOT, "ae957a", .03)

    # Low areaway and service doors at the north corner.
    m.box(-22.8, 41.25, FOOT, 12.3, 1.7, FOOT*-1+.35, tan, top=gravel)
    m.box(-11.6, 41.25, FOOT, 10.1, 1.7, FOOT*-1+1.1, tan, top=gravel)
    # The road rises beside the south end, so each door sits at its own grade.
    for s, z, wide, tall in ((9, -.75, 4.2, 3.5), (16, -.35, 4.2, 3.5), (34, .9, 2.2, 2.5)):
        south.panel(s, z, wide, tall, metal("80878a"), .07)
        if m.detail:
            for j in range(1, 5):
                south.panel(s, z+tall*j/5, wide, .06, frame, .11)
        south.box(s, z+tall+.15, wide+.8, 1.3, .22, coping, .65)
        m.light(*south.xy(s, 1.5), z+tall, 3.8, "ffd3a0")

    # Long packaged units sit on the bare membrane, around a raised duct deck.
    deck = metal("747c80")
    m.box(5.2, 1.0, ROOF, 4.6, 31, .72, deck, bottom=False)
    for x, y in ((-14, 19), (1, 19.2), (11.6, 2), (-14, -17), (1, -17.2)):
        z = ROOF+(.72 if x == 1 else .35)
        m.box(x, y, z, 11.2, 2.5, 2.1, metal("adb2b2"), top="c2c6c4")
        m.box(x-4.3, y, z+2.1, 2.4, 2.5, .65, metal("959c9e"), bottom=False)
        if m.detail:
            m.box(x, y, ROOF, 10.4, 1.9, z-ROOF, frame, top=False, bottom=False)
            for side in (-1, 1):
                for j in range(6):
                    m.box(x-4.4+j*1.76, y+side*1.29, z+.3, .1, .08, 1.5, frame, bottom=False)
            for j in range(3):
                m.column(x+1+j*1.6, y, z+2.1, .52, .16, "4d565a", 10)
    if m.detail:
        for j in range(8):
            m.box(5.2, -12.5+j*3.85, ROOF+.72, 4.5, .1, .1, frame, bottom=False)
        for x, y in ((-20, 31), (-6, 32), (14, 30), (20, 12), (18, -12), (-21, 2), (-8, -31), (16, -30)):
            m.column(x, y, ROOF, .24, .7, "aeb2b0", 8)
        m.box(20, 34, ROOF, 1.5, 1.2, .55, "b1b5b3", bottom=False)


def annex(m):
    x0, x1 = -44.25, -25.6
    y0, y1 = -34.5, 26.7
    low, high = -4.4, 2.2   # low link between the two masonry blocks
    blocks = [rectangle((x0+x1)/2, (y0+low)/2, x1-x0, low-y0),
              rectangle((x0+x1)/2, (high+y1)/2, x1-x0, y1-high)]
    grade = -2.55  # sampled terrain along the west side
    for b, ring in enumerate(blocks):
        m.prism(ring, FOOT, WING, red, white)
        curb(m, ring, WING, .42, .4, coping)
        walls = m.walls(ring)
        for f in (0, 2, 3):
            w = walls[f]
            if (b == 0 and f == 2) or (b == 1 and f == 0):
                continue
            if f == 3:
                n = 6 if b == 0 else 5
                step = (w.length-2.2)/n
                for i in range(n):
                    s = 1.1+step*(i+.5)
                    glazed(m, w, s, step-1.35, [(.2, .28), (.68, .52)], i+b*4, 3, grade)
                doors = (1.1+step*1.0, step*1.9) if b else (1.1+step*4.0, step*1.9)
                w.box(doors[0], .75, doors[1], 1.5, .3, coping, .75)
                m.light(*w.xy(doors[0], 1.8), .5, 5.5, "ffd2a0")
            else:
                # Left to right from outside: narrow bay, triple doors, corner bay.
                plan = [(2.5, 2.7, [(.3, .5), (.8, .24)], False),
                        (8.5, 6.6, [(.17, .25), (.5, .25), (.83, .25)], True),
                        (15.2, 4.0, [(.17, .26), (.68, .52)], False)]
                if f == 0:
                    plan = [(w.length-s, a, c, d) for s, a, c, d in plan]
                for i, (s, a, c, d) in enumerate(plan):
                    glazed(m, w, s, a, c, i*2+b, f, -1.85 if f == 0 else -2.2, d)
                m.light(*w.xy(plan[1][0], 2), .2, 6.5, "ffd2a0")
            w.panel(w.length/2, 7.42, w.length, .1, course, .07)
            if m.detail:
                for z in (7.12, 7.72, -1.45, -1.05):
                    if z > 0:
                        w.panel(w.length/2, z, w.length, .07, course, .05)

    # Plain low link, with a terrace over it.
    m.box((x0+1.1+x1)/2, (low+high)/2, FOOT, x1-x0-1.1, high-low, 11.4, "c9c6bc", top=gravel)
    link = m.wall((x0+1.1, high), (x0+1.1, low))
    for i in range(2):
        link.panel(1.9+i*2.8, -1.8, 1.5, 3.7, dark[i], .06)
    if m.detail:
        link.box(link.length/2, 6.35, link.length, .05, .06, frame, -.15)
        for j in range(5):
            link.box(.3+j*1.5, 5.4, .05, .05, .95, frame, -.15)

    # Glazed third level behind the terrace, under a broad flat roof.
    a, b, c, d = -40.6, x1, -30.6, -3.0
    top = rectangle((a+b)/2, (c+d)/2, b-a, d-c)
    m.prism(top, WING, UPPER-.4, panel, cap=False)
    m.box((a+b)/2-.45, (c+d)/2, UPPER-.4, b-a+.9, d-c+1.8, .4, coping, top=white)
    for f in (0, 2, 3):
        w = m.walls(top)[f]
        n = max(3, round(w.length/3.1))
        for i in range(n):
            w.panel(w.length*(i+.5)/n, WING+1.0, w.length/n*.8, 2.5, pane(i, 2, f), .06)
            if m.detail:
                w.panel(w.length*(i+.5)/n, WING+1.0, .08, 2.5, frame, .11)
    mechanical(m, -35.5, -20, UPPER, 5.5, 4.2, 1.5, "a4a9aa", vents=2)

    # Recessed roof plant beside the hall wall on the north block.
    well = rectangle(-29.8, 13.6, 7.0, 17.0)
    m.prism(well, WING, WING+1.35, panel, gravel)
    if m.detail:
        for y in (8, 13, 18):
            m.box(-29.8, y, WING+1.35, 2.8, 2.6, 1.05, metal("a5abab"), bottom=False)
            m.column(-29.8, y, WING+2.4, .85, .14, "4d565a", 12)


def build(m):
    hall(m)
    annex(m)
