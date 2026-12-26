"""The Main Arcade, Pike Place Market, Seattle. The Leland and Fairley buildings.

Plan points are metres east and north of the origin, read from USGS lidar.
Heights are above the brick street along Pike Place, which falls 1.4 m to the north.
"""
from math import cos, sin, tau
from art import along, glass, leaf, lit, metal, warm, washed


# Street edge of the arcade roof from south to north, then the wall behind it.
STREET = [(47, -42.8), (23.7, -21.2), (-3, 2.2), (-31.3, 23.8)]
SHOPS = [(-33, 22.4), (-25.5, 14.3), (-10.5, 3.8), (6.2, -10.3), (24, -26.6)]
TURN = (43.85, -39.88)
EAST = (39.5, -39.8)
SOUTH = (9.5, -57.8)
WEST = (0, -42)
NORTH = SHOPS[-1]
SPLIT_N, SPLIT_S = (10.7, -35.13), (19.1, -52.04)
FLOWERS = [(6.2, -59.1), (11.2, -67.4), (35, -54), (37.5, -58.4), (45, -56.2), (50.3, -44.6), STREET[0]]
KNUCKLE = [(-40.9, 20.1), (-38.8, 13.8), (-25.5, -7)]
LOFT = [(-23, -4.9), (-9.2, -27.4), (-2.6, -19.5), (-20, -4)]

OUTLINE = KNUCKLE+LOFT[:2]+[WEST]+FLOWERS+STREET[1:]

PLACE = dict(name="Pike Place Market Main Arcade", at=[-122.3412, 47.609], angle=0,
             group="attraction", view=[9, -21, 5, 18.68, 56, 236], detail=60,
             replace=[OUTLINE],
             lot=dict(ground=[(-42.2, 20.4), (-39.8, 13.3), (-26, -8.4), (-23, -6.4), (-10, -28), (-1, -42.5),
                              (4.9, -59.4), (10.8, -68.8), (34.6, -55.4), (36.8, -59.7), (45.7, -57.2),
                              (51.5, -44.1), (47.2, -41.7), (24.4, -20.4), (-2.3, 3), (-31.2, 25)],
                      surface="plaza"))

CREAM = "cdbb99"
TAN = "b09f7c"
PALE = "ded8c6"
ROOF = "c6c4bc"
DECK = "8a6b4e"
SAGE = "66836f"
PINE = "2c4239"
STONE = "656a5d"
OXBLOOD = "82343a"
FROST = "dce0df"
FLOOR = "77695a"
IRON = metal("30383b")
DUCT = metal("a5aaa8")
PANE = glass("3d4c55")
DUSK = warm("8e7b61")
NEON = lit("ff4a3c")
MINT = lit("67d79a")
HOLLOW = "35332d"


def occupied(face, bay, floor):
    return (face*7+bay*5+floor*11+bay*floor*3) % 13 < 3


def sashes(m, face, s, z, w, h, frame, on, columns=3, rows=2, out=.06):
    """A framed opening. Panes merge into one sheet at a distance."""
    pane = DUSK if on else PANE
    if not m.detail:
        face.panel(s, z, w, h, pane, out)
        return
    face.panel(s, z, w, h, frame, out)
    a, b = w/columns, h/rows
    for i in range(columns):
        for j in range(rows):
            face.panel(s-w/2+(i+.5)*a, z+j*b+.06, a-.13, b-.12, pane, out+.03)


def parapet(m, ring, z, paint, h=.38, skip=()):
    for i, face in enumerate(m.walls(ring)):
        if i not in skip:
            face.box(face.length/2, z, face.length, .3, h, paint, -.16)


def arcade(m):
    """One long covered walk open to the street at its south entrance."""
    roof = [TURN]+STREET[1:]+SHOPS+[EAST]
    m.prism(roof, 3.08, 3.8, PALE, ROOF, bottom=True)
    m.prism(roof, 0, .36, STONE, FLOOR)
    for a, b in zip([NORTH]+SHOPS[-2:0:-1], SHOPS[-2::-1]):
        back = m.wall(a, b)
        back.panel(back.length/2, .36, back.length, 2.7, HOLLOW, .04)
    runs = [(m.wall(a, b), n) for a, b, n in zip([TURN]+STREET[1:-1], STREET[1:], (4, 9, 9))]
    count = 0
    for k, (face, n) in enumerate(runs):
        start = 11.95 if k == 0 else 0
        step = (face.length-start)/n
        gaps = {0: (3,), 1: (4, 8), 2: (3, 7)}[k]
        for i in range(n):
            s = start+(i+.5)*step
            count += 1
            if i not in gaps:
                face.box(s, 0, step, .16, 3.08, SAGE, -.2, top=False)
                on = (count*5) % 7 < 3
                if m.detail:
                    face.panel(s, 1.68, step-.34, 1.2, PALE, -.09)
                    a = (step-.5)/6
                    for u in range(6):
                        for v in range(2):
                            face.panel(s+(u-2.5)*a, 1.75+v*.55, a-.07, .49, DUSK if on and (u+i) % 3 else PANE, -.06)
                    for u in (-.25, .25):
                        face.panel(s+u*step, .22, step*.44, 1.18, "587361", -.09)
                else:
                    face.panel(s, 1.75, step-.5, 1.04, DUSK if on and i % 2 else PANE, -.08)
            elif m.detail:
                face.panel(s, 2.62, step-.4, .4, DUSK, -3)
            if m.detail:
                face.box(s-step/2, 0, .2, .22, 3.08, PINE, -.06, top=False)
        length = face.length-start
        mid = start+length/2
        # Roof garden along the street.
        face.box(mid, 3.8, length, .75, .42, PINE, -.55)
        if m.detail:
            face.box(mid, 3.62, length, .2, .2, "f0ead8", .06)
            face.box(mid, 3.08, length, .12, .1, STONE, .05)
            pieces = int(length/1.45)
            for i in range(pieces):
                h = .28+.3*((i*7+k*3) % 5)/4
                x, y = face.xy(start+(i+.5)*length/pieces, -.55)
                m.ellipsoid(x, y, 4.2+h*.35, .7, .36, h, leaf("5c7a45" if i % 3 else "76904f"), 5, 3, face.angle)
        else:
            face.box(mid, 4.22, length, .6, .3, leaf("637f49"), -.55)
        for i in range(1, n, 2):
            s = start+i*step
            if m.detail:
                p, q, r = face.pt(s, 3.8, -.2), face.pt(s, 5.5, -.2), face.pt(s, 5.35, .75)
                m.wire(p, q, .035, IRON)
                m.wire(q, r, .035, IRON)
            m.light(*face.pt(s, 5.15, .75), 6.5, "ffc98b", bulb=True)


def entrance(m):
    """The blank street panel with neon edges, on three dark posts."""
    face = m.wall(STREET[0], STREET[1])
    a, b = 4.3, 16.25
    mid, w = (a+b)/2, b-a
    for s in (a, mid, b):
        face.box(s, 0, .52, .5, 5.45 if s != mid else 3.4, PINE, .1)
    face.box(mid, 3.35, w-.5, .4, 1.85, PINE, .12)
    face.panel(mid, 3.62, w-.75, 1.34, washed("c9c2ae"), .35)
    face.box(mid, 5.2, w-.4, .5, .28, PINE, .12)
    for s, z, u, v in ((mid, 3.52, w-.6, .07), (mid, 5.02, w-.6, .07)):
        face.panel(s, z, u, v, NEON, .38)
    for s in (a+.33, b-.33):
        face.panel(s, 3.6, .06, 1.42, MINT, .38)
        if m.detail:
            face.panel(s+(-.33 if s < mid else .33), 4.1, .36, 1.2, "a33a35", .38)
    if m.detail:
        for i in range(int(w/.4)):
            face.panel(a+.3+i*.4, 5.22, .1, .22, "4b6257", .39)
    # The shops inside show between the posts.
    back = m.wall(EAST, NORTH)
    back.panel(back.length/2, .36, back.length, 2.7, HOLLOW, .05)
    for i in range(6):
        back.panel(1.5+i*2, .9, 1.25, 1.35, DUSK if i % 3 != 1 else PANE, .09)
        if m.detail:
            back.panel(1.5+i*2, .38, 1.5, .45, SAGE, .09)
            m.ellipsoid(*face.pt(a+1+i*2, 2.86, -1.2), .12, .12, .12, lit("ffd99a"), 5, 4)
    m.light(*face.pt(mid, 2.4, -.7), 8.5, "ffca88")
    m.light(*face.pt(mid, 4, 1.4), 10, "ff6a50")


def clock_sign(m):
    """Open steel frame, blank name rows and the market clock."""
    face = m.wall((44.6, -56), (36.7, -44.5))
    length, foot, top = face.length, 4, 14.35
    r = .085 if m.detail else .11
    n = 5 if m.detail else 4
    for i in range(4):
        s = .35+i*(length-.7)/3
        m.beam(face.pt(s, foot, 0), face.pt(s, top+.1, 0), r*1.2, IRON, n)
        m.beam(face.pt(s, foot, -3.1 if i else -1.2), face.pt(s, top-.6, -.1), r, IRON, n)
        if m.detail and i:
            for z, d in ((6.7, -2.3), (9.4, -1.45), (11.7, -.8)):
                m.wire(face.pt(s, z, 0), face.pt(s, z, d), .05, IRON)
                m.wire(face.pt(s, z-2.2, 0), face.pt(s, z, d), .04, IRON)
    for z in (4.75, 7.65, 8.35, 11.25, 12, 14.35):
        m.beam(face.pt(0, z, -.08), face.pt(length, z, -.08), r, IRON, n)
    if m.detail:
        for z, q in ((4.75, 8.35), (8.35, 12)):
            m.wire(face.pt(.35, z, -.12), face.pt(length/2, q, -.12), .05, IRON)
            m.wire(face.pt(length-.35, z, -.12), face.pt(length/2, q, -.12), .05, IRON)
    for s0, s1, z, h in ((2.4, 11.2, 12.4, 1.45), (0, 9.5, 8.9, 1.8), (1.8, 11.3, 5.3, 1.7)):
        w, mid = s1-s0, (s0+s1)/2
        face.box(mid, z, w, .14, h, "8a3230", .12)
        for q in (z+.05, z+h-.13):
            face.panel(mid, q, w-.1, .1, NEON, .23)
        for q in (s0+.1, s1-.1):
            face.panel(q, z+.13, .1, h-.24, NEON, .23)
    s, z, rad = length-2.05, 9.95, 1.95
    sides = 32 if m.detail else 16

    def at(a, d, out):
        return face.pt(s+d*sin(a), z+d*cos(a), out)
    for i in range(sides):
        a, b = tau*i/sides, tau*(i+1)/sides
        m.tri(at(0, 0, .42), at(b, rad, .42), at(a, rad, .42), washed("f3eee2"))
        m.tri(at(0, 0, .05), at(a, rad, .05), at(b, rad, .05), IRON)
        m.quad(at(a, rad, .05), at(a, rad, .42), at(b, rad, .42), at(b, rad, .05), IRON)
    for i in range(12):
        if m.detail or i % 3 == 0:
            a = tau*i/12
            m.beam(at(a, rad*.8, .46), at(a, rad*.94, .46), .05, "7d2c2c", 4)
    for a, d in ((tau*(10+9/60)/12, 1.02), (tau*9/60, 1.55)):
        m.beam(at(a, -.32, .5), at(a, d, .5), .09, NEON, 4)
    m.light(*face.pt(length/2, 8, 1.6), 13, "ff5545")


def leland(m):
    """Old hotel above the entrance, with a later bakery wing to the west."""
    main = [SPLIT_S, EAST, NORTH, SPLIT_N]
    wing = [WEST, SOUTH, SPLIT_S, SPLIT_N]
    m.prism(wing, 0, 8.55, CREAM, DECK)
    m.prism(main, 0, 10.05, TAN, ROOF)
    parapet(m, wing, 8.55, CREAM, .5, (2,))
    south, east, north, _ = m.walls(main)
    for face in (south, east):
        face.box(face.length/2, 9.72, face.length+1.1, 1.1, .33, STONE, .45)
        face.box(face.length/2, 8.95, face.length, .16, .2, STONE, .08)
        if m.detail:
            face.box(face.length/2, 9.5, face.length+.4, .45, .22, PALE, .2)
            for i in range(int(face.length/.55)):
                face.panel(.3+i*.55, 9.3, .22, .2, STONE, .06)
    parapet(m, main, 10.05, PALE, .25, (3,))
    w = east.length
    # Blank rooftop signboard on the street side.
    east.box(8, 10.7, 13.1, .18, 2.1, "3f6b5c", -.8)
    if m.detail:
        for z in (10.72, 12.68):
            east.box(8, z, 12.9, .08, .1, "d4d6c8", -.68)
        for i in range(5):
            s = 2+i*3
            m.wire(east.pt(s, 10.1, -2.5), east.pt(s, 12.4, -.9), .05, IRON)
    for i, (t, width) in enumerate(((.17, 1.9), (.42, 1.7), (.55, .85), (.67, 1.7), (.86, 1.5))):
        for floor, (z, h) in enumerate(((4.75, 1.6), (7, 1.75))):
            sashes(m, east, t*w, z, width, h, OXBLOOD, occupied(1, i, floor), 2 if width > 1 else 1)
            if m.detail:
                east.box(t*w, z-.14, width+.24, .22, .14, OXBLOOD, .1)
    if m.detail:
        for t in (.035, .31, .49, .77, .965):
            east.box(t*w, 3.8, .95, .16, 5.15, TAN, .06)
            east.box(t*w, 8.3, 1.15, .22, .12, STONE, .1)
            for q in (-.28, 0, .28):
                east.panel(t*w+q, 8.55, .16, .16, STONE, .16)
    # South rooms and their two shallow bays.
    for i, t in enumerate((.2, .4, .62, .84)):
        for floor, (z, h) in enumerate(((4.7, 1.6), (7, 1.7))):
            on = occupied(2, i, floor)
            if i in (1, 2):
                south.box(t*south.length, z-.35, 2.5, .8, h+.62, SAGE, .4)
                sashes(m, south, t*south.length, z, 2.1, h, OXBLOOD, on, 3, out=.83)
            else:
                sashes(m, south, t*south.length, z, 1.4, h, OXBLOOD, on, 2)
    for i in range(3):
        if m.detail:
            sashes(m, north, 3+i*4.6, 6.5, 1.3, 1.6, OXBLOOD, occupied(3, i, 1), 2)
    # Bakery wing over Western Avenue.
    west = m.walls(wing)[0]
    step = west.length/3
    for i in range(3):
        for floor, (z, h) in enumerate(((.55, 1.35), (2.75, 2.05), (5.55, 2.05))):
            sashes(m, west, (i+.5)*step, z, step-1.15, h, OXBLOOD, occupied(4, i, floor), 4)
    side = m.walls(wing)[1]
    for i in range(2):
        for floor, z in enumerate((3.2, 5.9)):
            sashes(m, side, 2+i*3.3, z, 1.5, 1.6, OXBLOOD, occupied(5, i, floor), 2)
    # Stair and lift heads. The south one is the high point.
    lift = [(4.9, -39.1), (7.7, -44.3), (16, -39.7), (12.4, -34.9)]
    stair = [(13.3, -51.6), (14.9, -54.5), (22.7, -49.85), (21.2, -47.4)]
    m.prism(lift, 8.5, 12.9, CREAM, ROOF)
    m.prism(stair, 8.5, 15.05, CREAM, ROOF)
    if m.detail:
        for ring, z in ((lift, 12.9), (stair, 15.05)):
            for face in m.walls(ring):
                face.box(face.length/2, z-.3, face.length+.2, .2, .22, STONE, .06)
        a, b = m.walls(lift)[1], m.walls(stair)[1]
        for s in (2.4, 6.6):
            sashes(m, a, s, 10.6, 1.3, 1.3, OXBLOOD, False, 2)
        sashes(m, b, b.length/2, 11.6, 1.2, 1.7, OXBLOOD, True, 2)
        x, y = along(EAST, SPLIT_N, .42)
        m.box(x, y, 10.05, 1.9, 1.5, .85, DUCT, .55)
        m.column(x+2.6, y+2.9, 10.05, .35, .8, DUCT, 8)
        m.column(x-4.2, y+.6, 10.05, .28, .65, DUCT, 8)


def fairley(m):
    """Low wedge of shops, a taller loft and the northern bay on Western Avenue."""
    low = KNUCKLE+[LOFT[0], LOFT[3], LOFT[2], LOFT[1], WEST]+SHOPS[::-1]
    m.prism(low, 0, 5.4, CREAM, ROOF)
    m.prism(LOFT, 0, 8.65, CREAM, ROOF)
    parapet(m, LOFT, 8.65, CREAM, .2)
    faces = m.walls(low)
    for i in (0, 1, 6, 8, 9, 10, 11, 12):
        f = faces[i]
        f.box(f.length/2, 5.4, f.length, .3, .32, PALE if i > 7 else CREAM, -.16)
    north = faces[1]
    for i, (s, w, n) in enumerate(((20.3, 6.5, 4), (12.3, 7.6, 6), (4.2, 5.3, 4))):
        sashes(m, north, s, 3.55, w, 1.3, FROST, occupied(6, i, 0), n)
    loft = m.walls(LOFT)[0]
    step = loft.length/5
    for i in range(5):
        for floor, (z, h) in enumerate(((.95, 1.4), (3.5, 1.5), (6.4, 1.65))):
            sashes(m, loft, (i+.5)*step, z, step-.9, h, OXBLOOD, occupied(7, i, floor), 4)
    mid = faces[6]
    step = mid.length/3
    for i in range(3):
        for floor, (z, h) in enumerate(((.95, 1.4), (3.4, 1.35))):
            sashes(m, mid, (i+.5)*step, z, step-1, h, OXBLOOD, occupied(8, i, floor), 4)
    if m.detail:
        for face in (loft, mid):
            for z in (.72, 3.24):
                face.box(face.length/2, z, face.length, .1, .12, PALE, .05)
        back = m.walls(LOFT)[2]
        for i in range(4):
            sashes(m, back, 3+i*5.4, 6.4, 2, 1.2, FROST, False, 3)


def rooftop(m):
    """Plant measured as volumes. Pipes and fans between them are simplified."""
    z = 5.4
    m.prism([(-.5, -36.2), (2, -39.1), (9.5, -33.5), (7.8, -30.3)], z, 8.1, metal("b7b5aa"), ROOF)
    m.prism([(-28.4, 10.1), (-27, 7.8), (-22.3, 11.3), (-23.8, 13.8)], z, 7.55, "b9ae97", ROOF)
    m.prism([(-20, -1.6), (-19.1, -3), (-15.7, -.3), (-16.75, 1.2)], z, 7.9, DUCT)
    a = -.69
    for x, y, w, d, h in ((-3.7, -25.6, 5.4, 1.5, 2.3), (.6, -29.2, 1.7, 4.8, 2.7), (4, -22.5, 3.2, 2, 1.4),
                          (-1.3, -14.8, 4.2, 1.8, 1.5), (-5, -9, 2.7, 1.8, 1.7), (-14, -4.2, 4.4, 1.3, 1.3),
                          (8.7, -21, 1.7, 1.5, 1.1), (-29.3, 5.2, 1.5, 4.8, 1.2)):
        m.box(x, y, z, w, d, h, DUCT, a, bottom=False)
    if m.detail:
        for x, y in ((-3.6, -30.4), (-1.6, -32.1), (5.1, -26.8), (-8.6, -6.2), (-23.4, 3.7), (-25.2, 6.2), (-31.6, 13.8), (11, -24.6)):
            m.column(x, y, z, .55, 1.05, DUCT, 8, cap=IRON)
        for p, q in (((-6, -27.4), (3.6, -19.4)), ((-9.5, -4.4), (-1.4, -11.4)), ((-26.8, 2), (-21, 6.6))):
            m.beam((*p, 6.15), (*q, 6.15), .26, DUCT, 6)
        # Long skylights behind the garden.
        for p, q in (((-19, 6.4), (-12.6, 1.6)), ((8.2, -16), (14.2, -21.6))):
            f = m.wall(p, q)
            f.box(f.length/2, z, f.length, 1.3, .35, FROST, 0, glass("6d8389"))


def flower_row(m):
    """South arcade. Its roof steps down toward the bluff."""
    ring = FLOWERS+[TURN, EAST, SOUTH]
    tops = [1.8, 1.75, 3.45, 3.75, 3.95, 4, 4, 4, 3.75, 1.9]
    peak = {p: t for p, t in zip(ring, tops)}
    pts = [(ring[0], ring[1], ring[2], ring[9]), (ring[2], ring[8], ring[9]), (ring[2], ring[3], ring[4]),
           (ring[2], ring[4], ring[5], ring[8]), (ring[5], ring[6], ring[7], ring[8])]
    for cell in pts:
        for i in range(1, len(cell)-1):
            m.tri(*[(*p, peak[p]) for p in (cell[0], cell[i], cell[i+1])], ROOF)
    for a, b in list(zip(ring, ring[1:]))[:6]+[(ring[9], ring[0])]:
        m.quad((*a, 0), (*b, 0), (*b, peak[b]), (*a, peak[a]), CREAM)
    inner = m.wall(TURN, EAST)
    inner.panel(inner.length/2, .36, inner.length, 2.7, HOLLOW, .04)
    front = m.wall(ring[5], ring[6])
    front.panel(front.length/2, 0, front.length-.3, 3, HOLLOW, .04)
    street = m.wall(STREET[0], TURN)
    street.panel(street.length/2, 0, street.length, 4, HOLLOW, -.3)
    street.box(2.1, 3.1, 4.2, .4, .9, PALE, -.1)
    for i in range(2):
        street.panel(1.1+i*1.7, .9, 1.3, 1.5, DUSK, -.22)
    front.box(front.length/2, 3.1, front.length+.2, .3, .92, PALE, .05)
    side = m.wall(ring[4], ring[5])
    side.panel(side.length/2, .7, side.length-1.4, 2, PANE, .05)
    side.box(side.length/2, 3.1, side.length, .3, .92, PALE, .05)
    row = m.wall(ring[1], ring[2])
    for i in range(6):
        s = 11+i*2.7
        row.panel(s, .55, 2.1, .85+.1*i, DUSK if i in (1, 4) else PANE, .05)
    if m.detail:
        for face in (front, side):
            for i in range(int(face.length/1.5)):
                face.panel(.8+i*1.5, 3.5, .17, .17, PINE, .22)
        for i in range(8):
            x, y = side.xy(.8+i*1.5, -.5)
            m.ellipsoid(x, y, 4.2, .7, .34, .45, leaf("6d8848"), 5, 3, side.angle)
    side.box(side.length/2, 3.95, side.length, .6, .3, PINE, -.5)


def build(m):
    fairley(m)
    leland(m)
    arcade(m)
    entrance(m)
    flower_row(m)
    rooftop(m)
    clock_sign(m)
