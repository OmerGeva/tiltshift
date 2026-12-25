"""Southeast Financial Center, 200 South Biscayne Boulevard, Miami."""
from art import ashlar, glass, metal, rectangle, standing_seam, warm


W, D = 41.32, 64.37            # outer walls
COLS, ROWS = 9, 14
BX, BY = W/COLS, D/ROWS        # 15 ft office bays
FLOOR = 4.045
BASE = 10.36                   # two tall public levels
SHOULDER = 180.25              # the first terrace, 42 office floors above
STEP = 2*FLOOR
ROOF = 229.72
NOTCH = 3.25, 2.9              # half width and depth of the west recess
PANE = 2.74

PLACE = dict(name="Southeast Financial Center", at=[-80.18768805, 25.77221008],
             group="building", angle=1.9, view=[0, 0, 112, 17.3, 60, -62], detail=85,
             replace=[[(-20.6, -32.1), (15.9, -32.1), (15.9, -27.6), (20.6, -27.6), (20.6, 4.5),
                       (16, 4.5), (16, 9.1), (11.4, 9.1), (11.4, 13.7), (6.8, 13.7), (6.8, 18.3),
                       (2.2, 18.3), (2.2, 22.9), (-2.4, 22.9), (-2.4, 27.5), (-7, 27.5), (-7, 32.1),
                       (-20.6, 32.1)]],
             lot=dict(ground=[(-22.9, -33.3), (17, -33.3), (17, -28.8), (25.2, -28.8), (25.2, 5.6),
                              (17.1, 5.6), (17.1, 10.2), (12.5, 10.2), (12.5, 14.8), (7.9, 14.8),
                              (7.9, 19.4), (3.3, 19.4), (3.3, 24), (-1.3, 24), (-1.3, 28.6),
                              (-5.9, 28.6), (-5.9, 33.3), (-22.9, 33.3)], surface="plaza"))

GRANITE = ashlar("dedad1")
PALE = ashlar("e4e1da")
SHADE = ashlar("b9b6b0")
JOINT = metal("3d4247")
GLASS = glass("4d7393")
LOBBY = glass("3d6f70")
FRAME = metal("c9ced0")
SKYLIGHT = metal("c3cccd")
DECK = ashlar("c4c2bc")
BLACK = metal("2d3135")
STEEL = metal("8c9294")
DISH = metal("e2e3e0")


def level(i, j):
    """Roof of one structural bay, counted east and north from the southwest."""
    if not (0 <= i < COLS and 0 <= j < ROWS):
        return 0
    if j >= 7 and i > 15-j or (i, j) == (8, 0):
        return 0
    drop = i-1-j
    if j >= 7 and i == 15-j:
        drop = max(drop, j-7 or 1)
    return ROOF if drop <= 0 else SHOULDER+STEP*(6-drop)


LEVEL = {(i, j): level(i, j) for i in range(COLS) for j in range(ROWS)}


def outline(z):
    """Counterclockwise corners of all bays that rise above z."""
    step = {}
    for (i, j), top in LEVEL.items():
        if top <= z:
            continue
        corners = [(i, j), (i+1, j), (i+1, j+1), (i, j+1)]
        for k, (di, dj) in enumerate(((0, -1), (1, 0), (0, 1), (-1, 0))):
            if LEVEL.get((i+di, j+dj), 0) <= z:
                step[corners[k]] = corners[(k+1) % 4]
    path = [(0, 0)]
    while step[path[-1]] != path[0]:
        path.append(step[path[-1]])
    n = len(path)
    turns = [p for k, p in enumerate(path)
             if (path[k-1][0] == p[0]) != (p[0] == path[(k+1) % n][0])]
    ring = [(i*BX-W/2, j*BY-D/2) for i, j in turns]
    half, depth = NOTCH
    # The west wall closes the ring. Its middle folds inward.
    return ring + [(-W/2, half), (-W/2+depth, 0), (-W/2, -half)]


def occupied(x, y, f):
    """Scattered rooms, identical at both levels of detail."""
    n = (int(round(x*7.3))*73856093) ^ (int(round(y*5.1))*19349663) ^ (f*83492791)
    n = (n ^ (n >> 13))*1274126177 & 0xffffffff
    share = 22 if (f*11+3) % 17 < 3 else 9
    return (n >> 9) % 100 < share


def bays(face):
    """Centres of the window bays. Both fragments beside the recess stay solid."""
    unit = BY if abs(face.sn) > .5 else BX
    n = int((face.length+.1)/unit)
    south_half = face.b[0] < 0 and face.a[1] < 0 and face.length > 20 and abs(face.sn) > .5
    start = face.length-n*unit if south_half else 0
    return [start+unit*(k+.5) for k in range(n)], unit


def planes():
    """Straight wall planes as rows of bays, each with its own foot and top."""
    found = {}
    for (i, j), top in LEVEL.items():
        for side, (di, dj) in enumerate(((0, -1), (1, 0), (0, 1), (-1, 0))):
            foot = LEVEL.get((i+di, j+dj), 0)
            if foot >= top or side == 3 and i == 0 and j in (6, 7):
                continue
            k = (i, j, -i, -j)[side]
            found.setdefault((side, (j, i, j, i)[side]), {})[k] = (max(foot, BASE), top)
    return found


def office_walls(m):
    half = PANE/2
    for (side, line), row in sorted(planes().items()):
        unit = (BX, BY, BX, BY)[side]
        # Distance along the plane is counted in whole bays from its first one.
        first = min(row)
        x = (line+(side == 1))*BX-W/2 if side in (1, 3) else 0
        y = (line+(side == 2))*BY-D/2 if side in (0, 2) else 0
        def corner(k):
            return ((k*BX-W/2, y), (x, k*BY-D/2), ((1-k)*BX-W/2, y), (x, (1-k)*BY-D/2))[side]
        face = m.wall(corner(first), corner(max(row)+1))

        def end(k, step, foot):
            """Recessed panes stop inside an outer corner and pass an inner one."""
            i, j = ((k, line), (line, k), (-k, line), (line, -k))[side]
            ti, tj = ((1, 0), (0, 1), (-1, 0), (0, -1))[side]
            ni, nj = ((0, -1), (1, 0), (0, 1), (-1, 0))[side]
            inner = LEVEL.get((i+step*ti+ni, j+step*tj+nj), 0) > foot+1
            return -.3 if inner else .3

        def strip(s0, s1, z0, z1, tint, out):
            face.panel((s0+s1)/2, z0, s1-s0, z1-z0, tint, out)

        if not m.detail and max(z1-z0 for z0, z1 in row.values()) < 3*FLOOR:
            # A two-storey terrace wall. Punch dark panes in one plain panel.
            for k, (z0, z1) in row.items():
                s = (k-first)*unit
                strip(s, s+unit, z0, z1, GRANITE, 0)
                for f in range(round((z0-BASE)/FLOOR), int((z1-BASE)/FLOOR+.01)):
                    lit = occupied(*face.xy(s+unit/2), f)
                    face.panel(s+unit/2, BASE+f*FLOOR+.65, PANE, PANE, warm("6f8294") if lit else GLASS, .06)
            continue
        for k, (z0, z1) in row.items():
            s = (k-first)*unit
            if row.get(k-1) != (z0, z1):
                last = k
                while row.get(last+1) == (z0, z1):
                    last += 1
                strip(s+(0 if k-1 in row else end(k, -1, z0)),
                      (last+1-first)*unit-(0 if last+1 in row else end(last, 1, z0)), z0, z1, GLASS, -.3)
            if m.detail:
                strip(s+unit/2-.05, s+unit/2+.05, z0, z1, FRAME, -.08)
        # A pier straddles two bays where both rise. Elsewhere it is one jamb.
        for k in range(first, max(row)+2):
            s, a, b = (k-first)*unit, row.get(k-1), row.get(k)
            jamb = unit/2-half
            shared = (max(a[0], b[0]), min(a[1], b[1])) if a and b else (0, 0)
            if shared[0] < shared[1]:
                strip(s-jamb, s+jamb, *shared, GRANITE, 0)
                if m.detail:
                    strip(s-.08, s+.08, *shared, JOINT, .1)
            for bay, s0, s1, t in ((a, s-jamb, s, s-.16), (b, s, s+jamb, s)):
                if not bay:
                    continue
                cuts = [(bay[0], min(bay[1], shared[0])), (max(bay[0], shared[1]), bay[1])] \
                    if shared[0] < shared[1] else [bay]
                for z0, z1 in cuts:
                    if z1-z0 > .1:
                        strip(s0, s1, z0, z1, GRANITE, 0)
                        if m.detail:
                            strip(t, t+.16, z0, z1, JOINT, .1)
        spans, rooms = [], []
        for f in range(55):
            z = BASE+f*FLOOR if f < 54 else ROOF
            here = [k for k in sorted(row) if row[k][0]-.01 <= z <= row[k][1]+.01]
            runs = []
            for k in here:
                foot, top = z < row[k][0]+.1, z > row[k][1]-.1
                if runs and runs[-1][1] == k and runs[-1][2:] == [foot, top]:
                    runs[-1][1] = k+1
                else:
                    runs.append([k, k+1, foot, top])
            below = z-.65 if f < 54 else BASE+54*FLOOR-.65
            for k0, k1, foot, top in runs:
                spans.append(((k0-first)*unit, (k1-first)*unit, z, below, foot, top))
            rooms += [((k-first+.5)*unit, z) for k in here if z < row[k][1]-.1
                      and occupied(*face.xy((k-first+.5)*unit), f)]
        # Like parts stay together.
        for s0, s1, z, below, foot, top in spans:
            strip(s0, s1, z if foot else below, z if top else z+.65, GRANITE, -.04)
        if m.detail:
            for s0, s1, z, below, foot, top in spans:
                strip(s0, s1, z if foot else z-.1, z if top else z+.1, JOINT, .1)
            for s0, s1, z, below, foot, top in spans:
                if not top:
                    strip(s0+.2, s1-.2, z+1.97, z+2.07, FRAME, -.08)
        for s, z in rooms:
            face.panel(s, z+.65, PANE, PANE, warm("6f8294"), -.17)
    # Solid granite beside the recess and on its folded sides, ground to roof.
    h, depth = NOTCH
    path = [(-W/2, BY), (-W/2, h), (-W/2+depth, 0), (-W/2, -h), (-W/2, -BY)]
    for k, (a, b) in enumerate(zip(path, path[1:])):
        face = m.wall(a, b)
        face.panel(face.length/2, 0, face.length, ROOF, GRANITE if k in (0, 3) else SHADE, 0)


def public_levels(m):
    """Storefronts below, then the tall windows of the second-floor lobby."""
    ring = outline(0)
    for k, face in enumerate(m.walls(ring)):
        if abs(face.cs) > .1 and abs(face.sn) > .1:
            continue
        centres, unit = bays(face)
        mid = face.length/2
        a, b = ring[k-1], ring[(k+2) % len(ring)]
        s0 = -.32 if (face.a[0]-a[0])*face.sn-(face.a[1]-a[1])*face.cs < 0 else .32
        s1 = -.32 if face.cs*(b[1]-face.b[1])-face.sn*(b[0]-face.b[0]) < 0 else .32
        for z, h, tint in ((0, 4.3, BLACK), (4.3, BASE-4.3, LOBBY)):
            face.panel((s0+face.length-s1)/2, z, face.length-s0-s1, h, tint, -.32)
        face.panel(mid, 4.05, face.length, 1.1, GRANITE, -.04)
        face.panel(mid, 9.7, face.length, BASE-9.7, GRANITE, -.04)
        edges = [0] + [v for c in centres for v in (c-PANE/2, c+PANE/2)] + [face.length]
        for a, b in zip(edges[::2], edges[1::2]):
            face.panel((a+b)/2, 0, b-a, BASE, GRANITE, 0)
        for n, s in enumerate(centres):
            if (n*5+k*3) % 7 < 2:
                face.panel(s, .12, PANE-.3, 2.9, warm("77736a"), -.16)
            if (n*3+k) % 5 == 0:
                face.panel(s, 5.15, PANE, 4.55, warm("5d8583"), -.18)
            if m.detail:
                face.panel(s, 5.15, .09, 4.55, BLACK, -.08)
                face.panel(s, .1, .1, 3.95, STEEL, -.08)
        if m.detail:
            face.panel(mid, 4.05, face.length, .2, JOINT, .1)
            face.panel(mid, 4.95, face.length, .18, JOINT, .1)
        if face.length > 20:
            for s in (face.length*.25, face.length*.75):
                m.light(*face.xy(s, 1.2), 3.1, 7.5, "ffd4a0")
        if face.a[0] < -20 and face.b[0] < -20:
            # Sloping black canopy over the plaza shops.
            a, b = .35, face.length-.35
            m.quad(face.pt(a, 4.15, 1.9), face.pt(b, 4.15, 1.9), face.pt(b, 5, .12), face.pt(a, 5, .12), BLACK)
            m.quad(face.pt(a, 3.8, 1.9), face.pt(b, 3.8, 1.9), face.pt(b, 4.15, 1.9), face.pt(a, 4.15, 1.9), JOINT)
            m.quad(face.pt(b, 3.8, 1.9), face.pt(a, 3.8, 1.9), face.pt(a, 3.8, .12), face.pt(b, 3.8, .12), BLACK)
            for s, flip in ((a, 0), (b, 1)):
                p = [face.pt(s, 3.8, .12), face.pt(s, 3.8, 1.9), face.pt(s, 4.15, 1.9), face.pt(s, 5, .12)]
                m.quad(*(p[::-1] if flip else p), BLACK)


def ledge(m, a, b, z):
    """Low coping at the outside of a terrace or the roof."""
    face = m.wall(a, b)
    s = face.length/2
    face.panel(s, z, face.length, .42, PALE, .04)
    m.quad(face.pt(0, z+.42, .04), face.pt(face.length, z+.42, .04),
           face.pt(face.length, z+.42, -.36), face.pt(0, z+.42, -.36), PALE)
    if m.detail:
        m.quad(face.pt(face.length, z, -.36), face.pt(0, z, -.36),
               face.pt(0, z+.42, -.36), face.pt(face.length, z+.42, -.36), SHADE)


def terraces(m):
    roof = outline(ROOF-.1)
    m.cap(roof, ROOF, DECK)
    for a, b in zip(roof, roof[1:]+roof[:1]):
        ledge(m, a, b, ROOF)
    for (i, j), z in LEVEL.items():
        if not 0 < z < ROOF:
            continue
        x, y = (i+.5)*BX-W/2, (j+.5)*BY-D/2
        m.cap(rectangle(x, y, BX, BY), z, PALE)
        m.cap(rectangle(x+.1, y-.1 if j < 7 else y+.1, 3.5, 3.5), z+.1, SKYLIGHT)
        if m.detail:
            for t in (-.88, 0, .88):
                m.cap(rectangle(x+.1+t, y, .09, 3.5), z+.17, FRAME)
                m.cap(rectangle(x+.1, y+t, 3.5, .09), z+.17, FRAME)
        c = [(x-BX/2, y-BY/2), (x+BX/2, y-BY/2), (x+BX/2, y+BY/2), (x-BX/2, y+BY/2)]
        for k, (di, dj) in enumerate(((0, -1), (1, 0), (0, 1), (-1, 0))):
            if m.detail and LEVEL.get((i+di, j+dj), 0) < z:
                ledge(m, c[k], c[(k+1) % 4], z)


def equipment(m):
    """Raised plant deck, its open antenna frame and two louvred wells."""
    x, y, w, d = -8.35, -.1, 12.5, 27.8
    m.box(x, y, ROOF, w, d, 2.98, SHADE, top=DECK, bottom=False)
    deck, head = ROOF+2.98, 236.3
    rows = [-12.2, -7.4, -2.6, 2.6, 7.4, 12.2]
    for t in rows if m.detail else rows[::5]+rows[2:3]:
        for u in (-13.1, -4.1):
            m.box(u, t, deck, .24, .24, head-deck, STEEL, top=False, bottom=False)
        m.box(-8.6, t, head-.22, 9.2, .2, .22, STEEL)
    for u in (-13.1, -4.1):
        m.box(u, 0, head-.24, .2, 24.6, .24, STEEL)
    # Plain dishes on the frame. No operator marks.
    for u, t, r, side in ((-12.4, 10.1, .95, -1), (-5, 5, .8, 1), (-9.6, -5, .9, 1), (-5.2, 12.2, .7, 1)):
        m.beam((u, t, 235.1), (u+.35*side, t, 235.35), r, DISH, 10 if m.detail else 6, r*.86)
    for t in (7.1, -6.8):
        m.box(-17.7, t, ROOF, 3.4, 3.9, .62, SHADE, top=standing_seam("858b8c"), bottom=False)
    if m.detail:
        for t in rows[:-1]:
            m.wire((-13.1, t, deck), (-13.1, t+4.8, head), .06, STEEL)
            m.wire((-4.1, t, head), (-4.1, t+4.8, deck), .06, STEEL)
        for u in (-11.3, -9.2, -7, -5.6):
            m.box(u, 0, head-.05, .12, 24.4, .12, STEEL)
        for t in (7.1, -6.8):
            m.rail([(-15.9, t, ROOF+1.1), (-14.8, t, ROOF+1.1)], .22, STEEL, 6)
    for x, y in ((-19.9, 31.4), (-19.9, -31.4), (-12, 31.4), (15.2, 3.7)):
        m.wire((x, y, ROOF), (x, y, ROOF+3), .05, STEEL)


def terrace_edge(m):
    """The raised paved strip on the Biscayne side, 1.2 m above the plaza."""
    m.box(22.75, -9.2, 0, 3.3, 28.4, 1.2, SHADE, top=PALE, bottom=False)
    if m.detail:
        m.box(24.3, -9.2, 1.2, .12, 28.2, .95, glass("9fb4b8"), bottom=False)
        for y in (3.4, -21.8):
            for k in range(3):
                side = 1 if y > 0 else -1
                m.box(22.75, y+side*(1.8+.35*k), 0, 3.3, .35, .9-.3*k, PALE, bottom=False)


def build(m):
    public_levels(m)
    office_walls(m)
    terraces(m)
    equipment(m)
    terrace_edge(m)
