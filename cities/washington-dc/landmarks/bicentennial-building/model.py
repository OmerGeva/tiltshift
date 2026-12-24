"""Ten brick storeys over an E Street arcade, with a large rooftop plant house."""
from art import brick, glass, metal, pavers, warm

PLACE = dict(
    name='Bicentennial Building',
    at=[-77.020517, 38.8958157],
    angle=0,
    group='building',
    order=99,
    detail=58,
    replace=[[0, 0, 4, 4]],
    view=[2, 2, 17, 17.9, 54, 218],
)

red = brick("a0664f")
rib = brick("ab7059")
shade = brick("85523f")
cast = "cdb8a2"
gravel = "bba78e"
soffit = "b9aa98"
dark = glass("37434a")
shop = glass("475960")
room = warm("5f5a50")
frame = metal("4a4440")
steel = metal("a9b3b5")

W, E, S, N, INNER, WING = -33.2, 37.8, -28.4, 22.1, -16.6, -4.8
VOID, FLOOR, STOREY, ROOF = 4.1, 4.75, 3.38, 35.77
ARCADE = N-4.0
BAY = (E-W)/11
CORBEL = FLOOR+8*STOREY
RECESS = .9


def down(m, x1, y1, x2, y2, z, tint):
    m.quad((x1,y1,z), (x1,y2,z), (x2,y2,z), (x2,y1,z), tint)


def up(m, x1, y1, x2, y2, z, tint):
    m.quad((x1,y1,z), (x2,y1,z), (x2,y2,z), (x1,y2,z), tint)


def pier(w, s, z, width, depth, h, tint, out=0):
    """Three exposed faces of a masonry strip that dies into a course above."""
    a, b = s-width/2, s+width/2
    for p, q in (((a,out),(a,out+depth)), ((a,out+depth),(b,out+depth)), ((b,out+depth),(b,out))):
        w.model.quad(w.pt(p[0],z,p[1]), w.pt(q[0],z,q[1]),
                     w.pt(q[0],z+h,q[1]), w.pt(p[0],z+h,p[1]), tint)


def opening(m, w, s, j, side, k, width=.95, out=.035):
    """One vertical sash. The same few rooms stay lit at every scale."""
    z = FLOOR+j*STOREY+.85
    seed = (side*131+j*37+k*61+j*k*17) % 101
    w.panel(s, z, width, 1.76, room if seed < 7 else dark, out)
    if m.detail:
        w.panel(s, z+1.76, width, .16, cast, out+.02)
        w.panel(s, z-.24, width, .24, cast, out+.02)


def body(m):
    # A deep brick beam carries the upper floors across the open arcade.
    full = [(W,S), (WING,S), (WING,INNER), (E,INNER), (E,N), (W,N)]
    m.prism(full, VOID, FLOOR, red, cap=False)
    notches = [(W+BAY, W+2*BAY), (E-2*BAY, E-BAY)]
    (a,b), (c,d) = notches
    back = N-RECESS
    plan = full[:5]+[(d,N),(d,back),(c,back),(c,N),(b,N),(b,back),(a,back),(a,N),(W,N)]
    m.prism(plan, FLOOR, CORBEL, red, cap=False)
    m.prism(full, CORBEL, ROOF, red, cap=gravel)
    for u, v in notches:
        up(m, u, back, v, N, FLOOR, cast)
        down(m, u, back, v, N, CORBEL, shade)
    down(m, W, ARCADE, E, N, VOID, soffit)

    # Three windows in every structural bay. Two E Street bays are bunched.
    faces = m.walls(full)
    for side, count, ribs in ((0,4,False), (1,2,False), (3,6,True), (4,11,True), (5,8,False)):
        w = faces[side]
        step = w.length/count
        for b in range(count):
            tight = side == 4 and b in (1, 9)
            for i in range(3):
                pitch = 1.42 if tight else step/3
                s = step*(b+.5)+(i-1)*pitch
                k = 3*b+i
                for j in range(9):
                    inset = -RECESS if tight and j < 8 else 0
                    opening(m, w, s, j, side, k, out=inset+.035)
                if ribs and m.detail and not tight:
                    for t in (-.72, .72):
                        pier(w, s+t, FLOOR+6*STOREY, .2, .2, 2*STOREY, rib)
            if tight:
                for i in range(4):
                    pier(w, step*(b+.5)+(i-1.5)*1.42, FLOOR, .3, RECESS-.12,
                         CORBEL-FLOOR, rib, -RECESS)
        if side != 1:
            c = w.length/2
            w.box(c, CORBEL-.1, w.length+.44, .24, .36, rib, .12)
            if m.detail:
                w.panel(c, ROOF-.62, w.length, .62, shade, .03)


def street(m):
    # Shopfronts sit back on E Street and meet the pavement on Sixth.
    base = [(W,S), (WING,S), (WING,INNER), (E,INNER), (E,ARCADE), (W,ARCADE)]
    m.prism(base, -3, VOID, red, cap=False)
    with m.drape():
        up(m, W, ARCADE, E, N, .3, pavers("cdbfae"))
    walls = m.walls(base)
    north, east = walls[4], walls[3]
    for i in range(12):
        x = W+.62 if i == 0 else E-.62 if i == 11 else W+i*BAY
        m.box(x, N-.55, -3, 1.2, 1.1, VOID+3, red, top=False, bottom=False)
    for i in range(11):
        s = (i+.5)*BAY
        north.panel(s, .15, BAY-.75, 3.35, room if i in (3, 7) else shop, .05)
        if m.detail:
            for t in (-.25, 0, .25):
                north.panel(s+t*(BAY-.75), .15, .09, 3.35, frame, .09)
            north.panel(s, 2.55, BAY-.75, .1, frame, .11)
        if i % 3 == 1:
            m.light(W+(i+.5)*BAY, N-2, 3.7, 6, "ffd2a0")
    step = (N-INNER)/6
    for i in range(5):
        s = (i+.5)*step
        east.panel(s, .3, step-1.25, 3.35, shop, .05)
        if m.detail:
            for t in (-.5, -.17, .17, .5):
                east.panel(s+t*(step-1.35), .3, .1, 3.35, frame, .09)
            east.panel(s, 2.75, step-1.25, .1, frame, .11)
    if m.detail:
        for s in (6.2, 13.1, 20.0):
            walls[0].panel(s, 0, 4.2, 3.35, metal("776f67"), .05)


def roof(m):
    # A low coping traces the gravel roof. The plant house fills the centre.
    ring = [(W,S), (WING,S), (WING,INNER), (E,INNER), (E,N), (W,N)]
    if m.detail:
        for w in m.walls(ring):
            w.box(w.length/2, ROOF, w.length, .3, .16, shade, -.15)
    m.box(1.8, -.8, ROOF, 45.2, 19.6, 5.85, red, top=gravel, bottom=False)
    # Two double-fan cooling cells and the bent, rust-brown exhaust duct.
    m.box(-12, -13.6, ROOF+.4, 12.4, 5, 3.4, metal("7f8e92"), top="59656a")
    m.box(8.3, -12.9, ROOF+.5, 6.4, 2.5, 1.7, metal("8c5042"))
    duct = [(11.5,-15.7), (17.5,-15.7), (17.5,-12.8), (16.1,-10.8), (11.5,-10.8)]
    m.prism(duct, ROOF+.4, ROOF+3.1, metal("7b4539"))
    m.box(-14.6, -19, ROOF+1.5, 7.2, 3, .8, metal("515a5f"))
    if not m.detail:
        return
    for x in (-16.7, -13.7, -10.4, -7.4):
        m.column(x, -13.7, ROOF+3.8, 1.23, .3, "c9d0cf", 14, cap="343d41")
        for angle in (.4, 1.97):
            m.box(x, -13.7, ROOF+4.11, 2.15, .3, .05, "dde2df", angle, bottom=False)
    for x in (-15.4, -8.8):
        m.beam((x-2,-11,ROOF+4), (x+2,-11,ROOF+4), .16, steel, 5)
    for x in (-17.8, -11.4):
        for y in (-20.2, -17.8):
            m.box(x, y, ROOF, .2, .2, 1.5, steel, top=False, bottom=False)
    # A light steel frame stands beside the south-west screen.
    for x in (-25.1, -22.3, -19.5):
        m.beam((x,-24.4,ROOF+.7), (x,-21.9,ROOF+.7), .1, frame, 4)
    for y in (-24.4, -21.9):
        m.beam((-25.1,y,ROOF+.7), (-19.5,y,ROOF+.7), .1, frame, 4)
        for x in (-25.1, -19.5):
            m.beam((x,y,ROOF), (x,y,ROOF+.7), .1, frame, 4)
    # Paired hatches, white ventilators and regularly spaced perimeter anchors.
    for x in (-23.2, 27.7):
        m.box(x, 13.4, ROOF, 2.1, 1.7, .35, steel, top="b8c8cd", bottom=False)
        m.box(x, 10.9, ROOF, 2.1, 1.0, .3, steel, top="b8c8cd", bottom=False)
    top = ROOF+5.85
    m.box(0, .4, top, 1.5, 1.8, .22, steel, top="a9b9bf", bottom=False)
    for x, y, z, r in ((5.6,.8,top,.75), (5.3,17.3,ROOF,.5), (-2.4,10.6,ROOF,.42),
                       (19.4,10.6,ROOF,.42), (-22.3,1.5,ROOF,.45), (-22,-17.3,ROOF,.45),
                       (18.3,-11.6,ROOF,.45)):
        m.column(x, y, z, r*.7, .4, "d7d8d1", 8, cap=False)
        m.column(x, y, z+.4, r, .28, "e5e5de", 8, r*.35)
    for i, w in enumerate(m.walls(ring)):
        if i in (1, 2):
            continue
        n = round(w.length/BAY)
        for j in range(n):
            m.box(*w.xy((j+.5)*w.length/n, -1.05), ROOF, .5, .5, .16, "60483e", bottom=False)


def build(m):
    body(m)
    street(m)
    roof(m)
