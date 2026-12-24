"""Guest tower, billboard blade and flared rooftop screens on West 47th."""
from art import display, glass, lit, metal, rectangle, warm

PLACE = dict(name="W New York – Times Square", at=[-73.98559129, 40.75937747],
             angle=-29.25, group="tower", detail=88, replace=[[-1.4, 1, 7, 7]],
             anchor=[-6, -8, 173], view=[0, 0, 88, 17.35, 54, -127])

PIER = "d1bfaa"
STEEL = metal("585969")
TRIM = metal("d8d8ce")
BLUE = glass("54799b")
ROOM = warm("7691a6")


def rooms(m, wall, side, count, start):
    pitch = wall.length / count
    for bay in range(count):
        s = pitch * (bay + .5)
        if m.detail:
            wall.panel(s, start, pitch * .72, 152-start, "a89f99", .055)
            wall.box(s-pitch*.43, start, .24, .23, 152-start, PIER, .12)
        for floor in range(45):
            z = 20.1 + floor * 2.93
            if z < start:
                continue
            key = floor*37 + bay*89 + side*73 + floor*bay*11
            occupied = (key*key + 17*key + floor*13) % 101 < 19
            if not m.detail and not occupied:
                continue
            wall.panel(s, z, pitch*.65, 1.94, ROOM if occupied else BLUE, .11)
            if m.detail:
                wall.panel(s, z+1.72, pitch*.65, .22, STEEL, .16)
                wall.panel(s, z, .085, 1.72, TRIM, .16)
        if not m.detail:
            wall.panel(s, start, pitch*.65, 152-start, BLUE, .05)


def crown(m):
    ring = rectangle(-5.55, -9.1, 12.3, 14.8)
    m.prism(ring, 153, 163.7, STEEL)
    for w in m.walls(ring):
        for i in range(6):
            w.box((i+.5)*w.length/6, 153, .98, .42, 9.9, TRIM, .2)
        mid = w.length/2
        w.box(mid, 159, w.length+.8, .83, .48, STEEL, .62)
        # The advertising panels lean out beyond the mechanical enclosure.
        def corner(sign, top, inset=0):
            return w.pt(mid+sign*(mid-.45+top*1.45), 160+top*11, 1+top*2-inset)
        a, b, c, d = corner(-1,0), corner(1,0), corner(1,1), corner(-1,1)
        m.quad(a,b,c,d,display("554394"))
        front = (a, b, c, d)
        back = [corner(sign, top, .25) for sign, top in
                ((-1,0), (1,0), (1,1), (-1,1))]
        m.quad(*reversed(back), STEEL)
        for i in range(4):
            m.quad(front[i-1], back[i-1], back[i], front[i], STEEL)
        m.beam(d,c,.18,lit("b5ddff"),4)
        for sign in (-1,1):
            m.beam(corner(sign,0),corner(sign,1),.2,TRIM,4)
            if m.detail:
                p = w.pt(mid+sign*(mid+.45), 163.65, .18)
                m.beam(p,corner(sign,1),.14,STEEL,4)
                m.beam(p,corner(sign,0),.14,STEEL,4)


def board(m, w, base, height, tint):
    s = w.length/2
    w.box(s, base, w.length, .52, height, STEEL, .29)
    w.panel(s, base+.32, w.length-.64, height-.64, display(tint), .62)
    if m.detail:
        for z in (base, base+height-.14):
            w.box(s, z, w.length, .3, .14, TRIM, .64)
        for i in range(4):
            w.box((i+.5)*s/2, base+height, .65, .9, .23, STEEL, .57)


def build(m):
    # Survey tiers share the same block axes. Broadway cuts across the east end.
    lot = [(-19.2,-16.55),(8.3,-16.55),(8.3,.65),(26.75,.65),
           (23.5,13.5),(-19.2,13.5)]
    m.prism(lot, 0, 15, STEEL)
    m.prism([(-19.2,-16.55),(3.8,-16.55),(3.8,.65),(26.75,.65),
             (23.5,13.5),(-19.2,13.5)], 15, 19.1, "858390")
    m.box(.95, 6.85, 19.1, 40.3, 9.1, 18.3, PIER, top="87868a")
    tower = rectangle(-7.7,-7.175,23,18.75)
    m.prism(tower,19.1,153,PIER,cap="989493")
    for side,w in enumerate(m.walls(tower)):
        rooms(m,w,side,7 if side%2 == 0 else 6,38 if side==2 else 19.2)
    m.box(-7.7,-7.175,152.25,23.42,19.17,.56,TRIM,bottom=False)
    crown(m)

    blade = [(3.8,.65),(21.9,.65),(21.1,5.45),(3.8,5.45)]
    m.prism(blade,19.1,90,STEEL)
    m.prism([(21.8,1.55),(25.7,1.7),(25.35,3.55),(21.4,3.65)],19.1,86.5,STEEL)
    board(m,m.wall(blade[0],blade[1]),21,68,"77598e")
    board(m,m.wall(blade[2],blade[3]),38,51,"374574")
    board(m,m.wall((25.7,1.7),(25.35,3.55)),20,66,"40b5de")
    board(m,m.wall((21.1,5.45),(21.1,11.4)),19.3,18,"df597a")
    board(m,m.wall(lot[3],lot[4]),5,13.9,"507eb9")
    board(m,m.wall((23.45,13.5),(8,13.5)),5,14,"bf547b")
    board(m,m.wall((21.1,11.4),(6,11.4)),19.4,17.8,"654988")
    board(m,m.wall((8.3,.65),(26.7,.65)),5,13.9,"cb674d")
    for i in range(6):
        m.box(23.55,2.58,22+i*12,4.1,2.3,.27,TRIM)
    # Glazed entrance and folded pale-blue fins facing 47th Street.
    lobby = m.wall((8,13.5),(-19.2,13.5))
    for i in range(14):
        s = (i+.5)*lobby.length/14
        lobby.panel(s,.15,1.8,4.6, ROOM if i in (6,7,8) else BLUE,.09)
        lobby.panel(s,5,1.96,14,metal(("aac5d2","94b1c5","ccdade")[i%3]),.13)
        if m.detail:
            lobby.box(s,8+i%4,.18,.55,10-i%4,TRIM,.34)
    lobby.box(14,4.55,11,3.5,.49,lit("ffdfac"),1.7)
    upper = m.wall((6,11.4),(-19.2,11.4))
    for i in range(8):
        upper.panel(1.6+i*3.15,20,2.13,16.5,BLUE,.08)
    if m.detail:
        for i in range(5):
            upper.panel(12.6,22.6+i*3,25.2,.6,PIER,.16)
        m.light(-6,15,4,7,"ffc883")
