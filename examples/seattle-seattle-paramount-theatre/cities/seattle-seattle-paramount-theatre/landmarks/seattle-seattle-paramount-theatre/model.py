"""The Paramount Theatre at 9th Avenue and Pine Street, Seattle."""
from art import ashlar, brick, glass, lit, metal, warm

# Pine Street lies on -Y and 9th Avenue on +X. Zero is the Pine Street grade.
FRONT = [(-18, -43), (18.75, -43), (18.75, -26), (2.6, -26), (2.6, -31.3), (-18, -31.3)]
HALL = [(-18, -27.2), (18.75, -27.2), (18.75, 33), (-14.6, 33), (-14.6, 9.5), (-18, 9.5)]
STAGE = [(-14.6, 33), (18.75, 33), (18.75, 42.6), (-6.4, 42.6)]
OUTLINE = [(-18, -43), (18.75, -43), (18.75, 42.6), (-6.4, 42.6), (-14.6, 33),
           (-14.6, 9.5), (-18, 9.5)]

PLACE = dict(name="Paramount Theatre", at=[-122.33132983, 47.61324548], angle=-148.25,
             group="attraction", view=[2, -20, 13, 18.35, 57, 128], detail=60,
             replace=[OUTLINE],
             lot=dict(ground=[(-18.3, -44), (19.8, -44), (19.8, 43.6), (-6.9, 43.6),
                              (-14.9, 33.4), (-14.9, 9.8), (-18.3, 9.8)], surface="plaza"))

BRICK = brick("8e4b3b")
STONE = ashlar("d0b88e")
TRIM = "dcc79f"
SHADE = "a98f69"
STUCCO = "aaa396"
ROOF = "cbc6ba"
DECK = "b3afa6"
PANE = glass("35434f")
DOOR = glass("2a2b2e")
ROOM = warm("786c59")
FRAME = "cbb98f"
IRON = metal("2c2e31")
BLUE = metal("1f62a3")
GOLD = metal("d9b566")
BULB = lit("f2cf86")
BOARD = lit("cfc6aa")
UNIT = metal("9ba09f")

ROOF_Z = 31.6
BASE = 9.35             # third floor. Seven storeys divide the rest evenly
STOREY = (ROOF_Z-BASE)/7
PITCH = 2.2


def occupied(face, bay, row):
    return (face*17+bay*13+row*29+bay*row*7) % 19 < 4


def sash(m, face, s, z, w, h, on):
    """A double-hung window. Lit rooms stay the same at both levels."""
    if m.detail:
        face.panel(s, z-.12, w+.26, h+.24, FRAME, .05)
        face.box(s, z-.28, w+.42, .24, .16, SHADE, .1)
    face.panel(s, z, w, h, ROOM if on else PANE, .1)
    if m.detail:
        face.panel(s, z+h*.5, w, .09, FRAME, .15)


def arched(m, face, s, z, w, h, fill, rim=.42, grid=0, out=0):
    n = 10 if m.detail else 6
    face.arch(s, z, w+2*rim, h+rim, TRIM, out+.1, n)
    if m.detail:
        face.arch(s, z, w+rim*.7, h+rim*.35, SHADE, out+.16, n)
    face.arch(s, z, w, h, fill, out+.22, n)
    if m.detail and grid:
        for i in range(1, grid):
            t = -w/2+w*i/grid
            rise = (max(0, (w/2)**2-t*t))**.5
            face.panel(s+t, z, .1, h-w/2+rise, FRAME, out+.27)
        for i in range(1, 5):
            face.panel(s, z+(h-w/2)*i/4, w, .09, FRAME, out+.29)


def cartouche(m, face, s, z, r=.5):
    if m.detail:
        x, y = face.xy(s, .08)
        m.ellipsoid(x, y, z, r, .2, r*1.45, TRIM, 8, 4, face.angle)


def arcade(m, face, first, bays, key):
    """The top floor. Arched windows between paired shafts, under a cornice."""
    z = BASE+6*STOREY
    L = face.length
    face.box(L/2, z-.35, L, .5, .4, TRIM, .1)
    face.panel(L/2, z+.05, L, 3.0, STONE, .08)
    for i in range(bays):
        s = first+PITCH*(i+.5)
        on = occupied(key, i, 6)
        if m.detail:
            face.arch(s, z+.1, 1.5, 2.72, TRIM, .13, 6)
            face.arch(s, z+.1, 1.2, 2.5, SHADE, .17, 6)
        face.panel(s, z+.35, 1.1, 1.55, ROOM if on else PANE, .21)
        if m.detail:
            face.panel(s, z+1.1, 1.1, .08, FRAME, .25)
            for t in (-.72, -.36, 0, .36, .72):
                face.panel(s+t, z+.08, .14, .52, TRIM, .3)
            face.panel(s, z+.6, PITCH, .13, TRIM, .33)
    if m.detail:
        for i in range(bays+1):
            face.box(first+PITCH*i, z+.05, .3, .3, 2.8, TRIM, .2)
    cornice(m, face, 0, L, z+3.0, 33.0, .5)


def cornice(m, face, a, b, z, top, out):
    """Frieze, shelf and pierced cresting, joined into one solid parapet."""
    s, w = (a+b)/2, b-a
    face.box(s, z, w, .45, top-z, STONE, -.18)
    face.box(s, z+.18, w+.5, out+.3, .34, TRIM, out/2)
    if m.detail:
        n = max(2, round(w/.95))
        for i in range(n):
            t = a+w*(i+.5)/n
            face.box(t, top, .5, .3, .28, TRIM, -.18)
            face.panel(t, z+.72, .5, top-z-.8, SHADE, .1)
            face.box(t, z, .28, .4, .18, SHADE, .2)


def base_band(m, face, a, b):
    """Two storeys of stone with a frieze and a shallow projecting shelf."""
    s, w = (a+b)/2, b-a
    face.box(s, 0, w, .3, BASE-.4, STONE, .1)
    face.box(s, BASE-1.25, w+.1, .45, .3, TRIM, .16)
    face.box(s, BASE-.4, w+.3, .7, .3, TRIM, .28)
    face.box(s, BASE-.1, w+.1, .36, .62, TRIM, .12)
    if m.detail:
        n = round(w/.8)
        for i in range(n):
            t = a+w*(i+.5)/n
            face.panel(t, BASE+.08, .42, .32, SHADE, .34)
            face.panel(t, BASE-.88, .3, .36, SHADE, .3)


def pine(m):
    face = m.wall((-18, -43), (18.75, -43))
    first = .775
    for row in range(6):
        for bay in range(10 if row < 2 else 16):
            z = BASE+row*STOREY+(1.05 if row else 1.12)
            sash(m, face, first+PITCH*(bay+.5), z, 1.05, 1.72, occupied(1, bay, row))
    arcade(m, face, first, 16, 1)
    base_band(m, face, -.2, 22.35)
    # Shops and offices. The lobby takes the bays beside 9th Avenue.
    for i, (a, b) in enumerate([(.55, 4.1), (4.55, 7.8), (8.3, 13.9), (14.4, 17.9), (18.4, 21.6)]):
        s, w = (a+b)/2, b-a
        face.panel(s, .45, w, 3.65, ROOM if i in (1, 3) else DOOR, .3)
        face.panel(s, 5.1, w, 2.55, ROOM if i == 3 else PANE, .3)
        if m.detail:
            face.panel(s, 4.1, w, 1.0, SHADE, .33)
            for t in (-w/2, -w/6, w/6, w/2):
                face.panel(s+t, .45, .13, 7.2, FRAME, .37)
    face.box(11, 4.78, 6.4, 2.5, .3, IRON, 1.45)
    if m.detail:
        face.box(11, 5.02, 6.5, 2.6, .1, TRIM, 1.45)
        for t in (-2.7, 2.7):
            m.wire(face.pt(11+t, 5.1, 2.5), face.pt(11+t, 7.7, .4), .04, IRON)
    m.light(*face.xy(11, 1.7), 4.5, 5, "ffd19a")
    # Lobby windows above the marquee.
    for i in range(3):
        s = first+PITCH*(11+2*i)
        arched(m, face, s, 5.4, 2.95, 9.6, ROOM if i == 1 else PANE, .5, 5)
        cartouche(m, face, s-PITCH, 14.9)
    face.panel(29.45, 0, 13.6, 4.5, STONE, .06)
    for i in range(6):
        s = 24.2+i*2.1
        face.panel(s, .1, 1.7, 2.85, ROOM if i in (1, 4) else DOOR, .12)
        if m.detail:
            face.panel(s, .1, .1, 2.85, GOLD, .17)
    face.box(35.3, 0, 1.5, .4, 5.1, STONE, .1)


def ninth(m):
    face = m.wall((18.75, -43), (18.75, -26))
    first = .8
    for row in range(2, 6):
        for bay in range(7 if row == 5 else 6):
            sash(m, face, first+PITCH*(bay+.5), BASE+row*STOREY+1.05, 1.05, 1.72,
                 occupied(2, bay, row))
    sash(m, face, 15.2, BASE+3*STOREY+1.3, .8, 1.35, False)
    arcade(m, face, first, 7, 2)
    # The stone runs on for a short way past the taller block.
    side = m.wall((18.75, -43), (18.75, -24))
    base_band(m, side, -.2, 19)
    cartouche(m, side, 4.4, 6.3, .7)
    for i, s in enumerate((9, 12.9, 16.8)):
        arched(m, side, s, 3.3, 2.1, 4.35, PANE if i == 1 else STONE, .34, 4, .2)
    side.panel(3.6, .35, 5.6, 1.95, DOOR, .3)
    side.panel(3.6, .9, 1.7, 1.2, ROOM, .35)
    side.box(3.6, 2.4, 6.9, 2.7, .5, BLUE, 1.5)
    if m.detail:
        side.panel(3.6, 2.5, 6.5, .3, BOARD, 2.9)
    m.light(*side.xy(3.6, 1.6), 2.2, 5, "ffd6a0")


def marquee(m):
    """A blank illuminated prow. Its flat deck sits below the sign faces."""
    ring = [(4.4, -43.25), (9.4, -47.4), (12.2, -47.4), (17.35, -43.6), (17.35, -43.25)]
    inner = [(5.2, -43.3), (9.5, -47.05), (12.1, -47.05), (17.0, -43.45), (17.0, -43.3)]
    m.prism(ring, 3.75, 6.7, BLUE, cap=False, bottom=False)
    m.cap(ring, 6.7, GOLD, [inner])
    for a, b in zip(inner, inner[1:]+inner[:1]):
        m.quad((*b, 4.5), (*a, 4.5), (*a, 6.7), (*b, 6.7), BLUE)
    m.cap(inner, 4.5, DECK)
    m.cap(ring[::-1], 3.75, lit("d8b984"))
    for a, b in zip(ring[:3], ring[1:4]):
        w = m.wall(a, b)
        s = w.length/2
        w.panel(s, 4.2, w.length-.5, 1.4, BOARD, .06)
        w.panel(s, 3.75, w.length, .2, BULB, .07)
        if m.detail:
            w.panel(s, 5.68, w.length-.3, .1, GOLD, .08)
            w.panel(s, 6.45, w.length-.1, .14, GOLD, .08)
            for z in (4.66, 5.12):
                w.panel(s, z, w.length-.5, .03, UNIT, .09)
    m.light(10.8, -45.6, 3.2, 8, "ffd08a")


def blade(m):
    """The vertical sign, kept blank, with its real outline and lamp border."""
    y0, x0, x1 = -44.9, 17.6, 18.9
    shape = [(9.4, .06), (10.5, .62), (11.6, .96), (13.3, 1.07), (13.9, .72), (23, .72),
             (23.6, 1.0), (26, 1.07), (27.6, .82), (28.5, .45), (29.05, .16)]
    right = [(y0+w, z) for z, w in shape]
    left = [(y0-w, z) for z, w in shape]
    for (a, b), (c, d) in zip(zip(left, right), zip(left[1:], right[1:])):
        m.quad((x1, *a), (x1, *b), (x1, *d), (x1, *c), GOLD)
        m.quad((x0, *b), (x0, *a), (x0, *c), (x0, *d), GOLD)
        m.quad((x0, *a), (x1, *a), (x1, *c), (x0, *c), IRON)
        m.quad((x1, *b), (x0, *b), (x0, *d), (x1, *d), IRON)
    m.quad((x0, *left[-1]), (x1, *left[-1]), (x1, *right[-1]), (x0, *right[-1]), IRON)
    inset = [(z+(.45 if i == 0 else -.35 if i == len(shape)-1 else 0), max(w-.2, .02))
             for i, (z, w) in enumerate(shape)]
    for (z, w), (t, u) in zip(inset, inset[1:]):
        if t <= z:
            continue
        m.quad((x1+.06, y0-w, z), (x1+.06, y0+w, z), (x1+.06, y0+u, t), (x1+.06, y0-u, t), BLUE)
        m.quad((x0-.06, y0+w, z), (x0-.06, y0-w, z), (x0-.06, y0-u, t), (x0-.06, y0+u, t), BLUE)
    for x, side in ((x1+.1, 1), (x0-.1, -1)):
        for edge in (left, right):
            for (y, z), (v, t) in zip(edge, edge[1:]):
                k = .1 if y < y0 else -.1
                if m.detail:
                    m.beam((x, y+k, z), (x, v+k, t), .055, BULB, 4)
                else:
                    m.wire((x, y+k, z), (x, v+k, t), .055, BULB)
    for z in (12.6, 17.5, 22.4, 26.6):
        m.box(18.2, -43.5, z, .3, 1.6, .22, IRON)
    m.light(19.6, -45, 19, 7, "ffd59a")
    m.light(17.0, -45.4, 19, 7, "ffd59a")


def front_block(m):
    m.prism(FRONT, 0, ROOF_Z, BRICK, cap=False)
    m.cap(FRONT, ROOF_Z, ROOF)
    pine(m)
    ninth(m)
    # Stone returns close the corner of the top-floor arcade.
    m.box(18.6, -42.85, BASE+6*STOREY-.3, .56, .56, 3.4, STONE, top=False)
    # Plain rear elevations facing the parking lot and the light court.
    end = m.wall((-18, -31.3), (-18, -43))
    end.panel(end.length/2, 0, end.length, ROOF_Z, STUCCO, .04)
    end.box(end.length/2, ROOF_Z, end.length, .4, 1.4, STUCCO, -.2)
    back = m.wall((2.6, -31.3), (-18, -31.3))
    back.panel(back.length/2, BASE, back.length, ROOF_Z-BASE, STUCCO, .04)
    back.box(back.length/2, ROOF_Z, back.length, .4, .8, STUCCO, -.2)
    court = m.wall((2.6, -27.2), (2.6, -31.3))
    court.panel(court.length/2, BASE, court.length, ROOF_Z-BASE, STUCCO, .04)
    m.box(10.7, -26.2, ROOF_Z, 16.1, .4, .9, BRICK, top=TRIM, bottom=False)
    for row in range(7):
        z = BASE+row*STOREY+1.0
        for bay in range(3):
            sash(m, end, 2.3+3.4*bay, z, 1.0, 1.6, occupied(3, bay, row))
        for bay in range(8):
            on = occupied(4, bay, row)
            if m.detail or on:
                sash(m, back, 1.6+2.5*bay, z, 1.0, 1.6, on)
    # Lift rooms, chimneys and small fans.
    m.box(-7.2, -40, ROOF_Z, 9.9, 2.9, 2.95, STUCCO, top=ROOF, bottom=False)
    m.prism([(-15.7, -33.9), (-14, -33.9), (-14, -36.2), (-5.6, -36.2), (-5.6, -31.5), (-15.7, -31.5)],
            ROOF_Z, 34.65, STUCCO, cap=ROOF)
    m.box(-9.6, -29.9, BASE, 2.7, 2.75, 36.8-BASE, STUCCO, top=DECK, bottom=False)
    m.box(-5.3, -32.6, ROOF_Z, .9, 1.4, 5.2, BRICK, top=DECK, bottom=False)
    m.box(-14.6, -33.6, 34.65, 1, .9, 1.3, UNIT)
    m.box(-5.4, -35.7, 34.4, 1, 1.4, 1.1, UNIT)
    # A slim rooftop aerial seen above the 9th Avenue parapet.
    m.wire((13.5, -34, ROOF_Z), (13.5, -34, 35.6), .05, UNIT)
    if m.detail:
        for z, w in ((34.6, 1), (35.1, .8), (35.5, .55)):
            m.wire((13.5-w, -34, z), (13.5+w, -34, z), .03, UNIT)
        for x, y in ((8, -39), (8, -32), (14, -37)):
            m.box(x, y, ROOF_Z, 1.2, 1.2, .7, UNIT, bottom=False)


def balcony(m, x, a, b, z, side, width=1.5):
    """Iron exit landing. `side` points away from the wall."""
    cx = x+side*width/2
    m.box(cx, (a+b)/2, z-.18, width, b-a, .18, IRON)
    if m.detail:
        edge = x+side*(width-.05)
        for h in (.5, 1.05):
            m.wire((edge, a, z+h), (edge, b, z+h), .035, IRON)
        n = max(2, round((b-a)/.9))
        for i in range(n+1):
            y = a+(b-a)*i/n
            m.wire((edge, y, z), (edge, y, z+1.05), .025, IRON)
        for i in range(max(2, round((b-a)/4))+1):
            y = a+.2+(b-a-.4)*i/max(2, round((b-a)/4))
            m.beam((x, y, z-1.1), (edge, y, z-.18), .06, IRON, 4)


def stairs(m, x, a, za, b, zb, side, width=1.4):
    x1, x2 = sorted((x+side*.1, x+side*width))
    if b < a:
        a, za, b, zb = b, zb, a, za
    m.quad((x1, a, za), (x2, a, za), (x2, b, zb), (x1, b, zb), IRON)
    m.quad((x2, a, za-.2), (x1, a, za-.2), (x1, b, zb-.2), (x2, b, zb-.2), IRON)
    m.quad((x2, a, za-.2), (x2, b, zb-.2), (x2, b, zb), (x2, a, za), IRON)
    m.quad((x1, b, zb-.2), (x1, a, za-.2), (x1, a, za), (x1, b, zb), IRON)
    if m.detail:
        edge = x+side*width
        m.wire((edge, a, za+1), (edge, b, zb+1), .035, IRON)
        for i in range(6):
            t = i/5
            y, z = a+(b-a)*t, za+(zb-za)*t
            m.wire((edge, y, z), (edge, y, z+1), .025, IRON)


def hall(m):
    m.prism(HALL, 0, 23.2, BRICK, cap=False)
    # Roof slopes meet over the seats and flatten toward the stage.
    top, tail, end = (0, 2, 28.45), (0, 14, 24.9), (0, 33, 23.25)
    e = [(18.75, -27.2, 23.6), (18.75, 2, 23.6), (18.75, 14, 23.6), (18.75, 33, 23.2)]
    w = [(-18, -27.2, 23.6), (-18, 2, 23.6), (-18, 9.5, 23.6), (-14.6, 9.5, 24.2),
         (-14.6, 14, 23.6), (-14.6, 33, 23.2)]
    m.quad((0, -27.2, 28.45), e[0], e[1], top, ROOF)
    m.quad(w[0], (0, -27.2, 28.45), top, w[1], ROOF)
    for tri in ((top, e[1], e[2]), (top, e[2], tail), (top, w[2], w[1]), (top, w[3], w[2]),
                (top, w[4], w[3]), (top, tail, w[4])):
        m.tri(*tri, ROOF)
    m.quad(tail, e[2], e[3], end, ROOF)
    m.quad(w[4], tail, end, w[5], ROOF)
    m.quad((-18, -27.2, 23.2), (2.6, -27.2, 23.2), (2.6, -27.2, 27.75), (0, -27.2, 28.45), STUCCO)
    m.tri((-18, -27.2, 23.2), (0, -27.2, 28.45), (-18, -27.2, 23.6), STUCCO)
    side = m.wall((18.75, -26), (18.75, 33))
    cornice(m, side, 0, side.length, 22.75, 24.75, .4)
    east = [m.wall((-18, 9.5), (-18, -27.2)), m.wall((-14.6, 33), (-14.6, 9.5)),
            m.wall((-14.6, 9.5), (-18, 9.5)), m.wall((18.75, 33), (-14.6, 33))]
    for w in east:
        w.box(w.length/2, 23.0, w.length, .4, 1.35, BRICK, -.2, top=TRIM)
    # Tall cast-stone screens and iron exit balconies along 9th Avenue.
    for y in (-15, 0, 15):
        s = y+26
        arched(m, side, s, 3.6, 4.4, 7.6, SHADE, .55)
        if m.detail:
            for i in range(-3, 4):
                t = i*.62
                rise = max(0, 2.2**2-t*t)**.5
                side.panel(s+t, 3.6, .2, 5.4+rise, TRIM, .28)
            for z in (4.7, 6.2, 7.7, 9.2):
                side.panel(s, z, 4.2 if z < 9 else 4.3, .2, TRIM, .31)
        side.panel(s, .1, 4, 2.7, DOOR, .1)
    for y, z in ((-22, 12.4), (-13, 12.4), (-3.5, 8.7), (8.5, 8.7), (14, 15.5), (18, 15.5)):
        s = y+26
        if z > 9:
            side.panel(s, z, 1.6, 2.7, TRIM, .27)
            side.panel(s, z, 1.1, 2.2, DOOR, .36)
            if m.detail:
                side.box(s, z+2.6, 2, .35, .25, TRIM, .2)
    X = 18.75
    balcony(m, X, -23.5, -11.5, 12.4, 1)
    stairs(m, X, -11.5, 12.4, -5, 8.7, 1)
    balcony(m, X, -5, 11.5, 8.7, 1)
    balcony(m, X, 13, 19, 15.5, 1)
    stairs(m, X, 19, 15.5, 22, 18.4, 1)
    balcony(m, X, 22, 23.5, 18.4, 1)
    # Exit stairs on the parking lot side.
    balcony(m, -18, -26, -18, 15.6, -1)
    stairs(m, -18, -18, 15.6, -13.5, 12.4, -1)
    balcony(m, -18, -13.5, 8, 12.4, -1)
    stairs(m, -18, 8, 12.4, 17, 4, -1)
    balcony(m, -14.6, 12, 30, 15, -1)
    for y, z in ((-23, 15.6), (-10, 12.4), (1, 12.4)):
        east[0].panel(9.5-y, z, 1.4, 2.2, DOOR, .08)
    east[1].panel(12, 15, 1.4, 2.2, DOOR, .08)
    if m.detail:
        for y in (-20, -9, 2):
            m.column(6, y, 26.7, .35, .9, UNIT, 8)


def stage(m):
    """The lower back house along the south end."""
    m.prism(STAGE, 0, 13.1, BRICK, cap=False)
    m.cap(STAGE, 13.1, ROOF)
    for a, b in zip(STAGE[1:], STAGE[2:]+STAGE[:1]):
        w = m.wall(a, b)
        w.box(w.length/2, 13.1, w.length, .4, 1.2, BRICK, -.2, top=TRIM)
    for x, y, w, d, h in ((-5.5, 35.7, 3, 3.2, 2.3), (-5.6, 38.6, 2.8, 1.8, 1.9),
                          (3.2, 36.9, 6, 1.9, 2.1), (10.5, 36.9, 3, 5.6, 1.75)):
        m.box(x, y, 13.1, w, d, h, UNIT, bottom=False)
    rear = m.wall((18.75, 42.6), (-6.4, 42.6))
    rear.panel(8, .1, 5, 4.4, metal("6e6a62"), .06)
    rear.panel(17, .1, 1.3, 2.3, DOOR, .06)
    for i in range(4):
        rear.panel(3+5.2*i, 8, 1.3, 1.6, ROOM if i == 2 else PANE, .06)


def build(m):
    front_block(m)
    hall(m)
    stage(m)
    marquee(m)
    blade(m)
    # Floor of the light court between the offices and the auditorium.
    m.quad((-18, -31.3, BASE), (2.6, -31.3, BASE), (2.6, -27.2, BASE), (-18, -27.2, BASE), DECK)
    m.wall((-18, -27.2), (-18, -31.3)).panel(2.05, 0, 4.1, BASE, BRICK, 0)
