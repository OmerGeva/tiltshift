"""Shell Building, 100 Bush Street. Local metres, square to Bush and Battery.

The tower is centred on the origin. Side 0 is Bush, 1 is Battery, 2 and 3 are
the rear. Levels and bay lines come from public lidar. See source.json.
"""
from math import cos, sin, pi
from zlib import crc32
from art import ashlar, glass, metal, warm, washed, window

PLACE = dict(name="Shell Building", at=[-122.3998955, 37.7915153], angle=8.7,
             group="building", view=[0, 0, 62, 18.0, 50, -62], detail=54,
             replace=[[(-21.4, -12.6), (12.7, -12.6), (12.4, 27.2), (-27, 27.2), (-27, 11.6), (-21.4, 11.6)]])

STONE, PIER, SHADE = "d8cdba", "e2d8c7", "c7bba7"
CROWN, FIN, NICHE = washed("dcd0bc"), "e6dccb", "c3b8a7"
GRANITE, TRIM, REAR = ashlar("c9bca8"), "d3c7b4", "b9ae9d"
ROOF, DECK = "c9c5bb", "a9a69e"
PANE, SPANDREL, FRAME, BRONZE = glass("52656d"), "2d3438", metal("30363a"), metal("65503a")
LIT = (window("73756b"), window("7b7463"), window("68736f"))

BELT, SILL, STOREY, GLASS_H = 11.65, 11.88, 3.808, 2.35
H, DEPTH, BAY = 13.4, .36, 1.5
BAYS = (-7.4, -4.43, -1.48, 1.48, 4.43, 7.4)
CROWN_BAYS = (-5.9, 0, 5.9)
WING_ROOF = 42.3


def turn(p, k):
    x, y = p
    for _ in range(k % 4):
        x, y = -y, x
    return x, y


def rect(w, s, e, n):
    return [(w, s), (e, s), (e, n), (w, n)]


def lit_room(name, floor, bay):
    """The same scattered rooms are occupied at both levels of detail."""
    k = crc32(f"kelham/{name}/{floor}/{bay}".encode())
    return LIT[k // 100 % 3] if k % 100 < 17 else None


def slab(w, s, width, z, top, tint, out, back=0., under=False, cap=True):
    """Raised block on a wall, leaving out the face against the building."""
    q, m = w.pt, w.model
    a, b = s-width/2, s+width/2
    m.quad(q(a, z, out), q(b, z, out), q(b, top, out), q(a, top, out), tint)
    m.quad(q(a, z, back), q(a, z, out), q(a, top, out), q(a, top, back), tint)
    m.quad(q(b, z, out), q(b, z, back), q(b, top, back), q(b, top, out), tint)
    if cap:
        m.quad(q(a, top, out), q(b, top, out), q(b, top, back), q(a, top, back), tint)
    if under:
        m.quad(q(a, z, back), q(b, z, back), q(b, z, out), q(a, z, out), tint)


def notched(corners, fields):
    """Footprint with a shallow recess for each bank of window bays."""
    ring = []
    for (a, b), field in zip(zip(corners, corners[1:]+corners[:1]), fields):
        ring.append(a)
        if field:
            size = max(abs(b[0]-a[0]), abs(b[1]-a[1]))
            c, s = (b[0]-a[0])/size, (b[1]-a[1])/size
            for t, d in ((field[0], 0), (field[0], DEPTH), (field[1], DEPTH), (field[1], 0)):
                ring.append((a[0]+t*c-d*s, a[1]+t*s+d*c))
    return ring


def bank(w, name, bays, first, last, attic, parapet, crest):
    """Dark window ribbons between tall piers, below one square attic window."""
    m, e = w.model, BAY/2
    foot = SILL+first*STOREY-.23
    head = SILL+last*STOREY+GLASS_H+.35
    for i, s in enumerate(bays):
        w.panel(s, foot, BAY, head-foot, PANE if m.detail else glass("3d494f"), .02-DEPTH)
        for f in range(first, last+1):
            z, room = SILL+f*STOREY, lit_room(name, f, i)
            if room:
                w.panel(s, z, BAY-.12, GLASS_H, room, .06-DEPTH)
            if m.detail:
                w.panel(s, z+GLASS_H/2-.04, BAY, .08, FRAME, .09-DEPTH)
                if f < last:
                    w.panel(s, z+GLASS_H, BAY, STOREY-GLASS_H, SPANDREL, .1-DEPTH)
        slab(w, s, BAY, head, parapet, STONE, -.1, -DEPTH, under=m.detail, cap=False)
        z = SILL+attic*STOREY
        w.panel(s, z, 1.2, 2.05, lit_room(name, attic, i) or PANE, -.05)
        if m.detail:
            for a, b in ((s-e, s-.15), (s+e, s+.15)):     # shallow pointed head
                tri = [w.pt(a, head-.5, -.1), w.pt(b, head, -.1), w.pt(a, head, -.1)]
                m.tri(*(tri if a < b else [tri[0], tri[2], tri[1]]), STONE)
            w.panel(s, z-.22, BAY, .2, PIER, -.03)
            w.panel(s, z+2.35, 1.1, .5, SHADE, -.05)
    for a, b in zip(bays, bays[1:]):
        slab(w, (a+b)/2, b-a-BAY, foot, crest, PIER, 0, -DEPTH, cap=False)
    posts = [bays[0]-(bays[1]-bays[0])/2] + [(a+b)/2 for a, b in zip(bays, bays[1:])] \
        + [bays[-1]+(bays[-1]-bays[-2])/2]
    for s in posts:
        if not .3 < s < w.length-.3:
            continue
        # Merlon over the pier, then a slender rib that breaks the wall plane.
        slab(w, s, 1.2, parapet, crest, PIER, .02, -.8)
        q = w.pt
        m.quad(q(s+.6, parapet, -.8), q(s-.6, parapet, -.8), q(s-.6, crest, -.8), q(s+.6, crest, -.8), PIER)
        if m.detail or name in ("tower0", "tower1"):
            slab(w, s, .55, foot, crest-.5, PIER, .17, cap=m.detail)
        if m.detail:
            slab(w, s, .95, foot, foot+1.4, TRIM, .3)
            slab(w, s, .9, parapet-4.1, parapet-.2, PIER, .1)


def shaft(m):
    field = (5.2, 21.6)
    m.prism(notched(rect(-H, -H, H, H), [field]*4), BELT, 79.7, STONE, cap=ROOF)
    # The four corners stop first. The broad fronts continue to a second terrace.
    j, k = 11.1, 10.
    ring = []
    for t in range(4):
        ring += [turn(p, t) for p in ((-j, -j), (-k, -j), (-k, -H), (-8.2, -H), (-8.2, DEPTH-H),
                                      (8.2, DEPTH-H), (8.2, -H), (k, -H), (k, -j))]
    m.prism(ring, 79.7, 88.5, STONE, cap=ROOF)
    for t in range(4):
        w = m.wall(turn((-H, -H), t), turn((H, -H), t))
        first = 0 if t < 2 else 8
        bank(w, f"tower{t}", [H+s for s in BAYS], first, 18, 19, 88.6, 89.7)
        if t > 1:           # visible part of the rear below the wing roofs
            rear = BAYS[4:] if t == 2 else BAYS[:2]
            for i, s in enumerate(rear):
                w.panel(H+s, SILL, BAY, 8*STOREY-.23, PANE, .02-DEPTH)
                for f in range(8):
                    if m.detail:
                        w.panel(H+s, SILL+f*STOREY+GLASS_H, BAY, STOREY-GLASS_H, SPANDREL, .05-DEPTH)
                    if lit_room(f"rear{t}", f, i):
                        w.panel(H+s, SILL+f*STOREY, BAY-.1, GLASS_H, LIT[0], .08-DEPTH)
            for s in ((2.95, 5.92) if t == 2 else (-5.92, -2.95)):
                slab(w, H+s, 1.47, BELT, SILL+8*STOREY-.23, PIER, 0, -DEPTH, cap=False)
        for i, s in enumerate((-11.15, 11.15)):
            hidden = (t == 2 and s < 0) or (t == 3 and s > 0)
            for f in range(8 if hidden else 0, 18):
                z = SILL+f*STOREY
                w.panel(H+s, z, 1.12, 2.15, lit_room(f"corner{t}", f, i) or PANE, .03)
                if m.detail:
                    w.panel(H+s, z-.17, 1.3, .16, PIER, .06)
                    w.panel(H+s, z+1.05, 1.12, .07, FRAME, .06)
        # Low parapets around each corner terrace.
        for s in (1.7, 2*H-1.7):
            slab(w, s, 3.4, 79.7, 80.8, PIER, 0, -.35)
            q, a, b = w.pt, s-1.7, s+1.7
            m.quad(q(b, 79.7, -.35), q(a, 79.7, -.35), q(a, 80.8, -.35), q(b, 80.8, -.35), SHADE)
            if m.detail:
                w.panel(s, 78.9+.35, 2.2, .5, SHADE, .04)


def crown(m):
    r, c, top, roof = 10.8, 9.6, 116.1, 114.8
    ring, inner = [], []
    for t in range(4):
        ring += [turn(p, t) for p in ((-c, -r), (c, -r))]
        inner += [turn(p, t) for p in ((.2-c, .5-r), (c-.2, .5-r))]
    m.sides(ring, 88.5, ring, top, CROWN)
    m.cap(ring, top, PIER, [inner[::-1]])
    m.sides(inner[::-1], roof, inner[::-1], top, SHADE)
    m.cap(inner, roof, ROOF)
    for t in range(4):
        w = m.wall(turn((-c, -r), t), turn((c, -r), t))
        q = w.pt
        # Upper office storeys, three pairs of tall bays.
        slab(w, c, 19.2, 88.5, 107.9, CROWN, .75)
        for i, s in enumerate(CROWN_BAYS):
            for j, d in enumerate((-1.3, 1.3)):
                x = c+s+d
                room = lit_room(f"crown{t}", 21, i*2+j)
                w.panel(x, 92.3, 1.7, 9.6, PANE, .79)
                if room:
                    w.panel(x, 92.4+3.2*((i+j) % 3), 1.6, 3.0, room, .82)
                w.panel(x, 104.15, 1.6, 2.05, lit_room(f"crown{t}", 24, i*2+j) or PANE, .79)
                if m.detail:
                    w.panel(x, 92.3, .09, 9.6, FRAME, .85)
                    for z in (93.9, 95.5, 97.1, 98.7, 100.3):
                        w.panel(x, z, 1.7, .09 if z != 95.5 and z != 98.7 else .22, FRAME, .86)
                    w.panel(x, 89.4, 1.2, .8, PANE, .79)
                    slab(w, x, .28, 102.3, 107.3, FIN, 1.05, .75)
                    slab(w, x, .5, 107., 107.5, FIN, 1.12, .75)
                    slab(w, x, 1.7, 101.9, 102.45, FIN, 1., .75, under=True)
                    slab(w, x, 1.7, 103.55, 104., NICHE, .9, .75)
            # Shaft and shallow projecting bowl.
            slab(w, c+s, .85, 88.5, 107., FIN, 1.3, .75)
            x, y = w.xy(c+s, .85)
            n = 12 if m.detail else 7
            m.column(x, y, 106.7, .5, 1.25, FIN, n, upper=1.18, cap=False)
            m.column(x, y, 107.95, 1.2, .5, FIN, n)
            # Blank louvred niche between paired ribs. No emblem is modeled.
            for d in (-1.15, 1.15):
                slab(w, c+s+d, .55, 107.9, 116.35, FIN, .2)
            if m.detail:
                for d in (-.5, .5):
                    for z in (109.3, 110.35, 111.4):
                        w.panel(c+s+d, z, .55, .55, "4b4a45", .04)
                slab(w, c+s, .34, 108.4, 112.6, FIN, .2)
                slab(w, c+s, 1.5, 112.6, 113.2, FIN, .24, under=True)
                w.panel(c+s, 113.4, 1.2, 1.7, NICHE, .04)
        for s in (-8.85, -2.95, 2.95, 8.85):
            width = 1.48
            slab(w, c+s, width, 88.5, 109.4, FIN, 1.4, 0)
            slab(w, c+s, .75, 88.5, 110.2, FIN, 1.62, 0)
            slab(w, c+s, 1.3, 109.4, 116.65, FIN, .3, -.5)
            m.quad(q(c+s+.65, top, -.5), q(c+s-.65, top, -.5), q(c+s-.65, 116.65, -.5),
                   q(c+s+.65, 116.65, -.5), FIN)
            if m.detail:
                slab(w, c+s, 1.1, 88.5, 95.2, FIN, 1.72, 1.4)
                slab(w, c+s, .55, 88.5, 96.6, FIN, 1.86, 1.4)
                slab(w, c+s, .5, 109.4, 116.65, FIN, .45)
                for d in (-1.05, 1.05):
                    if 0 < c+s+d < 2*c:
                        w.panel(c+s+d, 112.4, .45, 2.2, NICHE, .04)
        # Splayed corners with vertical shadow lines.
        v = m.wall(turn((c, -r), t), turn((r, -c), t))
        slab(v, v.length/2, .5, 88.5, 115.6, FIN, .22)
        if m.detail:
            for z in range(5):
                v.panel(v.length/2, 106+z*1.2, .3, .7, NICHE, .26)
            # One small window on the shoulder below the splay.
            for a, b in (((k, -11.1), (11.1, -11.1)) for k in (10.,)):
                m.wall(turn(a, t), turn(b, t)).panel(.55, 84.2, .65, 2, PANE, .03)
                m.wall(turn((11.1, -11.1), t), turn((11.1, -10.), t)).panel(.55, 84.2, .65, 2, PANE, .03)
    # Measured roof fixtures and the central drum that carries the pole.
    m.column(.1, .1, roof, 1.45, 3.4, PIER, 12 if m.detail else 8)
    m.column(.1, .1, roof+3.4, 1.2, 2.2, metal("a9aaa5"), 12 if m.detail else 8)
    m.column(.1, .1, 120.4, .16, 10.6, metal("e4e5e1"), 6, upper=.09)
    for x, y, a, b, z in ((-5.2, -.2, 1.4, 1.1, 117.6), (-4.2, -6.2, 1.9, 1.6, 116.4),
                          (-3.5, 5.8, 1.4, 1.1, 116.), (3.6, -2.4, 1.9, 1.9, 116.4),
                          (4., 3.1, .8, .8, 115.6), (-7.8, -7.9, 1., 1.9, 115.8)):
        m.box(x, y, roof, a, b, z-roof, metal("a3a39c"), bottom=False)


def wing(m, box, sides, plain):
    """Ten-storey shoulder. sides holds wall, bay lines and first open floor."""
    corners = rect(*box)
    fields = [None]*4
    for t, bays, *_ in sides:
        fields[t] = (max(.02, bays[0]-BAY/2), bays[-1]+BAY/2)
    ring = notched(corners, fields)
    m.sides(ring, BELT, ring, 42.95, STONE)
    w, s, e, n = box
    inner = rect(w+.7, s+.7, e-.7, n-.7)
    m.cap(ring, 42.95, PIER, [inner[::-1]])
    m.sides(inner[::-1], WING_ROOF, inner[::-1], 42.95, SHADE)
    m.cap(inner, WING_ROOF, DECK)
    for t, bays, first, name in sides:
        wall = m.wall(corners[t], corners[(t+1) % 4])
        bank(wall, name, bays, first, 6, 7, 42.95, 44.15)
    for t in plain:
        wall = m.wall(corners[t], corners[(t+1) % 4])
        for i in range(6):
            slab(wall, .8+(wall.length-1.6)*i/5, 1.2, 39, 44.15, PIER, .1, -.7)


def wings(m):
    wing(m, (-22.15, -13.38, -H, 3.25),
         [(0, (2.15, 5.03, 7.95), 0, "west-bush"), (2, (.95, 3.85, 6.75), 0, "west-rear")], [3])
    wing(m, (-3.6, H, 12.95, 28.25),
         [(1, (1.25, 4.2, 7.1, 10.05, 12.95), 0, "north-battery"),
          (2, (2.4, 5.35, 8.3, 11.2, 14.15), 1, "north-rear"),
          (3, (2.1, 5., 7.95, 10.85, 13.85), 0, "north-court")], [])
    for x, y, a, b, z in ((-17.8, -5., 4.6, 2., 43.), (4.6, 21., 2., 11., 43.15)):
        m.box(x, y, WING_ROOF, a, b, z-WING_ROOF, "b7b4ab", bottom=False)
    if m.detail:
        for y in (16.5, 25.):
            m.box(11.2, y, WING_ROOF, .9, 5, .9, "7d8a63", bottom=False)


def shop(w, s, width, z=0., lit=False):
    """Ground-floor glazing with a blank dark band across its transom."""
    m = w.model
    w.panel(s, z, width, 6.2-z, PANE, .03)
    if lit:
        w.panel(s, z+.45, width-.4, 2.5, window("7a6c55"), .06)
    w.panel(s, 3.3, width, .85, FRAME, .1)
    if m.detail:
        n = max(2, round(width/1.4))
        for i in range(n+1):
            w.panel(s-width/2+width*i/n, z, .1, 6.2-z, FRAME, .09)
        w.panel(s, z, width, .45, "57534c", .08)
        for d in (-1, 1):
            slab(w, s+d*(width/2+.14), .28, z, 6.45, TRIM, .12)
        slab(w, s, width+.56, 6.2, 6.5, TRIM, .16, under=True)


def mezzanine(w, s, count):
    m = w.model
    for i in range(count):
        x = s+(i-(count-1)/2)*1.32
        if m.detail:
            w.arch(x, 8.05, .8, 1.95, PANE, .04, 6)
            slab(w, x+.66, .2, 8.05, 9.75, TRIM, .1)
        else:
            w.panel(x, 8.05, .8, 1.8, PANE, .04)
    if m.detail:
        slab(w, s, count*1.32+.3, 7.75, 8., TRIM, .16, under=True)


def base(m):
    ring = [(-22.15, -H), (H, -H), (H, H), (12.95, H), (12.95, 28.25), (-3.6, 28.25),
            (-3.6, H), (-H, H), (-H, 3.25), (-22.15, 3.25)]
    for a, b in list(zip(ring, ring[1:]+ring[:1]))[1:]:
        m.quad((*a, -1.5), (*b, -1.5), (*b, BELT), (*a, BELT), GRANITE)
    bush, battery = m.wall(ring[0], ring[1]), m.wall(ring[1], ring[2])
    north = m.wall(ring[3], ring[4])
    # Bush Street wall, left open for the arched vestibule.
    q, mid, r, spring = bush.pt, 22.25, 2.1, 7.65
    for a, b in ((0, mid-r), (mid+r, bush.length)):
        m.quad(q(a, -1.5), q(b, -1.5), q(b, BELT), q(a, BELT), GRANITE)
    n, back = 16 if m.detail else 8, -1.7
    arc = [(mid-r*cos(pi*i/n), spring+r*sin(pi*i/n)) for i in range(n+1)]
    path = [(mid-r, -.2)] + arc + [(mid+r, -.2)]
    for (a, z), (b, y) in zip(arc, arc[1:]):
        m.quad(q(a, z), q(b, y), q(b, BELT), q(a, BELT), GRANITE)
    for (a, z), (b, y) in zip(path, path[1:]):
        m.quad(q(a, z), q(a, z, back), q(b, y, back), q(b, y), "a58d6d")
    m.quad(q(mid-r, .3), q(mid+r, .3), q(mid+r, .3, back), q(mid-r, .3, back), TRIM)
    m.quad(q(mid-r, -1), q(mid+r, -1), q(mid+r, .3), q(mid-r, .3), TRIM)
    bush.panel(mid, .3, 2*r, spring-.3, BRONZE, back+.01)
    fan = q(mid, spring, back+.01)
    for (a, z), (b, y) in zip(arc, arc[1:]):
        m.tri(fan, q(b, y, back+.01), q(a, z, back+.01), BRONZE)
    glow = warm("d9a54e")
    bush.arch(mid, 3.6, 3.3, 5.6, glow, back+.06, n)
    for x in (-1.22, -.4, .4, 1.22):
        bush.panel(mid+x, .45, .68, 2.5, glow, back+.06)
    if m.detail:
        for i in range(1, 9):
            x = -1.65+3.3*i/9
            bush.panel(mid+x, 3.6, .15 if i in (3, 6) else .08, 4+(1.65**2-x*x)**.5-.1, BRONZE, back+.11)
        for i in range(8):
            bush.panel(mid, 4.2+i*.6, 3.3 if i < 6 else 2.7, .12, BRONZE, back+.12)
        rim = [(mid-(r+.45)*cos(pi*i/n), spring+(r+.45)*sin(pi*i/n)) for i in range(n+1)]
        for (a, z), (b, y), (c, x), (d, v) in zip(arc, arc[1:], rim[1:], rim):
            m.quad(q(a, z, .12), q(b, y, .12), q(c, x, .12), q(d, v, .12), TRIM)
            m.quad(q(d, v, .12), q(c, x, .12), q(c, x), q(d, v), TRIM)
        for x in (-r-.22, r+.22):
            slab(bush, mid+x, .45, -.5, spring, TRIM, .12, cap=False)
    m.light(*q(mid, 5.4, .4), 6, "ffc27a")
    # Shopfronts and grouped mezzanine windows, following the measured openings.
    for i, (s, width, count, z) in enumerate(((5.05, 7., 5, .8), (11.25, 1.45, 1, .6), (16.5, 4.15, 3, .5),
                                             (28.1, 4.3, 3, .1), (33.2, 1.4, 1, 0))):
        shop(bush, s, width, z, i in (0, 3))
        mezzanine(bush, s, count)
    for i, (s, width, count) in enumerate(((2.35, 1.1, 1), (7.55, 4.25, 3), (13.5, 4.1, 3),
                                          (19.4, 4.25, 3), (24.6, 1.2, 1))):
        shop(battery, s, width, 0, i in (1, 2))
        mezzanine(battery, s, count)
    for i, (s, width, count) in enumerate(((4.3, 7., 5), (11.2, 3.9, 3))):
        shop(north, s, width, 0, i == 0)
        mezzanine(north, s, count)
    # Third-floor belt course, returned at the two street ends.
    for w in (bush, battery, north):
        slab(w, w.length/2, w.length+(.7 if w is not north else 0), 11.35, 11.85, TRIM, .35, under=True)
        if m.detail:
            slab(w, w.length/2, w.length, 10.55, 10.75, TRIM, .12, under=True)
            for i in range(round(w.length/.9)):
                w.panel((i+.5)*w.length/round(w.length/.9), 10.85, .5, .42, SHADE, .03)
    if m.detail:
        for w, posts in ((bush, (1.1, 9.8, 12.95, 19.2, 25.2, 31.5)),
                         (battery, (4.2, 10.5, 16.4, 22.6))):
            for s in posts:
                slab(w, s, 1., 10.2, 11.35, TRIM, .3, under=True)


def court(m):
    """Low rear roofs behind the L of wings, kept within the surveyed lot."""
    low = [(-22.2, 3.25), (-H, 3.25), (-H, H), (-3.6, H), (-3.6, 27.4), (-21.6, 27.4),
           (-21.6, 10.8), (-22.2, 10.8)]
    m.cap(low, 7.4, DECK)
    m.quad((-3.6, 27.4, -1.5), (-21.6, 27.4, -1.5), (-21.6, 27.4, 7.4), (-3.6, 27.4, 7.4), REAR)
    m.quad((-22.2, 10.8, -1.5), (-22.2, 3.25, -1.5), (-22.2, 3.25, 7.4), (-22.2, 10.8, 7.4), REAR)
    m.prism(rect(-27.7, 10.8, -21.6, 28.), -1.5, 17.4, REAR, cap=DECK)
    m.box(-20.6, 19.2, 7.4, 2., 16.4, 6.3, REAR, top=DECK, bottom=False)
    m.box(-15.6, 24.6, 7.4, 7.8, 5.4, 4., REAR, top=ROOF, bottom=False)
    m.box(-15.7, 24.1, 11.4, 6.6, 3., 2.2, metal("a4a49d"), bottom=False)
    for y in (21.6, 26.4):
        m.box(-24., y, 17.4, 2.8, 2.2, 2.3, REAR, bottom=False)
    rear = m.wall((-21.6, 10.8), (-21.6, 28.))
    south = m.wall((-27.7, 10.8), (-21.6, 10.8))
    for f, z in enumerate((8.6, 12.4)):
        for i, s in enumerate((1.6, 4.4)):
            south.panel(s, z, 1.2, 1.9, lit_room("annex", f, i) or PANE, .04)
    if m.detail:
        for i in range(5):
            rear.panel(2+i*3.2, 14.6, 1.3, 1.7, PANE, .04)


def build(m):
    base(m)
    wings(m)
    shaft(m)
    crown(m)
    court(m)
