"""Harkness Tower and the Memorial Quadrangle, Yale University.

Local axes follow the block: +x runs southeast along Elm Street, +y northeast
along High Street. The origin is the middle of Harkness Tower. Wing outlines,
eaves, ridges, chimneys and trees were measured from USGS lidar. Openings,
tracery and ornament are simplified original drawing.
"""
from math import atan2, cos, hypot, pi, sin, tau
from zlib import crc32
from art import ashlar, glass, metal, shingle, pavers, warm

PLACE = dict(name="Harkness Tower and Memorial Quadrangle",
             at=[-72.92946063724618, 41.30939501060794], angle=-29,
             group="attraction", view=[-34, 27, 17, 18.1, 58, -62],
             detail=52, anchor=[0, 0, 66], replace=[])

STONE, PALE, TRIM = ashlar("c9b18d"), ashlar("d6c4a3"), "e0d2b6"
ROOF, FLAT, DARK, PANE = shingle("80736a"), "9c948a", "39342f", glass("4d5b63")
COPPER = metal("7fb8a2")

# name: x0, x1, y0, y1, ridge axis (None is a flat roof), eave, ridge
WINGS = dict(
    york_north=(-99, -88, 53, 93.5, "y", 13.2, 20),
    york_mid=(-99.4, -88.7, 12, 43.5, "y", 13, 17.8),
    york_gate=(-101.4, -90.5, 3, 12, None, 18.2, 19.8),
    york_south=(-98.5, -87.7, -29, 3, "y", 11.8, 16.8),
    elm_west=(-88, -79, 82, 91.5, "x", 10.8, 14.6),
    elm_gable_w=(-79, -70, 77, 92.5, "y", 14.6, 18.6),
    elm_mid=(-70, -25.5, 78.6, 90.3, "x", 13.6, 20.6),
    elm_gable_e=(-25.5, -16.5, 77, 92.5, "y", 14.6, 18.6),
    elm_east=(-16.5, -8, 82, 91.5, "x", 10.8, 14.6),
    kitchen_wing=(-53.6, -42.6, 51.5, 79, "y", 14.7, 20.2),
    low_west=(-88, -66, 42.5, 51, None, 8, 8.9),
    range_west=(-66, -53.6, 44, 53.5, None, 14.1, 15.1),
    range_mid=(-53.6, -35.5, 44.2, 52, "x", 10.4, 14.2),
    range_east=(-35.5, -29.5, 43, 53.5, None, 14, 15),
    low_east=(-29.5, -14.4, 42.5, 53, None, 8, 8.9),
    hall_end=(-14.4, -6.5, 42.2, 51.5, "x", 12.2, 17),
    high_north=(-8, 3.4, 53, 93, "y", 13.6, 19.8),
    high_tower=(-7, 3.4, 42.4, 53, None, 22, 23.9),
    high_mid=(-7, 4.6, 12, 42.4, "y", 12.4, 18),
    gate=(-4, 4, 4.6, 12, "y", 9, 12.7),
    chapel=(-6.8, 3.7, -28, -4.6, "y", 11.6, 16.7),
    south_west=(-88, -52.5, -5, 5, "x", 8.8, 13.6),
    pavilion=(-52.5, -42, -6, 5.4, None, 13.3, 14.3),
    south_east=(-42, -4.6, -5, 5, "x", 7.9, 12.8),
    cross_west=(-68, -57.3, -28.5, -4, "y", 11.8, 16.8),
    cross_east=(-38, -27.5, -28.5, -4, "y", 12.3, 17.2),
    terrace_w=(-88, -68, -27.6, -19.4, "x", 6, 9.6),
    terrace_m=(-57.3, -38, -27.6, -19.4, "x", 6, 9.6),
    terrace_e=(-27.5, -6.8, -27.6, -19.4, "x", 6, 9.6),
)
CHIMNEYS = [(-93.6, 4.9, 22.5), (-92.8, 38.3, 21.6), (-2.9, 13.4, 19.5), (-3.6, 20.3, 19.5),
    (-3.9, 29.5, 19.4), (-3.9, 36.8, 19.5), (-4.3, 59.8, 20.9), (-5.1, 69.8, 20.9),
    (-2.3, 77.6, 22.9), (-93.7, 78, 22.9), (-91.1, 61, 21), (-91.1, 70.1, 20.7),
    (-48.2, 52.4, 20.9), (-44.9, 60.6, 20.8), (-45.1, 73.4, 20.8), (-66.2, 82, 21.8),
    (-29.8, 82.2, 21.8), (-52.8, 83, 22.2), (-47.9, 82.6, 23.1), (-43.4, 82.9, 22.2),
    (-74.2, 84.4, 23.2), (-21.9, 84.2, 23.4), (-83, 86.2, 18.7), (-12.8, 85.9, 18.7),
    (-74.7, 51.5, 18.5), (-13.7, 46, 17.1), (-37.8, 47.9, 17), (-57.6, 48.2, 17)]
TREES = [(-80, 13, 18), (-73, 15, 18), (-68, 20, 14), (-55, 13, 14), (-40, 12, 13),
    (-24, 16, 17.5), (-62, 30, 14), (-32, 31, 13), (-76.5, 59, 18), (-61, 63, 10),
    (-84, 69, 6), (-80, -13, 11), (-17, -13, 13.5)]
# Wings with rows of dormers, and with full-height gabled bays: (offset, side)
DORMERS = {"york_north": 6, "york_mid": 5, "york_south": 4, "elm_mid": 7, "high_north": 6,
           "high_mid": 5, "chapel": 0, "kitchen_wing": 4, "cross_west": 3, "cross_east": 3,
           "south_west": 4, "south_east": 4}
BAYS = {"high_mid": [(-11.8, 1), (6, -1)], "york_mid": [(8, -1), (-7, 1)],
        "elm_mid": [(-12, 1), (12, 1)], "high_north": [(12, 1)],
        "york_north": [(-11, -1)]}


def face(m, pts, out, tint):
    """A flat polygon whose front is turned towards `out`."""
    a, b, c = pts[:3]
    p, q = [b[i]-a[i] for i in range(3)], [c[i]-a[i] for i in range(3)]
    n = (p[1]*q[2]-p[2]*q[1], p[2]*q[0]-p[0]*q[2], p[0]*q[1]-p[1]*q[0])
    if sum(i*j for i, j in zip(n, out)) < 0:
        pts = pts[::-1]
    for i in range(1, len(pts)-1):
        m.tri(pts[0], pts[i], pts[i+1], tint)


def pointed(w, h, n=4):
    """Outline of a two-centred arch, left springing to right springing."""
    rise = min(h*.5, w*.95)
    r = (rise*rise+w*w/4)/w
    top = atan2(rise, r-w/2)
    left = [(-w/2+r-r*cos(top*i/n), h-rise+r*sin(top*i/n)) for i in range(n+1)]
    return left+[(-x, z) for x, z in left[-2::-1]]


def lancet(wall, s, z, w, h, tint, out=.07):
    """A filled pointed pane."""
    pts = [wall.pt(s+x, z+y, out) for x, y in [(-w/2, 0), (w/2, 0)]+pointed(w, h, 3)[::-1]]
    face(wall.model, pts, (wall.sn, -wall.cs, 0), tint)


def pierced(wall, z, top, openings, tint, out=0, back=None, n=4):
    """A wall sheet with real pointed openings: (centre, sill, width, height)."""
    m, turn = wall.model, (wall.sn, -wall.cs, 0)
    for d, sign in [(out, 1)]+([(back, -1)] if back is not None else []):
        o = tuple(sign*q for q in turn)
        def add(*p):
            face(m, [wall.pt(s, y, d) for s, y in p], o, tint)
        at = 0
        for s, sill, w, h in openings:
            l, r = s-w/2, s+w/2
            add((at, z), (l, z), (l, top), (at, top))
            if sill > z:
                add((l, z), (r, z), (r, sill), (l, sill))
            arch = [(s+x, sill+y) for x, y in pointed(w, h, n)]
            for i, (p, q) in enumerate(zip(arch, arch[1:])):
                add(p, q, (q[0], top), (p[0], top))
            at = r
        add((at, z), (wall.length, z), (wall.length, top), (at, top))
    if back is not None and m.detail:
        for s, sill, w, h in openings:       # reveals beside each opening
            straight = pointed(w, h, n)[0][1]
            for q in (-1, 1):
                x = s+q*w/2
                face(m, [wall.pt(x, sill, out), wall.pt(x, sill, back),
                         wall.pt(x, sill+straight, back), wall.pt(x, sill+straight, out)],
                     (-q*wall.cs, -q*wall.sn, 0), tint)
            arch = pointed(w, h, n)
            for p, q in zip(arch, arch[1:]):
                x = -1 if p[0]+q[0] > 0 else 1
                face(m, [wall.pt(s+p[0], sill+p[1], out), wall.pt(s+q[0], sill+q[1], out),
                         wall.pt(s+q[0], sill+q[1], back), wall.pt(s+p[0], sill+p[1], back)],
                     (x*wall.cs, x*wall.sn, -.6), tint)


def spire(m, x, y, z, r, h, tint=TRIM, shaft=0, n=4):
    n = n if m.detail else 3
    if shaft:
        m.column(x, y, z, r, shaft, tint, n, cap=False, phase=pi/4)
    m.column(x, y, z+shaft, r*1.25, h, tint, n, 0, phase=pi/4)


def battlement(m, ring, z, h, tint=PALE, step=2.2):
    """Parapet with merlons. The solid band survives at a distance."""
    if not m.detail:
        m.prism(ring, z, z+h*.75, tint, cap=FLAT)
        return
    for w in m.walls(ring):
        w.box(w.length/2, z, w.length+.3, .35, h*.55, tint, 0)
        if m.detail:
            n = max(2, round(w.length/step))
            for i in range(n):
                w.box(w.length*(i+.5)/n, z+h*.55, w.length/n*.56, .35, h*.45, tint, 0)


def rect(x0, x1, y0, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def hidden(name, x, y, z):
    """Is this facade spot buried inside a neighbouring range or a tower?"""
    if abs(x) < 6.2 and abs(y) < 6.2 or abs(x+94.1) < 5.2 and abs(y-48) < 5.2:
        return True
    return any(k != name and a-.2 < x < b+.2 and c-.2 < y < d+.2 and z < e+1
               for k, (a, b, c, d, _, e, _) in WINGS.items())


def room(name, *key):
    """Occupied rooms are fixed, so both detail levels light the same bays."""
    return crc32(repr((name, *key)).encode()) % 100 < 17


def beside_bay(name, x, y):
    """Leave clear stone where a projecting gabled bay meets the facade."""
    x0, x1, y0, y1, axis, *_ = WINGS[name]
    mx, my = (x0+x1)/2, (y0+y1)/2
    t, d = (y-my, x-mx) if axis == "y" else (x-mx, y-my)
    return any(abs(t-a) < 3.6 and d*q > 3 for a, q in BAYS.get(name, []))


def windows(m, name, wall, eave, k):
    floors = max(2, round(eave/3.55))
    n = max(1, round(wall.length/4.3))
    passage = (name == "york_gate" and k in (1, 3)) or (name == "pavilion" and k == 2)
    if name == "gate":
        return
    for f in range(2 if passage else 0, floors):
        z = round(.9+f*(eave-.8)/floors, 1)
        h = round(min(2.05, (eave-.8)/floors-1.05), 1)
        for i in range(n):
            s = round(wall.length*(i+.5)/n, 1)
            if any(hidden(name, *wall.xy(s+d, .5), z+h) for d in (-1, 1)):
                continue
            if beside_bay(name, *wall.xy(s)):
                continue
            w = 2.15 if (i+k) % 3 else 1.5
            tint = warm("d9b77c") if room(name, k, f, i) else PANE
            if m.detail:
                wall.panel(s, z-.2, w+.44, h+.42, TRIM, .05)
                wall.panel(s, z, w, h, tint, .1)
                wall.panel(s, z, .16, h, TRIM, .14)
            else:
                wall.panel(s, z, w, h, tint, .1)


def wing(m, name):
    x0, x1, y0, y1, axis, eave, ridge = WINGS[name]
    ring = rect(x0, x1, y0, y1)
    m.prism(ring, -.7, eave, STONE, cap=FLAT if axis is None else False)
    walls = m.walls(ring)
    for k, wall in enumerate(walls):
        windows(m, name, wall, eave, k)
        if m.detail:
            s = wall.length/2
            if not hidden(name, *wall.xy(s, .5), 2):
                wall.panel(s, eave-.42, wall.length, .34, TRIM, .09)
                wall.panel(s, .35, wall.length, .25, TRIM, .09)
    if axis is None:
        battlement(m, ring, eave, ridge-eave)
        return
    along_y = axis == "y"
    c, half = ((x0+x1)/2, (x1-x0)/2) if along_y else ((y0+y1)/2, (y1-y0)/2)
    lo, hi = (y0, y1) if along_y else (x0, x1)
    def P(t, d, z):                       # along the ridge, across it, height
        return (c+d, t, z) if along_y else (t, c+d, z)
    def V(t, d, z=0):
        return (d, t, z) if along_y else (t, d, z)
    slope = (ridge-eave)/half
    for q in (-1, 1):
        lip = half+.35
        face(m, [P(lo, q*lip, eave-.35*slope), P(hi, q*lip, eave-.35*slope),
                 P(hi, 0, ridge), P(lo, 0, ridge)], V(0, q, 1), ROOF)
    for t, q in ((lo, -1), (hi, 1)):
        face(m, [P(t, -half, eave), P(t, half, eave), P(t, 0, ridge)], V(q, 0), STONE)
        x, y, _ = P(t+q*.5, 0, 0)
        if m.detail and not hidden(name, x, y, ridge-2):
            for d in (-1, 1):             # raised coping and an attic window
                m.beam(P(t, d*half, eave+.1), P(t, 0, ridge+.2), .24, TRIM, 4)
            for s, w, z, h, tint, o in ((0, 1.9, eave+.5, 1.9, TRIM, .05),
                                        (0, 1.4, eave+.75, 1.4, PANE, .1)):
                face(m, [P(t+q*o, s-w/2, z), P(t+q*o, s+w/2, z),
                         P(t+q*o, s+w/2, z+h), P(t+q*o, s-w/2, z+h)], V(q, 0), tint)

    def gablet(t, q, front, w, base, low, apex, wall_tint, key):
        """A dormer or a gabled bay, dying back into the main slope."""
        x, y, _ = P(t, q*(front+.4), 0)
        if hidden(name, x, y, low):
            return
        d_low, d_top = (ridge-low)/slope, (ridge-apex)/slope
        A, B = [P(t+s*w/2, q*front, base) for s in (-1, 1)]
        C, D, E = P(t-w/2, q*front, low), P(t+w/2, q*front, low), P(t, q*front, apex)
        face(m, [A, B, D, E, C], V(0, q), wall_tint)
        for s in (-1, 1):
            face(m, [P(t+s*w/2, q*(front+.15), low), P(t, q*(front+.15), apex),
                     P(t, q*d_top, apex), P(t+s*w/2, q*d_low, low)], V(s, 0, .8), ROOF)
            foot = max(base, 0)
            face(m, [P(t+s*w/2, q*front, foot), P(t+s*w/2, q*front, low),
                     P(t+s*w/2, q*d_low, low), P(t+s*w/2, q*min(front, half), foot)],
                 V(s, 0), wall_tint)
        tall = low-base > 5
        rows = ([(.9+j*(low-.4)/3, 1.9) for j in range(3)]+[(low-.1, 1.5)] if tall
                else [(base+.45, low-base-.55)])
        for j, (z, h) in enumerate(rows):
            g = w*(.56 if tall else .74)
            if tall and j == 3:
                g = w*.3
            tint = warm("d9b77c") if room(name, "g", key, j) else PANE
            sheets = [(g+.4, z-.2, h+.4, TRIM, .05)] if tall and m.detail else []
            if tall and m.detail:
                sheets.append((.16, z, h, TRIM, .14))
            for ww, zz, hh, col, o in sheets+[(g, z, h, tint, .1)]:
                face(m, [P(t-ww/2, q*(front+o), zz), P(t+ww/2, q*(front+o), zz),
                         P(t+ww/2, q*(front+o), zz+hh), P(t-ww/2, q*(front+o), zz+hh)],
                     V(0, q), col)

    bays = [((lo+hi)/2+t, q) for t, q in BAYS.get(name, [])]
    for t, q in bays:
        gablet(t, q, half+.7, 4.8, -.6, eave+.3, min(eave+3.3, ridge-.4), STONE, (round(t), q))
    n = DORMERS.get(name, 0)
    for i in range(n if m.detail else 0):
        t = lo+(hi-lo)*(i+.5)/n
        for q in (-1, 1):
            if all(q != b or abs(t-a) > 4 for a, b in bays):
                front = half*.8
                base = ridge-front*slope
                gablet(t, q, front, 2.3, base-.1, base+1.3, base+2.1, "8d8073", (i, q))


def clock(m, wall, z, r):
    """Openwork copper dial hanging in front of the belfry lancets."""
    s, out, n = wall.length/2, .55, 24 if m.detail else 10
    def at(a, d):
        return wall.pt(s+d*sin(a), z+d*cos(a), out)
    turn = (wall.sn, -wall.cs, 0)
    for a, b in ((r*.88, r), (r*.56, r*.66)) if m.detail else ((r*.72, r),):
        for i in range(n):
            p, q = tau*i/n, tau*(i+1)/n
            face(m, [at(p, a), at(p, b), at(q, b), at(q, a)], turn, COPPER)
    if m.detail:
        for i in range(12):
            a = tau*i/12
            m.beam(at(a, r*.64), at(a, r*.92), .06, COPPER, 3)
    for a, d in ((tau*10.15/12, .52), (tau*.15, .84)):
        m.beam(at(a+pi, r*.12), at(a, r*d), .08, COPPER, 3)


def harkness(m):
    core = rect(-4.7, 4.7, -4.7, 4.7)
    m.prism(core, -.7, 29.2, STONE, cap=PALE)
    walls = m.walls(core)
    # Angle buttresses step in as they rise. Paired at each corner.
    stages = [(-.7, 11.5, 6.25), (11.5, 20.5, 5.95), (20.5, 29.2, 5.7),
              (29.2, 38, 5.45), (38, 44.8, 5.1)]
    for sx in (-1, 1):
        for sy in (-1, 1):
            m.box(sx*3.95, sy*3.95, 29.2, 1.7, 1.7, 16, STONE, top=False)
            for z, top, reach in stages:
                deep = reach-3.2
                mid = 3.2+deep/2
                if not m.detail:          # one stepped block per corner
                    size = reach-3.4
                    m.box(sx*(reach-size/2), sy*(reach-size/2), z, size, size, top-z, STONE,
                          top=TRIM, bottom=False)
                    continue
                for x, y, w, d in ((mid, 4.05, deep, 1.25), (4.05, mid, 1.25, deep)):
                    m.box(sx*x, sy*y, z, w, d, top-z, STONE, top=TRIM, bottom=False)
                    if m.detail and top > 25:
                        far = reach-.35
                        px, py = (far, 4.05) if w > d or x > y else (4.05, far)
                        spire(m, sx*px, sy*py, top, .3, 1.9, TRIM, .5)
            # Corner turrets rise beside the octagon.
            m.box(sx*4.15, sy*4.15, 45.2, 1.35, 1.35, 4.2, PALE, top=False)
            spire(m, sx*4.15, sy*4.15, 49.4, .8, 3.6)
            if m.detail:
                m.beam((sx*4.1, sy*4.1, 48.6), (sx*2.9, sy*2.9, 51.8), .22, TRIM, 4)

    for k, w in enumerate(walls):
        mid = w.length/2
        # Great traceried window (the High Street front) and small lancets above.
        if m.detail:
            lancet(w, mid, 2.6, 3.5, 8.6, TRIM, .06)
        lancet(w, mid, 2.9, 3.0, 8.0, PANE, .11)
        for s in (-1.05, 0, 1.05) if m.detail else ():
            lancet(w, mid+s, 13.6, .6, 2.6, DARK, .08)
        for s in (-1.25, 1.25):
            lancet(w, mid+s, 20, 1.15, 6.6, DARK, .11)
            if m.detail:
                lancet(w, mid+s, 19.8, 1.5, 7, TRIM, .06)
                for i in range(7):
                    w.panel(mid+s, 20.4+i*.75, 1.15, .22, "a89b86", .17)
        if m.detail:
            for s in (-.75, 0, .75):
                w.panel(mid+s, 2.9, .12, 5.9 if s else 7.6, TRIM, .16)
            w.panel(mid, 5.4, 3, .16, TRIM, .17)
            for i in range(9):            # balcony under the belfry
                w.box(mid+(i-4)*.66, 28.3, .16, .2, 1.1, TRIM, .55)
        w.box(mid, 27.9, 5.9, .9, .4, TRIM, .3)
        w.box(mid, 29.35, 5.9, .22, .22, TRIM, .55)

    # Belfry: an actual dark chamber behind paired pierced lancets.
    m.box(0, 0, 29.2, 5.6, 5.6, 15, DARK, top=False, bottom=False)
    belfry = rect(-4.25, 4.25, -4.25, 4.25)
    for w in m.walls(belfry):
        mid = w.length/2
        pierced(w, 29.2, 44.8, [(mid-1.45, 30.3, 1.95, 12.2), (mid+1.45, 30.3, 1.95, 12.2)], PALE,
                back=-.7 if m.detail else None, n=4 if m.detail else 2)
        w.box(mid, 29.2, .5, .5, 14.6, TRIM, .2)
        if m.detail:
            for s in (-1.45, 1.45):
                w.box(mid+s, 30.3, .16, .16, 9.8, TRIM, -.3, top=False)
                for z in (33.2, 39.6):
                    w.box(mid+s, z, 1.95, .16, .22, TRIM, -.3)
                for q in (-1, 1):         # simple Y tracery
                    m.beam(w.pt(mid+s, 40, -.3), w.pt(mid+s+q*.62, 41.4, -.3), .08, TRIM, 3)
                    m.beam(w.pt(mid+s+q*1.15, 42.2, .1), w.pt(mid+s, 44.6, .1), .11, TRIM, 3)
        clock(m, w, 36.4, 1.95)
    m.box(0, 0, 44.8, 9.9, 9.9, .45, TRIM)
    for w in m.walls(rect(-4.6, 4.6, -4.6, 4.6)):
        w.box(w.length/2, 46.35, w.length, .22, .22, TRIM)
        if m.detail:
            for i in range(11):
                w.box(w.length*(i+.5)/11, 45.25, .2, .2, 1.1, TRIM)

    def octagon(a, b, z, top, sill, tint):
        ring = [(-b, -a), (b, -a), (a, -b), (a, b), (b, a), (-b, a), (-a, b), (-a, -b)]
        for w in m.walls(ring):
            wide = w.length-1.05
            pierced(w, z, top, [(w.length/2, sill, wide, top-sill-.65)], tint, back=-.42,
                    n=4 if m.detail else 2)
            if m.detail:
                w.box(w.length/2, top-.1, w.length+.2, .5, .3, TRIM)
                tall = top-sill
                w.box(w.length/2, sill, .15, .15, tall-1.2, TRIM, -.2, top=False)
                w.box(w.length/2, sill+tall*.3, wide, .15, .18, TRIM, -.2)
        return ring

    lower = octagon(3.85, 1.75, 45.2, 56.6, 46.8, PALE)
    m.cap(lower, 45.3, FLAT)
    for x, y in lower:
        k = 1.06
        m.box(x*k, y*k, 45.2, .62, .62, 10.6, TRIM, atan2(y, x), top=False)
        spire(m, x*k, y*k, 55.8, .42, 3.1)
    crown = octagon(2.95, 1.3, 56.5, 62, 57.5, PALE)
    for x, y in crown:
        m.box(x*1.05, y*1.05, 56.6, .5, .5, 5.9, TRIM, atan2(y, x), top=False)
        spire(m, x*1.05, y*1.05, 62.5, .36, 3.25)
        if m.detail:                      # flyers between the two octagons
            m.beam((x*1.34, y*1.34, 56.8), (x*1.08, y*1.08, 59.4), .13, TRIM, 4)
    if m.detail:
        for w in m.walls(crown):
            for i in range(3):
                spire(m, *w.xy(w.length*(i+1)/4), 62.2, .13, .75)
    for z, r in ((46.3, 9), (57, 7)):     # restrained light within the open stages
        m.light(0, 0, z, r, "ffd9a0")


def wrexham(m):
    cx, cy, h = -94.1, 48, 4.35
    ring = rect(cx-h, cx+h, cy-h, cy+h)
    m.prism(ring, -.7, 28.6, STONE, cap=FLAT)
    battlement(m, ring, 28.6, 1.9, PALE, 1.5)
    for w in m.walls(ring):
        mid = w.length/2
        for s in (-1.35, 1.35):
            for z, wide, tall, back in ((21.4, 1.5, 5.4, "8ba198"), (15.3, 1.05, 3.2, DARK),
                                        (9.4, 1.05, 2.8, PANE), (3.2, 1.2, 3.2, PANE)):
                if not m.detail and z < 12:
                    continue
                if m.detail:
                    lancet(w, mid+s, z-.15, wide+.35, tall+.35, TRIM, .05)
                lancet(w, mid+s, z, wide, tall, back, .1)
                if m.detail:
                    w.panel(mid+s, z, .12, tall-.5, TRIM, .15)
            if m.detail:
                spire(m, *w.xy(mid+s*.7), 30.4, .26, 1.9, TRIM, .8)
        for z in (13.6, 20.2, 28.1) if m.detail else (20.2,):
            w.box(mid, z, w.length+.1, .3, .35, TRIM)
        w.box(mid, .5, .4, .5, 27.6, PALE)
    for sx in (-1, 1):
        for sy in (-1, 1):
            x, y = cx+sx*3.75, cy+sy*3.75
            m.box(x+sx*.35, y+sy*.35, -.7, 1.6, 1.6, 21, PALE, top=TRIM)
            m.column(x, y, 20, 1.05, 14.4, PALE, 8 if m.detail else 5, cap=False)
            if m.detail:
                m.column(x, y, 34.2, 1.2, .4, TRIM, 8)
            m.column(x, y, 34.4, .9, 1.9, TRIM, 8 if m.detail else 5, 0)
            if m.detail:
                for i in range(8):
                    a = tau*i/8+pi/8
                    m.box(x+cos(a)*1.0, y+sin(a)*1.0, 30.8, .2, .3, 2.8, DARK, a)


def arches(m):
    """Vaulted ways through the ranges: High Street, York Street and Elm Street."""
    for a, b, s, w, h in (((4, 4.6), (4, 12), 4.6, 3.5, 5.3), ((-4, 12), (-4, 4.6), 2.8, 3.5, 5.3),
                          ((-101.4, 12), (-101.4, 3), 4.5, 3.2, 4.8),
                          ((-90.5, 3), (-90.5, 12), 4.5, 3.2, 4.8),
                          ((-42, 5.4), (-52.5, 5.4), 5.2, 2.6, 4)):
        wall = m.wall(a, b)
        lancet(wall, s, 0, w+1.3, h+.8, TRIM, .2)
        lancet(wall, s, 0, w+.6, h+.4, PALE, .26)
        lancet(wall, s, 0, w, h, DARK, .32)
    w = m.wall((4, 5.8), (4, 12))          # pierced parapet above the main gate
    w.box(3.1, 7.4, 6.2, .5, .3, TRIM, .2)
    w.box(3.1, 9.2, 6.2, .5, .3, TRIM, .2)
    for i in range(9 if m.detail else 0):
        w.box(.4+i*.68, 7.7, .24, .35, 1.5, TRIM, .2)


def courts(m):
    """Ground is draped so that the lawns follow the surveyed grade."""
    paving, grass = pavers("c6b9a4"), "86a862"
    with m.drape():
        for r in ((-88.7, -7, 5, 42.5), (-88, -53.6, 53.5, 78.6), (-42.6, -8, 53.5, 78.6),
                  (-87.7, -68, -19.4, -5), (-57.3, -38, -19.4, -6), (-27.5, -6.8, -19.4, -5)):
            m.cap(rect(*r), .06, paving)
        for r in ((-82, -34, 11, 36.5), (-31, -13, 24, 37), (-31, -13, 9.5, 20.5),
                  (-84, -72, 57, 74), (-69, -57, 57, 74), (-37.5, -14, 58, 73),
                  (-84, -72, -16, -8.5), (-54, -41.5, -16, -9.5), (-24, -10.5, -16.5, -8.5)):
            m.cap(rect(*r), .13, grass)
    for x, y, h in TREES:
        m.tree(x, y, 0, h, "elm" if h > 12 else "")
    for x, y in ((-33, 22.5), (-60, 9), (-60, 38.5), (-70.5, 65), (-26, 56), (-10, 31)):
        m.light(x, y, 3, 6, "ffc98a", False)


def build(m):
    for name in WINGS:
        wing(m, name)
    for x, y, top in CHIMNEYS:
        m.box(x, y, top-6, 1.9, 1.15, 5.5, STONE, top=TRIM, bottom=False)
        if m.detail:
            m.box(x, y, top-.5, 2.15, 1.4, .5, TRIM, bottom=False)
            for s in (-.55, .55):
                m.column(x+s, y, top, .28, .5, "a87c62", 5)
    # High Street gatehouse: stair turret and two chimney stacks above the parapet
    m.box(-4.6, 43.9, 21, 2.9, 2.6, 7.6, PALE, top=TRIM)
    m.box(-5.4, 51.4, 21.5, 1.7, 2.2, 5.2, STONE, top=TRIM)
    m.box(.9, 46.6, 21.5, 1.3, 2, 5.2, STONE, top=TRIM)
    harkness(m)
    wrexham(m)
    arches(m)
    courts(m)
