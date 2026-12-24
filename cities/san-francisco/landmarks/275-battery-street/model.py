"""275 Battery Street. Local measurements in metres. See source.json.

The tower is a gabled block. One stepped profile runs across the width (X) and
repeats on five strips from north to south, each step 7.05 m (two floors) high.
"""
from zlib import crc32
from art import glass, metal, washed, window

PLACE = {'name': '275 Battery Street',
 'at': [-122.40045557, 37.7938713],
 'angle': 9.194,
 'group': 'building',
 'order': 89,
 'view': [0, 0, 74, 17.6, 50, 155],
 'detail': 54,
 'replace': [[[20.65, 18.79], [-20.73, 18.72], [-20.69, -18.48], [20.76, -18.79]]]}

FLOOR = 3.525
STEP = 2 * FLOOR
LOBBY = 7.42                      # top of the street storey; floors count up from here
X, Y = 20.35, 18.25               # glass planes; stone projects from them
PROFILE = [(0, 113.2), (2.25, 113.2), (5.65, 109.7), (8.9, 109.7), (12.3, 106.15),
           (16.7, 106.15), (X, 102.6)]
TIERS = [(0, 6.1, 2 * STEP), (6.1, 12.4, STEP), (12.4, Y, 0)]
GABLE = [0, 7.25, 14.3, X]        # pier lines, mirrored
SIDE = [0, 6.1, 12.4, Y]

STONE = metal('cfc8ba')
RIB = metal('c0b8a9')
SPANDREL = metal('a59388')
COPING = metal('d6d0c4')
DECK = metal('c3c1bb')
GLASS = glass('48545e')
SLOT = glass('4c555c')
SILL = metal('5b524c')
BASE = metal('9c8b81')
RAIL = metal('d5d5d0')
ROOM = window('536772')


def top(x):
    x = abs(x)
    for (a, h), (b, k) in zip(PROFILE, PROFILE[1:]):
        if x <= b:
            return h + (k - h) * (x - a) / (b - a)
    return PROFILE[-1][1]


def reach(z):
    """Half width of the gable at height z."""
    if z <= PROFILE[-1][1]:
        return X
    best = 0
    for (a, h), (b, k) in zip(PROFILE, PROFILE[1:]):
        if h >= z >= k and h > k:
            best = max(best, a + (b - a) * (h - z) / (h - k))
        elif h == k and h >= z:
            best = max(best, b)
    return best


def build(m):
    # Matte panes in the overview keep the thin ribs from sparkling when small.
    pane = GLASS if m.detail else metal('66707a')
    slot = SLOT if m.detail else metal('737a80')
    outline = sorted({s * x for x, _ in PROFILE for s in (-1, 1)})

    # Each face maps (distance along, height, projection) to a point.
    def gable(sign, y):
        return lambda s, z, out: (-sign * s, sign * (y + out), z)

    def side(sign):
        return lambda s, z, out: (sign * (X + out), sign * s, z)

    def quad(at, a, b, lo, hi, out, paint, hi2=None):
        m.quad(at(a, lo, out), at(b, lo, out), at(b, hi if hi2 is None else hi2, out),
               at(a, hi, out), paint)

    def fin(at, s, w, lo, hi, out, paint, back=0):
        quad(at, s - w / 2, s + w / 2, lo, hi, out, paint)
        if m.detail:
            for e, d in ((s - w / 2, 1), (s + w / 2, -1)):
                p = [at(e, lo, back), at(e, lo, out), at(e, hi, out), at(e, hi, back)]
                m.quad(*(p if d > 0 else p[::-1]), paint)

    def bays(at, lines, face, dz, low, ceiling, clip):
        """Stone grid over dark glass. ceiling(s) is the height under the coping."""
        for i, (a, b) in enumerate(zip(lines, lines[1:])):
            mid = (a + b) / 2
            strip = 0 < i < len(lines) - 2 and not low
            l, r = a + (.4 if i == 0 else .72), b - (.4 if i == len(lines) - 2 else .72)
            w = r - l
            eave = min(ceiling(l), ceiling(r))
            # A tall glass strip rises from the ninth floor to three floors below the roof.
            first = LOBBY + 8 * FLOOR
            last = LOBBY + FLOOR * (int((eave - LOBBY) / FLOOR) - 2)
            for k in (-1, 1):
                s = mid + k * w * .25
                fin(at, s, .44, low(s) if low else LOBBY, ceiling(s), .3, RIB)
            for lo, hi in ([(LOBBY, LOBBY + 3 * FLOOR), (last, ceiling(mid))] if strip
                           else [(low(mid) if low else LOBBY, ceiling(mid))]):
                fin(at, mid, .44, lo, hi, .3, RIB)
            # Small stone blocks clasp the ribs beside each glass strip.
            if m.detail and strip:
                for f in range(8, int((last - LOBBY) / FLOOR), 4):
                    for k in (-1, 1):
                        fin(at, mid + k * w * .25, .8, LOBBY + f * FLOOR, LOBBY + f * FLOOR + 1.0, .5, SPANDREL, .1)
            for f in range(33):
                z = LOBBY + f * FLOOR
                if low and z < min(low(l), low(r)) - .1:
                    continue
                u, v = l, r
                if clip:
                    q = reach(z + 1.05 - dz + .5)
                    u, v = max(l, -q), min(r, q)
                if v - u < .5 or z + 1.0 > max(ceiling(u), ceiling(v), ceiling(mid)):
                    continue
                if strip and first <= z < last:
                    quad(at, u, mid - w * .25, z, z + 1.0, .14, SPANDREL)
                    quad(at, mid + w * .25, v, z, z + 1.0, .14, SPANDREL)
                    if m.detail:
                        quad(at, mid - w * .25, mid + w * .25, z + .2, z + .5, .1, SILL)
                else:
                    quad(at, u, v, z, z + 1.0, .14, SPANDREL)
                # Occupied rooms. The same rooms stay lit at both detail levels.
                key = crc32(f'{face}/{i}/{f}/{dz:.0f}'.encode())
                if key % 100 < 23 and z + FLOOR < min(ceiling(u), ceiling(v)):
                    n = 1 + key // 100 % 3
                    j = key // 1000 % (5 - n)
                    quad(at, l + w * j / 4 + .12, l + w * (j + n) / 4 - .12, z + 1.0,
                         z + FLOOR, .07, ROOM)

    def mirrored(half):
        return [-v for v in half[:0:-1]] + half

    # Gable walls. The set-back pairs start on the roof of the strip below.
    for sign in (1, -1):
        for y0, y, dz in TIERS:
            at = gable(sign, y)
            low = None if dz == 0 else (lambda s, d=dz: top(s) + d - STEP)
            ceiling = lambda s, d=dz: top(s) + d - .55
            if dz == 0:
                m.quad(at(-X, -3, 0), at(X, -3, 0), at(X, 102.6, 0), at(-X, 102.6, 0), pane)
            for a, b in zip(outline, outline[1:]):
                lo = 102.6 if dz == 0 else None
                za, zb = (lo, lo) if lo else (low(a), low(b))
                m.quad(at(a, za, 0), at(b, zb, 0), at(b, top(b) + dz, 0), at(a, top(a) + dz, 0), pane)
            lines = mirrored(GABLE)
            bays(at, lines, 1 + sign, dz, low, ceiling, True)
            for s in lines[1:-1]:
                fin(at, s, 1.3, low(s) if low else -3, ceiling(s), .4, STONE)
                if m.detail:
                    fin(at, s, .5, low(s) if low else 0, ceiling(s), .58, STONE, .4)
            if low:
                for s in (-X + .35, X - .35):
                    fin(at, s, .7, low(s), ceiling(s), .4, STONE)
            # Raised stone coping follows every slope and turns the corners.
            rim = [-X - .4] + outline + [X + .4]
            for a, b in zip(rim, rim[1:]):
                ha, hb = top(a) + dz, top(b) + dz
                m.quad(at(a, ha - 1.05, .46), at(b, hb - 1.05, .46), at(b, hb, .46), at(a, ha, .46), COPING)
                m.quad(at(a, ha, .46), at(b, hb, .46), at(b, hb, -.55), at(a, ha, -.55), COPING)
                if m.detail:
                    m.quad(at(b, hb - .5, -.55), at(a, ha - .5, -.55), at(a, ha, -.55), at(b, hb, -.55), COPING)

    # Straight walls to Battery Street and the west, stepping up with the strips.
    for sign in (1, -1):
        at = side(sign)
        eaves = [(s * a, s * b, 102.6 + dz) for a, b, dz in TIERS for s in (-1, 1)]

        def eave(s):
            return next(102.6 + dz for a, b, dz in TIERS if abs(s) <= b + .01) - .45
        for a, b, h in eaves:
            a, b = sorted((a, b))
            m.quad(at(a, -3, 0), at(b, -3, 0), at(b, h, 0), at(a, h, 0), pane)
            quad(at, a, b, h - .75, h, .4, COPING)
            m.quad(at(a, h, .4), at(b, h, .4), at(b, h, 0), at(a, h, 0), COPING)
        lines = mirrored(SIDE)
        bays(at, lines, 5 + sign, 0, None, eave, False)
        for s in lines[1:-1]:
            fin(at, s, 1.3, -3, eave(s), .4, STONE)
            if m.detail:
                fin(at, s, .5, 0, eave(s), .58, STONE, .4)

    # Solid corner piers join the faces.
    for sx in (-1, 1):
        for sy in (-1, 1):
            m.box(sx * (X - .05), sy * (Y - .05), -3, .9, .9, 105.4, STONE, bottom=False)

    # Roofs: pale terraces, with dark glazed slopes between stone fins.
    for sign in (1, -1):
        for y0, y, dz in TIERS:
            for a, b in zip(outline, outline[1:]):
                za, zb = top(a) + dz - .3, top(b) + dz - .3
                slope = za != zb

                def on(s, t, up=0):
                    return (s, sign * t, top(s) + dz - .3 + up)

                def sheet(t0, t1, up, paint):
                    p = [on(a, t0, up), on(b, t0, up), on(b, t1, up), on(a, t1, up)]
                    m.quad(*(p if sign > 0 else p[::-1]), paint)
                sheet(y0, y, 0, slot if slope else DECK)
                if slope:
                    n = 5 if m.detail else 3
                    for i in range(n):
                        t = y0 + (y - .5 - y0) * i / n
                        sheet(t, t + (.42 if m.detail else .6), .26, COPING)

    # Two louvred wells in the top terrace.
    peak = PROFILE[0][1] + 2 * STEP
    for y in (-2.3, 2.3):
        m.box(0, y, peak - .3, 2.6, 2.9, .12, metal('565b5e'), bottom=False)
        if m.detail:
            for i in range(4):
                m.box(0, y - 1.05 + i * .7, peak - .18, 2.6, .16, .12, DECK, bottom=False)

    # Maintenance rails on the terrace edges.
    for sign in (1, -1):
        for y0, y, dz in TIERS:
            if not m.detail and dz < 2 * STEP:
                continue
            for a, b in zip(outline, outline[1:]):
                if top(a) != top(b) or a * b > 0 and min(abs(a), abs(b)) > 13:
                    continue
                z, t = top(a) + dz, sign * (y - .3)
                m.wire((a, t, z + 1), (b, t, z + 1), .04, RAIL)
                for i in (range(4) if m.detail else (0, 3)):
                    s = a + (b - a) * i / 3
                    m.wire((s, t, z), (s, t, z + 1), .04, RAIL)

    # Street storey: granite kerb and sign band, with solid bays on Battery Street.
    for at, lines in ((gable(1, Y), GABLE), (gable(-1, Y), GABLE), (side(1), SIDE), (side(-1), SIDE)):
        half = lines[-1]
        quad(at, -half, half, -3, .8, .2, BASE)
        quad(at, -half, half, LOBBY - 1.1, LOBBY, .2, BASE)
        if m.detail:
            for a, b in zip(mirrored(lines), mirrored(lines)[1:]):
                for i in (1, 2, 3):
                    fin(at, a + (b - a) * i / 4, .3, .8, LOBBY - 1.1, .26, RIB)
    at = side(1)
    for a, b in ((-12.4, -6.1), (6.1, 12.4)):
        quad(at, a + .65, b - .65, .8, LOBBY - 1.1, .3, BASE)
        if m.detail:
            m.beam(at(a + .65, LOBBY - 1.5, .42), at(b - .65, LOBBY - 1.5, .42), .38, SPANDREL, 8)
    # Entrance on the address side.
    for a, b in ((-5.3, -.8), (.8, 5.3)):
        quad(at, a, b, .15, 4.3, .24, slot)
        quad(at, a + .5, b - .5, 3.3, 4.1, .3, washed('d9c39c'))
        m.box(X + .55, (a + b) / 2, 4.35, 1.1, b - a, .3, STONE)
