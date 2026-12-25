"""Gables Park Tower · Austin, Texas."""
from math import cos, sin
from zlib import crc32

from art import (
    ashlar, curtain, edges, glass, lit_stone, metal, pavers,
    standing_seam, warm, water,
)

PLACE = {'name': 'Gables Park Tower',
 'at': [-97.754154, 30.267465],
 'angle': 0,
 'group': 'building',
 'order': 140,
 'view': [-6, 0, 24, 18.05, 58, -28],
 'detail': 67,
 'replace': [[0.5, 1, 6, 6]],
 'anchor': [-4, 20, 66]}

ROOF = 59.1          # lidar main roof, above the 136.6 m grade
FIRST = 12.45        # lowest residential slab above the podium
RISE = 3.25
FLOORS = 14
SKEW = -.279         # Second Street frontage
SPINE = .537         # long axis of the tower roof

CREAM = ashlar("f0e4ca")
TRIM = "f3ecda"
RAIL = metal("c9ccc8")
PANEL = metal("bcc5c9")
SEAM = standing_seam("8b98a3")
DARK = glass("2f4250")


def curve():
    """Fifteen flat bays on a 116.5 m radius, measured at the roof edge.

    Widths follow the visible order of balcony stacks and single windows.
    """
    order = "BwBwwBwBwBwBBwB"
    size = [5.5 if c == "B" else 3.95 for c in order]
    total = sum(size)
    ax, ay, bx, by = -31, -8.6, 27.2, 34.8
    length = ((bx-ax)**2+(by-ay)**2)**.5
    ux, uy = (bx-ax)/length, (by-ay)/length
    points, run = [], 0
    for step in [0]+size:
        run += step
        t = (run/total-.5)*length
        out = 5.8-(t*t)*5.8/(length/2)**2
        points.append(((ax+bx)/2+t*ux+out*uy, (ay+by)/2+t*uy-out*ux))
    return order, points


def pane(i, j, k):
    """Stable room lights, shared by the near and distant versions."""
    lit = crc32(f"{i}/{j}/{k}".encode()) % 97 < 20
    tint = ("456071", "3a5262", "55707d")[(i*2+j+k) % 3]
    return warm(tint) if lit else glass(tint)


def balcony(m, w, s, z, width, deep=1.45):
    if m.detail:
        w.box(s, z-.12, width, deep, .24, TRIM, deep/2)
        w.panel(s, z+.98, width, .12, RAIL, deep-.04)
        w.panel(s, z+.2, width, .1, RAIL, deep-.04)
        n = 7
        for i in range(n):
            w.panel(s+(width-.1)*(i/(n-1)-.5), z+.3, .08, .68, RAIL, deep-.04)
        for side in (-1, 1):
            a, b = w.xy(s+side*width/2, .02), w.xy(s+side*width/2, deep)
            if side < 0:
                a, b = b, a
            m.wall(a, b).panel(deep/2, z+.72, deep, .38, RAIL, .01)
    else:
        w.panel(s, z-.12, width, .24, TRIM, .5)


def opening(m, w, s, z, width, height, paint, sill=True):
    w.panel(s, z, width, height, paint, .06)
    if m.detail:
        w.panel(s, z, .08, height, "e6e6df", .085)
        if sill:
            w.panel(s, z-.14, width+.3, .14, TRIM, .11)


def deck(m, ring, height, side, top, base=-3):
    """A convex roof whose elevation can fall along the deck."""
    z = [height(x, y) for x, y in ring]
    for i, (a, b) in enumerate(edges(ring)):
        m.quad((*a, base), (*b, base), (*b, z[(i+1) % len(ring)]), (*a, z[i]), side)
    for i in range(1, len(ring)-1):
        m.tri(*[(*ring[j], z[j]) for j in (0, i, i+1)], top)


def tower(m):
    order, south = curve()
    # Glazed nose, limestone crescent, glazed east end and stepped lane front.
    nose = [(-51.7, -4.2), (-47, -6.6), (-42.5, -8.1), (-38, -9), (-34.3, -9.2), (-32.5, -9)]
    lane = [(18.6, 48.9), (-11.3, 31), (-10.8, 30.1), (-26.2, 21), (-26.5, 21.5),
            (-39.4, 13.7), (-39, 12.9), (-45.5, 8.6)]
    ring = nose+south+lane
    walls = m.walls(ring)
    first, last = len(nose), len(nose)+len(order)
    view = curtain("6796a5")
    n = len(ring)
    glazed = set(range(first-1)) | {last, n-1, n-2}
    for i, w in enumerate(walls):
        paint = view if i in glazed else DARK if i == first-1 else CREAM
        w.panel(w.length/2, -3, w.length, ROOF+3, paint, 0)
    m.cap(ring, ROOF, "d5d2c9")

    # Roof edge. A taller metal screen wraps the lake end.
    for i, w in enumerate(walls):
        if i in glazed and i != last:
            w.box(w.length/2, 56.8, w.length+.12, .34, 4.7, PANEL, -.04)
            if m.detail:
                for z in (57.9, 59, 60.1):
                    w.panel(w.length/2, z, w.length, .06, "87949b", .15)
        elif i == first-1:
            w.box(w.length/2, ROOF-.7, w.length, .34, 1.7, PANEL, -.17)
        else:
            w.box(w.length/2, ROOF-.28, w.length, .4, 1.08, TRIM if i != last else PANEL, -.12)

    # Curtain wall floor lines and mullions.
    for i in sorted(glazed):
        w = walls[i]
        top = 56.8 if i != last else ROOF-.3
        base = 4.8 if i != last else 13
        if m.detail:
            for j in range(-2, FLOORS):
                z = FIRST+j*RISE
                if z > base:
                    w.panel(w.length/2, z-.22, w.length, .3, PANEL, .06)
                    w.panel(w.length/2, z+.72, w.length, .07, "a4b4b9", .055)
            count = max(1, round(w.length/1.75))
            for j in range(count+1):
                w.panel(.05+(w.length-.1)*j/count, base, .09, top-base, "a4b4b9", .075)
        else:
            for j in range(0, FLOORS, 3):
                w.panel(w.length/2, FIRST+j*RISE-.22, w.length, .3, PANEL, .06)
    # Pale street portal under the lake end.
    for i in list(range(first-1))+[n-1]:
        w = walls[i]
        w.box(w.length/2, 4.25, w.length+.3, .75, .85, lit_stone("eceae2"), .3)
        w.panel(w.length/2, -.2, w.length, 4.45, DARK, .045)
        if m.detail:
            count = max(1, round(w.length/2.4))
            for j in range(count+1):
                w.panel(.1+(w.length-.2)*j/count, 0, .13, 4.3, PANEL, .09)
    for i in (1, 4):
        x, y = walls[i].xy(.2, .3)
        m.box(x, y, -.6, .75, .75, 5, "eceae2", walls[i].angle)

    # The measured crescent: alternating balcony stacks and square windows.
    for i, kind in enumerate(order):
        w = walls[first+i]
        for j in range(FLOORS):
            z = FIRST+j*RISE
            if kind == "B":
                opening(m, w, w.length/2, z+.13, 3.65, 2.45, pane(i, j, 0), False)
                balcony(m, w, w.length/2, z, 4.35)
            else:
                opening(m, w, w.length/2, z+.83, 1.72, 1.75, pane(i, j, 0))

    # Lane front. Two lower floors sit over shops. Exact openings are estimated.
    for i in range(last+1, n-2):
        w = walls[i]
        if w.length < 3:
            continue
        count = max(2, round(w.length/4.3))
        step = w.length/count
        for k in range(count):
            s = step*(k+.5)
            stack = k % 3 == 1
            for j in range(-2, FLOORS):
                z = FIRST+j*RISE
                paint = pane(k+i*3, j+2, 1)
                if stack and j >= 0:
                    opening(m, w, s, z+.13, 3.05, 2.45, paint, False)
                    balcony(m, w, s, z, 3.6, 1.2)
                else:
                    opening(m, w, s, z+.83, 1.9, 1.7, paint)
            shop = warm("54656a") if (k+i) % 4 == 0 else DARK
            w.panel(s, .25, step*.76, 3.75, shop, .06)
            if m.detail:
                w.panel(s, 2.95, step*.76, .1, PANEL, .1)
                w.panel(s, .25, .09, 3.75, PANEL, .1)
                if k % 2 == 0:
                    w.box(s, 4.12, step*.86, 1.5, .2, PANEL, .75)
        w.panel(w.length/2, 4.85, w.length, .4, TRIM, .09)

    # Penthouse, stair overrun and equipment measured from the point cloud.
    head = [(.1, 34.9), (4.1, 27.1), (16.2, 34.5), (11.2, 42.8)]
    m.prism(head, ROOF, 62.7, "cfc9ba", "dbd8d0")
    m.box(5.3, 33, 62.7, 3.3, 3.2, 2.35, "c6c0b1", SPINE, bottom=False)
    units = [(-39.2, 1.8, 3, 2.1, 1.5), (-31.2, 6, 5.2, 2.7, 1.7), (-25.8, 4.4, 5, 2.4, 2),
             (-26, 10.2, 4.6, 2.3, 1.6), (-18.7, 7.1, 5.2, 2.3, 1.6), (-10.8, 11.4, 6, 2.5, 1.6),
             (-17, 0, 3, 1.9, 1.9), (2, 19.6, 6.2, 2.2, 1.6), (8.2, 25, 4.6, 2.1, 1.6)]
    for x, y, w, d, h in units:
        m.box(x, y, ROOF, w, d, h, "aeb4b4", SPINE, top="c4c9c7", bottom=False)
        if m.detail:
            for q in (-.25, .25):
                m.column(x+q*w*cos(SPINE), y+q*w*sin(SPINE), ROOF+h, d*.33, .16, "65747b", 10)


def terraces(m):
    stone = ashlar("ddcfb4")
    paving = pavers("c9bda8")
    # East garage roof, slowly rising toward Second Street.
    def garage(x, y): return 10.35+(20-y)*.029
    deck(m, [(17.5, 20), (17.8, -28.2), (22.1, -26.9), (37.7, -31.5), (37.9, -16.7),
             (37.1, -3.3), (35.5, 7.5), (32.6, 19.8)], garage, stone, paving)
    deck(m, [(17.5, 20), (32.6, 19.8), (28.5, 32.2), (26.8, 34.8), (17.5, 22)],
         lambda x, y: 12.15, stone, SEAM)
    # Long central roof between the tower and the club room.
    deck(m, [(-.5, -24.5), (17.8, -28.2), (17.8, 24), (-.5, 9)],
         lambda x, y: 11.45+(x+.5)*.036, stone, SEAM)
    club = [(-8.2, -34.1), (17.9, -41.7), (18.4, -40.3), (22.1, -26.9), (17.8, -25),
            (-.5, -21.5), (-5.6, -24.8)]
    m.prism(club, -3, 11, stone, SEAM)
    lawn = [(-28.7, -7.5), (-27.2, -15.7), (-21.3, -20.3), (-15, -23), (-5.6, -24.8),
            (-.5, -21.5), (-.5, 8), (-14, 2)]
    m.prism(lawn, -3, 9.5, stone, paving)
    pool = [(-40.3, -23.7), (-32.1, -26.9), (-32.2, -28.8), (-29.8, -30.1), (-25.4, -31),
            (-23.6, -31.3), (-20.9, -32.8), (-17.1, -33.2), (-14.8, -32), (-8.2, -34.1),
            (-5.6, -24.8), (-15, -23), (-21.3, -20.3), (-27.2, -15.7), (-28, -13.8),
            (-36.7, -11.3)]
    m.prism(pool, -3, 6.4, stone, paving)

    # Club frontage: glazed bays between four projecting limestone pylons.
    face = m.wall(club[0], club[1])
    count = 3
    step = face.length/count
    face.box(face.length/2, 10.55, face.length+1.3, 2.7, .55, PANEL, .85, top=SEAM)
    for k in range(count+1):
        s = min(max(step*k, 1), face.length-1)
        face.box(s, -3, 2.05, 2, 14.6, CREAM, .75)
    for k in range(count):
        s = step*(k+.5)
        width = step-2.5
        for z, h, seed in ((.3, 4.2, 0), (5.5, 4.6, 1)):
            for q in (-1, 0, 1):
                paint = warm("66777a") if (k*2+seed+q) % 5 == 0 else DARK
                face.panel(s+q*width/3, z, width/3-.09, h, paint, .06)
            if m.detail:
                face.panel(s, z+h*.72, width, .1, PANEL, .1)
        face.panel(s, 4.75, width+.3, .5, TRIM, .09)
    side = m.wall(club[2], club[3])
    for z in (1, 5.7):
        side.panel(side.length/2, z, side.length*.72, 3.1, DARK, .06)

    # Pool terrace frontage above restaurants, with a glazed guard rail.
    outer = list(edges(pool))
    for i, (a, b) in enumerate(outer[:9]+outer[-1:]):
        w = m.wall(a, b)
        if w.length > 3.5:
            bays = max(1, round(w.length/4.2))
            for k in range(bays):
                s = w.length*(k+.5)/bays
                w.panel(s, .3, w.length/bays*.74, 3.7,
                        warm("68787a") if (i+k) % 3 == 0 else DARK, .06)
                if m.detail:
                    w.panel(s, .3, .1, 3.7, PANEL, .09)
        w.panel(w.length/2, 4.7, w.length, .35, TRIM, .08)
        w.box(w.length/2, 6.4, w.length, .22, .42, TRIM, -.12)
        if m.detail:
            w.box(w.length/2, 6.82, w.length, .07, .72, glass("9db8bd"), -.12)
    m.box(-17, -26.7, 6.4, 13.8, 5.1, .2, "eee8d9", SKEW, bottom=False)
    m.box(-17, -26.7, 6.6, 12.9, 4.3, .03, water("55b7c5"), SKEW, bottom=False)
    m.light(-17, -26.7, 7.6, 7, "6cdce8")

    # Garage: long dark openings facing the service lane and railway.
    east = [(37.7, -31.5), (37.9, -16.7), (37.1, -3.3), (35.5, 7.5), (32.6, 19.8), (28.5, 32.2)]
    for i, (a, b) in enumerate(zip(east, east[1:])):
        w = m.wall(a, b)
        for z in (1, 4.2, 7.4):
            w.panel(w.length/2, z, w.length-1.1, 1.55, "4c5152", .05)
            if m.detail:
                for k in range(1, 4):
                    w.panel(w.length*k/4, z, .3, 1.55, stone, .08)
        w.box(w.length/2, 10.2, w.length, .35, 2.3, TRIM, -.18)
    ramp = m.wall((22.1, -26.9), (37.7, -31.5))
    ramp.panel(5, -.2, 6.4, 4.2, "3d4448", .06)
    ramp.panel(12, .5, 4.2, 3.1, DARK, .06)
    ramp.panel(ramp.length/2, 6.4, ramp.length-1.5, 2.1, "4c5152", .06)

    # Two lawns, planters and lounge furniture are simplified.
    def patch(ring, height, paint):
        for i in range(1, len(ring)-1):
            m.tri(*[(*ring[j], height(*ring[j])+.13) for j in (0, i, i+1)], paint)
    patch([(20.7, -14), (33.6, -14), (33, -3), (30, 9), (20.7, 9)], garage, "6d934f")
    patch([(-13.5, -17.5), (-5, -19), (-4, -8.5), (-10.5, -6.7)], lambda x, y: 9.5, "78995a")
    for x, y, z, h in ((-37, -20, 6.4, 3.8), (-34, -15, 6.4, 4.2), (-30, -18.5, 6.4, 3.5),
                       (-21, -13, 9.5, 3.5), (-17.5, -18, 9.5, 3.2)):
        m.box(x, y, z, 1.7, 1.7, .55, "b9ad98", SKEW, top="718b50", bottom=False)
        m.tree(x, y, z+.5, h, "oak")
    if m.detail:
        for k in range(6):
            s = k*1.9-4.8
            x, y = -18.2+s*cos(SKEW)-3.6*sin(SKEW)*-1, -26.7+s*sin(SKEW)+3.7
            m.box(x-1.7, y, 6.4, .7, 1.7, .36, "f2eee2", SKEW, bottom=False)
        for k in range(5):
            m.box(23+k*2.5, -20+k*-.55, garage(23, -20), 1.7, 1.7, 1.1, "b1b6b4", SKEW, bottom=False)


def build(m):
    tower(m)
    terraces(m)
