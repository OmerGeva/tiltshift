"""St. Xavier's College, Mumbai: Gothic ranges around the first quadrangle."""
from math import cos, pi, sin
from art import ashlar, glass, metal, pavement, rectangle, shingle, warm

# X runs along the road front, Y back from Mahapalika Marg into the campus.
# West, south, east, north limits in metres. The first court is centred on 0, 0.
OFFICE = (-31.8, -28, 28.85, -14.8)
PAVILIONS = ((-31.8, -31.6, -22.8, -14), (19.85, -31.6, 28.85, -14))
SCIENCE = (-34.75, -9.7, -18.75, 57)
HALL = (-18.75, 13.4, 24.65, 31.1)
CHAPEL = (18.55, -13, 28.35, 10.5)
COURT = (-18.75, -14.8, 18.55, 13.4)
# Plain rear blocks. They join the science building and close the later courts.
GYMKHANA = (17.7, 31.7, 28.4, 56.5)
GRACIAS = (-17.55, 57, 24.65, 74.7)
REAR = [(-34.65, 57), (-18.75, 57), (-18.75, 74.9), (-13.95, 74.9), (-13.85, 105.4), (1.35, 105.4),
        (1.35, 119.6), (-29.25, 119.6), (-29.35, 77.3), (-34.65, 77.3)]
XIC = (1.35, 105.4, 33.2, 119.6)


def mask(r):
    x0, y0, x1, y1 = r
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


PLACE = dict(name="St. Xavier's College", at=[72.8314685, 18.9428687], group="attraction",
             angle=-35.9, view=[0, 4, 8, 18.3, 50, 84], detail=70,
             replace=[mask(r) for r in (OFFICE, *PAVILIONS, SCIENCE, HALL, CHAPEL, COURT, GYMKHANA, GRACIAS, XIC)]+[REAR],
             lot=dict(surface="plaza", ground=[
                 (-32.2, -32), (-22.4, -32), (-22.4, -29.2), (19.4, -29.2), (19.4, -32), (29.2, -32),
                 (29.2, 75.1), (-13.4, 75.1), (-13.4, 105), (33.6, 105), (33.6, 120), (-29.7, 120),
                 (-29.7, 77.7), (-35.15, 77.7), (-35.15, -10.1), (-32.2, -10.1)]))

BASALT = ashlar("696965")
SHADE = ashlar("51514e")
BUFF = ashlar("b9945f")
BAND = ashlar("a58a67")
CREAM = ashlar("e6d9c3")
TILE = shingle("7f5344")
SHEET = shingle("716c67")
DECK = "a39c90"
PANE = glass("33404a")
LIT = warm("a08a62")
DARK = "2c2d2f"
PLASTER = "d6cdbb"
PAVE = pavement("8b8983")
IRON = metal("4a4744")


def block(m, r, z, top, tint, cap=False):
    m.prism(mask(r), z, top, tint, cap=cap)


def opening(face, s, z, w, h, tint, out, pointed):
    """Pointed or round-headed panel as one fan."""
    if not face.model.detail:
        if tint == CREAM and w < 1.8:
            return
        face.panel(s, z, w, h*.94, tint, out)
        return
    if pointed:
        k = z+h-w*.8
        head = [(w/2, k), (w*.36, k+w*.42), (0, z+h), (-w*.36, k+w*.42), (-w/2, k)]
    else:
        k = z+h-w/2
        head = [(w/2*cos(pi*i/6), k+w/2*sin(pi*i/6)) for i in range(7)]
    pts = [face.pt(s+a, b, out) for a, b in [(-w/2, z), (w/2, z)]+head]
    for a, b in zip(pts[1:], pts[2:]):
        face.model.tri(pts[0], a, b, tint)


def bay(face, s, z, w, h, seed, pointed=False, trim=CREAM, mullion=True):
    on = (seed*37+int(s*1.7)*11+int(z)*5) % 23 < 3
    if face.model.detail:
        opening(face, s, z-.12, w+.62, h+.43, trim, .05, pointed)
    opening(face, s, z, w, h, LIT if on else PANE, .1, pointed)
    if face.model.detail and mullion:
        face.panel(s, z, .13, h-w*.4, trim, .15)


def bays(face, a, b, n, z, w, h, seed, **kw):
    if not face.model.detail:
        # Shared pale surround for the overview, one per storey.
        face.panel((a+b)/2, z+h*.62, b-a-.3, h*.44, CREAM, .04)
    for i in range(n):
        bay(face, a+(b-a)*(i+.5)/n, z, w, h, seed+i*3, **kw)


def band(face, a, b, z, h, tint=BAND, d=.32):
    if face.model.detail:
        face.box((a+b)/2, z, b-a, d, h, tint)
    else:
        face.panel((a+b)/2, z, b-a, h, tint, d/2)


def arcade(face, a, b, n, z, spring, top, tint, depth=2.6):
    """Real openings, with piers and pointed heads, in front of a dark walk."""
    m, pitch, pier = face.model, (b-a)/n, .62
    steps = 6 if m.detail else 2
    for i in range(n):
        s, half = a+pitch*(i+.5), (pitch-pier)/2
        rise = min(half*1.25, top-spring-.35)

        def at(j):
            t = 2*j/steps-1
            return s+half*t, spring+rise*(1-abs(t)**2.3)
        for j in range(steps):
            (p, q), (u, v) = at(j), at(j+1)
            m.quad(face.pt(p, q, .02), face.pt(u, v, .02), face.pt(u, top, .02), face.pt(p, top, .02), tint)
            if m.detail:
                m.quad(face.pt(p, q, .02), face.pt(p, q, -.55), face.pt(u, v, -.55), face.pt(u, v, .02), CREAM)
                m.quad(face.pt(p, q, .07), face.pt(u, v, .07), face.pt(u, v+.3, .07), face.pt(p, q+.3, .07), CREAM)
    for i in range(n+1):
        s = a+pitch*i
        w = pier if 0 < i < n else pier/2
        s += pier/4 if i == 0 else -pier/4 if i == n else 0
        m.box(*face.xy(s, -.27), z, w, .6, spring-z, CREAM, face.angle, top=False, bottom=False)
        face.panel(s, spring, w, top-spring, tint, .02)
        if m.detail:
            face.box(s, spring-.32, w+.24, .84, .32, CREAM, -.27)


def battlements(face, a, b, z, tint, step=1.5):
    band(face, a, b, z, .75, tint, .4)
    if face.model.detail:
        n = max(1, round((b-a)/step))
        for i in range(n):
            face.model.box(*face.xy(a+(b-a)*(i+.5)/n, 0), z+.75, (b-a)/n*.55, .4, .5, tint, face.angle, bottom=False)


def pinnacle(m, x, y, z, top, w=.72):
    shoulder = top-min(2.6, (top-z)*.45)
    m.box(x, y, z, w, w, shoulder-z, CREAM, top=False, bottom=False)
    a = rectangle(x, y, w*1.25, w*1.25)
    m.prism(a, shoulder, top, CREAM, cap=False, roof=rectangle(x, y, .08, .08))
    if m.detail:
        m.box(x, y, top-.5, .46, .16, .16, CREAM)


def cross(m, x, y, z, h, along_y=True):
    m.box(x, y, z, .2, .2, h, CREAM)
    m.box(x, y, z+h*.58, .2 if along_y else h*.68, h*.68 if along_y else .2, .2, CREAM)


def rose(face, s, z, r):
    m, n = face.model, 14 if face.model.detail else 6
    for radius, tint, out in ((r, CREAM, .1), (r*.68, PANE, .15)):
        c = face.pt(s, z, out)
        for i in range(n):
            a, b = 2*pi*i/n, 2*pi*(i+1)/n
            m.tri(c, face.pt(s+radius*cos(a), z+radius*sin(a), out),
                  face.pt(s+radius*cos(b), z+radius*sin(b), out), tint)
    if m.detail:
        for a in (0, pi/3, 2*pi/3):
            c, d = r*.7*cos(a), r*.7*sin(a)
            m.beam(face.pt(s-c, z-d, .17), face.pt(s+c, z+d, .17), .07, CREAM, 3)


def pitched(m, r, z, ridge, tint, gable, axis="x", over=.45):
    """Two slopes and closed gables."""
    x0, y0, x1, y1 = r
    def put(u, v, h):
        return (u, v, h) if axis == "x" else (v, u, h)
    if axis == "y":
        x0, y0, x1, y1 = y0, x0, y1, x1
    c, drop = (y0+y1)/2, over*(ridge-z)/((y1-y0)/2)
    quads = [[(x0-over, y0-over, z-drop), (x1+over, y0-over, z-drop), (x1+over, c, ridge), (x0-over, c, ridge)],
             [(x1+over, y1+over, z-drop), (x0-over, y1+over, z-drop), (x0-over, c, ridge), (x1+over, c, ridge)]]
    ends = [[(x1, y0, z), (x1, y1, z), (x1, c, ridge-.06)], [(x0, y1, z), (x0, y0, z), (x0, c, ridge-.06)]]
    for shape, paint in [(q, tint) for q in quads]+[(e, gable) for e in ends]:
        p = [put(*v) for v in shape]
        if axis == "y":
            p.reverse()
        (m.quad if len(p) == 4 else m.tri)(*p, paint)


def hipped(m, r, z, ridge, tint, along_x=True):
    x0, y0, x1, y1 = r
    h = min(x1-x0, y1-y0)/2
    top = [(x0+h, y0+h), (x1-h, y0+h), (x1-h, y0+h+.02), (x0+h, y0+h+.02)] if along_x else \
          [(x0+h, y0+h), (x0+h+.02, y0+h), (x0+h+.02, y1-h), (x0+h, y1-h)]
    m.prism(mask(r), z, ridge, tint, cap=False, roof=top)


def science(m):
    x0, y0, x1, y1 = SCIENCE
    s0, s1 = 0, 13.4-y0               # part of the east face on the first court
    block(m, (x0, y0, x1-2.6, y1), 0, 5, SHADE)
    block(m, (x1-2.6, 13.4, x1, y1), 0, 5, BASALT)
    block(m, SCIENCE, 5, 15.6, BASALT, DECK)
    m.quad((x1-2.6, 13.4, 5), (x1, 13.4, 5), (x1, y0, 5), (x1-2.6, y0, 5), SHADE)
    m.quad((x1-2.6, y0, 0), (x1, y0, 0), (x1, y0, 5), (x1-2.6, y0, 5), BASALT)
    south, east, north, back = m.walls(mask(SCIENCE))
    arcade(east, s0, s1, 6, 0, 2.9, 5, BASALT)
    for i in range(6):
        s = s0+(s1-s0)*(i+.5)/6
        opening(east, s, 5.75, 3.25, 3.75, CREAM, .05, True)
        opening(east, s, 5.75, 2.65, 3.3, DARK, .1, True)
        if m.detail:
            east.box(s, 5.75, 2.65, .16, .85, CREAM, .15)
        for t in (-.62, .62):
            if m.detail:
                east.panel(s+t, 10.15, 1.12, 2.15, CREAM, .05)
            on = (i*7+(t > 0)*5) % 11 == 2
            east.panel(s+t, 10.3, .8, 1.8, LIT if on else PANE, .1)
        opening(east, s, 13.2, 1.5, 1.3, CREAM, .05, False)
        opening(east, s, 13.35, 1.05, .85, PANE, .1, False)
    band(east, 0, east.length, 5, .4, CREAM)
    band(east, 0, east.length, 9.6, .28, CREAM)
    band(east, 0, east.length, 12.75, .25, CREAM)
    for face, a, b, n, seed in ((east, 42, 66, 6, 2), (back, .8, back.length-.8, 16, 5),
                                (south, .8, south.length-.8, 4, 8)):
        for z, w, h in ((1.2, 1.35, 2.7), (5.9, 1.45, 3), (10.3, 1.25, 2.1)):
            bays(face, a, b, n, z, w, h, seed+int(z), pointed=z < 9)
        if face is not east:
            for z in (5, 9.6, 12.75):
                band(face, 0, face.length, z, .3, CREAM)
    for face in (south, east, north, back):
        battlements(face, 0, face.length, 15.6, BASALT)
    hipped(m, (x0+1.6, y0+1.6, x1-1.6, y1-1.6), 15.62, 18.6, TILE, False)
    # Open galleries between the science and office buildings.
    x, y = x1-3.6, -14.2
    for z in (0, 4.8, 9.6):
        if z:
            block(m, (x, y, x1, y0), z, z+.4, CREAM, CREAM)
        arcade(m.wall((x1, y), (x1, y0)), 0, y0-y, 2, z+(.4 if z else 0), z+3, z+4.8, CREAM)
    pitched(m, (x, y, x1, y0), 14.4, 16, TILE, BASALT, "y", .3)


def bay_tower(m, face, a, b, top, seed):
    """Dark end bay with a rose, narrow lights and pinnacled corners."""
    s, w = (a+b)/2, b-a
    face.box(s, 0, w, .7, 18, BASALT)
    front = m.wall(face.xy(a, .35), face.xy(b, .35))
    c = w/2
    for t in (-.85, 0, .85):
        opening(front, c+t, 1.5, .55, 3.2 if t == 0 else 2.2, PANE, .08, True)
    rose(front, c, 7.1, 1.35)
    for z in (9.7, 14):
        bay(front, c, z, 1.3, 2.9, seed+int(z))
    for z in (8.9, 13.15, 17.3):
        band(front, 0, w, z, .5)
    for t in (0, w):
        x, y = front.xy(t, 0)
        pinnacle(m, x, y, 0, top)


def lantern(m, x, y, z, tip):
    """Pale gabled turret above an end bay, topped by an open cupola."""
    h = tip-z
    m.box(x, y, z, 3, 3, h*.48, CREAM, bottom=False)
    for face in m.walls(rectangle(x, y, 3, 3)):
        for t in (-.55, .55):
            opening(face, 1.5+t, z+h*.08, .72, h*.3, SHADE, .05, True)
        band(face, 0, 3, z+h*.44, .3, BAND)
    for u in (-1.5, 1.5):
        for v in (-1.5, 1.5):
            pinnacle(m, x+u, y+v, z, z+h*.68, .55)
    if m.detail:
        for u in (-.62, .62):
            for v in (-.62, .62):
                m.box(x+u, y+v, z+h*.48, .32, .32, h*.2, CREAM, top=False, bottom=False)
    else:
        m.box(x, y, z+h*.48, 1.4, 1.4, h*.2, CREAM, top=False, bottom=False)
    m.box(x, y, z+h*.68, 1.7, 1.7, .25, CREAM)
    m.prism(rectangle(x, y, 1.5, 1.5), z+h*.68+.25, tip-.8, CREAM, cap=False, roof=rectangle(x, y, .2, .2))
    m.beam((x, y, tip-.9), (x, y, tip), .07, IRON, 4)


def hall(m):
    x0, y0, x1, y1 = HALL
    block(m, (x0, y0+2.6, x1, y1), 0, 4.9, SHADE)
    block(m, HALL, 4.9, 18, BUFF, DECK)
    m.quad((x0, y0+2.6, 4.9), (x1, y0+2.6, 4.9), (x1, y0, 4.9), (x0, y0, 4.9), SHADE)
    south, east, north, back = m.walls(mask(HALL))
    a, b = 5, 32.3
    arcade(south, a, b, 9, 0, 2.8, 4.9, BUFF)
    band(south, a, b, 4.9, .95)
    bays(south, a, b, 16, 6.1, 1.12, 2.1, 1, pointed=True, mullion=False)
    band(south, a, b, 8.9, .5)
    bays(south, a, b, 9, 9.75, 1.65, 3, 4)
    band(south, a, b, 13.15, .6)
    bays(south, a, b, 9, 14.05, 1.75, 3, 9, pointed=True)
    band(south, a, b, 17.4, .6)
    if m.detail:
        for i in range(17):
            south.box(a+(b-a)*i/16, 6, .24, .3, 1.7, CREAM)
    bay_tower(m, south, 0, a, 22.2, 3)
    bay_tower(m, south, b, 37.3, 22.2, 6)
    for face, n, seed in ((east, 4, 3), (north, 11, 7)):
        for z, w, h in ((1.2, 1.5, 2.8), (5.7, 1.5, 2.5), (9.75, 1.6, 3), (14.05, 1.6, 3)):
            bays(face, .8, face.length-.8, n, z, w, h, seed+int(z), pointed=z > 14)
        for z in (4.9, 8.9, 13.15, 17.4):
            band(face, 0, face.length, z, .45)
    for face in (south, north, back, east):
        battlements(face, 0, face.length, 18, BAND)
    # Upper gallery, shaded below its broad sheet roof.
    r = (x0+4.6, y0+2.3, x1-4.6, y1-2)
    block(m, r, 18.02, 20.5, SHADE)
    for face in m.walls(mask(r)):
        n = max(4, round(face.length/3.4))
        for i in range(n+1):
            face.box(face.length*i/n, 18.02, .22, .22, 2.4, CREAM, .3)
    over = (r[0]-.9, r[1]-1.1, r[2]+.9, r[3]+1.1)
    hipped(m, over, 20.4, 22.9, SHEET)
    m.cap(mask(over)[::-1], 20.4, SHADE)
    lantern(m, -16.2, 16.4, 18, 25.4)
    lantern(m, 16, 16.4, 18, 27.2)
    # Stairs between the hall and chapel buildings.
    block(m, (20.2, 10.5, 27.6, 13.4), 0, 14.4, BASALT, DECK)


def dormer(m, x, y, side, z):
    r = (x-1.25, min(y, y-side*3.2), x+1.25, max(y, y-side*3.2))
    block(m, r, z-.3, z+1.9, BASALT)
    pitched(m, r, z+1.9, z+3.7, TILE, BASALT, "y", .3)
    a, b = ((x-1.25, y), (x+1.25, y)) if side < 0 else ((x+1.25, y), (x-1.25, y))
    bay(m.wall(a, b), 1.25, z+.35, .95, 1.6, int(x)+40, mullion=False)
    if m.detail:
        m.beam((x, y+side*.25, z+3.6), (x, y+side*.25, z+4.4), .06, IRON, 4)


def office(m):
    x0, y0, x1, y1 = OFFICE
    block(m, OFFICE, 0, 13.4, BASALT)
    pitched(m, OFFICE, 13.4, 18.4, TILE, BASALT)
    south, _, north, _ = m.walls(mask(OFFICE))
    cx, half = (x0+x1)/2, 4.2
    levels = ((1.2, 1.55, 2.6), (5.6, 1.55, 2.6), (9.8, 1.6, 2.7))
    for face in (south, north):
        c, end = face.length/2, 9
        for a, b in ((end+.4, c-half-.2), (c+half+.2, face.length-end-.4)):
            for z, w, h in levels:
                bays(face, a, b, 7, z, w, h, int(a+z)+(face is south)*4)
            for z in (4.6, 9, 13.05):
                band(face, a-.4, b+.2, z, .32, CREAM)
    for n, r in enumerate(PAVILIONS):
        block(m, r, 0, 14.2, BASALT)
        pitched(m, r, 14.2, 19.2, TILE, BASALT, "y")
        for j, face in enumerate(m.walls(mask(r))):
            if (n, j) in ((0, 1), (1, 3)):
                continue
            for z, w, h in levels:
                bays(face, .7, face.length-.7, 2 if j in (0, 2) else 5, z, w, h, n*9+j*5+int(z))
            for z in (4.6, 9, 13.6):
                band(face, 0, face.length, z, .32, CREAM)
            if j in (0, 2):
                rose(face, face.length/2, 16, .8)
    # Gabled centre bay on each front. The road side has the carriage porch.
    r = (cx-half, y0-.8, cx+half, y1+.8)
    block(m, r, 0, 14.8, BASALT)
    pitched(m, r, 14.8, 19.4, TILE, BASALT, "y", .25)
    for front in m.walls(mask(r))[::2]:
        for t in (-2.1, 2.1):
            opening(front, half+t, 0, 1.75, 3.5, CREAM, .05, False)
            opening(front, half+t, 0, 1.3, 3.15, "553329", .1, False)
        for z in (5.5, 9.8):
            for t in (-2, 0, 2):
                bay(front, half+t, z, 1.15, 2.8, int(z+t)+21)
        for z in (4.6, 9, 13.9):
            band(front, 0, 2*half, z, .35, CREAM)
        rose(front, half, 15.8, .85)
    for y in (r[1]+.2, r[3]-.2):
        cross(m, cx, y, 19.3, 1.4, False)
    porch = (cx-half, -33.3, cx+half, r[1])
    for face in m.walls(mask(porch))[::3]+[m.wall((porch[2], porch[1]), (porch[2], porch[3]))]:
        arcade(face, 0, face.length, 3 if face.length > 6 else 1, 0, 2.7, 5, BASALT)
        band(face, 0, face.length, 5, .8, CREAM)
    m.cap(mask(porch), 5.3, DECK)
    for u in (8.2, 12.3, 16.4):
        for side in (-1, 1):
            dormer(m, cx+side*u, y1, 1, 13.4)
            dormer(m, cx+side*u, y0, -1, 13.4)


def chapel(m):
    x0, y0, x1, y1 = CHAPEL
    block(m, (x0+2.8, y0, x1, y1), 0, 4.8, SHADE)
    block(m, CHAPEL, 4.8, 14.4, BASALT, DECK)
    m.quad((x0, y1, 4.8), (x0+2.8, y1, 4.8), (x0+2.8, y0, 4.8), (x0, y0, 4.8), SHADE)
    m.quad((x0, y0, 0), (x0+2.8, y0, 0), (x0+2.8, y0, 4.8), (x0, y0, 4.8), BASALT)
    south, east, north, front = m.walls(mask(CHAPEL))
    pitch = front.length/5
    arcade(front, 0, front.length, 5, 0, 2.6, 4.8, BASALT, 2.8)
    band(front, 0, front.length, 4.8, .35, CREAM)
    for i in range(5):
        s = pitch*(i+.5)
        if i != 2:
            opening(front, s, 5.8, 3.25, 7.7, CREAM, .06, True)
            for t in (-.63, .63):
                opening(front, s+t, 6.3, 1.02, 5.3, LIT if i == 1 else PANE, .12, True)
            opening(front, s, 11.55, .72, 1.05, SHADE, .13, True)
            if i == 0:
                front.panel(s, 8.7, 2.4, .7, CREAM, .17)
    # Central stepped gable with three lancets below the round panel.
    c = front.length/2
    mid = m.wall(front.xy(c-pitch/2, .35), front.xy(c+pitch/2, .35))
    front.box(c, 4.8, pitch, .7, 12.4, BASALT)
    for w, z0, z1 in ((pitch*.94, 17.2, 18.2), (pitch*.66, 18.2, 19.3), (pitch*.36, 19.3, 20.3)):
        front.box(c, z0, w, .7, z1-z0, BASALT)
        if m.detail:
            front.box(c, z1-.16, w+.16, .85, .2, CREAM)
    band(mid, .1, pitch-.1, 4.9, 1.1, BAND)
    for t, h in ((-1.15, 4.9), (0, 6.3), (1.15, 4.9)):
        opening(mid, pitch/2+t, 6.35, 1.18, h+.35, CREAM, .06, True)
        opening(mid, pitch/2+t, 6.6, .74, h-.2, PANE, .12, True)
    rose(mid, pitch/2, 15.2, 1.2)
    cross(m, x0, (y0+y1)/2, 20.3, 1.5)
    battlements(front, 0, c-pitch/2, 14.4, BASALT, 1.3)
    battlements(front, c+pitch/2, front.length, 14.4, BASALT, 1.3)
    for i in range(6):
        x, y = front.xy(pitch*i, .5)
        pinnacle(m, x, y, 0, 19 if i in (2, 3) else 18, .85)
        if m.detail:
            front.box(pitch*i, 0, 1.2, 1.5, 5.4, CREAM, .35)
            m.prism(rectangle(x, y, 1.1, 1.1), 8.8, 10.2, CREAM, cap=False, roof=rectangle(x, y, .3, .3))
    bays(east, .6, east.length-.6, 5, 6.2, 2.1, 6, 31, pointed=True)
    bays(east, .6, east.length-.6, 5, 1.1, 1.5, 2.6, 33)
    for face in (south, east, north):
        band(face, 0, face.length, 4.8, .3, CREAM)
        battlements(face, 0, face.length, 14.4, BASALT)
    hipped(m, (x0+1.2, y0+1.2, x1-1.2, y1-1.2), 14.42, 16.2, SHEET, False)


def plain(m, ring, top, floors, seed):
    """Later blocks, held to storeys and window rhythm."""
    m.prism(ring, 0, top, PLASTER, cap=DECK)
    pitch = (top-.6)/floors
    for j, face in enumerate(m.walls(ring)):
        n = int(face.length/4.2)
        band(face, 0, face.length, top, .8, CREAM, .3)
        for f in range(floors):
            for i in range(n):
                on = (seed+i*7+f*5+j*3) % 13 < 2
                if not (m.detail or on or (i+f) % 2):
                    continue
                face.panel(face.length*(i+.5)/n, f*pitch+1.2, 1.7, 1.9, LIT if on else PANE, .06)
            if m.detail and f:
                face.panel(face.length/2, f*pitch, face.length, .22, CREAM, .05)


def rear(m):
    plain(m, REAR, 16.2, 4, 2)
    plain(m, mask(XIC), 15.4, 4, 5)
    plain(m, mask(GRACIAS), 15.4, 4, 9)
    plain(m, mask(GYMKHANA), 11.8, 3, 4)
    # Garden in the second court.
    m.cap(mask((-18.75, 31.1, 17.7, 57)), .06, pavement("a9a497"))
    m.cap([(-13, 36), (9, 36), (13, 40), (13, 48), (9, 52), (-13, 52)], .12, "69805a")
    for x, y, h in ((-9, 40, 9), (-3, 48, 11), (4, 41, 8), (9, 47, 10)):
        m.tree(x, y, .1, h)


def court(m):
    m.cap(mask(COURT), .06, PAVE)
    if m.detail:
        for x, y, w, d in ((0, 8, 28, .12), (0, -7, 28, .12), (-14, .5, .12, 15), (14, .5, .12, 15), (0, .5, .12, 15)):
            m.cap(rectangle(x, y, w, d), .1, pavement("c9c6bc"))
    for x, y in ((-10, 11), (6, 11), (-16.5, 1), (15, -6), (15, 5), (0, -11), (-1.5, -33)):
        m.light(x, y, 3.2, 7, "ffcf91")


def build(m):
    court(m)
    office(m)
    science(m)
    hall(m)
    chapel(m)
    rear(m)
