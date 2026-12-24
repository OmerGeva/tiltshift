"""A 7.3 m wide infill office building. +X runs from Broadway to the rear lot.

The dark metal front wraps onto both blind brick sides along a rising diagonal.
"""
from art import brick, glass, metal, warm, window, rectangle

PLACE = dict(name="1162 Broadway", at=[-73.9885399, 40.7446931],
             angle=-29.0445, group="building",
             view=[-9, 0, 30, 19.2, 60, 116], detail=70,
             replace=[[(-12, -2.5), (14, -2.5), (14, 2.5), (-12, 2.5)]])

ROOF = 45.11                 # 148 ft, municipal survey
BASE = 5.75                  # storefront and brick band, estimated
STEP = (ROOF-BASE)/12        # twelve office floors above the shop
SOUTH, NORTH, REAR = -3.71, 3.61, 15.2

buff = brick("dcc7ac")
coping = "b9b0a0"
frame = metal("393837")
edge = metal("504e4c")
deck = "77746e"
cream = "c9c1ae"
steel = metal("8d9294")
panes = [glass(c) for c in ("48606e", "3d5463", "557080", "435b69")]


def room(floor, bay, face=0):
    """The same occupied rooms at both scales. None means a dark pane."""
    n = (floor*37 + bay*53 + face*29 + floor*bay*17 + floor*floor*5) % 100
    if n < 20:
        return warm("bda17c") if n % 3 else window("a9aca4")


def build(m):
    # The metal plane sits behind the lot line so its piers finish on it.
    nw, sw = (-16.32, NORTH), (-13.48, SOUTH)
    front = m.wall((-16.64, NORTH), (-13.8, SOUTH))
    back = m.wall((REAR, SOUTH), (REAR, NORTH))
    south = m.wall(sw, (REAR, SOUTH))
    north = m.wall((REAR, NORTH), nw)
    ring = [sw, (REAR, SOUTH), (REAR, NORTH), nw]
    m.cap(ring, ROOF, deck)
    m.quad((*nw, 0), (*sw, 0), (*sw, ROOF), (*nw, ROOF), frame)
    back.panel(back.length/2, 0, back.length, ROOF, buff, 0)
    sides(m, south, north)
    facade(m, front)
    rear(m, back)
    crown(m, south, north, front)
    rooftop(m)


def sides(m, south, north):
    """One clean diagonal divides the brick from the metal return."""
    def width(z):
        return .3 + 2.35*max(0, z-BASE)/(ROOF-BASE)

    for face, wall, neighbor in ((1, south, 25.2), (2, north, 18.7)):
        flip = wall is north

        def pt(s, z, out=0):
            return wall.pt(wall.length-s if flip else s, z, out)

        def quad(s0, z0, s1, z1, s2, s3, tint, out=0):
            q = [pt(s0, z0, out), pt(s1, z0, out), pt(s2, z1, out), pt(s3, z1, out)]
            m.quad(*(q[::-1] if flip else q), tint)

        length = wall.length
        quad(0, 0, length, BASE, length, 0, buff)
        quad(width(BASE), BASE, length, ROOF, length, width(ROOF), buff)
        quad(0, BASE, width(BASE), ROOF, width(ROOF), 0, frame)
        for f in range(12):
            z = BASE+f*STEP
            if z < neighbor:
                continue
            a, b = .22, width(z+.75)-.3
            c = width(z+STEP-.22)-.3
            if b-a < .3:
                continue
            quad(a, z+.75, b, z+STEP-.22, c, a, room(f, 7, face) or panes[f % 4], .04)
            if m.detail:
                for k in (1, 2):
                    h = z+.75+k*(STEP-.97)/3
                    e = b+(c-b)*k/3
                    quad(a, h-.025, e, h+.025, e, a, edge, .07)
        if m.detail:
            # Folded trim follows the join between the two materials.
            m.beam(pt(width(BASE), BASE, .02), pt(width(ROOF), ROOF, .02), .06, edge, 4)


def facade(m, wall):
    length, pier = wall.length, .34
    # Street level: brick jambs and band, tall shopfront, thin canopy.
    for s in (.22, length-.22):
        wall.box(s, 0, .44, .3, BASE, buff, -.15)
    wall.box(length/2, 5.05, length-.88, .3, .7, buff, -.15)
    inner = length-.88
    for i in range(4):
        s = .44+inner*(i+.5)/4
        wall.panel(s, .35, inner/4-.12, 2.7,
                   warm("a98d6b") if i in (1, 2) else glass("3f535d"), -.24)
        wall.panel(s, 3.45, inner/4-.12, 1.5,
                   warm("9f8769") if i == 1 else panes[i], -.24)
        if m.detail and i:
            wall.box(.44+inner*i/4, 0, .12, .16, 5.05, edge, -.2)
    wall.box(length/2, 3.12, inner, 1.0, .2, frame, .2)

    bay = (length-pier)/4
    for i in range(5):
        s = pier/2+i*bay
        if m.detail:
            wall.box(s, BASE, pier, .3, ROOF-BASE, frame, -.15, top=False)
        elif i in (0, 4):
            wall.box(s, BASE, pier, .3, ROOF-BASE, frame, -.15, top=False)
    if not m.detail:
        # Unlit rooms share four vertical strips. Floor bands divide them.
        for i in range(4):
            wall.panel(pier/2+(i+.5)*bay, BASE, bay-pier, 11*STEP, panes[1], -.25)
        wall.panel(length/2, BASE+11*STEP, length-2*pier, STEP, panes[1], -.25)
    for f in range(12):
        z = BASE+f*STEP
        if m.detail:
            wall.box(length/2, z, length-pier, .2, .62, frame, -.17)
            wall.box(length/2, z+.62, length-pier, .27, .09, edge, -.15)
        else:
            wall.panel(length/2, z, length-pier, .7, frame, -.1)
        # The top office floor breaks into six narrow lights.
        n = 6 if f == 11 else 4
        pitch = (length-pier)/n
        gap = .3 if n == 6 else pier
        for i in range(n):
            s = pier/2+(i+.5)*pitch
            tint = room(f, i)
            if not (m.detail or tint):
                continue
            wall.panel(s, z+.75, pitch-gap-.08, STEP-.83, tint or panes[(f*3+i) % 4], -.22)
            if m.detail:
                for k in (1, 2, 3):
                    wall.panel(s, z+.73+k*(STEP-.83)/4, pitch-gap-.08, .05, edge, -.18)
        if m.detail and n == 6:
            for i in range(1, 6):
                if i != 3:
                    wall.box(pier/2+i*pitch, z+.71, gap, .22, STEP-.71, frame, -.16, top=False)


def rear(m, wall):
    """Unseen yard elevation, reduced to a plain estimated window grid."""
    for f in range(12):
        z = BASE+f*STEP
        for i in range(3):
            tint = room(f, i, 3)
            if m.detail or tint:
                wall.panel(wall.length*(i+.5)/3, z+.9, 1.5, 1.9, tint or panes[(f+i) % 4], .04)
                if m.detail:
                    wall.box(wall.length*(i+.5)/3, z+.8, 1.65, .12, .1, coping, .06)


def crown(m, south, north, front):
    """Stepped metal cornice, mitred to the skewed street line."""
    def tier(out, z, h, tint):
        ring = [(-16.64-out*1.46, NORTH+out), (-13.8-out*.68, SOUTH-out),
                (-11.05, SOUTH-out), (-11.05-.15, SOUTH+.3), (-13.1, SOUTH+.3),
                (-15.7, NORTH-.3), (-13.9, NORTH-.3), (-13.75, NORTH+out)]
        m.prism(ring, z, z+h, tint, bottom=True)
    steps = ((.1, .34), (.26, .34), (.44, .34), (.64, .4))
    if m.detail:
        z = ROOF-.12
        for i, (out, h) in enumerate(steps):
            tier(out, z, h, edge if i == 3 else frame)
            z += h
    else:
        tier(.3, ROOF-.12, .85, frame)
        tier(.64, ROOF+.73, .57, edge)
    # Brick sidewalls continue above the roof as parapets.
    x0, x1 = -11.05, REAR
    for y in (SOUTH+.15, NORTH-.15):
        start = x0 if y < 0 else -13.75
        m.box((start+x1)/2, y, ROOF, x1-start, .3, 1.25, buff, top=coping, bottom=False)
    m.box(REAR-.15, -.05, ROOF, .3, NORTH-SOUTH-.6, 1.25, buff, top=coping, bottom=False)


def tank(m, x, y, z):
    """Cedar tank on a short steel stand."""
    sides = 18 if m.detail else 10
    wood = "a88b68"
    if m.detail:
        for u in (-1.05, 1.05):
            for v in (-1.05, 1.05):
                m.box(x+u, y+v, z, .2, .2, .9, steel, top=False, bottom=False)
            m.box(x+u, y, z+.72, .18, 2.9, .18, steel)
    else:
        m.column(x, y, z, 1.1, .9, steel, 6, cap=False)
    m.column(x, y, z+.9, 1.72, 5.35, wood, sides, upper=1.64, cap=False)
    m.cap([(x+1.72*u, y+1.72*v) for u, v in unit(sides)][::-1], z+.9, wood)
    m.column(x, y, z+6.25, 1.8, .95, "b99b74", sides, upper=0)
    if m.detail:
        for h in (1.3, 2.0, 2.8, 3.7, 4.7, 5.8):
            r = 1.745-.08*(h-.9)/5.35
            m.column(x, y, z+h, r, .055, "6b5c4b", sides, cap=False)


def unit(n):
    from math import cos, sin, tau
    return [(cos(tau*i/n), sin(tau*i/n)) for i in range(n)]


def rooftop(m):
    """Layout from the 2024 overhead view. Heights and sizes are estimates."""
    z, y = ROOF, 1.35
    # A narrow north core steps up under the paired tanks.
    m.box(-8.8, y, z, 4.8, 3.6, 3.2, buff, top=cream, bottom=False)
    m.box(-2.4, y, z, 8.0, 3.6, 3.95, buff, top=cream, bottom=False)
    m.box(6.4, y+.35, z, 9.6, 2.9, 2.3, buff, top=cream, bottom=False)
    m.box(12.95, y, z, 3.5, 3.6, 3.1, buff, top=cream, bottom=False)
    tank(m, -4.35, y-.1, z+3.95)
    tank(m, -.35, y-.1, z+3.95)
    # South equipment run.
    m.box(1.0, -1.75, z+.3, 3.2, 1.5, 1.55, steel, bottom=False)
    m.box(6.4, -1.8, z+.3, 3.2, 2.0, 2.0, cream, bottom=False)
    if not m.detail:
        m.box(-6.3, -2.45, z+.3, 8.2, .9, 1.25, steel, bottom=False)
        m.box(11.0, -1.9, z+.3, 3.6, 2.0, 1.25, steel, bottom=False)
        return
    m.quad((-13.1, SOUTH+.32, z+.05), (-11.6, SOUTH+.32, z+.05),
           (-11.6, NORTH-.32, z+.05), (-15.6, NORTH-.32, z+.05), cream)
    units = [(-9.6+i*1.65, -2.6) for i in range(5)]
    units += [(-5.0, -1.25), (-3.35, -1.25)]
    units += [(9.7+i*1.3, v) for i in range(3) for v in (-2.6, -1.25)]
    for x, v in units:
        m.box(x, v, z+.3, 1.1, .85, 1.25, "b9bcba", bottom=False)
        for u in (-.27, .27):
            m.cap([(x+u+.21*a, v+.21*b) for a, b in unit(8)], z+1.57, "33383c")
    for v in (-2.95, -2.25, -1.55, -.9):
        m.box(-6.3 if v < -2 else -4.2, v, z+.14, 8.2 if v < -2 else 3.2, .12, .16, steel)
        m.box(11.0, v, z+.14, 4.2, .12, .16, steel)
    # Hatches, a flue and the slim mast behind the cornice.
    m.box(-8.0, y+.5, z+3.2, 2.0, 1.5, .35, steel, bottom=False)
    m.box(9.0, y+.4, z+2.3, 2.0, 1.5, .35, steel, bottom=False)
    for x in (12.3, 13.4):
        m.column(x, 1.1, z+3.1, .24, .65, "6d6257", 8)
    m.column(-11.7, 0, z, .07, 3.4, steel, 6)
