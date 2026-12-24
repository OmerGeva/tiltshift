"""The Willard: Hardenbergh's 1901 hotel, its corner cupola and the stepped west wing."""
from math import cos, sin, pi, hypot
from art import ashlar, circle, glass, metal, pavers, rectangle, shingle, standing_seam, warm, water
from architecture import pillar
from details import flag

PLACE = dict(
    name='Willard InterContinental',
    at=[-77.03266053, 38.89678949],
    angle=0,
    group='hotel',
    order=69,
    detail=62,
    replace=[[9.05, 7.28, 4, 4]],
    view=[2, -4, 19, 17.859, 54, -28],
)

stone = ashlar("d2c6ae")
wall_paint = ashlar("dfd4bd")
trim = "ebe2cf"
slate = shingle("5b5c61")
seam = standing_seam("66747f")
deck = "bfb29d"
plant = "d5d3cb"
iron = metal("3a3b3c")
dark = [glass("39434a"), glass("424a4f"), glass("343d44")]
room = [warm("5c4a35"), warm("544638")]

BASE, CORNICE, PARAPET, ROOF = 9.0, 33.1, 36.6, 44.7   # metres above the anchor
FLOORS = 8
SLOPE = ((0, .55), (.45, 1.1), (.82, 2.5), (1, 4.3))      # convex roof: rise, inset


def pane(i, j, k):
    """About one bay in six is occupied. The same rooms light at both scales."""
    h = (i*37+j*61+k*97+(i+2)*(j+3)*(k+5)*13) % 101
    return room[h % 2] if h < 17 else dark[h % 3]


def inset(ring, by):
    """Move each edge inwards by its own distance and rejoin the corners."""
    n, lines = len(ring), []
    for i, d in enumerate(by):
        (x, y), (u, v) = ring[i], ring[(i+1) % n]
        l = hypot(u-x, v-y)
        c, s = (u-x)/l, (v-y)/l
        lines.append((x-s*d, y+c*d, c, s))
    out = []
    for i in range(n):
        x, y, c, s = lines[i-1]
        u, v, a, b = lines[i]
        t = c*b-s*a
        if abs(t) < .01:
            out.append((u, v))
        else:
            q = ((u-x)*b-(v-y)*a)/t
            out.append((x+c*q, y+s*q))
    return out


def crown(m, ring, z, rise, paints, depth=1, top=deck):
    """Convex mansard on the exposed edges with a flat roof behind it."""
    steps = SLOPE if m.detail else SLOPE[::2]+SLOPE[-1:]
    last = None
    for f, d in steps:
        now = inset(ring, [d*depth if p else 0 for p in paints]), z+rise*f
        if last:
            for i, p in enumerate(paints):
                j = (i+1) % len(ring)
                a, b, c, d = last[0][i], last[0][j], now[0][j], now[0][i]
                m.quad((*a, last[1]), (*b, last[1]), (*c, now[1]), (*d, now[1]), p or stone)
        last = now
    m.cap(last[0], last[1], top)
    return last[0]


def hood(w, s, z, width, h, depth, back, tint, n=6, cover=None):
    """Round-topped dormer. 'back' is how far its face stands behind the wall."""
    far = not w.model.detail
    n = 2 if far else n
    m, r = w.model, width/2
    path = [(s+r, z), (s+r, z+h-r)]
    path += [(s+r*cos(pi*i/n), z+h-r+r*sin(pi*i/n)) for i in range(1, n+1)]+[(s-r, z)]
    w.arch(s, z, width, h, tint, -back, n)
    for (a, b), (c, d) in list(zip(path, path[1:]))[far:len(path)-1-far]:
        m.quad(w.pt(a, b, -back), w.pt(a, b, -back-depth), w.pt(c, d, -back-depth), w.pt(c, d, -back), cover or tint)


def dormer(w, s, z, k, scale=1):
    size = 1.75*scale
    hood(w, s, z+.3, size, 3.5*scale, 2.4*scale, .5*scale, trim)
    if w.model.detail or pane(k, 11, k) in room:
        w.arch(s, z+.75, size*.62, 2.65*scale, pane(k, 11, k), -.5*scale+.06, 5 if w.model.detail else 2)


def great_dormer(w, s, z, k):
    """Two-storey aedicule: tall window, cornice, then a bullseye under a round head."""
    w.box(s, z, 3.7, 3.2, 4.5, trim, -1.45)
    w.panel(s, z+.9, 1.5, 2.7, pane(k, 12, k), .2)
    w.box(s, z+4.5, 4.3, 3.6, .4, trim, -1.4)
    if w.model.detail:
        hood(w, s, z+4.9, 2.7, 3.2, .5, -.05, trim)
    hood(w, s, z+4.9, 2.4, 3.0, 2.9, .4, trim, cover=slate)
    if w.model.detail:
        for e in (-1, 1):
            w.box(s+e*1.45, z, .5, .3, 4.4, trim, .28)
            w.box(s+e*1.65, z+4.9, .6, 1.2, 1.2, trim, -.6)
        centre = w.pt(s, z+6.5, .09)
        rim = [w.pt(s+.72*cos(pi*i/5), z+6.5+.72*sin(pi*i/5), .09) for i in range(10)]
        for a, b in zip(rim, rim[1:]+rim[:1]):
            w.model.tri(centre, a, b, dark[2])
        w.box(s, z+7.95, .45, .4, .5, trim, -.2)


def studio(w, s, z, k):
    """Broad ballroom window in the roof between the 14th Street pavilions."""
    w.box(s, z+.25, 3.9, 2.4, 3.7, trim, -1.3)
    w.panel(s, z+.7, 3.3, 2.8, pane(k, 13, k), -.05)
    if w.model.detail:
        for e in (-.55, .55):
            w.panel(s+e, z+.7, .12, 2.8, trim, -.01)
        w.panel(s, z+2.4, 3.3, .12, trim, -.01)


def spread(w, n, pad=0):
    return [pad+(w.length-2*pad)*(k+.5)/n for k in range(n)]


def upper(w, i, at, street=True, z=BASE, top=PARAPET, floors=FLOORS):
    """Aligned hotel windows. The fifth storey carries hoods and iron balconies."""
    h, detail = (top-z)/floors, w.model.detail
    size = 1.45 if street else 1.3
    c = w.length/2
    merge = not detail and not street
    if merge:
        for s in at:
            w.panel(s, z+.6, size*.8, top-z-1.4, "7c7b76", .05)
    for j in range(floors):
        b = z+h*j+.62
        for k, s in enumerate(at):
            if merge and pane(i, j, k) in dark:
                continue
            w.panel(s, b, size, 2.05, pane(i, j, k), .07)
            if not detail:
                continue
            w.panel(s, b-.2, size+.4, .2, trim, .11)
            if street and j == 1:
                w.box(s, b+2.1, size+.9, .5, .32, trim, .2)
                w.box(s, b-.32, size+.7, .5, .14, trim, .25)
                w.box(s, b+.3, size+.7, .06, .1, iron, .47)
            elif street and j != 7:
                w.panel(s, b+2.05, .5, .38, trim, .12)
        if detail and street and j < 7:
            for k, (a, d) in enumerate(zip(at, at[1:])):
                if d-a > 3.9:
                    w.panel((a+d)/2, b+.45, .5, 1.25, dark[(j+k) % 3], .07)
    if not street:
        if detail:
            w.box(c, top-.5, w.length+.3, .5, .5, trim, .1)
        else:
            w.panel(c, top-.5, w.length, .5, trim, .2)
        return
    # One great cornice below the attic storey, then the lower parapet.
    w.box(c, CORNICE-.75, w.length+1.1, 1.1, .75, trim, .5)
    w.panel(c, PARAPET-.4, w.length, .4, trim, .15)
    if detail:
        w.box(c, PARAPET-.4, w.length+.4, .5, .5, trim, .15)
        w.panel(c, z+h-.12, w.length, .3, trim, .13)
        w.box(c, CORNICE+.72, w.length+.8, .07, .09, iron, .92)
        n = max(2, round(w.length/2.45))
        for k in range(n+1):
            s = .25+(w.length-.5)*k/n
            w.box(s, CORNICE-2, .5, .55, 1.25, trim, .25)
            w.box(s, CORNICE, .08, .07, .75, iron, .92)


def lower(w, i, at, floor):
    """Rusticated base. The slope exposes one more storey towards Pennsylvania Avenue."""
    rows = [(1.55, 1.75, 3.1, 14), (6.05, 1.5, 2.1, 15)]
    if floor < -2:
        rows.append((-2.1, 1.75, 2.4, 16))
    for z, size, h, j in rows:
        for k, s in enumerate(at):
            w.panel(s, z, size, h, pane(i, j, k), .07)
            if w.model.detail:
                w.panel(s, z+h, size+.35, .28, trim, .11)
    w.box(w.length/2, BASE-.55, w.length+.8, .8, .55, trim, .3)
    if w.model.detail:
        w.panel(w.length/2, 5.2, w.length, .28, trim, .1)


def corner(m):
    """The flattened corner rises into an eight-sided, slate-covered cupola."""
    x, y, turn = 41.0, -41.2, -.914+pi/8
    n = 8
    m.column(x, y, PARAPET, 3.55, 5.1, stone, n, cap=False, phase=turn)
    m.column(x, y, PARAPET+4.9, 3.95, .45, trim, n, phase=turn)
    rings = [(3.5, 41.9), (3.35, 43.6), (2.75, 45.5), (1.7, 46.9), (.85, 47.5)]
    for (r, z), (q, t) in zip(rings, rings[1:]):
        m.column(x, y, z, r, t-z, slate, n, q, cap=False, phase=turn)
    m.column(x, y, 47.5, 1.05, .4, trim, n, phase=turn)
    m.column(x, y, 47.9, .7, 1.1, metal("77766f"), n, .12, phase=turn)
    for i, w in enumerate(m.walls(circle(x, y, 3.55, n, turn))):
        if w.sn*.61+w.cs*.79 < .6:         # Faces buried in the mansard stay plain.
            continue
        w.panel(w.length/2, PARAPET+.9, 1.25, 2.7, pane(i, 18, 2), .06)
        if m.detail:
            for s in (0, w.length) if w.sn*.61+w.cs*.79 > .95 else ():
                w.box(s, PARAPET, .4, .4, 4.9, trim)
            w.box(w.length/2, 42.5, 1.5, .5, 1.6, trim, -.15)
            w.panel(w.length/2, 42.85, .85, .9, dark[1], .12)


def entrance(m, w):
    """Four Doric columns under a balustraded balcony, and a glazed carriage canopy."""
    mid = 21.9
    for k in range(4):
        pillar(m, *w.xy(mid-7+k*14/3, 1.35), -3.3, 11.1, .78, stone, trim, n=10)
    w.box(mid, 7.8, 16.6, 2.5, 1.25, trim, 1.25)
    w.box(mid, 10.05, 16.6, .3, .2, trim, 2.25)
    for k in range(18 if m.detail else 0):
        s = mid-8.1+16.2*k/17
        w.box(s, 9.05, .3, .28, 1, trim, 2.25)
    w.box(mid, 1.15, 6.2, 8, .14, glass("9fb7bb"), 6.2)
    for s in (mid-3.1, mid+3.1):
        w.box(s, 1.02, .22, 8.2, .42, trim, 6.2)
        w.box(s, -4, .24, .24, 5, trim, 9.9)
    w.box(mid, 1.02, 6.4, .24, .42, trim, 10.2)
    if m.detail:
        for k in range(5):
            w.box(mid, 1.3, 6.1, .12, .1, trim, 3.3+k*1.5)
    m.light(*w.xy(mid, 6), .8, 6, "ffc57e")
    for s in (mid-6.9, mid+6.9):
        flag(m, *w.xy(s, 2.3), 10.1, 6.2, .75)


def f_street(m, w):
    """Arched entrance and four-storey metal oriel at the middle of F Street."""
    s = w.length/2
    w.arch(s, 1.3, 3.5, 7.0, dark[1], .2, 8 if m.detail else 4)
    for e in (-3.1, -2.2, 2.2, 3.1):
        pillar(m, *w.xy(s+e, .75), 1, 5.1, .36, stone, trim)
    for e in (-2.65, 2.65):
        w.box(s+e, 6.1, 2.0, 1.4, .5, trim, .6)
    h = (PARAPET-BASE)/FLOORS
    w.box(s, BASE+h, 3.1, 1.3, h*4, metal("4c4a46"), .6)
    for j in range(4):
        for e in (-.95, 0, .95):
            if not m.detail and pane(40, j, round(e+1)) in dark:
                continue
            w.panel(s+e, BASE+h*(j+1)+.8, .72, 1.9, pane(40, j, round(e+1)), 1.3)


def west_wing(m):
    """The 1986 pavilions descend to Pennsylvania Avenue in three roof terraces."""
    tiers = [
        ([(-37.4, 4), (-20, 4), (-20, .5), (-5.5, .5), (-5.5, 12.5), (-28.3, 12.5),
          (-28.3, 19), (-37.1, 19.9), (-37.1, 9.8)], 27.6, [1, 1, 1, 1, 0, 0, 0, 0, 0], 8),
        ([(-42.1, -4.5), (-27, -4.5), (-27, -8.5), (-14.8, -8.5), (-15.1, .5), (-20, .5),
          (-20, 4), (-39.4, 4)], 20.7, [1, 1, 1, 1, 0, 0, 0, 0], 6),
        ([(-45.1, -13.9), (-38.9, -13.9), (-38.9, -17.6), (-23.8, -17.6), (-23.6, -8.5),
          (-27, -8.5), (-27, -4.5), (-42.1, -4.5)], 13.8, [1, 1, 1, 1, 0, 0, 0, 0], 4),
    ]
    for t, (ring, eave, open_, floors) in enumerate(tiers):
        m.prism(ring, -5, eave, wall_paint, cap=False)
        crown(m, ring, eave, 4, [seam if o else None for o in open_], .55, "cfc3ab")
        for i, w in enumerate(m.walls(ring)):
            if not open_[i]:
                continue
            n = max(1, round(w.length/3.3))
            if w.length > 3:
                upper(w, 20+3*t+i, spread(w, n), False, 0, eave, floors)
            if w.length > 5:
                for k, s in enumerate(spread(w, max(1, round(w.length/3.3)), 1.2)):
                    dormer(w, s, eave, k+i+5*t, .85)
    if m.detail:
        # Terrace seating on the two lower decks.
        for x, y, z in ((-31, 9, 31.6), (-24, 8, 31.6), (-17, 7, 31.6), (-11, 6, 31.6),
                        (-34, 0, 24.7), (-26, 0, 24.7), (-20, -4, 24.7)):
            m.column(x, y, z, .06, 2.1, iron, 3, cap=False)
            m.column(x, y, z+2, 1.45, .6, "3e5277", 6, 0)


def courtyard(m):
    """Public court with two round fountains, ballroom roof and avenue screen."""
    low = [(-7.6, -27.2), (4.8, -27.2), (8.4, -17.2), (25.5, -23.4), (25.5, 16),
           (17, 16), (17, -7.9), (-7.6, -7.9)]
    m.prism(low, -5, BASE, stone, "b3aa9b")
    for i, w in enumerate(m.walls(low)):
        if i in (0, 5, 6, 7):
            w.box(w.length/2, BASE-.4, w.length+.3, .5, .6, trim, .1)
            for k, s in enumerate(spread(w, max(1, round(w.length/4.2)))):
                w.arch(s, .9, 2.1, 5.6, pane(31+i, 2, k), .07, 6 if m.detail else 3)
    m.box(10, -1.95, -3, 14, 11.9, 6.8, stone, top="c0ae91")
    for x, y, w, d, h in ((0, -12, 6, 3, 1.6), (1, -20, 5, 4, 1.3), (-4, -15, 2, 6, 1)):
        m.box(x, y, BASE, w, d, h, plant, bottom=False)
    # Open stone screen between the court and the avenue.
    m.box(-15.7, -20.1, 3.6, 16.2, 2.6, .9, trim)
    for k in range(6):
        for y in ((-18.95, -21.2) if m.detail else (-21.2,)[k % 2:]):
            m.box(-23.1+k*2.96, y, -4, .65, .45, 7.7, stone, top=False)
    with m.drape():
        m.cap([(-23.7, -18.8), (-7.6, -18.8), (-7.6, -7.9), (3, -7.9), (3, 4), (17, 4),
               (17, 16), (3.5, 16), (3.5, 9.8), (-5.5, 9.8), (-5.5, .5), (-15, .5),
               (-14.7, -8.5), (-23.6, -8.5)], .16, pavers("b3a797"))
        for x, y, r in ((-15.8, -12.6, 2.02), (11.3, 11.5, 2.54)):
            m.column(x, y, .1, r, .65, trim, 20 if m.detail else 6)
            m.cap(circle(x, y, r-.38, 20 if m.detail else 6), .82, water("638f98"))
        if m.detail:
            for x, y in ((-10, -3), (-6, -3), (-2, -3), (-10, -6), (-1, 3), (1, 7), (6, 13)):
                m.column(x, y, .1, .06, 2.2, iron, 3, cap=False)
                m.column(x, y, 2.2, 1.5, .6, "3b5449", 6, 0)


def rooftop(m):
    """Flat roof with condenser rows, plant boxes and long service runs."""
    z = ROOF
    fans = [(x, 37.5) for x in (22, 25, 29, 32)]+[(34, y) for y in (26, 22.5, 19, 0, -4)]
    for x, y in fans:
        m.box(x, y, z, 2.8, 2.8, 1.35, "9ca0a0", bottom=False)
        if m.detail:
            m.column(x, y, z+1.35, 1.1, .2, "50585c", 8)
    for x, y, w, d, h in ((-10.5, 23, 4.6, 3.8, 1.8), (-7, 30, 8.5, 3.6, 1.2), (6.5, 31.5, 3.4, 3.4, 1.9),
                          (12, 22, 3.8, 3.8, 2), (35, 8, 3.4, 5, 1.5), (35, -14, 3, 5, 1.2),
                          (-17, 28, 2.4, 6, 1), (34.5, 14, 2.4, 2.4, 1.5)):
        m.box(x, y, z, w, d, h, plant, bottom=False)
    if m.detail:
        m.box(10, 34.4, z+.3, 23, .5, .4, plant)
        for x, y in ((-20, 38), (-13, 40), (-2, 38), (1, 24), (19, 27), (14, 41), (36, -20)):
            m.box(x, y, z, 1.5, 1.5, 1.1, plant, bottom=False)
        m.box(22, -30.8, z, 17, .55, .7, plant, -.342)


def build(m):
    # Survey outline above the ballroom. Each edge records its bays and roof covering.
    ring = [(3, -32.4), (40.2, -45.8), (45.5, -41.6), (45.6, -28), (44.2, -28), (44.2, -2.3),
            (45.6, -2.3), (45.6, 7), (44.2, 7), (44.2, 33), (45.5, 33), (45.4, 49), (36.2, 49),
            (36.2, 47.9), (25.7, 47.9), (25.7, 49), (17.6, 49), (5.2, 49), (-28.6, 49), (-28.3, 12.5),
            (-5.5, 12.5), (-5.5, 9.8), (3.5, 9.8), (3.5, 16), (25.5, 16), (25.5, -23.4), (8.4, -17.2)]
    paints = [slate]*17+[seam]*8+[slate]*2
    base = [ring[0], ring[1], ring[2], ring[11], ring[18], ring[19], *ring[20:]]
    m.prism(base, -6.1, BASE, stone, trim)
    m.prism(ring, BASE, PARAPET, wall_paint, cap=False)
    crown(m, ring, PARAPET, ROOF-PARAPET, paints)

    walls = m.walls(ring)
    bays = {0: [4.8, 9.9, 17.2, 21.9, 26.6, 31.7, 36.4], 1: [walls[1].length/2],
            2: 3, 4: 5, 6: 2, 8: 5, 10: 3, 11: [2.7, 6.6], 13: 3, 15: 2, 16: 3, 17: 9}
    for i, at in bays.items():
        w = walls[i]
        at = at if isinstance(at, list) else spread(w, at, .5)
        if i == 13:
            at = [1.6, w.length-1.6]       # The oriel fills the middle bay.
        upper(w, i, at)
    for i in (18, 19, 21, 22, 23, 24, 25, 26):
        w = walls[i]
        at = spread(w, max(1, round(w.length/3.7)), .4)
        upper(w, i, at, False, floors=FLOORS)
        for k, s in enumerate(spread(w, max(1, round(w.length/4.4)), 2.6)):
            if i not in (18, 21):
                dormer(w, s, PARAPET, k+i)

    south, chamfer, east, north = m.walls(base)[:4]
    lower(south, 0, [4.8, 9.9, 17.2, 21.9, 26.6, 31.7, 36.4], -3)
    lower(chamfer, 1, [chamfer.length/2], -3)
    lower(east, 2, spread(east, 18, .8), 0)
    for i in (7, 8, 9):                    # Court arcade under the hotel floors.
        w = m.walls(base)[i]
        length = min(w.length, 13.5)
        for k in range(n := round(length/4.4)):
            w.arch(length*(k+.5)/n, 1.1, 2.1, 5.4, pane(50+i, 2, k), .07, 6 if m.detail else 3)
    lower(north, 3, [2.7, 6.6, *[20+(north.length-20)*(k+.5)/14 for k in range(14)]], 1)

    great = {0: (7.4, 21.9, 34.0), 2: (7.4,), 6: (4.65,), 10: (8,), 13: (5.25,), 17: (16.6,)}
    for i, places in great.items():
        for k, s in enumerate(places):
            great_dormer(walls[i], s, PARAPET, i+k)
    small = {0: (12.6, 16.2, 27.4), 11: (4.6,), 15: (4.05,), 16: (2.2, 6.2, 10.2),
             17: (3, 7.4, 11.8, 21.4, 25.8, 30.2)}
    for i, places in small.items():
        for k, s in enumerate(places):
            dormer(walls[i], s, PARAPET, i+k, 1.1)
    for i in (4, 8):
        for k, s in enumerate(spread(walls[i], 5, 1.2)):
            studio(walls[i], s, PARAPET, i+k)
        if m.detail:                       # Balustrade on the base's setback.
            w = m.wall((45.45, ring[i][1]), (45.45, ring[i+1][1]))
            w.box(w.length/2, BASE+.8, w.length, .25, .18, trim, -.1)
            for s in spread(w, 14):
                w.box(s, BASE, .4, .22, .8, trim, -.1)
    corner(m)
    entrance(m, south)
    f_street(m, walls[13])
    west_wing(m)
    courtyard(m)
    rooftop(m)
