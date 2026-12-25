"""325 Lexington Avenue, a blue glass slab leaning over its northern neighbor."""
from art import clear_glass, glass, glow, metal, rectangle, warm, window

PLACE = dict(name="325 Lexington Avenue", at=[-73.9773587, 40.7492068],
             angle=-29.53, group="tower", detail=60, replace=[[0, 0, 6, 6]],
             view=[0, 0, 62, 18.15, 52, 150], anchor=[1.6, .3, 119.8])

# Local -x faces Lexington, +y is uptown. City footprint corners, metres.
WEST, FRONT, EAST = -12.24, -9.07, 11.64
SOUTH, PARTY, NORTH = -8.51, 5.89, 9.05
LOBBY, TERRACE, PENT, ROOF, TOP = 6.5, 28.7, 110.7, 115.5, 119.8
LEVELS = 21
FLOOR = (PENT-TERRACE)/LEVELS

PANE = glass("33749f")
PALE = glass("4f88ab")
DEEP = glass("27608a")
DARK = glass("26343d")
SLAB = metal("a9c6d2")
MULLION = metal("315a75")
PANEL = metal("7f878a")
JOINT = metal("697174")
TRIM = metal("b4bbbb")
SCREEN = metal("a3aaae")
SOFFIT = metal("4b5357")
DECK = "b7afa1"
WOOD = "a9754a"
COPPER = metal("b67a56")
RAIL = clear_glass("9cc7d3")
GREEN = "66804f"
ROOMS = [warm("4c7c98"), window("3f7ba3"), warm("5b7f90")]


def rect(x0, y0, x1, y1):
    return rectangle((x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0)


def block(m, x0, y0, x1, y1, z, h, tint, **more):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, h, tint, **more)


def curtainwall(m, ring, z, floors, step, first):
    """Slab lines own the rhythm. Paired bays light as separate rooms."""
    for face, wall in enumerate(m.walls(ring)):
        rooms = max(1, round(wall.length/2.95))
        bay = wall.length/rooms/2
        for f in range(floors):
            base = z+f*step
            level = first+f
            wall.panel(wall.length/2, base+step-.42, wall.length+.2, .42, SLAB, .1)
            for r in range(rooms):
                seed = (level*97+r*61+face*37+level*r*17+r*r*29+level*level*7) % 101
                mid = (2*r+1)*bay
                # The elevator core interrupts the south elevation.
                if face == 0 and rooms == 7 and r == 3:
                    continue
                if seed < 17:
                    # One occupied room can be a single bay or a pair.
                    single = seed % 3 != 0
                    wall.panel(mid-(bay/2 if single else 0), base+.14,
                               (1 if single else 2)*bay-.16, step-.7,
                               ROOMS[seed % len(ROOMS)], .05)
                elif m.detail and seed > 62:
                    wall.panel(mid+(bay/2 if seed % 2 else 0), base+.1,
                               (1 if seed % 2 else 2)*bay-.12, step-.6,
                               PALE if seed > 84 else DEEP, .04)
            if m.detail:
                wall.panel(wall.length/2, base+.86, wall.length, .07, MULLION, .07)
        if face == 0 and rooms == 7:
            wall.panel(7*bay, z, 2*bay, floors*step, PANEL, .06)
        if m.detail:
            for j in range(1, rooms*2):
                wall.panel(j*bay, z, .085, floors*step, MULLION, .085)
        for s in (.05, wall.length-.05):
            wall.panel(s, z, .16, floors*step, SLAB, .11)


def railing(m, a, b, z, posts=6):
    wall = m.wall(a, b)
    wall.panel(wall.length/2, z, wall.length, 1.02, RAIL, 0)
    wall.box(wall.length/2, z+1.02, wall.length, .09, .08, TRIM)
    if m.detail:
        for i in range(posts+1):
            wall.box(.05+(wall.length-.1)*i/posts, z, .07, .07, 1.02, TRIM)


def planter(m, x, y, z, w, d):
    m.box(x, y, z, w, d, .55, SOFFIT, bottom=False)
    m.box(x, y, z+.55, w*.86, d*.86, .55, GREEN, bottom=False)


def base(m):
    # The lobby sits behind the face of the metal-clad street volume.
    block(m, WEST+1.25, SOUTH, EAST, PARTY, -1.2, LOBBY+1.2, PANEL, top=False, bottom=False)
    block(m, WEST, SOUTH, EAST, PARTY, LOBBY, TERRACE-LOBBY, PANEL, top=DECK)
    front = m.wall((WEST, PARTY), (WEST, SOUTH))
    step = (TERRACE-LOBBY)/6
    if m.detail:
        for k in range(1, 24):
            front.panel(front.length/2, LOBBY+k*(TERRACE-LOBBY)/24, front.length, .05, JOINT, .025)
    for col, (s, width, panes) in enumerate([(1.95, 2.45, 2), (7.15, 3.55, 3), (12.45, 2.45, 2)]):
        front.panel(s, LOBBY+.3, width+.24, TERRACE-LOBBY-.75, TRIM, .05)
        for f in range(6):
            z = LOBBY+f*step+.45
            lit = (f, col) in {(0, 1), (2, 0), (3, 2), (5, 1)}
            front.panel(s, z, width, step-.52, DARK, .08)
            if lit:
                front.panel(s-width/2+width/panes/2, z+.04, width/panes-.08, step-.6,
                            warm("54636a"), .1)
            if m.detail:
                front.panel(s, z+.68, width, .07, JOINT, .12)
                for j in range(1, panes):
                    front.panel(s-width/2+width*j/panes, z, .08, step-.52, JOINT, .125)
    # Street level: shop to the north, timber entry below a hung canopy south.
    shop = m.wall((WEST+1.25, PARTY), (WEST+1.25, SOUTH))
    shop.panel(3.65, .25, 6.5, 4.5, glass("3f7479"), .05)
    shop.panel(2.05, .4, 1.9, 4.1, warm("6d8f8e"), .09)
    shop.panel(8.45, .25, 1.75, 4.5, DARK, .05)
    shop.panel(11.1, .1, 2.5, 3.2, WOOD, .06)
    shop.panel(11.1, 3.4, 2.5, 1.2, warm("8f7a60"), .06)
    shop.panel(shop.length/2, 4.85, shop.length, 1.65, TRIM, .04)
    for y in (PARTY-.19, SOUTH+.19):
        m.box(WEST+.62, y, -1.2, 1.24, .38, LOBBY+1.2, TRIM, top=False, bottom=False)
    m.column(WEST+.55, -1.35, -1.2, .34, LOBBY+1.2, COPPER, 12 if m.detail else 6, cap=False)
    m.box(WEST-.55, -5.35, 4.55, 3.6, 5.3, .26, TRIM, top=SCREEN)
    if m.detail:
        for s in (.45, 2.05, 3.65, 5.25, 6.85):
            shop.box(s, .1, .1, .14, 4.7, TRIM, .08)
        for s in (10.55, 11.65):
            shop.panel(s, .55, .62, 2.4, warm("6c5a46"), .1)
        for y in (-7.5, -3.2):
            m.beam((WEST-1.9, y, 4.8), (WEST, y, LOBBY+.6), .045, SOFFIT, 4)
        m.box(WEST-.55, -5.35, 4.5, 2.8, 4.4, .05, WOOD)
        m.light(WEST-.6, -5.35, 4.2, 6, "ffd3a0")
    # Lot-line and garden elevations.
    rear = m.wall((EAST, SOUTH), (EAST, PARTY))
    for f in range(6):
        z = LOBBY+f*step+.75
        for r in range(4):
            lit = (f*5+r*3) % 11 == 0
            rear.panel((r+.5)*rear.length/4, z, 2.5, step-1.1, ROOMS[r % 3] if lit else DARK, .06)
    # Second-tier terrace over Lexington.
    railing(m, (WEST+.1, PARTY-.1), (WEST+.1, SOUTH+.1), TERRACE+.02, 9)
    railing(m, (FRONT, PARTY-.1), (WEST+.1, PARTY-.1), TERRACE+.02, 2)
    railing(m, (WEST+.1, SOUTH+.1), (FRONT, SOUTH+.1), TERRACE+.02, 2)
    for y in (4.2, -6.9):
        planter(m, WEST+.72, y, TERRACE, .75, 2.1)


def crown(m):
    inner = -5.35       # recessed penthouse glass
    split = -1.05       # open corner uptown, roofed loggia downtown
    block(m, FRONT, SOUTH, EAST, NORTH, PENT-.02, .1, DECK, bottom=False)
    room = rect(inner, SOUTH, EAST, NORTH)
    m.prism(room, PENT+.08, ROOF, PANE, cap=DECK)
    curtainwall(m, room, PENT+.08, 1, ROOF-PENT-.08, 29)
    # Thin roof over the downtown loggia, carried on two round columns.
    block(m, FRONT, SOUTH, inner, split, ROOF-.6, .6, SOFFIT, top=SCREEN)
    edge = m.wall((FRONT, split), (FRONT, SOUTH))
    edge.panel(edge.length/2, ROOF-.42, edge.length, .42, SLAB, .1)
    for y in (split-2.0, SOUTH+.7):
        m.column(FRONT+.85, y, PENT+.08, .3, ROOF-PENT-.68, "d8d9d4", 12 if m.detail else 6, cap=False)
    block(m, FRONT+.1, SOUTH, inner, SOUTH+.2, PENT+.08, ROOF-PENT-.68, PANE, top=False, bottom=False)
    railing(m, (FRONT+.08, NORTH-.08), (FRONT+.08, SOUTH+.08), PENT+.08, 11)
    railing(m, (inner, NORTH-.08), (FRONT+.08, NORTH-.08), PENT+.08, 3)
    # Open-topped equipment court behind tall metal panels.
    x0, x1, y0, y1 = -2.35, 5.65, SOUTH+.55, NORTH-.65
    height = TOP-ROOF
    for a, b, c, d in [(x0, y0, x1, y0+.22), (x0, y1-.22, x1, y1),
                       (x0, y0+.22, x0+.22, y1-.22), (x1-.22, y0+.22, x1, y1-.22)]:
        block(m, a, b, c, d, ROOF, height, SCREEN, top=TRIM, bottom=False)
    block(m, x0+.22, y0+.22, x1-.22, y1-.22, ROOF+.02, .06, "4d5356", bottom=False)
    block(m, x0+.22, -2.6, x1-.22, -2.4, ROOF+.08, 2.7, SCREEN, bottom=False)
    sides = 16 if m.detail else 8
    m.column(.35, .35, ROOF+.08, 1.75, 2.9, "a08566", sides, cap=False)
    m.column(.35, .35, ROOF+2.98, 1.85, .75, "b59c7e", sides, upper=.12)
    m.box(2.5, 5.0, ROOF+.08, 2.9, 2.9, 2.7, TRIM, bottom=False)
    m.column(2.5, 5.0, ROOF+2.78, 1.1, .5, SCREEN, sides, cap=SOFFIT)
    for x, y, w, d, h in [(-.4, -5.4, 1.7, 2.6, 1.8), (3.4, -5.9, 2.3, 2.2, 1.6), (4.2, .2, 1.4, 2.6, 1.9)]:
        m.box(x, y, ROOF+.08, w, d, h, SCREEN, bottom=False)
    if m.detail:
        m.beam((4.2, 1.2, ROOF+2.3), (-.6, -6.1, ROOF+2.95), .17, TRIM, 6)
        for wall in m.walls(rect(x0, y0, x1, y1)):
            for k in range(1, 5):
                wall.panel(wall.length/2, ROOF+k*height/5, wall.length, .05, JOINT, .03)
        # Slim accent lines on the wall beside the shared roof deck.
        court = m.wall((x1, y0), (x1, y1))
        for k, (s, width) in enumerate([(4.4, 6.2), (8.6, 7.4), (6.0, 8.0)]):
            court.panel(s, ROOF+.8+k*height/5, width, .05, glow("e8e2d2"), .06)
    # Shared roof deck, looking toward the river.
    railing(m, (x1, SOUTH+.1), (EAST-.1, SOUTH+.1), ROOF+.02, 4)
    railing(m, (EAST-.1, SOUTH+.1), (EAST-.1, NORTH-.1), ROOF+.02, 11)
    railing(m, (EAST-.1, NORTH-.1), (x1, NORTH-.1), ROOF+.02, 4)
    for y, d in ((-2.6, 2.4), (2.2, 2.4), (6.6, 2.6)):
        planter(m, EAST-.65, y, ROOF, .65, d)
    planter(m, 7.6, -1.9, ROOF, 2.4, .6)
    if m.detail:
        for i in range(4):
            y = -7.35+i*1.25
            m.box(8.1, y, ROOF+.22, 1.75, .62, .13, "e4e2da")
            m.box(7.2, y, ROOF+.22, .14, .62, .62, "e4e2da", bottom=False)
        for x, y, w, d in [(7.0, 1.0, .8, 2.8), (9.4, .2, 2.1, .8), (7.3, 6.9, 2.4, .8), (9.6, 5.0, .8, 1.8)]:
            m.box(x, y, ROOF, w, d, .45, "666d70", bottom=False)
        m.box(8.6, 2.0, ROOF, 1.2, 1.2, .38, "85796b", bottom=False)
        m.column(8.0, 4.7, ROOF, .6, .7, "85796b", 10)


def build(m):
    base(m)
    # Tower and its shallow cantilever over the row house to the north.
    under = TERRACE-1.1
    block(m, FRONT, PARTY, EAST, NORTH, under, 1.1, SOFFIT, top=False)
    shaft = rect(FRONT, SOUTH, EAST, NORTH)
    m.prism(shaft, TERRACE, PENT, PANE, cap=False)
    curtainwall(m, shaft, TERRACE, LEVELS, FLOOR, 8)
    crown(m)
