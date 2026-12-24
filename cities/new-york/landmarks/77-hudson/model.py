"""77 Hudson, the east tower at Hudson Greene."""
from art import glass, metal, warm, window

PLACE = dict(name="77 Hudson", at=[-74.03498376, 40.71464941], angle=-10.6,
             group="tower", view=[0,-4,78,17.4,58,-72], detail=88,
             anchor=[-3,-4,155], replace=[[1,-5,44,58],[0,-32,45,7]])

TRIM = metal("c0cdca")
DEEP = glass("25495d")
ICE = glass("609fae")
BLUE = glass("367fa0")
SEA = glass("489496")
# Start at the southern point and follow the river side northward.
PLAN = [(-5,-30), (3,-26), (3,-24.5), (10,-21), (10,-19),
        (15,-16), (18,-9), (18,-1), (15,6), (10,9), (9,13),
        (1,14), (0,17), (-7,21), (-12,18), (-16,12),
        (-16,-3), (-14.8,-4), (-14.8,-22), (-11,-26)]
TINT = [SEA, DEEP, ICE, DEEP, BLUE, BLUE, BLUE, BLUE, ICE, DEEP,
        SEA, DEEP, BLUE, SEA, ICE, BLUE, DEEP, SEA, BLUE, SEA]


def frontage(m, ring, height):
    m.prism(ring, 0, height, glass("345465"), "879293")
    for face, wall in enumerate(m.walls(ring)):
        w = wall.length
        mid = w / 2
        wall.box(mid, height, w, .35, .78, TRIM, -.2)
        bays = round(w / 4)
        step = w / bays
        wall.panel(mid, 5, w, height-5, glass("47788a"), .08)
        wall.panel(mid, height-.8, w, .8, TRIM, .16)
        for i in range(1, 10):
            z = 5 + i*(height-5)/10
            wall.panel(mid, z, w, .44, metal("769095"), .15)
        for i in range(bays):
            s = (i+.5)*step
            wall.panel(s, .35, step-.35, 4, window("68929e") if (i+face)%3==0 else DEEP, .12)
            if m.detail:
                wall.panel(s, 1, .11, 3.4, TRIM, .21)
                wall.panel(s, 3.5, step-.3, .12, TRIM, .22)
                wall.panel(s-step/2+.12, 5, .16, height-5, metal("88a5a9"), .23)
        for s in (1.4, w-1.4):
            wall.box(s, 0, 2.55, .54, height+.24, "af7158", .22)
        if m.detail:
            wall.box(mid, 4.65, w, .6, .35, TRIM, .25)
            for i in range(10):
                wall.panel(mid, 5.7+i*(height-5)/10, w, .14, DEEP, .19)
        if face == 1:
            wall.box(mid, 0, 9, .55, 5, DEEP, .4)
            wall.box(mid, 4.55, 11, 3, .4, TRIM, 1.55)
            for s in (-3, 0, 3):
                wall.panel(mid+s, .12, 2.65, 3.95, warm("96afb0"), .76)


def facade(m, face, wall):
    w = wall.length
    step = w / max(1, round(w/2.9))
    floors = 37
    pitch = 117 / floors
    wall.panel(w/2, 31, w, 117, TINT[face], 0)
    wall.panel(w/2, 147.5, w, .5, TRIM, .09)
    if w < 2.2:
        return
    if m.detail:
        for j in range(round(2*w/step)):
            wall.panel(.06+j*step/2, 31, .095, 116.45, metal("789ca6"), .085)
    for floor in range(floors):
        z = 31 + floor*pitch
        if m.detail:
            wall.panel(w/2, z, w, .42, glass("3b697e"), .05)
            wall.panel(w/2, z+.43, w, .095, metal("96b1b9"), .12)
        for j in range(round(w/step)):
            key = (face*137 + floor*47 + j*79 + floor*j*17 + floor**2*13) % 101
            s = step*(j+.5)
            if key < 16:
                paint = warm("79abb2") if key < 5 else window("6199ac")
                wall.panel(s, z+.65, step-.3, 2.14, paint, .067)
            elif m.detail and key < 33:
                wall.panel(s, z+.65, step-.3, 2.14, glass("417689"), .065)
        # Three staggered stacks of projecting terraces below mid-height.
        if face in (0, 2, 4) and floor < 15 and floor%2 == (face//2)%2:
            wall.box(w/2, z, 4.4, 1.84, .24, TRIM, .88)
            wall.box(w/2, z+.24, 4.35, .14, .98, ICE, 1.7)
            if m.detail:
                for offset in (-2.12, 2.12):
                    wall.box(w/2+offset, z+.24, .12, 1.6, .98, ICE, .8)
                wall.box(w/2, z+1.22, 4.38, .17, .09, TRIM, 1.7)
        if face in (5, 6, 7) and floor >= 30:
            wall.panel(w/2, z+.04, w, .26, TRIM, .18)


def build(m):
    frontage(m, [(-20,-34), (23.5,-34), (23.5,24), (-20,24)], 31)
    # Planted strips inside the street parapets, leaving the western join open.
    for x,y,w,d in [(21,-4,2,49), (-12,-31,10,2), (12,-31,15,2), (10,21,17,2)]:
        m.box(x,y,31,w,d,.55,"b6b2a3",top="729161",bottom=False)
        if m.detail:
            for i in range(int(max(w,d)/3)):
                t = (i+.5)*3-max(w,d)/2
                m.column(x+(t if w>d else 0), y+(t if d>w else 0),
                         31.55, .83, .65+.18*(i%3), "638354", 6, upper=.55)
    for face, wall in enumerate(m.walls(PLAN)):
        facade(m, face, wall)
    m.cap(PLAN, 148, "96a8ac")
    # Mechanical enclosure with a short north block and a taller elbow.
    screen = metal("a49e90")
    core = [(-6,-15), (-2,-15), (0,-8), (10,-7), (10,-1), (-6,-1)]
    m.prism(core, 148, 154.9, screen, "c0beb4")
    m.box(-6.5, 9, 148, 7, 7, 6.5, screen, top="c0beb4", bottom=False)
    m.box(8, 3, 148, 9, 6, 3.8, metal("879593"), bottom=False)
    if m.detail:
        for wall in m.walls(core):
            for i in range(8):
                wall.panel(wall.length/2, 149+i*.68, wall.length, .19, metal("686f70"), .11)
        for x in (5, 8, 11):
            m.column(x, 3, 151.8, 1.25, .35, "586870", 10)
        for wall in m.walls(PLAN):
            wall.box(wall.length/2, 148, wall.length, .23, .55, TRIM)
