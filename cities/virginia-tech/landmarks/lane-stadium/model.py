"""Lane Stadium · Virginia Tech, Blacksburg.

Local frame: +y runs up the field (2.0 degrees counterclockwise of north),
+x is the tall east stand. z = 0 is the sunken playing surface at the field
centre. The surrounding ground is 1 to 12 m higher, so bases run below it.
"""
from math import atan2, cos, hypot, pi, sin
from art import (
    along, ashlar, display, edges, glass, lit, metal, rectangle, seats, turf, window,
)

PLACE = {'name': 'Lane Stadium',
 'at': [-80.41805904, 37.21999888],
 'angle': 2.0,
 'group': 'attraction',
 'view': [0, 0, 14, 17.3, 50, -38],
 'detail': 100,
 'replace': [],
 'anchor': [-88, 0, 52]}

PRECAST = "d3c9b7"
CREAM = "e0d8c8"
CONCRETE = "c6bfb2"
SHADE = "8f8a82"
DARK = "3d3f42"
STONE = ashlar("8b8c8a")
ROOF = "d3d1ca"
BENCH = "a9b1b8"
MAROON = "74303f"
AISLE = "c9825f"
STEEL = metal("c3c9cb")
PANE = glass("40566a")
BOW = .0031          # curvature of the sideline rows
WEST = [(33, .5), (72, 17.3), (77, 19.4)]
EAST = [(33, .3), (55, 8.4), (57.5, 8.5), (57.75, 9.9), (111, 36.6)]


def face(m, a, b, c, d, toward, tint):
    """One outward quad. Keeps the first edge, so benches stay parallel."""
    u = [q-p for p, q in zip(a, c)]
    v = [q-p for p, q in zip(b, d)]
    n = (u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0])
    if sum(p*q for p, q in zip(n, toward)) < 0:
        a, b, c, d = b, a, d, c
    m.quad(a, b, c, d, tint)


def level(profile, d):
    for (a, z), (b, top) in zip(profile, profile[1:]):
        if d <= b:
            return z+(top-z)*(d-a)/(b-a)
    return profile[-1][1]


def spot(side, d, w, z):
    """A point on a bowed stand: distance out from midfield, station, height."""
    y = w*(1+.0058*(d-33))
    return (side*(d-BOW*y*y), y, z)


def deck(m, profile, place, start, rows, tint, up=(0, 0, 1)):
    """Benches between breaks in the rake. place(d, end, z) gives the edges."""
    for k, ((a, z), (b, top)) in enumerate(zip(profile, profile[1:])):
        if b <= start or b-a < .2:
            continue
        a = max(a, start)
        z = level(profile, a)
        n = rows[k] if m.detail else 1
        paint = tint[k] if isinstance(tint, list) else tint
        flat = top-z < .6
        for i in range(n):
            p, q = a+(b-a)*i/n, a+(b-a)*(i+1)/n
            lo, hi = z+(top-z)*i/n, z+(top-z)*(i+1)/n
            if not flat and m.detail and i:
                lo += .30*(hi-lo)
            face(m, place(p, 0, lo), place(p, 1, lo), place(q, 1, hi), place(q, 0, hi), up,
                 CONCRETE if flat else seats(paint))


def slope(m, profile, at, start, stop, half, tint, lift):
    """An aisle that follows the rake a little above its benches."""
    ends = [start]+[d for d, _ in profile if start < d < stop]+[stop]
    for a, b in zip(ends, ends[1:]):
        if b-a > .2:
            za, zb = level(profile, a)+lift, level(profile, b)+lift
            face(m, at(a, -half, za), at(a, half, za), at(b, half, zb), at(b, -half, zb), (0, 0, 1), tint)


def sideline(m, side, profile, columns, rows, portals):
    """A bowed grandstand in straight sections, with a sawtooth front wall."""
    last = profile[-1][0]
    stations = [-61+122*i/columns for i in range(columns+1)]
    starts = [33+BOW*((a+b)/2)**2 for a, b in zip(stations, stations[1:])]
    for i, (a, b) in enumerate(zip(stations, stations[1:])):
        d0 = starts[i]
        maroon = side < 0 and columns//2-2 <= i <= columns//2+1
        edge = lambda d, end, z, a=a, b=b: spot(side, d, b if end else a, z)
        paint = [BENCH]*(len(profile)-1)
        if maroon:
            lower = [(33, .5), (59, level(profile, 59)), (77, 19.4)]
            deck(m, lower, edge, d0, [rows[0]*2//3, rows[0]//2], [BENCH, MAROON])
        else:
            deck(m, profile, edge, d0, rows, paint)
        z = level(profile, d0)+1.0
        face(m, edge(d0, 0, -.6), edge(d0, 1, -.6), edge(d0, 1, z), edge(d0, 0, z), (-side, 0, 0), CREAM)
        face(m, edge(d0, 0, z-1), edge(d0, 1, z-1), edge(d0, 1, z), edge(d0, 0, z), (side, 0, 0), CREAM)
        if i:
            c, d = sorted((starts[i-1], d0))
            if d-c > .3:
                way = (0, 1 if starts[i-1] > d0 else -1, 0)
                zc, zd = level(profile, c)+1, level(profile, d)+1
                for turn in (1, -1):
                    face(m, spot(side, c, a, -.6), spot(side, d, a, -.6), spot(side, d, a, zd),
                         spot(side, c, a, zc), (0, way[1]*turn, 0), CREAM)
            if m.detail:
                def lane(d, off, z, a=a):
                    x, y, z = spot(side, d, a, z)
                    return x, y+off, z
                slope(m, profile, lane, max(starts[i-1], d0)+.4, last-.3, .5, AISLE, .42)
        if m.detail:
            for d in portals:
                w = (a+b)/2
                x, y, z = spot(side, d, w, level(profile, d))
                turn = atan2(2*BOW*y, 1)*side
                m.box(x, y, z-.5, 3.4, 2.5, 2.1, CONCRETE, turn, bottom=False)
                near = [spot(side, d-1.74, w, 0)[0], y]
                m.box(near[0]-side*.03, y, z-.35, .1, 1.9, 1.7, DARK, turn, bottom=False)


def stringer(m, side, end, profile, solid):
    """Solid end wall near the field, then a deep edge beam under open air."""
    w = 61*end
    cuts = sorted({33+BOW*(61-61/12)**2, solid, *[d for d, _ in profile if d > 44]})
    for a, b in zip(cuts, cuts[1:]):
        if b-a < .2:
            continue
        za, zb = level(profile, a)+1.1, level(profile, b)+1.1
        ba, bb = (-1, -1) if b <= solid else (za-4.3, zb-4.3)
        for turn, inset in ((1, 0), (-1, .9)):
            v = w-end*inset
            face(m, spot(side, a, v, ba), spot(side, b, v, bb), spot(side, b, v, zb), spot(side, a, v, za),
                 (0, end*turn, 0), CREAM)
        face(m, spot(side, a, w, za), spot(side, b, w, zb), spot(side, b, w-end*.9, zb),
             spot(side, a, w-end*.9, za), (0, 0, 1), CREAM)


def lamps(m, a, b, z, height, count, legs, feet, toward):
    """A long box truss of floodlights between two plan points."""
    turn = atan2(b[1]-a[1], b[0]-a[0])
    length = hypot(b[0]-a[0], b[1]-a[1])
    nx, ny = toward
    for off in (-.8, .8):
        for h in (0, height):
            m.beam((a[0]+nx*off, a[1]+ny*off, z+h), (b[0]+nx*off, b[1]+ny*off, z+h), .17 if m.detail else .26, STEEL, 4)
    n = count+count % 2
    if m.detail:
        for i in range(n):
            p, q = along(a, b, i/n), along(a, b, (i+1)/n)
            for off in (-.8, .8):
                lo, hi = (z, z+height) if i % 2 else (z+height, z)
                m.wire((p[0]+nx*off, p[1]+ny*off, lo), (q[0]+nx*off, q[1]+ny*off, hi), .08, "c3c9cb")
    groups = count if m.detail else count//3
    for i in range(groups):
        x, y = along(a, b, (i+.5)/groups)
        m.box(x+nx*1.05, y+ny*1.05, z+height*.2, length/groups*.62, .4, height*.58, lit("fff3d2"), turn)
    for i in range(3):
        x, y = along(a, b, (i+.5)/3)
        m.light(x+nx*1.4, y+ny*1.4, z+height*.5, 15, "fff0cf", True)
    for i in range(legs):
        x, y = along(a, b, (i+.25)/(legs-.5))
        fx, fy, fz = feet(x, y)
        m.beam((fx, fy, fz), (x-nx*.8, y-ny*.8, z), .24, STEEL, 4)
        m.beam((fx+nx*3.2, fy+ny*3.2, fz-1.2), (x+nx*.8, y+ny*.8, z), .2, STEEL, 4)
        if m.detail:
            m.wire((fx, fy, fz), (x+nx*.8, y+ny*.8, z), .09, "c3c9cb")


def grade(y):
    """Pitch level. Its ends lift slightly to clear the map's coarse terrain."""
    return .55+max(0, y-9.144)*.0367+max(0, -18.288-y)*.0176


def patch(m, x, y, w, d, lift, tint):
    """A flat marking on the pitch, split where its grade changes."""
    a, b = y-d/2, y+d/2
    cuts = [a]+[k for k in (-18.288, 9.144) if a+.01 < k < b-.01]+[b]
    for p, q in zip(cuts, cuts[1:]):
        lo, hi = grade(p)+lift, grade(q)+lift
        m.quad((x-w/2, p, lo), (x+w/2, p, lo), (x+w/2, q, hi), (x-w/2, q, hi), tint)


def field(m):
    white = "f4f2e6"
    patch(m, 0, .5, 63, 121, 0, turf("4f8246"))
    for j in range(10):
        patch(m, 0, (j-4.5)*9.144, 48.77, 9.144, .06, turf("5a9049" if j % 2 else "50863f"))
    for s in (-1, 1):
        patch(m, 0, s*50.292, 48.77, 9.144, .06, turf("477c3c"))
        patch(m, s*25.3, 0, 1.83, 113.4, .11, white)
        patch(m, 0, s*55.78, 48.8, 1.83, .11, white)
        z = grade(s*55)
        m.column(0, s*57.2, z, .2, 3.05, "e9bd45", 6)
        m.beam((0, s*57.2, z+2.95), (0, s*54.9, z+3.05), .13, "e9bd45", 4)
        m.beam((-2.82, s*54.9, z+3.05), (2.82, s*54.9, z+3.05), .12, "f0cb52", 4)
        for x in (-2.82, 2.82):
            m.wire((x, s*54.9, z+3.05), (x, s*54.9, z+12.2), .11, "f0cb52")
        # Paved bench walk beside the grass.
        patch(m, s*29.2, 0, 2.6, 82, .1, "a9a49b")
    for j in range(-10, 11):
        patch(m, 0, j*4.572, 48.77, .36 if j in (-10, 10) else .24, .12, white)
    if m.detail:
        for j in range(-49, 50):
            if j % 5:
                for x in (-6.1, 6.1):
                    patch(m, x, j*.9144, .7, .16, .13, white)


def east(m):
    sideline(m, 1, EAST, 12, [6, 1, 1, 14], (64, 82))
    for end in (-1, 1):
        stringer(m, 1, end, EAST, 60)
    st = [-61+122*i/12 for i in range(13)]
    rim = 111
    for i, (a, b) in enumerate(zip(st, st[1:])):
        p = lambda d, end, z, a=a, b=b: spot(1, d, b if end else a, z)
        # Parapet, underside and set-back concourse wall.
        for d, way in ((rim+.7, 1), (rim, -1)):
            face(m, p(d, 0, 33.5 if way > 0 else 36), p(d, 1, 33.5 if way > 0 else 36), p(d, 1, 37.6), p(d, 0, 37.6), (way, 0, 0), CREAM)
        face(m, p(rim, 0, 37.6), p(rim, 1, 37.6), p(rim+.7, 1, 37.6), p(rim+.7, 0, 37.6), (0, 0, 1), CREAM)
        face(m, p(88, 0, 22.8), p(88, 1, 22.8), p(rim+.7, 1, 33.5), p(rim+.7, 0, 33.5), (0, 0, -1), SHADE)
        face(m, p(88, 0, 3), p(88, 1, 3), p(88, 1, 22.8), p(88, 0, 22.8), (1, 0, 0), SHADE)
        # Concourse slab on the hill side.
        face(m, p(88, 0, 17.2), p(88, 1, 17.2), p(101, 1, 17.2), p(101, 0, 17.2), (0, 0, 1), CONCRETE)
        face(m, p(101, 0, 16.2), p(101, 1, 16.2), p(101, 1, 18.3), p(101, 0, 18.3), (1, 0, 0), CREAM)
        face(m, p(88, 0, 16.2), p(88, 1, 16.2), p(101, 1, 16.2), p(101, 0, 16.2), (0, 0, -1), SHADE)
    # Closed bay ends below the edge beam, set back into shadow.
    for end in (-1, 1):
        w = 57.5*end
        face(m, spot(1, 58, w, -1), spot(1, 88, w, -1), spot(1, 88, w, 22.6), spot(1, 58, w, 8.6), (0, end, 0), SHADE)
    for i, w in enumerate(st):
        w *= .985
        y = spot(1, 109, w, 0)[1]
        turn = atan2(2*BOW*y, 1)
        for d, size in ((109, 1.3), (100, 1.1)):
            x, y, _ = spot(1, d, w, 0)
            m.box(x, y, 3, size, 1.1, level(EAST, d)-4.8, CONCRETE, turn, top=False, bottom=False)
        if m.detail:
            m.beam(spot(1, 100, w, 19), spot(1, 110.8, w, 32.9), .5, CONCRETE, 4)
    if m.detail:
        for end in (-1, 1):
            for d in (68, 78, 88):
                x, y, _ = spot(1, d, 60.6*end, 0)
                m.box(x, y, 3, 1.1, 1, level(EAST, d)-5.6, CONCRETE, top=False, bottom=False)
    for end in (-1, 1):
        a, b = (110.0, 19*end), (92.3, 84.5*end)
        run = hypot(b[0]-a[0], b[1]-a[1])
        n = (-abs(b[1]-a[1])/run, -end*abs(a[0]-b[0])/run)
        def feet(x, y):
            return (rim-BOW*y*y+.4, y, 37)
        lamps(m, a, b, 47.9, 2.2, 18, 6, feet, n)


def wing(m, end):
    """One angled arm of the west pavilion."""
    inner = [(-75, 28*end), (-69, 57*end), (-59, 79*end)]
    outer = [(-79, 87*end), (-88, 60*end), (-95, 28*end)]
    ring = inner+outer
    if end < 0:
        ring = ring[::-1]
    m.prism(ring, 2, 39.5, PRECAST, cap=ROOF)
    cx, cy = [sum(v)/6 for v in zip(*ring)]
    # Raised parapet around the flat roof.
    inside = [(x+(cx-x)*.07, y+(cy-y)*.035) for x, y in ring]
    for (a, b), (c, d) in zip(edges(ring), edges(inside)):
        m.quad((*a, 39.5), (*b, 39.5), (*b, 41), (*a, 41), PRECAST)
        m.quad((*d, 39.5), (*c, 39.5), (*c, 41), (*d, 41), CREAM)
        m.quad((*a, 41), (*b, 41), (*d, 41), (*c, 41), CREAM)
    for k in (0, 1):
        # Field side: a tall raked window over a lower club gallery.
        a, b = inner[k], inner[k+1]
        w = m.wall(a, b) if end > 0 else m.wall(b, a)
        w.panel(w.length/2, 28.9, w.length-1.2, 6.4, PANE, .12)
        w.panel(w.length/2, 22.6, w.length-1.2, 3.0, glass("35424d"), .12)
        n = round(w.length/5.2)
        for i in range(n):
            s = .6+(w.length-1.2)*(i+.5)/n
            if (3*i+k+(end > 0)) % 5 == 0:
                w.panel(s, 29.1, 3.6, 2.6, window("66717a"), .17)
            if m.detail and i:
                w.panel(.6+(w.length-1.2)*i/n, 28.9, .17, 6.4, metal("8d989e"), .2)
        w.box(w.length/2, 26.3, w.length, 1.6, 1.9, CREAM, .2)
        w.box(w.length/2, 35.6, w.length, 2.6, 1.2, CREAM, .4)
        # Public side: small paired windows and square openings above.
        a, b = outer[k], outer[k+1]
        w = m.wall(a, b) if end > 0 else m.wall(b, a)
        w.panel(w.length/2, 2, w.length, 8.4, STONE, .12)
        if end < 0:
            s0, s1 = (1.5, w.length-1.5)
            if k == 0:
                s1 = w.length-10
            w.panel((s0+s1)/2, 11.2, s1-s0, 8.0, DARK, .10)
            w.box((s0+s1)/2, 19.2, s1-s0+1, 1.5, 1.8, CREAM, .5)
            w.panel((s0+s1)/2, 21.3, s1-s0, 1.7, DARK, .10)
            for i in range(5):
                s = s0+(s1-s0)*i/4
                w.box(s, 9.8, 1.1, 1.2, 9.4, CREAM, .5)
                if m.detail and i < 4:
                    w.box(s+(s1-s0)/8, 14.6, (s1-s0)/4, .6, .9, CONCRETE, .35)
        n = 5
        for i in range(n):
            s = w.length*(i+.5)/n
            on = (i*2+k+(end > 0)) % 5 == 1
            w.panel(s, 34.0, 3.0, 2.0, window("66717a") if on else PANE, .1)
            if m.detail:
                for z in ((25.2, 29.2) if end < 0 else (13.2, 17.4, 25.2, 29.2)):
                    for off in (-.85, .85):
                        w.panel(s+off, z, .8, 1.9, PANE, .1)
        if m.detail:
            for z in (23.6, 32.2, 37.6):
                w.panel(w.length/2, z, w.length, .28, CREAM, .14)
    a, b = inner[2], outer[0]
    w = m.wall(a, b) if end > 0 else m.wall(b, a)
    w.panel(w.length/2, 2, w.length, 7.2, STONE, .12)
    if m.detail:
        for z in (13, 18.5, 24, 29.5, 35):
            for i in (0, 1, 2):
                w.panel(w.length*.74+i*1.7, z, .75, 2, PANE, .1)
        for z in (11, 23, 34):
            w.panel(w.length/2, z, w.length, .28, CREAM, .14)
    # Light truss on the roof, just behind the field edge.
    a, b = (-79.5, 33*end), (-65.5, 78*end)
    run = hypot(b[0]-a[0], b[1]-a[1])
    n = (abs(b[1]-a[1])/run, -end*(b[0]-a[0])/run)
    lamps(m, a, b, 42.5, 1.7, 12, 5, lambda x, y: (x-n[0]*1.2, y-n[1]*1.2, 39.5), n)


def tower(m, x, y, w, d, top, rear):
    """A square corner tower with a crenellated crown."""
    m.box(x, y, 2, w, d, top-3.6, PRECAST, bottom=False, top=ROOF)
    crown = top-1.6
    m.box(x, y, crown-3.0, w+.5, d+.5, .55, CREAM)
    # Merlons sit on the wall line at both levels of detail.
    for sx in (-1, 1):
        for j in (-1, 0, 1):
            m.box(x+sx*(w/2-.4), y+j*(d/2-.9), crown, .8, 1.8, 1.6, PRECAST, bottom=False)
    for sy in (-1, 1):
        for j in ((-.33, .33) if m.detail else (0,)):
            m.box(x+j*w*.55, y+sy*(d/2-.4), crown, 1.7, .8, 1.6, PRECAST, bottom=False)
    if rear:
        plan = rectangle(x, y, w, d)
        m.box(x, y, 2, w+.8, d+.8, 14, STONE, bottom=False, top=CREAM)
        for f, wall in enumerate(m.walls(plan)):
            if f == 1:
                continue
            for z, h in ((19, 4.5), (25.7, 4.5), (32.4, 4.5), (39.1, 4)):
                wall.panel(wall.length/2, z, wall.length*.46, h, STONE, .09)


def pavilion(m):
    for end in (-1, 1):
        wing(m, end)
        tower(m, -102.4, 25.3*end, 9.4, 11.4, 49.8, True)
        tower(m, -81, 25*end, 8.6, 9.6, 49.1, False)
        m.box(-91.5, 25*end, 2, 13, 9.5, 43.3, PRECAST, bottom=False, top=ROOF)
    m.box(-88.6, 0, 2, 25.2, 41, 41.1, PRECAST, bottom=False, top=ROOF)
    m.box(-81.8, 0, 43.1, 12.4, 40, 1.2, CREAM, bottom=False, top=ROOF)
    # Press and suite floors step forward over the seats.
    front = m.wall((-76, -20.3), (-76, 20.3))
    for k, z in enumerate((21.5, 27.8, 34.1)):
        front.panel(20.3, z+1.4, 39.6, 3.2, PANE, .1)
        front.box(20.3, z+4.6, 40.6, 2.2, 2.6, CREAM, .5)
        for i in range(8):
            if (i*3+k*2) % 7 == 1:
                front.panel(2.6+i*5.05, z+1.55, 3.9, 2.4, window("66717a"), .15)
            if m.detail and i:
                front.panel(.35+i*4.95, z+1.4, .16, 3.2, metal("8d989e"), .18)
    # Main entrance: stone base, broad shallow arch and glazed floors above.
    back = m.wall((-101.2, 20), (-101.2, -20))
    back.panel(20, 2, 39, 15.6, STONE, .1)
    n = 7
    for k in range(5):
        z = 18.6+k*4.5
        back.panel(20, z, 39, 2.9, PANE, .1)
        for i in range(n):
            if (i*2+k*3) % 7 == 2:
                back.panel(20+(i-3)*5.57, z+.15, 4.2, 2.5, window("66717a"), .15)
    for i in range(n+1):
        back.box(.6+i*38.8/n, 18, .5, .7, 23.2, metal("e4e3de"), .3)
    if m.detail:
        for i in range(8):
            back.panel(4+i*4.57, 13.6, 2.1, 2.1, PANE, .15)
    arc = [(2.5+35*i/10, 8.4+3.4*sin(pi*i/10)) for i in range(11)]
    back.panel(20, 5.5, 34, 3.6, DARK, .14)
    for (a, z), (b, top) in zip(arc, arc[1:]):
        p, q = back.pt(a, z-.2, .7), back.pt(b, top-.2, .7)
        m.quad(back.pt(a, 8.0, .16), back.pt(b, 8.0, .16), back.pt(b, top, .16), back.pt(a, z, .16), DARK)
        m.quad(p, q, back.pt(b, top+1.5, .7), back.pt(a, z+1.5, .7), CREAM)
        m.quad(back.pt(a, z+1.5, .7), back.pt(b, top+1.5, .7), back.pt(b, top+1.5, .1), back.pt(a, z+1.5, .1), CREAM)
    for s in (2.6, 11.2, 20, 28.8, 37.4):
        back.box(s, 5, 1.7, 1.8, 3.6, STONE, .8)
        back.box(s, 8.6, 1.0, 1.1, 2+1.6*sin(pi*(s-2.5)/35), CREAM, .5)
    for s in (6.9, 15.6, 24.4, 33.1):
        back.panel(s, 5.9, 4.6, 2.6, lit("d9b27a"), .2)
    # Flag staffs on the two rear towers (heights are estimates).
    for end in (-1, 1):
        x, y = -102.4, 25.3*end
        m.column(x, y, 48, .13, 9, metal("e9e7df"), 6, .07)
        a, b = (x, y+.1), (x+.5, y+2.8)
        for turn in (1, -1):
            face(m, (*a, 55), (*b, 54.8), (*b, 56.5), (*a, 56.8), (turn, 0, 0), MAROON if end > 0 else "c96a35")


def south(m):
    """The 2002 double deck, standing free behind the south end zone."""
    lower = [(60.6, 1.6), (79.4, 6.1), (81.8, 6.2), (81.9, 8.6), (91.5, 12.2)]
    lo = lambda d, end, z: ((1 if end else -1)*(34+(d-60.6)*.36), -d, z)
    deck(m, lower, lo, 60.6, [7, 1, 1, 5], [BENCH, BENCH, BENCH, MAROON])
    face(m, lo(60.6, 0, -.6), lo(60.6, 1, -.6), lo(60.6, 1, 2.6), lo(60.6, 0, 2.6), (0, 1, 0), STONE)
    face(m, lo(81.85, 0, 6.2), lo(81.85, 1, 6.2), lo(81.85, 1, 9), lo(81.85, 0, 9), (0, 1, 0), CREAM)
    upper = [(86.6, 17.4), (95, 19.2), (95.1, 21.3), (121.6, 38)]
    def up(d, end, z):
        half = 46.5+(d-86.6)*.36 if d < 117 else 57.4-(d-117)*1.0
        return ((1 if end else -1)*half, -d, z)
    upper = [*upper[:3], (117, level(upper, 117)), upper[3]]
    deck(m, upper, up, 86.6, [3, 1, 12, 2], BENCH)
    face(m, up(95.05, 0, 19.2), up(95.05, 1, 19.2), up(95.05, 1, 21.9), up(95.05, 0, 21.9), (0, 1, 0), CREAM)
    # Front fascia, club glazing below it, and the soffit.
    face(m, up(86.6, 0, 15.6), up(86.6, 1, 15.6), up(86.6, 1, 18.3), up(86.6, 0, 18.3), (0, 1, 0), CREAM)
    face(m, up(86.6, 0, 15.6), up(86.6, 1, 15.6), up(91.6, 1, 15.6), up(91.6, 0, 15.6), (0, 0, -1), SHADE)
    club = m.wall((44, -91.5), (-44, -91.5))
    club.panel(44, 11.6, 88, 4.1, PANE, .05)
    for i in (1, 4, 8, 11):
        club.panel(3.7+i*7.33, 12.4, 4.6, 2.4, window("66717a"), .1)
    cuts = [86.6, 95, 117, 121.6]
    for a, b in zip(cuts, cuts[1:]):
        za, zb = level(upper, a), level(upper, b)
        for end in (0, 1):
            s = 1 if end else -1
            for turn, off in ((1, 0), (-1, -1.1)):
                p, q = up(a, end, 0), up(b, end, 0)
                p, q = (p[0]+s*off, p[1]), (q[0]+s*off, q[1])
                face(m, (*p, za-2.6), (*q, zb-3.2), (*q, zb+1.7), (*p, za+1.7), (s*turn, -.01, 0), CREAM)
            p, q = up(a, end, za+1.7), up(b, end, zb+1.7)
            face(m, p, q, (q[0]-s*1.1, q[1], q[2]), (p[0]-s*1.1, p[1], p[2]), (0, 0, 1), CREAM)
    back = [up(121.6, 0, 0), up(121.6, 1, 0)]
    for y, way, base in ((-122.5, -1, 34.6), (-121.6, 1, 37.8)):
        face(m, (back[0][0], y, base), (back[1][0], y, base), (back[1][0], y, 39.4), (back[0][0], y, 39.4), (0, way, 0), CREAM)
    face(m, (back[0][0], -121.6, 39.4), (back[1][0], -121.6, 39.4), (back[1][0], -122.5, 39.4), (back[0][0], -122.5, 39.4), (0, 0, 1), CREAM)
    for a, za, b, zb in ((106, 26.0, 117, 32.4), (117, 32.4, 122.4, 34.6)):
        p = lambda d, end, z: (*up(min(d, 121.6), end, 0)[:1], -d, z)
        face(m, p(a, 0, za), p(a, 1, za), p(b, 1, zb), p(b, 0, zb), (0, 0, -1), SHADE)
    # Recessed concourses with projecting balconies between curved ribs.
    m.box(0, -98.8, -1.5, 88, 14.4, 17, STONE, bottom=False, top=SHADE)
    m.box(0, -100.3, 15.5, 92, 11.4, 5.4, SHADE, bottom=False, top=False)
    face(m, (-49, -106, 20), (49, -106, 20), (49, -106, 26), (-49, -106, 26), (0, -1, 0), SHADE)
    for z in (6.2, 12.4, 18.6):
        m.box(0, -108.8, z, 96, 5.8, .7, CONCRETE)
        m.box(0, -111.7, z, 96, .35, 1.9, CREAM)
    for i in range(9):
        x = -46+i*11.5
        # (outer y, height, inner y): a column that flares into the cantilever.
        line = [(-113.2, -1.5, -111.2), (-113.4, 17, -111.0), (-115.2, 25, -109), (-121.8, 34.4, -109)]
        for (a, z, b), (c, top, d) in zip(line, line[1:]):
            for s in (-1, 1):
                face(m, (x+s*.55, a, z), (x+s*.55, b, z), (x+s*.55, d, min(top, 27.8 if d > -110 and top > 30 else top)),
                     (x+s*.55, c, top), (s, 0, 0), CONCRETE)
            face(m, (x-.55, a, z), (x+.55, a, z), (x+.55, c, top), (x-.55, c, top), (0, -1, 0), CREAM)
    # Stair and lift stacks at both corners.
    for s in (-1, 1):
        m.box(s*54.5, -101, -1.5, 9, 8, 24.5, PRECAST, bottom=False, top=ROOF)
        for z in (6.2, 12.4, 18.6):
            m.box(s*59, -107, z, 13, 13, .7, CONCRETE)
            for x, y, w, d in ((59, -113.3, 13, .35), (65.4, -107, .35, 13)):
                m.box(s*x, y, z, w, d, 1.9, CREAM)
        for x, y in ((54, -112), (64, -112), (64, -102)):
            m.box(s*x, y, -1.5, .9, .9, 20.2, CONCRETE, bottom=False, top=False)
    # A raised central camera deck and tall thin rods along the rear rim.
    m.box(0, -120.6, 37.4, 4.2, 2.6, 3, CREAM, bottom=False, top=ROOF)
    if m.detail:
        for j in range(1, 10):
            x = -47+j*9.4
            slope(m, lower, lambda d, o, z, j=j: ((-1+j/5)*(34+(d-60.6)*.36)+o, -d, z), 61, 91, .5, AISLE, .42)
            slope(m, upper, lambda d, o, z, j=j: ((-1+j/5)*(46.5+(min(d, 117)-86.6)*.36)+o, -d, z), 95.2, 121, .55, AISLE, .5)
        for x in (-41, -20.5, 0, 20.5, 41):
            m.box(x, -97.5, 21.2, 3, 3.2, 2.9, CONCRETE, bottom=False)
            m.box(x, -95.87, 21.3, 2.1, .1, 2, DARK, bottom=False)
        m.box(0, -83.4, 8, 4, 3.2, 3, CONCRETE, bottom=False)
        m.box(0, -81.77, 8.2, 3, .1, 2.3, DARK, bottom=False)


def north(m):
    """Low bleachers with canted corners below the freestanding board."""
    rake = [(62, 2.8), (79.6, 5.7), (81.8, 6.1), (81.9, 7.6), (101.6, 15.4)]
    lo = lambda d, end, z: ((1 if end else -1)*(33+(d-62)*.27), d, z)
    deck(m, rake[:3], lo, 62, [7, 1], BENCH)
    face(m, lo(62, 0, -.6), lo(62, 1, -.6), lo(62, 1, 3.8), lo(62, 0, 3.8), (0, -1, 0), STONE)
    for end in (0, 1):
        face(m, lo(62, end, -.6), lo(81.8, end, -.6), lo(81.8, end, 7), lo(62, end, 3.8), (1 if end else -1, 0, 0), CREAM)
    near = [(43, 78), (33, 82), (-33, 82), (-43, 78)]
    far = [(51.5, 90), (32, 101.8), (-32, 101.8), (-51.5, 90)]
    for i in range(3):
        def at(d, end, z, i=i):
            return (*along(near[i+end], far[i+end], (d-81.9)/19.7), z)
        deck(m, rake[3:], at, 81.9, [9], BENCH)
        out = ((1, .8, 0), (0, 1, 0), (-1, .8, 0))[i]
        a, b, c, d = near[i], near[i+1], far[i], far[i+1]
        face(m, (*a, 5), (*b, 5), (*b, 8.6), (*a, 8.6), [-v for v in out], CREAM)
        face(m, (*c, 2), (*d, 2), (*d, 13.2), (*c, 13.2), out, SHADE)
        face(m, (*c, 13.2), (*d, 13.2), (*d, 16.5), (*c, 16.5), out, CREAM)
        face(m, (*c, 15.4), (*d, 15.4), (*d, 16.5), (*c, 16.5), [-v for v in out], CREAM)
        n = 8 if i == 1 else 3
        for j in range(n):
            x, y = along(c, d, (j+.5)/n)
            m.box(x, y, 2, .7, .9, 11.4, CONCRETE, bottom=False, top=False)
        if m.detail:
            for j in range(1, 5 if i == 1 else 3):
                def lane(d, o, z, j=j, k=5 if i == 1 else 3):
                    x, y, z = along(at(d, 0, z), at(d, 1, z), j/k)
                    return x+o, y, z
                slope(m, rake[3:], lane, 82.1, 101.4, .5, "d0cdc4", .42)
    for i, s in ((0, 1), (3, -1)):
        a, b = near[i], far[i]
        for turn in (1, -1):
            face(m, (*a, 1), (*b, 1), (*b, 16.5), (*a, 8.6), (s*turn, -.7*turn, 0), CREAM)
    # Team tunnel at the middle of the end-zone wall.
    m.box(0, 61.9, -.4, 4.4, .5, 4, DARK, bottom=False)
    # Video board: blank panel, steel frame and four masts.
    for x in (-14, -5, 5, 14):
        m.box(x, 111.6, 1.5, 1.5, 1.7, 31.5, metal("8b8f92"), bottom=False)
    m.box(0, 109.7, 19.6, 38, 2.6, 14.6, metal("4a4b50"))
    board = m.wall((-19, 108.4), (19, 108.4))
    board.panel(19, 21.6, 35.6, 10.8, display("4d6170"), .08)
    if m.detail:
        rear = m.wall((19, 111), (-19, 111))
        for i in range(9):
            rear.panel(3+i*4, 20, .25, 13.8, metal("7b7f83"), .06)
        rear.panel(19, 26.6, 37, .3, metal("7b7f83"), .08)


def build(m):
    field(m)
    east(m)
    sideline(m, -1, WEST, 12, [16, 1], (58,))
    for end in (-1, 1):
        stringer(m, -1, end, WEST, 90)
    pavilion(m)
    south(m)
    north(m)
