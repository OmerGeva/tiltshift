"""Dark office slab with a well roof, blind theater block and Broadway plaza.

Local east is Broadway, local north 51st Street. LiDAR levels use a 19.1 m
grade, so the plaza sits near zero and the survey roof at 202.8 m.
"""
from math import pi
from art import clear_glass, glass, metal, pavers, rectangle, warm, window
from architecture import marquee

COURT = [(50, -30.2), (67.4, -30.2), (67.4, -14), (50, -14)]
PLACE = dict(name="Paramount Plaza", at=[-73.98471395, 40.76211976], angle=-28.918,
             group="tower", order=177, detail=84, view=[7, 0, 100, 16.94, 51.0, -100],
             anchor=[7, -1, 202.8], replace=[[-7.21, 0.03, 9, 9]], cut=[COURT], clear=[COURT])

W, E, S, N = -30.4, 44.4, -26.85, 25.2
SHAFT = [(W, S), (E, S), (E, N), (W, N)]
WELL = [(-26.1, -22.95), (40.4, -22.95), (40.4, 21.35), (-26.1, 21.35)]
BAYS = (10, 7, 10, 7)
BASE, SILL, CROWN, ROOF, DECK = 8.6, 10.2, 195.7, 202.8, 193.9
FLOORS = 50
STEP = (CROWN-SILL)/FLOORS

FRAME = metal("4b535c")
PIER = metal("424951")
SILVER = metal("c6ced4")
GLASS = glass("36495c")
PALE = glass("4d6377")
LOUVER = "20262c"
ROOMS = (window("6b6a66"), window("627482"), window("746f66"))
STONE = "b3aea4"
TRIM = "c0bbb0"
GRAVEL = "d5d1c6"
SIGN = "e2e6e8"


def louvered(side, floor, bay):
    """Plant floors read as dark slots in only a few bays."""
    if side == 1 and floor == 1:
        return 2 <= bay <= 5
    if floor not in (14, 15, 33, 34):
        return False
    return 2 <= bay <= 4 if side % 2 else bay in (2, 5, 8)


def offices(m, side, wall):
    n = BAYS[side]
    bay = wall.length/n
    for f in range(FLOORS+1):
        # Spandrel under every window row, and the head below the crown.
        z = SILL+f*STEP
        wall.panel(wall.length/2, z, wall.length, 1.5 if f < FLOORS else .02, FRAME, .11)
    for i in range(n+1):
        half = i in (0, n)
        s = {0: .37, n: wall.length-.37}.get(i, i*bay)
        wall.panel(s, SILL, .74 if half else 1.45, CROWN-SILL, PIER, .16)
    for i in range(n):
        c = (i+.5)*bay
        if m.detail:
            for k in (-1, 0, 1):
                wall.panel(c+k*1.5, SILL, .1, CROWN-SILL, FRAME, .085)
        for k in (-2.1, 2.1):
            if m.detail:
                wall.box(c+k, BASE+.7, .23, .34, CROWN-BASE-.7, SILVER, .26)
            else:
                wall.panel(c+k, BASE+.7, .23, CROWN-BASE-.7, SILVER, .3)
        for f in range(FLOORS):
            z = SILL+f*STEP+1.5
            h = STEP-1.5
            if louvered(side, f, i):
                wall.panel(c, z, 6, h, LOUVER, .1)
                if m.detail:
                    for k in range(4):
                        wall.panel(c+(k-1.5)*1.5, z, .5, h, FRAME, .14)
                continue
            key = (f*f*31+f*67+i*i*53+i*29+side*97+f*i*11) % 211
            if key < 43:
                # One to four panes are occupied, never a complete floor.
                panes = 1+key % 4
                first = (key//4) % (5-panes)
                wall.panel(c+(first+panes/2-2)*1.5, z, panes*1.5-.12, h,
                           ROOMS[key % 3], .06)
            elif m.detail and key > 178:
                wall.panel(c, z, 6, h, PALE, .06)


def street_floor(m, side, wall):
    n = BAYS[side]
    bay = wall.length/n
    for i in range(n):
        c = (i+.5)*bay
        entrance = side == 1 and 2 <= i <= 4
        shop = side == 1 and not entrance or side in (0, 2) and i > 5
        wall.panel(c, .1, bay-1.55, 5.3, warm("7d7468") if shop else glass("27313a"), .06)
        if side == 3:
            continue
        if shop:
            wall.panel(c, 5.6, bay-1.55, 1.9, "c9cfd1", .09)
        else:
            wall.panel(c, 5.6, bay-1.55, 1.9, LOUVER, .06)
        if m.detail:
            for k in (-1.5, 0, 1.5):
                wall.panel(c+k, .1, .1, 5.3, SILVER if entrance else FRAME, .1)
    for i in range(n+1):
        s = min(wall.length-.55, max(.55, i*bay))
        if m.detail:
            wall.box(s, -1.2, 1.1, .5, BASE+1.2, PIER, .1)
        else:
            wall.panel(s, -1.2, 1.1, BASE+1.2, PIER, .3)


def crown(m):
    """The parapet is an open loggia: posts and a deep ring around the well."""
    m.cap(SHAFT, CROWN, FRAME, [WELL])
    m.sides(WELL, DECK, WELL, CROWN, "aaa69c")
    m.cap(WELL, DECK, GRAVEL)
    beam = ROOF-1.15
    m.sides(SHAFT, beam, SHAFT, ROOF, FRAME)
    m.sides(WELL, beam, WELL, ROOF, FRAME)
    m.cap(SHAFT, ROOF, "a09b91", [WELL])
    m.cap(SHAFT, beam, "8d8375", [WELL])
    # Blank panels stand for the name boards. Their lettering is omitted.
    boards = ((.6, .985), (.2, .79), (.015, .4), (.2, .79))
    for side, w in enumerate(m.walls(SHAFT)):
        n = BAYS[side]
        for i in range(n):
            s = i*w.length/n
            w.box(s if i else .55, CROWN, 1.1, 1.1, beam-CROWN, FRAME, -.56)
        a, b = boards[side]
        w.box((a+b)/2*w.length, CROWN+.15, (b-a)*w.length, .35, ROOF-CROWN-.75, SIGN, .22)
    if m.detail:
        # Raking braces hold the ring back to the deck along both long sides.
        for i in range(2, 10):
            x = W+i*(E-W)/10
            for y, d in ((21.4, -2.6), (-23, 2.6)):
                m.beam((x, y, beam), (x, y+d, DECK), .14, FRAME, 4)


def rooftop(m):
    # Six cooling cells fill a raised deck at the west end.
    m.prism(rectangle(-18.6, -.8, 12, 44.1), DECK, 202.35, "8f9392", "b9b2a4")
    r = 2.75
    for i in range(6):
        y = -.8+(i-2.5)*7.25
        m.column(-18.6, y, 202.35, r, .4, metal("7d8588"), 16 if m.detail else 8, cap="2c353b")
        if m.detail:
            for k in range(4):
                a = pi*k/4
                m.box(-18.6, y, 202.76, 2*r-.3, .3, .05, "8c979c", a)
            m.column(-18.6, y, 202.8, .5, .16, "aab2b4", 8)
    # Machine room, its lower east half and two round tanks.
    m.box(-1.25, -.9, DECK, 15.4, 17.2, 202.9-DECK, "8b8882", top="6f6f6e")
    m.box(13.6, -.9, DECK, 14.3, 17.2, 199.06-DECK, "96928a", top="8d8981")
    for y in (-5.8, 0):
        m.column(15.2, y, 199.06, 2.15, 2.9, "a98a68", 12 if m.detail else 7, cap=False)
        m.column(15.2, y, 201.96, 2.3, .74, "cba981", 12 if m.detail else 7, .15)
    # Chillers along the south side.
    m.box(-3.4, -14.4, DECK, 8, 4.6, 3.5, "a3a8a8")
    m.box(15, -14, DECK, 16.5, 2.5, 2.6, "e3e4e0")
    if not m.detail:
        return
    for i in range(10):
        m.column(7.8+i*1.6, -14, 196.5, .58, .1, "6a747a", 8)
    m.box(6, -9.9, 196.9, 28, .9, .35, "9b9b95")
    m.box(11.5, 13, DECK, 1.8, 4, 2, "8c9291")
    m.box(22, 12.2, DECK, 3.6, 5, 1.7, "7f8786")
    m.box(24.7, 6, DECK, 5.2, 2.2, 2.7, "b8b6ad")
    m.box(24.6, 0, DECK, 4.6, 3, 1.6, "8f8078")
    for a, b in (((25.5, 8.6), (38.5, 18)), ((29, 7.5), (39.5, 14.8)), ((24, -9), (39.5, -20.8))):
        # Facade maintenance booms: two chords with open cross bracing.
        dx, dy = b[0]-a[0], b[1]-a[1]
        d = (dx*dx+dy*dy)**.5
        u, v = -dy/d*.55, dx/d*.55
        for q in (-1, 1):
            m.beam((a[0]+q*u, a[1]+q*v, 199), (b[0]+q*u, b[1]+q*v, 201.3), .12, "7d776c", 4)
        for j in range(7):
            p, t = j/7, (j+1)/7
            q = 1 if j % 2 else -1
            m.beam((a[0]+dx*p+q*u, a[1]+dy*p+q*v, 199+2.3*p),
                   (a[0]+dx*t-q*u, a[1]+dy*t-q*v, 199+2.3*t), .08, "7d776c", 3)
        m.beam((a[0], a[1], DECK), (a[0], a[1], 199), .22, "7d776c", 5)


def theater(m):
    """Mostly blind walls. Only the driveway and theater doors open below."""
    block = [(-66.5, -30.5), (-33.1, -30.5), (-33.1, -24.5), (W, -24.5),
             (W, 24), (-33.1, 24), (-33.1, 30.5), (-66.5, 30.5)]
    m.prism(block, -3, 30, STONE, cap="aaa498")
    walls = m.walls(block)
    for i in (0, 1, 5, 6, 7):
        w = walls[i]
        w.box(w.length/2, 30, w.length, .45, .65, TRIM, -.22)
    for i in (0, 6):
        w = walls[i]
        n = 7
        bay = w.length/n
        for j in range(n):
            w.panel((j+.5)*bay, .4, bay-1, 6.2, glass("29323a"), .08)
        w.panel(w.length/2, 8.4, w.length, .45, TRIM, .12)
        if m.detail:
            for j in range(1, n):
                w.panel(j*bay, 8.85, .16, 21.1, "8d8981", .08)
            for z in (15.8, 23):
                w.panel(w.length/2, z, w.length, .12, "8d8981", .1)
    marquee(walls[0], 23, 3.9, 16, 2.6, 1.7, metal("4a4f55"), "d8c79f")
    marquee(walls[6], 11.2, 4, 20.3, 2.7, 1.8, metal("4a4f55"), "d8c79f")
    # Stage house, stair head and the plant shown in the roof survey.
    stage = rectangle(-59, -.8, 15, 36.8)
    m.prism(stage, 30, 37.3, STONE, "9e988c")
    for w in m.walls(stage):
        w.box(w.length/2, 37.3, w.length, .35, .3, TRIM, -.18)
    m.box(-65.2, -22.5, 30, 2.5, 5, 3.7, STONE, top="9e988c")
    m.box(-39, 14.8, 30, 3.2, 4, 4.6, "9ca3a4")
    m.box(-56.5, 23, 30, 6.5, 4.2, 2, "d2d6d5")
    if m.detail:
        m.box(-43, 21.4, 30, 11, 1.2, 1.3, "8c9496")
        m.box(-48.4, 18, 30, 1.2, 8, 1.3, "8c9496")
        for x in (-54.2, -52.4, -58):
            m.box(x, 16.2, 37.3, .9, 1.3, 2.6, "8c9496")


def bed(m, x, y, w, d, green, trees=()):
    m.box(x, y, -.4, w, d, 1, "5a5d5e")
    m.box(x, y, .6, w-.4, d-.4, .85, green)
    for a, b, h in trees:
        m.tree(a, b, .6, h, "Acer rubrum")


def court(m):
    """Lower terrace with a light fascia, shops and two flights to Broadway."""
    low, landing = -3.9, -3.1
    m.cap(COURT, low, "a5a39c")
    south, east, north, west = m.walls(COURT)
    m.sides(COURT, low, COURT, .1, "777a7b")
    for w, length in ((west, 16.2), (north, 13.5)):
        s = w.length-length/2 if w is north else length/2
        # Negative depth faces the inside of the opening.
        w.box(s, -1.2, length, .3, 2.2, "e6e9e8", -.16)
        w.box(s, low, length, .12, 2.55, warm("9a8a70"), -.09)
        if m.detail:
            for j in range(1, 6):
                w.box(s-length/2+j*length/6, low, .22, .2, 2.6, "3b4248", -.14)
    m.box(64.5, -22.2, low, 5.8, 8, landing-low, "95948e")
    count = 12 if m.detail else 4
    for top, foot in ((-14, -18.2), (-30.2, -26.2)):
        for j in range(count):
            y = top+(foot-top)*(j+.5)/count
            z = .1-(.1-landing)*(j+1)/count
            m.box(65.6, y, low, 3.6, abs(foot-top)/count, z-low, "8d8c87", bottom=False)
    for w in (south, east):
        w.box(w.length/2, .05, w.length, .3, .3, "4a4f53", .15)
        w.panel(w.length/2, .35, w.length, .85, clear_glass("b7ced6"), .15)
        w.box(w.length/2, 1.2, w.length, .1, .08, SILVER, .15)


def pavilion(m):
    """Glass retail entrance: a steel ribbon around clear walls."""
    x0, x1, y0, y1, top = 57.8, 65.3, 14, 25.1, 4.95
    x, y, w, d = (x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0
    m.box(x, y, -.3, w, d, .55, "777d80")
    for a in (y0+.25, y1-.25):
        m.box(x, a, .25, w, .5, top-.25, metal("8f989d"))
    # Steel edge around a glazed roof with three cross beams.
    rim = rectangle(x, y, w, d)
    opening = rectangle(x, y, w-1, d-1)
    m.sides(rim, top-.45, rim, top, metal("9aa3a8"))
    m.sides(opening, top-.45, opening, top, metal("9aa3a8"))
    m.cap(rim, top, metal("aeb7bb"), [opening])
    m.cap(opening, top-.12, clear_glass("a9cbd2"))
    for j in (1, 2, 3):
        m.box(x, y0+j*d/4, top-.4, w-1, .16, .24, SILVER)
    for a in (x0+.4, x1-.4):
        m.box(a, y, .25, .08, d-1, top-.7, clear_glass("a9cbd2"))
        if m.detail:
            for j in range(1, 5):
                m.box(a, y0+j*d/5, .25, .16, .09, top-.7, SILVER)
    m.light(x, y, 2.6, 6, "d9e5e2")


def plaza(m):
    floor = [(E, -30.4), (68, -30.4), (68, 30.4), (E, 30.4)]
    with m.drape():
        m.cap(floor, .13, pavers("cbc8c0"), [COURT])
        for y0, y1 in ((-30.4, S), (N, 30.4)):
            m.cap([(W, y0), (E, y0), (E, y1), (W, y1)], .13, pavers("cbc8c0"))
    # Steel portal over the Broadway doors.
    m.box(46.1, -.9, 4.1, 3.4, 20.4, 1.75, metal("aab2b6"), top="8b9193")
    for y in (-10.7, 8.9):
        m.box(46.1, y, -.4, 3, .7, 4.5, metal("565d63"))
    m.light(47.6, -.9, 3.4, 8, "ffd09a")
    green = "5d7f4b"
    bed(m, 57.6, -12.7, 15.6, 1.9, green, [(x, -12.7, 3.6) for x in (52, 56.5, 61)])
    bed(m, 55, 11, 10, 2, green, [(52, 11, 3.4), (57.5, 11, 3.6)])
    bed(m, 60, -1, 5.5, 2.6, "b79a4b")
    for i in range(5):
        x = 6+i*7.48
        m.box(x, -29.2, -.3, 1.8, 1.8, 1.5, "8f8c86")
        m.tree(x, -29.2, 1.2, 4.6, "Pyrus calleryana")
        if i > 2:
            m.box(x+14, 28.6, -.3, 1.8, 1.8, 1.4, "8f8c86")
            m.tree(x+14, 28.6, 1.1, 4.2, "Pyrus calleryana")
    if m.detail:
        for y in (-7, 5):
            for x in (53, 58):
                m.box(x, y, 0, 2.6, .7, .55, "4b4f50")


def build(m):
    m.prism(SHAFT, -3, SILL, PIER, cap=False)
    m.prism(SHAFT, SILL, CROWN, GLASS, cap=False)
    for side, wall in enumerate(m.walls(SHAFT)):
        street_floor(m, side, wall)
        offices(m, side, wall)
    crown(m)
    rooftop(m)
    theater(m)
    plaza(m)
    court(m)
    pavilion(m)
