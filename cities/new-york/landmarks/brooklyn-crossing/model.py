"""Brooklyn Crossing, looking up Sixth Avenue beside the arena."""
from art import glass, metal, window, warm, clear_glass

PLACE = dict(name="Brooklyn Crossing", at=[-73.974, 40.68265], angle=-15,
             group="building", view=[-14, 3, 81, 17.43, 59, -116],
             anchor=[-15, 2, 162], detail=93, replace=[[-16, 4, 19, 26]])

# Sixth Avenue is on the right. The west side follows the arena bowl.
BASE = [(-27.6,-28.4), (-.2,-28.8), (0,0), (0,2), (3.4,2), (4,33),
        (-8,33), (-8,32), (-12,32), (-12,33.5), (-50.3,33.3),
        (-50.5,30), (-44,23.8), (-36.5,10.5), (-30.5,-6.2)]
LOW = [(-27,-28), (.2,-28), (.2,10), (-2,10), (-2,12), (4,12),
       (4,32), (-33,32), (-28,6), (-24,6), (-24,3), (-27,3)]
HIGH = [(-26,-23), (-1,-23), (-1,-2), (.8,-2), (.8,27),
        (-23,27), (-35,34), (-25,3), (-22,3), (-22,1), (-26,1)]
FRAME = metal("344454")
JOINT = glass("23384a")
DECK = "a49b8e"


def podium(m):
    m.prism(BASE, -3, 5, glass("425866"), cap=False)
    m.prism(BASE, 5, 23, "999699", cap=DECK)
    for i, w in enumerate(m.walls(BASE)):
        n = round(w.length/5.1)
        if not n or i == 2:
            continue
        if i == 1:
            w = m.wall(BASE[1], (-.036, -5))
        step = w.length/n
        for j in range(n):
            x = (j+.5)*step
            w.panel(x, .4, step-.28, 4.3, warm("726c60") if (i+j)%4 == 1 else JOINT, .08)
            for k, (z,h) in enumerate([(5.6,3.4),(9.7,3.3),(13.7,5.3),(19.8,2.6)]):
                pane = window("596472") if (i+7*j+3*k)%9 == 2 else glass("384f61")
                w.panel(x, z, step-.85, h, pane, .08)
                if m.detail:
                    w.panel(x, z, .15, h, FRAME, .17)
                    if k == 2:
                        w.panel(x, z+2.58, step-.85, .15, FRAME, .18)
            if m.detail:
                w.box(j*step, 5, .49, .36, 18, "aaa6a2", .04)
                w.panel(x, .2, .14, 4.8, FRAME, .17)
        w.panel(w.length/2, 4.8, w.length, .33, FRAME, .2)
    # Full-height entrance slot between the two gridded wings.
    m.box(.14, -1.5, 0, .64, 7, 22.85, JOINT)
    m.box(2.3, -1.5, 5, 5.5, 8.5, .61, metal("746e68"))
    if m.detail:
        for y in range(-4, 3, 2):
            m.box(.5, y-.5, .1, .12, .11, 22.6, "92989a")
            m.box(.6, y+.4, .1, .14, 1.78, 3.6, warm("8b806e"))
        m.light(3, -1, 4.65, 7, "ffcd91")


def tower(m, ring, z, top, levels, seed):
    pitch = (top-z)/levels
    m.cap(ring, z, FRAME)
    m.cap(ring, top, DECK)
    for i, w in enumerate(m.walls(ring)):
        shade = ["527e96", "6597ac", "47647e", "57879e"][(i+seed)%4]
        n = max(1, round(w.length/3.15))
        bay = w.length/n
        w.panel(w.length/2, z, w.length, top-z, glass(shade) if n>1 else JOINT, 0)
        if n == 1:
            continue
        for j in range(n):
            x = j*bay
            w.panel(x+.11, z, .22, top-z, FRAME, .09)
            if m.detail:
                w.panel(x+.43, z, .4, top-z, metal("7398a7"), .07)
                w.panel(x+bay*.69, z, .085, top-z, FRAME, .13)
            for k in range(levels):
                # Deterministic occupancy shared by the two meshes.
                code = ((seed*100000 + i*1000 + j*40 + k)*2654435761) & 0xffffffff
                code = (code ^ (code >> 16)) % 101
                if code < 14:
                    tint = warm(shade) if code < 6 else window(shade)
                    w.panel(x+.65*bay, z+k*pitch+.36, .59*bay, pitch-.65, tint, .06)
        for k in range(levels):
            if m.detail or k%3 == 0:
                w.panel(w.length/2, z+k*pitch, w.length, .18, FRAME, .11)
            if m.detail:
                w.panel(w.length/2, z+k*pitch+.19, w.length, .26, glass("45637a"), .08)
        w.panel(w.length/2, top-.25, w.length, .25, FRAME, .14)


def build(m):
    podium(m)
    m.box(-13, 2, 23, 24, 47, 1.3, JOINT, bottom=False, top=False)
    tower(m, LOW, 24.3, 78, 18, 3)
    m.box(-13, 2, 78, 21, 47, 2.75, JOINT, bottom=False, top=False)
    tower(m, HIGH, 80.75, 155.75, 26, 11)
    # Louvered plant enclosure, lounge and pool overlook Atlantic Avenue.
    m.box(-13, -8, 155.75, 22, 27, 6.25, FRAME, top="75818a", bottom=False)
    m.box(-12, 9, 155.75, 19, 7, 3.8, glass("375a72"), bottom=False)
    m.box(-12, 9, 159.55, 20, 8, .35, metal("919a9e"), bottom=False)
    m.box(-14, 20, 155.75, 19, 6, .18, "e4d9bf", bottom=False)
    m.box(-14, 20, 155.93, 18, 5, .08, glass("2eb8ca"), bottom=False)
    for w in m.walls(HIGH):
        w.panel(w.length/2, 155.75, w.length, 1.38, clear_glass("77aabb"), 0)
        w.panel(w.length/2, 157.13, w.length, .12, FRAME, 0)
    if m.detail:
        for k in range(10):
            m.box(-13, -8, 156+k*.58, 22.23, 27.23, .15, metal("596673"), top=False, bottom=False)
        for y in (-16, -8, 0):
            for x in (-18, -9):
                m.box(x, y, 162, 5, 5, .35, "939c9e", bottom=False)
                m.column(x, y, 162.35, 1.9, .25, FRAME, 12)
        for x in range(-22, -4, 3):
            m.box(x, 24.6, 155.75, 1.1, 2, .4, "eee2d0")
