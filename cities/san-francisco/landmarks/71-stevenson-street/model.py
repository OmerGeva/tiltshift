"""71 Stevenson Street. Local metres on the tower's own axes. See source.json.

+X runs along Stevenson Street toward First Street, -Y faces the Jessie Street
plaza. Z = 0 is a 6.9 m survey elevation.
"""
from zlib import crc32
from art import glass, metal, warm, window

BASE = [(-22, -12.95), (-15.95, -12.95), (-15.95, -21.25), (31.5, -21.25), (31.5, -3.5),
        (16.15, -3.5), (16.15, 21.55), (-15.95, 21.55), (-15.95, 13.05), (-22, 13.05)]
PLACE = dict(name="71 Stevenson Street", at=[-122.3996803, 37.7893681], angle=44.618,
             group="building", view=[0, 0, 56, 17.95, 46, -74], detail=54,
             replace=[BASE])

CREAM = "e4d6be"
JOINT = "c9baa1"
TRIM = "ebdfcb"
GRANITE = "a5837c"
BROWN = "8a6a63"
BAND = "dccfbb"
DARK = glass("32454d")
CORNER = glass("3c4c52")
FRAME = metal("4a5050")
DECK = "b4afa5"
SLOPE = metal("99928a")
# Day tints. Both materials turn warm at night, at two strengths.
ROOMS = window("4b5c60"), warm("55656a"), window("445459")

FLOOR = 3.965
SILLS = [26.3] + [29.3 + FLOOR * k for k in range(15)]
BOTTOM, LEDGE, NOTCH, SHOULDER, CROWN = 25.35, 77.5, 93.35, 97.5, 102.7
FRONT = (-5.87, .17, 6.2)
SIDE = (-9.05, -2.95, 3.15, 9.25)
BAY = 4.4
DEEP = -.36


def mirror(points):
    """Finish a ring that is symmetric about the short axis."""
    return points + [(x, .15 * 2 - y) for x, y in points[::-1]]


SHAFT = mirror([(-19, -12.85), (-15.95, -12.85), (-15.95, -17.1), (-12.95, -17.1), (-12.95, -21.25),
                (13.1, -21.25), (13.1, -17.1), (16.15, -17.1)])
UPPER = mirror([(-15.95, -12.85), (-12.95, -12.85), (-12.95, -17.1), (-10, -17.1), (-10, -21.25),
                (10.1, -21.25), (10.1, -17.1), (13.1, -17.1), (13.1, -12.85), (16.15, -12.85)])
CROSS = mirror([(-15.95, -12.85), (-10, -12.85), (-10, -17.1), (-7, -17.1), (-7, -21.25),
                (7.1, -21.25), (7.1, -17.1), (10.1, -17.1), (10.1, -12.85), (16.15, -12.85)])
TOP = mirror([(-12.95, -12.85), (-10, -12.85), (-10, -17.1), (10.1, -17.1), (10.1, -12.85), (13.1, -12.85)])


def occupied(*key):
    n = crc32(repr(key).encode())
    return ROOMS[n // 100 % 3] if n % 100 < 17 else None


def build(m):
    def rect(w, s0, s1, z0, z1, paint, out=0.):
        m.quad(w.pt(s0, z0, out), w.pt(s1, z0, out), w.pt(s1, z1, out), w.pt(s0, z1, out), paint)

    def at(w, p):
        """Distance along a wall of a coordinate on the wall's running axis."""
        return (p - w.a[0]) * w.cs if abs(w.cs) > .5 else (p - w.a[1]) * w.sn

    def side(w, s, z0, z1, o0, o1, paint, right):
        a, b = (o0, o1) if right else (o1, o0)
        m.quad(w.pt(s, z0, a), w.pt(s, z0, b), w.pt(s, z1, b), w.pt(s, z1, a), paint)

    def bay(w, s, z0, z1, back):
        """A recessed strip between two piers."""
        l, r = s - BAY / 2, s + BAY / 2
        rect(w, l, r, z0, z1, back, DEEP)
        side(w, l, z0, z1, DEEP, 0, CREAM, True)
        side(w, r, z0, z1, DEEP, 0, CREAM, False)

    def wall(w, z0, z1, bays=(), top=None):
        """Piers in the wall plane, with full-height recesses and a lintel."""
        edge = 0
        top = z1 if top is None else top
        for s in sorted(bays):
            rect(w, edge, s - BAY / 2, z0, z1, CREAM)
            bay(w, s, z0, top, GRANITE)
            if top < z1:
                rect(w, s - BAY / 2, s + BAY / 2, top, z1, CREAM)
                m.quad(w.pt(s - BAY / 2, top, DEEP), w.pt(s + BAY / 2, top, DEEP),
                       w.pt(s + BAY / 2, top), w.pt(s - BAY / 2, top), CREAM)
            edge = s + BAY / 2
        rect(w, edge, w.length, z0, z1, CREAM)
        joints(w, z0, z1, bays)

    def joints(w, z0, z1, bays=()):
        """One panel joint per floor, across the piers only."""
        if not m.detail:
            return
        cuts = [0] + [s + d for s in sorted(bays) for d in (-BAY / 2, BAY / 2)] + [w.length]
        for z in SILLS + [SILLS[-1] + FLOOR]:
            if z0 + .3 < z - .6 < z1 - .3:
                for s0, s1 in zip(cuts[::2], cuts[1::2]):
                    rect(w, s0, s1, z - .66, z - .52, JOINT, .02)

    def pair(w, s, z, h, key, out):
        """Two rooms share a bay. The dark panes merge at a distance."""
        rooms = [occupied(key, i, round(z)) for i in (0, 1)]
        if not m.detail:
            rect(w, s - 2.1, s + 2.1, z, z + h, DARK, out)
        for i, room in enumerate(rooms):
            c = s + (i * 2 - 1) * 1.31
            if m.detail or room:
                rect(w, c - .84, c + .84, z, z + h, room or DARK, out + (0 if m.detail else .05))

    def single(w, s, z, h, key, width=1.45):
        rect(w, s - width / 2, s + width / 2, z, z + h, occupied(key, round(z)) or DARK, .05)

    def mullion(w, s, z0, z1):
        rect(w, s - .43, s + .43, z0, z1, CREAM, -.1)
        if m.detail:
            side(w, s - .43, z0, z1, DEEP, -.1, CREAM, False)
            side(w, s + .43, z0, z1, DEEP, -.1, CREAM, True)

    def parapet(ring, z, roof, t=.35):
        """A coping around a sunken roof deck."""
        n = len(ring)
        inner = []
        for i, (x, y) in enumerate(ring):
            (a, b), (c, d) = ring[i - 1], ring[(i + 1) % n]
            along_x = abs(y - b) < .01
            ex, ey = (x - a, d - y) if along_x else (c - x, y - b)
            # Interior lies left of each edge of a counterclockwise ring.
            inner.append((x + (-t if ey > 0 else t), y + (t if ex > 0 else -t)))
        m.cap(ring, z, TRIM, [inner[::-1]])
        m.sides(inner[::-1], roof, inner[::-1], z, TRIM)
        m.cap(inner, roof, DECK)

    # The banded granite base, with a two-storey arcade at the street.
    openings = {0: (), 1: (-14.2,), 2: (-14, -10.5, 'a', 'b', 'c', 10.6, 13.8, 20, 23, 26, 28.8),
                4: (20, 23.5, 27), 5: (0, 3.15, 9.25, 15.3, 18.6), 6: (14, 10.6, 'c', 'b', 'a', -10.5, -14),
                7: (19, 15.6), 8: (-19,), 9: tuple('defg')}
    names = dict(zip('abcdefg', FRONT + SIDE))
    for n, w in enumerate(m.walls(BASE)):
        rect(w, 0, w.length, -2.5, 26, BROWN)
        if n == 3:
            continue
        for row, z in enumerate((9.6, 14.1, 18.05, 22)):
            if m.detail:
                for lift in (-.03, 1.83):
                    rect(w, 0, w.length, z + lift, z + lift + .4, BAND, .025)
            for place in openings[n]:
                if place in names:
                    pair(w, at(w, names[place]), z, 2.2, ('base', n, place), .05)
                else:
                    single(w, at(w, place), z, 2.2, ('base', n, place), 1.75)
        rect(w, 0, w.length, 25.45, 26, BAND, .03)
        if n in (1, 5, 7, 8, 4):
            continue
        for z in (2.2, 4.1, 6.0, 7.9) if m.detail else ():
            rect(w, 0, w.length, z, z + .42, BAND, .025)
        doors = [names[p] for p in openings[n] if p in names]
        if n == 2:
            doors += [21.5, 27.4]
        for p in doors:
            s = at(w, p)
            rect(w, s - 2.2, s + 2.2, -2.5, 8.1, DARK, .05)
            if m.detail:
                rect(w, s - 2.2, s + 2.2, 4.0, 4.35, FRAME, .09)
                for d in (-2.2, 0, 2.2):
                    rect(w, s + d - .09, s + d + .09, -2.5, 8.1, FRAME, .1)
        # Warm lobby panes beside the arcade doors.
        for p in ((FRONT[1],) if n in (2, 6) else ()):
            for d in (-1.1, 1.1):
                s = at(w, p) + d
                rect(w, s - .9, s + .9, .4, 3.4, window("6d675a"), .13)
    parapet(BASE, 26, BOTTOM)

    # Low plant room on the First Street wing.
    m.box(28.2, -12.5, BOTTOM, 6.4, 15.8, 4.5, "bdb6aa", bottom=False)
    if m.detail:
        m.box(28.2, -12.5, BOTTOM + 4.5, 5.2, 14.4, .35, DECK, bottom=False)

    # Shaft up to the first setback.
    for n, w in enumerate(m.walls(SHAFT)):
        axis = 'x' if abs(w.cs) > .5 else 'y'
        wide = w.length > 20
        centers = (FRONT if axis == 'x' else SIDE) if wide else ()
        west = wide and w.a[0] < -18 and axis == 'y'
        bays = [at(w, c) for c in centers]
        wall(w, BOTTOM, LEDGE, bays, 75.6 if west else None)
        for b, s in enumerate(bays):
            for z in SILLS[:13 if west else 14]:
                if z < 75 or not west:
                    pair(w, s, z, 2.1, (n, b), DEEP + .05)
            mullion(w, s, BOTTOM, 75.6 if west else LEDGE)
        flanks = [] if west else ([1.95, w.length - 1.95] if wide else [w.length / 2])
        for f, s in enumerate(flanks):
            for z in SILLS[:13]:
                single(w, s, z, 2.1, (n, 'flank', f))
    # Only the exposed ledges. A full deck would cut through the recessed bays.
    ledges = [(-19, -15.95, -12.85, 13.15)]
    for x0, x1, y0, y1 in ((-12.95, -10, -21.25, -17.1), (10.1, 13.1, -21.25, -17.1),
                           (-15.95, -12.95, -17.1, -12.85), (13.1, 16.15, -17.1, -12.85)):
        ledges += [(x0, x1, y0, y1), (x0, x1, .3 - y1, .3 - y0)]
    for x0, x1, y0, y1 in ledges:
        m.cap([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], LEDGE, DECK)

    # Upper shaft, then the cross-shaped shoulders.
    for ring, z0, z1 in ((UPPER, LEDGE, NOTCH), (CROSS, NOTCH, SHOULDER)):
        for n, w in enumerate(m.walls(ring)):
            end = abs(w.cs) > .5
            outer = abs(w.a[0]) > 15 and not end or abs(w.a[1]) > 21 and end
            if not outer:
                rect(w, 0, w.length, z0, z1, CREAM)
                continue
            bays = [at(w, c) for c in (FRONT if end else SIDE)]
            if z0 == LEDGE:
                wall(w, z0, z1, bays, 87)
                for b, s in enumerate(bays):
                    # Bays carry on from the shaft with the same room pattern.
                    for z in SILLS[14:]:
                        pair(w, s, z, 2.1, ('upper', n, b), DEEP + .05)
                    mullion(w, s, z0, 87)
            else:
                rect(w, 0, w.length, z0, z1, CREAM)
                # Double-height windows cross the joint between the two rings.
                for b, s in enumerate(bays):
                    if end and b != 1:
                        d = 1 if b == 2 else -1
                        turn = d * (1 if w.cs > 0 else -1)
                        single(w, s - turn * 1.3, 88.7, 2.1, ('small', n, b), 1.7)
                        single(w, s + turn * 1.3, 88.7, 2.1, ('small', n, b, 1), 1.7)
                        single(w, s - turn * 1.1, 92.7, 1.9, ('small', n, b, 2), 1.7)
                        continue
                    rect(w, s - 2.2, s + 2.2, 88.7, 95.5, DARK, .05)
                    room = occupied('tall', n, b)
                    if room:
                        rect(w, s - 2.05, s - .1, 88.9, 91.8, room, .1)
                    if m.detail:
                        for d in (-1.1, 0, 1.1):
                            rect(w, s + d - .06, s + d + .06, 88.7, 95.5, FRAME, .13)
                        for z in (90.9, 93.2):
                            rect(w, s - 2.2, s + 2.2, z, z + .13, FRAME, .12)
        m.cap(ring, z1, DECK)

    # Dark glazed rooms stand on the stepped corners.
    for z, cells in ((LEDGE, ((-12.95, -21.25), (10.1, -21.25), (-15.95, -17.1), (13.1, -17.1))),
                     (NOTCH, ((-10, -21.25), (7.1, -21.25), (-12.95, -17.1), (10.1, -17.1)))):
        for x, y in cells:
            for end in (-1, 1):
                cx = x + 1.5 + (.14 if x < 0 else -.14)
                cy = .15 + end * (.15 - (y + 2.12 + .14))
                m.box(cx, cy, z, 2.75, 3.95, 2.45, CORNER, top=False, bottom=False)
                m.box(cx, cy, z + 2.45, 2.95, 4.15, .4, FRAME, bottom=False)
                if m.detail:
                    out = cx + (-1 if x < 0 else 1) * 1.4
                    for dy in (-1.95, 0, 1.95):
                        m.box(out, cy + dy, z, .1, .12, 2.45, FRAME, top=False, bottom=False)

    # Crown and gabled plant enclosure.
    m.sides(TOP, SHOULDER, TOP, CROWN, CREAM)
    parapet(TOP, CROWN, 101.6)
    l, r, mid = -7, 7.15, .07
    f, b, eave, ridge = -17.13, 17.43, 107.1, 113.85
    m.quad((l, b, 101.6), (l, f, 101.6), (l, f, eave), (l, b, eave), CREAM)
    m.quad((r, f, 101.6), (r, b, 101.6), (r, b, eave), (r, f, eave), CREAM)
    m.quad((l, b, eave), (l, f, eave), (mid, f, ridge), (mid, b, ridge), SLOPE)
    m.quad((r, f, eave), (r, b, eave), (mid, b, ridge), (mid, f, ridge), SLOPE)
    for w in (m.wall((l, f), (r, f)), m.wall((r, b), (l, b))):
        rect(w, 0, w.length, 101.6, eave, CREAM)
        m.tri(w.pt(0, eave), w.pt(w.length, eave), w.pt(w.length / 2, ridge), CREAM)
        s = w.length / 2
        rect(w, s - 2.2, s + 2.2, 98.1, 103.4, "39403f", .06)
        rect(w, s - .45, s + .45, 103.4, 112.9, "bfae92", .06)
        if m.detail:
            for i in range(9):
                x = s - 2 + i * .5
                rect(w, x - .07, x + .07, 98.1, 103.4, "6d716c", .11)
            for d in (-5.2, 5.2):
                rect(w, s + d - .3, s + d + .3, 101.3, 101.9, "39403f", .06)

    # Air handlers on either side, and vents along the ridge.
    m.box(9.7, -3, 101.6, 3.6, 5.3, 1.3, "a7a69f", bottom=False)
    m.box(-9.4, 9.4, 101.6, 3.6, 5.4, 1.3, "a7a69f", bottom=False)
    if m.detail:
        slope = (ridge - eave) / (mid - l)
        for i in range(8):
            y = -10.8 + i * 2.7
            for d in (-1, 1):
                x0, x1 = mid + d * .5, mid + d * 1.35
                z0, z1 = (ridge - slope * abs(x - mid) + .06 for x in (x0, x1))
                q = [(x1, y - .8, z1), (x1, y + .8, z1), (x0, y + .8, z0), (x0, y - .8, z0)]
                m.quad(*(q if d > 0 else q[::-1]), "4d4f4c")
