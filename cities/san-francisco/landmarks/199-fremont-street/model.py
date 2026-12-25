"""199 Fremont Street. Local measurements in metres. See source.json.

+X runs along Howard Street toward Beale, +Y runs away from Howard. The tower
is a cruciform of two stone-gridded slabs with recessed glass corners, a
67 m shoulder behind it and a 32 m block wrapping the shoulder.
"""
from art import glass, metal, window

PLACE = {'name': '199 Fremont Street',
 'at': [-122.3948457, 37.7899969],
 'angle': 45.05,
 'group': 'building',
 'view': [0, -3, 53, 17.45, 58, -167],
 'detail': 54,
 'replace': [[[-17, -26], [17, -26], [17, 25], [-21, 25], [-21, 5], [-17, 5]]]}

STONE = 'ddd8cc'
SMOOTH = 'd9d4c8'
ROOF = 'c6c4bc'
PANE = glass('41596a')
CORNER = glass('47677a')
FRAME = metal('8f9ca2')
SPANDREL = metal('6c7d86')
LOUVRE = metal('9fb9b3')
ROOM = window('6f7f86')
PLANT = metal('868d8e')

FLOOR = 3.9
BASE = 10.2        # top of the three-storey base
GRID = 14.1        # one single floor, then pairs of floors
CY = -11.45        # tower centre, front to back
FINS = (-12.4, -6.2, 0, 6.2, 12.4)


def levels(top):
    """Stone course heights. A single storey, then two-storey groups."""
    z, out = GRID, [BASE]
    while z < top - 2.5:
        out.append(z)
        z += 2*FLOOR
    return out


def facade(m, a, b, piers, top, start=BASE, seed=0, wide=(), parapet=1.6):
    """Stone piers and courses standing in front of a dark glazed wall.

    piers holds (position along the wall, width, bottom).
    """
    w = m.wall(a, b)
    for s, width, foot in piers:
        x, y = w.xy(s, .1)
        m.box(x, y, foot, width, .62, top-foot, STONE, w.angle, bottom=foot > 0)
    for z in levels(top-parapet)+[top-parapet]:
        if z < start-.1:
            continue
        lo, hi = (z, top-.12) if z == top-parapet else (z-.5, z+.5)
        if m.detail:
            x, y = w.xy(w.length/2, .06)
            m.box(x, y, lo, w.length-.1, .4, hi-lo, STONE, w.angle)
        else:
            w.panel(w.length/2, lo, w.length, hi-lo, STONE, .26)

    gaps = []
    for (s, p, _), (t, q, _) in zip(piers, piers[1:]):
        gaps.append((s+p/2, t-q/2))
    floors = []
    z = BASE
    while z+FLOOR < top-parapet+.8:
        if z >= start-.1:
            floors.append(z)
        z += FLOOR
    for i, (lo, hi) in enumerate(gaps):
        parts = 4 if hi-lo > 4 else 2
        step = (hi-lo)/parts
        for f, z in enumerate(floors):
            # The same sparse rooms are occupied at either scale.
            code = (i*37+f*61+seed*101+i*f*13) % 97
            if code < 18:
                w.panel(lo+step*(code % parts+.5), z+.72, step-.14, 2.2, ROOM, .035)
        if m.detail:
            for j in range(1, parts):
                w.panel(lo+j*step, start, .11, top-parapet-start, FRAME, .09)
    if m.detail:
        for f, z in enumerate(floors):
            if f % 2 == 0 and f:
                w.panel(w.length/2, z-.27, w.length-.4, .54, SPANDREL, .07)
            w.panel(w.length/2, z+2.95, w.length-.4, .08, FRAME, .075)


def even(length, n, width, foot=BASE-.5, end=None):
    end = end or width
    out = []
    for i in range(n+1):
        w = end if i in (0, n) else width
        s = end/2+(length-end)*i/n
        out.append((s, w, foot))
    return out


def louvres(m, wall, s, z, w, h):
    wall.panel(s, z, w, h, glass('4d6868'), .05)
    if m.detail:
        n = round(h/.62)
        for i in range(n):
            wall.panel(s, z+(i+.3)*h/n, w, .3, LOUVRE, .1)


def storefront(m, a, b, piers, seed):
    """Tall ground-floor bays and a mezzanine, on the shoulder blocks."""
    w = m.wall(a, b)
    for z, h in ((-.8, 1.1), (4.7, .8)):
        w.panel(w.length/2, z, w.length, h, SMOOTH, .2)
    for i, ((s, p, _), (t, q, _)) in enumerate(zip(piers, piers[1:])):
        lo, hi = s+p/2, t-q/2
        if (i+seed) % 4 == 1:
            w.panel((lo+hi)/2, 1.1, hi-lo-.3, 2.5, ROOM, .04)
        if m.detail:
            w.panel((lo+hi)/2, .3, .1, 9.4, FRAME, .09)
            w.panel((lo+hi)/2, 3.6, hi-lo, .16, FRAME, .1)


def tower(m):
    # Glass corners sit back from both slabs and hang above the street.
    corner = [(-17, -26.9), (17, -26.9), (17, 3.8), (-17, 3.8)]
    m.prism(corner, BASE-.9, 94.2, CORNER, cap=ROOF, bottom=True)
    howard = [(-12.75, -28.15), (12.75, -28.15), (12.75, 4.95), (-12.75, 4.95)]
    m.prism(howard, BASE-.5, 94.7, PANE, cap=ROOF, bottom=True)
    beale = [(-17.95, -24.05), (17.95, -24.05), (17.95, 1.15), (-17.95, 1.15)]
    m.prism(beale, BASE-.5, 98.3, PANE, cap=ROOF, bottom=True)

    def broad(foot):
        out = []
        for i in range(9):
            fin = i % 2 == 0
            out.append((12.75+(i-4)*3.1, 1.75 if fin else 1.2, foot if fin else BASE-.5))
        return out

    def narrow(foot):
        # Three bays, one broad bay on axis, three bays.
        side = [(-12, 1.9), (-8.78, 1.05), (-6, 1.05), (-3.22, 1.05),
                (3.22, 1.05), (6, 1.05), (8.78, 1.05), (12, 1.9)]
        return [(12.6+s, w, foot if abs(s) not in (6,) else BASE-.5) for s, w in side]

    facade(m, howard[0], howard[1], broad(-1), 95.2, seed=1, parapet=1.5)
    facade(m, howard[2], howard[3], broad(66), 95.2, start=66, seed=2, parapet=1.5)
    facade(m, beale[1], beale[2], narrow(-1), 98.9, seed=3, parapet=1.5)
    facade(m, beale[3], beale[0], narrow(-1), 98.9, seed=4, parapet=1.5)

    # The fins close the ends of each slab and step over the roof.
    for side in (-1, 1):
        face = CY+side*17.05
        for x in FINS:
            m.box(x, CY+side*14.0, 94.2, 1.72, 6.0, 5.9, STONE, bottom=False)
        for x in (-1, 1):
            foot = -1 if side < 0 else 66
            m.box(x*12.55, face-side*1.15, foot, 1.5, 1.9, 95.1-foot, STONE)
            m.box(x*17.5, CY+side*12.2, -1, 1.3, 1.5, 99.8, STONE)
        # Stone parapet along the 98 m roof, open behind each row of fins.
        m.box(0, CY+side*12.75, 94.3, 35.7, .5, 4.5, STONE, bottom=False)

    # Mullions on the corner glass, with a line at each floor.
    for sx in (-1, 1):
        for sy in (-1, 1):
            y = -27.0 if sy < 0 else 3.9
            foot = BASE if sy < 0 else 68
            n = round((94.2-foot)/FLOOR)
            for i in range(n+1):
                if not m.detail and i % 2:
                    continue
                z = min(foot+i*FLOOR, 94.1)
                m.box(sx*15.05, y-sy*1.2, z-.11, 4.06, 2.56, .3 if m.detail else .5, FRAME,
                      top=False if i < n else None, bottom=False)
            if m.detail:
                for u in (14.2, 15.6, 17):
                    m.box(sx*u, y, foot, .14, .16, 94.3-foot, FRAME, bottom=False)
                m.box(sx*17, y-sy*1.25, foot, .16, .14, 94.3-foot, FRAME, bottom=False)
            if sy < 0:
                m.box(sx*15.05, y-sy*1.1, BASE-1.2, 4.3, 2.8, 1.15, SPANDREL)
                # One occupied corner room now and then.
                for i in ((4, 11, 17) if sx > 0 else (2, 8, 14)):
                    z = BASE+i*FLOOR+.6
                    p = sx*14.9
                    m.quad((p-.62, y+.02, z), (p+.62, y+.02, z),
                           (p+.62, y+.02, z+2.2), (p-.62, y+.02, z+2.2), ROOM)

    # Recessed lobby behind the street columns.
    lobby = [(-15, -25.4), (15, -25.4), (15, 3.6), (-15, 3.6)]
    m.sides(lobby, -1, lobby, BASE-.5, glass('5b7580'))
    for a, b in ((lobby[0], lobby[1]), (lobby[1], lobby[2]), (lobby[3], lobby[0])):
        w = m.wall(a, b)
        count = round(w.length/3.1)
        for i in range(count):
            s = (i+.5)*w.length/count
            if i % 3 == 1:
                w.panel(s, .5, 2.3, 3.2, ROOM, .04)
            if m.detail:
                w.panel(s+w.length/count/2, 0, .12, BASE-.6, FRAME, .07)
        if m.detail:
            for z in (3.9, 7):
                w.panel(w.length/2, z, w.length, .14, FRAME, .08)
        x, y = w.xy(w.length/2, 1.4)
        m.light(x, y, 4, 9, 'ffc68c')


def crown(m):
    # Mechanical shoulder at 105.6 m, with louvres between stone ribs.
    y0, y1 = -22.5, -.7
    shoulder = [(-12.9, y0), (12.9, y0), (12.9, y1), (-12.9, y1)]
    m.prism(shoulder, 98, 105.5, STONE, cap=ROOF)
    for a, b in ((shoulder[0], shoulder[1]), (shoulder[2], shoulder[3])):
        w = m.wall(a, b)
        for i in range(4):
            louvres(m, w, 12.9+(i-1.5)*6.2, 99.6, 4.3, 4.2)
        for x in FINS:
            w.box(12.9+x, 98.2, 1.72, .9, 7.5, STONE, .2)

    # The high slab runs across the tower, flush with its two narrow faces.
    slab = [(-18.35, -18.75), (18.35, -18.75), (18.35, -4.65), (-18.35, -4.65)]
    well = [(-11.6, -17.2), (11.2, -17.2), (11.2, -6.2), (-11.6, -6.2)]
    m.sides(slab, 98.2, slab, 111, STONE)
    m.cap(slab, 111, SMOOTH, [well[::-1]])
    m.sides(well[::-1], 104.8, well[::-1], 111, SMOOTH)
    m.cap(well, 104.8, PLANT)
    for a, b in ((slab[1], slab[2]), (slab[3], slab[0])):
        w = m.wall(a, b)
        mid = w.length/2
        # Ribbed glazing carries the broad middle bay to the skyline.
        w.panel(mid, 97.2, 5.4, 13.8, metal('a9b6ba'), .06)
        w.panel(mid, 97.2, 5.4, 5.4, PANE, .1)
        for i in range(5):
            w.box(mid+(i-2)*1.3, 97.2, .2, .4, 14.2, FRAME, .16)
        for s in (1.65, w.length-1.65):
            louvres(m, w, s, 99.1, 3.1, 5)
    # The louvred openings turn the corners of the slab.
    for a, b in ((slab[0], slab[1]), (slab[2], slab[3])):
        w = m.wall(a, b)
        for s in (1.65, w.length-1.65):
            louvres(m, w, s, 99.1, 3.1, 5)

    # Plant in the open roof well.
    for x in (-8.3, 7.9):
        m.box(x, -11.7, 104.8, 5.4, 9.2, 2.6, metal('767d7f'), bottom=False)
        if m.detail:
            for u in (-1.3, 1.3):
                for v in (-2.2, 2.2):
                    m.column(x+u, -11.7+v, 107.4, 1.12, .45, metal('a5aaa8'), 12, cap=metal('3f484c'))
    m.box(2.2, -11.7, 104.8, 3.0, 9.6, 4.1, metal('b3b2a9'), bottom=False)
    m.box(-2.6, -11.7, 104.8, 4.4, 8.6, 2.2, metal('a3a49d'), bottom=False)
    if m.detail:
        for i in range(4):
            m.box(-2.6, -14.9+i*2.1, 107, 3.4, .9, .5, metal('c7bd9d'), bottom=False)
        for x in (-15.2, 15):
            m.box(x, -11.7, 111, 2.2, 3.4, .35, PLANT, bottom=False)


def parapet(m, ring, z, h=.9):
    """An upstand around a lower roof, inset so it does not fight the wall."""
    for a, b in zip(ring, ring[1:]):
        w = m.wall(a, b)
        x, y = w.xy(w.length/2, -.2)
        m.box(x, y, z, w.length, .4, h, STONE, w.angle, bottom=False)


def shoulders(m):
    # Seventeen-storey block, 67 m.
    x, y0, y1 = 18.05, 3.9, 19.35
    mid = [(-x, y0), (x, y0), (x, y1), (-x, y1)]
    m.prism(mid, -1, 66.3, PANE, cap=ROOF)
    side = even(y1-y0, 4, 1.35, -1, 1.9)
    facade(m, mid[1], mid[2], side, 67.2, seed=5, parapet=2.1)
    storefront(m, mid[1], mid[2], side, 0)
    facade(m, mid[3], mid[0], even(y1-y0, 4, 1.35, 31, 1.9), 67.2, start=33.6, seed=6, parapet=2.1)
    facade(m, mid[2], mid[3], even(2*x, 11, 1.35, 31, 1.9), 67.2, start=33.6, seed=7, parapet=2.1)
    # Its corner clear of the low block reaches the ground.
    m.box(16.9, y1+.12, -1, 2.55, .5, 33, STONE, bottom=False)
    m.box(-.6, 12, 66.3, 8.8, 8.6, 3.6, metal('b9b8b0'), bottom=False)
    if m.detail:
        louvres(m, m.wall((3.8, 7.7), (3.8, 16.3)), 4.3, 67, 6.5, 2)
        for px in (-11.5, -8.2, 9.2):
            m.box(px, 11, 66.3, 1.7, 2.3, 1.3, PLANT, bottom=False)

    # Eight-storey block, 32 m, wrapping the rear and the side toward Fremont.
    low = [(-22.2, 4.5), (-17.9, 4.5), (-17.9, 19.2), (15.1, 19.2), (15.1, 26.1), (-22.2, 26.1)]
    m.prism(low, -1, 31.6, PANE, cap=ROOF)
    m.box(-20.2, 4.45, -1, 4.6, .6, 33.2, STONE, bottom=False)
    for a, b, n, seed in ((low[3], low[4], 2, 8), (low[4], low[5], 12, 9), (low[5], low[0], 7, 10)):
        length = abs(b[0]-a[0])+abs(b[1]-a[1])
        piers = even(length, n, 1.3, -1, 1.7)
        facade(m, a, b, piers, 32.7, seed=seed, parapet=2.2)
        storefront(m, a, b, piers, seed)


def build(m):
    tower(m)
    crown(m)
    shoulders(m)
    parapet(m, [(18.05, 3.9), (18.05, 19.35), (-18.05, 19.35), (-18.05, 3.9)], 66.2)
    parapet(m, [(15.1, 19.6), (15.1, 26.1), (-22.2, 26.1), (-22.2, 4.5)], 31.5)
