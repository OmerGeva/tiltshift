"""Notched office tower with striped flanks, four glass roof slopes and Broadway displays."""
from math import atan2
from art import along, circle, curtain, display, edges, glass, metal, rectangle, warm, washed

PLACE = dict(name="1585 Broadway", at=[-73.98547658, 40.75998604], angle=-28.950,
             group="tower", order=180, detail=84, view=[-12, 0, 108, 17.1, 52.0, -104],
             anchor=[-18.5, 0, 208.8], replace=[[-3.0, -0.9, 9, 9]])

# City survey breaks, shifted 0.6 m west and 0.7 m north onto the city footprint.
X = [-41.1, -36.8, -27.8, -9.3, -.3, 4.4]
Y = [-26.2, -21.6, -12.4, 12.2, 21.4, 26.0]
LOW, DECK, BOW, NOTCH, SHOULDER, ROOF, EAVE, TOP = 18.7, 37.8, 54.1, 140.2, 179.6, 191.6, 193, 208.8

SITE = [(-41.1, -30.3), (33.2, -30.3), (33.2, -24.8), (37.4, -21.1), (40.7, -21.1),
        (30.4, 21.1), (26.5, 21.1), (22.7, 24), (22.7, 30.2), (-41.1, 30.2)]
PODIUM = [(-41.1, -26.2), (33.2, -26.2), (33.2, -21.8), (34.5, -21.8), (24.2, 21.5),
          (22.8, 21.5), (22.8, 26), (-41.1, 26)]
BAY = [(4.4, -21.4), (13.6, -21.4), (15.6, -16.3), (17.5, -9.2), (18.3, -.1),
       (17.5, 9), (15.7, 16.1), (13.6, 21.2), (4.4, 21.2)]
DRUMS = [(37.4, -24.5), (26.5, 24)]

ALLOY = metal("d2d9db")
GREY = metal("8d999f")
FRAME = metal("5e7281")
SEAM = metal("55758f")
LOUVER = metal("3a4148")
BLUE = curtain("41698c")
MIRROR = glass("587d9b")
DARK = glass("2b3844")
ROOFING = "aab0ae"
SCREEN = [display(c) for c in ("4a49b8", "6a55cf", "8f5ad2", "4f78d6", "7a4cc4", "3f9ad6")]


def strip(w, a, b, z, top, paint, out=.12):
    w.panel((a+b)/2, z, b-a, top-z, paint, out)


def mullions(w, a, b, z, top, step, paint=FRAME, out=.18, size=.12):
    if w.model.detail:
        n = max(1, round((b-a)/step))
        for i in range(1, n):
            w.panel(a+(b-a)*i/n, z, size, top-z, paint, out)


def louvers(w, a, b, z, top, out=.22):
    strip(w, a, b, z, top, LOUVER, out)
    if w.model.detail:
        for i in range(1, 4):
            strip(w, a, b, z+(top-z)*i/4-.06, z+(top-z)*i/4+.06, FRAME, out+.05)
        mullions(w, a, b, z, top, 1.55, FRAME, out+.05, .09)


def stripes(w, a, b, z, top, floors, start=0):
    """Aluminium spandrels alternate with strip windows at both scales."""
    h = (top-z)/floors
    for j in range(start, floors):
        strip(w, a, b, z+j*h, z+j*h+1.72, ALLOY)
    mullions(w, a, b, z, top, 1.55)


def panes(w, a, b, z, top, floors):
    """Quiet floor lines, wide enough to stay continuous as the camera moves."""
    if w.model.detail:
        h = (top-z)/floors
        for j in range(1, floors):
            strip(w, a, b, z+j*h-.17, z+j*h+.17, SEAM, .13)
    mullions(w, a, b, z, top, 3.1, SEAM, .2, .2)


def breaks(i):
    """Grid distances along each outside wall, starting at the south wall."""
    row = X if i % 2 == 0 else Y
    return [v-row[0] for v in row] if i < 2 else [row[-1]-v for v in row[::-1]]


def outside(a, b):
    """True on the four full-width planes, false in the corner notches."""
    return (a[0] == b[0] in (X[0], X[-1])) or (a[1] == b[1] in (Y[0], Y[-1]))


def shaft(m):
    x0, x1, x2, x3, x4, x5 = X
    y0, y1, y2, y3, y4, y5 = Y
    full = [(x0, y0), (x5, y0), (x5, y5), (x0, y5)]
    cross = [(x1, y0), (x4, y0), (x4, y1), (x5, y1), (x5, y4), (x4, y4),
             (x4, y5), (x1, y5), (x1, y4), (x0, y4), (x0, y1), (x1, y1)]
    head = [(x2, y0), (x3, y0), (x3, y1), (x4, y1), (x4, y2), (x5, y2), (x5, y3),
            (x4, y3), (x4, y4), (x3, y4), (x3, y5), (x2, y5), (x2, y4), (x1, y4),
            (x1, y3), (x0, y3), (x0, y2), (x1, y2), (x1, y1), (x2, y1)]
    m.prism(full, DECK, NOTCH, BLUE, ROOFING)
    for ring, z, top in ((cross, NOTCH, SHOULDER), (head, SHOULDER, ROOF)):
        for a, b in edges(ring):
            m.quad((*a, z), (*b, z), (*b, top), (*a, top), BLUE if outside(a, b) else MIRROR)
        m.cap(ring, top, ROOFING)
    for i, w in enumerate(m.walls(full)):
        a, b, c, d, e, f = breaks(i)
        # Plant level above the podium, then twenty office floors.
        strip(w, a, f, DECK, 55, ALLOY, .1)
        if i != 1:
            louvers(w, a, b, 40.2, 50)
            louvers(w, c, d, 40.2, 50)
            louvers(w, e, f, 40.2, 50)
        for u, v in ((a, c), (d, f)):
            stripes(w, u, v, 55, 134, 20, 1)
        panes(w, c, d, 55, 134, 20)
        # The upper plant floor is dark at corners and centre, pale between.
        strip(w, b, c, 134, NOTCH, ALLOY)
        strip(w, d, e, 134, NOTCH, ALLOY)
        for u, v in ((a, b), (c, d), (e, f)):
            louvers(w, u, v, 134, NOTCH-.55)
        for u, v in ((a, b), (e, f)):
            strip(w, u, v, NOTCH-.55, NOTCH+.25, ALLOY, .2)
        # Upper floors, on the same plane between the notches.
        panes(w, c, d, NOTCH, ROOF, 13)
        for u, v in ((b, c), (d, e)):
            stripes(w, u, v, NOTCH, SHOULDER, 10)
            strip(w, u, v, SHOULDER-.6, SHOULDER+.25, ALLOY, .2)
        strip(w, c, d, ROOF-.7, ROOF+.35, ALLOY, .2)
    if m.detail:
        for ring, z, top, n in ((cross, NOTCH, SHOULDER, 10), (head, SHOULDER, ROOF, 3)):
            for w in m.walls(ring):
                if outside(w.a, w.b):
                    continue
                for j in range(1, n+1):
                    strip(w, 0, w.length, z+(top-z)*j/n-.34, z+(top-z)*j/n, SEAM, .13)
                mullions(w, 0, w.length, z, top, 3.1, SEAM, .2, .2)


def crown(m):
    """Four separate slopes around an open cooling well, not a closed pyramid."""
    x1, x2, x3, x4 = X[1:5]
    y1, y2, y3, y4 = Y[1:5]
    pale = washed("9ad3d0")
    slopes = [((x2, y1), (x3, y1), (x3, y2), (x2, y2)),
              ((x4, y2), (x4, y3), (x3, y3), (x3, y2)),
              ((x3, y4), (x2, y4), (x2, y3), (x3, y3)),
              ((x1, y3), (x1, y2), (x2, y2), (x2, y3))]
    for a, b, c, d in slopes:
        m.quad((*a, ROOF), (*b, ROOF), (*b, EAVE), (*a, EAVE), ALLOY)
        m.quad((*a, EAVE), (*b, EAVE), (*c, TOP), (*d, TOP), pale)
        for p, q, flip in ((b, c, False), (a, d, True)):
            face = [(*p, ROOF), (*q, ROOF), (*q, TOP), (*p, EAVE)]
            m.quad(*(face[::-1] if flip else face), MIRROR)
            m.beam((*p, EAVE), (*q, TOP), .2, ALLOY, 4)
        if m.detail:
            n = round(((b[0]-a[0])**2+(b[1]-a[1])**2)**.5/1.85)
            for i in range(1, n):
                p, q = along(a, b, i/n), along(d, c, i/n)
                m.beam((*p, EAVE+.03), (*q, TOP), .07, GREY, 3)
            for i in range(1, 6):
                p, q = along(a, d, i/6), along(b, c, i/6)
                z = EAVE+(TOP-EAVE)*i/6+.03
                m.beam((*p, z), (*q, z), .07, GREY, 3)
    outer = [(x2, y2), (x3, y2), (x3, y3), (x2, y3)]
    inner = [(x2+.9, y2+.9), (x3-.9, y2+.9), (x3-.9, y3-.9), (x2+.9, y3-.9)]
    m.cap(outer, TOP, ALLOY, [inner[::-1]])
    floor = TOP-2.7
    m.sides(inner[::-1], floor, inner[::-1], TOP, LOUVER)
    m.cap(inner, floor, "59646a")
    cx, cy = (x2+x3)/2, (y2+y3)/2
    for sy in (-1, 1):
        for i in range(4):
            x, y = cx+(i-1.5)*3.9, cy+sy*5.4
            m.column(x, y, floor, 1.7, 1.3, GREY, 14 if m.detail else 6, cap="262d33")
            if m.detail:
                m.column(x, y, floor+1.3, .5, .12, ALLOY, 8)
    for a, b in ((0, 2), (1, 3)):
        m.beam((*inner[a], TOP-.35), (*inner[b], TOP-.35), .32, ALLOY, 4)
    m.box(cx, cy, TOP-.7, 2.4, 2.4, .6, ALLOY)
    if m.detail:
        for y in (cy-8.2, cy-2.4, cy+2.4, cy+8.2):
            m.beam((inner[0][0], y, TOP-1), (inner[1][0], y, TOP-1), .13, ALLOY, 4)


def broadway(m):
    """Blank screens and fins follow the last documented signage arrangement."""
    m.prism(SITE, -3.4, LOW, GREY, ROOFING)
    walls = m.walls(SITE)
    for k in (0, 4, 8):
        w = walls[k]
        n = 10 if k == 4 else round(w.length/6.2)
        step = w.length/n
        for j in range(n):
            s = step*(j+.5)
            w.panel(s, .35, step*.8, 3.9, DARK if (j*5+k) % 7 in (1, 4) else warm("6d6257"), .08)
            if k == 4:
                w.panel(s, 6.6, step*.72, 9.6, DARK, .08)
                mullions(w, s-step*.36, s+step*.36, 6.6, 16.2, 1, FRAME, .13, .09)
                w.box(step*(j+.06), 5, .34, 2.1, 13.9, DARK, 1.05)
                w.box(step*(j+.06), 5, .42, .16, 13.9, SCREEN[0], 2.16)
            else:
                for z, h in ((6.6, 2.4), (11, 2.4), (15.2, 1.9)):
                    if m.detail:
                        w.panel(s, z, step*.88, h, DARK, .08)
                        mullions(w, s-step*.44, s+step*.44, z, z+h, 1.5, GREY, .13, .1)
        if not m.detail and k != 4:
            for z, h in ((6.6, 2.4), (11, 2.4), (15.2, 1.9)):
                strip(w, .4, w.length-.4, z, z+h, DARK, .08)
        strip(w, 0, w.length, LOW-.5, LOW+.25, ALLOY, .16)
        strip(w, 0, w.length, 4.7, 5.05, ALLOY, .14)
    for i, (x, y) in enumerate(DRUMS):
        m.column(x, y, -3.4, 2.5, 8.3, GREY, 12, cap=False)
        ring = circle(x, y, 3.6, 20 if m.detail else 10)
        for a, b in edges(ring):
            turn = atan2((a[1]+b[1])/2-y, (a[0]+b[0])/2-x)
            tone = SCREEN[2] if turn > .35 else SCREEN[1] if turn > -.9 else SCREEN[3]
            m.quad((*a, 4.9), (*b, 4.9), (*b, 18.3), (*a, 18.3), tone)
        m.cap(ring, 18.3, LOUVER)
        m.quad(*[(*p, 4.9) for p in rectangle(x, y, 5, 5)[::-1]], LOUVER)

    m.prism(PODIUM, LOW, DECK, DARK, ROOFING)
    for i, w in enumerate(m.walls(PODIUM)):
        if i in (0, 6, 7):
            for j in range(4):
                z = LOW+j*4.78
                strip(w, 0, w.length, z, z+2.3, ALLOY, .1)
            mullions(w, 0, w.length, LOW, DECK, 3.1, GREY, .16, .14)
        strip(w, 0, w.length, DECK-.6, DECK+.4, ALLOY, .2)
        if i in (0, 6):
            # Tall corner displays, near the Broadway end of each side street.
            a = w.length-9.6 if i == 0 else .5
            w.box(a+4.55, 19.2, 9.5, .5, 18.4, LOUVER, .35)
            for j in range(3):
                strip(w, a+3.03*j, a+3.03*(j+1), 19.45, 37.35, SCREEN[(j+i) % 3], .66)
        if i == 3:
            for row, z in enumerate((20, 26, 32)):
                w.box(w.length/2, z, w.length-.8, .9, 3.7, LOUVER, .55)
                n = 9
                size = (w.length-1)/n
                for j in range(n):
                    tone = SCREEN[(j*2+row*3+j//3) % 6]
                    strip(w, .5+j*size, .5+(j+1)*size, z+.15, z+3.55, tone, 1.06)
            mullions(w, 0, w.length, LOW, DECK, 2.2, FRAME, .08, .1)


def terrace(m):
    """Bowed plant enclosure with a planted roof behind its parapet."""
    m.prism(BAY, DECK, BOW-.7, ALLOY, "c9c6bb")
    inner = [(4.4, -20.7), (13.1, -20.7), (14.9, -16), (16.8, -9), (17.6, -.1),
             (16.8, 8.8), (15, 15.8), (13.1, 20.5), (4.4, 20.5)]
    for (a, b), (c, d) in zip(list(edges(BAY))[:-1], list(edges(inner))[:-1]):
        m.quad((*a, BOW-.7), (*b, BOW-.7), (*b, BOW), (*a, BOW), ALLOY)
        m.quad((*a, BOW), (*b, BOW), (*d, BOW), (*c, BOW), ALLOY)
        m.quad((*d, BOW-.7), (*c, BOW-.7), (*c, BOW), (*d, BOW), ALLOY)
    walls = m.walls(BAY)
    for i in range(2, 6):
        louvers(walls[i], 0, walls[i].length, 40.2, 49.6, .14)
    if m.detail:
        for i in (0, 1, 6, 7):
            for z in (41, 44.2, 47.4, 50.6):
                strip(walls[i], 0, walls[i].length, z, z+.18, GREY, .08)
        for a, b in list(edges(inner))[1:7]:
            w = m.wall(a, b)
            w.box(w.length/2, BOW-.7, w.length*.92, .8, 1.15, "66805a", -.75)
        for y in (-7, 7.5):
            m.box(10, y, BOW-.7, 4.2, 5, .5, "a9785a")
            for sx in (-1, 1):
                for sy in (-1, 1):
                    m.box(10+sx*2, y+sy*2.4, BOW-.7, .16, .16, 2.9, GREY)
            for j in range(6):
                m.box(10, y-2.4+j*.96, BOW+2.1, 4.5, .18, .16, ALLOY)
    # Condenser banks on the deck between the bowed bay and Broadway screens.
    for x, y in ((23, -17.5), (24, -11.5), (23.2, -5.5), (22.6, .5), (22, 6.5), (20.7, 12.5)):
        m.box(x, y, DECK+.4, 5.6, 2.7, 2, GREY, .23)
        if m.detail:
            for j in range(4):
                m.column(x-2+j*1.33, y-.46+j*.31, DECK+2.4, .5, .14, LOUVER, 8)


def build(m):
    broadway(m)
    terrace(m)
    shaft(m)
    crown(m)
