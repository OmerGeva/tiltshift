"""Baccarat on West 53rd. The street runs along the local north face."""
from art import glass, metal, warm, window

PLACE = dict(name="Baccarat Hotel & Residences", at=[-73.97734688, 40.76082616],
             group="tower", angle=-29, replace=[[0, 0, 8, 8]], detail=78,
             anchor=[-.5, -1.75, 185.4], view=[0, 0, 97, 17.45, 57, -127])

BLACK = metal("222731")
EDGE = metal("9eafb8")
BLUE = glass("526d85")
PANES = [glass(c) for c in ("56748c", "7091a6", "506982", "648198")]
ROOMS = [window("8394a0"), warm("8c9aa0"), warm("738697")]


def glazing(m, wall, bottom, top, rows, bays, seed):
    width = wall.length
    pitch = (top-bottom)/rows
    bay = width/bays
    wall.panel(width/2, bottom, width, top-bottom, BLUE, .06)
    for i in range(rows):
        z = bottom+i*pitch
        wall.panel(width/2, z, width, .31, metal("354757"), .16)
        if m.detail:
            wall.panel(width/2, z+.31, width, .09, EDGE, .16)
        for j in range(bays):
            k = (seed + 71*i + 137*j + 31*i*j + 17*j*j + 19*i*i) % 251
            if k < 48 or m.detail:
                tint = ROOMS[k % 3] if k < 48 else PANES[(k//7) % 4]
                wall.panel((j+.5)*bay, z+.43, bay-.13, pitch-.49, tint, .13)
    for j in range(1, bays):
        wall.panel(j*bay, bottom, .09, top-bottom, EDGE, .22)
        if m.detail:
            wall.panel((j-.5)*bay, bottom, .055, top-bottom, metal("405363"), .22)


def endwall(m, wall, base, top, rows, seed):
    # Alternating inclined sheets form a shallow folded metal skin.
    n = 16 if m.detail else 8
    for i in range(n):
        a, b = i*wall.length/n, (i+1)*wall.length/n
        mid = (a+b)/2
        for u, v, d, e, paint in [(a, mid, .02, .18, metal("353c48")),
                                   (mid, b, .18, .02, BLACK)]:
            m.quad(wall.pt(u, base, d), wall.pt(v, base, e),
                   wall.pt(v, top, e), wall.pt(u, top, d), paint)
    for i in range(rows):
        z = base + i*(top-base)/rows
        for j in range(3):
            s = wall.length/2 + (j-1)*3.15
            if m.detail:
                wall.panel(s, z+.44, 1.95, 2.86, metal("111925"), .23)
            pane = warm("617586") if (i*7+j*3+seed+i*j) % 17 < 2 else glass("465d71")
            wall.panel(s, z+.6, 1.64, 2.55, pane, .29)


def build(m):
    # Lower wings and library entrance on the east.
    m.box(21.3, -2.55, 0, 11.2, 17.7, 16, BLACK, top=EDGE)
    m.box(21.3, 9.45, 0, 11.2, 6.3, 9.3, metal("cad4d6"))
    glazing(m, m.wall((26.9, 12.6), (15.7, 12.6)), .2, 8.7, 1, 5, 72)
    m.box(2.05, -14.05, 0, 17.5, 5.3, 17.5, metal("58606a"))
    m.box(-9, -14.05, 0, 4.4, 5.3, 53, BLACK)
    m.box(-4.9, -.7, 0, 41.2, 21.4, 53, BLACK, top=metal("798590"))
    glazing(m, m.wall((15.7, 10), (-25.5, 10)), 9.3, 46.2, 9, 16, 57)
    glazing(m, m.wall((-25.5, -11.4), (15.7, -11.4)), 18, 49, 8, 16, 93)
    endwall(m, m.wall((-25.5, 10), (-25.5, -11.4)), 9, 46, 9, 3)
    for x, w, depth, h in [(-20.85, 9.3, 2.5, 9), (-7.7, 12.4, 3.5, 7.8),
                            (6.15, 3.7, 3.6, 7.8), (13.5, 4.4, 2.6, 9.3)]:
        m.box(x, 10+depth/2, 0, w, depth, h, glass("97b4bc"), top=EDGE)
        if m.detail:
            for i in range(int(w*2)):
                m.box(x-w/2+.25+i*.5, 10+depth, 0, .09, .32, h, EDGE)
    m.box(1.4, 10.1, .1, 5.4, .4, 6, warm("827461"))
    for x in (-1.1, 3.9):
        m.box(x, 12, 0, .32, 4, 6.3, BLACK)
    m.box(1.4, 13.3, 6, 5.4, 6.6, .45, BLACK)
    m.box(1.4, 13, .08, 3, 5.8, .1, "8e2635")
    if m.detail:
        m.light(1.4, 13, 5.7, 7, "ffba79", False)
        for i in range(12):
            m.box(-4.9, 10.08, 46.65+i*.49, 40.6, .25, .13, metal("586571"))
        for x in (-23, -20, -18):
            m.box(x, 0, 53, 1.7, 6, 1.4, EDGE)

    # Slab, projecting service core and open parapet around the roof plant.
    m.box(-.5, -1.75, 53, 32.4, 13.3, 125.8, BLACK, top=metal("58646d"))
    spine = [(-11.2, -16.7), (-6.7, -16.7), (-6.7, -12.2),
             (-8.6, -12.2), (-8.6, -8.4), (-11.2, -8.4)]
    m.prism(spine, 53, 181.6, metal("353d49"), cap=EDGE)
    m.box(-2.55, -4, 178.8, 9.7, 7.8, 5, metal("88959d"))
    for x in (-16.45, 15.45):
        m.box(x, -1.75, 178.8, .5, 13.3, 6.6, BLACK)
    for side in (1, -1):
        y = 4.9 if side == 1 else -8.4
        m.box(-.5, y-side*.25, 178.8, 31.4, .5, 6.6, BLACK)
        face = m.wall((-.5+side*15.55, y), (-.5-side*15.55, y))
        glazing(m, face, 53, 174.6, 32, 12, 101+side*53)
        face.panel(15.55, 174.6, 31.1, 10.3, metal("8694a2"), .07)
        face.panel(15.55, 174.6, 31.1, .56, warm("e8dcc2"), .14)
        for j in range(40 if m.detail else 20):
            step = 31.1/(40 if m.detail else 20)
            face.panel((j+.5)*step, 175.2, .21, 9.7, metal("46515f"), .18)
        x = -.5+side*16.2
        end = m.wall((x, -1.75-side*6.65), (x, -1.75+side*6.65))
        endwall(m, end, 53, 174.6, 32, side*5)
        end.panel(6.65, 169.9, 8.9, 4.8, glass("8298a7"), .36)
        if m.detail:
            for j in range(1, 6):
                end.panel(2.2+j*1.48, 169.9, .12, 4.8, BLACK, .42)
            for j in range(3):
                if side == 1:
                    m.box(5+j*3.2, -1, 178.8, 2.8, 5, 1.8, EDGE)
                m.column(5+j*3.2, -1+side, 180.6, .83, .27, BLACK, 12)
