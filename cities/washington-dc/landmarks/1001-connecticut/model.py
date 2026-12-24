"""1001 Connecticut Avenue NW. Limestone bands, black pilasters and a rounded glass corner."""
from math import cos, sin, tan, atan2, pi, hypot
from art import ashlar, edges, glass, metal, pavers, warm

PLACE = dict(
    name='1001 Connecticut Avenue',
    at=[-77.0390616, 38.9029067],
    angle=0,
    group='building',
    order=82,
    detail=62,
    replace=[[0, 0, 4, 4]],
    view=[-4, -4, 17, 18.1, 58, 33],
)

stone = ashlar("cdbda3")
trim = "ddd0b8"
black = metal("23272a")
pane = glass("456f74")
rooms = warm("55777a")
bay_glass = glass("4f8587")
shop = glass("2f3c41")
shop_lit = warm("8a7a62")
fascia = metal("c3c7c8")
gravel = "8b8780"
membrane = "5b5f63"
teal = metal("4fa596")

# Survey plan. The two street walls meet in one tangent curve.
WEST, SOUTH = (-23.26, 11.67), -18.73
DX, DY = .4130, -.9107          # south along Connecticut Avenue
GROUND, SECOND, STOREY, FLOORS = 4.9, 8.1, 3.05, 9
SHOULDER, ROOF = 36.5, 39.57


def curve(west, south, radius, n=8, grow=0):
    """Tangent arc between a wall parallel to the avenue and one on K Street."""
    turn = atan2(DY, DX)
    corner = west[0]+(south-west[1])*DX/DY
    cx, cy = corner+radius*tan(-turn/2), south+radius
    r = radius+grow
    return [(cx+r*cos(a), cy+r*sin(a)) for a in
            (turn-pi/2-turn*i/n for i in range(n+1))]


def inset(ring, d):
    """Parallel copy of a counterclockwise ring, d metres inside."""
    out = []
    for p, q, r in zip(ring[-1:]+ring[:-1], ring, ring[1:]+ring[:1]):
        a, b = hypot(q[0]-p[0], q[1]-p[1]), hypot(r[0]-q[0], r[1]-q[1])
        ux, uy, vx, vy = (q[0]-p[0])/a, (q[1]-p[1])/a, (r[0]-q[0])/b, (r[1]-q[1])/b
        k = d/(1+ux*vx+uy*vy)
        out.append((q[0]-k*(uy+vy), q[1]+k*(ux+vx)))
    return out


def parapet(m, ring, z, deck, top, wall, coping, roof, width=.42):
    """Outer wall, coping and inner face around a sunken roof deck."""
    inner = inset(ring, width)
    m.sides(ring, z, ring, top, wall)
    for (a, b), (c, d) in zip(edges(ring), edges(inner)):
        m.quad((*a, top), (*b, top), (*d, top), (*c, top), coping)
        m.quad((*d, deck), (*c, deck), (*c, top), (*d, top), wall)
    m.cap(inner, deck, roof)


def is_lit(floor, slot, face):
    return (floor*7+slot*5+face*3+floor*slot) % 11 in (0, 4)


def ribbon(m, w, a, b, z, h, floor, slot, face):
    """One window group. The same occupied rooms show at both scales."""
    n = max(2, round((b-a)/1.25))
    step = (b-a)/n
    on = [is_lit(floor, slot+i//2, face) for i in range(n)]
    i = 0
    while i < n:
        j = i
        while j < n and on[j] == on[i]:
            j += 1
        w.panel(a+(i+j)*step/2, z, (j-i)*step, h, rooms if on[i] else pane, .05)
        i = j
    if m.detail:
        for k in range(1, n):
            w.panel(a+k*step, z, .075, h, black, .085)
        w.panel((a+b)/2, z+h*.36, b-a, .07, black, .09)
        w.box((a+b)/2, z-.16, b-a+.2, .2, .16, trim, .08)


def frontage(m, w, groups, pilasters, face, low=()):
    """Window bands between black pilasters that stop above the second floor."""
    for f in range(FLOORS):
        z = SECOND+f*STOREY+.95
        for k, (a, b) in enumerate(groups):
            ribbon(m, w, a, b, z, 1.75, f+1, k*3, face)
    for k, (a, b) in enumerate(list(groups)+list(low)):
        ribbon(m, w, a, b, GROUND+.95, 1.8, 0, k*3, face)
    for s in pilasters:
        w.box(s, SECOND-.55, .34, .46, SHOULDER-SECOND+.15, black, .2)
        if m.detail:
            w.box(s, SHOULDER-.4, .2, .3, 1.15, black, .1)


def glass_bay(m, path, z, top, posts, face):
    """Curtain wall on a continuous path, with floor lines and black posts."""
    for i, (a, b) in enumerate(zip(path, path[1:])):
        w = m.wall(a, b)
        w.panel(w.length/2, z, w.length, top-z, bay_glass, 0)
        # Neighboring panes on the curve belong to the same occupied room.
        for f in range(FLOORS):
            if is_lit(f, i//3, face) and w.length < 7:
                w.panel(w.length/2, z+f*STOREY+.16, w.length*(1 if w.length < 2 else .5),
                        STOREY-.3, rooms, .02)
        m.quad((*a, top), (*b, top), w.pt(w.length, top, -.3), w.pt(0, top, -.3), black)
        if m.detail:
            count = max(1, round(w.length/1.5))
            for k in range(count):
                if count > 1 or i % 2:
                    w.panel(w.length*k/count+.04, z, .08, top-z, black, .045)
            for f in range(FLOORS):
                for lift in (0, STOREY*.52):
                    w.panel(w.length/2, z+f*STOREY+lift+.02, w.length, .09, black, .04)
    for x, y in posts:
        m.beam((x, y, z-.35), (x, y, top+.25), .2, black, 6)


def shops(m, w, bays, face):
    for k, (a, b) in enumerate(bays):
        c, width = (a+b)/2, b-a
        w.panel(c, .35, width, 3.35, shop, .05)
        if k % 2 == face % 2:
            w.panel(a+width*.3, .9, width*.42, 2.1, shop_lit, .08)
        if m.detail:
            n = max(2, round(width/1.7))
            for i in range(n+1):
                w.panel(a+width*i/n, .35, .1, 3.35, black, .11)
            w.panel(c, 2.95, width, .1, black, .12)


def build(m):
    street = curve(WEST, SOUTH, 3.62)
    ring = [(17.62, SOUTH), (17.64, 14.56), (1.65, 14.73), (-1.32, 21.62), WEST]+street
    avenue, k_street = m.wall(WEST, street[0]), m.wall(street[-1], ring[0])
    n, e = avenue.length, k_street.length

    # The station entrance is an open corner below the second floor.
    a, b = avenue.xy(n-6.2), k_street.xy(3.2)
    c, d = avenue.xy(n-5.7, -2.3), k_street.xy(2.9, -2.3)
    base = ring[:5]+[a, c, d, b]
    m.sides(base, -3, base, GROUND, stone)
    pocket = [a]+street+[b, d, c]
    # Soffit triangles face down.
    for i in range(1, len(pocket)-1):
        m.tri((*pocket[0], GROUND-.03), (*pocket[i+1], GROUND-.03), (*pocket[i], GROUND-.03), "a7a298")
    with m.drape():
        m.cap(pocket, .14, pavers("d8ccb8"))
    back = m.wall(c, d)
    back.panel(back.length/2, .1, back.length*.9, 4.1, metal("343a3d"), .05)
    # Dark stair opening with a pale curb, set in front of the grilles.
    back.box(back.length/2, .1, 5.2, 2.3, .65, stone, 1.6, "262b2d")
    if m.detail:
        for k in range(1, 12):
            back.panel(back.length*(.05+.9*k/12), .1, .09, 4.1, "71797b", .08)
        for o in (.55, 2.65):
            m.beam(back.pt(back.length/2-2.5, 1.05, o), back.pt(back.length/2+2.5, 1.05, o),
                   .05, metal("a8b0b1"), 4)
    back.panel(back.length/2, 3.2, back.length*.55, .3, warm("c9b48d"), .1)
    m.light(*back.xy(back.length/2, 1.6), 4.2, 5, "ffcf96")
    m.column(*street[4], -1, .46, GROUND+1, stone, 10, cap=False)

    parapet(m, ring, GROUND, 35.75, SHOULDER, stone, trim, gravel)

    # Three K Street groups, then a flat glazed bay beside 1701 K Street.
    frontage(m, k_street, [(1.55, 4.55), (5.05, 10.05), (10.55, 15.55)],
             [4.8, 10.3, 15.85], 1, [(16.1, 22.0)])
    frontage(m, avenue, [(.95, 4.25), (4.85, 10.15), (10.75, 16.05), (16.65, 21.95)],
             [4.55, 10.45, 16.35], 0, [(22.55, n-.6)])
    top = SECOND+FLOORS*STOREY
    glass_bay(m, [k_street.xy(s, .3) for s in (16.05, 22.25)], SECOND, top,
              [k_street.xy(s, .34) for s in (17.5, 20.8, 22.35)], 2)
    for s in (16.05, 22.25):
        side = [k_street.pt(s, SECOND), k_street.pt(s, SECOND, .3),
                k_street.pt(s, top, .3), k_street.pt(s, top)]
        m.quad(*(side if s > 20 else side[::-1]), black)
    glass_bay(m, [avenue.xy(22.45, .3)]+curve(WEST, SOUTH, 3.62, grow=.3)+[k_street.xy(1.05, .3)],
              SECOND, top, [avenue.xy(22.35, .32), k_street.xy(1.2, .32)], 5)
    # Narrow second-floor windows below the glazed curve.
    for i in (1, 3, 4, 6):
        w = m.wall(street[i], street[i+1])
        w.panel(w.length/2, GROUND+.95, w.length, 1.8, pane, .05)

    # Pale metal canopy line, continuous around the open corner.
    lip = [avenue.xy(.2, .34)]+curve(WEST, SOUTH, 3.62, grow=.34)+[k_street.xy(e-.1, .34)]
    wall = [avenue.xy(.2)]+street+[k_street.xy(e-.1)]
    for (p, q), (u, v) in zip(zip(lip, lip[1:]), zip(wall, wall[1:])):
        m.quad((*p, 4.35), (*q, 4.35), (*q, 5.0), (*p, 5.0), fascia)
        m.quad((*p, 5.0), (*q, 5.0), (*v, 5.0), (*u, 5.0), fascia)
        m.quad((*q, 4.35), (*p, 4.35), (*u, 4.35), (*v, 4.35), fascia)
    shops(m, avenue, [(.9, 5.6), (6.3, 11.0), (11.7, 16.4), (17.1, n-6.7)], 0)
    shops(m, k_street, [(3.9, 8.4), (9.1, 13.6), (14.3, 17.8), (18.5, 23.6)], 1)

    # Plain rear windows above the shared light court.
    for i in (1, 2):
        w = m.walls(ring)[i]
        count = max(1, int(w.length/3.6))
        for f in range(FLOORS):
            z = SECOND+f*STOREY+.95
            if not m.detail:
                w.panel(w.length/2, z, w.length-1.6, 1.5, pane, .05)
            for k in range(count):
                if m.detail or is_lit(f, k, i+2):
                    w.panel(w.length*(k+.5)/count, z, 1.7, 1.5,
                            rooms if is_lit(f, k, i+2) else pane, .07)

    # Set-back twelfth floor. Its slanted north side leaves an equipment court.
    west = (-23.26+4.4*.9107, 11.67+4.4*.4130)
    corner = (-16.05, 6.42)
    upper = [(17.58, -14.3), (17.58, 14.3), (1.0, 14.2), corner]+curve(west, -14.3, 3.4)
    parapet(m, upper, 35.7, ROOF, 40.0, stone, trim, membrane, .3)
    u = upper[4:]
    set_back = [m.wall(corner, u[0]), m.wall(u[-1], upper[0])]
    for i, w in enumerate(set_back):
        count = int(w.length/3.1)
        for k in range(count):
            w.panel(w.length*(k+.5)/count, 36.75, 2.1, 1.6,
                    rooms if is_lit(10, k, i) else pane, .05)

    # Elevator penthouse, vent housing and low roof equipment.
    m.box(13.0, .4, ROOF, 9.0, 10.4, 3.4, "77746e", top="4e5256")
    vent = [(-6.4, -9.9), (-3.1, -9.9), (-2.4, -7.9), (-4.6, -5.9), (-6.6, -7.4)]
    m.prism(vent, ROOF, ROOF+1.7, "6b6e70", "d2d5d3")
    m.box(5.4, 1.3, ROOF, 3.2, 1.5, 1.2, metal("b4b9b9"))
    m.box(2.2, 3.7, ROOF, 1.5, 1.2, 1.0, metal("a9afb0"))
    if m.detail:
        m.column(14.2, 9.0, ROOF, .3, 1.4, metal("8d9394"), 8)
        for x in (9.7, 10.8, 11.9):
            m.box(x, -13.0, ROOF, .7, .7, .65, "a9adab")
    court = m.wall((1.0, 14.2), corner)
    court.box(7.2, 35.75, 4.7, 4.2, 3.0, metal("9ba4a6"), 3.7, "7d878a")
    court.box(12.7, 35.75, 4.0, 1.7, 2.2, metal("d5d2c6"), 4.6)
    x, y = court.xy(7.2, 3.7)
    m.column(x, y, 38.75, 1.55, .35, "3f494d", 14)
    if m.detail:
        for k in range(3):
            t = 2*pi*k/6
            m.beam((x-1.4*cos(t), y-1.4*sin(t), 39.16), (x+1.4*cos(t), y+1.4*sin(t), 39.16),
                   .08, "c1c7c7", 4)
        for s in (11.0, 14.4):
            court.box(s, 35.75, 1.3, 1.2, 1.1, metal("b9bebd"), 1.8)
        frame = [court.pt(s, 39.3, o) for s, o in ((.8, .5), (.8, 6.5), (16.6, 6.5), (16.6, .5))]
        m.rail(frame, .11, teal, 4)
        for p in frame:
            m.beam((p[0], p[1], 35.75), p, .11, teal, 4)
