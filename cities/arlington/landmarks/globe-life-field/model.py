"""Globe Life Field, Arlington, Texas. Original simplified geometry, roof parked open.

Local metres. Zero is the excavated field bed found by the 2019 lidar flight,
so the north plaza lies near z=15 and the east street near z=20.
"""
from math import cos, hypot, pi, radians, sin
from art import (
    along, brick, circle, clay, convex_parts, display, glass, lit, metal, rectangle, seats,
    standing_seam, turf, window,
)
from architecture import stand
from details import flag

PLACE = dict(name="Globe Life Field", at=[-97.0840383, 32.74746709], angle=0,
             group="attraction", view=[-22, 0, 24, 17.0, 50, 203], detail=150,
             anchor=[0, 0, 86], replace=[])

BRICK = brick("9d5443")
STONE = "d9cfba"
PALE = "c5c9c6"
STEEL = metal("4b5254")
DARK = "3b4244"
PANE = glass("456878")
ROOF = "cfd4d4"
SEAT = "35574b"
SLAB = "a9a89f"

FIELD = .5
HOME = (-33, -52)
TURN = 17                      # first-base line, degrees north of east
FLY = 128                      # estimated westward travel of the roof
BAY = 18.2                     # truss panel spacing in the lidar
PIERS = [-114.8+BAY*i for i in range(13)]

# Rings run from the left-field corner behind home plate to right field.
MID = [(-88, 40), (-90, 15), (-88, -19), (-84, -45), (-73, -70), (-50, -88), (-22, -92),
       (5, -83), (45, -68), (63, -53), (77, -36), (83, -12), (82, 14), (78, 46)]
# The survey's temporary excavation is replaced below the finished decks.
PLACE["cut"] = convex_parts([(-92, 84)]+MID+[(90, 60), (98, 88)])
SHELL = [(-132, 90), (-113, -87), (-95, -87), (-95, -100), (88, -100), (88, -92),
         (132, -53), (99, 90)]

# Roof stations: y, crown, underside, closed panel west and east, outer eaves.
ROWS = [(103, 49.5, 46.3, -60, 64, -113, 96), (60, 66.2, 56, -58, 68, -112, 106),
        (27, 79, 63.5, -44, 84, -111, 113.5), (-28, 85.2, 64.5, -36, 92, -110, 126),
        (-52, 72.8, 60, -41, 87, -109, 131), (-104, 46, 43, -46, 82, -108, 88)]


def field(t, d=0):
    """A point t metres up the first-base line and d metres into fair ground."""
    a = radians(TURN)
    return HOME[0]+t*cos(a)-d*sin(a), HOME[1]+t*sin(a)+d*cos(a)


def spray(r, a):
    a = radians(TURN+a)
    return HOME[0]+r*cos(a), HOME[1]+r*sin(a)


FRONT = [field(-2, 100), field(-6, 75), field(-12, 50), field(-17, 25), (-49, -57), (-40, -65),
         (-25, -67), field(24, -17), field(50, -14), field(75, -8), field(98, -2),
         spray(103, 11), spray(114, 22.5), spray(122, 33)]
# Published fence distances at estimated bearings.
FENCE = [spray(99.4, 0), spray(103, 11), spray(114, 22.5), spray(122, 33), spray(124, 45),
         spray(125, 55), spray(113.4, 67.5), spray(103, 80), spray(100.3, 90)]


def offset(path, d):
    """Move an open counterclockwise path outward."""
    out = []
    for i, p in enumerate(path):
        a, b = path[max(0, i-1)], path[min(len(path)-1, i+1)]
        n = hypot(b[0]-a[0], b[1]-a[1])
        out.append((p[0]+d*(b[1]-a[1])/n, p[1]-d*(b[0]-a[0])/n))
    return out


def deck(m, front, back, z, top, rows, base=None):
    stand(m, front[::-1], back[::-1], z, top, rows, SEAT, SLAB, base=base)


def sheet(m, a, b, c, d, tint, under=DARK, gap=.9):
    """A roof plane with a dark soffit."""
    m.quad(a, b, c, d, tint)
    m.quad(*[(x, y, z-gap) for x, y, z in (c, b, a, d)], under)


def diamond(m):
    z = FIELD
    rest = FENCE[4:-1]
    m.prism(FRONT+rest, -1.2, z, SLAB, cap=clay("9c5542"))
    # Warning track is the visible rim around the turf.
    grass = [field(4, 96), field(-4, 73), field(-7, 50), field(-8, 28), field(-9, 4),
             field(-6, -6), field(4, -9), field(28, -8), field(50, -7), field(73, -4), field(95, 4)]
    grass += [along(p, HOME, .042) for p in FENCE[1:-1]]
    m.cap(grass, z+.05, turf("5c9147"))
    if m.detail:
        for j in range(5):
            a, b = 7+j*16, 15+j*16
            ring = [spray(62, a), spray(97, a), spray(97, b), spray(62, b)]
            m.cap(ring, z+.09, turf("6ba052"))
    skin = clay("b56f49")
    c = field(18.4, 18.4)
    arc = [(c[0]+29*cos(radians(TURN+a)), c[1]+29*sin(radians(TURN+a))) for a in range(-40, 131, 10)]
    m.cap([field(0, -2), field(29, -2)]+arc[1:-1]+[field(-2, 29), field(-2, 0)], z+.14, skin)
    m.cap([field(4, 4), field(24, 4), field(24, 24), field(4, 24)], z+.19, turf("669b4c"))
    m.cap(circle(*HOME, 4, 16), z+.21, skin)
    m.cap(circle(*field(13.04, 13.04), 2.75, 14), z+.25, skin)
    a = radians(TURN)
    for p in (HOME, field(27.4), field(27.4, 27.4), field(0, 27.4)):
        m.cap(rectangle(*p, .9, .9, a), z+.29, "f7f3e6")
    m.cap([field(1), field(98), field(98, .22), field(1, .22)], z+.24, "f7f3e6")
    m.cap([field(0, 1), field(.22, 1), field(.22, 99), field(0, 99)], z+.24, "f7f3e6")
    for a, b in zip(FENCE, FENCE[1:]):
        w = m.wall(b, a)
        w.box(w.length/2, z, w.length, .5, 2.44, "2f5746")
        if m.detail:
            w.box(w.length/2, z+2.44, w.length, .56, .14, "d9b84b")
    for p in (FENCE[0], FENCE[-1]):
        m.column(*p, z, .32, 27, "f0c93a", 6)


def bowl(m):
    deck(m, FRONT, offset(MID, -13), 2.1, 13.5, 9, -1)
    deck(m, offset(MID, -19), offset(MID, -6), 15.5, 22.4, 6)
    deck(m, offset(MID, -5), offset(MID, 16), 23.2, 40, 10)
    # Club glazing in the slots between the decks.
    for d, z, h in ((-13, 13.5, 2), (-6, 22.4, .9)):
        path = offset(MID, d)
        for i, (a, b) in enumerate(zip(path, path[1:])):
            m.quad((*b, z), (*a, z), (*a, z+h), (*b, z+h), PANE)
            if m.detail and i%4 == 1:
                p, q = along(a, b, .3), along(a, b, .55)
                m.quad((*q, z+.3), (*p, z+.3), (*p, z+h-.1), (*q, z+h-.1), window("e6b36f"))
    # Left-field decks step up beneath the arcade.
    front = [FENCE[8], FENCE[7], FENCE[6], (-1, 66)]
    back = [(-68, 68), (-49, 72), (-23, 77), (3, 79)]
    stand(m, front, back, 3, 11.5, 9, SEAT, SLAB, base=-1)
    stand(m, [(-70, 65), (-48, 69), (3, 76)], [(-72, 85), (-48, 86), (3, 86)], 15.5, 24, 9, SEAT, SLAB)
    # The low dark batter's eye joins the centre-field terrace.
    a, b = (-1, 66), FENCE[4]
    m.prism([a, b, FENCE[3], (92, 51), (92, 88), (3, 88)], -1, 9.2, "355c49", cap="3d6350")
    m.prism([(8, 74), (44, 64), (60, 50), (92, 54), (99, 88), (8, 88)], 9.2, 16.2, "355c49", cap="b3aa9c")


def shell(m):
    ring = offset(MID, 16)
    hole = [(-104, 84)]+ring+[(90, 84)]
    m.sides(SHELL, 11, SHELL, 34, STONE)
    m.cap(SHELL, 34, PALE, [hole])
    m.quad((*hole[-1], 28), (*hole[0], 28), (*hole[0], 34), (*hole[-1], 34), SLAB)
    m.cap([(-104, 84), (90, 84), (90, 90), (-104, 90)], 29.4, SLAB)
    walls = m.walls(SHELL)
    # West service front with truck bays, and warm limestone elsewhere.
    west, east, corner = walls[0], walls[6], walls[5]
    for j in range(9):
        west.panel(14+j*18.5, 15.2, 12, 5.8, DARK, .1)
        if m.detail:
            west.panel(14+j*18.5, 25, 12, 3.2, PANE, .1)
    for w in (east, corner):
        w.panel(w.length/2, 34, w.length, 10, PANE, .05)
        w.panel(w.length/2, 32.8, w.length, 1.2, DARK, .15)
        n = round(w.length/18.2)
        step = w.length/n
        for i in range(n):
            if i%3 != 1 or w is corner:
                w.panel((i+.5)*step, 20.4, step*.76, 11, PANE, .12)
            if m.detail:
                for k in range(4):
                    w.panel((i+k/4)*step, 34, .22, 10, STEEL, .12)
                    if i%3 != 1 or w is corner:
                        w.panel((i+.16+.68*k/3)*step, 20.4, .2, 11, STEEL, .18)
            if (i*5+2)%4 == 0:
                w.panel((i+.4)*step, 35.2, 3.6, 3, window("e8b875"), .16)
    # Rooftop plant follows the west service wing.
    for y, d in ((58, 38), (-46, 44)):
        m.box(-116+y*.05, y, 34, 7, d, 3.4, "aeb4b1")


def front(m, side):
    """A rail truss, its brick piers and tall glazing. side is +1 at the north."""
    north = side > 0
    y0, y1 = (90.3, 106.1) if north else (-86.9, -106)
    top = 45.9 if north else 42.5
    x0, x1 = (-188.5, 106) if north else (-170, 90)
    built = -115 if north else -95
    base = 13.4
    mid, wide = (y0+y1)/2, abs(y1-y0)
    m.box((x0+x1)/2, mid, top-1.7, x1-x0, wide, 1.7, STEEL, top="c9cbc6")
    if m.detail:
        for y in (y0+side, y1-side):
            m.box((x0+x1)/2, y, top, x1-x0, .7, .22, "7a8283")
    # Open truss and towers extend west over the service yard.
    low = top-9
    for y in (y0+side*.8, y1-side*.8):
        m.box((x0+built)/2, y, low, built-x0, 1, 1, STEEL)
    n = 4
    step = (built-x0)/n
    for i in range(n+1):
        x = x0+1+i*step*.985
        for y in (y0+side*.8, y1-side*.8):
            if i < n:
                m.box(x, y, base-2, 1.4, 1.4, top-base+.4, STEEL)
                m.beam((x, y, low), (x+step/2, y, top-1.6), .42, STEEL, 4)
                m.beam((x+step/2, y, top-1.6), (x+step*.96, y, low), .42, STEEL, 4)
        if i < n:
            m.beam((x, y0+side, base), (x, y1-side, low), .36, STEEL, 4)
            m.beam((x, y1-side, base), (x, y0+side, low), .36, STEEL, 4)
    # Curtain wall, read as separate bays between full-height piers.
    glaze = y1-side*3.2
    xs = PIERS if north else [-92+BAY*i for i in range(10)]
    a, b = xs[0], xs[-1]
    m.box((a+b)/2, glaze, 14, b-a, .4, top-15.7, PANE)
    w = m.wall((b, glaze), (a, glaze)) if north else m.wall((a, glaze), (b, glaze))
    for i, x in enumerate(xs):
        m.box(x, y1-side*.9, 12, 3.2, 3.2, top-13.7, BRICK)
        m.box(x, y1-side*.9, 12, 3.7, 3.7, 6.5, STONE)
        if north and x > -82:
            m.box(x, 88.6, 15, 2.8, 2.6, top-16.7, BRICK)
        if i < len(xs)-1:
            s = (i+.5)*BAY
            if (i*3+1)%5 == 0:
                w.panel(s-3.1, 24, 4.2, 4, window("e9b673"), .3)
            if m.detail:
                for k in (-1, 0, 1):
                    w.panel(s+k*4.2, 14, .24, top-15.7, STEEL, .36)
                for z in (20, 24, 29, 34, 39):
                    w.panel(s, z, BAY-3, .26, STEEL, .42)
            w.panel(s, 15, 9, 3.6, window("d9a869") if i in (4, 8) else DARK, .48)
            m.light(xs[i]+BAY/2, y1+side*2, 17, 9, "ffc68a")


def arcade(m):
    """The bridge concourse: arched brick cross walls linking inner and outer piers."""
    for x in PIERS[2:]:
        for s in (-1, 1):
            face = x+s*1.2
            pts = [(89.6, 43.9), (89.6, 34)]
            n = 8 if m.detail else 4
            pts += [(96.6-5.4*cos(pi*j/n), 34+5.4*sin(pi*j/n)) for j in range(n+1)]
            pts += [(103, 34), (103, 43.9)]
            # The arch spandrel is a fan from the two upper corners.
            half = len(pts)//2
            for j in range(1, half):
                p, q = pts[j], pts[j+1]
                m.tri((face, *pts[0]), (face, *p), (face, *q), BRICK)
            for j in range(half, len(pts)-2):
                p, q = pts[j], pts[j+1]
                m.tri((face, *pts[-1]), (face, *p), (face, *q), BRICK)
            m.tri((face, *pts[0]), (face, *pts[half]), (face, *pts[-1]), BRICK)
    # Short bridge stands occupy the bays above left field.
    for a, b in zip(PIERS[2:8], PIERS[3:9]):
        deck(m, [(b-1.7, 82), (a+1.7, 82)], [(b-1.7, 88), (a+1.7, 88)], 27.6, 32, 5)
    # North-east corner portal.
    m.box(103.6, 97.5, 14, 5.6, 19, 32.6, BRICK, top="8a5145")
    wall = m.wall((106.4, 88), (106.4, 107))
    wall.arch(9.5, 19.5, 11, 23, PANE, .12, 12 if m.detail else 6)
    if m.detail:
        for k in (-1, 0, 1):
            wall.panel(9.5+k*2.8, 19.5, .2, 17 if k else 22, STEEL, .2)


def truss(m, line, crown, chord, bays):
    """One open roof truss. Its two chords remain at both detail levels."""
    for path in (crown, chord):
        for (p, h), (q, k) in zip(zip(line, path), zip(line[1:], path[1:])):
            m.beam((*p, h), (*q, k), .55, STEEL, 4)
    for i, n in enumerate(bays):
        if not m.detail:
            n = max(1, n//2)
        at = lambda t, path: (*along(line[i], line[i+1], t), path[i]+(path[i+1]-path[i])*t)
        for j in range(n):
            m.wire(at(j/n, chord), at((j+.5)/n, crown), .27, STEEL)
            m.wire(at((j+.5)/n, crown), at((j+1)/n, chord), .27, STEEL)


def roof(m):
    crown = [r[1] for r in ROWS]
    chord = [r[2] for r in ROWS]
    bays = (5, 4, 6, 3, 6)
    for i, (a, b) in enumerate(zip(ROWS, ROWS[1:])):
        ya, za, ua, wa, ea, la, ra = a
        yb, zb, ub, wb, eb, lb, rb = b
        # Moving panel, parked west. The pale central strip carries the ETFE.
        skin = "edf2f0" if i == 2 else ROOF
        W, E, U, V = wa-FLY, ea-FLY, wb-FLY, eb-FLY
        sheet(m, (U, yb, zb), (V, yb, zb), (E, ya, za), (W, ya, za), skin)
        m.quad((W, ya, za), (W-.1, ya, ua), (U-.1, yb, ub), (U, yb, zb), PALE)
        m.quad((W, ya, za), (U, yb, zb), (U-.1, yb, ub), (W-.1, ya, ua), PALE)
        # East fixed roof falls to the glazed street front.
        tint = standing_seam("d9dfe0")
        sheet(m, (eb, yb, zb-1.2), (rb, yb, 44), (ra, ya, 44), (ea, ya, za-1.2), tint)
        # The west fixed roof nests beneath the moving trusses.
        sheet(m, (lb, yb, 41.4), (wb-2, yb, ub-3), (wa-2, ya, ua-3), (la, ya, 41.4), "b9bfbf")
        if m.detail and i == 2:
            for j in range(1, 18):
                t = j/18
                m.wire((W+(E-W)*t, ya, za+.12), (U+(V-U)*t, yb, zb+.12), .2, "b8c2c2")
        if m.detail and i != 2:
            for j in range(1, 6):
                t = j/6
                m.wire((W+(E-W)*t, ya, za+.1), (U+(V-U)*t, yb, zb+.1), .12, "aab1b1")
    # Fascias at the two rail lines.
    for r, rail in ((ROWS[0], 45.9), (ROWS[-1], 42.5)):
        y, z = r[0], r[1]
        x, w = (r[3]+r[4])/2-FLY, r[4]-r[3]
        m.box(x, y, rail+.5, w, 1.2, z-rail-.55, PALE)
        for j in range(8):
            m.box(x+w*((j+.5)/8-.5), y, rail, 7, 2.2, .9, DARK)
    for j in (0, 2, 3, 5) if m.detail else (0, 5):
        t = 1-j/5
        line = [(r[3]+(r[4]-r[3])*t-FLY, r[0]) for r in ROWS]
        if j in (0, 5):
            truss(m, line, [z-.6 for z in crown], chord, bays)
        else:
            truss(m, line, [z-.6 for z in crown], chord, (2, 2, 3, 1, 3))
    truss(m, [(r[4]-.5, r[0]) for r in ROWS], [z-1.8 for z in crown], [z-.5 for z in chord], bays)


def boards(m):
    """Blank illuminated boards and field lights hung from the roof trusses."""
    for a, b, z, h in (((85.5, 25), (89, -24), 45, 17), ((-52, 76), (-76, 58), 34.5, 9)):
        w = m.wall(a, b) if a[0] > 0 else m.wall(b, a)
        w.box(w.length/2, z, w.length, 1.8, h, DARK)
        w.panel(w.length/2, z+.7, w.length-1.4, h-1.4, display("426d8b"), 1)
        for s in (.2, .8):
            m.wire((*w.xy(w.length*s), z+h), (*w.xy(w.length*s), z+h+5), .3, STEEL)
    lamps = [(x, 88.8, 42.6, 0) for x in (-60, -24, 12, 48)]
    lamps += [(82, 44, 58, pi/2), (87, -40, 60, pi/2), (-46, 20, 55, pi/2), (-37, -34, 55, pi/2)]
    for x, y, z, a in lamps:
        m.box(x, y, z, 9, .8, 1.3, DARK, a)
        for j in range(6 if m.detail else 1):
            u = (j-2.5)*1.4 if m.detail else 0
            m.box(x+u*cos(a), y+u*sin(a), z-.12, .95 if m.detail else 7, .95, .8, lit("fff4d8"), a)
        m.light(x, y, z, 7, "fff2d3", True)
    for p in (field(20, 20), field(62, 20), field(20, 62), field(58, 58)):
        m.light(*p, 7, 34, "e6e6c4")


def annexes(m):
    # Team office wing: plan and roof height are directly visible in the lidar.
    x, y, w, d = 24, -121.2, 82.8, 42.2
    m.box(x, y, 12, w, d, 22.4, STONE, top="c4c5bd", bottom=False)
    ring = rectangle(x, y, w, d)
    for i, wall in enumerate(m.walls(ring)):
        if i == 2:
            continue
        n = round(wall.length/8.3)
        step = wall.length/n
        for f, z in enumerate((21, 25.5, 30)):
            wall.panel(wall.length/2, z, wall.length-3, 2.9, PANE, .1)
            for j in range(n):
                if (j*7+f*3+i)%6 == 0:
                    wall.panel((j+.5)*step, z+.25, step*.42, 2.2, window("e7b979"), .18)
                if m.detail:
                    wall.panel((j+.5)*step, z, .55, 2.9, STONE, .24)
        wall.box(wall.length/2, 33.9, wall.length+.3, .7, 1.2, PALE, .1)
    for u, v, a, b, h in ((-27, -5, 14, 15, 2.8), (-7, -6, 13, 10, 3.6), (12, -4, 12, 17, 3), (29, -7, 9, 11, 2.4)):
        m.box(x+u, y+v, 34.4, a, b, h, "d2d5d2")
        if m.detail:
            for k in (-1, 1):
                m.column(x+u+k*a*.22, y+v, 34.4+h, 1.7, .35, "646e70", 10)
    # Entry canopies. Their outlines are estimated and carry no lettering.
    def canopy(cx, cy, z, w, d, a, ground, posts):
        m.box(cx, cy, z, w, d, 1.1, STEEL, a, top="c9ccc8")
        for u, v in posts:
            px, py = cx+u*cos(a)-v*sin(a), cy+u*sin(a)+v*cos(a)
            m.box(px, py, ground, 2.4, 2.4, z-ground, BRICK, a)
            m.box(px, py, ground, 2.9, 2.9, 5, STONE, a)
        if m.detail:
            for j in range(9):
                u = w*(j/8-.5)*.96
                m.box(cx+u*cos(a), cy+u*sin(a), z+1.1, .4, d+1.4, .35, "7b8485", a)
        m.light(cx, cy, z-1, 17, "ffc88d")
    canopy(116, -88, 30, 38, 15, radians(56), 17, [(-15, -5), (0, -5), (15, -5), (-15, 5), (15, 5)])
    canopy(-70, -113, 32, 46, 14, 0, 13, [(-20, -4), (0, -4), (20, -4)])
    canopy(25, 111, 41, 92, 10, 0, 40.9, [])
    canopy(111, 52, 30, 10, 46, radians(13), 16, [(3, -20), (3, -7), (3, 7), (3, 20)])
    flag(m, 113, 98, 14.5, 15, 1.4, False)


def build(m):
    diamond(m)
    bowl(m)
    shell(m)
    front(m, 1)
    front(m, -1)
    arcade(m)
    roof(m)
    boards(m)
    annexes(m)
