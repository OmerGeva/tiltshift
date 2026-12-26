"""122 Leadenhall Street. A raking office wedge, its ladder frame and three lift stacks.

Local axes follow the block: the slope faces Leadenhall Street on negative Y.
"""
from art import glass, metal, pavers, rectangle, warm, washed

W, N = 24.25, 26.65           # half width and north face of the main block
LADDER = 16.25                # south edge of the ladder-frame bay
MEGA, FLOOR, TOP = 28, 4, 224
DECK = 220.6

# Paving follows the block and its narrower north core, clear of Undershaft.
GROUND = [(-24.8, -26.9), (24.8, -26.9), (24.8, 27.1), (21.6, 27.1), (21.6, 40.3),
          (-21.4, 40.3), (-21.4, 27.1), (-24.8, 27.1)]

PLACE = dict(name="The Leadenhall Building", at=[-0.0822986, 51.513779], angle=0,
             group="attraction", view=[0, 2, 104, 16.72, 60, -28], detail=60,
             replace=[[(-W, -N), (W, -N), (W, N), (21.2, N), (21.2, 40.1),
                       (-21.2, 40.1), (-21.2, N), (-W, N)]],
             lot=dict(ground=GROUND, surface="plaza"))

GLASS = [glass(c) for c in ("456579", "4b6d82", "486a7e", "507388", "4c7085", "567a8e", "7d959f")]
SIDE = [glass(c) for c in ("3b5563", "415d6b", "3d5967", "456370", "415e6c", "4a6876", "71878f")]
FRAME = metal("a3a9ad")
BRACE = metal("8b9ba5")
LINE = metal("6b8494")
BAND = metal("30383f")
LOUVRE = metal("39424a")
DARK = metal("262d33")
YELLOW = washed("dc9c2c")
LIFT = glass("4c6b78")
LOBBY = glass("33444f")
DECKING = washed("6d7478")
STONE = pavers("aaa9a3")
LIT = [warm("5e7a88"), warm("66818c"), warm("587583")]


def slope(z):
    """South face. Each four metre storey is 750 mm shallower."""
    return -N + .1875*z


def south(u, z, out=0):
    return (u, slope(z)-out, z)


def north(u, z, out=0):
    return (-u, N+out, z)


def east(u, z, out=0):
    return (W+out, u, z)


def west(u, z, out=0):
    return (-W-out, -u, z)


def strip(m, face, a, b, width, tint, out=.12):
    """Flat member between two (u, z) points, with level ends."""
    (u, z), (v, h) = a, b
    r = width/2
    m.quad(face(u-r, z, out), face(u+r, z, out), face(v+r, h, out), face(v-r, h, out), tint)


def pane(m, face, u, v, z, h, tint, out=.12):
    m.quad(face(u, z, out), face(v, z, out), face(v, h, out), face(u, h, out), tint)


def occupied(side, floor, bay):
    """Rooms of two bays, some with only half their lamps on."""
    room = bay//2
    n = (side*37 + floor*floor*17 + room*room*29 + floor*room*11 + floor*5) % 97
    return n < 13 or (n < 27 and (bay + floor) % 2 == 0)


def wedge(m):
    for k in range(1, 8):
        z, h = k*MEGA, min((k+1)*MEGA, DECK)
        a, b = slope(z), slope(h)
        m.quad((-W, a, z), (W, a, z), (W, b, h), (-W, b, h), GLASS[k-1])
        m.quad((W, a, z), (W, LADDER, z), (W, LADDER, h), (W, b, h), SIDE[k-1])
        m.quad((-W, LADDER, z), (-W, a, z), (-W, b, h), (-W, LADDER, h), SIDE[k-1])
        # Expressed joint at every mega level.
        pane(m, south, -W, W, z-.45, z+.55, BAND, .2)
        pane(m, east, slope(z-.45), LADDER, z-.45, z+.55, BAND, .2)
        pane(m, west, -LADDER, -slope(z-.45), z-.45, z+.55, BAND, .2)
        if m.detail:
            pane(m, south, -W, W, z-.12, z+.16, FRAME, .3)

    # The diagrid alternates between thirds and sixths of the width.
    for k in range(1, 8):
        low, high = k*MEGA+.55, min((k+1)*MEGA, TOP)-.45
        down, up = ([-16.17, 0, 16.17], [-W+.4, -8.08, 8.08, W-.4])
        if k % 2 == 0:
            down, up = up, down
        for u in down:
            for v in up:
                if abs(u-v) < 9:
                    strip(m, south, (u, low), (v, high), .75, BRACE)
        for face, sign in ((east, 1), (west, -1)):
            for y in (LADDER-.5, 5.75, -4.75, -15.25):
                if y != LADDER-.5 and y > slope(low):
                    # Columns end where the raking glass crosses them.
                    end = min(high, (y+N)/.1875)
                    strip(m, face, (sign*y, low), (sign*y, end), .65, BRACE)
                foot, start = y-10.5, low
                if y <= slope(high):
                    continue
                if foot < slope(low):
                    t = (y-slope(high))/((y-slope(high))+slope(low)-foot)
                    start = high+(low-high)*t
                    foot = y-10.5*t
                strip(m, face, (sign*foot, start), (sign*y, high), .7, BRACE)

    # Dark glass remains the main surface. These rooms persist in the overview.
    for f in range(42):
        z = MEGA+f*FLOOR
        for j in range(16):
            if occupied(0, f, j):
                u = -24+3*j
                pane(m, south, u+.25, u+2.75, z+1, z+3.3, LIT[(f+j) % 3], .07)
        for s, face in ((1, east), (2, west)):
            sign = 1 if s == 1 else -1
            for j in range(12):
                y = LADDER-.6-3*j
                if y-3 > slope(z+3.3)+.4 and occupied(s, f, j):
                    a, b = sorted((sign*(y-.25), sign*(y-2.75)))
                    pane(m, face, a, b, z+1, z+3.3, LIT[(f+j) % 3], .07)

    if m.detail:
        for f in range(1, 48):
            if f % 7:
                z = MEGA+f*FLOOR
                pane(m, south, -W, W, z-.13, z+.13, LINE, .09)
                pane(m, east, slope(z), LADDER, z-.13, z+.13, LINE, .09)
                pane(m, west, -LADDER, -slope(z), z-.13, z+.13, LINE, .09)
        for j in range(1, 16):
            strip(m, south, (-24+3*j, MEGA+.6), (-24+3*j, TOP-.5), .13, LINE, .1)
        for j in range(1, 13):
            y = LADDER-3*j
            end = min(TOP-1, (y+N)/.1875)
            if end > MEGA+2:
                strip(m, east, (y, MEGA+.6), (y, end), .13, LINE, .1)
                strip(m, west, (-y, MEGA+.6), (-y, end), .13, LINE, .1)
        # Steel nodes at the joints, on the alternating diagrid points.
        for k in range(1, 8):
            for u in ((-16.17, 0, 16.17) if k % 2 else (-8.08, 8.08)):
                pane(m, south, u-1.3, u+1.3, k*MEGA-.8, k*MEGA+.95, FRAME, .36)
            for face, sign in ((east, 1), (west, -1)):
                for y in (5.75, -4.75, -15.25):
                    if y-1 > slope(k*MEGA):
                        pane(m, face, sign*y-1, sign*y+1, k*MEGA-.8, k*MEGA+.95, FRAME, .36)
    # Raking corner trims.
    for x in (-W, W):
        m.beam(south(x, MEGA), south(x, TOP), .3, FRAME, 4)


def ladder(m):
    """East and west ladder frames return round the north corners."""
    for face, a, b in ((east, LADDER, N), (west, -N, -LADDER),
                       (north, -W, -W+10.4), (north, W-10.4, W)):
        pane(m, face, a, b, 0, TOP-.8, LOUVRE, 0)
        for u in (a+.55, b-.55):
            strip(m, face, (u, 0), (u, TOP-.8), 1.1, FRAME, .4)
        mid = (a+b)/2
        for f in range(56):
            z = f*FLOOR
            if m.detail or face is not north or f >= 28:
                for u, v in ((a+1.2, mid-.25), (b-1.2, mid+.25)):
                    if m.detail:
                        m.beam(face(u, z+.45, .38), face(v, z+3.7, .38), .34, FRAME, 4)
                    else:
                        strip(m, face, (u, z+.45), (v, z+3.7), .62, FRAME, .3)
            if m.detail or f % 7 == 0:
                h = .7 if f % 7 == 0 else .36
                pane(m, face, a+1.1, b-1.1, z, z+h, FRAME, .33)
    # Central north wall. Open braces frame the plant floors above the terrace.
    pane(m, north, -W+10.4, W-10.4, 0, DECK, DARK, 0)
    for u in (-13.85, 0, 13.85):
        strip(m, north, (u, 188), (u, TOP-.8), .8, FRAME, .4)
    for u, v in ((-6.9, -13.85), (-6.9, 0), (6.9, 0), (6.9, 13.85)):
        strip(m, north, (u, 188), (v, TOP-.8), .8, FRAME, .42)
    if m.detail:
        for z in range(192, 221, 4):
            pane(m, north, -13.8, 13.8, z, z+.3, LINE, .15)


def roof(m):
    back = slope(DECK)
    m.cap([(-W, back), (W, back), (W, N), (-W, N)], DECK, DECKING)
    # A thin rim with inner faces. The crest reaches 224 m.
    inner, crest = slope(TOP)+.9, slope(TOP)
    m.quad((-W, back, DECK), (W, back, DECK), (W, crest, TOP), (-W, crest, TOP), GLASS[6])
    m.quad((W, inner, DECK), (-W, inner, DECK), (-W, inner, TOP), (W, inner, TOP), LOUVRE)
    m.quad((-W, crest, TOP), (W, crest, TOP), (W, inner, TOP), (-W, inner, TOP), FRAME)
    m.box(0, N-.45, TOP-1, 2*W+.8, 1.1, 1, FRAME)
    for x in (-W+.45, W-.45):
        m.box(x, (crest+N)/2, TOP-1, 1.1, N-crest, 1, FRAME)
        m.box(x, (crest+N)/2, DECK, .5, N-crest, TOP-1-DECK, LOUVRE, top=False, bottom=False)
    m.box(0, N-.5, DECK, 2*W-1, .4, TOP-1-DECK, LOUVRE, top=False, bottom=False)
    # Plant housing between two parked maintenance cranes.
    m.box(-1, 21.6, DECK, 5.8, 4.2, 3.1, washed("b5aa9b"))
    for s in (-1, 1):
        m.box(s*7-1, 20.9, DECK, 3.6, 3, 2.5, metal("46565f"))
        m.box(s*13-1, 20.5, DECK+1.9, 11.5, 1.1, 1.1, metal("536672"))
        if m.detail:
            m.box(s*18.5-1, 21.2, DECK+1, 2.8, .6, .7, metal("536672"))
            m.box(s*12-1, 23.4, DECK, 8, .7, 1.1, washed("b8793f"))
        for i in range(4 if m.detail else 2):
            step = 1.45 if m.detail else 2.9
            m.column(s*(W-2.2-i*step), 18, DECK, .55, 2.9, metal("a59f93"), 8 if m.detail else 5, cap=DARK)


def shaft(m, a, b, y, top, vents):
    """Glazed scenic lifts with the yellow steel showing at the skin."""
    x, w, d = (a+b)/2, b-a, y-30.7
    m.box(x, 30.7+d/2, 5, w, d, top-5, LIFT, top=glass("5d7780"))
    walls = m.walls(rectangle(x, 30.7+d/2, w, d))
    for i, wall in enumerate(walls):
        if i == 0:
            continue
        L = wall.length
        # The inner half of each stack is the dark lobby side.
        if i in (1, 3):
            wall.panel(L*.2 if i == 1 else L*.8, 5, L*.4, top-5, DARK, .06)
        count = max(1, round(L/5.3))
        spans = [L*j/count for j in range(count+1)]
        for s in spans:
            wall.panel(min(max(s, .25), L-.25), 5, .42, top-5, YELLOW, .16)
        for z in range(12, int(top)-1, 8 if m.detail else 16):
            wall.panel(L/2, z, L, .42, YELLOW, .13)
        if m.detail:
            for z in range(8, int(top)-1, 8):
                wall.panel(L/2, z, L, .16, LINE, .12)
        if i == 2:
            for j in range(count):
                s = (spans[j]+spans[j+1])/2
                for f in range(int(top)//8):
                    if (j*5+f*7+int(a)*3+f*j) % 13 < 2:
                        wall.panel(s, 8.7+f*8, 2.1, 2.5, LIT[f % 3], .2)
                if m.detail:
                    # Yellow lattice and stopped cars behind the shaft glass.
                    for f in range(int(top-12)//8):
                        a0, a1 = spans[j]+.4, spans[j+1]-.4
                        if (f+j) % 2:
                            a0, a1 = a1, a0
                        m.quad(wall.pt(a0-.11, 12.4+f*8, .1), wall.pt(a0+.11, 12.4+f*8, .1),
                               wall.pt(a1+.11, 19.9+f*8, .1), wall.pt(a1-.11, 19.9+f*8, .1), YELLOW)
                    car = 20+(j*41+int(a)*23) % int(top-30)
                    wall.panel(s, car, 1.8, 2.7, washed(("bd4c32", "4d8a5b", "d4b23c")[j % 3]), .22)
                    for z in vents:
                        wall.panel(s, z, 1.25, 4.4, DARK, .24)
    m.box(x, 30.7+d/2, top, w+.2, .35, .4, BAND)


def core(m):
    # Low, middle and high rise lifts finish at different heights.
    shaft(m, -21.2, -5, 40.1, 119, (13.6, 111))
    shaft(m, -5, 8.2, 40.1, 56, (13.6, 48))
    shaft(m, 8.2, 21.2, 38.2, 196, (13.6, 188))
    # Entrance level sits back below the overhanging shafts.
    m.box(0, 34.6, .12, 40, 7.4, 4.9, LOBBY, top=False, bottom=False)
    for x in (-20.4, -13, -5, 1.6, 8.2, 14.7, 20.4):
        m.box(x, 39.1 if x < 8.3 else 37.4, .12, .6, .6, 4.9, YELLOW, top=False, bottom=False)
    # Lobby neck and its paved terrace.
    m.box(0, 28.7, 5, 16.5, 4.1, 183, LOBBY, top=washed("a7a59d"), bottom=False)
    m.box(1.6, 33.2, 56, 13.2, 5, 132, LOBBY, top=washed("a7a59d"), bottom=False)
    for f in range(45):
        if f*7 % 11 < 4:
            m.quad((-8.3, 30, 9+f*4), (-8.3, 27.6, 9+f*4), (-8.3, 27.6, 11+f*4), (-8.3, 30, 11+f*4), LIT[f % 3])
    if m.detail:
        for x, y, w, d in ((-5, 29, 3, 1.6), (5, 33, 2.4, 1.6)):
            m.box(x, y, 188, w, d, .9, metal("4b555b"))
        m.box(1.6, 35.6, 188.1, 13, .12, 1, LOUVRE)
        for z in range(60, 186, 8):
            m.quad((8.2, 35.76, z), (-5, 35.76, z), (-5, 35.76, z+.25), (8.2, 35.76, z+.25), LINE)


def galleria(m):
    """Seven storeys open to the street under the offices."""
    m.prism(GROUND, 0, .12, STONE)
    z = MEGA-.4
    m.quad((-W, LADDER, z), (W, LADDER, z), (W, slope(z), z), (-W, slope(z), z), metal("596168"))
    m.quad((W, LADDER, 0), (-W, LADDER, 0), (-W, LADDER, z), (W, LADDER, z), DARK)
    m.quad((-W, LADDER, .1), (W, LADDER, .1), (W, LADDER, z), (-W, LADDER, z), LOBBY)
    # Reception decks hang inside the open frame.
    for h, y, w in ((9, 8.5, 38), (15, 10, 40), (21, 11, 42)):
        m.box(0, (y+LADDER)/2, h, w, LADDER-y, .55, metal("596268"))
        if m.detail:
            m.box(0, y+.1, h+.55, w, .1, 1, glass("8fa6ae"), bottom=False)
            for j in range(12):
                m.box(-w/2+w*(j+.5)/12, LADDER-.18, h+.55, .16, .2, 5.4, LINE, top=False, bottom=False)
        for j in range(7):
            if (j*3+h) % 5 < 3:
                m.quad((-17+5*j, 16.1, h+1), (-13.7+5*j, 16.1, h+1),
                       (-13.7+5*j, 16.1, h+3.6), (-17+5*j, 16.1, h+3.6), LIT[j % 3])
    for x in (-5, 5):
        m.beam((x, -8, .3), (x, 9, 9.2), .75, YELLOW, 4)
        if m.detail:
            for d in (-.75, .75):
                m.beam((x+d, -8, 1.5), (x+d, 9, 10.4), .1, DARK, 4)
            m.box(x, -8.6, .12, 2.1, 1.8, .4, metal("5a6166"))
    r, n = .72, 4
    for u, v in ((-16.17, -W+.7), (-16.17, -8.08), (0, -8.08), (0, 8.08), (16.17, 8.08), (16.17, W-.7)):
        m.beam((v, -N+.8, .1), (u, slope(MEGA)+.8, MEGA), r, FRAME, n)
    for x in (-W+.75, W-.75):
        for y in (LADDER-.7, 5.75, -4.75, -15.25):
            m.beam((x, y-10.5, .1), (x, y, MEGA), r, FRAME, n)
            if y < LADDER-1:
                m.beam((x, y, .1), (x, y, MEGA), r*.85, FRAME, n)
    for x in (-8, 8):
        m.beam((x, -4.75, .1), (x, -4.75, MEGA), .6, FRAME, 6 if m.detail else 4)
    if m.detail:
        for j in range(1, 8):
            m.box(0, slope(MEGA)+4.6*j, 26.7, 2*W-1, .4, .8, BRACE, top=False)
    # Slatted canopy over the southern entrance.
    a, b = slope(MEGA)-6.4, slope(MEGA)
    for x in (-W, -W/3, W/3, W):
        m.box(x, (a+b)/2, 27.1, .5, b-a, .7, FRAME)
    count = 9 if m.detail else 4
    for j in range(count):
        y = a+(b-a)*j/count+.35
        m.box(0, y, 27.8, 2*W+.5, .42 if m.detail else .8, .22, metal("7f8a90"))
    for x, y in ((-14, -8), (14, -8), (0, -17), (0, 3)):
        m.light(x, y, 7, 13, "ffd9a2")


def build(m):
    galleria(m)
    wedge(m)
    ladder(m)
    roof(m)
    core(m)
