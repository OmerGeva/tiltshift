"""AARP Headquarters: a round corner tower, pedimented E Street front and long atrium."""
from math import cos, pi, sin, tau
from art import ashlar, brick, circle, edges, glass, lit, metal, warm
from details import archway, pediment

PLACE = dict(
    name="AARP Headquarters", at=[-77.0206719, 38.8965155], angle=0,
    group="building", order=90, detail=62,
    # Representative points of the office block and its separately surveyed atrium.
    replace=[[-.6, .3, 5, 4]],
    view=[6, -6, 16, 18.35, 56, -32],
)

STONE = ashlar("d2c3a8")
RUSTIC = ashlar("c1b094")
BUFF = brick("d3ae7e")
TRIM = "ddd1b9"
DARK = "80745f"
PANE = [glass("47606f"), glass("527080"), glass("3d5361")]
ROOM = [warm("57605c"), warm("625d51")]
GRAVEL = "a69e92"
WHITE = "e9e7df"
STEEL = metal("a9b1b1")
SLATE = metal("5d6262")

# Storey heights are estimates fitted to the surveyed 34.7 m roof.
LOW, MID, BASE, ATTIC, ROOF, EAVE = 4.7, 10.5, 13.9, 30.8, 34.7, 35.25
STEP = (ATTIC-BASE)/5
TOWER = (40.05, -20.05, 9.08)


def pane(a, b):
    """The same rooms stay occupied at both detail levels."""
    k = (a*7919+b*104729) & 0xffff
    k = ((k ^ k >> 7)*40503 & 0xffff) >> 5
    return ROOM[k % 2] if k < 330 else PANE[k % 3]


def opening(w, s, z, width, h, paint, out=.07, bar=True):
    w.panel(s, z, width, h, paint, out)
    if w.model.detail:
        w.panel(s, z-.2, width+.34, .2, TRIM, out+.05)
        if bar:
            w.panel(s, z+h*.74, width, .09, TRIM, out+.04)


def rooms(w, stations, seed, width=1.5, low=True, start=0):
    """Five brick storeys, the stone attic, and the stone storey below."""
    for i, s in enumerate(stations):
        for j in range(start, 5):
            opening(w, s, BASE+j*STEP+.8, width, 1.95, pane(seed+i, j+2))
        opening(w, s, ATTIC+.75, width, 1.75, pane(seed+i, 7))
        if low:
            opening(w, s, MID+.75, width, 1.85, pane(seed+i, 1))


def dress(w, a, b, corners=True):
    """Belts, attic stone and deep cornice for one stretch of wall."""
    c, n = (a+b)/2, b-a
    w.panel(c, ATTIC, n, ROOF-ATTIC, STONE, .035)
    w.box(c, ATTIC-.12, n+.2, .34, .34, TRIM, .1)
    w.box(c, ROOF-.75, n+.7, .7, .45, TRIM, .2)
    w.box(c, ROOF-.3, n+1.3, 1.25, EAVE-ROOF+.3, TRIM, .2, top="c0b7a5")
    if w.model.detail:
        for z in (BASE+STEP*.86, ATTIC-STEP*.46):
            w.panel(c, z, n, .42, TRIM, .045)


def plinth(w, stations, seed, bay, a, b):
    """Rusticated shops, tall paired lights and a stone string course."""
    c, n = (a+b)/2, b-a
    w.panel(c, -2.5, n, LOW+2.5, RUSTIC, .04)
    w.box(c, LOW-.1, n+.3, .5, .5, TRIM, .14)
    w.box(c, MID-.2, n+.2, .4, .4, TRIM, .1)
    w.box(c, BASE-.25, n+.3, .5, .45, TRIM, .14)
    for i, s in enumerate(stations):
        w.panel(s, .35, bay*.62, 3.35, pane(seed+i, 21), .08)
        for e in (-1, 1):
            w.panel(s+e*bay*.2, LOW+.95, .95, 3.95, pane(seed+i, 23+e), .08)
        if w.model.detail:
            w.panel(s, 2.9, bay*.62, .12, SLATE, .11)
            for e in (-1, 1):
                w.panel(s+e*bay*.2, LOW+3.6, .95, .1, TRIM, .11)
    if w.model.detail:
        for z in (.1, 1.2, 2.3, 3.4):
            for k in range(len(stations)+1):
                s = a+n*k/len(stations)
                w.panel(min(max(s, a+.6), b-.6), z, 1.2, .1, DARK, .065)


def shaft(m, x, y, z, top, r):
    m.column(x, y, z, r, top-z, STONE, 12 if m.detail else 5, r*.87, cap=False)
    if m.detail:
        m.box(x, y, z, r*2.5, r*2.5, .4, TRIM)
        m.column(x, y, z+.4, r*1.15, .35, TRIM, 12)
        m.column(x, y, top-.75, r*.9, .45, TRIM, 12, r*1.24)
    m.box(x, y, top-.3, r*2.6, r*2.6, .3, TRIM)


def masses(m):
    low = [(-48.88,-29.14),(36.4,-29.14),(36.4,-26),(40,-20),(48.6,-17.66),(49.1,-7.58),
           (48.57,-4.89),(48.64,31.22),(10.21,31.3),(9.83,19.4),(3.55,19.4),(3.5,-18.2),
           (-6,-18.17),(-6,19.43),(-10.12,19.48),(-9.82,31.37),(-48.72,30.92),
           (-48.74,10.41),(-46.37,10.41),(-46.38,1.67),(-48.84,1.67)]
    m.prism(low, -3, BASE, STONE, "b9ad98")
    # Four roofless loggias cut the E Street front on either side of the pavilion.
    front = [(-48.88,-29.14)]
    for a, b in ((-28,-24.6),(-15.3,-12.3)):
        front += [(a,-29.14),(a,-25.2),(b,-25.2),(b,-29.14 if b < -20 else -28.2)]
    for a, b in ((12.3,15.3),(24.6,28)):
        front += [(a,-28.2 if a < 20 else -29.14),(a,-25.2),(b,-25.2),(b,-29.14)]
    high = front+low[1:5]+[(49.1,-7.58),(45.34,-7.57),(45.34,-4.88)]+low[6:]
    m.prism(high, BASE, ROOF, BUFF, GRAVEL)
    return low, high


def south(m):
    w = m.wall((-48.88,-29.14), (36.4,-29.14))
    o = 48.88
    left = [-46.1+4.05*i for i in range(5)]
    base = [-46+4.6*i for i in range(9)]
    plinth(w, [x+o for x in base], 3, 4.6, 0, o-5.7)
    plinth(w, [x+o for x in (9.2,13.8,18.4,23,27.6,32.2)], 31, 4.6, o+5.7, w.length)
    rooms(w, [x+o for x in left], 11, low=False)
    rooms(w, [30.3+o, 33.9+o], 41, low=False)
    for i in range(27):
        x = -46.6+3.2*i
        if x < 35.5:
            opening(w, x+o, MID+.75, 1.35, 1.85, pane(60+i, 1))
    dress(w, 0, o-28)
    dress(w, o+28, w.length)
    for sign, seed in ((-1, 71), (1, 83)):
        c = sign*19.95
        for i in range(3):
            for j in range(3):
                opening(w, c+o+(i-1)*2.85, BASE+j*STEP+.8, 1.4, 1.95, pane(seed+i, j))
        w.panel(c+o, 26.1, 9.3, ROOF-26.1, STONE, .04)
        for i in range(3):
            for z in (27.8, 31.35):
                opening(w, c+o+(i-1)*2.85, z, 1.4, 1.9, pane(seed+i, int(z)))
        # One entablature and cornice bridge both open bays.
        e = sign*20.15
        w.box(e+o, 25.6, 15.7, 1.7, 1.25, TRIM, -.3)
        w.box(e+o, 33.1, 15.7, 1.15, 1.6, STONE, -.5)
        w.box(e+o, ROOF-.3, 16.2, 1.8, EAVE-ROOF+.3, TRIM, 0, top="c0b7a5")
        for x, width in ((13.8,3), (26.3,3.4)):
            shaft(m, sign*x, -28.2, BASE, 25.6, .88)
            for k in (-1, 1):
                m.box(sign*x+k*(width/2-.28), -28.65, 26.85, .56, .9, 6.25, STONE)


def pavilion(m):
    w = m.wall((-12.3,-28.2), (12.3,-28.2))
    c = w.length/2
    w.panel(c, BASE, w.length, ROOF-BASE, STONE, .04)
    # Upper arch, set within a stone surround.
    w.arch(c, BASE+.3, 6.7, 11.1, glass("40535d"), .09, 14 if m.detail else 6)
    archway(w, c, BASE+8.05, 3.35, .85, .55, STONE, TRIM, .1, 14 if m.detail else 6)
    for e in (-1, 1):
        w.box(c+e*3.8, BASE, .9, .6, 8.05, STONE, .35)
        for x in (5.75, 10.3):
            shaft(m, e*x, -28.72, BASE, 25.6, .86)
            w.box(c+e*x, 25.6, 2.5, 1.7, 1.25, TRIM, .55)
        if m.detail:
            w.panel(c+e*1.12, BASE+.3, .13, 10.7, TRIM, .13)
            w.panel(c, BASE+2.9+e*1.6, 6.7, .13, TRIM, .13)
            w.panel(c, BASE+7.8, 6.7, .13, TRIM, .13)
    w.box(c, 25.75, w.length, .8, 1, TRIM, .2)
    for i in range(10):
        s = c+(i-4.5)*1.86
        w.panel(s, 27.8, 1.02, 5, pane(97+i, 5), .08)
        if m.detail:
            w.panel(s, 30.2, 1.02, .12, TRIM, .12)
            w.box(s+.93, 27.4, .42, .3, 5.8, STONE, .1)
    w.box(c, 33.4, 24.9, 1.7, 1.3, TRIM, .3)
    pediment(w, c, ROOF, 25.4, 3.55, STONE, TRIM, 1.05)
    a, b, z, top = -29.5, -24.8, ROOF+.02, 38.4
    for x in (-12.9, 12.9):
        q = [(x,a,z), (x,b,z), (0,b,top), (0,a,top)]
        m.quad(*(q if x < 0 else q[::-1])[::-1], "c3c7c4")
    m.tri((12.9,b,z), (-12.9,b,z), (0,b,top), STONE)
    # Street entrance under the lower voussoir arch.
    f = m.wall((-5.7,-29.14), (5.7,-29.14))
    f.panel(5.7, -2.5, 11.4, 12.8, STONE, .04)
    f.box(5.7, BASE-.25, 11.6, .5, .45, TRIM, .14)
    f.arch(5.7, 0, 6.4, 8.75, glass("33434a"), .09, 14 if m.detail else 6)
    archway(f, 5.7, 5.55, 3.2, 1.5, .5, STONE, TRIM, .1, 14 if m.detail else 6)
    for e in (-1, 1):
        f.box(5.7+e*3.95, -2.5, 1.55, .6, 8, RUSTIC, .3)
        f.box(5.7+e*3.95, 5.2, 1.8, .85, .4, TRIM, .42)
    f.box(5.7, 3.05, 6.3, 1.5, .65, SLATE, .7)
    f.panel(5.7, 0, 5.3, 2.85, warm("6d675c"), .13)
    if m.detail:
        for e in (-1, 0, 1):
            f.panel(5.7+e*1.32, 0, .1, 3, STEEL, .17)
        for e in (-1, 1):
            f.panel(5.7+e*1.5, 3.7, .12, 4.5, STEEL, .15)
        for z in (5.2, 6.8):
            f.panel(5.7, z, 5.9, .12, STEEL, .15)
    m.light(0, -30.6, 2.8, 6, "ffd09a")


def east(m):
    # Two-bay pavilion beside the tower, then the long wing with glazed bays.
    p = m.wall((48.62,-17.66), (49.1,-7.58))
    dress(p, 1.1, p.length)
    rooms(p, [3.7, 7.4], 111)
    plinth(p, [3.6, 7.6], 113, 3.8, 1.1, p.length)
    w = m.wall((48.57,-4.89), (48.64,31.22))
    dress(w, 0, w.length)
    rooms(w, [1.75, 4.65, 31.45, 34.35], 121)
    plinth(w, [2.3+4.5*i for i in range(8)], 131, 4.5, 0, w.length)
    for i, s in enumerate((9.15, 13.6, 18.05, 22.5, 26.95)):
        wide = not i % 2
        n = 4.7 if wide else 1.25
        z0 = MID+.35 if wide else BASE+.7
        w.panel(s, z0, n, ATTIC-.45-z0, metal("66747a"), .09)
        for j in range(6 if wide else 5):
            z = ATTIC-.45-(j+1)*STEP+.8
            for k in range(3 if wide else 1):
                x = s+(k-1)*n/3 if wide else s
                w.panel(x, max(z, z0+.1), n/3-.14 if wide else n-.2, 2.35, pane(141+3*i+k, j), .12)
        if wide:
            for k in (-1, 0, 1):
                opening(w, s+k*1.55, ATTIC+.75, 1.05, 1.75, pane(161+3*i+k, 7))
        else:
            opening(w, s, ATTIC+.75, 1.05, 1.75, pane(161+3*i, 7))
    # Side windows in the narrow recess.
    r = m.wall((45.34,-7.57), (45.34,-4.88))
    for j in range(5):
        r.panel(1.35, BASE+j*STEP+.8, 1.5, 1.95, pane(171, j), .07)


def tower(m):
    x, y, r = TOWER
    n = 32 if m.detail else 16
    m.column(x, y, -3, r, LOW+3, RUSTIC, n, cap=False)
    m.column(x, y, LOW, r, BASE-LOW, STONE, n, cap=False)
    m.column(x, y, BASE, r-.05, ATTIC-BASE, BUFF, n, cap=False)
    m.column(x, y, ATTIC, r-.02, ROOF-ATTIC+1.1, STONE, n, cap="b9afa0")
    for z, h, d in ((LOW-.15,.45,.24),(MID-.2,.4,.2),(BASE-.25,.45,.24),(ATTIC-.15,.38,.24),(ROOF-.4,.42,.34)):
        m.column(x, y, z, r+d, h, TRIM, n)
    if m.detail:
        for z in (BASE+STEP*.86, ATTIC-STEP*.46):
            m.column(x, y, z, r+.02, .4, TRIM, n, cap=False)

    def face(a, half=2):
        u, v = (x+r*cos(a), y+r*sin(a)), (-sin(a), cos(a))
        return m.wall((u[0]-half*v[0], u[1]-half*v[1]), (u[0]+half*v[0], u[1]+half*v[1]))

    # Windows are 22.5 degrees apart, centred on the diagonal corner entrance.
    for k in range(-4, 5):
        w = face(-pi/4+k*tau/16)
        for j in range(5):
            opening(w, 2, BASE+j*STEP+.8, 1.72, 1.95, pane(181+k, j), .1)
        opening(w, 2, ATTIC+.7, 1.6, 1.75, pane(181+k, 7), .1)
        opening(w, 2, MID+.75, 1.72, 1.9, pane(181+k, 1), .1)
        if abs(k) > 1:
            opening(w, 2, LOW+.95, 1.5, 3.95, pane(181+k, 9), .1)
            w.panel(2, .3, 2.1, 3.2, pane(181+k, 12), .1)
        else:
            opening(w, 2, 7.6, 1.72, 2.1, pane(181+k, 9), .1)
    # Square entrance porch under a heavy lintel.
    w = face(-pi/4, 3.2)
    for e in (-1, 1):
        w.box(3.2+e*2.5, -2.5, 1.35, 1.7, 8.6, RUSTIC, -.1)
        w.box(3.2+e*2.5, 4.3, 1.55, 1.95, .4, TRIM, -.05)
    w.box(3.2, 6.1, 6.7, 2, .9, TRIM, -.05)
    w.panel(3.2, -.2, 3.65, 6.3, "756a59", .34)
    w.panel(3.2, 0, 1.9, 2.9, warm("8b6846"), .4)
    w.panel(3.2, 3.6, 1.6, 1.5, PANE[2], .4)
    w.box(3.2, 4.0, .42, .42, 1.15, lit("ffe0a6"), .72)
    m.light(*w.xy(3.2, 1.2), 3.8, 5.5, "ffcf94")
    # Open belvedere: sixteen broad voids separated by slotted piers.
    foot, head = 35.8, 38.55
    for k in range(16):
        a = -pi/4+(k+.5)*tau/16
        m.box(x+(r-.45)*cos(a), y+(r-.45)*sin(a), foot, .8, 1.55, head-foot, STONE, a, top=False, bottom=False)
        if m.detail:
            face(a).panel(2, foot+.35, .32, head-foot-.7, "6f6557", .02)
            b = -pi/4+k*tau/16
            rail = face(b)
            rail.box(2, foot+.72, 2.1, .3, .16, TRIM, -.4)
            for q in range(4):
                rail.box(1.25+q*.5, foot, .18, .18, .72, TRIM, -.4)
    outer, wide, inner = circle(x,y,r,n), circle(x,y,r+.62,n), circle(x,y,r-.95,n)
    m.sides(outer, head, outer, 39.45, STONE)
    m.sides(outer, 39.45, wide, 39.75, TRIM)
    m.sides(wide, 39.75, wide, 40.1, TRIM)
    m.sides(inner[::-1], head, inner[::-1], 40.1, STONE)
    for (a, b), (c, d) in zip(edges(wide), edges(inner)):
        m.quad((*a,40.1), (*b,40.1), (*d,40.1), (*c,40.1), "c9bea9")
    for (a, b), (c, d) in zip(edges(outer), edges(inner)):
        m.quad((*b,head), (*a,head), (*c,head), (*d,head), DARK)
    # Shallow translucent wheel over the belvedere.
    m.column(x, y, 39.35, r-.95, .95, "ebe2d9", n, .8, cap=WHITE)
    for k in range(16):
        a = -pi/4+k*tau/16
        if m.detail:
            m.beam((x+cos(a)*.8,y+sin(a)*.8,40.33), (x+cos(a)*(r-.95),y+sin(a)*(r-.95),39.4), .07, "a99b92", 3)
            m.box(x+(r+.05)*cos(a+tau/32), y+(r+.05)*sin(a+tau/32), 40.1, .8, 1.5, .33, TRIM, a+tau/32)
    m.light(x, y, 37, 9, "ffd6a0")


def back(m):
    """Alley and atrium windows keep the solid outline readable in orbit."""
    for a, b, n, seed in (((-48.84,1.67),(-48.88,-29.14),8,201), ((-48.72,30.92),(-48.74,10.41),5,211)):
        w = m.wall(a, b)
        rooms(w, [w.length*(i+.5)/n for i in range(n)], seed)
        dress(w, 0, w.length)
    for a, b, seed in (((3.55,19.4),(3.5,-18.2),221), ((-6,-18.17),(-6,19.43),231)):
        w = m.wall(a, b)
        rooms(w, [w.length*(i+.5)/9 for i in range(9)], seed, 1.7)
        w.box(w.length/2, ROOF-.1, w.length, .5, .5, TRIM, .05)
    for a, b, seed in (((10.21,31.3),(9.83,19.4),241), ((-10.12,19.48),(-9.82,31.37),251)):
        w = m.wall(a, b)
        rooms(w, [2.2, 5.9, 9.6], seed, 1.7)
    for a, b, stations, seed in (((-46.37,10.41),(-46.38,1.67),(2.4,6.3),261),
                                 ((3.5,-18.2),(-6,-18.17),(1.7,4.75,7.8),271),
                                 ((9.83,19.4),(3.55,19.4),(3.1,),281), ((-6,19.43),(-10.12,19.48),(2.05,),291)):
        rooms(m.wall(a, b), stations, seed, 1.7)
    # Low atrium glazing in the slot, and the high bridge that crosses it.
    y0, y1 = -18.1, 19.35
    for x, z, u, v in ((-6,8.1,-1.23,9), (-1.23,9,3.52,8.1)):
        m.quad((x,y0,z), (u,y0,v), (u,y1,v), (x,y1,z), glass("6e8d96"))
    m.quad((3.52,y1,0), (-6,y1,0), (-6,y1,8.1), (3.52,y1,8.1), glass("516d76"))
    m.tri((3.52,y1,8.1), (-6,y1,8.1), (-1.23,y1,9), glass("516d76"))
    if m.detail:
        for i in range(13):
            y = y0+.2+(y1-y0-.4)*i/12
            for x in (-6, 3.52):
                m.beam((x,y,8.16), (-1.23,y,9.06), .08, WHITE, 3)
    m.box(-1.23, -10.4, 30.6, 9.55, 1.7, 2.9, STONE, top=TRIM)


def rooftop(m):
    # Setbacks and equipment are placed by eye, not surveyed individually.
    top, rim = 38.4, "d5cebf"
    west = [(-42,-14),(-20,-14),(-20,-1.5),(-10.5,-1.5),(-10.5,15.5),(-19.5,15.5),(-19.5,18.2),(-42,18.2)]
    east = [(19.5,-13),(34,-13),(34,20.5),(21.5,20.5),(21.5,15.5),(10.5,15.5),(10.5,-.5),(19.5,-.5)]
    for plan in (west, east):
        m.prism(plan, ROOF, top, STONE, "9f978b")
        for w in m.walls(plan):
            w.box(w.length/2, top, w.length, .5, .3, rim, -.25)
    # Cooling-tower well with a pair of twin-fan units.
    for x, y, w, d in ((-30.8,29.8,22.4,.5), (-41.8,24.2,.5,11.4), (-19.8,24.2,.5,11.4)):
        m.box(x, y, ROOF, w, d, top-ROOF, STONE, top=rim)
    for x in (-35.5, -26):
        m.box(x, 24.2, ROOF+.4, 8.2, 6.8, 2.5, "c9cccb")
        for e in (-2, 2):
            m.column(x+e, 24.2, ROOF+2.9, 1.65, .4, WHITE, 14 if m.detail else 6, cap="4d5759")
            if m.detail:
                for q in (0, 1):
                    m.box(x+e, 24.2, ROOF+3.32, 3, .3, .08, "c3c8c8", pi/4+q*pi/2)
    # Paved terraces, planting and pergola above 6th Street.
    m.box(-38.5, -24.3, ROOF, 16.5, 6.3, .15, WHITE)
    m.box(-7, -21.6, ROOF, 70, 1, .12, WHITE)
    m.box(38.7, 3.4, ROOF, 9, 32, .15, WHITE)
    bed = [(43.2,-9.5),(47.4,-9.5),(47.4,20.5),(43.4,20.5),(44,15),(42.6,8.5),(43.5,2),(42.2,-4)]
    m.prism(bed, ROOF, ROOF+.4, "8d8573", "775d50")
    for y in (6.4, 14):
        m.box(37, y, ROOF+2.7, 4.6, 7, .16, "a7adab")
        if m.detail:
            for a in (-2.1, 2.1):
                for b in (-3.3, 3.3):
                    m.box(37+a, y+b, ROOF+.15, .16, .16, 2.55, SLATE)
    # Rainwater and service pipes trace the atrium parapet.
    for k in range(3 if m.detail else 0):
        d = 1.1+.45*k
        path = [(-6-d,1,35.1), (-6-d,-18.2-d,35.1), (3.5+d,-18.2-d,35.1), (3.5+d,1,35.1)]
        m.rail(path, .16 if m.detail else .4, WHITE, 5 if m.detail else 3)
    for x, y, w, d, h in ((14.5,-10.3,3.4,2.6,1.9), (17.5,-4.5,2.6,3,1.7), (-14.5,26,2,6,1.3), (16.5,22,3,2,1.4))[:4 if m.detail else 2]:
        m.box(x, y, ROOF, w, d, h, STEEL)
    m.rail([(15.5,-13.5,35.4), (15.5,-15.7,35.4), (24,-15.7,35.4)], .42, WHITE, 5 if m.detail else 3)
    m.rail([(16.5,23,35.4), (16.5,26,35.4), (31,26,35.4)], .42, WHITE, 5 if m.detail else 3)
    if m.detail:
        m.column(12.3, -5.5, ROOF, .13, 1.7, STEEL, 6)
        m.lathe(12.3, -5.5, [(.25,36.2), (1.2,36.5), (1.95,37.2)], WHITE, 14)
        for y in (11.8, 4.2):
            m.box(13.2, y, top+.02, 3, 6.4, .35, "d8dcda")
        for y, s in ((12.5,8.6), (-9,7.5)):
            m.box(-26, y, top, s, 1.2, .7, STEEL)
        for y in range(-7, 20, 4):
            m.box(41.3, y, ROOF+.15, .9, .9, .7, "c8bda9")


def build(m):
    masses(m)
    south(m)
    pavilion(m)
    east(m)
    tower(m)
    back(m)
    rooftop(m)
