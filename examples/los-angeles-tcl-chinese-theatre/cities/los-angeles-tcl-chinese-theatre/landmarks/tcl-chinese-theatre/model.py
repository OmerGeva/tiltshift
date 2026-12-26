"""The 1927 Chinese Theatre and its forecourt on Hollywood Boulevard."""
from math import cos, hypot, pi, radians, sin, tau
from art import (ashlar, brass, glass, metal, pavers, rectangle,
                 standing_seam, warm, washed)

# Inner face of the forecourt wall: an ellipse open to the street.
CY, RX, RY = -22.9, 20.35, 12.6
WALL = .75


def court(degrees, out=0.):
    a = radians(degrees)
    return ((RX+out)*cos(a), CY+(RY+out)*sin(a))


def sweep(start, stop, n, out=0.):
    return [court(start+(stop-start)*i/n, out) for i in range(n+1)]


PAVILION = -17.6
OUTLINE = ([(-21.3, -35.3), (-9.2, -35.3)] + sweep(243, 155.2, 9) + sweep(24.8, -63, 9) +
           [(9.2, -35.3), (21.3, -35.3), (21.3, -20), (20.6, -18), (20.6, 28), (20.8, 41.2),
            (-21.6, 41.2), (-21.6, 28), (-19.7, 28), (-19.7, -18), (-21.3, -20)])

PLACE = dict(name="TCL Chinese Theatre", at=[-118.34095281, 34.102], angle=0,
             group="attraction", view=[0, -13, 8, 19.15, 57, 24], detail=60,
             replace=[OUTLINE, [-5.7, -21.6, 5.7, -17]],
             lot=dict(ground=[-22.4, -36.3, 22.2, 42.2], surface="plaza"))

# Plain paint keeps these walls blank. The masonry finish adds windows.
STUCCO = "d9dbd1"
WASH = washed("d3d5ca")
TRIM = ashlar("a9b1a5")
RELIEF = ashlar("b4b9ab")
SHADE = ashlar("8f978d")
CONCRETE = "c9c5b8"
ROOF = "b3a899"
CURB = "c9c2b3"
GRAVEL = "a89e90"
COPPER = standing_seam("a9b182")
PATINA = metal("5f7a68")
OBELISK = washed("87926f")
GILT = metal("a08a55")
IRON = metal("2f3432")
RED = washed("d9532c")
REDBEAM = "d2522d"
PANEL = washed("dd9a55")
BRONZE = brass("9a7440")
DARK = glass("2c3436")
BLANK = metal("34383a")
STONE = washed("bdb7a0")
PAVING = pavers("b9aa97")


def slab(m, ring, z, top, wall, cap):
    """A block with a separate roof color."""
    m.prism(ring, z, top, wall, cap=cap)


def strip(m, path, z, top, tint, closed=False):
    """Vertical ribbon, visible from the right of its direction of travel."""
    pairs = list(zip(path, path[1:]))
    for a, b in pairs:
        m.quad((*a, z), (*b, z), (*b, top), (*a, top), tint)


def flat(m, left, right, z, tint):
    """Horizontal ribbon between two equal paths, left one on the left."""
    for a, b, c, d in zip(left, left[1:], right, right[1:]):
        m.quad((*c, z), (*d, z), (*b, z), (*a, z), tint)


def disc(m, x, y, z, r, tint, n):
    """A blank round plate facing the street."""
    for i in range(n):
        a, b = tau*i/n, tau*(i+1)/n
        m.tri((x, y, z), (x+r*cos(a), y, z+r*sin(a)), (x+r*cos(b), y, z+r*sin(b)), tint)
        m.quad((x+r*cos(a), y+.25, z+r*sin(a)), (x+r*cos(b), y+.25, z+r*sin(b)),
               (x+r*cos(b), y, z+r*sin(b)), (x+r*cos(a), y, z+r*sin(a)), tint)


def trident(m, x, y, z, h, tint, spread=.42):
    """Roof finial. The same three prongs serve the pagoda and the obelisks."""
    m.beam((x, y, z), (x, y, z+h), .075, tint, 4, .035)
    for s in (-1, 1):
        m.beam((x, y, z+h*.38), (x+s*spread, y, z+h*.55), .06, tint, 3)
        m.beam((x+s*spread, y, z+h*.55), (x+s*spread*1.15, y, z+h*.92), .055, tint, 3, .02)
    if m.detail:
        m.column(x, y, z+h*.2, .19, .16, tint, 6)
        m.beam((x-spread*.6, y, z+h*.7), (x+spread*.6, y, z+h*.7), .04, tint, 3)


def obelisk(m, x, y):
    base, shoulder, tip = 13.6, 19.55, 20.42
    a, b = rectangle(x, y, 1.24, 1.24), rectangle(x, y, .78, .78)
    m.prism(a, base, shoulder, OBELISK, roof=b, cap=False)
    m.prism(b, shoulder, tip, GILT, roof=rectangle(x, y, .08, .08))
    trident(m, x, y, tip-.1, 1.95, PATINA, .3)
    if m.detail:
        for z in (15.1, 16.6, 18.1):
            w = 1.27-.46*(z-base)/(shoulder-base)
            m.box(x, y, z, w, w, .06, PATINA, top=False, bottom=False)
        for dx in (-.8, .8):
            for dy in (-.8, .8):
                m.beam((x+dx, y+dy, base-.1), (x+dx*1.12, y+dy*1.12, 15.25), .2, PATINA, 4, .03)


def pylon(m, x, y, w, d):
    m.box(x, y, 0, w, d, 13.6, WASH, top=ROOF, bottom=False)
    for z, h in ((4.5, 1.1), (8.3, 1.15), (12.05, 1.3)):
        m.box(x, y, z, w+.16, d+.16, h, RELIEF, bottom=m.detail)
    if m.detail:
        m.box(x, y, 0, w+.22, d+.22, .75, SHADE)
        m.box(x, y, 13.4, w+.24, d+.24, .24, TRIM)
        for face in m.walls(rectangle(x, y, w, d)):
            for s in (.13, face.length-.13):
                face.box(s, .75, .2, .22, 12.6, TRIM, .02)
    obelisk(m, x, y)
    m.light(x, y-1.9, 1.2, 4.6, "ffe2b0")


def street_wing(m, side):
    """One corner building, with its curved court wall and street arch."""
    if side < 0:
        arc = sweep(243, 180, 10 if m.detail else 6)
        ring = [(-21.3, -35.3), (-9.2, -35.3)] + arc + [(-21.3, -22.9)]
        inner = [(-20.85, -34.85), (-10.1, -34.85)] + sweep(239, 191, 8 if m.detail else 5, .5)
    else:
        arc = sweep(0, -63, 10 if m.detail else 6)
        ring = [(21.3, -35.3), (21.3, -22.9)] + arc + [(9.2, -35.3)]
        inner = [(20.85, -34.85)] + sweep(-11, -59, 8 if m.detail else 5, .5) + [(10.1, -34.85)]
    m.prism(ring, 0, 13.4, STUCCO, cap=False)
    # Roof sits behind a parapet. The return faces keep the lip solid.
    m.cap(ring, 13.4, CURB, holes=[inner[::-1]])
    m.cap(inner, 12.8, ROOF)
    m.sides(inner[::-1], 12.8, inner[::-1], 13.4, CURB)

    front = m.wall((side*15.4-4.1, -35.3), (side*15.4+4.1, -35.3))
    c = front.length/2
    front.arch(c, 0, 4.7, 5.35, RELIEF, .1, 12 if m.detail else 6)
    front.arch(c, 0, 3.1, 4.25, DARK, .18, 10 if m.detail else 6)
    # Plain framed panels take the place of the posters and screens.
    front.box(c, 6.45, 5.3, .34, 2.75, IRON, .17)
    front.panel(c, 6.62, 4.98, 2.4, metal("8f9692"), .37)
    front.panel(c, 9.75, 1.5, 2.35, DARK, .06)
    a = front.xy(c, .55)
    m.prism(rectangle(*a, 2.0, 1.1), 12.05, 13.0, PATINA, roof=rectangle(*front.xy(c, .1), .3, .15))
    if m.detail:
        front.box(c, 9.45, 1.9, .5, .3, TRIM, .2)
        for u in (-.92, .92):
            front.box(c+u, 9.75, .24, .36, 2.3, TRIM, .12)
        for i in range(9):
            t = pi*(i+.5)/9
            front.box(c+1.96*cos(t), 2.95+1.96*sin(t)-.12, .3, .26, .3, TRIM, .16)
        for u in (-1, 0, 1):
            front.panel(c+u, .1, .06, 3.35, BRONZE, .24)
        front.panel(c, 2.35, 3.0, .09, BRONZE, .24)
        front.panel(c, 4.05-.75, .9, .5, warm("d8a45e"), .22)
        for u in (-3.35, 3.35):
            front.box(c+u, .9, 1.05, .2, 2.0, IRON, .1)
            front.panel(c+u, 1.02, .84, 1.76, warm("a8a28c") if u*side < 0 else DARK, .23)
    m.light(*front.xy(c, 1.6), 1.6, 6.4, "ffd49a")

    # Projecting vertical signs, left blank.
    x = side*20.55
    m.box(x, -36.45, 4.8, .55, 1.25, 8.6, GILT)
    for s in (-1, 1):
        w = m.wall((x+s*.28, -36.45-s*.5), (x+s*.28, -36.45+s*.5))
        w.panel(w.length/2, 5.15, .92, 7.9, BLANK, .02)
    m.prism(rectangle(x, -36.45, .75, 1.45), 13.4, 14.0, GILT, roof=rectangle(x, -36.45, .3, .5))
    m.beam((x, -36.45, 13.9), (x, -36.45, 15.1), .1, GILT, 4, .02)
    if m.detail:
        m.box(x, -36.2, 4.45, .35, .8, .35, IRON)
        for z in (5.6, 12.4):
            m.beam((x, -35.2, z), (x, -36.0, z), .09, IRON, 4)

    # Low shopfronts at the foot of the curved wall.
    start, stop = (234, 200) if side < 0 else (-20, -54)
    n = 5 if m.detail else 3
    back, face = sweep(start, stop, n), sweep(start, stop, n, -1.55)
    strip(m, face, 0, 2.95, TRIM)
    flat(m, back, face, 3.2, PATINA)
    lip = sweep(start, stop, n, -1.8)
    strip(m, lip, 2.9, 3.2, PATINA)
    flat(m, face, lip, 3.2, PATINA)
    for i, j in ((0, 0), (n, n)):
        a, b = back[i], face[j]
        path = [a, b] if i == 0 else [b, a]
        strip(m, path, 0, 3.2, TRIM)
    if m.detail:
        for i, (a, b) in enumerate(zip(face, face[1:])):
            w = m.wall(a, b)
            w.panel(w.length/2, .45, w.length*.72, 2.15, warm("c79a5d") if i in (1, 3) else DARK, .04)


def curved_wall(m):
    n = 20 if m.detail else 12
    face, back = sweep(180, 0, n), sweep(180, 0, n, WALL)
    strip(m, face, 0, 13.4, STUCCO)
    strip(m, back[::-1], 8.5, 13.4, STUCCO)
    flat(m, back, face, 13.4, CURB)
    for k in (180, 0):
        a, b = court(k), court(k, WALL)
        strip(m, [b, a] if k == 180 else [a, b], 0, 13.4, STUCCO)
    course = sweep(180, 0, n, -.07)
    if m.detail:
        for z, h in ((7.75, .75), (12.85, .5)):
            strip(m, course, z, z+h, TRIM)
            flat(m, face, course, z+h, TRIM)
    for k in (195, 165, 15, -15):
        x, y = court(k, -.05)
        a = radians(k)
        m.box(x, y, 0, .55, 1.0, 13.45, TRIM, a, bottom=False)
        # Copper lantern on each wall pier.
        x, y = court(k, .3)
        m.box(x, y, 13.4, .75, .85, 1.55, PATINA, a, bottom=False)
        m.prism(rectangle(x, y, .75, .85, a), 14.95, 15.8, PATINA, roof=rectangle(x, y, .1, .12, a))
        if m.detail:
            for s in (-.58, .58):
                u, v = x-s*sin(a), y+s*cos(a)
                m.box(u, v, 13.4, .3, .22, 1.15, PATINA, a)
    if m.detail:
        # Simple iron brackets, without the figures or emblems.
        for k in (180, 0, 148, 32):
            x, y = court(k, -.2)
            c, s = cos(radians(k)), sin(radians(k))
            m.box(x, y, 8.8, .4, 1.5, .55, SHADE, radians(k))
            for u in (-.9, -.45, 0, .45, .9):
                p = (x-u*s*.45, y+u*c*.45, 9.3)
                m.beam(p, (x-u*s, y+u*c, 11.9-abs(u)*1.1), .09, IRON, 3, .02)


def auditorium(m):
    """Shallow gable, stepping up over the seats, as measured from the air."""
    west, east = -19.65, 19.45
    for x, face in ((west, -1), (east, 1)):
        path = [(x, 28.1), (x, -19.0)] if face < 0 else [(x, -19.0), (x, 28.1)]
        strip(m, path, 0, 12.1, CONCRETE)
        if m.detail:
            wall = m.wall(*path)
            for i in range(9):
                wall.box(3.2+i*5.05, 0, .75, .35, 11.7, STUCCO, .12)
            wall.panel(wall.length/2, 11.55, wall.length, .5, TRIM, .06)

    def z(x, eave, ridge):
        side = west if x < 0 else east
        return ridge+(eave-ridge)*x/side

    xs = [west, -16.5, -12.6, -8, 0, 8, 12.6, 16.5, east]
    def edge(x):
        return CY+(RY+WALL-.1)*(1-min(1, (x/(RX+WALL-.1))**2))**.5
    for a, b in zip(xs, xs[1:]):
        m.quad((a, edge(a), z(a, 11.5, 12.7)), (b, edge(b), z(b, 11.5, 12.7)),
               (b, -3, z(b, 11.5, 12.7)), (a, -3, z(a, 11.5, 12.7)), ROOF)
    for y0, y1, a, b in ((-3, 2.6, (11.5, 12.7), (12.3, 15.95)), (2.6, 28.1, (12.3, 15.95), (12.3, 16.05))):
        for u, v in ((west, 0), (0, east)):
            m.quad((u, y0, z(u, *a)), (v, y0, z(v, *a)), (v, y1, z(v, *b)), (u, y1, z(u, *b)), ROOF)

    # Roof plant over the lobby and the braces ahead of the stage.
    m.box(2.6, -6, 12.2, 5.1, 2.5, 2.2, metal("b8b7b0"), bottom=False)
    m.box(-2.4, -6.7, 12.3, 2.1, 1.7, 1.2, metal("a9aaa5"), bottom=False)
    if m.detail:
        for x in (1.3, 3.9):
            m.column(x, -6, 14.4, .75, .22, IRON, 12)
        m.box(-.5, -6.7, 12.6, 1.8, .7, .6, metal("c6c7c2"))
        m.box(9.3, 1.1, 14.2, 1.2, 1.2, .5, metal("ddddd6"))
        for y0, y1 in ((20.6, 22.9), (18.0, 20.3)):
            n = 14
            pts = [(-14.5+i*24/n, y0 if i % 2 else y1) for i in range(n+1)]
            pts = [(x, y, z(x, 12.3, 16.05)+.22) for x, y in pts]
            for p, q in zip(pts, pts[1:]):
                m.beam(p, q, .13, "e4e1d6", 4)

    slab(m, rectangle(-2.65, 25.7, 25.3, 4.8), 11.9, 17.0, CONCRETE, GRAVEL)
    slab(m, rectangle(15.1, 26.25, 10.2, 3.7), 11.9, 17.7, CONCRETE, GRAVEL)
    slab(m, rectangle(17.35, 21.7, 5.8, 5.4), 0, 14.1, CONCRETE, GRAVEL)


def stage(m):
    ring = rectangle(-3.15, 34.65, 36.9, 13.1)
    m.prism(ring, 0, 21.75, CONCRETE, cap=False)
    inner = rectangle(-3.15, 34.65, 36.2, 12.4)
    m.cap(ring, 21.75, CURB, holes=[inner[::-1]])
    m.sides(inner[::-1], 21.4, inner[::-1], 21.75, CURB)
    m.cap(inner, 21.4, ROOF)
    for x in (-15.35, -5.85, 2.15, 10.65):
        for y in (31.2, 37.7):
            m.box(x, y, 21.4, 1.35, 1.2, 3.35, metal("b99b78"), top=metal("8d8c86"), bottom=False)
            if m.detail:
                m.box(x, y, 24.72, 1.6, 1.45, .12, metal("97968f"))
    slab(m, rectangle(18.05, 34.65, 5.5, 13.1), 0, 11.7, CONCRETE, GRAVEL)
    slab(m, rectangle(18.05, 29.9, 5.5, 3.4), 11.7, 16.1, CONCRETE, GRAVEL)
    slab(m, rectangle(18.05, 37.7, 5.5, 1.9), 11.7, 15.8, CONCRETE, GRAVEL)
    if m.detail:
        for face in m.walls(ring):
            n = round(face.length/6)
            for i in range(n+1):
                face.box(.4+(face.length-.8)*i/n, 0, .8, .3, 21.3, STUCCO, .08)
            face.panel(face.length/2, 20.95, face.length, .4, TRIM, .27)
        rear = m.wall((15.3, 41.2), (-21.6, 41.2))
        rear.panel(30, .1, 3.4, 4.2, DARK, .3)


def pavilion(m):
    """The lower front, with its square lattice windows and red beams."""
    for side in (-1, 1):
        if side < 0:
            ring = [(-13.3, PAVILION), (-5.05, PAVILION), (-5.05, -10.75)] + sweep(105, 130.8, 3)
        else:
            ring = [(5.05, PAVILION), (13.3, PAVILION)] + sweep(49.2, 75, 3) + [(5.05, -10.75)]
        m.prism(ring, 0, 9.0, WASH, cap=ROOF)
        front = m.wall((-13.3, PAVILION), (-5.05, PAVILION)) if side < 0 else m.wall((5.05, PAVILION), (13.3, PAVILION))
        def at(x):
            return x+13.3 if side < 0 else x-5.05
        s = at(side*7.75)
        front.box(s, 3.85, 2.5, .2, 3.25, SHADE, .06)
        lit = {(0, 1), (2, 1), (1, 2), (0, 3)} if side < 0 else {(1, 0), (2, 2), (0, 2), (1, 3)}
        for i in range(3):
            for j in range(4):
                front.panel(s+(i-1)*.72, 4.07+j*.75, .47, .52,
                            warm("d6a866") if (i, j) in lit else DARK, .19)
        front.box(at(side*8.7), 0, 2.15, .16, 2.15, TRIM, .02)
        if m.detail:
            front.panel(at(side*8.7), .05, .05, 2.0, IRON, .13)
            front.box(at(side*8.7), 2.15, 3.3, .14, .85, STUCCO, .03)
            for u in (6.1, 7.6, 9.1, 11.7):
                front.panel(at(side*u), 7.65, .12, .5, IRON, .04)
            front.box(at(side*10.5), 0, .12, .12, 7.4, TRIM, .02)
            front.box(at(side*9), 7.35, 7.9, .1, .1, TRIM, .02)
            front.box(at(side*8), 0, 6.1, .5, .4, TRIM, .1)
        # Beams lift and sweep forward toward each tip.
        n = 8 if m.detail else 4
        for layer, (z0, reach, drop) in enumerate(((8.95, 15.4, .62), (8.35, 14.6, .55))):
            pts = []
            for i in range(n+1):
                t = i/n
                pts.append((side*(5.0+(reach-5)*t), PAVILION-.32+layer*.12-.9*t**3, z0+1.05*t*t))
            for i, (p, q) in enumerate(zip(pts, pts[1:])):
                tint = PATINA if i >= n*.78 else REDBEAM
                h = drop*(1-.35*(i/n)**2)
                if side < 0:
                    p, q = q, p
                (a, b, c), (d, e, f) = p, q
                m.quad((a, b, c-h), (d, e, f-h), (d, e, f), (a, b, c), tint)
                m.quad((a, b, c), (d, e, f), (d, PAVILION+.4, f), (a, PAVILION+.4, c), tint)
                m.quad((a, PAVILION+.4, c-h), (d, PAVILION+.4, f-h), (d, e, f-h), (a, b, c-h), tint)
                if m.detail:
                    m.quad((d, PAVILION+.4, f-h), (a, PAVILION+.4, c-h), (a, PAVILION+.4, c), (d, PAVILION+.4, f), tint)
        m.light(side*8.4, PAVILION-1.2, 3.2, 6.2, "ffe7bd")
    # The middle of the roof is higher behind the pagoda.
    slab(m, [(5.05, -15), (5.05, -10.72), (0, -10.3), (-5.05, -10.72), (-5.05, -15)], 9, 10.95, STUCCO, ROOF)
    east = [(13.3, PAVILION), (17.6, PAVILION), (17.6, -16.45)] + sweep(30.5, 49.2, 3)
    m.prism(east, 0, 7.1, STUCCO, cap=ROOF)
    west = [(-17.0, -16.0), (-13.3, -16.0)] + sweep(130.8, 146.5, 3)
    m.prism(west, 0, 4.6, TRIM, cap=ROOF)
    if m.detail:
        w = m.wall((13.3, PAVILION), (17.6, PAVILION))
        w.panel(2.15, .1, 2.7, 2.6, DARK, .05)
        w.box(2.15, 2.85, 3.7, 1.0, .22, PATINA, .5)


CX, YM = 4.35, -18.1


def capital(m, x, y, rear):
    """Mask bracket, three painted tiers and an outward horn at each corner."""
    sx, sy = (1 if x > 0 else -1), (1 if y > YM else -1)
    if not rear:
        m.column(x, y, 0, .83, 9.7, RED, 8, cap=False, phase=pi/8)
        m.column(x, y, 0, .95, .35, SHADE, 8, phase=pi/8)
        m.column(x, y, 6.75, .9, 2.75, IRON, 8, 1.22, phase=pi/8)
        m.column(x, y, 6.0, .3, .75, IRON, 6, .9, cap=False)
        if m.detail:
            for i in range(8):
                a = tau*i/8
                u, v = x+1.02*cos(a), y+1.02*sin(a)
                m.beam((u, v, 8.0), (x+1.62*cos(a), y+1.62*sin(a), 10.0), .13, IRON, 3, .02)
                m.beam((u, v, 7.3), (x+1.02*cos(a), y+1.02*sin(a), 5.6), .1, IRON, 3, .02)
            for i in range(4):
                a = tau*i/4
                # Gilt brow and jaw lines suggest the iron masks.
                p = [(x+1.15*cos(a+d), y+1.15*sin(a+d), z) for d, z in ((-.5, 9.0), (0, 8.5), (.5, 9.0))]
                m.rail(p, .07, GILT, 3)
                p = [(x+1.03*cos(a+d), y+1.03*sin(a+d), z) for d, z in ((-.42, 7.7), (0, 7.1), (.42, 7.7))]
                m.rail(p, .07, GILT, 3)
    for z, h, w0, w1 in ((9.45, 1.2, 1.75, 1.98), (10.75, 1.15, 1.92, 2.18), (12.0, 1.3, 2.12, 2.45)):
        if rear and z < 10.5:
            continue
        lo, hi = rectangle(x, y, w0, w0), rectangle(x, y, w1, w1)
        m.prism(lo, z, z+h, WASH, roof=hi, cap=TRIM, bottom=True)
        for (a, b), (c, d) in zip(zip(lo, lo[1:]+lo[:1]), zip(hi, hi[1:]+hi[:1])):
            # One plain inset panel per tier, clear of the edge.
            def p(u, t):
                q0 = [a[k]+(b[k]-a[k])*u for k in (0, 1)]
                q1 = [c[k]+(d[k]-c[k])*u for k in (0, 1)]
                q = [q0[k]+(q1[k]-q0[k])*t for k in (0, 1)]
                r = hypot(q[0]-x, q[1]-y)
                return (x+(q[0]-x)*(1+.05/r), y+(q[1]-y)*(1+.05/r), z+h*t)
            m.quad(p(.1, .14), p(.9, .14), p(.9, .82), p(.1, .82), PANEL)
    m.box(x, y, 13.3, 2.5, 2.5, .62, IRON)
    base = rectangle(x, y, 2.05, 2.05)
    top = rectangle(x+sx*.95, y+sy*.75, 1.35, 1.35)
    m.prism(base, 13.92, 16.35, WASH, roof=top, cap=IRON)
    blades = ((0, 0, 1.), (-.4, .35, .9), (.35, -.4, .9), (-.62, .0, .78), (0, -.62, .78))
    for u, v, k in blades if m.detail else blades[:3]:
        a = (x+sx*(.85+u), y+sy*(.65+v), 15.7)
        b = (x+sx*(.95+1.05*k+u*.9), y+sy*(.75+.85*k+v*.9), 15.7+1.75*k)
        c = (x+sx*(1.0+1.8*k+u*.8), y+sy*(.8+1.5*k+v*.8), 15.7+3.15*k)
        m.beam(a, b, .29, IRON, 4, .21)
        m.beam(b, c, .21, IRON, 4, .04)
    p = (x+sx*2.55, y+sy*2.1, 18.3)
    q = (x+sx*3.1, y+sy*2.45, 19.6)
    m.beam(p, q, .07, IRON, 3, .05)
    m.beam(q, (x+sx*3.35, y+sy*2.55, 20.8), .05, IRON, 3, .02)


def pagoda_roof(m):
    n = 8 if m.detail else 5
    levels = [(5.0, 3.42, 14.45, 1.65), (4.55, 2.62, 15.55, 1.05), (4.2, 2.1, 16.65, .55),
              (3.88, 1.68, 18.15, .28), (3.55, 1.3, 19.8, .12), (3.25, .98, 21.45, 0),
              (2.98, .7, 23.0, 0), (2.7, .46, 24.3, 0), (2.5, .28, 25.2, 0)]

    def ring(hw, hd, z, lift, grow=0.):
        hw, hd = hw+grow, hd+grow
        out = []
        for ax, ay, bx, by in ((-hw, -hd, hw, -hd), (hw, -hd, hw, hd), (hw, hd, -hw, hd), (-hw, hd, -hw, -hd)):
            for i in range(n):
                t = 2*i/n-1
                out.append((ax+(bx-ax)*i/n, YM+ay+(by-ay)*i/n, z+lift*t*t))
        return out

    def skin(lo, hi, tint):
        for a, b, c, d in zip(lo, lo[1:]+lo[:1], hi, hi[1:]+hi[:1]):
            m.quad(a, b, d, c, tint)

    for lo, hi in zip(levels, levels[1:]):
        if m.detail:
            # A small lip at every course throws the scalloped shadow line.
            edge = [(x, y, z-(.13 if i % 2 else .02)) for i, (x, y, z) in enumerate(ring(*lo, .11))]
            skin(edge, ring(*hi), COPPER)
            skin(ring(*lo), edge, IRON)
        else:
            skin(ring(*lo), ring(*hi), COPPER)
    # Curved fascia between the corner horns, straight along its lower edge.
    hw, hd, z, lift = levels[0]
    eave = ring(hw-.12, hd-.12, z-.05, lift)
    foot = [(x, y, 13.05) for x, y, _ in eave]
    skin(foot, eave, WASH)
    trim = ring(hw+.06, hd+.06, z-.05, lift)
    under = [(x, y, v-.3) for x, y, v in trim]
    skin(under, trim, IRON)
    m.quad((-4.9, YM-3.3, 13.05), (-4.9, YM+3.3, 13.05), (4.9, YM+3.3, 13.05), (4.9, YM-3.3, 13.05), SHADE)
    # Ridge crest and its paired finials.
    m.box(0, YM, 25.1, 4.7, .5, .55, IRON)
    for a, b in ((-2.3, -.9), (-.9, .9), (.9, 2.3)):
        mid = (a+b)/2
        top = 26.0 if mid == 0 else 25.85
        for flip in (1, -1):
            p, q = ((a, b) if flip > 0 else (b, a))
            y = YM-.2*flip
            m.tri((p, y, 25.6), (q, y, 25.6), (mid, y, top), IRON)
    for x in (-2.35, 2.35):
        m.box(x, YM, 24.2, .42, .7, 1.95, PATINA)
        trident(m, x, YM, 26.1, 1.8, PATINA, .38)
    if m.detail:
        for side in (-1, 1):
            for hw, hd, z, lift in levels[2:6]:
                x, y = side*(hw+.12), YM-hd-.1
                m.beam((x, y, z+.05), (x+side*.35, y, z+.5), .09, GILT, 3, .05)
                m.beam((x+side*.35, y, z+.5), (x+side*.12, y, z+.85), .07, GILT, 3, .02)


def pagoda(m):
    for x in (-CX, CX):
        capital(m, x, -20.85, False)
        capital(m, x, -15.35, True)
    # Deep entrance bay behind the red columns.
    back = -16.6
    m.box(0, -15.75, 0, 9.9, 1.7, 13.1, ashlar("7e8a82"), top=False, bottom=False)
    for side in (-1, 1):
        m.box(side*4.65, -18.4, 0, .5, 3.6, 13.1, WASH, top=False, bottom=False)
        if m.detail:
            for i in range(3):
                m.column(side*(4.05-i*.42), back-.3, 3.1, .13, 6.6, BRONZE, 6, cap=False)
                m.column(side*(4.05-i*.42), back-.3, 7.0, .155, 1.1, IRON, 6, cap=False)
        else:
            m.box(side*3.6, back-.15, 3.1, 1.0, .2, 6.6, IRON, bottom=False)
    bay = m.wall((-4.4, back), (4.4, back))
    c = bay.length/2
    # Stone relief panel. Its carving is reduced to an abstract low texture.
    bay.box(c, 3.45, 3.2, .2, 8.4, IRON, .1)
    bay.panel(c, 3.7, 2.8, 7.9, STONE, .23)
    if m.detail:
        ridge = washed("d2cbb3")
        n = 30
        path = [bay.pt(c+(.98-.3*i/n)*sin(.6+i/n*15), 4.3+5.9*i/n, .26) for i in range(n+1)]
        for i, (a, b) in enumerate(zip(path, path[1:])):
            m.beam(a, b, .05+.07*sin(pi*i/n), ridge, 4)
        for i in range(16):
            u, v = (i*.618) % 1, (i+.5)/16
            x, y, z = bay.pt(c+(u-.5)*2.3, 3.95+7.2*v, .25)
            m.ellipsoid(x, y, z, .2, .07, .15, ridge, 6, 3)
    m.box(0, -21.05, 12.55, 7.0, .4, .5, TRIM)
    disc(m, 0, -21.45, 11.75, 1.02, IRON, 20 if m.detail else 10)
    if m.detail:
        for r in (.95, .72):
            pts = [(r*cos(tau*i/20), -21.49, 11.75+r*sin(tau*i/20)) for i in range(20)]
            m.rail(pts, .035, PATINA, 3, True)
        for x in (-2.2, -.75, .75, 2.2):
            m.wire((x, -20.9, 12.6), (x, -20.9, 9.8), .03, IRON)
            m.column(x, -20.9, 9.2, .1, .65, PATINA, 5, .04)

    # A shallow bowed screen of bronze doors under a carved lintel.
    pts = [(-3.75, -17.7), (-2.25, -18.55), (-.95, -18.95), (.95, -18.95), (2.25, -18.55), (3.75, -17.7)]
    strip(m, pts, 0, 2.95, TRIM)
    m.cap(pts+[(3.75, back), (-3.75, back)], 2.95, SHADE)
    for i, (a, b) in enumerate(zip(pts, pts[1:])):
        w = m.wall(a, b)
        wide = i in (0, 2, 4)
        if wide:
            w.panel(w.length/2, .05, w.length-.35, 2.15, BRONZE, .06)
            if m.detail:
                w.panel(w.length/2, .05, .05, 2.15, IRON, .09)
                for s in (.32, .68):
                    w.panel(w.length*s, 1.05, .22, .42, warm("dca25a"), .09)
        elif m.detail:
            w.panel(w.length/2, .3, .45, 1.6, PANEL, .06)
        w.box(w.length/2, 2.35, w.length+.1, .3, .5, SHADE, .12)
        if m.detail:
            w.box(0, 0, .28, .3, 3.15, PATINA, .08)
    # Altar with its flame-shaped iron screen.
    m.column(0, -18.05, 2.95, .95, .3, IRON, 8, 1.15)
    m.column(0, -18.05, 3.25, .75, .95, PATINA, 8, .2)
    if m.detail:
        for i in range(-4, 5):
            u = i*.24
            m.beam((u*.8, -17.85, 3.9), (u*1.35, -17.8, 4.9), .05, BRONZE, 3)
            m.beam((u*1.35, -17.8, 4.9), (u*.95, -17.8, 6.7-abs(i)*.27), .05, BRONZE, 3, .02)
    m.light(0, -19.3, 6.4, 7.5, "ffd9a0")
    for side in (-1, 1):
        m.light(side*CX, -22.3, 1.0, 5.4, "ff9b63")
        # Guardian lions, reduced to a plinth and a seated silhouette.
        x, y = side*4.55, -23.1
        m.box(x, y, 0, 1.15, 1.5, .75, "d9d5c8", bottom=False)
        if m.detail:
            m.ellipsoid(x, y+.18, 1.3, .38, .52, .62, "e3dfd2", 8, 5)
            m.ellipsoid(x, y-.22, 1.98, .36, .36, .38, "e3dfd2", 8, 5)
            for s in (-.2, .2):
                m.beam((x+s, y-.45, 1.5), (x+s, y-.55, .75), .1, "e3dfd2", 5)
        else:
            m.box(x, y, .75, .65, .9, 1.45, "e3dfd2", bottom=False)
    m.box(0, -15.9, 13.0, 9.6, 2.0, 1.0, SHADE, top=False, bottom=False)


def forecourt(m):
    ring = [(-9, -35.3), (9, -35.3)] + sweep(-62, 242, 40 if m.detail else 20)
    m.cap(ring, .05, PAVING)
    if m.detail:
        # Signature slabs are plain tinted squares. None carries a name or print.
        tones = ("c9bfae", "a89a8a", "b6a08d", "9fa39a", "c2ad97")
        for i in range(-7, 8):
            for j in range(9):
                x, y = i*1.75, -34.2+j*1.45
                if (x/(RX-2.6))**2+((y-CY)/(RY-.4))**2 > 1 or (i*7+j*5) % 4 == 0 or (abs(x) < 6 and y > -24.5):
                    continue
                m.quad((x-.72, y-.56, .08), (x+.72, y-.56, .08), (x+.72, y+.56, .08), (x-.72, y+.56, .08),
                       tones[(i*3+j*2) % 5])
        for side in (-1, 1):
            m.column(side*6.0, -18.6, .05, .42, .85, ashlar("a7ab93"), 10, .5)
    for side in (-1, 1):
        m.tree(side*7.4, -19.6, .05, 3.9)
    m.tree(-14.8, -19.4, .05, 5.6, "palm")


def build(m):
    forecourt(m)
    for side in (-1, 1):
        street_wing(m, side)
        pylon(m, side*10.25, -34.15, 2.4, 2.75)
        pylon(m, side*20.4, -34.25, 1.8, 2.5)
    curved_wall(m)
    auditorium(m)
    stage(m)
    pavilion(m)
    pagoda(m)
    pagoda_roof(m)
