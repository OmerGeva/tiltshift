"""Travis County Administration Building · 700 Lavaca Street, Austin, Texas."""
from art import brick, edges, glass, metal, mirror, scale, turf, warm, washed, window

PLACE = {'name': 'Travis County Administration Building',
 'at': [-97.7452395, 30.2703111],
 'angle': -17.9,
 'group': 'building',
 'view': [3, -5, 24, 18.2, 42, -12],
 'detail': 67,
 'replace': [[0, 0, 3, 3]],
 'anchor': [1.2, 0, 64.2]}

# The tower is a 60 degree parallelogram. X follows Seventh Street.
C = (1.23, .09)                  # centre of its survey outline
V = (.5, .8660254)               # direction of both long fronts
N = (.8660254, -.5)              # outward from the southeast front
SHORT, LONG = 35.5, 70.6
ENDS, FRONTS = 6, 12             # window bays on each kind of front
SOFFIT, ROOF, TOP = 5., 59., 64.2
FLOORS = 14
RISE = (ROOF-SOFFIT)/FLOORS
WING = 13.2
FOOT = -5.                       # below the lowest grade on Guadalupe

BRICK = brick("c29b7d")
SHADE = brick("a98367")
GLASS = mirror("4d5e6f")
DARK = glass("3a4654")
SPANDREL = mirror("39434f")
FRAME = metal("2c333c")
COPING = "d6d2c8"
ROOFING = "c6c4bc"
ROOMS = (window("56616b"), warm("5a6066"))


def turn(p):
    """The two long and two short fronts match after half a turn."""
    return (2*C[0]-p[0], 2*C[1]-p[1])


def go(p, d, amount):
    return (p[0]+d[0]*amount, p[1]+d[1]*amount)


def occupied(front, bay, floor):
    """A fixed, uneven scatter of late offices."""
    return (bay*37+floor*floor*11+floor*29+front*53+bay*bay*floor*7) % 23 < 4


def outline(inset=.75):
    """Half the plan: a toothed south end, then the straight southeast wall."""
    west = go(go(C, (1, 0), -SHORT/2), V, -LONG/2)
    west = go(west, (1, 0), inset/N[0])
    end = SHORT-2*inset/N[0]
    step = end/ENDS
    points, kinds = [], []
    for i in range(ENDS):
        a = go(west, (1, 0), i*step)
        if i == ENDS-1:
            points.append(a)
            kinds.append("end")
            break
        b = go(a, (1, 0), step-1.35)
        points += [a, b, go(b, V, 1.6)]
        kinds += ["end", "brick", "return"]
    points.append(go(west, (1, 0), end))
    kinds.append("front")
    return points, kinds


def office(m, wall, start, width, front, bay):
    """Two panes per floor over a continuous dark spandrel."""
    middle = start+width/2
    if m.detail:
        for j in range(FLOORS):
            z = SOFFIT+j*RISE
            wall.panel(middle, z, width, 1.55, SPANDREL, .05)
            wall.panel(middle, z+1.5, width, .1, FRAME, .09)
            wall.panel(middle, z-.05 if j else z, width, .1, FRAME, .09)
        wall.panel(middle, SOFFIT, .11, ROOF-SOFFIT, FRAME, .1)
    for j in range(FLOORS):
        if occupied(front, bay, j):
            side = -1 if (bay+j) % 2 else 1
            wall.panel(middle+side*width/4, SOFFIT+j*RISE+1.68, width/2-.3,
                       RISE-1.86, ROOMS[(bay+j) % 3 == 0], .075)


def tower(m):
    half, kinds = outline()
    ring = half+[turn(p) for p in half]
    kinds = kinds*2
    count = {}
    for i, (a, b) in enumerate(edges(ring)):
        kind = kinds[i]
        front = (i >= len(half))*2+(kind == "front")
        paint = {"brick": BRICK, "return": SHADE}.get(kind, GLASS)
        low = FOOT if kind in ("brick", "return") else SOFFIT
        m.quad((*a, low), (*b, low), (*b, ROOF), (*a, ROOF), paint)
        wall = m.wall(a, b)
        if kind == "end":
            bay = count[front] = count.get(front, -1)+1
            office(m, wall, .08, wall.length-.16, front, bay)
        if kind == "front":
            step = wall.length/FRONTS
            for j in range(FRONTS):
                office(m, wall, j*step+(1.15 if j else .08),
                       step-(1.15 if j else .08), front, j)
            # Tapered brick blades, broad side square to the street grid.
            sign = -1 if i >= len(half) else 1
            for j in range(1, FRONTS):
                p = go(a, V, sign*j*step)
                tip = go(p, (1, 0), sign*1.75)
                back = go(p, V, sign*1.15)
                for u, v, tint in ((p, tip, BRICK), (tip, back, SHADE)):
                    m.quad((*u, FOOT), (*v, FOOT), (*v, ROOF+.8), (*u, ROOF+.8), tint)
                m.tri((*p, ROOF+.8), (*tip, ROOF+.8), (*back, ROOF+.8), COPING)
                m.quad((*back, ROOF), (*p, ROOF), (*p, ROOF+.8), (*back, ROOF+.8), COPING)
        if kind == "end" and m.detail:
            wall.panel(wall.length/2, ROOF-.38, wall.length, .38, FRAME, .12)
    m.cap(ring, SOFFIT, "6d5d52")
    # Pale coping around a slightly sunken roof.
    inner = scale(ring, .982, *C)
    for (a, b), (c, d) in zip(edges(ring), edges(inner)):
        m.quad((*a, ROOF), (*b, ROOF), (*d, ROOF), (*c, ROOF), COPING)
        m.quad((*d, ROOF-.35), (*c, ROOF-.35), (*c, ROOF), (*d, ROOF), COPING)
    m.cap(inner, ROOF-.35, ROOFING)
    # Recessed ground floor behind the piers.
    core = plan(.88, .92)
    m.prism(core, FOOT, SOFFIT, DARK, cap=False)
    for i, wall in enumerate(m.walls(core)):
        n = round(wall.length/5.9)
        for j in range(n):
            s = wall.length*(j+.5)/n
            if m.detail:
                wall.panel(s-wall.length/n/2+.1, FOOT, .2, SOFFIT-FOOT, FRAME, .06)
            if (3*i+5*j) % 7 < 2:
                wall.panel(s, 1.9, 3.1, 2.4, ROOMS[1], .07)


def plan(a, b, along=0):
    """A smaller parallelogram on the tower axes."""
    c = go(C, V, along)
    p = go(go(c, (1, 0), -SHORT*a/2), V, -LONG*b/2)
    q = go(p, (1, 0), SHORT*a)
    return [p, q, go(q, V, LONG*b), go(p, V, LONG*b)]


def plant(m):
    """Screen wall with a covered northeast room and an open cooling yard."""
    base = ROOF-.35
    outer = plan(.49, .49)
    wall = .35
    m.prism(outer, base, TOP, "c9c3b7", cap=False)
    a, b, c, d = outer
    f, g = go(a, V, LONG*.25), go(b, V, LONG*.25)
    yard = [go(go(a, (1, 0), wall*1.6), V, wall*1.2), go(go(b, (1, 0), -wall*1.6), V, wall*1.2),
            go(g, (1, 0), -wall*1.6), go(f, (1, 0), wall*1.6)]
    room = [go(go(f, (1, 0), wall*1.6), V, wall*1.2), go(go(g, (1, 0), -wall*1.6), V, wall*1.2),
            go(go(c, (1, 0), -wall*1.6), V, -wall*1.2), go(go(d, (1, 0), wall*1.6), V, -wall*1.2)]
    m.cap(outer, TOP, COPING, holes=(yard[::-1], room[::-1]))
    for ring, floor, tint in ((yard, base+.2, "77746d"), (room, TOP-.45, ROOFING)):
        for p, q in edges(ring):
            m.quad((*q, floor), (*p, floor), (*p, TOP), (*q, TOP), "a8a297")
        m.cap(ring, floor, tint)
    # Twin fan cooler, square to the long fronts.
    x, y = go(C, V, -LONG*.105)
    turned = 1.0471976
    m.box(x, y, base+.2, 8.4, 5.4, 3.5, metal("93a19d"), turned, top="c4cbc6", bottom=False)
    for side in (-1, 1):
        px, py = go((x, y), V, side*2.05)
        m.column(px, py, base+3.7, 1.72, .5, metal("aab4b0"), 14 if m.detail else 8, cap="3c4443")
        if m.detail:
            for k in range(3):
                m.box(px, py, base+4.21, 3.1, .2, .06, "9aa39f", turned+k*1.0471976, bottom=False)
    if m.detail:
        hx, hy = go(go(C, V, LONG*.15), (1, 0), 1)
        m.box(hx, hy, TOP-.45, 1.5, 1.3, .4, "dedbd2", bottom=False)
        for s, off in ((-.42, -3), (.4, 4), (.42, -8)):
            px, py = go(go(C, V, LONG*s), (1, 0), off)
            m.box(px, py, base, 1.1, 1.1, .75, metal("a7aba6"), bottom=False)


def curtain_wall(m, wall, start, width, low, count, seed):
    """Dark bronze glazing of the low corners, four broad rows high."""
    rise = (WING-low)/4
    wall.panel(start+width/2, low, width, WING-low, GLASS, .05)
    step = width/count
    if m.detail:
        for j in range(count+1):
            s = min(max(start+j*step, start+.09), start+width-.09)
            wall.panel(s, low, .18, WING-low, FRAME, .11)
        for j in range(1, 4):
            wall.panel(start+width/2, low+j*rise-.07, width, .14, FRAME, .1)
    for i in range(count):
        for j in range(4):
            if (i*13+j*17+seed+i*i*j) % 11 < 2:
                wall.panel(start+(i+.5)*step, low+j*rise+.2, step-.45, rise-.42,
                           ROOMS[(i+j) % 2], .08)
    wall.panel(start+width/2, WING-.3, width, .75, FRAME, .13)


def wings(m):
    top = WING+.45
    south = [(-9.74, -40.46), (36.08, -40.46), (15.9, -5.5), (9, -7), (-8, -28), (-14.4, -30.5)]
    # The small reentrant joint is visible on the north roof edge.
    north = [(6.18, 38.77), (-3.2, 38.77), (-3.9, 37.2), (-4.7, 38.77), (-38.79, 38.77),
             (-15.9, -1), (-7, 6), (6, 26), (11.8, 31)]
    for ring in (south, north):
        for a, b in edges(ring):
            m.quad((*a, FOOT), (*b, FOOT), (*b, top), (*a, top), BRICK)
        inner = scale(ring, .985, sum(p[0] for p in ring)/len(ring), sum(p[1] for p in ring)/len(ring))
        for (a, b), (c, d) in zip(edges(ring), edges(inner)):
            m.quad((*a, top), (*b, top), (*d, top), (*c, top), COPING)
            m.quad((*d, WING), (*c, WING), (*c, top), (*d, top), COPING)
        m.cap(inner, WING, "c5c4bf")
    street = m.wall(south[0], south[1])
    curtain_wall(m, street, street.length-13.4, 13.4, .7, 5, 2)
    plaza = m.wall(south[1], south[2])
    curtain_wall(m, plaza, 0, 35, .7, 13, 5)
    street = m.wall(north[3], north[4])
    curtain_wall(m, street, street.length-13.4, 13.4, 3, 5, 4)
    garden = m.wall(north[4], north[5])
    curtain_wall(m, garden, 0, 42, 3, 16, 7)
    if m.detail:
        for a, b in (((-9.74, -40.46), (22, -40.46)), ((6.18, 38.77), (-3.2, 38.77))):
            wall = m.wall(a, b)
            wall.panel(wall.length/2, 4.7, wall.length, .16, SHADE, .05)
            wall.panel(wall.length/2, 8.9, wall.length, .16, SHADE, .05)
        # Pale rectangular patches on the south roof.
        for x in (-5, .5):
            m.box(x, -35, WING, 3.3, 4.5, .12, "dad9d2", bottom=False)


def flag(m, x, y, z, bands):
    """A pole and a simplified three colour banner."""
    m.column(x, y, -1.5, .13, z+1.5, metal("c3c8ca"), 6, .07)
    for (u, w, low, high, tint) in bands:
        a, b = (x+u, y+u*.25, z), (x+w, y+w*.25, z)
        for p, q in ((a, b), (b, a)):
            m.quad((p[0], p[1], z+low), (q[0], q[1], z+low), (q[0], q[1], z+high),
                   (p[0], p[1], z+high), tint)


def forecourt(m):
    """Clipped green wall and paired flags on Lavaca."""
    m.box(39.3, -23.5, -2, .9, 15, 4.1, "647b45", top=turf("6d8a4b"), bottom=False)
    flag(m, 37.6, -10.5, 11, [(.1, 1.1, -1.05, -.15, "34466f"), (1.1, 2.7, -1.05, -.15, "b9474a"),
                              (.1, 2.7, -1.65, -1.05, "e8e3da")])
    flag(m, 37.6, -6.5, 11, [(.1, .95, -1.65, -.15, "34466f"), (.95, 2.7, -.9, -.15, "ece8df"),
                             (.95, 2.7, -1.65, -.9, "b9474a")])
    for x, y in ((25, -3), (32, 14)):
        m.light(x, y, 4.2, 9, "ffc98a")


def build(m):
    wings(m)
    tower(m)
    plant(m)
    forecourt(m)
