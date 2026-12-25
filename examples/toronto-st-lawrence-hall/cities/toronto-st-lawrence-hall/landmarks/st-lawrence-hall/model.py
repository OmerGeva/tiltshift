"""St. Lawrence Hall, King and Jarvis Streets, Toronto. King Street is on -Y."""
from math import cos, hypot, pi, sin, tau
from art import (ashlar, brick, circle, glass, metal, rectangle, shingle,
                 standing_seam, warm, washed)

# Survey outline. The mask alone extends .65 m past the pediment overhang, since
# the live map draws this same portico a little farther north.
T_PLAN = [(-21.67, -10.81), (-6.85, -10.81), (-6.85, -13), (6.85, -13), (6.85, -10.81),
          (21.67, -10.81), (21.67, 12.5), (6.35, 12.5), (6.35, 20.5), (-6.35, 20.5),
          (-6.35, 12.5), (-21.67, 12.5)]
GROUND = [(-22.7, -11.9), (-7.3, -11.9), (-7.3, -13.35), (7.3, -13.35), (7.3, -11.9),
          (22.7, -11.9), (22.7, 13.5), (7.3, 13.5), (7.3, 21), (-7.3, 21), (-7.3, 13.5), (-22.7, 13.5)]

PLACE = dict(name="St. Lawrence Hall", at=[-79.3721826, 43.65018005], angle=196.58,
             group="attraction", view=[0, -1, 15.5, 18.9, 57, 203], detail=70,
             replace=[T_PLAN], lot=dict(ground=GROUND, surface="plaza"))

STONE = ashlar("cdb995")
TRIM = "dccba9"
SHADE = "a8946f"
CAPITAL = "8f7d60"
YELLOW_BRICK = brick("a98f68")
GLASS = glass("46545c")
SASH = "e4ddcd"
NAVY = metal("27354f")
IRON = metal("2d3032")
SLATE = shingle("6f777b")
SLATE_LIGHT = shingle("7f868a")
LEAD = metal("9a9d9b")
GRAVEL = "a89c8b"
COPPER = standing_seam("7fae9c")
COPPER_DARK = metal("638f80")
PALE = washed("cdbfa9")
DORMER = washed("b9ad98")
DIAL = washed("f6efdc")
CORNICE = 14.0       # wing cornice
EAVE = 18.2          # pavilion eave
FLOORS = ((5.65, 2.5), (9.2, 2.25))


def occupied(face, floor, bay):
    return (face*7+floor*5+bay*11+floor*bay*3) % 13 < 3


def up(m, a, b, c, d, tint):
    """A roof plane wound to face the sky on either side of the axis."""
    area = sum(p[0]*q[1]-p[1]*q[0] for p, q in ((a, b), (b, c), (c, d), (d, a)))
    m.quad(*((a, b, c, d) if area > 0 else (d, c, b, a)), tint)


def sash(m, w, s, z, wide, h, on, hood=False, out=0):
    """Sliding sash in a stone surround. The same rooms light up at every scale."""
    if m.detail:
        w.panel(s, z-.14, wide+.42, h+.36, TRIM, out+.05)
        w.box(s, z-.3, wide+.6, .3, .17, TRIM, out+.1)
        if hood:
            w.box(s, z+h+.38, wide+.8, .42, .2, TRIM, out+.16)
    w.panel(s, z, wide, h, warm("b39a70") if on else GLASS, out+.09)
    if m.detail:
        w.panel(s, z+h/2-.04, wide, .08, SASH, out+.12)
        for u in (-wide/6, wide/6):
            w.panel(s+u, z, .035, h, SASH, out+.115)


def pilaster(m, w, s, wide, z=4.95, depth=.24):
    w.box(s, z, wide, depth*2, 12.2-z, TRIM, top=False)
    m.prism(rectangle(*w.xy(s), wide+.04, depth*2+.06, w.angle), 11.42, 12.2, CAPITAL, cap=False,
            roof=rectangle(*w.xy(s), wide+.34, depth*2+.34, w.angle))
    if m.detail:
        w.box(s, z, wide+.18, depth*2+.18, .32, TRIM)


def shopfront(m, w, side):
    """Six tall lights between carved piers, below a blank fascia."""
    w.panel(w.length/2, .12, w.length-.6, 3.62, IRON, .03)
    for i in range(6):
        s = 1.1+(w.length-2.2)*(i+.5)/6
        w.panel(s, .55, 1.95, 3.05, warm("ad9875") if (i+side) % 4 == 0 else GLASS, .08)
        if m.detail:
            w.panel(s, 2.9, 1.95, .07, SASH, .11)
            w.panel(s, .55, .06, 3.05, SASH, .11)
            w.panel(s, .14, 1.95, .38, NAVY, .08)
    w.box(w.length/2, 3.74, w.length, .34, .62, NAVY, .05)
    for s, wide in ((.5, 1.0), (w.length/2, .5), (w.length-.5, 1.0)):
        w.box(s, 0, wide, .62, 3.74, STONE, top=False)
        if m.detail:
            w.box(s, 3.0, wide+.16, .8, .72, CAPITAL)
            for k in range(4):
                w.panel(s, .7+k*.56, wide, .07, SHADE, .325)


def railing(m, w, a, b, out):
    if not m.detail:
        return
    for z in (4.98, 5.72):
        m.wire(w.pt(a, z, out), w.pt(b, z, out), .035, IRON)
    n = max(2, round((b-a)/.42))
    for i in range(n+1):
        s = a+(b-a)*i/n
        m.wire(w.pt(s, 4.95, out), w.pt(s, 5.72, out), .022, IRON)


def modillions(m, w, a, b, z, out):
    if m.detail:
        n = round((b-a)/.92)
        for i in range(n):
            w.box(a+(b-a)*(i+.5)/n, z-.26, .28, .5, .26, TRIM, out, top=False)


def main_block(m):
    faces = m.walls(rectangle(0, .845, 43.34, 23.31))
    front, west, rear, east = faces
    front.panel(front.length/2, 0, front.length, 13.4, STONE, 0)
    for w in (west, rear, east):
        w.panel(w.length/2, 0, w.length, 13.4, YELLOW_BRICK, 0)
    # The entablature and string course wrap all four sides.
    m.box(0, .845, 4.36, 43.9, 23.87, .52, TRIM)
    m.box(0, .845, 12.2, 43.6, 23.57, 1.15, STONE, top=False)
    m.box(0, .845, 13.35, 44.5, 24.47, CORNICE-13.35, TRIM, top=LEAD)
    if m.detail:
        m.box(0, .845, 12.52, 43.72, 23.69, .1, SHADE)

    for side, start in ((0, 0), (1, front.length-15.32)):
        w = m.wall(front.xy(start), front.xy(start+15.32))
        shopfront(m, w, side)
        for k in range(7):
            if k == (6 if side == 0 else 0):
                continue
            outer = k == (0 if side == 0 else 6)
            pilaster(m, w, .55 if outer and side == 0 else 14.77 if outer else k*2.553,
                     1.05 if outer else .62)
        for i in range(6):
            for f, (z, h) in enumerate(FLOORS):
                sash(m, w, (i+.5)*2.553+(.12 if side == 0 and i == 0 else -.12 if side and i == 5 else 0),
                     z, 1.08, h, occupied(side, f, i), f == 0)
        modillions(m, w, 0, 15.32, 13.35, .32)
        railing(m, w, .1, 15.2, .46)

    for j, w in ((2, west), (3, east)):
        for i in range(7):
            s = 1.95+(w.length-3.9)*i/6
            for f, (z, h) in enumerate(FLOORS):
                sash(m, w, s, z, 1.12, h, occupied(j, f, i), f == 0)
            corner = i == (6 if j == 3 else 0)
            sash(m, w, s, .72, 1.95 if corner else 1.25, 2.9, corner or (i*5+j) % 7 == 1)
        for s in (.42, w.length-.42):
            pilaster(m, w, s, .84, 0, .16)
        door = w.length-7.8 if j == 3 else 7.8
        for u in (-1.15, 1.15):
            w.box(door+u, 0, .42, .5, 4.3, TRIM)
        modillions(m, w, 0, w.length, 13.35, .32)
        corner = (w.length-3.3, w.length+.4) if j == 3 else (-.4, 3.3)
        railing(m, w, *corner, .46)

    for side, start in ((4, 0), (5, rear.length-15.32)):
        w = m.wall(rear.xy(start), rear.xy(start+15.32))
        for i in range(5):
            for f, (z, h) in enumerate(((1.2, 2.3),)+FLOORS):
                sash(m, w, 15.32*(i+.5)/5, z, 1.1, h, occupied(side, f, i))
        modillions(m, w, 0, 15.32, 13.35, .32)


def dormer(m, w, s):
    """Round-headed dormer. The drum runs back into the slate."""
    r, spring = .62, 15.02
    n = 8 if m.detail else 4
    arc = [(r*cos(pi*i/n), spring+r*sin(pi*i/n)) for i in range(n+1)]
    outline = [(r, 14.02)]+arc+[(-r, 14.02)]
    front, back = .02, -1.75
    hub = w.pt(s, spring, front)
    pts = [w.pt(s+u, z, front) for u, z in outline]
    for a, b in zip(pts, pts[1:]+pts[:1]):
        m.tri(hub, a, b, DORMER)
    for (u, z), (v, y) in zip(outline, outline[1:]):
        m.quad(w.pt(s+u, z, front), w.pt(s+u, z, back), w.pt(s+v, y, back), w.pt(s+v, y, front), DORMER)
    w.arch(s, 14.3, .78, 1.1, GLASS, front+.05, 8 if m.detail else 4)
    if m.detail:
        w.panel(s, 14.3, .05, 1.08, SASH, front+.09)
        w.panel(s, 14.92, .78, .05, SASH, front+.09)
        w.box(s, spring+r-.05, .2, .3, .36, CAPITAL, front-.1)


def finial(m, x, y, z, h=1.45):
    m.box(x, y, z, .62, .62, h*.34, TRIM)
    m.column(x, y, z+h*.34, .27, h*.66, CAPITAL, 6 if m.detail else 4, .07)


def wing_roofs(m):
    outer = [(6.35, -10.32), (21.18, -10.32), (21.18, 12.0), (6.35, 12.0)]
    knee = [(6.35, -9.35), (20.21, -9.35), (20.21, 11.03), (6.35, 11.03)]
    well = [(6.35, -3.8), (14.09, -3.8), (14.09, 5.51), (6.35, 5.51)]
    for sign in (1, -1):
        def at(p, z):
            return (sign*p[0], p[1], z)
        for i in range(3):
            up(m, at(outer[i], CORNICE), at(outer[i+1], CORNICE), at(knee[i+1], 16.1), at(knee[i], 16.1), SLATE)
            up(m, at(knee[i], 16.1), at(knee[i+1], 16.1), at(well[i+1], 17.9), at(well[i], 17.9), SLATE_LIGHT)
            # Sunken plant deck. These sides look inward.
            a, b = at(well[i], 0), at(well[i+1], 0)
            if sign < 0:
                a, b = b, a
            m.wall(b[:2], a[:2]).panel(hypot(b[0]-a[0], b[1]-a[1])/2, 16.8,
                                       hypot(b[0]-a[0], b[1]-a[1]), 1.1, LEAD, 0)
        up(m, *[at(p, 16.8) for p in well], GRAVEL)
        m.box(sign*9.2, .5, 16.8, 1.7, 2.7, 1.05, metal("b9bcb9"), bottom=False)
        m.box(sign*11.8, 2.8, 16.8, 1.2, 1.5, .8, LEAD, bottom=False)
        for y in (-3.8, 5.51):
            n = 10 if m.detail else 6
            m.column(sign*14.09, y, 17.5, .52, 1.3, "e2dfd6", n, cap=False)
            m.lathe(sign*14.09, y, [(.68, 18.8), (.5, 19.2), (.08, 19.55)], "d3d4cf", n)
        if m.detail:
            for i in (1, 2):
                m.beam(at(knee[i], 16.12), at(well[i], 17.92), .07, LEAD, 4)
            m.beam(at(knee[1], 16.12), at(knee[2], 16.12), .07, LEAD, 4)
            for i in (0, 2):
                m.beam(at(knee[i], 16.12), at(knee[i+1], 16.12), .07, LEAD, 4)
        for y in (-10.55, 12.25):
            finial(m, sign*21.4, y, CORNICE)
    front, west, rear, east = m.walls(rectangle(0, .84, 42.64, 22.6))
    for i in range(6):
        for s in ((i+.5)*2.5+.15, front.length-(i+.5)*2.5-.15):
            dormer(m, front, s)
    for w in (west, east):
        for t in (-2.9, 0, 2.9):
            dormer(m, w, w.length/2+t)
    for middle in (7.3, rear.length-7.3):
        for t in (-2.9, 0, 2.9):
            dormer(m, rear, middle+t)


def portico(m):
    y = -11.75
    front = m.wall((-6.35, y), (6.35, y))
    c = front.length/2
    m.box(0, (y-10.81)/2, 0, 12.7, .94, 4.36, STONE, top=False, bottom=False)
    m.box(0, -11.42, 4.36, 13.2, 1.36, .54, TRIM)
    for u, wide, top in ((-4.08, 2.05, 3.75), (0, 2.6, 4.02), (4.08, 2.05, 3.75)):
        front.arch(c+u, .05, wide+.5, top+.24, TRIM, .05, 14 if m.detail else 6)
        front.arch(c+u, .05, wide, top, IRON if u == 0 else GLASS, .1, 14 if m.detail else 6)
        if u == 0:
            front.panel(c, .08, 1.45, 2.55, "2f5f92", .16)
            m.light(*front.xy(c, 1), 2.6, 4.5, "ffd193")
        if m.detail:
            for v in ((-.78, .78) if u == 0 else (-.55, .55)):
                front.panel(c+u+v, .08, .1, 2.6, SASH, .19)
            front.panel(c+u, 2.63, wide, .12, SASH, .19)
            if u == 0:
                front.panel(c, .08, .04, 2.55, IRON, .19)
            front.box(c+u, top-.12, .34, .3, .6, CAPITAL, .12)
    if m.detail:
        # Banded masonry stops either side of each doorway.
        for u, wide in ((-5.86, .85), (-2.18, .9), (2.18, .9), (5.86, .85)):
            for k in range(5):
                front.panel(c+u, .5+k*.44, wide, .06, SHADE, .04)
            front.box(c+u, 2.68, wide, .24, .16, TRIM, .02)
    # Surveyed positions of the four engaged columns.
    for x in (-5.81, -2.35, 2.35, 5.81):
        m.box(x, -11.3, 4.9, 1.05, 1.0, .78, TRIM)
        n = 16 if m.detail else 8
        m.column(x, -11.18, 5.68, .39, 5.74, TRIM, n, .34, cap=False)
        m.column(x, -11.18, 11.42, .36, .78, CAPITAL, 8, .56, cap=False)
        if m.detail:
            m.lathe(x, -11.18, [(.52, 5.68), (.52, 5.82), (.4, 5.98)], SHADE, 12)
            for i in range(9):
                a = pi+pi*(i+.5)/9
                m.wire((x+.4*cos(a), -11.18+.4*sin(a), 6.05),
                       (x+.35*cos(a), -11.18+.35*sin(a), 11.4), .016, SHADE)
    rail = m.wall((-6.35, -11.62), (6.35, -11.62))
    for a, b in ((1.07, 3.47), (4.53, 8.17), (9.23, 11.63)):
        rail.box((a+b)/2, 5.5, b-a, .22, .14, TRIM)
        if m.detail:
            for i in range(round((b-a)/.34)):
                x, q = rail.xy(a+(i+.5)*.34)
                m.column(x, q, 4.9, .085, .6, TRIM, 5, cap=False)
    wall = m.wall((-6.35, -10.81), (6.35, -10.81))
    for i, u in enumerate((-4.08, 0, 4.08)):
        for f, (z, h) in enumerate(FLOORS):
            sash(m, wall, c+u, z, 1.12, h, occupied(6, f, i), f == 0)
        if u == 0:
            for v in (-1.1, 1.1):
                wall.panel(c+v, 5.65, .46, 2.5, GLASS, .09)
    # Blank frieze, without the lettering.
    m.box(0, -11.3, 12.2, 12.7, 1.02, 1.12, STONE, top=False)
    m.box(0, -11.35, 13.32, 13.7, 1.9, .71, TRIM, top=LEAD)
    modillions(m, front, 0, 12.7, 13.32, .24)
    # Pediment, with an empty tympanum.
    base, peak = 14.03, 16.75
    m.tri((-5.9, -11.7, base), (5.9, -11.7, base), (0, -11.7, peak-.3), STONE)
    for sign in (-1, 1):
        a, b = (sign*6.85, base), (0, peak)
        def face(p, y, dz=0):
            return (p[0], y, p[1]+dz)
        q = [face(a, -12.3), face(b, -12.3), face(b, -12.3, .42), face(a, -12.3, .12)]
        m.quad(*(q if sign < 0 else q[::-1]), TRIM)
        up(m, face(a, -12.3, .12), face(b, -12.3, .42), face(b, -9.85, .42), face(a, -9.85, .12), LEAD)
        # Soffit of the raking cornice.
        q = [face(a, -12.3), face(a, -11.7), face(b, -11.7), face(b, -12.3)]
        m.quad(*(q if sign < 0 else q[::-1]), SHADE)
        if m.detail:
            for i in range(8):
                t = (i+.7)/8.6
                m.box(sign*6.6*(1-t), -11.98, base+(peak-base)*t-.24, .22, .5, .26, TRIM, top=False)


def pavilion(m):
    y0, y1 = -9.9, 20.5
    deep, mid = y1-y0, (y0+y1)/2
    body = m.walls(rectangle(0, mid, 12.7, deep))
    for i, w in enumerate(body):
        w.panel(w.length/2, CORNICE, w.length, EAVE-.45-CORNICE, STONE if i == 0 else YELLOW_BRICK, 0)
    rear = m.walls(rectangle(0, 16.5, 12.7, 8))
    for i in (1, 2, 3):
        rear[i].panel(rear[i].length/2, 0, rear[i].length, CORNICE, YELLOW_BRICK, 0)
        if m.detail:
            rear[i].box(rear[i].length/2, 13.4, rear[i].length, .2, .22, TRIM)
    for i in (1, 3):
        for f, (z, h) in enumerate(FLOORS):
            sash(m, rear[i], 4, z, 1.1, h, occupied(7+i, f, 1))
    back = rear[2]
    for u in (3.0, 9.7):
        back.arch(u, 8.8, 1.5, 4, SHADE, .05, 8 if m.detail else 4)
    m.box(0, mid, EAVE-.45, 13.5, deep+.8, .45, TRIM, top=LEAD)
    front = body[0]
    for s in (2.0, 10.7):
        front.arch(s, 15.2, 1.4, 2.35, TRIM, .05, 10 if m.detail else 5)
        front.arch(s, 15.35, 1.0, 2.0, GLASS, .1, 10 if m.detail else 5)
        if m.detail:
            front.panel(s, 15.35, .06, 1.95, SASH, .13)
            front.panel(s, 16.5, 1.0, .06, SASH, .13)
            front.box(s, 17.4, .3, .3, .4, CAPITAL, .1)
    modillions(m, front, 0, 12.7, EAVE-.45, .2)
    # Attic parapet and four crowning ornaments on the King Street face.
    m.box(0, y0+.32, EAVE, 12.5, .64, 1.5, PALE)
    m.box(0, y0+.32, EAVE+1.5, 12.8, .86, .2, TRIM)
    top = m.wall((-6.25, y0), (6.25, y0))
    for s in (2.6, 6.25, 9.9):
        if m.detail:
            top.panel(s, EAVE+.38, 2.7, .72, SHADE, .03)
            for i in range(7):
                top.panel(s-1.14+i*.38, EAVE+.46, .22, .5, TRIM, .05)
    for x in (-5.9, -2.3, 2.3, 5.9):
        finial(m, x, y0+.32, EAVE+1.7, 1.6)
    m.box(0, y0+.32, EAVE+1.7, 2.1, .4, .45, TRIM)
    m.box(0, y0+.32, EAVE+2.15, .9, .36, .45, CAPITAL)
    # Slate roof, hipped behind the parapet and stopped by the rear gable.
    e, ridge, r0, r1 = 6.4, 20.35, y0+3.1, y1-.3
    f = y0+.64
    for sign in (-1, 1):
        up(m, (sign*e, f, EAVE), (sign*e, r1, EAVE), (0, r1, ridge), (0, r0, ridge), SLATE_LIGHT)
    m.tri((-e, f, EAVE), (e, f, EAVE), (0, r0, ridge), SLATE)
    if m.detail:
        m.beam((0, r0, ridge), (0, r1, ridge), .09, LEAD, 4)
    m.prism([(-6.5, r1), (6.5, r1), (6.5, y1+.1), (-6.5, y1+.1)], EAVE, EAVE+.5, TRIM)
    for y, flip in ((r1, 0), (y1, 1)):
        tri = [(-6.35, y, EAVE+.5), (6.35, y, EAVE+.5), (0, y, ridge+.35)]
        m.tri(*(tri[::-1] if flip else tri), YELLOW_BRICK)
    for sign in (-1, 1):
        up(m, (sign*6.35, r1, EAVE+.5), (sign*6.35, y1, EAVE+.5), (0, y1, ridge+.35), (0, r1, ridge+.35), LEAD)
        m.box(sign*5.7, 19.9, EAVE, 1.0, .8, 2.3, YELLOW_BRICK, top=SHADE, bottom=False)


def cupola(m):
    near = m.detail
    octagon = circle(0, 0, 3.45, 8, pi/8)
    m.prism(octagon, 18.0, 21.6, PALE, cap=False)
    m.prism(circle(0, 0, 3.75, 8, pi/8), 21.6, 21.85, COPPER_DARK, cap=False, bottom=True)
    m.prism(circle(0, 0, 3.75, 8, pi/8), 21.85, 22.75, COPPER, roof=circle(0, 0, 3.3, 8, pi/8))
    n = 24 if near else 12
    m.column(0, 0, 22.75, 3.2, .3, PALE, n)
    m.column(0, 0, 23.05, 2.0, 4.05, PALE, n, cap=False)
    for i in range(8 if near else 4):
        a = tau*i/(8 if near else 4)
        x, y = 2.0*cos(a), 2.0*sin(a)
        w = m.wall((x+.5*sin(a), y-.5*cos(a)), (x-.5*sin(a), y+.5*cos(a)))
        w.arch(.5, 23.4, .84, 3.1, GLASS, .06, 6 if near else 4)
    # Twelve columns at the surveyed centres, 15 degrees off the axes.
    for i in range(12):
        a = tau*(i+.5)/12
        x, y = 2.85*cos(a), 2.85*sin(a)
        m.column(x, y, 23.05, .23, 4.05, PALE, 8 if near else 5, .19, cap=False)
        if near:
            m.column(x, y, 26.72, .2, .38, PALE, 8, .34, cap=False)
            m.column(x, y, 23.05, .31, .18, PALE, 8)
    m.cap(circle(0, 0, 3.15, n)[::-1], 27.1, SHADE)
    m.lathe(0, 0, [(3.15, 27.1), (3.15, 27.65), (3.5, 27.85), (3.5, 28.12), (3.1, 28.16)], PALE, n)
    if near:
        for i in range(24):
            a = tau*(i+.5)/24
            m.box(3.3*cos(a), 3.3*sin(a), 27.6, .28, .16, .24, PALE, a, top=False)
    m.lathe(0, 0, [(3.1, 28.16), (3.05, 28.85), (2.85, 28.95)], COPPER, n)
    m.dome(0, 0, 28.95, 2.85, 2.95, COPPER, n, 6 if near else 4)
    if near:
        for i in range(12):
            a = tau*(i+.5)/12
            pts = [(2.88*cos(t)*cos(a), 2.88*cos(t)*sin(a), 28.95+2.98*sin(t)) for t in (0, .35, .7, 1.05, 1.32)]
            for p, q in zip(pts, pts[1:]):
                m.wire(p, q, .035, COPPER_DARK)
    for i in range(4):
        dial(m, tau*i/4)
    k = 12 if near else 8
    m.lathe(0, 0, [(.95, 31.7), (.95, 31.95), (.62, 32.1), (.58, 33.15), (.82, 33.3), (.78, 33.45),
                   (.45, 33.8), (.12, 34.2)], COPPER, k)
    m.beam((0, 0, 34.1), (0, 0, 37.6), .055, "e5e4dd", 5 if near else 3)
    # Plain red and white bands, both faces, without the emblem.
    for a, b, tint in ((.06, .5, "c5352e"), (.5, 1.35, "efece4"), (1.35, 1.8, "c5352e")):
        q = [(a, -.12*a, 36.55), (b, -.12*b, 36.55), (b, -.12*b, 37.45), (a, -.12*a, 37.45)]
        m.quad(*q, tint)
        m.quad(*q[::-1], tint)
    for i in range(4):
        a = tau*(i+.5)/4
        m.light(4.2*cos(a), 4.2*sin(a), 22.9, 6, "fff0d2")


def dial(m, a):
    w = m.wall((3.02*cos(a)+sin(a), 3.02*sin(a)-cos(a)), (3.02*cos(a)-sin(a), 3.02*sin(a)+cos(a)))
    z, r, n = 29.62, .82, 20 if m.detail else 10
    def ring(radius, out):
        return [w.pt(1+radius*cos(tau*i/n), z+radius*sin(tau*i/n), out) for i in range(n)]
    case, back, face = ring(1.02, .12), ring(1.02, -1.4), ring(r, .15)
    for i in range(n):
        j = (i+1) % n
        m.quad(case[i], back[i], back[j], case[j], COPPER)
        m.tri(w.pt(1, z, .12), case[i], case[j], COPPER_DARK)
        m.tri(w.pt(1, z, .15), face[i], face[j], DIAL)
    for t, length in ((tau*10.15/12, .42), (tau*9/60, .64)):
        m.wire(w.pt(1, z, .2), w.pt(1+length*sin(t), z+length*cos(t), .2), .035, IRON)
    if m.detail:
        for i in range(12):
            t = tau*i/12
            m.wire(w.pt(1+.6*sin(t), z+.6*cos(t), .19), w.pt(1+.74*sin(t), z+.74*cos(t), .19), .025, IRON)


def build(m):
    main_block(m)
    wing_roofs(m)
    portico(m)
    pavilion(m)
    cupola(m)
