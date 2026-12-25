"""The Westin New York Grand Central, between 42nd and 41st Streets.

Local +X runs east along 42nd Street and +Y runs uptown. Heights are above
the sidewalk. The tower is an L on a base with a sloped roof on each street.
"""
from art import brick, glass, metal, warm, window

PLACE = dict(name="The Westin New York Grand Central", at=[-73.973995, 40.750166],
             angle=-29, group="tower", replace=[[0, 0, 20, 20]],
             view=[0, 0, 56, 17.95, 50, 250], detail=52)

WHITE = brick("d9d5cc")
PIER = brick("d8d2ca")
NAVY = "333d4d"
FASCIA = metal("464b53")
COPING = "b3aca1"
ROOF = "a89b8a"
SASH = metal("59616c")
DARK = glass("3d4855")
PANE = glass("5d6a76")
ROOM = window("8a7a62")
SLOPE = metal("4a4f57")
RIB = metal("2c3037")
BRONZE = glass("4c443c")
BRONZE_ROOM = window("6b5338")
STEEL = metal("b9b4aa")
STONE = "4a4440"

W, E, S, N = -18.9, 19.7, -26.1, 24.2
BASE, TOP, DECK, PIT = 16.9, 117.2, 115.4, 110.1
EAVE, RIDGE = 12.0, 18.4
SOUTH_RIDGE, NORTH_RIDGE = -19.2, 16.9
FIRST, FLOORS, STOREY = 17.55, 35, 2.745

TOWER = [(-18.3, -2.7), (-3.5, -2.7), (-3.5, -14.8), (-1.8, -16.4),
         (17.6, -16.4), (19.7, -14.6), (19.7, -7.9), (18, -6.3),
         (18, 5.6), (19.7, 7.5), (19.7, 14.5), (17.7, 15.9),
         (-16.8, 15.9), (-18.3, 14.8)]


def occupied(side, bay, floor, room):
    v = side*197 + bay*131 + floor*317 + room*71
    return (v*v//41 + v*17) % 23 < 4


def bay(m, wall, side, index, s, width):
    """Two rooms share a bay. Sashes flank two broad panes on every floor."""
    # Relative widths: sash, fixed pane, double sash, fixed pane, sash.
    parts = [.145, .215, .28, .215, .145]
    joints = [0]
    for p in parts:
        joints.append(joints[-1]+p)
    left = s-width/2
    for floor in range(FLOORS):
        z = FIRST+floor*STOREY+.95
        wall.panel(s, z, width, 1.52, DARK, .05)
        for room, k in enumerate((1, 3)):
            on = occupied(side, index, floor, room)
            if on or m.detail:
                mid = left+width*(joints[k]+joints[k+1])/2
                wall.panel(mid, z+.05, width*parts[k]-.1, 1.42,
                           ROOM if on else PANE, .09)
        if m.detail:
            for k in (1, 2, 3, 4):
                wall.panel(left+width*joints[k], z, .1, 1.52, SASH, .13)
            wall.panel(s, z, .09, 1.52, SASH, .13)
            for a, b in ((0, 1), (2, 3), (4, 5)):
                u, v = left+width*joints[a], left+width*joints[b]
                wall.panel((u+v)/2, z+.74, v-u, .08, SASH, .13)


def facade(m, wall, side, count):
    """Dark bays run between continuous pale brick piers."""
    pier = 1.34
    width = (wall.length-(count-1)*pier)/count
    for i in range(count):
        bay(m, wall, side, i, i*(width+pier)+width/2, width-.3)
        if i:
            wall.box(i*(width+pier)-pier/2, BASE, pier, .5, 113.5-BASE, PIER, .1)


def corner(m, wall, side):
    """One double sash per floor turns each cut corner."""
    width = wall.length-.34
    for floor in range(FLOORS):
        z = FIRST+floor*STOREY+.95
        on = occupied(side, 0, floor, 0)
        wall.panel(wall.length/2, z, width, 1.52, DARK, .05)
        if on:
            wall.panel(wall.length/2, z+.05, width-.1, 1.42, ROOM, .09)
        if m.detail:
            wall.panel(wall.length/2, z, .09, 1.52, SASH, .13)
            wall.panel(wall.length/2, z+.74, width, .08, SASH, .13)


def tower(m):
    # Edges in TOWER order: 3 faces 41st Street, 11 faces 42nd Street, 0 faces
    # the light court. 2, 4, 10 and 12 are cut corners. 7 is the east recess.
    bays = {0: 2, 3: 3, 11: 5}
    cuts = (2, 4, 10, 12)
    for i, wall in enumerate(m.walls(TOWER)):
        a, b = wall.a, wall.b
        dark = i in bays or i in cuts
        m.quad((*a, BASE), (*b, BASE), (*b, 113.5), (*a, 113.5), NAVY if dark else WHITE)
        m.quad((*a, 113.5), (*b, 113.5), (*b, TOP), (*a, TOP), FASCIA if dark else WHITE)
        if i in bays:
            facade(m, wall, i, bays[i])
        elif i in cuts:
            corner(m, wall, i)
        elif i == 7:
            # One narrow stack at the end of the corridor.
            for floor in range(FLOORS):
                on = occupied(i, 0, floor, 0)
                if on or m.detail:
                    wall.panel(wall.length/2, FIRST+floor*STOREY+.95, 1.5, 1.52,
                               ROOM if on else DARK, .06)

    # Roof edge. The plant court at the northwest sits below the main deck.
    inner = [(-17.85, -2.25), (-3.05, -2.25), (-3.05, -14.6), (-1.6, -15.95),
             (17.4, -15.95), (19.25, -14.4), (19.25, -8.1), (17.55, -6.5),
             (17.55, 5.8), (19.25, 7.7), (19.25, 14.3), (17.55, 15.45),
             (-16.65, 15.45), (-17.85, 14.55)]
    m.cap(TOWER, TOP, COPING, holes=[inner[::-1]])
    deck = [(-7, -2.25)] + inner[1:12] + [(-7, 15.45)]
    m.cap(deck, DECK, ROOF)
    for a, b in list(zip(deck, deck[1:])):
        m.quad((*b, DECK), (*a, DECK), (*a, TOP), (*b, TOP), COPING)
    pit = [(-17.85, -2.25), (-7.5, -2.25), (-7.5, 15.45), (-16.65, 15.45), (-17.85, 14.55)]
    m.cap(pit, PIT, "8f8475")
    for a, b in zip(pit, pit[1:]+pit[:1]):
        m.quad((*b, PIT), (*a, PIT), (*a, TOP), (*b, TOP), "a09789")
    m.quad((-7, -2.25, DECK), (-7, 15.45, DECK), (-7, 15.45, TOP), (-7, -2.25, TOP), COPING)
    m.quad((-7.5, -2.25, TOP), (-7, -2.25, TOP), (-7, 15.45, TOP), (-7.5, 15.45, TOP), COPING)


def fan(m, x, y, z, r):
    m.column(x, y, z, r, .32, metal("8e9292"), 12, cap="3b4043")
    if m.detail:
        for a in range(3):
            m.box(x, y, z+.34, r*1.7, .2, .05, metal("aeb2b1"), a*1.0472, bottom=False)


def roof(m):
    # Elevator house, open tank enclosure and wooden water tank
    m.box(1.9, -.55, DECK, 10.8, 12.7, 8.9, WHITE, top="9f9383", bottom=False)
    wall = "b7afa4"
    for x, y, w, d in ((11.25, 5.8, 7.9, .4), (11.25, -6.9, 7.9, .4), (15, -.55, .4, 12.3)):
        m.box(x, y, DECK, w, d, 8.9, wall, bottom=False)
    m.column(11.45, -3, DECK+1, 2.75, 8.6, "9a6f4f", 18, cap=False)
    m.column(11.45, -3, DECK+9.6, 2.9, 1.25, "b98c69", 18, upper=.1)
    # Three linked cooling units below the west parapet
    for i in range(3):
        y = 2.95+i*3.68
        m.box(-13.5, y, PIT+1.1, 4.3, 3.5, 5.4, metal("c5c7c3"), bottom=False)
        fan(m, -12.95, y, PIT+6.5, 1.25)
        if m.detail:
            m.box(-13.5, y, PIT+2, 4.36, 2.9, 1.9, "565c5e", top=False, bottom=False)
            m.beam((-15.4, y+.9, PIT+5.6), (-16.8, y+.9, PIT+5.6), .28, metal("d3d4d0"), 6)
    # Dark equipment strips along the south terrace
    if m.detail:
        for i in range(11):
            m.box(1.2+i*1.36+(i > 4)*.85, -11.4, DECK, .72, 3.4, .55, metal("4d4c49"), bottom=False)
        for x, y in ((-5.6, 14), (-5.8, 8.9), (0, 9.2), (6, 9.2), (12.6, 9.4), (16.5, 11)):
            m.column(x, y, DECK, .22, .95, metal("b9b6ae"), 6)
        for x, y in ((1.2, -.4), (2.6, -1.3), (1.9, -3.4), (3.4, -2.9)):
            m.box(x, y, DECK+8.9, .85, .7, .6, metal("c9c7c0"), bottom=False)
    # A raised condenser in the open light court
    for dx in (-1.4, 1.4):
        for dy in (-1.2, 1.2):
            m.box(-10.75+dx, -11.8+dy, BASE, .22, .22, 2.6, metal("8c8e8a"), bottom=False)
    m.box(-10.75, -11.8, BASE+2.6, 3.3, 2.8, 2.2, metal("bcbeb9"))
    fan(m, -10.75, -11.8, BASE+4.8, 1.05)


def glazing(m, wall, z, rows, count, side):
    """Bronze mirror glass in tall, narrow lights."""
    pitch = wall.length/count
    for j, (low, high) in enumerate(zip(rows, rows[1:])):
        for i in range(count):
            if occupied(side, i, j, 2) and not i % 2:
                wall.panel((i+.5)*pitch, low+.12, pitch-.14, high-low-.24, BRONZE_ROOM, .05)
    if m.detail:
        for i in range(count+1):
            wall.panel(min(max(i*pitch, .06), wall.length-.06), z, .11, rows[-1]-z, RIB, .09)
        for h in rows:
            wall.panel(wall.length/2, h-.06, wall.length, .16, RIB, .12)


def slope(m, edge, ridge):
    """One long lean-to of dark glass. Works for either street."""
    sign = 1 if edge > ridge else -1
    def p(x, t, lift=0):
        return (x, edge+(ridge-edge)*t+sign*lift*.65, EAVE+(RIDGE-EAVE)*t+lift*.75)
    def face(x0, x1, t0, t1, tint, lift):
        q = [p(x0, t0, lift), p(x1, t0, lift), p(x1, t1, lift), p(x0, t1, lift)]
        m.quad(*(q if sign < 0 else q[::-1]), tint)
    face(W, E, 0, 1, SLOPE, 0)
    if m.detail:
        for i in range(29):
            x = W+.06+(E-W-.12)*i/28
            face(x-.06, x+.06, 0, 1, RIB, .06)
        for t in (.02, .25, .5, .75, .98):
            face(W, E, t-.008, t+.008, RIB, .09)
    else:
        face(W, E, 0, .03, RIB, .06)


def base(m):
    soffit, lobby, shop = 5.2, 18.9, 21.9
    foot = -.8
    # East and west ends share the profile of both sloped roofs.
    for x, sign in ((E, 1), (W, -1)):
        def end(points):
            q = [(x, y, z) for y, z in points]
            if sign < 0:
                q = q[::-1]
            for a, b in zip(q[1:], q[2:]):
                m.tri(q[0], a, b, WHITE)
        back = lobby if sign > 0 else shop
        end([(S+1.8, foot), (back, foot), (back, soffit), (S+1.8, soffit)])
        end([(S, soffit), (N, soffit), (N, EAVE), (S, EAVE)])
        end([(SOUTH_RIDGE, EAVE), (NORTH_RIDGE, EAVE), (NORTH_RIDGE, BASE), (SOUTH_RIDGE, BASE)])
        end([(NORTH_RIDGE, EAVE), (N, EAVE), (NORTH_RIDGE, RIDGE)])
        end([(S, EAVE), (SOUTH_RIDGE, EAVE), (SOUTH_RIDGE, RIDGE)])

    # Mirror glass storeys over open sidewalk arcades
    m.quad((E, N, soffit), (W, N, soffit), (W, N, EAVE), (E, N, EAVE), BRONZE)
    m.quad((W, S, soffit), (E, S, soffit), (E, S, EAVE), (W, S, EAVE), BRONZE)
    glazing(m, m.wall((E, N), (W, N)), soffit, (soffit, 8.55, EAVE), 28, 21)
    glazing(m, m.wall((W, S), (E, S)), soffit, (soffit, 8.55, EAVE), 28, 22)
    slope(m, N, NORTH_RIDGE)
    slope(m, S, SOUTH_RIDGE)
    m.box((W+E)/2, 16.35, BASE, E-W, 1.1, RIDGE-BASE, WHITE, top=RIB, bottom=False)
    m.quad((E, SOUTH_RIDGE, BASE), (W, SOUTH_RIDGE, BASE),
           (W, SOUTH_RIDGE, RIDGE), (E, SOUTH_RIDGE, RIDGE), RIB)
    m.cap([(W, SOUTH_RIDGE), (E, SOUTH_RIDGE), (E, NORTH_RIDGE), (W, NORTH_RIDGE)], BASE, ROOF)

    # Soffits, facing down
    m.quad((W, lobby, soffit), (W, N, soffit), (E, N, soffit), (E, lobby, soffit), "9d8f7e")
    m.quad((W, S, soffit), (W, S+1.8, soffit), (E, S+1.8, soffit), (E, S, soffit), "9d8f7e")

    # A stone wall marks the drive, then the glass lobby and a shallower shop
    split = -4.6
    fronts = ((m.wall((E, lobby), (split, lobby)), 0, 12),
              (m.wall((split, shop), (W, shop)), 1, 7),
              (m.wall((W, S+1.8), (E, S+1.8)), 2, 18))
    m.quad((split, lobby, foot), (split, shop, foot), (split, shop, soffit), (split, lobby, soffit), DARK)
    for wall, k, count in fronts:
        wall.panel(wall.length/2, foot, wall.length, soffit-foot, glass("574a3c"), 0)
        pitch = wall.length/count
        for i in range(count):
            if k == 0 and i < 4:
                continue
            on = (k == 0 and i % 4 != 3) or (k == 1 and i % 3 == 1) or (k == 2 and i % 6 == 2)
            if on:
                wall.panel((i+.5)*pitch, .25, pitch-.3, 2.65, warm("b98a55"), .06)
            if m.detail:
                wall.panel((i+.5)*pitch, 3.35, pitch-.2, 1.4, DARK, .06)
                wall.panel(i*pitch+.06, foot, .12, soffit-foot, STEEL, .11)
        if m.detail:
            wall.panel(wall.length/2, 2.95, wall.length, .32, STEEL, .14)
            wall.panel(wall.length/2, 4.8, wall.length, .32, STEEL, .14)
    m.box(E-4, lobby+.18, foot, 7.4, .3, 5.3, STONE, bottom=False)
    if m.detail:
        for j in range(9):
            m.box(E-4, lobby+.36, .2+j*.48, 7.1, .1, .06, "655b51", bottom=False)

    # Brushed steel columns under the overhang
    for x in (14.4, 10.9, 4.3, -1, -6.4, -11.8, -17):
        m.column(x, 23.35, foot, .52, soffit-foot, STEEL, 14 if m.detail else 8, cap=False)
    for i in range(7):
        m.column(W+1.6+i*5.9, S+.8, foot, .45, soffit-foot, STEEL, 12 if m.detail else 6, cap=False)

    # Entrance canopy, with a clear glass sheet over a blank steel fascia
    m.box(7.6, 26, 4.35, 4.6, 4.7, .75, metal("8d8983"))
    m.box(7.6, 26, 5.45, 5.6, 5.4, .1, glass("8fb0aa"))
    if m.detail:
        m.quad((5.6, 24, 4.33), (5.6, 28, 4.33), (9.6, 28, 4.33), (9.6, 24, 4.33), warm("ffdca8"))
        for x in (6.1, 9.1):
            m.beam((x, 28, 5.5), (x, N+.1, 8.5), .07, STEEL, 5)
        for x, tint in ((12.4, "8aa5b8"), (3.9, "c8c3b8"), (1.4, "6f8da2")):
            m.beam((x, N, 6.6), (x, N+4.6, 10.4), .065, STEEL, 5)
            # Plain cloth hanging from the outer end of the pole
            a, b = (x, N+3, 9.08), (x, N+4.45, 10.28)
            c, d = (x+.1, N+4.05, 7.9), (x+.1, N+3.15, 7.45)
            m.quad(a, b, c, d, tint)
            m.quad(d, c, b, a, tint)
        for x in (16, 7.6, 1.8, -9):
            m.light(x, 22.3 if x > -5 else 23, 4.7, 5.5, "ffc98a")


def build(m):
    base(m)
    tower(m)
    roof(m)
