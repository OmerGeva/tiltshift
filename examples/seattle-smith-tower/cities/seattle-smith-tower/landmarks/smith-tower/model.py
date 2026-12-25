"""Smith Tower, Second Avenue and Yesler Way, Seattle.

Second Avenue runs along the negative Y side. Heights start at the sidewalk
by the Yesler corner. Each wall is a dark window plane set behind a white
frame of piers and floor bands, so the bays keep real depth at low cost.
"""
from math import cos, hypot, sin, tau
from art import ashlar, brass, glass, lit, metal, warm

OUTLINE = [(-18.35, -16.5), (8.65, -16.5), (18.4, -.7), (18.4, 16.5), (-18.35, 16.5)]
WALLS = [(-18.35, -16.5), (8.65, -16.5), (18.4, -.7), (18.4, 16.5), (4.35, 16.5),
         (4.35, 11.4), (-1.85, 11.4), (-1.85, 16.5), (-18.35, 16.5), (-18.35, 3.2),
         (-10.85, 3.2), (-10.85, -3), (-18.35, -3)]
TOWER = [(-13.4, -16.5), (3.6, -16.5), (3.6, -2.9), (-13.4, -2.9)]
CX, CY = -4.9, -9.7

PLACE = dict(name="Smith Tower", at=[-122.331722762, 47.601951735], angle=-58.3,
             group="attraction", view=[-2, -4, 70, 17.65, 58, 28], detail=60,
             replace=[[list(p) for p in OUTLINE]],
             lot=dict(ground=[[-18.7, -17.5], [9.2, -17.5], [19.4, -1], [19.4, 16.9], [-18.7, 16.9]],
                      surface="plaza"))

CREAM = "e6e1d5"
BAND = "ddd7c9"
RELIEF = "c5bdac"
TILE = ashlar("dbd4c4")
GRANITE = ashlar("b5b3aa")
STONE = "c4c1b7"
DARK = glass("303a40")
FRAME = metal("3d4741")
BRONZE = brass("8a6a3c")
ROOF = "8f8f8a"
PLANT = "d9dad5"

SILL, STOREY, OPEN = 8.85, 3.355, 2.5
DECK = 72.55
# One entry per wall: centre of each bay from the wall's start, and its width.
BAYS = [([3.3, 8.55, 13.8, 19.05, 24.0], 3.9), ([2.6, 7.0, 11.6, 16.05], 3.5),
        ([3.0, 8.45, 14.0], 3.75), ([2.55, 7.05, 11.5], 3.2), ([2.55], 2.9), ([3.1], 3.4),
        ([2.55], 2.9), ([2.9, 8.2, 13.4], 3.7), ([3.4, 9.6], 2.9), ([2.0, 5.5], 2.3),
        ([3.1], 3.4), ([2.0, 5.5], 2.3), ([3.2, 9.8], 3.4)]
HIGH = [([3.55, 8.8, 14.05], 3.9), ([3.5, 10.1], 4.6), ([2.95, 8.2, 13.45], 3.9), ([3.5, 10.1], 4.6)]


def occupied(wall, bay, floor):
    n = (wall*37+bay*53+floor*29+floor*bay*17+wall*floor*7) % 101
    return n < 15, n % 3


def strip(face, s0, s1, z, h, tint, out, back=None, ends=(False, False)):
    """A raised band: front, ledge, underside and any exposed ends."""
    face.panel((s0+s1)/2, z, s1-s0, h, tint, out)
    if back is None:
        return
    m, p = face.model, face.pt
    m.quad(p(s0, z+h, out), p(s1, z+h, out), p(s1, z+h, back), p(s0, z+h, back), tint)
    if m.detail:
        m.quad(p(s0, z, back), p(s1, z, back), p(s1, z, out), p(s0, z, out), tint)
    if ends[0]:
        m.quad(p(s0, z, back), p(s0, z, out), p(s0, z+h, out), p(s0, z+h, back), tint)
    if ends[1]:
        m.quad(p(s1, z, out), p(s1, z, back), p(s1, z+h, back), p(s1, z+h, out), tint)


def pier(face, s0, s1, z, top, tint, back=-.42, out=0):
    face.panel((s0+s1)/2, z, s1-s0, top-z, tint, out)
    m, p = face.model, face.pt
    if s0 > .01:
        m.quad(p(s0, z, back), p(s0, z, out), p(s0, top, out), p(s0, top, back), tint)
    if s1 < face.length-.01:
        m.quad(p(s1, z, out), p(s1, z, back), p(s1, top, back), p(s1, top, out), tint)


def piers(face, bays, width):
    ends = [0]+[c+k*width/2 for c in bays for k in (-1, 1)]+[face.length]
    return list(zip(ends[::2], ends[1::2]))


def facade(face, key, bays, width, z, floors, top, plain=(), quiet=False):
    """`plain` bays keep a full window on the top floor instead of the attic."""
    m = face.model
    face.panel(face.length/2, z, face.length, top-z, DARK, -.42)
    columns = piers(face, bays, width)
    for s0, s1 in columns:
        pier(face, s0, s1, z, top, CREAM)
    a, b = columns[0][1], columns[-1][0]
    attic = plain is not None
    for f in range(floors):
        base = z+f*STOREY
        crown = attic and f == floors-1
        if f:
            strip(face, a, b, base-(STOREY-OPEN), STOREY-OPEN, BAND, -.09, -.42)
            if m.detail and not quiet:
                face.panel((a+b)/2, base-.62, b-a, .34, RELIEF, -.07)
        for i, c in enumerate(bays):
            on, part = occupied(key, i, f)
            small = crown and i not in plain
            if small:
                strip(face, c-width/2, c+width/2, base+1.25, top-base-1.25, BAND, -.09)
                for t in (-1/6, 1/6):
                    face.panel(c+t*width, base, .34, 1.25, BAND, -.1)
            elif crown:
                strip(face, c-width/2, c+width/2, base+OPEN, top-base-OPEN, BAND, -.09)
            if on:
                w = width*(.27, .5, .98)[part]
                off = (-.36*width, .25*width, 0)[part]
                face.panel(c+off, base+.05, w, (1.15 if small else OPEN-.1),
                           warm(("a98d64", "8d7d62", "9b8155")[(i+f) % 3]), -.38)
    if m.detail:
        for c in bays:
            for t, w in ((-.25, .13), (0, .08), (.25, .13)):
                face.panel(c+t*width, z, w, top-z, FRAME, -.33)
        for f in range(floors):
            if not quiet:
                face.panel((a+b)/2, z+f*STOREY+1.28, b-a, .08, FRAME, -.32)
                # Small raised bosses mark each crossing of pier and floor band.
                for s0, s1 in columns:
                    s, r, h = (s0+s1)/2, .2, z+f*STOREY-.43
                    if f:
                        p = face.pt
                        m.quad(p(s, h-r, .05), p(s+r, h, .05), p(s, h+r, .05), p(s-r, h, .05), RELIEF)
        if not quiet:
            for s0, s1 in columns[1:-1]:
                face.panel((s0+s1)/2, z, .1, top-z, RELIEF, .03)


def bend(path, out, closed):
    """Push a wall line outward. Each corner keeps the clipped cornice edge."""
    n = len(path)
    points = []
    for i in range(n if closed else n-1):
        (ax, ay), (bx, by) = path[i], path[(i+1) % n]
        d = hypot(bx-ax, by-ay)
        u, v = (by-ay)/d*out, -(bx-ax)/d*out
        points += [(ax+u, ay+v), (bx+u, by+v)]
    return points


def cornice(m, path, profile, closed=False):
    if not m.detail:
        profile = [profile[0], profile[-3], profile[-2], profile[-1]]
    rings = [(bend(path, o, closed), z) for o, z in profile]
    for (low, z), (high, top) in zip(rings, rings[1:]):
        count = len(low) if closed else len(low)-1
        for i in range(count):
            j = (i+1) % len(low)
            a, b, c, d = low[i], low[j], high[j], high[i]
            if hypot(a[0]-b[0], a[1]-b[1]) < .02:
                m.tri((*a, z), (*c, top), (*d, top), CREAM)
            else:
                m.quad((*a, z), (*b, z), (*c, top), (*d, top), CREAM)
        if not closed:
            for k, order in ((0, 1), (-1, -1)):
                w = path[k]
                q = [(*w, z), (*low[k], z), (*high[k], top), (*w, top)]
                m.quad(*q[::order], CREAM)


def brackets(face, columns, z, h, reach):
    for s0, s1 in columns:
        for s in ((s0+s1)/2,) if s1-s0 < 1.6 else (s0+.45, s1-.45):
            p, w, m = face.pt, .2, face.model
            low, high = z, z+h
            m.quad(p(s-w, low, .02), p(s+w, low, .02), p(s+w, high, reach), p(s-w, high, reach), BAND)
            for t, order in ((-w, 1), (w, -1)):
                q = [p(s+t, low, .02), p(s+t, high, reach), p(s+t, high, .02)]
                m.tri(*q[::order], RELIEF)


def bridge(m, a, b, top):
    """Shallow arched tie across the mouth of a light court."""
    n = 6 if m.detail else 2
    face = m.wall(a, b)
    L = face.length

    def soffit(i):
        t = 2*i/n-1
        return top-.42-.85*t*t

    for i in range(n):
        s, e = L*i/n, L*(i+1)/n
        lo, hi, p = soffit(i), soffit(i+1), face.pt
        m.quad(p(s, lo, 0), p(e, hi, 0), p(e, top, 0), p(s, top, 0), CREAM)
        m.quad(p(e, hi, -.7), p(s, lo, -.7), p(s, top, -.7), p(e, top, -.7), CREAM)
        m.quad(p(s, lo, -.7), p(e, hi, -.7), p(e, hi, 0), p(s, lo, 0), BAND)
    m.quad(face.pt(0, top, 0), face.pt(L, top, 0), face.pt(L, top, -.7), face.pt(0, top, -.7), CREAM)


def street(m):
    """Granite base: shopfronts, tall upper windows, leaded band, plain frieze."""
    for j, face in enumerate(m.walls(OUTLINE)):
        L = face.length
        if j > 2:
            # Alley and party walls.
            face.panel(L/2, 0, L, SILL, GRANITE, 0)
            if j == 3 and m.detail:
                for c in (2.6, 7.1, 11.5, 23.2, 28.5, 33.8):
                    face.panel(c, 4.5, 2.6, 2.3, DARK, .03)
            continue
        bays, width = BAYS[j]
        face.panel(L/2, 0, L, 7.8, DARK, -.5)
        columns = piers(face, bays, width)
        for s0, s1 in columns:
            pier(face, s0, s1, 0, 7.8, GRANITE, -.5)
            if m.detail:
                s, w = (s0+s1)/2, min(s1-s0, 1.6)
                face.box(s, 6.95, w-.1, .34, .85, STONE, .1)
                face.box(s, 7.42, w+.1, .5, .2, STONE, .14)
                strip(face, s-w/2+.05, s+w/2-.05, 0, .5, STONE, .1, 0, (True, True))
                for z in (2.55, 5.35):
                    face.box(s, z, .22, .2, .6, warm("e8d9b4"), .13)
        for i, c in enumerate(bays):
            entrance = j == 0 and i == 2
            a, b = c-width/2, c+width/2
            strip(face, a, b, 3.35, 1.1, GRANITE, -.12, -.5)
            face.panel(c, 6.9, width, .9, glass("59676a"), -.4)
            if entrance:
                face.panel(c, 0, width, 3.35, BRONZE, -.34)
                for t in (-1.38, -.46, .46, 1.38):
                    face.panel(c+t, .35, .62, 1.95, warm("a5814a"), -.31)
                face.panel(c, 2.62, width-.4, .5, warm("a5814a"), -.31)
            else:
                shade = (i*2+j) % 3
                if shade != 1:
                    face.panel(c+(.2*width if shade else 0), .5, width*(.55 if shade else .94), 2.2,
                               warm("8f7a5a"), -.46)
                face.panel(c, 0, width, .5, STONE, -.3)
                if j == 0:
                    # Blank retractable awnings over the shops.
                    p = face.pt
                    m.quad(p(a, 2.75, .55), p(b, 2.75, .55), p(b, 3.35, -.1), p(a, 3.35, -.1), "2f3233")
                    face.panel(c, 2.55, width, .2, "2f3233", .55)
            if (i+j) % 2 == 0:
                face.panel(c, 4.5, width*.96, 2.35, warm("7d705a"), -.46)
            if m.detail:
                face.panel(c, 4.45, .1, 2.45, FRAME, -.38)
                face.panel(c, 6.84, width, .1, FRAME, -.36)
                for k in range(1, 6):
                    face.panel(c+width*(k/6-.5), 6.9, .06, .9, FRAME, -.37)
                if not entrance:
                    for t in (-.22, .22):
                        face.panel(c+t*width, 0, .1, 3.3, FRAME, -.28)
            m.light(*face.xy(c, 1.5), 3, 5.5, "ffcf94")
        if j == 0 and m.detail:
            # The name panel stays blank.
            strip(face, 9.6, 18, 7.98, .62, STONE, .36, .2, (True, True))
    # Frieze and ledge. Its top is the first terra-cotta sill.
    m.prism(OUTLINE, 7.8, SILL, STONE, cap=False)
    cornice(m, OUTLINE[:4], [(0, 7.8), (.2, 7.8), (.2, 8.6), (.45, 8.7), (.45, SILL), (0, SILL)])
    # Floors of the two light courts.
    m.cap([(-18.35, -3), (-10.85, -3), (-10.85, 3.2), (-18.35, 3.2)], SILL-.05, ROOF)
    m.cap([(-1.85, 11.4), (4.35, 11.4), (4.35, 16.5), (-1.85, 16.5)], SILL-.05, ROOF)


def block(m):
    faces = m.walls(WALLS)
    for j, (face, (bays, width)) in enumerate(zip(faces, BAYS)):
        facade(face, j, bays, width, SILL, 19, DECK, (1, 2, 3) if j == 0 else (), j in (4, 5, 6, 9, 10, 11))
    m.cap(WALLS, DECK, ROOF)
    shape = [(0, 70.6), (.4, 70.7), (.4, 71.05), (.85, 71.2), (.85, 71.55), (2.35, 71.8), (2.6, 72.05), (2.6, DECK), (0, DECK+.02)]
    runs = [[(1.65, -16.5)]+WALLS[1:5], WALLS[7:10], [WALLS[12], WALLS[0], (-11.35, -16.5)]]
    for run in runs:
        cornice(m, run, shape)
    for z in (22.27, 35.69, 49.11, 65.88):
        bridge(m, (4.35, 16.5), (-1.85, 16.5), z)
        bridge(m, (-18.35, 3.2), (-18.35, -3), z)
    if m.detail:
        for j in (0, 1, 2, 3, 7, 8, 12):
            columns = piers(faces[j], *BAYS[j])
            if j == 0:
                columns = [columns[0], columns[-1]]
            brackets(faces[j], columns, 70.2, 1.5, 2.1)
        # Light guard rail around the roof, just behind the cornice.
        for run in runs:
            path = bend(run, .1, False)
            for z in (73.05, 73.55):
                for a, b in zip(path, path[1:]):
                    if hypot(a[0]-b[0], a[1]-b[1]) > .3:
                        m.wire((*a, z), (*b, z), .035, metal("c9cac5"))
    roof(m)


def roof(m):
    def unit(x0, y0, x1, y1, h, tint, top=None, z=DECK):
        m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, h, tint, top=top, bottom=False)
    unit(-8.25, -2.88, -1.35, 11.35, 9.35, "e9e8e2", "b9bab5")
    unit(-13.3, 5.5, -8.3, 9.6, 3, PLANT)
    unit(-1.3, -2.85, 6.4, -1.2, 3.2, PLANT)
    unit(-1.3, -.4, 6.5, 4.4, 1.7, "aeb0ac")
    unit(6.6, -2.8, 14.6, -.6, 2.55, "6f665b", "9d9689")
    unit(8.7, 2.6, 13.7, 5.2, 2.3, "e4e4de")
    unit(10.6, 6.7, 17, 10.4, 1.2, "eceae4")
    unit(12.9, 11.2, 16.8, 15, 1.2, "eceae4")
    if m.detail:
        # Penthouse windows on its north side, terrace paving and small vents.
        face = m.wall((-8.25, 11.35), (-8.25, -2.88))
        for s in (4, 5.4, 6.8, 9.4, 10.8, 12.2):
            face.panel(s, 76.6, .8, 1.9, DARK, .04)
        m.cap([(3.75, -16.2), (8.4, -16.2), (15.8, -3), (3.75, -3)], DECK+.04, "a5927a")
        for x, y in ((6.2, -14), (8.2, -11.2), (6.1, -8.8), (9.4, -7.4), (12, -4.8)):
            unit(x-.55, y-.55, x+.55, y+.55, .75, "8a6d4f")
        for x, y, w, h in ((-15.5, 6.8, 1.6, 1.5), (-11, 11.8, 2.1, 2.2), (-15.1, 13.2, 1.8, 2.4),
                           (1.8, 6.5, 1.5, 1), (6.3, 7.4, 1.8, 1.3), (6.2, 12.6, 1.4, .9)):
            unit(x-w/2, y-w/2, x+w/2, y+w/2, h, PLANT)


def shaft(m):
    faces = m.walls(TOWER)
    for j, (face, (bays, width)) in enumerate(zip(faces, HIGH)):
        facade(face, 20+j, bays, width, DECK+.05, 12, 112.05, None)
    m.prism(TOWER, 112.05, 112.4, CREAM, cap=False)
    cornice(m, TOWER, [(0, 112.35), (.35, 112.45), (.35, 113), (.75, 113.15), (.75, 113.5),
                       (1.85, 114), (2.15, 114.35), (2.15, 114.95), (0, 114.97)], True)
    if m.detail:
        for j, face in enumerate(faces):
            brackets(face, piers(face, *HIGH[j]), 112.45, 1.5, 1.7)
    # Observation storey, open behind a tall guard rail.
    for j, (face, (bays, width)) in enumerate(zip(faces, HIGH)):
        L = face.length
        face.panel(L/2, 114.95, L, 2.7, CREAM, .02)
        for i, c in enumerate(bays):
            w = width-.5
            face.panel(c, 115.25, w, 1.75, DARK, .05)
            if (i+j) % 2:
                face.panel(c+.2*w, 115.3, w*.5, 1.6, warm("a98d64"), .07)
            if m.detail:
                for t in (-.17, .17):
                    face.panel(c+t*w, 115.25, .13, 1.75, FRAME, .09)
        if m.detail:
            n = 6 if L > 15 else 5
            for z in (116.0, 117.05, 117.6):
                m.wire(face.pt(-1.15, z, 1.15), face.pt(L+1.15, z, 1.15), .035, metal("c9cac5"))
            for i in range(n+1):
                s = -1.15+(L+2.3)*i/n
                m.wire(face.pt(s, 114.95, 1.15), face.pt(s, 117.6, 1.15), .045, metal("c9cac5"))
    ledge = [(CX+a*9.2, CY+b*7.55) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    m.prism(ledge, 117.6, 118, CREAM, bottom=True)


def crown(m):
    def ring(x, y):
        return [(CX+a*x, CY+b*y) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    low, high, z0, z1 = ring(8.65, 6.9), ring(1.3, 1.25), 118, 136.2
    m.prism(low, z0, z1, TILE, roof=high)
    if m.detail:
        for a, b in zip(low, high):
            m.beam((*a, z0), (*b, z1), .13, CREAM, 4)
    # Pointed openings, three then two then one on every slope.
    for face, (half, tip) in zip(m.walls(low), ((6.9, 1.25), (8.65, 1.3), (6.9, 1.25), (8.65, 1.3))):
        lean = (half-tip)/(z1-z0)
        for count, z in ((3, 120.9), (2, 124.6), (1, 128.3)):
            for i in range(count):
                s = face.length/2+(i-(count-1)/2)*2.35
                back = -(z-z0)*lean
                w, h, out = .5, 1.65, back+.12
                p = face.pt
                def rear(t):
                    return -(z+t-z0)*lean
                m.tri(p(s-w, z, out), p(s+w, z, out), p(s, z+h, out), DARK)
                m.quad(p(s-w, z, out), p(s, z+h, out), p(s, z+h, rear(h)-.03), p(s-w, z, back-.03), TILE)
                m.quad(p(s, z+h, out), p(s+w, z, out), p(s+w, z, back-.03), p(s, z+h, rear(h)-.03), TILE)
                if m.detail:
                    for a, b in ((-w-.12, 0), (0, w+.12)):
                        t0, t1 = (0, h+.18) if a < 0 else (h+.18, 0)
                        m.beam(p(s+a, z+t0, out+.02), p(s+b, z+t1, out+.02), .09, CREAM, 4)
    n = 8
    m.lathe(CX, CY, [(1.35, 136.1), (1.15, 136.8), (1.5, 137.5), (1.5, 137.95), (.85, 138.15), (.8, 138.7)], CREAM, n)
    # The glass ball that shows blue after dark, in its metal frame.
    m.ellipsoid(CX, CY, 139.65, 1.08, 1.08, 1.03, lit("5a7ea6"), n, 6 if m.detail else 4)
    if m.detail:
        for i in range(n):
            a = tau*i/n
            arc = [(CX+1.14*cos(a)*sin(t*tau/12), CY+1.14*sin(a)*sin(t*tau/12), 139.65-1.09*cos(t*tau/12)) for t in range(1, 6)]
            for p, q in zip(arc, arc[1:]):
                m.wire(p, q, .05, metal("4a5450"))
    m.beam((CX, CY, 140.6), (CX, CY, 147.5), .1, metal("d8d9d5"), 4, .06)


def build(m):
    street(m)
    block(m)
    shaft(m)
    crown(m)
    m.light(*m.wall((-18.35, -16.5), (8.65, -16.5)).xy(13.8, 2.2), 3.1, 8, "ffd29a")
