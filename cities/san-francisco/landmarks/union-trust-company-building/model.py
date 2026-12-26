"""Union Trust Company Building, 744 Market Street at Grant Avenue.

East and north metres from the survey point. Heights are above a 13.5 m street
datum. Both street fronts share one coordinate system: s runs along the front
with the street on the right, q is the distance behind the cornice edge.
See source.json for measurements and estimates.
"""
from math import atan2, cos, sin, pi, radians, hypot
from art import ashlar, brass, glass, lit, metal, warm, window

SITE = [(-7.1, -18.8), (-5.8, -19.5), (4.5, -17.7), (6.5, -16.7), (8.6, -15.1), (15.3, -8.6),
        (14.9, -7.9), (4.4, 16.7), (2.9, 19.8), (-12.8, 17.4)]
PLACE = dict(name="Union Trust Company Building", at=[-122.4046803, 37.7871201], angle=0,
             group="building", order=65, view=[1, -7, 8, 20.05, 45, -10],
             detail=58, replace=[SITE])

STONE, PALE, SHADE, DEEP = ashlar("cbc6bc"), "d8d3c8", "b9b3a8", "a09a90"
IRON, SIGN, BRONZE = "2c3535", "272d36", brass("9a7c4a")
PANE, ROOF, CURB = glass("4b5b64"), "8f9698", "aeb4b4"
ROOM, DUSK = window("8b8069"), window("65675f")

# Market Street: an arc with straight ends, symmetrical about AXIS.
CENTRE, R, AXIS, HALF = (-1.36, -3.2), 16.26, radians(-62.5), radians(22)
FACE = 1.15                     # frieze plane behind the cornice edge
BEND = (R-FACE)*HALF
# Grant Avenue: a straight front, s = 0 at its middle bay.
MID, ALONG = (-10.16, -1.2), (.160, -.987)
WALL, PANES = 1.75, 2.12
NORTH, EAST = -18.3, 12.6
COLS = {"market": (-11.4, -3.75, 3.75, 11.4),
        "grant": (-16.65, -9.98, -3.32, 3.32, 9.98, 16.65)}
BAYS = {"market": (-7.58, 0, 7.58), "grant": (-13.3, -6.65, 0, 6.65, 13.3)}
TOP, DECK = 17.3, 19.0


def at(face, s, q):
    if face == "grant":
        return (MID[0]+ALONG[0]*s+.987*q, MID[1]+ALONG[1]*s+.160*q)
    a = AXIS+max(-BEND, min(BEND, s))/(R-FACE)
    over = s-max(-BEND, min(BEND, s))
    return (CENTRE[0]+(R-q)*cos(a)-over*sin(a), CENTRE[1]+(R-q)*sin(a)+over*cos(a))


def corner(q):
    """Where the two fronts meet, as an s on each of them."""
    p, u = at("grant", 0, q), ALONG
    c = at("market", -BEND, q)
    d = at("market", -BEND-1, q)
    v = (d[0]-c[0], d[1]-c[1])
    det = -u[0]*v[1]+u[1]*v[0]
    w = (c[0]-p[0], c[1]-p[1])
    return (w[1]*v[0]-w[0]*v[1])/det, -BEND-(u[0]*w[1]-u[1]*w[0])/det


def street(q, n):
    mark = corner(q)
    return ([at("grant", NORTH, q), at("grant", mark[0], q)]
            + [at("market", -BEND+2*BEND*i/n, q) for i in range(n+1)]
            + [at("market", EAST, q)])


def sweep(m, profile, tint, n, ends=0):
    """Carry a moulding along both fronts, optionally closing its ends back to q."""
    rows = [(street(q, n), z) for q, z in profile]
    for (a, z0), (b, z1) in zip(rows, rows[1:]):
        for i in range(len(a)-1):
            m.quad((*a[i], z0), (*a[i+1], z0), (*b[i+1], z1), (*b[i], z1), tint)
        if ends and z1 != z0:
            e = street(ends, n)
            m.quad((*e[0], z0), (*a[0], z0), (*b[0], z1), (*e[0], z1), tint)
            m.quad((*a[-1], z0), (*e[-1], z0), (*e[-1], z1), (*b[-1], z1), tint)


def stops(face, a, b, m):
    """Break a span wherever the Market front curves."""
    if face == "grant" or b <= -BEND or a >= BEND:
        return [a, b]
    lo, hi = max(a, -BEND), min(b, BEND)
    n = max(1, round((hi-lo)/(1.0 if m.detail else 2.0)))
    out = [lo+(hi-lo)*i/n for i in range(n+1)]
    return ([a] if a < lo-.01 else [])+out+([b] if b > hi+.01 else [])


def patch(m, face, a, b, z0, z1, q, tint):
    s = stops(face, a, b, m)
    for u, v in zip(s, s[1:]):
        m.quad((*at(face, u, q), z0), (*at(face, v, q), z0),
               (*at(face, v, q), z1), (*at(face, u, q), z1), tint)


def block(m, face, a, b, z0, z1, out, back, tint, under=True):
    """A box that follows the front."""
    patch(m, face, a, b, z0, z1, out, tint)
    s = stops(face, a, b, m)
    for u, v in zip(s, s[1:]):
        p, q, r, t = (at(face, u, out), at(face, v, out), at(face, v, back), at(face, u, back))
        m.quad((*p, z1), (*q, z1), (*r, z1), (*t, z1), tint)
        if under:
            m.quad((*t, z0), (*r, z0), (*q, z0), (*p, z0), tint)
    for u, v, w in ((a, back, out), (b, out, back)):
        m.quad((*at(face, u, v), z0), (*at(face, u, w), z0),
               (*at(face, u, w), z1), (*at(face, u, v), z1), tint)


def oval(m, face, s, z, w, h, q, tint, n, a0=0, a1=2*pi):
    mid = (*at(face, s, q), z)
    ring = [(*at(face, s+w*cos(a0+(a1-a0)*i/n), q), z+h*sin(a0+(a1-a0)*i/n)) for i in range(n+1)]
    for a, b in zip(ring, ring[1:]):
        m.tri(mid, a, b, tint)


def opening(m, face, s, w, z0, z1, q=PANES):
    """Reveals of a hole in the wall."""
    a, b = s-w/2, s+w/2
    for u, v, t in ((a, WALL, q), (b, q, WALL)):
        m.quad((*at(face, u, v), z0), (*at(face, u, t), z0),
               (*at(face, u, t), z1), (*at(face, u, v), z1), SHADE)
    for z, v, t in ((z0, WALL, q), (z1, q, WALL)):
        m.quad((*at(face, a, v), z), (*at(face, b, v), z),
               (*at(face, b, t), z), (*at(face, a, t), z), SHADE)


def holes(face, s):
    if s == 0:
        return 3.7, ((-1, 5.7), (7.9, 11.4))
    return 2.7, ((2.2, 5.0), (7.0, 11.3))


def light(face, s, row, part):
    """The same occupied rooms at both levels of detail."""
    k = round(s/6.6)
    rooms = {("market", -1, 1): (1, 2), ("market", 0, 1): (2,), ("grant", -1, 0): (0, 1),
             ("grant", 1, 1): (1,), ("grant", 2, 0): (2,), ("market", 1, 0): (0,)}
    if part in rooms.get((face, k, row), ()):
        return ROOM if (part+k) % 2 else DUSK
    return PANE


def glazing(m, face, s, w, z0, z1, row):
    q = PANES
    patch(m, face, s-w/2, s+w/2, z0, z1, q, IRON)
    if row == 0:
        cut = (-w/2+.12, -w*.24, w*.24, w/2-.12)
        for i in range(3):
            patch(m, face, s+cut[i]+.05, s+cut[i+1]-.05, z0+.12, z1-.12, q-.04, light(face, s, 0, i))
        return
    spring = z1-w/2-.05
    cut = (-w/2+.12, -w*.26, w*.26, w/2-.12)
    for i in range(3):
        patch(m, face, s+cut[i]+.05, s+cut[i+1]-.05, z0+.12, spring-.4, q-.04, light(face, s, 1, i))
    r = w/2-.14
    n = 5
    for i in range(n):                      # the fanlight
        a, b = pi*i/n+.06, pi*(i+1)/n-.06
        t = PANE if light(face, s, 1, 1) is PANE else DUSK
        def p(rad, ang):
            return (*at(face, s+rad*cos(ang), q-.04), spring+rad*sin(ang))
        c = (a+b)/2
        m.quad(p(r*.52, a), p(r, a), p(r, c), p(r*.52, c), t)
        m.quad(p(r*.52, c), p(r, c), p(r, b), p(r*.52, b), t)
    oval(m, face, s, spring, r*.44, r*.44, q-.04, PANE, 6 if m.detail else 4, 0, pi)


def wall(m, face):
    first, last = (NORTH, corner(WALL)[0]) if face == "grant" else (corner(WALL)[1], EAST)
    s = first
    for c in BAYS[face]:
        w, gaps = holes(face, c)
        patch(m, face, s, c-w/2, -1, 14.2, WALL, STONE)
        z = -1
        for a, b in gaps:
            if a > z:
                patch(m, face, c-w/2, c+w/2, z, a, WALL, STONE)
            opening(m, face, c, w, a, b)
            z = b
        patch(m, face, c-w/2, c+w/2, z, 14.2, WALL, STONE)
        s = c+w/2
    patch(m, face, s, last, -1, 14.2, WALL, STONE)


def surround(m, face, c, w, z0, z1):
    """Upper window architrave, keystone and hood."""
    e = w/2
    for a, b in ((c-e-.7, c-e), (c+e, c+e+.7)):
        block(m, face, a, b, z0, z1+.65, WALL-.2, WALL, PALE, False)
    block(m, face, c-e, c+e, z1, z1+.65, WALL-.2, WALL, PALE)
    block(m, face, c-e-.55, c+e+.55, z1+1.12, z1+1.42, WALL-.5, WALL, PALE)
    if m.detail:
        block(m, face, c-.26, c+.26, z1-.02, z1+1.12, WALL-.42, WALL-.2, PALE)
        for a, b in ((c-e-.82, c-e-.7), (c+e+.7, c+e+.82)):
            block(m, face, a, b, z0, z1+.78, WALL-.3, WALL, SHADE, False)
        for d in (-1, 1):
            oval(m, face, c+d*(e+.35), z1+1.27, .26, .26, WALL-.53, SHADE, 8)


def bay(m, face, c):
    w, gaps = holes(face, c)
    if c:
        glazing(m, face, c, w, *gaps[0], 0)
        glazing(m, face, c, w, *gaps[1], 1)
        surround(m, face, c, w, *gaps[1])
        block(m, face, c-2.2, c+2.2, 5.95, 6.2, 1.0, WALL, PALE)
        block(m, face, c-2.1, c+2.1, 6.2, 6.95, 1.1, 1.3, PALE, False)
        for d in (-1, 1):
            block(m, face, c+d*1.85-.17, c+d*1.85+.17, 5.0, 5.95, 1.25, WALL, SHADE)
        if m.detail:
            for i in range(6):
                oval(m, face, c+(i-2.5)*.62, 6.55, .21, .16, 1.07, DEEP, 8)
            for a, b in ((c-w/2-.4, c-w/2), (c+w/2, c+w/2+.4)):
                block(m, face, a, b, 2.1, 5.35, WALL-.14, WALL, PALE, False)
            block(m, face, c-w/2, c+w/2, 5.0, 5.35, WALL-.14, WALL, PALE)
            # Iron guard in front of the basement area.
            for z in (.25, 1.3):
                block(m, face, c-2.2, c+2.2, z, z+.07, .98, 1.04, IRON)
            for i in range(12):
                s = c-2.2+4.4*i/11
                big = i in (0, 11)
                m.box(*at(face, s, 1.01), -.4, .13 if big else .06, .13 if big else .06,
                      2.05 if big else 1.85, IRON, bottom=False)
        return
    # Entrance bay with a raised stone surround.
    e = w/2
    for a, b in ((c-2.95, c-e), (c+e, c+2.95)):
        block(m, face, a, b, -1, 5.7, .75, WALL, PALE, False)
    block(m, face, c-2.95, c+2.95, 5.7, 6.45, .75, WALL, PALE)
    block(m, face, c-3.3, c+3.3, 6.45, 7.0, .3, WALL, PALE)
    block(m, face, c-1.25, c+1.25, 7.0, 7.55, .7, 1.2, PALE, False)
    oval(m, face, c, 7.55, .85, .6, .7, PALE, 8, 0, pi)
    oval(m, face, c, 7.55, .85, .6, 1.2, PALE, 8, pi, 0)
    patch(m, face, c-e, c+e, -1, 5.7, PANES, BRONZE)
    door = warm("a78f62")
    for i in range(3):
        a = c-e+.2+(w-.4)*i/3
        patch(m, face, a+.06, a+(w-.4)/3-.06, 2.75, 5.45, PANES-.05, door)
        patch(m, face, a+.06, a+(w-.4)/3-.06, .25, 2.35, PANES-.05, door if i == 1 else PANE)
    uw = 3.0
    patch(m, face, c-e, c-uw/2, 7.9, 11.4, PANES-.2, PALE)
    patch(m, face, c+uw/2, c+e, 7.9, 11.4, PANES-.2, PALE)
    glazing(m, face, c, uw, 7.9, 11.4, 1)
    surround(m, face, c, w-.3, 7.9, 11.4)
    if m.detail:
        block(m, face, c-3.1, c+3.1, 6.2, 6.45, .55, .75, SHADE)
        for i in range(16):
            s = c-2.85+5.7*i/15
            block(m, face, s-.1, s+.1, 6.25, 6.43, .45, .55, PALE)
        for d in (-1, 1):
            a = c+d*(e+.2)
            block(m, face, a-.2, a+.2, -1, 5.7, .68, .75, SHADE, False)
        oval(m, face, c, 7.5, .5, .34, .66, SHADE, 10)
    if face == "market":
        for d in (-1, 1):                    # wall lanterns
            x, y = at(face, c+d*2.55, .35)
            m.column(x, y, 3.1, .12, .35, IRON, 6, .28)
            m.column(x, y, 3.45, .25, .95, lit("ffcd86"), 6, .32, cap=False)
            m.column(x, y, 4.4, .4, .5, IRON, 6, .08)
            block(m, face, c+d*2.55-.08, c+d*2.55+.08, 3.0, 3.25, .35, .75, IRON)
            if m.detail:
                m.light(x, y, 3.9, 5, "ffbf78")
    else:                                     # sidewalk canopy, left blank
        block(m, face, c-2.15, c+2.15, 2.95, 3.6, -3.9, .75, SIGN)
        for d in (-1, 1):
            m.column(*at(face, c+d*2.0, -3.75), -.6, .06, 3.6, metal("9d8b5f"), 6, cap=False)


def column(m, face, s):
    block(m, face, s-.98, s+.98, -1, 2.1, .72, WALL, STONE, False)
    x, y = at(face, s, 1.72)
    n = 16 if m.detail else 8
    if m.detail:
        m.lathe(x, y, [(.92, 2.1), (.92, 2.3), (.82, 2.42), (.84, 2.55), (.68, 2.72), (.68, 6.5),
                       (.59, 12.35), (.66, 12.42), (.6, 12.52), (.62, 13.0), (.78, 13.3)], PALE, n)
        for i in range(8):                    # suggested leaves on the capital
            a = 2*pi*i/8
            m.beam((x+.62*cos(a), y+.62*sin(a), 12.6), (x+.76*cos(a), y+.76*sin(a), 13.2),
                   .1, SHADE, 4, .05)
    else:
        m.lathe(x, y, [(.88, 2.1), (.68, 2.7), (.59, 12.4), (.78, 13.3)], PALE, n)
    block(m, face, s-.85, s+.85, 13.3, 13.5, .88, WALL, PALE)


def parapet(m, face):
    for s in COLS[face]:
        block(m, face, s-.95, s+.95, TOP, 19.4, 1.08, 1.8, PALE, False)
        for q, turn in ((1.0, False), (1.7, True)):
            oval(m, face, s, 19.05, .62, .85, q, PALE, 12 if m.detail else 8,
                 pi if turn else 0, 0 if turn else pi)
        if m.detail:
            oval(m, face, s, 18.75, .62, .85, .98, SHADE, 14)
            oval(m, face, s, 18.75, .42, .62, .93, PALE, 14)
            for d in (-1, 1):
                block(m, face, s+d*.78-.12, s+d*.78+.12, 17.75, 18.75, .98, 1.08, PALE)
    # A solid attic and blank shield above each entrance.
    block(m, face, -2.75, 2.75, TOP, 19.6, 1.1, 1.8, PALE, False)
    for q, turn in ((1.02, False), (1.75, True)):
        oval(m, face, 0, 19.3, 1.35, .75, q, PALE, 12 if m.detail else 8,
             pi if turn else 0, 0 if turn else pi)
    oval(m, face, 0, 19.72, .32, .65, .9, PALE, 8)
    if m.detail:
        oval(m, face, 0, 18.8, .82, 1.0, .9, DEEP, 16)
        oval(m, face, 0, 18.85, .56, .74, .84, PALE, 14)
        for d in (-1, 1):
            block(m, face, d*1.95-.55, d*1.95+.55, 17.95, 19.15, 1.04, 1.1, SHADE)
        spots = COLS[face]
        for a, b in zip(spots, spots[1:]):
            if a < 0 < b:
                continue
            n = 12
            for i in range(n):
                s = a+1.3+(b-a-2.6)*(i+.5)/n
                x, y = at(face, s, 1.3)
                m.lathe(x, y, [(.09, 17.75), (.17, 18.1), (.07, 18.75), (.12, 19.08)], PALE, 6)


def entablature(m, n):
    sweep(m, [(WALL, 13.5), (1.2, 13.5), (1.2, 13.85), (1.12, 13.85), (1.12, 14.15), (1.0, 14.15),
              (1.0, 14.3), (FACE, 14.3), (FACE, 15.3)], PALE, n, WALL)
    sweep(m, [(FACE, 15.3), (1.0, 15.3), (1.0, 15.9), (.8, 15.9), (.8, 16.35), (.2, 16.35),
              (.2, 16.75), (0, 17.05), (0, TOP), (1.2, TOP)], PALE, n, WALL)
    # The bank's dark frieze panel stays blank.
    patch(m, "market", -11.7, 11.7, 14.36, 15.24, FACE-.05, SIGN)
    if m.detail:
        for s in (-11.1, 11.1):
            oval(m, "market", s, 14.8, .33, .33, FACE-.09, PALE, 12)
    for face, a, b in (("grant", NORTH, corner(.8)[0]), ("market", corner(.8)[1], EAST)):
        if not m.detail:
            continue
        k = round((b-a)/.92)
        for i in range(k):                    # modillions
            s = a+(b-a)*(i+.5)/k
            block(m, face, s-.17, s+.17, 16.0, 16.33, .28, .8, SHADE)
        k = round((b-a)/.46)
        for i in range(k):                    # dentils
            s = a+(b-a)*(i+.5)/k
            patch(m, face, s-.13, s+.13, 15.5, 15.82, .94, SHADE)
    # Parapet: plinth, shaded balustrade and coping, with the roof right behind.
    sweep(m, [(1.2, TOP), (1.2, 17.75), (1.5, 17.75)], PALE, n, 1.8)
    sweep(m, [(1.5, 17.75), (1.5, 19.08)], DEEP if m.detail else SHADE, n, 1.8)
    sweep(m, [(1.5, 19.08), (1.12, 19.08), (1.12, 19.4), (1.8, 19.4), (1.8, DECK)], PALE, n)


def strip(m, a, b, w, z0, z1, tint):
    """A straight curb or duct between two plan points."""
    length = hypot(b[0]-a[0], b[1]-a[1])
    m.box((a[0]+b[0])/2, (a[1]+b[1])/2, z0, length, w, z1-z0, tint,
          atan2(b[1]-a[1], b[0]-a[0]), bottom=False)


def roof(m, n):
    ring = street(1.7, n)+[(14.0, -6.2), (4.3, 16.5), (2.85, 19.6)]
    m.cap(ring, DECK, ROOF)
    back = [ring[-4], *ring[-3:], ring[0]]
    for a, b in zip(back, back[1:]):
        m.quad((*a, -1), (*b, -1), (*b, DECK), (*a, DECK), SHADE)
    # Upstand beams over the former banking hall.
    strip(m, (-8.6, 3.0), (7.7, 6.9), 1.15, DECK, 20.8, CURB)
    strip(m, (-7.6, -4.7), (10.4, .1), 1.15, DECK, 20.8, CURB)
    strip(m, (-2.6, 4.0), (-1.3, -2.6), .55, DECK, 20.7, CURB)
    strip(m, (2.1, 5.2), (3.6, -1.3), .55, DECK, 20.7, CURB)
    unit, dark = metal("a9b0b1"), "7c8588"
    for x, y, w, d, top, tint in (
            (6.9, -8.4, 3.9, 4.6, 22.8, unit), (10.6, -7.5, 3.2, 3.3, 22.0, CURB),
            (2.6, -4.6, 4.6, 1.7, 21.0, unit), (2.6, -8.1, 3.0, 4.6, 20.8, unit),
            (3.6, -11.7, 5.6, 1.6, 20.2, dark), (-2.8, -10.6, 4.6, 1.3, 19.9, dark),
            (.6, 14.7, 3.0, 5.6, 23.1, CURB), (3.2, 10.7, 1.9, 4.2, 23.5, unit),
            (.1, 9.0, 1.9, 3.8, 20.5, unit), (4.9, 8.6, 1.5, 2.6, 21.6, dark)):
        m.box(x, y, DECK, w, d, top-DECK, tint, radians(13), bottom=False)
        if m.detail and tint is unit:
            m.box(x, y, top, w*.62, d*.62, .06, dark, radians(13), bottom=False)
    if m.detail:
        for x, y in ((6.0, -7.4), (7.8, -9.4)):
            m.column(x, y, 22.86, .75, .14, "59646a", 14)


def build(m):
    n = 12 if m.detail else 8
    for face in ("grant", "market"):
        wall(m, face)
        for c in BAYS[face]:
            bay(m, face, c)
        for s in COLS[face]:
            column(m, face, s)
        parapet(m, face)
    # Corner pier between the paired end columns.
    g, k = corner(1.3)
    ring = [at("grant", g-.75, 1.3), at("grant", g, 1.3), at("market", k+.75, 1.3), at("market", k+.75, 2.2),
            at("grant", g-.75, 2.2)]
    m.prism(ring, -1, 13.5, STONE, cap=False)
    entablature(m, n)
    roof(m, n)
