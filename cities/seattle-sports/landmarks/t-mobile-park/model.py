"""T-Mobile Park, Seattle, with its three-panel roof parked open over the railway.

Plan coordinates are metres in the seattle-sports survey frame, shifted once to
the anchor. Heights are metres above the playing field, from the USGS lidar.
"""
from math import cos, sin, pi, radians, hypot, atan2
from art import along, circle, edges, metal, standing_seam, turf, clay
from art import brick, ashlar, glass, warm, lit, display
from architecture import stand, section

AX, AY = -75, -182
PLACE = dict(name="T-Mobile Park", at=[-122.3319972, 47.5913631], angle=0,
             group="stadium", order=1, detail=70, replace=[],
             view=[-8, -4, 14, 16.72, 54, 56])

# Paint
DECK = standing_seam("c0c7ca")
SHELL = standing_seam("a3adb1")
STEEL = metal("768892")
SHADE = "4b565d"
GREEN = metal("3c5d59")
SEAT = "2f6354"
WHITE = metal("d3d4ce")
CONC = "bdb8ab"
STONE = ashlar("cfc3a8")
BRICK = brick("a9624b")
DARK = "263b3c"
PANE = glass("4f6c78")
ROOM = warm("4b6069")
F = 1.3              # drawn turf level, just clear of the coarse map terrain

CREST = [(-75.5, 51), (-81, 53.8), (-89, 57.7), (-97, 62.2), (-105, 66), (-113, 69.1), (-121, 72.2),
         (-137, 76.7), (-153, 79.9), (-169, 81.5), (-185, 82.1), (-201, 81.4), (-217, 79.5),
         (-233, 76.2), (-249, 71.4), (-257, 68.3), (-265, 65.1), (-273, 61.5), (-281, 57), (-290.5, 51)]
DECKZ = [(-78, 47), (-89, 49.9), (-97, 53), (-105, 55.6), (-113, 57.7), (-121, 59.8), (-137, 63.2),
         (-153, 65.5), (-169, 67), (-185, 67.3), (-201, 66.8), (-217, 65.3), (-233, 62.8),
         (-249, 59.4), (-257, 57.4), (-265, 54.7), (-273, 52.6), (-281, 49.5), (-289, 47)]


def P(x, y):
    return x-AX, y-AY


def R(points):
    return [P(*p) for p in points]


def at(table, y):
    """Interpolate a north to south profile."""
    y = min(table[0][0], max(table[-1][0], y))
    for (a, u), (b, v) in zip(table, table[1:]):
        if b <= y <= a:
            return u+(v-u)*(a-y)/(a-b)


def truss_x(k, y):
    return -13.3+26*k+.1373*(y+76)


def half(y):
    """The triangular truss is widest at the crown."""
    return 2.4+4*max(0, 1-((y+184)/106)**2)


def polar(a, r):
    return -110+r*cos(radians(a)), -180+r*sin(radians(a))


# angle, first seat, rear of lower deck, upper deck front, canopy front, canopy rear
BOWL = [(125, 53, 77, 81, 90, 107), (130, 50, 76, 80, 88, 104), (140, 51, 72, 74, 84, 100),
        (150, 48, 70, 72, 82, 97), (160, 48, 70, 73, 82, 97), (170, 48, 70, 72, 80, 96),
        (180, 47, 68, 72, 82, 97), (190, 48, 72, 76, 84, 102), (200, 53, 79, 82, 91, 106),
        (210, 56, 84, 86, 96, 110), (220, 60, 85, 88, 98, 113), (230, 57, 86, 89, 98, 113),
        (240, 52, 83, 86, 94, 109), (250, 49, 77, 80, 88, 104), (260, 48, 73, 76, 84, 100),
        (270, 49, 72, 75, 84, 98), (280, 49, 74, 76, 84, 100), (290, 50, 74, 76, 84, 100),
        (300, 53, 76, 78, 88, 102), (308, 55, 79, 82, 91, 106)]
FRONT, REAR, UPPER, EAVE, BACK = [R([polar(s[0], s[i]) for s in BOWL]) for i in range(1, 6)]

# Right field lies below the parked roof, outside the reach of the survey.
EAST = [((-64, -218.5), (-47, -233), (-45, -235), (-39, -240.5), (-28, -251)),
        ((-41, -219), (-25, -231), (-22, -233), (-15, -238), (-3, -247)),
        ((-32, -203), (-9, -209), (-6, -210), (2, -212), (17, -216)),
        ((-29.5, -182), (-6, -183), (-3, -183), (6, -184), (20, -185)),
        ((-32, -161), (-8, -161), (-5, -161), (4, -161), (22, -161))]
E_FRONT, E_REAR, E_UPPER, E_EAVE, E_BACK = [R([s[i] for s in EAST]) for i in range(5)]

LOWER = (R([(-135.5, -110)])+FRONT+E_FRONT+R([(-36.8, -144)]),
         R([(-150, -106)])+section(REAR, UPPER, .9)+section(E_REAR, E_UPPER, .9)+R([(-12, -142)]))

FENCE = R([(-43, -216.5), (-34, -197), (-31.2, -174), (-34, -155), (-38, -143), (-42.5, -134), (-48, -127.5),
           (-56, -120.5), (-65, -114.5), (-76, -110), (-88.6, -106.5), (-108, -106), (-133, -108)])
HOME = P(-142, -208.5)
FA = radians(-4.9)


def diamond(m):
    def h(u, v):
        return HOME[0]+u*cos(FA)-v*sin(FA), HOME[1]+u*sin(FA)+v*cos(FA)
    ring = FENCE+LOWER[0][:-5]
    m.cap(ring, F, clay("a4644c"))
    pad = R([(-176, -93)])+BACK+R([(-18, -255), (21, -255), (21, -93)])
    m.cap(pad, F, CONC, [ring[::-1]])
    cx, cy = P(-98, -168)
    grass = [(cx+(x-cx)*(1-4.6/hypot(x-cx, y-cy)), cy+(y-cy)*(1-4.6/hypot(x-cx, y-cy))) for x, y in ring]
    m.cap(grass, F+.08, turf("4f8f48"))
    if m.detail:
        c, s = cos(FA+pi/4), sin(FA+pi/4)
        for k in range(-11, 12, 2):
            part = grass
            for sign, b in ((1, k*7), (-1, (k+1)*7)):
                out = []
                for p, q in edges(part):
                    u = sign*((p[0]-cx)*c+(p[1]-cy)*s-b)
                    v = sign*((q[0]-cx)*c+(q[1]-cy)*s-b)
                    if u >= 0:
                        out.append(p)
                    if u*v < 0:
                        out.append(along(p, q, u/(u-v)))
                part = out
            if len(part) > 2:
                m.cap(part, F+.14, turf("62a254"))
    n = 26 if m.detail else 12
    hub = h(13.04, 13.04)
    arc = [(hub[0]+29*cos(t), hub[1]+29*sin(t)) for t in
           (FA-.36+(pi/2+.72)*i/n for i in range(n+1))]
    dirt = clay("c98a5c")
    m.cap(arc+[h(-1.5, 27.5), h(-1.5, -1.5), h(27.5, -1.5)], F+.22, dirt)
    m.cap([h(1.5, 1.5), h(25.9, 1.5), h(25.9, 25.9), h(1.5, 25.9)], F+.29, turf("5a9a4e"))
    m.cap(circle(*HOME, 4, 18), F+.33, dirt)
    m.column(*hub, F+.28, 2.75, .3, dirt, 16, 1.5)
    for u, v in ((99.4, 0), (0, 100.9)):
        a, b = h(u, v), HOME
        nx, ny = (b[1]-a[1])/hypot(a[0]-b[0], a[1]-b[1])*.12, (a[0]-b[0])/hypot(a[0]-b[0], a[1]-b[1])*.12
        m.quad((b[0]-nx, b[1]-ny, F+.4), (a[0]-nx, a[1]-ny, F+.4), (a[0]+nx, a[1]+ny, F+.4), (b[0]+nx, b[1]+ny, F+.4), "f7f3e6")
        m.column(*a, F, .22, 27.2-F, "f0bf37", 6)
    if m.detail:
        for u, v in ((27.43, 0), (27.43, 27.43), (0, 27.43)):
            m.box(*h(u, v), F+.3, .6, .6, .14, "fff9ea", FA)
        m.box(*h(18, -13.5), F, 25, 3.4, 2.3, GREEN, FA, top=WHITE)
        m.box(*h(-13.5, 18), F, 3.4, 25, 2.3, GREEN, FA, top=WHITE)
    for a, b in zip(FENCE, FENCE[1:]):
        w = m.wall(b, a)
        w.panel(w.length/2, F-.8, w.length, 3.3, "24514a", 0)
        w.panel(w.length/2, F+2.5, w.length, .22, "e2b93c", 0)
        if m.detail:
            w.panel(w.length/2, F-.8, w.length, 3.5, "24514a", -.5)
            m.quad(w.pt(0, F+2.7), w.pt(w.length, F+2.7), w.pt(w.length, F+2.7, -.5), w.pt(0, F+2.7, -.5), "e2b93c")


def deck(m, front, back, z, top, rows, base):
    stand(m, front, back, z, top, rows, SEAT, CONC, base=base, aisle=1.9)
    if m.detail:                                   # close the slits beside each aisle
        for (a, b), (p, q) in zip(zip(front, front[1:]), zip(back, back[1:])):
            m.quad((*a, z-.08), (*b, z-.08), (*q, top-.08), (*p, top-.08), "23483f")


def bowl(m):
    f = m.detail
    deck(m, *LOWER, F+.5, 6.2, 8, -.6)
    rear, upper, back = REAR+E_REAR, UPPER+E_UPPER, BACK+E_BACK
    club = section(rear, upper, .1)
    inner = section(upper, back, .3)
    deck(m, club, inner, 10.4, 14.6, 3, 9.4)
    tip = section(upper, back, .93)
    deck(m, upper, tip, 20.6, 35.2, 8, 19.4)
    for i, (a, b) in enumerate(zip(inner, inner[1:])):
        w = m.wall(b, a)                      # suites face the field
        w.panel(w.length/2, 14.7, w.length, 4.6, PANE, 0)
        for j in range(3):
            if (i*5+j*3) % 7 < 3:
                w.panel(w.length*(j+.5)/3, 15.2, w.length/4.6, 2.1, ROOM, .12)
    for a, b in zip(club, club[1:]):
        w = m.wall(b, a)
        w.panel(w.length/2, 9.3, w.length, 1.05, display("31584f"), .2)
    for i, (a, b) in enumerate(zip(back, back[1:])):
        w = m.wall(a, b)                      # open steel behind the view level
        w.panel(w.length/2, 22, w.length, 14.4, "50605f", -1.1)
        for j in range(2 if f else 1):
            w.panel(w.length*(j+.5)/(2 if f else 1), 22, .8, 15.6, GREEN, -.1)
        if f:
            w.panel(w.length/2, 28.4, w.length, .6, GREEN, -.2)
    canopy(m, EAVE, BACK)
    # A lower, dark roof edge carries on above right field.
    for (a, b), (p, q) in zip(zip(E_EAVE, E_EAVE[1:]), zip(E_BACK, E_BACK[1:])):
        m.quad((*a, 41.2), (*p, 37.4), (*q, 37.4), (*b, 41.2), standing_seam("8f999b"))
        w = m.wall(b, a)
        w.box(w.length/2, 40, w.length, .5, 1.3, GREEN)
        w.panel(w.length/2, 40.25, w.length*.7, .7, lit("fff0cf"), .32)


def canopy(m, eave, back):
    n = len(eave)
    for i in range(n-1):
        a, b, p, q = eave[i], eave[i+1], back[i], back[i+1]
        a1, b1 = along(a, p, .3), along(b, q, .3)
        m.quad((*a, 43.2), (*a1, 42.5), (*b1, 42.5), (*b, 43.2), GREEN)
        m.quad((*a1, 41), (*p, 38), (*q, 38), (*b1, 41), WHITE)
        m.quad((*a1, 41), (*b1, 41), (*b1, 42.5), (*a1, 42.5), WHITE)
        m.quad((*a, 42.4), (*b, 42.4), (*q, 37.1), (*p, 37.1), SHADE)
        if m.detail:
            m.quad((*p, 37.1), (*q, 37.1), (*q, 38), (*p, 38), WHITE)
        w = m.wall(b, a)
        w.panel(w.length/2, 42.2, w.length, 1.1, GREEN, 0)
        w.panel(w.length/2, 42.35, w.length*.74, .72, lit("fff0cf"), .12)
        if i % 3 == 1:
            m.light(*w.xy(w.length/2, 12), 24, 13, "ffeccb")
        if m.detail:
            m.beam((*along(a, p, .1), 42.4), (*along(a, p, .62), 32), .25, GREEN, 3)
    for i in (0, -1):
        a, p = eave[i], back[i]
        m.quad((*a, 42.4), (*p, 37.1), (*p, 38), (*a, 43.2), WHITE)


def windows(m, w, z, h, bays, floors, margin=.6, seed=0):
    """Brick piers with tall dark glazing and a scattering of occupied rooms."""
    step = (w.length-2*margin)/bays
    for i in range(bays):
        s = margin+step*(i+.5)
        for j in range(floors):
            on = (i*7+j*5+seed) % 11 < 2
            if m.detail or on:
                w.panel(s, z+j*h+.5, step*.66, h-1, ROOM if on else PANE, .16)
            if m.detail:
                w.panel(s, z+j*h+.5+(h-1)*.52, step*.66, .18, GREEN, .22)
    if not m.detail:
        for j in range(floors):
            w.panel(w.length/2, z+j*h+.9, w.length-2, h-1.8, PANE, .1)


def arcade(m, w, bays, top=7.2, z=1.7, margin=.6):
    """Stone base with gate openings. A gate is a dark void with bars."""
    step = (w.length-2*margin)/bays
    w.panel(w.length/2, -.5, w.length, top+1.1, STONE, .1)
    for i in range(bays if m.detail else 0):
        w.panel(margin+step*(i+.5), z, step*.62, top-z-1.1, DARK, .2)
    if not m.detail:
        w.panel(w.length/2, z+.4, w.length-3, top-z-2, "6d6d63", .2)
    w.box(w.length/2, top-.1, w.length, .8, .5, CONC, .2)


def concourses(m):
    # First Avenue wing. Its north end is an open ramp well.
    west = R([(-224.6, -95), (-224.6, -262), (-206.6, -262), (-206.6, -95)])
    m.prism(west, -1, 24.7, BRICK, cap=False)
    slot = R([(-221, -98.5), (-221, -137), (-210, -137), (-210, -98.5)])
    m.cap(west, 24.7, "c3c2ba", [slot[::-1]])
    m.prism(slot[::-1], 15, 24.7, "a49f94", cap=False)
    m.cap(slot, 18, "8f8c84")
    if m.detail:
        x, y = P(-215.5, -117.5)
        m.box(x, y, 18, .8, 36, 5.2, CONC)
        for j in range(4):
            m.box(*P(-216, -178-11*j), 24.7, 8, 7.5, 1.6 if j % 2 else 2.1, "9ba4a5")
    w = m.wall(west[0], west[1])
    arcade(m, w, 26)
    windows(m, w, 8, 5.2, 26, 3)
    w.box(w.length/2, 24.2, w.length, 1.5, .7, WHITE, .4)
    if m.detail:
        w.box(w.length/2, 6.8, w.length*.94, 3, .3, GREEN, 1.4)
    w = m.wall(west[3], west[0])
    arcade(m, w, 3)
    windows(m, w, 8, 5.2, 3, 3)

    # Concourse roof between the wing and the grandstand.
    back = BACK[2:12]
    infill = R([(-206.6, -262), (-206.6, -138)])
    ring = [infill[1]]+[infill[0]]+R([(-198, -277.5)])+[BACK[12]]+back[::-1]
    m.cap(ring, 24, "b9b7ad")
    w = m.wall(back[0], infill[1])
    w.panel(w.length/2, -1, w.length, 25, BRICK, 0)
    for a, b in zip(BACK[:3], BACK[1:3]):          # freestanding northwest curve
        w = m.wall(a, b)
        w.panel(w.length/2, -1, w.length, 24, CONC, -.2)
        windows(m, w, 7, 7, 4, 2)
    if m.detail:
        for x, y, u, v, h in ((-200, -176, 5, 16, 3.8), (-200, -236, 5, 12, 2.6), (-197, -262, 9, 6, 3.2)):
            m.box(*P(x, y), 24, u, v, h, "a7afae")

    link = R([(-207, -281.5), (-198, -281.5), (-198, -262), (-207, -262)])
    m.prism(link, -1, 24.6, BRICK, "c3c2ba")
    windows(m, m.wall(link[0], link[1]), 8.3, 5.2, 2, 3, seed=4)

    # Home plate rotunda at First Avenue and Edgar Martinez Drive.
    cx, cy = P(-211.6, -269.6)
    n = 28
    drum = circle(cx, cy, 12.4, n)
    m.prism(drum, -1, 24.2, BRICK, "c9c5b8")
    c = n if m.detail else 16
    m.column(cx, cy, 24.2, 13.9, .9, WHITE, c, cap="c9c5b8")
    m.column(cx, cy, -1, 12.75, 8, STONE, c, cap=False)
    for i, w in enumerate(m.walls(drum)):
        mid = atan2(w.xy(w.length/2)[1]-cy, w.xy(w.length/2)[0]-cx)
        if not (-pi <= mid < -.25 or mid > 2.3) or i % 2:
            continue
        a = drum[(i+1) % n]
        b = drum[(i+2) % n]
        w = m.wall(along(drum[i], a, .3), along(a, b, .7))
        for j, (z, h) in enumerate(((8.3, 6.2), (15.2, 3.7), (19.6, 3.6))):
            w.panel(w.length/2, z, w.length, h, ROOM if (i//2*5+j*3) % 7 < 3 else PANE, .55)
        w.panel(w.length/2, 1.7, w.length*.95, 4.4, DARK, .95)
    m.column(cx, cy, 6.9, 16.4, .45, GREEN, c)
    for z in (27, 30.7):
        m.edge(circle(cx, cy, 11, 20), z, .19, GREEN, 3)
    for x, y in circle(cx, cy, 11, 20 if m.detail else 10):
        m.beam((x, y, 25), (x, y, 30.8), .16, GREEN, 3)
    m.light(cx-13, cy-10, 6, 12, "ffc988")

    # South and north buildings, each under one of the elevated roof tracks.
    south = R([(-198, -277.5), (-198, -285.5), (20, -285.5), (20, -274), (6, -262), (-18, -258)])+BACK[12:][::-1]
    m.prism(south, -1, 30.8, CONC, "aaa99f")
    w = m.wall(*R([(-198, -285.5), (20, -285.5)]))
    arcade(m, w, 34, 10.5, 3.5)
    w.panel(w.length/2, 10.6, w.length, 20.2, BRICK, .1)
    for j in range(3):
        for i in range(34):
            s = (i+.5)*w.length/34
            on = (i*7+j*5) % 11 < 2
            if m.detail or on:
                w.panel(s, 11.9+j*6.2, 4.1, 4.4, ROOM if on else PANE, .24)
    if not m.detail:
        for j in range(3):
            w.panel(w.length/2, 12.6+j*6.2, w.length-2, 3, PANE, .18)
    trestle(m, -199, 46, -282, 33.7, 2)

    m.prism(R([(-172, -92.6), (-150, -92.6), (-150, -88), (-172, -88)]), -1, 24.6, CONC, "aaa99f")
    m.prism(R([(-150, -92), (22, -92), (22, -79.5), (-150, -79.5)]), -1, 16.6, CONC, "aaa99f")
    w = m.wall(*R([(22, -79.5), (-150, -79.5)]))
    arcade(m, w, 26, 9.4)
    for i in range(26):
        if m.detail or i % 5 == 1:
            w.panel((i+.5)*w.length/26, 10.4, 4, 3.8, ROOM if i % 5 == 1 else PANE, .15)
    w.box(20, 8.6, 17, 3.6, .5, GREEN, 1.8)         # gate canopies
    w.box(w.length-15, 8.6, 17, 3.6, .5, GREEN, 1.8)
    trestle(m, -172, 71, -83.5, 19.1, 1.5)


def trestle(m, x0, x1, y, top, base):
    """Elevated track girder that lets the three roof panels travel west."""
    (a, b), (c, _) = P(x0, y), P(x1, y)
    cx, w = (a+c)/2, c-a
    m.box(cx, b, top-1.1, w, 8.4, 1.1, "c6c4ba")
    for s in (-1, 1) if m.detail else ():
        m.box(cx, b+s*2.6, top, w, .5, .3, STEEL)
    n = round(w/11)
    out = -1 if y < -180 else 1
    yy = b+out*4.6
    for z in (top-1.5, top-6):
        m.beam((a, yy, z), (c, yy, z), .34, GREEN, 4)
    for i in range(0, n+1, 1 if m.detail else 2):
        x = a+w*i/n
        m.beam((x, yy, base), (x, yy, top-1), .42, GREEN, 4 if m.detail else 3)
        if x > P(20, 0)[0]:
            m.beam((x, b-out*3.6, base), (x, b-out*3.6, top-1), .42, GREEN, 4 if m.detail else 3)
        if i < n and m.detail:
            m.beam((x, yy, top-6), (x+w/n/2, yy, top-1.5), .2, GREEN, 4)
            m.beam((x+w/n/2, yy, top-1.5), (x+w/n, yy, top-6), .2, GREEN, 4)


def outfield(m):
    k = 4 if m.detail else 3
    # Center field bleachers below the open light frame.
    front, rear = R([(-150, -100), (-52, -100)]), R([(-150, -92.2), (-52, -92.2)])
    deck(m, front, rear, 11, 15.4, 6, 4.6)
    w = m.wall(*R([(-150, -100), (-52, -100)]))
    w.panel(w.length/2, 8.3, w.length*.86, 1.9, display("3b6c74"), .1)
    w.panel(w.length/2, -.5, w.length, 5.1, "35504d", -4)
    m.box(*P(-101, -90), 22.6, 98, 3.4, 1.8, "aaa99f")
    w = m.wall(*R([(-150, -91.8), (-52, -91.8)]))
    w.panel(w.length/2, 15.4, w.length, 7.2, "7d8784", 0)
    # Lattice frame with the lamp banks. The name board is left blank.
    X = [-108, -96, -82, -70]
    for x in X:
        for y, z in ((-93.5, 37.2), (-102.6, 42)):
            m.beam((*P(x, y), 0), (*P(x, y), z), .42, GREEN, k)
        m.beam((*P(x, -93.5), 37.2), (*P(x, -102.6), 42), .34, GREEN, k)
        m.beam((*P(x, -93.5), 24), (*P(x, -102.6), 37), .2, GREEN, k)
    for y, z in ((-93.5, 37.2), (-98, 39.5), (-102.6, 42), (-102.6, 36.5), (-102.6, 26)):
        m.beam((*P(-108.6, y), z), (*P(-69.4, y), z), .36, GREEN, k)
    if m.detail:
        for a, b in zip(X, X[1:]):
            for u, v in ((a, b), (b, a)):
                m.beam((*P(u, -102.6), 26), (*P(v, -102.6), 36.5), .18, GREEN, k)
    w = m.wall(*R([(-108.6, -102.9), (-69.4, -102.9)]))
    for z in (37.6, 39.3, 41):
        w.panel(w.length/2, z, w.length, 1.15, GREEN, .02)
        for i in range(8):
            w.panel((i+.5)*w.length/8, z+.2, w.length/8-.9, .72, lit("fff0cf"), .1)
    w.box(w.length/2, 27.4, 25, .5, 3.4, "597f86", .4)
    m.light(*P(-89, -106), 39, 22, "ffeccb")

    m.cap(R([(-26, -141), (-12, -141), (-8, -163), (21, -163), (21, -92), (-30, -92)]), 2.3, CONC)
    # Batter's eye, right-center seats and the 61 m video board above them.
    face = R([(-54, -104.5), (-46.5, -113), (-42.5, -121), (-39, -130), (-35.5, -139)])
    top = R([(-38.5, -101), (-34, -113.5), (-31.2, -121), (-28, -130), (-25, -139)])
    deck(m, face, top, 8.7, 11.9, 5, -.5)
    for a, b in zip(face, face[1:3]):
        w = m.wall(a, b)
        w.panel(w.length/2, 2.8, w.length, 5.8, "1f2d2d", .12)
    a, b = R([(-38.5, -100), (-18.2, -157.8)])
    w = m.wall(a, b)
    L = w.length
    w.box(L/2, 19.6, L, 3, 19.4, "2b3639", -1.6)
    w.panel(L/2, 20.8, 61.2, 17.2, display("2d6b78"), .08)
    w.panel(L/2, 20.8, 61.2, 2.6, display("3f9a93"), .16)
    # Sloping hood measured at 43 m on the field side and 40 m behind.
    p, q = w.xy(0, -11), w.xy(L, -11)
    f0, f1 = w.xy(0, 1), w.xy(L, 1)
    m.quad((*f0, 42.8), (*p, 40), (*q, 40), (*f1, 42.8), GREEN)
    m.quad((*f0, 41.6), (*f1, 41.6), (*q, 39), (*p, 39), SHADE)
    m.quad((*f0, 41.6), (*f0, 42.8), (*f1, 42.8), (*f1, 41.6), GREEN)
    m.quad((*q, 39), (*f1, 41.6), (*f1, 42.8), (*q, 40), GREEN)
    m.quad((*q, 39), (*q, 40), (*p, 40), (*p, 39), GREEN)
    for i in range(6):
        s = L*(i+.5)/6
        m.beam((*w.xy(s, -3.3), 0), (*w.xy(s, -3.3), 41), .5, GREEN, k)
        m.beam((*w.xy(s, -10), 0), (*w.xy(s, -10), 39.3), .4, GREEN, k)
        if m.detail:
            m.beam((*w.xy(s, -3.3), 14), (*w.xy(s, -10), 28), .2, GREEN, k)


def roof(m):
    ys = [y for y, _ in DECKZ]
    def edge(side, y):
        return P(truss_x(0, y)-half(y), y) if side < 0 else P(truss_x(3, y)+half(y), y)
    seams = [lambda y: truss_x(0, y)-half(y)]+[lambda y, k=k: truss_x(k, y) for k in (1, 2)]+[lambda y: truss_x(3, y)+half(y)]
    for y, v in zip(ys, ys[1:]):
        z, t = at(DECKZ, y), at(DECKZ, v)
        for g, h in zip(seams, seams[1:]):
            m.quad((*P(g(v), v), t), (*P(h(v), v), t), (*P(h(y), y), z), (*P(g(y), y), z), DECK)
        a, b, c, d = edge(-1, y), edge(-1, v), edge(1, v), edge(1, y)
        m.quad((*a, z-1.7), (*d, z-1.7), (*c, t-1.7), (*b, t-1.7), SHADE)
        for side, base, reach, foot in ((-1, 46, 4.2, 45), (1, 44, 13.2, 43.4)):
            # Deep end wall of the nested panel, then its bulging lower skirt.
            def lip(y):
                s = max(0, 1-((y+190)/70)**2)
                e = edge(side, y)
                return e, min(at(DECKZ, y)-1.6, base+8.6*s**.9), (e[0]+side*(reach*s**.85+.02), e[1])
            (e0, l0, o0), (e1, l1, o1) = lip(y), lip(v)
            m.quad((*e0, l0), (*e1, l1), (*e1, t), (*e0, z), "6d787e")
            m.quad((*o0, foot), (*o1, foot), (*e1, l1), (*e0, l0), SHELL)
            if m.detail:
                m.beam((*e0, z), (*e1, t), .42, STEEL, 4)
                m.wire((*e0, l0), (*e1, t), .17, STEEL)
                m.wire((*e0, l0), (*e0, z), .17, STEEL)
                m.wire((*o0, foot+.1), (*e0, l0+.1), .12, STEEL)
    # Four triangular bowstring trusses.
    cy = [y for y, _ in CREST]
    for k in range(4):
        def crown(y):
            return (*P(truss_x(k, y), y), at(CREST, y)-.3)
        def foot(side, y):
            return (*P(truss_x(k, y)+side*(half(y)-.3), y), at(DECKZ, y)+.35)
        m.rail([crown(y) for y in cy], .5, STEEL, 4 if m.detail else 3)
        n = 18 if m.detail else 10
        joints = [-79-i*210/n for i in range(n+1)]
        for side in (-1, 1):
            if m.detail:
                m.rail([foot(side, y) for y in joints], .3, STEEL, 3)
            for i, (y, v) in enumerate(zip(joints, joints[1:])):
                mid = (y+v)/2
                if m.detail:
                    m.beam(foot(side, y), crown(mid), .24, STEEL, 3)
                    m.beam(crown(mid), foot(side, v), .24, STEEL, 3)
                else:
                    m.wire(foot(side, y), crown(mid), .26, STEEL)
                    m.wire(crown(mid), foot(side, v), .26, STEEL)
        if m.detail:
            for i, y in enumerate(joints):
                m.wire(foot(-1, y), foot(1, y), .16, STEEL)
                if i < n:
                    m.wire(foot(-1 if i % 2 else 1, y), foot(1 if i % 2 else -1, joints[i+1]), .12, STEEL)
        # Tapering V legs on the wheel carriages.
        for y, top, tip, inside in ((-83.5, 19.4, -75.5, -88), (-282, 34, -290.5, -278)):
            x = truss_x(k, y)
            m.box(*P(x, y), top, 13, 4.2, 2.6, STEEL)
            if m.detail:
                for j in range(4):
                    m.box(*P(x-4.8+3.2*j, y), top+.05, 1.9, 5, 1.5, "4d5a62")
            base = top+2.4
            ends = [crown(tip), foot(-1, inside), foot(1, inside)]
            for j, e in enumerate(ends):
                m.beam((*P(x+(-1, 1)[j == 2]*(j > 0), y), base), e, .62, STEEL, 4 if m.detail else 3)
            if m.detail:
                for t, u in ((.35, .62), (.62, .88)):
                    q = [along((*P(x, y), base), e, t) for e in ends]
                    r = [along((*P(x, y), base), e, u) for e in ends]
                    for i in range(3):
                        m.beam(q[i], r[(i+1) % 3], .16, STEEL, 3)
                        m.beam(q[i], q[(i+1) % 3], .16, STEEL, 3)
            if k < 3:
                o = truss_x(k+1, y)
                zz = at(DECKZ, y)-1
                m.beam((*P(x, y), zz), (*P(o, y), zz), .4, STEEL, 4)
                if k in (0, 2):
                    m.beam((*P(x, y), base), (*P((x+o)/2, y), zz), .32, STEEL, 4)
                    m.beam((*P(o, y), base), (*P((x+o)/2, y), zz), .32, STEEL, 4)
                    m.beam((*P(x, y), base-.8), (*P(o, y), base-.8), .5, STEEL, 4)


def east_wall(m):
    """Screened back of right field, beside the railway. Position is estimated."""
    line = R([(20, -274), (20, -216), (23, -185), (24, -155), (22, -120), (22, -92)])
    for i, (a, b) in enumerate(zip(line, line[1:])):
        w = m.wall(a, b)
        w.panel(w.length/2, -1, w.length, 9.5, CONC, .1)
        w.panel(w.length/2, 8.5, w.length, 27.5, "46545a", .1)
        w.panel(w.length/2, 35.6, w.length, 1, STEEL, .5)
        n = max(2, round(w.length/9))
        for j in range(n if m.detail else 0):
            w.box((j+.5)*w.length/n, 0, .6, .7, 35.6, GREEN, .4)
        for z in (15, 22, 29) if m.detail else (22,):
            w.panel(w.length/2, z, w.length, .4, STEEL, .16)
    m.cap(line[1:4]+E_BACK[:1:-1], 35.9, "7f898b")


def build(m):
    diamond(m)
    bowl(m)
    concourses(m)
    outfield(m)
    east_wall(m)
    roof(m)
