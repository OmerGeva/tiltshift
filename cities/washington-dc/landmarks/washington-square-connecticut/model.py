"""Washington Square, 1050 Connecticut Avenue NW.

Pink stone ribbon bays step along L Street and Connecticut Avenue between
glass-fronted corner towers. Planted terraces sit on the shop storey.
"""
from math import hypot
from art import brick, glass, window, warm, metal, along
from details import flag

PLACE = dict(
    name='Washington Square',
    at=[-77.0406925, 38.9033987],
    angle=0,
    group='landmark',
    order=140,
    detail=62,
    replace=[[0, 0, 4, 4]],
    view=[12, 0, 17, 17.95, 60, -138],
)

BASE, DECK, ROOF, RIM, UPPER = -1.6, 5.4, 38.6, 39.4, 41.25
FLOORS = 11
RISE = (ROOF-DECK)/FLOORS
SAW = .6

stone = "d3b7a9"
pale = "e0cabd"
joint = "a98d82"
clay = brick("b98672")
gravel = "b9a583"
steel = metal("8b979b")
frame = "5d5a57"
ribbon = glass("40565f")
pane = [glass("4b626b"), glass("394d57"), glass("5a727a")]
atrium = glass("2f5662")
panel = glass("26364f")
lamp = [window("66706e"), warm("6f706a"), window("5d6a6b")]

# The street-level plan follows the surveyed roof outline.
PODIUM = [(43.9, 25.3), (-60.8, 25.3), (-61.8, 25.8), (-73, 25.8), (-73, -7.3),
          (-39.5, -7.3), (-39.4, -19.2), (20.1, -19.2), (20.1, -34.8),
          (21.4, -36.2), (36.7, -36.2), (44.3, -39), (61.7, -31.1),
          (66.3, -24.4), (62.9, -16.9), (47.4, 17)]

# Upper frontage: end point, treatment, and bay count.
UPPERS = [((47.4, 17), 'tower', 0), ((43.9, 25.3), 'tower', 0),
          ((36.7, 25.3), 'bay', 1), ((33, 20.3), 'west', 3),
          ((13.5, 20.3), 'bay', 1), ((9.9, 25.3), 'west', 7),
          ((-34, 25.3), 'bay', 1), ((-37.7, 20.3), 'west', 3),
          ((-57.2, 20.3), 'bay', 1), ((-60.8, 25.8), 'bay', 2),
          ((-73, 25.8), 'bay', 5), ((-73, -7.3), 'blind', 0),
          ((-46.3, -7.3), 'brick', 2), ((-39.5, -7.3), 'brick', 4),
          ((-39.4, -19.2), 'brick', 18), ((20.1, -19.2), 'brick', 5),
          ((20.1, -34.8), 'blind', 0), ((21.4, -36.2), 'brick', 5),
          ((36.7, -36.2), 'brick', 2), ((44.3, -39), 'brick', 4),
          ((56.1, -33.64), 'bay', 1), ((61.7, -31.1), 'tower', 0),
          ((66.3, -24.4), 'tower', 0), ((62.9, -16.9), 'bay', 1),
          ((56, -15.1), 'north', 5), ((44.3, 10.6), 'bay', 1)]


def lit_room(i, j, k):
    """The same scattered rooms are occupied in both levels of detail."""
    n = (i*73856093) ^ (j*19349663) ^ (k*83492791)
    n = (n ^ (n >> 13))*1274126177 & 0xffffffff
    return (n ^ (n >> 16)) % 100 < 15


def bay(m, w, a, b, key):
    """A floor-by-floor window ribbon between stone spandrels."""
    c, size = (a+b)/2, b-a-.42
    for j in range(FLOORS):
        z = DECK+RISE*j+.8
        h = 1.72
        w.panel(c, z, size, h, ribbon if (key+j) % 3 else pane[2], .05)
        n = 4
        for k in range(n):
            if lit_room(key, j, k):
                w.panel(c+size*((k+.5)/n-.5), z+.1, size/n-.16, h-.2, lamp[(j+k) % 3], .09)
        if not m.detail:
            continue
        for k in range(1, n):
            w.panel(c+size*(k/n-.5), z, .09, h, frame, .12)
        w.panel(c, z-.1, size+.1, .1, pale, .1)


def punched(m, w, n, key):
    """Pairs of narrow windows in the service-court brickwork."""
    step = w.length/n
    for j in range(FLOORS):
        z = DECK+RISE*j+.8
        for k in range(n):
            on = lit_room(key+k, j, 1)
            if m.detail:
                for side in (-1, 1):
                    s = step*(k+.5)+side*.62
                    w.panel(s, z, 1.0, 1.72, lamp[j % 3] if on and side > 0 else pane[(j+k) % 2], .06)
                w.panel(step*(k+.5), z-.12, 2.4, .12, pale, .09)
            elif on:
                w.panel(step*(k+.5)+.62, z, 1.0, 1.72, lamp[j % 3], .06)
            else:
                w.panel(step*(k+.5), z, 2.05, 1.72, pane[0], .06)


def tower(m, w, key):
    """Tall glass hall under a double-height room in a stone portal."""
    c, size = w.length/2, w.length-1.5
    foot, head = DECK+.55, 32.6
    w.panel(c, foot, size, head-foot, atrium, .05)
    w.panel(c, 34.1, size, 4.05, pane[1], .05)
    # A few low lights in the hall and one end of the top room.
    for k, z in ((0, foot+.4), (2, foot+.4), ((key+1) % 4, 34.25)):
        w.panel(c+size*((k+.5)/4-.5), z, size/4-.3, 1.7, lamp[1], .09)
    for z in (14.5, 23.6):
        w.panel(c, z, size, .3, steel, .15)
    if not m.detail:
        return
    for k in range(1, 4):
        x = c+size*(k/4-.5)
        w.panel(x, foot, .1, head-foot, "89a9ae", .12)
        w.panel(x, 34.1, .1, 4.05, frame, .12)
    w.panel(c, 36.05, size, .1, frame, .13)
    # Space frame seen through the head of the hall.
    n = 6
    for r in range(2):
        z, h = head-1.5*(r+1), 1.5
        for k in range(n):
            a, b = c+size*(k/n-.5), c+size*((k+1)/n-.5)
            if (k+r) % 2:
                a, b = b, a
            q = [w.pt(a-.05, z, .11), w.pt(a+.05, z, .11),
                 w.pt(b+.05, z+h, .11), w.pt(b-.05, z+h, .11)]
            m.quad(*q, "9db1b3")
        w.panel(c, z, size, .08, "9db1b3", .115)
    for z in (DECK+.1, 32.75, 38.4):
        w.panel(c, z, w.length, .07, joint, .05)


def shops(m):
    """Stone piers and shopfronts below the terrace edge."""
    m.prism(PODIUM, BASE, DECK, stone, gravel)
    for i, w in enumerate(m.walls(PODIUM)):
        street = i in (0, 2, 3, 12, 13, 14, 15)
        if not street:
            if i in (6, 10) and m.detail:
                for k in range(3):
                    w.panel(w.length*(k+.5)/3, .15, 3.6, 3.7, metal("756f69"), .06)
            continue
        n = max(1, round(w.length/6.3))
        step = w.length/n
        for k in range(n):
            s = step*(k+.5)
            w.panel(s, .3, step-.85, 3.85, glass("2c3a40"), .05)
            if (k*5+i*3) % 7 < 3:
                w.panel(s-step*.2, .55, step*.33, 2.8, lamp[k % 2], .1)
            if m.detail:
                for t in (-.17, .17):
                    w.panel(s+t*step, .3, .1, 3.85, frame, .13)
                w.panel(s, 3.2, step-.85, .1, frame, .14)
        if m.detail:
            w.panel(w.length/2, 4.55, w.length, .08, joint, .05)


def upper(m):
    points = [p for p, _, _ in UPPERS]
    outer = []
    for i, (a, kind, n) in enumerate(UPPERS):
        b = points[(i+1) % len(points)]
        w = m.wall(a, b)
        paint = clay if kind in ('brick', 'blind') else stone
        runs = []
        if kind in ('west', 'north'):
            # Each bay steps back so its return faces the main crossing.
            for k in range(n):
                s, t = w.length*k/n, w.length*(k+1)/n
                u, v = (0, -SAW) if kind == 'west' else (-SAW, 0)
                runs.append((w.xy(s, u), w.xy(t, v)))
        else:
            runs.append((a, b))
        for k, (p, q) in enumerate(runs):
            if outer and hypot(outer[-1][0]-p[0], outer[-1][1]-p[1]) > .02:
                m.quad((*outer[-1], DECK), (*p, DECK), (*p, RIM), (*outer[-1], RIM), joint)
            face = m.wall(p, q)
            m.quad((*p, DECK), (*q, DECK), (*q, RIM), (*p, RIM), paint)
            outer += [p, q]
            key = i*5+k*3
            if kind == 'tower':
                tower(m, face, i)
            elif kind == 'brick':
                punched(m, face, n, key)
            elif kind != 'blind':
                count = 1 if len(runs) > 1 else n
                for t in range(count):
                    bay(m, face, face.length*t/count, face.length*(t+1)/count, key+t*3)
    # Join the last run to the first and remove repeated corners.
    if hypot(outer[-1][0]-outer[0][0], outer[-1][1]-outer[0][1]) > .02:
        m.quad((*outer[-1], DECK), (*outer[0], DECK), (*outer[0], RIM), (*outer[-1], RIM), joint)
    ring = [p for i, p in enumerate(outer)
            if hypot(p[0]-outer[i-1][0], p[1]-outer[i-1][1]) > .02]
    inner = inset(points, 1.05)
    m.cap(ring, RIM, pale, [inner[::-1]])
    m.sides(inner[::-1], ROOF, inner[::-1], RIM, pale)
    m.cap(inner, ROOF, gravel)


def inset(ring, d):
    out = []
    for i, (x, y) in enumerate(ring):
        a, b = ring[i-1], ring[(i+1) % len(ring)]
        u = hypot(x-a[0], y-a[1])
        v = hypot(b[0]-x, b[1]-y)
        p, q = (-(y-a[1])/u, (x-a[0])/u), (-(b[1]-y)/v, (b[0]-x)/v)
        k = d/(1+p[0]*q[0]+p[1]*q[1])
        out.append((x+(p[0]+q[0])*k, y+(p[1]+q[1])*k))
    return out


def array(m, x0, x1, y0, y1, rows):
    """A raised field of photovoltaic panels, with a steel edge."""
    x, y, w, d = (x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0
    m.box(x, y, UPPER-.35, w, d, .35, steel, top=panel, bottom=False)
    if not m.detail:
        return
    z = UPPER+.05
    lines = [(x0, y0+d*k/rows, x1, y0+d*k/rows) for k in range(1, rows)]
    n = max(2, round(w/3.2))
    lines += [(x0+w*k/n, y0, x0+w*k/n, y1) for k in range(1, n)]
    for a, b, c, e in lines:
        h, v = (0, .06) if b == e else (.06, 0)
        m.quad((a-h, b-v, z), (c+h, b-v, z), (c+h, e+v, z), (a-h, e+v, z), "8fa0ad")


def fans(m, x, y, z, w, d, h, nx, ny):
    m.box(x, y, z, w, d, h, metal("aab2b3"), bottom=False)
    for i in range(nx if m.detail else 0):
        for j in range(ny):
            m.column(x+w*((i+.5)/nx-.5), y+d*((j+.5)/ny-.5), z+h,
                     min(w/nx, d/ny)*.38, .18, "46525a", 10)


def roof(m):
    # Central plant room and its open cooling yard.
    low = UPPER-.36
    room = [(-31.5, -15.4), (11.6, -15.4), (11.6, 13.4), (-18, 13.4),
            (-18, -5.2), (-31.5, -5.2)]
    m.prism(room, ROOF, low, "b9aa94", gravel)
    for a, b in ((7.2, 12.6), (.9, 6.4), (-4.8, .1)):
        array(m, -16.9, 10.7, a, b, 4)
    array(m, -29.6, 10.7, -12.4, -6.2, 5)
    array(m, -29.6, 9.4, -14.6, -13.1, 2)
    yard = [(-35.4, -5.2), (-18, -5.2), (-18, 13.4), (-35.4, 13.4)]
    for a, b in ((yard[3], yard[0]), (yard[2], yard[3]), (yard[0], (-31.5, -5.2))):
        w = m.wall(a, b)
        w.box(w.length/2, ROOF, w.length, .25, 3.1, steel, -.13)
    fans(m, -32.9, 5.8, ROOF, 3, 11.4, 3.5, 1, 5)
    fans(m, -25, 9.7, ROOF, 10.6, 4.2, 3.5, 6, 2)
    fans(m, -25, 3.3, ROOF, 10.6, 4.2, 3.5, 6, 2)
    m.box(-24.2, -2.2, ROOF, 8, 3.2, 1.9, "91908a", bottom=False)
    # Four eastern fields widen as the avenue angles away.
    for x0, x1, y0, y1 in ((15.2, 38.4, 5.8, 18.2), (15.2, 44.4, -6.1, 5.2),
                           (15.2, 47, -17.6, -6.7), (22.4, 54.6, -33.4, -20.2)):
        cx, cy = (x0+x1)/2, (y0+y1)/2
        m.box(cx, cy, ROOF, x1-x0-.8, y1-y0-.8, low-ROOF, "8d8579", bottom=False, top=False)
        array(m, x0, x1, y0, y1, 5)
    m.box(-56.1, .7, ROOF, 27, 11.2, low-ROOF, "8d8579", bottom=False, top=False)
    array(m, -70, -42.2, -5.3, 6.7, 5)
    fans(m, -46.6, 11.6, ROOF, 11, 3.4, 2.3, 3, 1)
    if m.detail:
        m.box(6, 15.6, ROOF, 12, 1.1, .8, "c5a491", bottom=False)
        m.box(-31, 16.5, ROOF, 2.4, 1.7, 1.6, "d2d3cc", bottom=False)
        for k in range(4):
            m.beam((56.2, -21.6-k*1.3, ROOF+.5), (59.6, -20.9-k*1.3, ROOF+.5), .3, "d8d9d4", 6)


def terraces(m):
    """Planted decks over the shops and glass canopies at the pavement."""
    for a, b, n in (((33, 22.9), (13.5, 22.9), 4), ((-37.7, 22.9), (-57.2, 22.9), 4),
                    ((58.7, -14.3), (47, 11.4), 6)):
        w = m.wall(a, b)
        w.box(w.length/2, DECK, w.length, 1.1, .75, pale, .9)
        for k in range(n):
            m.tree(*w.xy(w.length*(k+.5)/n, .5), DECK+.6, 4.7+(k % 3)*.4)
        if m.detail:
            w.panel(w.length/2, DECK+.75, w.length, .55, glass("8fb0b4"), 1.55)
    if m.detail:
        # Dining shades against the avenue facade.
        w = m.wall((56.8, -13.4), (45.6, 11.2))
        for k in range(6):
            x, y = w.xy(w.length*(k+.5)/6, .9)
            m.column(x, y, DECK, .07, 2.4, steel, 5, cap=False)
            m.column(x, y, DECK+2.4, 1.6, .85, "77736b", 4, .05, phase=w.angle+.785)
    m.box(22.4, 28.3, 3.7, 4, 6.2, .22, metal("9aa9aa"), top=glass("9ab8bc"))
    x, y = along((52.3, 5.9), (58.6, 8.6), .5)
    m.box(x, y, 3.7, 6.8, 4, .22, metal("9aa9aa"), .405, glass("9ab8bc"))
    for px, py in ((20.8, 31), (24, 31), (57.4, 10), (58.9, 6.8)):
        m.column(px, py, -.2, .11, 3.9, steel, 6, cap=False)
    m.light(22.4, 27.4, 3.4, 5, "ffc98a")
    m.light(54.4, 6.7, 3.4, 5, "ffc98a")
    m.light(46.5, 22, 3.6, 7, "ffd09a")


def build(m):
    shops(m)
    upper(m)
    roof(m)
    terraces(m)
    flag(m, 44.7, 26, 10.5, 6)
