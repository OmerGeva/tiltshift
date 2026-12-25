"""Miami Tower, Miami: three quarter-round tiers above a banded garage base."""
from math import cos, sin, pi, radians, hypot
from art import circle, curtain, floodlit, glass, glow, metal, rectangle, warm, water

PLACE = dict(name="Miami Tower", at=[-80.19139184, 25.77217468], angle=1.89,
             group="attraction", view=[0, 0, 86, 17.5, 60, -36], detail=52,
             replace=[[(-37.4, -37.4), (37.4, -37.4), (37.4, 37.4), (-19.06, 37.4), (-37.4, 19.06)]],
             lot=dict(ground=[-37.8, -37.8, 37.8, 37.8], surface="plaza"))

# The plan is symmetric about the northwest to southeast diagonal.
E = 37.4                      # half width of the block
CUT = 19.06                   # where the northwest corner is sliced off
CX, CY = -34.7, 34.7          # shared centre of the curved faces
TIERS = [(49.2, 72.0), (44.7, 114.0), (40.1, 171.0), (35.6, 178.75)]
TERRACE, LOBBY = 36.45, 42.2
FLOOR = 3.8

WHITE = metal("e3e6e6")
TRIM = metal("c3cacd")
GLASS = glass("3d5a6b")
DEEP = glass("2b3f4c")
LOUVER = metal("a9aba8")
SLOT = glass("37444b")
ROOF = "d9dad4"
DECK = "d8d2c4"
DARK = "2e3438"
STEEL = metal("9aa2a6")
WASH = floodlit("37799a")
ROOM = warm("8d8570")
# From afar a storey is barely two pixels tall. Closer tones keep it from
# breaking into moire, with the same average brightness as the near view.
FAR_GLASS, FAR_WHITE = metal("72858f"), metal("b3bdc1")
FAR_WASH = floodlit("2f6885")
FAR_SLOT, FAR_LOUVER = metal("727a7b"), metal("969a98")


def reach(r):
    """East end of a tier along the north face."""
    return CX + (r*r - (E-CY)**2)**.5


def curve(r):
    x = reach(r)
    turns = [radians(-87+12*i) for i in range(8)]
    return [(-E, -x)] + [(CX+r*cos(t), CY+r*sin(t)) for t in turns] + [(x, E)]


def slots(x, back):
    """The folded recess beside each tier, on the west and north faces."""
    west = [(-E, -x), (-E+back, -x), (-E, -x-back)]
    north = [(-b, -a) for a, b in west[::-1]]
    return west, north


def tier(i):
    r = TIERS[i][0]
    if i == 3:
        return [(-E, CUT)] + curve(r) + [(-CUT, E)]
    west, north = slots(reach(TIERS[i+1][0]), 3.1)
    return [(-E, CUT)] + west + curve(r) + north + [(-CUT, E)]


def base():
    west, north = slots(reach(TIERS[0][0]), 3.3)
    return [(-E, CUT)] + west + [(-E, -E), (E, -E), (E, E)] + north + [(-CUT, E)]


def grow(ring, d):
    """Offset a counterclockwise ring outward with mitred corners."""
    out = []
    for i, p in enumerate(ring):
        a, b = ring[i-1], ring[(i+1) % len(ring)]
        n = []
        for (x, y), (u, v) in ((a, p), (p, b)):
            k = hypot(u-x, v-y)
            n.append(((v-y)/k, (x-u)/k))
        k = 1+n[0][0]*n[1][0]+n[0][1]*n[1][1]
        k = max(k, .5)
        out.append((p[0]+d*(n[0][0]+n[1][0])/k, p[1]+d*(n[0][1]+n[1][1])/k))
    return out


def strip(m, ring, n, z, top, tint):
    """Faces for the edges that start at the listed vertices."""
    for i in n:
        a, b = ring[i], ring[(i+1) % len(ring)]
        m.quad((*a, z), (*b, z), (*b, top), (*a, top), tint)


def band(m, ring, n, z, h, tint, lip=.16):
    """A spandrel. Up close it stands proud of the glass and casts a line."""
    if not m.detail:
        return strip(m, ring, n, z, z+h, tint)
    out = grow(ring, lip)
    strip(m, out, n, z, z+h, tint)
    for i in n:
        j = (i+1) % len(ring)
        m.quad((*ring[j], z), (*out[j], z), (*out[i], z), (*ring[i], z), TRIM)
        m.quad((*out[i], z+h), (*out[j], z+h), (*ring[j], z+h), (*ring[i], z+h), TRIM)


def floors(m, ring, z, top, pick, round_faces):
    """White spandrels and ribbon windows, one pair for each storey."""
    count = round((top-z)/FLOOR)
    if not m.detail:
        # The folds are only 4 m wide. One tone carries them from afar.
        folds = [i for i in pick if hypot(ring[i][0]-ring[(i+1) % len(ring)][0],
                                          ring[i][1]-ring[(i+1) % len(ring)][1]) < 5]
        strip(m, ring, folds, z, top, metal("7d8d96"))
        pick = [i for i in pick if i not in folds]
    pitch = (top-z)/count
    flat = [i for i in pick if i not in round_faces]
    curved = [i for i in pick if i in round_faces]
    if m.detail:
        strip(m, ring, pick, z, top, GLASS)
    for f in range(count):
        q = z+f*pitch
        if not m.detail:
            strip(m, ring, pick, q, q+pitch*.55, FAR_GLASS)
        band(m, ring, flat, q+pitch*.55, pitch*.45, WHITE if m.detail else FAR_WHITE)
        # The architectural floodlights wash the curved face.
        band(m, ring, curved, q+pitch*.55, pitch*.45, WASH if m.detail else FAR_WASH)
        for i in pick:
            a, b = ring[i], ring[(i+1) % len(ring)]
            face = m.wall(a, b)
            if face.length < 6:
                continue
            bays = int(face.length/3.1)
            w = face.length/bays
            for k in range(bays):
                if (i*31+f*17+k*23+f*k*7+int(z)) % 41 < 3:
                    face.panel((k+.5)*w, q+.18, w*.78, pitch*.55-.36, ROOM, .06)
    if m.detail:
        for i in pick:
            face = m.wall(ring[i], ring[(i+1) % len(ring)])
            if face.length > 6:
                bays = int(face.length/3.1)
                for k in range(1, bays):
                    face.panel(k*face.length/bays, z, .11, top-z, TRIM, .09)


def tower(m):
    # Shaft below the sky lobby roof: only its west, chamfer and north faces show.
    ring = base()
    n = len(ring)
    floors(m, ring, 4.2, LOBBY, [0, 1, n-3, n-2, n-1], [])
    strip(m, ring, [0, 1, n-3, n-2, n-1], 0, 4.2, DEEP)
    low = LOBBY
    for i, (r, top) in enumerate(TIERS):
        ring = tier(i)
        n = len(ring)
        first = 1 if i == 3 else 4
        curved = range(first, first+9)
        floors(m, ring, low, top, range(n), curved)
        # Each setback is a narrow ledge behind a white parapet.
        inner = grow(ring, -.45)
        lip = .55
        m.sides(ring, top, ring, top+lip, WHITE)
        m.cap(ring, top+lip, WHITE, holes=[inner[::-1]])
        m.sides(inner[::-1], top, inner[::-1], top+lip, TRIM)
        if i < 3:
            m.cap(inner, top, ROOF)
        low = top
    return grow(tier(3), -.45)


def garage(m):
    ring = base()
    n = len(ring)
    pick = [2, 3, 4, 5, 6, 7]
    pitch = TERRACE/13
    # The elevated rail line threads the southeast and southwest corners.
    ports = {3: (9.9, 5.4), 4: (59.0, 19.0), 5: (6.9, 5.4)}
    for f in range(13):
        z = f*pitch
        for i in pick:
            a, b = ring[i], ring[(i+1) % n]
            wall = m.wall(a, b)
            spans = [(0, wall.length)]
            if f in (5, 6) and i in ports:
                s, w = ports[i]
                spans = [(0, s-w/2), (s+w/2, wall.length)]
            for u, v in spans:
                g = .36*pitch
                m.quad(wall.pt(u, z), wall.pt(v, z), wall.pt(v, z+g), wall.pt(u, z+g), SLOT if m.detail else FAR_SLOT)
                out = .13 if m.detail else 0
                m.quad(wall.pt(u, z+g, out), wall.pt(v, z+g, out),
                       wall.pt(v, z+pitch, out), wall.pt(u, z+pitch, out),
                       LOUVER if m.detail else FAR_LOUVER)
                if m.detail:
                    m.quad(wall.pt(u, z+pitch), wall.pt(u, z+pitch, out),
                           wall.pt(v, z+pitch, out), wall.pt(v, z+pitch), WHITE)
                    m.quad(wall.pt(u, z+pitch-.2, out+.04), wall.pt(v, z+pitch-.2, out+.04),
                           wall.pt(v, z+pitch, out+.04), wall.pt(u, z+pitch, out+.04), WHITE)
                    if v-u > 6:
                        for k in range(1, int((v-u)/6.2)):
                            wall.panel(u+k*(v-u)/int((v-u)/6.2), z+g, .12, pitch-g, SLOT, out+.02)
            # A few lit office slots on the south and east sides.
            if i in (4, 5) and f > 6:
                for k in range(22):
                    if (f*13+k*19+i*7) % 29 < 2:
                        wall.panel((k+.5)*wall.length/22, z+.12, 2.3, .36*pitch-.24, ROOM, .05)
    for i, (s, w) in ports.items():
        wall = m.wall(ring[i], ring[i+1])
        z, h, d = 5*pitch, 2*pitch, 5
        m.quad(wall.pt(s-w/2, z, -d), wall.pt(s+w/2, z, -d), wall.pt(s+w/2, z+h, -d), wall.pt(s-w/2, z+h, -d), DARK)
        m.quad(wall.pt(s-w/2, z), wall.pt(s+w/2, z), wall.pt(s+w/2, z, -d), wall.pt(s-w/2, z, -d), "777a78")
        m.quad(wall.pt(s-w/2, z+h, -d), wall.pt(s+w/2, z+h, -d), wall.pt(s+w/2, z+h), wall.pt(s-w/2, z+h), DARK)
        for q, a, b in ((s-w/2, 0, -d), (s+w/2, -d, 0)):
            m.quad(wall.pt(q, z, a), wall.pt(q, z, b), wall.pt(q, z+h, b), wall.pt(q, z+h, a), LOUVER)
        m.light(*wall.xy(s, -2), z+3.4, 7, "ffd9a0")


# The sky lobby fills the wedge between the curved face and this glass wall.
WEDGE = (-E, -23.5), (E, 12.9)
POOL = [(-5.5, -10.7), (4.2, -3.6), (18, 3.1), (22.5, -2.3), (24, -9), (22.5, -16.1), (18.8, -21.1),
        (11.8, -23.6), (14.6, -16.5), (11.3, -11.9), (2.1, -13.6), (.5, -16.5), (-3.7, -16.1)]
GREEN = [(-25, -35), (8, -35.4), (11, -29), (11.4, -24), (14.2, -16.6), (11.2, -12.2), (2.1, -13.9),
         (.2, -17.2), (-9, -19.5), (-20, -25)]


def lobby(m):
    west, north = slots(reach(TIERS[0][0]), 3.3)
    arc = curve(TIERS[0][0])
    ring = [*WEDGE, (E, E), *north[:2]] + arc[::-1] + [west[1], west[2]]
    m.cap(ring, LOBBY, ROOF)
    a, b = WEDGE
    glazing = m.wall(a, b)
    glazing.panel(glazing.length/2, TERRACE, glazing.length, 4.75, curtain("5d8a90"), 0)
    glazing.panel(glazing.length/2, TERRACE+4.75, glazing.length, LOBBY-TERRACE-4.15, WHITE, 0)
    outer = [a, b, (E, E), north[0], north[1]], [west[1], west[2], a]
    for path in outer:
        for p, q in zip(path, path[1:]):
            if (p, q) == (a, b):
                continue
            wall = m.wall(p, q)
            s, w = wall.length/2, wall.length
            wall.panel(s, TERRACE, w, .7, WHITE, 0)
            wall.panel(s, TERRACE+.7, w, 1.45, GLASS, 0)
            wall.panel(s, TERRACE+2.15, w, 1.4, LOUVER, 0)
            wall.panel(s, TERRACE+3.55, w, 1.2, GLASS, 0)
            wall.panel(s, TERRACE+4.75, w, LOBBY-TERRACE-4.15, WHITE, 0)
    if m.detail:
        for k in range(1, 27):
            glazing.panel(k*glazing.length/27, TERRACE, .13, 4.75, TRIM, .05)
        glazing.panel(glazing.length/2, TERRACE+2.3, glazing.length, .13, TRIM, .06)
        m.box(19.4, 19.7, LOBBY, 2.5, 4.6, 1.5, STEEL)


def terrace(m):
    a, b = WEDGE
    m.cap([(-E, -E), (E, -E), b, a], TERRACE, DECK)
    for x, y, w, d in ((0, -E+.2, 2*E, .4), (E-.2, (b[1]-E)/2, .4, b[1]+E-.8), (-E+.2, (a[1]-E)/2, .4, a[1]+E-.8)):
        m.box(x, y, TERRACE, w, d, .95, WHITE, bottom=False)
    m.cap(POOL, TERRACE+.09, water("45bccb"))
    m.cap(GREEN, TERRACE+.14, "5b7448")
    # Grove, palms and the clipped hedge at the east wall.
    grove = [(-20, -31, 9.8), (-13, -26, 10.4), (-11.5, -33, 11), (-5, -28, 12.4), (-3, -33.5, 11.4),
             (2, -25, 11.2), (5, -30.5, 10.7), (7.5, -21, 8.7)]
    for x, y, h in grove:
        m.tree(x, y, TERRACE+.1, h, "oak")
    for x, y, h in ((-21.7, -18.6, 10.6), (-16.4, -18.7, 10.6), (-8.2, -18.2, 10.2), (13.2, -16.3, 8.7), (14.8, -20.6, 7.6),
                    (17, -14.6, 9), (11.6, -27.5, 8.8), (-30, -34.3, 5.6)):
        m.tree(x, y, TERRACE+.1, h, "palm")
    hedge = 10 if m.detail else 5
    for k in range(hedge):
        m.tree(35, -26.5+(k+.5)*34/hedge, TERRACE+.1, 5.2+(k*7 % 5)*.22, "")
    for y in (-8.2, -13.3, -18.4, -24.2):
        # Four shade sails face the pool.
        m.quad((32.6, y-2.2, 38.9), (32.6, y+2.2, 39.8), (26.8, y+1.7, 38.9), (27.2, y-1.4, 39.5), "f1eee4")
        m.quad((27.2, y-1.4, 39.47), (26.8, y+1.7, 38.87), (32.6, y+2.2, 39.77), (32.6, y-2.2, 38.87), "d8d3c7")
        if m.detail:
            for x, t in ((32.6, y-2.2), (32.6, y+2.2), (26.8, y+1.7), (27.2, y-1.4)):
                m.beam((x, t, TERRACE), (x, t, 39.2), .06, STEEL, 4)
    if m.detail:
        for x in (15.2, 19.8, 24.5, 29, 32):
            m.box(x, -35.4, TERRACE, 1.5, 1.2, .7, WHITE, bottom=False)
            m.column(x, -35.4, TERRACE+.7, .7, 1, "617b4c", 6, .35)
        for x, y in ((26.2, -.5), (26.2, -4.4), (25.8, -27.5), (18.5, -28.7)):
            m.box(x, y, TERRACE, 2, .75, .4, "eee9dc", bottom=False)
    for x, y in ((-28, -27), (-2, -7.8), (20, 6), (26, -20)):
        m.light(x, y, TERRACE+1.6, 7.5, "ffcf94")
    m.light(10, -8, TERRACE+.5, 9, "58c9d8")


def roof(m, inner):
    z = TIERS[3][1]
    t = pi/4
    # Three open equipment wells run along the sliced corner.
    wells = [rectangle(-28.6, 19.8, 4.3, 6.2, t), rectangle(-25.5, 23.5, 3.6, 6.3, t), rectangle(-20.7, 29.2, 3.4, 4.8, t)]
    m.cap(inner, z, ROOF, holes=[w[::-1] for w in wells])
    for w in wells:
        m.sides(w[::-1], z-4.2, w[::-1], z, STEEL)
        m.cap(w, z-4.2, DARK)
    if m.detail:
        for x, y in ((-29.6, 20.8), (-27.6, 18.8), (-26.3, 24.3), (-24.7, 22.7)):
            m.column(x, y, z-4.2, 1.15, 1.7, STEEL, 12, cap=DARK)
    # Round helicopter platform on its drum, with stair heads at either side.
    px, py = -17.4, 17.8
    m.column(px, py, z, 5.7, 3.9, TRIM, 20, cap=False)
    pad = circle(px, py, 7.7, 28)
    m.prism(pad, z+3.9, 183.4, WHITE, cap="c9cbc5", bottom=True)
    for x, y in ((-10.1, 24.2), (-24.2, 10.1)):
        m.box(x, y, z, 3.8, 2.2, 2.7, WHITE, t, ROOF)
    m.column(-31.5, 10.3, z, 1.4, 2.2, STEEL, 12)
    if m.detail:
        for k in range(14):
            a = 2*pi*k/14
            m.beam((px+7.6*cos(a), py+7.6*sin(a), 183.2), (px+8.7*cos(a), py+8.7*sin(a), 183.5), .07, STEEL, 4)
        m.rail([(*p, 183.5) for p in circle(px, py, 8.7, 28)], .06, STEEL, 4, True)
        for x, y in ((-14.5, 33), (-5.6, 32), (-31, 5)):
            m.box(x, y, z, 1.7, 1.1, .9, STEEL, t)
    # Slender mast with two crossarms at the pad's edge.
    x, y = -10.7, 13.8
    m.column(x, y, z, .2, 10.75, STEEL, 6, .13)
    for q in (186.4, 189.3):
        for a in (.55, .55+pi/2):
            m.beam((x-2.7*cos(a), y-2.7*sin(a), q), (x+2.7*cos(a), y+2.7*sin(a), q), .11, STEEL, 4)
    m.column(x, y, 189.5, .3, .35, glow("ff4b38"), 8)


def build(m):
    # Paving stops at the block. The live map supplies the streets.
    m.cap([(-37.8, -37.8), (37.8, -37.8), (37.8, 37.8), (-37.8, 37.8)], .06, "b9b4a8")
    garage(m)
    lobby(m)
    terrace(m)
    roof(m, tower(m))
    for x, y in ((-31, 31), (-8, 37.7), (-37.7, 6)):
        m.light(x, y, 4, 9, "ffd9a0")
