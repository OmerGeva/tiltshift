"""A limestone campanile carried east over its neighbor, with an off-center crown."""
from art import ashlar, brass, circle, glass, metal, rectangle, warm

PLACE = dict(name="520 Park Avenue", at=[-73.9700238, 40.76403084], angle=-28.831,
             group="tower", order=158, detail=84, view=[4, 0, 124, 17.2, 54, -4],
             anchor=[0, 0, 238.1], replace=[[0.05, -0.12, 9, 9]])

STONE, SHADE, TRIM = ashlar("f1e8d6"), ashlar("d0c6b2"), ashlar("faf3e5")
PANE, ROOM = glass("667c89"), warm("6b808b")
IRON, BRONZE, COPPER = metal("4c4b47"), brass("6f5a40"), metal("66534a")

WEST, STEP, EAST = -9.1, 9.1, 18.2      # The bay past STEP hangs over the Grolier Club
SOUTH, NORTH = -5.8, 10.1               # The street base continues south to -10.4
HOMES, FLOORS, RISE = 47.2, 40, 3.945   # Regular storeys end at 205 m
SHOULDER, CROWN, TOP = 202.8, 217, 238.05


def block(m, x, x2, y, y2, z, top, paint=STONE, **kw):
    m.box((x+x2)/2, (y+y2)/2, z, x2-x, y2-y, top-z, paint, **kw)


def opening(w, s, z, width, h, key, out=.05, dark=False):
    """One window. The same rooms are occupied at both detail levels."""
    on = not dark and (key*key*7+key*29) % 101 < 24
    w.panel(s, z, width, h, ROOM if on else PANE, out)
    if not w.model.detail:
        return
    w.panel(s, z-.2, width+.3, .2, TRIM, out+.08)
    if width > 2:
        for side in (-1, 1):
            w.panel(s+side*width*.27, z, .13, h, TRIM, out+.04)
        w.panel(s, z+h*.74, width, .12, TRIM, out+.05)


def flutes(w, z, h, pitch=.95, out=.03):
    """The closely ribbed parapet used at each setback."""
    if w.model.detail:
        n = max(2, round(w.length/pitch))
        for i in range(n):
            w.panel(w.length*(i+.5)/n, z, w.length/n*.4, h, SHADE, out)


def balcony(w, s, z, width, depth):
    w.box(s, z-.3, width, depth, .3, TRIM, depth/2)
    if w.model.detail:
        for h in (.12, .98):
            w.box(s, z+h, width, .07, .08, IRON, depth-.08)
        n = max(3, round(width/.75))
        for i in range(n+1):
            w.panel(s+width*(i/n-.5), z, .07, 1, IRON, depth-.03)


def oriel(m, w, s, width, first, last, key):
    """A canted limestone bay, glazed in two-storey groups."""
    half = width/2
    ring = [w.xy(s-half), w.xy(s-half+1.05, 1.05), w.xy(s+half-1.05, 1.05), w.xy(s+half)]
    z, top = HOMES+first*RISE, HOMES+last*RISE-.35
    m.prism(ring, z, top, STONE, TRIM, bottom=True)
    for side, f in enumerate(m.walls(ring)[:3]):
        for i in range(first, last):
            low = (i-first) % 2 == 0
            base = HOMES+i*RISE+(.95 if low else .45)
            opening(f, f.length/2, base, f.length-(.5 if side == 1 else .3), 2.75, key+i*3+side//2)
            if m.detail and low and i+1 < last:
                f.panel(f.length/2, base+2.8, f.length-.4, .52, TRIM, .12)


def street(m):
    block(m, WEST, STEP, -10.4, NORTH, -3, 21.4)
    walls = m.walls(rectangle(0, -.15, 18.2, 20.5))
    front, back = walls[0], walls[2]
    for w in walls:
        for z, h, out in ((8.5, .5, .2), (20.7, .7, .35)):
            w.box(w.length/2, z, w.length+out, .3, h, TRIM, out/2)
    # Balustrade in front of the 4.6 m setback
    block(m, WEST, STEP, -10.4, -10.05, 21.4, 22.45, TRIM)
    for x in (WEST, STEP-.35):
        block(m, x, x+.35, -10.05, SOUTH, 21.4, 22.45, TRIM)
    flutes(front, 21.55, .7, .62)
    for k, s in enumerate((4.9, 13.3)):
        front.arch(s, .1, 4.5, 7.3, TRIM, .07, 10 if m.detail else 5)
        front.arch(s, .1, 3.5, 6.6, ROOM if k else glass("4d4a43"), .13, 10 if m.detail else 5)
        if m.detail:
            front.panel(s, .1, 2.1, 3.5, BRONZE, .18)
            front.panel(s, 3.9, 3.5, .18, BRONZE, .2)
            for side in (-1, 1):
                front.box(s+side*2.9, 3.1, .32, .32, 1.5, warm("c2a877"), .3)
    for s in (4, 9.1, 14.2):
        front.panel(s, 9.2, 3.2, 5.7, TRIM, .09)
        opening(front, s, 9.5, 2.4, 5, 9, .16)
        front.box(s, 15.1, 3.7, .5, .3, TRIM, .25)
        opening(front, s, 16.4, 2, 3.5, 5, .06, True)
    front.box(13.3, 4.35, 5, 2.7, .4, BRONZE, 1.45)
    m.light(*front.xy(13.3, 1.7), 3.9, 5, "ffc983")
    # Paved garden and trellis behind the lobby
    for s in (3.5, 9.1, 14.7):
        back.arch(s, .2, 3.4, 6.6, PANE, .08, 9 if m.detail else 4)
    block(m, WEST+.1, STEP-.3, NORTH, 20.1, -.6, .12, "cfc9bb", bottom=False)
    block(m, WEST+.1, STEP-.3, 19.6, 20.1, .12, 5.2, "6d8a72")
    block(m, WEST+.6, STEP-.8, 18.1, 19.6, .12, .9, TRIM)
    for x in (-6.4, -2.2, 2.2, 6.4):
        m.tree(x, 18.7, .9, 6.2, "birch")
    if m.detail:
        for x in (-5, 0, 5):
            m.cap(circle(x, 14, 1.15, 14), .2, glass("738b91"))


def shaft(m):
    main = rectangle(0, (SOUTH+NORTH)/2, STEP-WEST, NORTH-SOUTH)
    m.prism(main, 21.4, CROWN, STONE, SHADE)
    bay = [(STEP-.2, SOUTH+.4), (EAST, SOUTH+.4), (EAST, NORTH-.4), (STEP-.2, NORTH-.4)]
    m.prism(bay, 25, SHOULDER, STONE, "bcb4a4", bottom=True)
    south, east, north, west = m.walls(main)
    south2, east2, north2, _ = m.walls(bay)

    # Tall rooms between the street base and the first homes
    for w in (south, north):
        for j, s in enumerate((2.8, 5.5, 9.1, 12.7, 15.4)):
            width = 2.05
            opening(w, s, 23.6, width, 3.9, 5, dark=True)
            opening(w, s, 30, width, 3.4, 5, dark=True)
            opening(w, s, 36.3, width, 6.2, 5, dark=True)
            if m.detail:
                w.panel(s, 43.5, width, 1.1, SHADE, .05)
    for w in (south2, north2):
        c = w.length/2+(.1 if w is south2 else -.1)
        w.arch(c, 25.9, 6.1, 8.7, TRIM, .06, 12 if m.detail else 6)
        w.arch(c, 26.2, 5.3, 8, PANE, .11, 12 if m.detail else 6)
        if m.detail:
            for d in (-.9, .9):
                w.panel(c+d, 26.2, .14, 7.4, TRIM, .16)
            w.panel(c, 31.3, 5.3, .16, TRIM, .17)
        w.panel(c, 36, 3.6, 8.9, TRIM, .06)
        opening(w, c, 36.4, 2.9, 8.1, 5, .1, True)

    for w in (south, south2, east2, north2, north, west):
        for z in (34.8, 46.1):
            w.box(w.length/2, z, w.length+.2, .3, .5, TRIM, .1)

    # Window columns change width halfway up, following the apartment plans
    low = ((2.7, 2.7), (6.1, 1.05), (8.4, 1.45), (11.7, 2.7), (15, 1.05))
    high = ((3.1, 2.5), (6.2, 1), (9.1, 2.5), (12, 1), (15.1, 2.5))
    rear = ((3.3, 2.7), (8.1, 2.7), (12.7, 2.7), (16, 1.1))
    side = ((2.4, 1.3), (13.5, 1.3))
    for i in range(FLOORS):
        z = HOMES+i*RISE+.9
        for f, (w, plan) in enumerate(((south, low if i < 21 else high), (north, rear), (west, side),
                                       (east2, ((2.2, 1.2), (4.7, 1.2))))):
            for j, (s, width) in enumerate(plan):
                opening(w, s, z, width, 2.35, i*41+f*17+j*13)
        if m.detail and i in (5, 13, 21, 29):
            for w in (south, north):
                w.panel(w.length/2, z-.75, w.length, .2, SHADE, .04)
    # Two-storey framed windows with balconettes
    for s, width in (high[0], high[2], high[4]):
        z = HOMES+26*RISE
        for d in (-1, 1):
            south.box(s+d*(width/2+.3), z+.5, .36, .3, 7.2, TRIM, .15)
        south.box(s, z+7.6, width+1.1, .4, .35, TRIM, .2)
        balcony(south, s, z+.6, width+1, .8)

    for k, (w, s, width) in enumerate(((south2, 4.75, 6.6), (north2, 4.55, 6.6), (east2, 10, 6))):
        oriel(m, w, s, width, 0, 20, 100+k*37)
        oriel(m, w, s, width, 21, 39, 107+k*37)
        opening(w, s, HOMES+20*RISE+.6, 2.2, 2.7, 60+k)
        balcony(w, s, HOMES+20*RISE+.3, 3.6, 1.1)
    for i in range(32, 39):
        balcony(north, 10.4, HOMES+i*RISE+.35, 8.6, 1.5)
    # Corner pilasters keep the shaft crisp from a distance
    for w in (south, north, west):
        for s in (.45, w.length-.45):
            w.panel(s, 46.6, .9, CROWN-47.4, TRIM, .03)
    return south, east, north, west


def pavilion(m):
    """The low copper roof on the eastern terrace, beside the crown."""
    ring = [(STEP+.2, SOUTH+.6), (EAST-.2, SOUTH+.6), (EAST-.2, NORTH-.6), (STEP+.2, NORTH-.6)]
    for w in m.walls(ring)[:3]:
        w.box(w.length/2, SHOULDER, w.length, .35, .95, TRIM)
        flutes(w, SHOULDER+.1, .7, .8, .2)
    x, y, wide, deep = 12.7, 2.15, 6.4, 10.2
    m.box(x, y, SHOULDER, wide, deep, 3.5, STONE, bottom=False)
    for i, w in enumerate(m.walls(rectangle(x, y, wide, deep))[:3]):
        n = 3 if i == 1 else 2
        for j in range(n):
            opening(w, w.length*(j+.5)/n, SHOULDER+.4, w.length/n-1, 2.6, 60+i*4+j)
    m.box(x, y, SHOULDER+3.5, wide+1, deep+1, .4, TRIM)
    z = SHOULDER+3.9
    eave = rectangle(x, y, wide+.8, deep+.8)
    m.prism(eave, z, z+1.9, COPPER, roof=rectangle(x, y, 1.6, 5.4))
    m.box(x, y, z+1.8, 1.1, 1.1, .8, TRIM, bottom=False)


def loggia(m, w, posts, top):
    """An open screen: a solid dado, tall voids, pilasters and a deep lintel."""
    span = w.length
    w.box(span/2, CROWN+.9, span, .9, 4.6, STONE, -.45)
    w.box(span/2, top-3.4, span, .9, 3.4, STONE, -.45)
    for s in (.75, span-.75):
        w.box(s, CROWN+5.5, 1.5, .9, top-CROWN-8.9, STONE, -.45, top=False)
    for s in posts:
        w.box(s, CROWN+.9, 1.15, 1.1, top-CROWN-4.3, TRIM, -.3, top=False)
        if m.detail:
            for d in (-.3, 0, .3):
                w.panel(s+d, CROWN+1.1, .1, top-CROWN-4.8, SHADE, .28)
    if m.detail:
        cuts = [1.5, *posts, span-1.5]
        for a, b in zip(cuts, cuts[1:]):
            for t in (.3, .7):
                w.panel(a+(b-a)*t, CROWN+1.5, .5, 3.2, SHADE, .03)
    wall = m.wall(w.xy(0, .02), w.xy(span, .02))
    flutes(wall, top-1.05, .85)


def crown(m, south, east, north, west):
    # Triple-height penthouse windows and their continuous balcony
    for f, w in enumerate((south, north, west)):
        cells = (3.1, 9.1, 15.1) if f < 2 else (3.6, 12.3)
        for j, s in enumerate(cells):
            w.panel(s, 205.2, 3.2, 9.1, TRIM, .05)
            opening(w, s, 205.4, 2.4, 8.5, 71+f*4+j, .1)
        if f < 2:
            for s in (6.1, 12.1):
                opening(w, s, 205.4, .95, 3.6, 5, dark=True)
            balcony(w, 9.1, 205.3, 15.6, 1)
        w.box(w.length/2, 215.2, w.length+.4, .35, .35, TRIM, .12)
        flutes(w, 215.7, 1.2)
    # Four chimneys, the eastern pair standing just past the shaft
    for x, x2 in ((-9, -5.9), (6.9, 10)):
        for y, y2 in ((SOUTH+.35, SOUTH+3.75), (NORTH-3.75, NORTH-.35)):
            block(m, x, x2, y, y2, CROWN if x < 0 else SHOULDER, TOP, bottom=False)
            if x > 0:
                block(m, x2, x2+.75, y+.3, y2-.3, SHOULDER, 224, bottom=False)
            for w in m.walls(rectangle((x+x2)/2, (y+y2)/2, x2-x, y2-y)):
                flutes(w, TOP-1.45, 1.35, .62)
    for a, b in (((-7.8, SOUTH+.1), (7.6, SOUTH+.1)), ((7.6, NORTH-.1), (-7.8, NORTH-.1))):
        w = m.wall(a, b)
        loggia(m, w, (w.length*.36, w.length*.64), 235)
    for a, b in (((9.3, SOUTH+3.6), (9.3, NORTH-3.6)), ((-8.4, NORTH-3.6), (-8.4, SOUTH+3.6))):
        loggia(m, m.wall(a, b), (), 230.4)
    # Plant within the open crown
    m.cap(rectangle(.3, 2.15, 17, 14.2), CROWN+2.2, "77736b")
    deck = CROWN+2.2
    for x, y in ((.1, .7), (3.9, -.4)):
        m.column(x, y, deck+1, 1.75, 5.6, "8b7d6c", 14 if m.detail else 8, cap=False)
        m.column(x, y, deck+6.6, 1.95, 1.5, "b7a182", 14 if m.detail else 8, upper=.05)
    m.box(-3.2, 2.2, deck, 2.6, 3, 4.6, "cdcbc2", bottom=False)
    m.box(2.2, 5.55, deck, 5.8, 2.9, 3.4, "a9aaa5", bottom=False)
    if m.detail:
        for x in (.8, 3.6):
            m.column(x, 5.55, deck+3.4, 1.15, .4, "505b61", 14)
            m.column(x, 5.55, deck+3.8, .35, .1, "c6cac8", 8)


def build(m):
    street(m)
    walls = shaft(m)
    pavilion(m)
    crown(m, *walls)
