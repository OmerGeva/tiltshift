"""Mike A. Myers Stadium · Austin, Texas."""
from math import cos, hypot, pi, sin, tau
from art import (
    along, brick, circle, display, edges, lit, lit_stone, metal, pavers, rectangle, scale,
    seats, turf, window,
)

PLACE = {'name': 'Mike A. Myers Stadium',
 'at': [-97.73005656, 30.28257225],
 'angle': -14.5,
 'group': 'attraction',
 'order': 81,
 'view': [-9, 0.6, 8.12, 17.238, 45, -48.5],
 'detail': 67,
 'replace': [[-88.04, -6.57, 3, 3], [78.6, 79.6, 8, 14], [78.4, -77.4, 8, 14]],
 'clear': [[-10.5, 2, 207, 164], [0, 0, 104, 196], [-83, -90, 47, 25]],
 'anchor': [-1, 3, 8.42]}

# Heights are above the pitch. The pitch is F above the local street datum.
F = 2.52
DECK = 6.06
CREAM = lit_stone("dccfb7")
CONCRETE = "bdb4a3"
BRICK = brick("b98a66")
STEEL = metal("9aa6ab")
DARK = "3c4143"
TRACK = "a04a3c"
IVORY = "f6eedd"
JOINTS = [-60, -41, -22.5, 0, 22.5, 41, 60]


def rake(m, near, far, low, high, rows, tread, riser, far_tint):
    """Stepped benches from a front edge up to a back edge."""
    (a, b), (c, d) = near, far
    # Wind every tread so that it faces the sky.
    if (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]) < 0:
        a, b, c, d = b, a, d, c
    if not m.detail:
        m.quad((*a, F+low), (*b, F+low), (*d, F+high), (*c, F+high), far_tint)
        return
    for i in range(rows):
        s, t = i/rows, (i+1)/rows
        z, top = F+low+(high-low)*s, F+low+(high-low)*t
        p, q, u, v = along(a, c, s), along(b, d, s), along(a, c, t), along(b, d, t)
        m.quad((*p, z), (*q, z), (*q, top), (*p, top), riser)
        m.quad((*p, top), (*q, top), (*v, top), (*u, top), tread)


def face(m, a, b, z, za, zb, tint):
    """An upright wall with a sloping top."""
    m.quad((*a, F+z), (*b, F+z), (*b, F+zb), (*a, F+za), tint)


def aisle(m, a, b, za, zb, width, tint):
    """A flight of steps laid over the benches."""
    dx, dy = b[0]-a[0], b[1]-a[1]
    n = hypot(dx, dy)
    u, v = -dy/n*width/2, dx/n*width/2
    m.quad((a[0]-u, a[1]-v, F+za), (b[0]-u, b[1]-v, F+zb),
           (b[0]+u, b[1]+v, F+zb), (a[0]+u, a[1]+v, F+za), tint)


def mast(m, x, y, base, top):
    """One pole with four rows of lamps turned to the pitch."""
    m.column(x, y, F+base, .42, top-base, STEEL, 8 if m.detail else 5, upper=.26)
    dx, dy = -x, -y*.55
    n = hypot(dx, dy)
    dx, dy = dx/n, dy/n
    # A wall faces to the right of its direction.
    w = m.wall((x+dx*.5+dy*2.5, y+dy*.5-dx*2.5), (x+dx*.5-dy*2.5, y+dy*.5+dx*2.5))
    side = 1 if w.sn*dx-w.cs*dy > 0 else -1
    if m.detail:
        for j in range(4):
            w.box(2.5, F+top-3.3+j*.95, 5, .16, .13, "596268")
            for i in range(6):
                w.panel(.42+i*.832, F+top-3.12+j*.95, .6, .62, lit("fff5da"), side*.16)
    else:
        w.box(2.5, F+top-3.3, 5, .2, 3.5, lit("d9d2bd"))
    m.light(x+dx, y+dy, F+top-1.6, 27, "fff3d6", True)


def ground(m):
    """Track surface, lanes, pitch and field events."""
    r0, half, lane = 37.26, 41, 1.2192
    n = 32 if m.detail else 13

    def oval(r):
        return [(s*r*cos(i*pi/n), s*(half+r*sin(i*pi/n))) for s in (1, -1) for i in range(n+1)]

    apron = [(-58.4, -84.9), (-31.7, -84.8), (-20.5, -91), (-9.6, -94.3), (1.8, -95.2),
             (13.2, -93.7), (24, -89.8), (41.1, -90.2), (41.4, -78.1), (47.6, -79.5), (52.6, -60),
             (52.6, 62), (50.8, 75), (43.4, 86.4), (31.2, 93.4), (13, 94.9), (-1.3, 94.6),
             (-12.3, 93.3), (-21, 90.3), (-28.2, 86.5), (-58, 86.6)]
    m.prism(apron, -5.74, F, CONCRETE, cap=TRACK)
    for i in range(10) if m.detail else (0, 9):
        r = r0+lane*i
        m.cap(oval(r+.075), F+.06, IVORY, [oval(r-.075)])
        if m.detail and 0 < i < 9:
            k = 2*pi*i*lane/r
            m.cap(rectangle((r+.61)*cos(k), half+(r+.61)*sin(k), 1.2, .2, k), F+.1, "e3bd57")
    m.cap(rectangle(-42.75, -half, 10.97, .3), F+.1, IVORY)
    m.cap(rectangle(42.75, half, 10.97, .3), F+.1, IVORY)

    # Grass reaches the kerb on both sides and stops square behind the goals.
    r = 36.9
    bend = [(r*cos(i*.0815), half+r*sin(i*.0815)) for i in range(6)]
    top = bend+[(-x, y) for x, y in bend[::-1]]
    m.cap(top+[(-x, -y) for x, y in top], F+.05, turf("5d9049"))
    for j in range(0, 14, 2):
        m.cap(rectangle(0, (j-6.5)*7.5, 68, 7.5), F+.09, turf("6b9f54"))

    def line(x, y, w, d):
        m.cap(rectangle(x, y, w, d), F+.14, "f2f6e9")
    for s in (-1, 1):
        line(s*34, 0, .26, 105.2)
        line(0, s*52.5, 68.1, .26)
        for w, d in ((40.32, 16.5), (18.32, 5.5)):
            for t in (-1, 1):
                line(t*w/2, s*(52.5-d/2), .22, d)
            line(0, s*(52.5-d), w, .22)
        y, z = s*52.5, F+.1
        for x in (-3.66, 3.66):
            m.wire((x, y, z), (x, y, z+2.44), .08, "f2f6e9")
            m.wire((x, y, z+2.44), (x, y+s*1.7, z), .05, "f2f6e9")
        m.wire((-3.66, y, z+2.44), (3.66, y, z+2.44), .08, "f2f6e9")
    line(0, 0, 68, .24)
    m.cap(circle(0, 0, 9.27, 32), F+.17, "f2f6e9", [circle(0, 0, 9.01, 32)])

    # Twin jump lanes with sand pits beside the west stand.
    for y, start, end in ((-1.6, 3.2, 47), (-71, -66.4, -8)):
        m.cap(rectangle(-54.1, y, 7.2, 8.4), F+.07, "ddc79c")
        if m.detail:
            for x in (-55.9, -52.3):
                for t in (-.62, .62):
                    m.cap(rectangle(x+t, (start+end)/2, .1, end-start), F+.07, IVORY)
    # Landing mat in the north bend, throwing circles in the south.
    m.box(0, 74.2, F, 7, 3.5, .7, "d9dcda")
    for x, y in ((-16, -66.5), (1.6, -73), (-12, 63)):
        m.cap(rectangle(x, y, 4.6, 4.6), F+.07, "cfc6b2")
        if m.detail:
            m.cap(circle(x, y, 1.25, 14), F+.11, "8d8a82")
    # Low retaining wall around the south apron.
    rim = apron[1:7]
    for a, b in zip(rim, rim[1:]):
        w = m.wall(a, b)
        w.box(w.length/2, F-2, w.length+.2, .4, 4.2, CREAM, out=.2)


def west(m):
    """Bleachers against the parking deck, with walk-out portals at pitch level."""
    x0, x1, z0, z1 = -58.6, -74.6, .4, 5.95
    notch = -67.9
    zn = z0+(z1-z0)*(notch-x0)/(x1-x0)
    cuts = [-57.25, -38.75, -20.5, 1.6, 22.9, 42.15, 60.45]
    ends = [-75.5]+[c+d for c in cuts for d in (-.9, .9)]+[77.8]
    for k in range(8):
        a, b = ends[2*k], ends[2*k+1]
        center = 2 <= k <= 5
        rake(m, ((x0, a), (x0, b)), ((x1, a), (x1, b)), z0, z1, 17,
             seats("bd6a3b") if center else "ccd0cf", "8c9192" if not center else "8a6551",
             "b26c45" if center else "b7bbba")
        face(m, (x0, a), (x0, b), -.2, z0, z0, CONCRETE)
        if m.detail:
            aisle(m, (x0-.4, (a+b)/2), (x1, (a+b)/2), z0+.42, z1+.12, 1.15, "aba79c")
        for y in (a, b):
            face(m, (x0, y), (x1, y), -.3, z0, z1, CONCRETE)
    for y in cuts:
        rake(m, ((notch, y-.9), (notch, y+.9)), ((x1, y-.9), (x1, y+.9)), zn, z1, 8,
             "c2bcae", "9d978b", "b3ada0")
        m.quad((notch, y-.9, F), (notch, y+.9, F), (notch, y+.9, F+zn), (notch, y-.9, F+zn), DARK)
        m.cap(rectangle((x0+notch)/2, y, x0-notch, 1.8), F+.07, "55534f")


def deck(m):
    """The parking structure below the flat west concourse."""
    plan = [(-113, -78), (-74.6, -78), (-74.6, 80.4), (-107.6, 80.4), (-107.6, 75.8), (-113, 75.8)]
    ramp = [(-93, -60), (-77, -60), (-77, -1), (-93, -1)]
    m.prism(plan, -11, F+DECK, BRICK, cap=False)
    m.cap(plan, F+DECK, pavers("cfc5b2"), [ramp])
    a, b, c, d = ramp
    low = 3.1
    m.quad((*a, F+low), (*b, F+low), (*c, F+DECK), (*d, F+DECK), "aaa598")
    face(m, a, b, low, DECK, DECK, CONCRETE)
    for p, q in ((a, d), (b, c)):
        m.quad((*p, F+low), (*q, F+DECK), (*q, F+DECK+.02), (*p, F+DECK), CONCRETE)
    # Parapets
    top = 1.35
    for x, y, w, d in [(-112.75, -42.5, .5, 71), (-112.75, 46.2, .5, 59.2), (-110.3, 75.55, 5.4, .5),
                       (-107.35, 78, .5, 4.8), (-91, 80.15, 33, .5), (-93.2, -31, .4, 58),
                       (-85, -60.2, 16.4, .4), (-74.95, 0, .5, 156)]:
        m.box(x, y, F+DECK, w, d, top, CREAM, bottom=False)

    # Precast piers and open parking bays, following the street as it falls south.
    street = m.wall((-113, 75.8), (-113, -78))
    north = m.wall((-74.6, 80.4), (-107.6, 80.4))
    for w, n in ((street, 17), (north, 4)):
        step = w.length/n
        for z in (4.95, .95, -3.05) if w is street else (4.95, .95):
            w.box(w.length/2, F+z, w.length, .3, 1.12, CREAM, out=.1)
        for i in range(n):
            s = (i+.5)*step
            for level, z in enumerate((2.1, -1.9, -5.9) if w is street else (2.1,)):
                # Leave the bays behind the stair pavilion solid.
                if w is street and 6 < i < 9 or z < -5 and i < 9:
                    continue
                occupied = (i*5+level*3) % 7 == 0
                w.panel(s, F+z, step-1.5, 2.6, window("4d4a45") if occupied else DARK, .06)
        if m.detail:
            for i in range(n+1):
                w.box(min(max(i*step, .5), w.length-.5), -11, 1.05, .8, F+DECK+11, CREAM, out=.2)

    # Brick stair pavilion on Clyde Littlefield Drive.
    m.box(-109.7, 7.4, -9, 8, 18, F+10.2+9, BRICK, top="b9b2a3")
    for z, h in ((9.9, 1.1), (5.6, .6)):
        m.box(-109.7, 7.4, F+z, 8.5, 18.5, h, CREAM, top="c4bcab")
    if m.detail:
        w = m.wall((-113.7, 16.4), (-113.7, -1.6))
        w.row(4, F+6.7, 2.4, 2.7, lambda i: window("56646a") if i == 1 else "4c5a61", margin=1)
        w.row(4, F-4.4, 3.8, 2.7, lambda i: window("56646a") if i in (1, 2) else "4c5a61", margin=1)
    # Three shade roofs along the concourse.
    for y in (-.7, 24, 48.6):
        ring = rectangle(-93.2, y, 9.7, 11.4)
        m.prism(ring, F+9.15, F+9.45, "8b8d88", cap=False, bottom=True)
        m.prism(ring, F+9.45, F+10.1, "9a9b94", roof=scale(ring, .08, -93.2, y))
        for p in rectangle(-93.2, y, 8.2, 9.9):
            m.column(*p, F+DECK, .2, 3.1, STEEL, 5, cap=False)
    # Press box, glazed toward the track.
    m.box(-78.1, 3.6, F+DECK, 7.4, 18.8, 4.3, BRICK)
    m.box(-78.1, 3.6, F+DECK+4.3, 8, 19.4, .75, CREAM, top="c9c1b0")
    m.box(-77.6, .5, F+DECK+5.05, 2.6, 2.6, 2.1, "b9bdba")
    w = m.wall((-74.4, -5.8), (-74.4, 13))
    for i in range(8):
        w.panel(1.2+i*2.343, F+7.6, 2.1, 2.05, window("4c6470") if i in (1, 4, 5) else "3e535d", .06)
    # Locker rooms at the south end.
    m.prism([(-104.2, -101.8), (-86.8, -98.6), (-88.1, -90.7), (-81.7, -89.9), (-80.9, -97.4),
             (-60.5, -97.4), (-60.5, -78), (-106.2, -78)], -11, F+4.4, BRICK, cap="bdb5a6")
    for a, b in (((-104.2, -101.8), (-86.8, -98.6)), ((-80.9, -97.4), (-60.5, -97.4)),
                 ((-60.5, -97.4), (-60.5, -78)), ((-106.2, -78), (-104.2, -101.8))):
        w = m.wall(a, b)
        w.box(w.length/2, F+3.7, w.length+.3, .5, 1.15, CREAM)
        if m.detail:
            n = max(3, round(w.length/4.4))
            w.row(n, F-.1, 2.3, 2.3, lambda i: window("596468") if i % 4 == 1 else "46545b", margin=1)


def east(m):
    """A concrete lower tier that turns the north corner, below open aluminium stands."""
    bench, shade, mean = "c9c5ba", "938e83", "b1ada2"
    alloy, under, bright = "d9dcdc", "8f9596", "c2c6c6"
    near = [(47.2, -79.5), (51.1, -60), (51.1, 60), (49.6, 74), (42.6, 85), (30.6, 91.6)]
    back = [(57, -82), (63, -60), (63, 60), (59.6, 78.7), (50, 91), (33.6, 99.4)]
    low, top = .5, 5.45
    for i in range(5):
        # The last section climbs with the ground beyond the bend.
        front = 1.15 if i == 4 else low
        rake(m, (near[i], near[i+1]), (back[i], back[i+1]), front, top, 13, bench, shade, mean)
        # Raised kerb along the front row
        w = m.wall(near[i], near[i+1])
        depth = 2.6 if i == 4 else 1.4
        w.box(w.length/2, F-.5, w.length+.4, depth, front+.55, CREAM, out=.1-depth/2)
        face(m, back[i], back[i+1], -4, top, top, CONCRETE)
    for p, q, z in ((near[0], back[0], low), (near[-1], back[-1], 1.15), (near[-2], back[-2], 1.15)):
        face(m, p, q, -4, z, top, CREAM)
    if m.detail:
        for y in JOINTS:
            aisle(m, (51.4, y), (63, y), low+.45, top+.1, 1.2, "a29b8d")
        for i in (3, 4):
            aisle(m, near[i], back[i], low+.45, top+.1, 1.2, "a29b8d")
    # Cross aisle
    walk = [(57, -82), (62.6, -82), (67.3, -60), (67.3, 60), (62.8, 82.3), (59.6, 78.7), (63, 60), (63, -60)]
    m.prism(walk, F, F+top, CONCRETE, cap="b9b1a2")

    z0, z1 = 6.2, 13.9
    for k, (a, b) in enumerate(zip(JOINTS, JOINTS[1:])):
        rake(m, ((65, a), (65, b)), ((84.4, a), (84.4, b)), z0, z1, 21, alloy, under, bright)
        if k in (1, 4):
            # Two blocks continue higher.
            rake(m, ((84.4, a), (84.4, b)), ((88.8, a), (88.8, b)), z1, 15.75, 5, alloy, under, bright)
            for y in (a, b):
                face(m, (84.4, y), (88.8, y), 13, z1, 15.75, "8b9091")
            face(m, (88.8, a), (88.8, b), 13, 15.75, 15.75, "8b9091")
    wings = [((66.4, 60), (62.8, 82.3), (76.6, 60), (72, 84.2)),
             ((67.3, -60), (62.4, -78), (76.6, -60), (70.2, -83.6))]
    for a, b, c, d in wings:
        rake(m, (a, b), (c, d), z0, 10.8, 12, alloy, under, bright)
        face(m, a, b, 5.2, z0, z0, "87503f")
        face(m, b, d, 3, z0, 10.8, "8b9091")
        face(m, c, d, 3, 10.8, 10.8, "777c7d")
    face(m, (65, -60), (65, 60), 5.2, z0, z0, "87503f")
    face(m, (84.4, -60), (84.4, 60), 3, z1, z1, "6f7475")
    for y in (-60, 60):
        face(m, (65, y), (84.4, y), 3, z0, z1, "7e8384")
    slope = (z1-z0)/19.4
    for y in JOINTS:
        side = 1 if y > 0 else -1
        c = y-side*1.7
        x = 69.4
        z = z0+slope*(x-65)
        # A dark walk-out laid over the lowest rows, with a rail on each side.
        aisle(m, (64.9, c), (x, c), z0+.44, z+.44, 2.5, "45494b")
        if m.detail:
            aisle(m, (x, c), (84.4, c), z+.45, z1+.12, 1.15, "a9adad")
            for t in (-1.25, 1.25):
                m.wire((64.9, c+t, F+z+1), (x, c+t, F+z+1), .05, "b9c0c2")
            m.wire((x, c-1.25, F+z+1.3), (x, c+1.25, F+z+1.3), .05, "b9c0c2")

    # A shallow curved screen of paired piers stands behind the benches.
    def screen(y):
        return 92.4-6.6*(y/62)**2
    pairs = [-58.8+19.6*i for i in range(7)]
    for i, y in enumerate(pairs):
        for t in (-2.6, 2.6):
            m.box(screen(y+t), y+t, F+2, 1.5, 1.5, 15.1, CREAM, bottom=False)
            m.box(screen(y+t), y+t, F+17.1, 1.85, 1.85, .5, CREAM)
        if i < 6:
            a, b = y+2.6, y+17
            w = m.wall((screen(a), a), (screen(b), b))
            w.box(w.length/2, F+15, w.length, .7, 1.85, CREAM)
            if m.detail:
                for s in (.34, .66):
                    w.box(w.length*s, F+4, .75, .6, 11, CREAM)
    # Concessions under and beside the upper stands.
    for ring, h in [(rectangle(88, 0, 6.8, 41.6), 9.15),
                    ([(72.3, 94.2), (77.6, 94.3), (86, 66.5), (79.9, 65.2)][::-1], 9.2),
                    ([(71.3, -91.5), (77.8, -91.5), (85.6, -63.5), (79.4, -61.9)], 9.2)]:
        m.prism(ring, F+1, F+h-.55, BRICK, cap=False)
        m.prism(scale(ring, 1.012, *[sum(q)/4 for q in zip(*ring)]), F+h-.55, F+h, CREAM, cap="c0b8a8")
        if m.detail:
            for a, b in edges(ring):
                w = m.wall(a, b)
                if w.length > 20 and w.sn > 0:
                    n = round(w.length/4.2)
                    w.row(n, F+5.6, 2.3, 2.5, lambda i: window("625c51") if i % 4 == 1 else "54534f", margin=1)
    # Spotting booth
    m.box(86.2, 36.4, F+14.6, 4.6, 7.4, 3.4, "e3e2da")
    m.box(86, 36.4, F+18, 5.4, 8, .3, "b1674c")
    m.box(83.86, 36.4, F+16.2, .12, 6, 1.1, "4b5b62")


def boards(m):
    for x, y, w, z, top, s in ((1.05, 96, 14.5, 7.2, 14.7, 1), (0, -96.1, 5.8, 4.7, 7.7, -1)):
        for t in (-.34, .34):
            m.box(x+t*w, y, F-3, .7, .7, z+3, STEEL)
        m.box(x, y, F+z, w, 1, top-z, "394248")
        m.box(x, y-s*.52, F+z+.35, w-.7, .12, top-z-.7, display("734633"))


def build(m):
    ground(m)
    west(m)
    deck(m)
    east(m)
    boards(m)
    for x, y, base, top in ((-75.5, -66.5, DECK, 38), (-75.5, -54.5, DECK, 38), (-75.5, 55.2, DECK, 38),
                            (-75.5, 67, DECK, 38), (86, -55, 5, 43.2), (87.2, -48, 5, 43.2),
                            (87.3, 47.4, 5, 43.2), (86.1, 54, 5, 43.2)):
        mast(m, x, y, base, top)
    for x in (-24, 24):
        for y in (-42, 0, 42):
            m.light(x, y, F+12, 40, "ded6b6")
    if m.detail:
        for y in JOINTS:
            m.light(64.3, y+9 if y < 60 else 70, F+8, 11, "fbe0b0", True)
        for y in (-70, -30, 30, 70):
            m.light(-101, y, F+9, 13, "fbe0b0", True)
