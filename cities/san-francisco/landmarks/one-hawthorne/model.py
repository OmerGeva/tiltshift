"""One Hawthorne, 1 Hawthorne Street. Original geometry in metres.

+Y faces Howard Street and -X faces Hawthorne Street. Heights are above a
9.2 m ground datum. See source.json for measurements and estimates.
"""
from art import glass, metal, warm, window

PLACE = dict(
    name="One Hawthorne", at=[-122.3989049, 37.7857732], angle=44.95,
    group="building", order=80, view=[0, 0, 40, 18.15, 58, 92], detail=54,
    replace=[[[-10.9, -22.1], [16.8, -22.1], [16.8, -8.3], [7.4, -8.3], [7.4, 26.6], [-10.9, 26.6]]],
)

TAN, PALE, JOINT = "d9bf98", "eee6d6", "b39a77"
PIER, END = "92938e", "d6c3a4"
SKIN, LOW, DARK = glass("608a9d"), glass("4a7480"), glass("35505c")
PANES = [glass("6993a5"), glass("739da9"), glass("5b8396")]
BLIND = glass("8db0b4")
ROOM = [window("86a5ae"), warm("86a3ad")]
FRAME, FIN = metal("b4bdc0"), metal("c5cccd")
SLAB, RAIL = "8b9294", glass("a9c6cc")
DECK, WHITE, PLANT, SCREEN = "d3cdc1", "e6e4dd", "5e7a4c", metal("8d9698")

F2, STEP = 4.6, 2.9                       # floors 2 to 8
CORNICE, TERRACE = 11.05, 25.45           # tops of the two stone blocks
F10, RISE = 28.35, 2.975                  # floors 10 to 24
HANG, ROOF, RIM = 13.5, 73.4, 74.5
W = -11.6                                 # Hawthorne Street glass line
BACK = [(W, -22), (16, -22), (16, -8.35), (7.4, -8.35), (7.4, .6), (5.45, .6),
        (5.45, 7.2), (7.4, 7.2), (7.4, 20.6)]
FRONT = [(7.4, 20.6), (2.7, 20.2), (W, 22.3)]


def pick(face, floor, bay):
    n = (face*7919 + floor*104729 + bay*1299709 + floor*bay*613 + 91) & 0xffffffff
    n = ((n ^ (n >> 7))*2654435761) & 0xffffffff
    return (n >> 16) % 100, (n >> 9) % 3


def skin(m, path, lo, hi, paint):
    for (a, b), (c, d) in zip(path, path[1:]):
        m.quad((a, b, lo), (c, d, lo), (c, d, hi), (a, b, hi), paint)


def inset(ring, d):
    """Move the edges of a counterclockwise ring inwards."""
    out = []
    for i, (x, y) in enumerate(ring):
        (a, b), (c, e) = ring[i-1], ring[(i+1) % len(ring)]
        p, q = ((x-a)**2+(y-b)**2)**.5, ((c-x)**2+(e-y)**2)**.5
        u, v = ((x-a)/p, (y-b)/p), ((c-x)/q, (e-y)/q)
        k = d/(1+u[0]*v[0]+u[1]*v[1])
        out.append((x-(u[1]+v[1])*k, y+(u[0]+v[0])*k))
    return out


def rim(m, ring, deck, top, paint, wide=.35, floor=DECK):
    """A sunken roof behind a parapet. The outside wall is drawn elsewhere."""
    inner = inset(ring, wide)
    m.cap(inner, deck, floor)
    m.sides(inner[::-1], deck, inner[::-1], top, paint)
    m.cap(ring, top, paint, [inner[::-1]])


def stone(m, wall, face, bays, floors):
    """Paired windows, joined two storeys at a time by pale spandrels."""
    step = wall.length/bays
    wide = step*.68
    groups = [floors[i:i+2] for i in range(0, len(floors), 2)]
    for b in range(bays):
        s = (b+.5)*step
        for g in groups:
            z, top = F2+g[0]*STEP+.42, F2+g[-1]*STEP+2.55
            wall.panel(s, z, wide, top-z, PALE, .04)
            if m.detail:
                wall.box(s, z-.13, wide+.2, .2, .14, PALE, .1)
        for f in floors:
            for k in (0, 1):
                on, tone = pick(face, f, b*2+k)
                x, w = s+(k-.5)*(wide/2+.06), wide/2-.24
                z = F2+f*STEP+.48
                wall.panel(x, z, w, 2.03, ROOM[tone & 1] if on < 15 else LOW, .07)
                if m.detail:
                    if k:
                        wall.panel(x, z+.5, w, .09, FRAME, .1)
                    wall.panel(x, z+1.96, w, .1, "6f6a5e", .1)
        if m.detail and b:
            wall.panel(b*step, F2, .06, floors[-1]*STEP+STEP, JOINT, .04)
    if m.detail:
        for g in groups:
            wall.panel(wall.length/2, F2+g[-1]*STEP+STEP-.08, wall.length, .07, JOINT, .03)


def tower(m, wall, face, bays, z, floors, rise=RISE, skip=()):
    """Full-height panes. The same rooms are occupied at both scales."""
    step = wall.length/bays
    for f in range(floors):
        y = z+f*rise
        for b in range(bays):
            if b in skip:
                continue
            on, tone = pick(face, f, b)
            if on < 13:
                paint = ROOM[tone & 1]
            elif on > 82:
                paint = BLIND
            elif m.detail:
                paint = PANES[tone]
            else:
                continue
            wall.panel((b+.5)*step, y+.5, step-.1, rise-.62, paint, .05)
        if m.detail or f % 2 == 0:
            wall.panel(wall.length/2, y-.09, wall.length, .18, FRAME, .09)
    if m.detail:
        for b in range(1, bays):
            wall.panel(b*step, z, .09, floors*rise, FRAME, .08)


def balcony(m, wall, s, width, z, depth=1.05, rail=True):
    wall.box(s, z-.24, width, depth, .24, SLAB, depth/2)
    if not rail:
        return
    if m.detail:
        wall.box(s, z, width, .05, 1.08, RAIL, depth-.05)
        for e in (-1, 1):
            wall.box(s+e*(width/2-.03), z, .05, depth, 1.08, RAIL, depth/2)
        wall.box(s, z+1.08, width, .08, .05, FRAME, depth-.05)
    else:
        wall.panel(s, z, width, 1.1, RAIL, depth)


def bases(m):
    # Howard Street block, eight floors.
    south = [(W+.1, -22), (W+.1, 8.7)][::-1]
    skin(m, [(7.4, 20.6), (7.4, 26.35)], -2, TERRACE+.6, END)
    front = [(7.4, 26.35), (-11.4, 26.35), (-11.4, 12.6), (-10.4, 12.6)]
    skin(m, front, 4.4, TERRACE+.6, TAN)
    skin(m, front, -2, 4.4, PIER)
    skin(m, [(-10.4, 12.6), (-10.4, 8.7)], -2, TERRACE+.6, DARK)
    rim(m, [(-10.4, 8.7), (7.4, 8.7)] + front, TERRACE, TERRACE+.6, TAN)
    howard, corner = m.wall(front[0], front[1]), m.wall(front[1], front[2])
    stone(m, howard, 1, 4, list(range(7)))
    stone(m, corner, 2, 3, list(range(7)))
    # Entrance block, three floors, with the glazed floor set back above it.
    skin(m, [(-10.4, 8.7)] + south, -2, CORNICE, TAN)
    m.cap([(-11.5, -22), (-10.4, -22), (-10.4, 8.7), (-11.5, 8.7)], CORNICE, PALE)
    hawthorne = m.wall(*south)
    stone(m, hawthorne, 3, 7, [0, 1])

    # Tall shop windows between grey stone piers.
    for wall, n, face in ((howard, 4, 4), (corner, 3, 5)):
        step = wall.length/n
        for b in range(n):
            s, low = (b+.5)*step, -.35 if face == 4 else -.1
            on = (b+face) % 3 == 1
            wall.panel(s, low, step-1.25, 3.0-low, ROOM[1] if on else DARK, .05)
            wall.panel(s, 3.2, step-1.25, .95, DARK, .05)
            if m.detail:
                wall.panel(s, low, .1, 3.0-low, FRAME, .09)
                wall.box(s, 3.0, step-1.2, .16, .16, FRAME, .1)
                wall.box(b*step+.5, 2.4, .16, .2, .7, "3c4042", .14)
    # Lobby, service doors and the long entrance canopy, left unlettered.
    step = hawthorne.length/7
    for b in range(7):
        s = (b+.5)*step
        lobby = 1 <= b <= 3
        paint = ROOM[1] if lobby else (DARK, "77786f")[b > 4]
        hawthorne.panel(s, .15 if b < 5 else .45, step-1.1, 3.1 if b < 5 else 2.9, paint, .05)
        if m.detail and lobby:
            for k in (-.5, .5):
                hawthorne.panel(s+k*1.6, .15, .1, 3.1, FRAME, .09)
    m.box(-12.35, -2, 3.42, 1.7, 12, .42, "4b5052", top="7c8385")
    if m.detail:
        for k in range(9):
            m.box(-12.35, -7.6+k*1.4, 3.36, 1.5, .1, .07, FRAME)
    m.light(-12.6, -2, 3.2, 7, "ffcf96")
    # Balconies in the slot between the two stone blocks.
    slot = m.wall((-10.4, 12.6), (-10.4, 8.7))
    for k in range(8):
        z = F2+k*STEP + (.5 if k == 7 else 0)
        balcony(m, slot, 1.95, 3.6, z, 2.15)
        if m.detail and k < 7:
            on, tone = pick(6, k, 0)
            slot.panel(1.95, z+.1, 2.6, 2.2, ROOM[tone & 1] if on < 20 else LOW, .05)


def shaft(m):
    skin(m, BACK, -2, RIM, END)
    # The glass sits over recessed floors, so its underside shows.
    soffit = [(W, 8.7), (7.4, 8.7), (7.4, 20.6), (2.7, 20.2), (W, 22.3)]
    skin(m, [(7.4, 19.2), (2.7, 19.0), (-10.4, 20.9), (-10.4, 8.7), (W, 8.7)], TERRACE, F10, DARK)
    m.cap(soffit[::-1], F10, SLAB)
    skin(m, [(-10.4, 8.7), (-10.4, -21), (W, -21)], CORNICE, HANG, DARK)
    m.cap([(W, -21), (W, 8.7), (-10.4, 8.7), (-10.4, -21)], HANG, SLAB)
    skin(m, [(-10.4, 8.7), (W, 8.7)], HANG, TERRACE, SKIN)
    for y in (6.6, 2.2, -2.2, -6.6, -11, -15.4, -19.8):
        m.box(-10.6, y, CORNICE, .7, .8, HANG-CORNICE, FRAME, top=False, bottom=False)
    for x, y in ((-10.5, 20.9), (-10.6, 15.2), (-4.4, 20.0), (1.9, 19.1)):
        m.box(x, y, TERRACE, .75, .75, F10-TERRACE, FRAME, top=False, bottom=False)

    skin(m, FRONT + [(W, 8.7)], F10, RIM, SKIN)
    skin(m, [(W, 8.7), (W, -21)], HANG, RIM, SKIN)
    skin(m, [(W, -21), (W, -22)], CORNICE, RIM, END)
    rim(m, BACK + FRONT[1:], ROOF, RIM, WHITE)

    howard = m.wall(FRONT[1], FRONT[2])
    tower(m, howard, 11, 9, F10, 15)
    side = m.wall((W, 22.3), (W, 8.7))
    tower(m, side, 12, 8, F10, 15, skip=(3, 4))
    main = m.wall((W, 8.7), (W, -13))
    tower(m, main, 13, 10, HANG, 20, 2.985)
    tail = m.wall((W, -13), (W, -21))
    tower(m, tail, 14, 4, HANG, 20, 2.985, skip=(0, 1))
    # Projecting metal frames on the Hawthorne Street wall.
    for k in range(11):
        main.box(main.length/2, HANG-.12+k*5.97, main.length, .28, .2, FIN, .14)
    for k in range(6):
        main.box(k*main.length/5, HANG, .16, .3, RIM-HANG, FIN, .15)
    side.box(side.length-.3, F10, .3, .3, RIM-F10, FIN, .15)

    # Two tall stacks of balconies on Hawthorne Street, one at the back.
    for k in range(15):
        z = F10+k*RISE
        balcony(m, side, 7.25, 3.5, z)
        side.panel(7.25, z+.05, 3.2, RISE-.35, DARK, .05)
        if k < 13:
            balcony(m, tail, 1.85, 3.5, z)
            tail.panel(1.85, z+.05, 3.5, RISE-.35, DARK, .05)
    balcony(m, tail, 1.85, 3.5, 25.4)
    balcony(m, side, 7.25, 3.5, 73, rail=False)
    m.box(W-.5, -14.85, 67, 1.0, 3.5, 6.3, SKIN, top=SLAB)
    if m.detail:
        for z in (67, 69.9, 73.1):
            m.box(W-.5, -14.85, z, 1.1, 3.6, .14, FRAME)

    # Narrow glass bay at the Howard Street end, over two small balconies.
    m.box(5.0, 20.75, 34.25, 3.9, 1.5, RIM-34.22, SKIN, top=WHITE)
    bay = m.wall((6.95, 21.5), (3.05, 21.5))
    tower(m, bay, 15, 3, 34.25, 13, 3.05)
    turn = m.wall((3.05, 21.5), (3.05, 20.25))
    turn.panel(.62, 34.25, 1.2, RIM-34.25, DARK, .04)
    for z in (28.4, 31.35):
        balcony(m, m.wall((6.8, 20.4), (2.8, 20.4)), 2, 3.9, z, 2.1)

    # Plain rear walls, with inset balconies and one bay of windows.
    rear, flank = m.wall((16, -22), (16, -8.35)), m.wall((7.4, 7.2), (7.4, 20.6))
    inner = m.wall((16, -8.35), (7.4, -8.35))
    for k in range(19):
        z = 16.2+k*2.9 if k < 3 else F10+(k-4)*RISE
        if k == 3:
            z = 25.4
        for b in range(3):
            on, tone = pick(20, k, b)
            rear.panel(1.5+b*2.75, z+.55, 2.1, 1.95, ROOM[tone & 1] if on < 14 else LOW, .05)
        for wall, s in ((flank, 8.3), (inner, 6.6)):
            wall.panel(s, z+.15, 1.7, 2.45, DARK, .05)
            if m.detail:
                wall.panel(s, z+.15, 1.7, 1.0, RAIL, .09)
        if k > 3:
            balcony(m, rear, 11.1, 3.5, z, 1.85)
            rear.panel(11.1, z+.05, 3.1, 2.4, DARK, .05)
    if m.detail:
        for a, b in zip(BACK, BACK[1:]):
            w = m.wall(a, b)
            for k in range(0, 16, 2):
                w.panel(w.length/2, F10+k*RISE-.04, w.length, .07, JOINT, .025)


def crown(m):
    def room(x0, x1, y0, y1, top, lip, paint=WHITE):
        ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
        m.sides(ring, ROOF, ring, lip, paint)
        rim(m, ring, top, lip, paint, .3, "dcdad3")

    room(-3.2, 1.1, -11.3, 8.8, 77.25, 78.4)          # stairs and roof rooms
    room(1.1, 4.7, -11.3, -8.4, 77.25, 78.4)
    room(-2.5, 5.4, -22.03, -17.9, 77.95, 79.1)
    # Lift housing. Its rear wall runs on from the tower wall.
    lift = [(1.1, -8.4), (7.43, -8.4), (7.43, .7), (5.4, .7), (5.4, 8.7), (1.1, 8.7)]
    m.sides(lift, ROOF, lift, 84.05, WHITE)
    rim(m, lift, 82.9, 84.05, WHITE, .3, "dcdad3")
    m.box(3.5, 9.7, ROOF, 3.8, 2, 3.4, WHITE, bottom=False)
    m.box(-2.7, -14.6, ROOF, .5, 6.6, 1.2, WHITE, bottom=False)
    # Cooling plant inside an open steel frame.
    for x, y, w, d in ((10.2, -11.2, 6.2, .3), (10.2, -19.3, 6.2, .3), (13.2, -15.25, .3, 8.4)):
        m.box(x, y, 76, w, d, 2.05, SCREEN)
        if m.detail:
            for e in (-1, 1):
                m.box(x+e*(w/2-.15), y+e*(d/2-.15), ROOF, .2, .2, 2.7, SCREEN, bottom=False)
            for z in (76.6, 77.2):
                m.box(x, y, z, w+.06, d+.06, .08, "62696b")
    for y in (-13.3, -16.5):
        m.box(10.7, y, ROOF, 3.9, 2.5, 4.25, metal("aeb5b5"), top="7f8788", bottom=False)
        if m.detail:
            for x in (9.75, 11.65):
                m.column(x, y, 77.65, .72, .2, "4d5457", 10)
    m.box(6.4, -13, ROOF, 2.2, 3.2, 2.5, metal("9fa7a8"), bottom=False)

    # Hedged seating areas on the roof garden.
    hedge = [(-5.2, 14.2, 1.9, 5.6), (-2.1, 12.2, 4.3, 1.6), (-.5, 15.4, 2.2, 3.0),
             (-5.6, 4.6, 1.1, 7.8), (-4.3, 8.0, 1.6, 1.1), (-4.3, 1.3, 1.6, 1.2),
             (-5.6, -7, 1.1, 8.8), (-4.3, -3.2, 1.6, 1.1), (-4.3, -10.9, 1.6, 1.1)]
    for x, y, w, d in hedge:
        m.box(x, y, ROOF, w, d, .55, "a59d8f", bottom=False, top=False)
        m.box(x, y, ROOF+.55, w-.1, d-.1, .72, PLANT, bottom=False)
    if m.detail:
        for x, y in ((-2.6, 14.6), (-3.1, 16.3), (5.2, 14.8), (5.2, 12.2), (3, 12.2),
                     (-7.2, 4.4), (-7.2, -4.2), (-7.2, -8.6), (-4.2, 4.6), (-4.2, -6.5)):
            m.box(x, y, ROOF, 1.1, .8, .6, "ece9e0", bottom=False)
        for i in range(34):                            # darker pavers
            x, y = -9.9+(i*7 % 10)*.62, -20.5+i*1.2
            if not (x > -6.4 and any(abs(y-b) < d/2+.5 for a, b, w, d in hedge)):
                m.box(x, y, ROOF, .6, .6, .02, "a9a297", bottom=False)
    m.light(-4, 14.5, 75, 5, "ffcf96")


def build(m):
    bases(m)
    shaft(m)
    crown(m)
