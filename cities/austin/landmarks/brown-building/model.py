"""Brown Building and its attached west garage · Austin, Texas."""
from math import cos, pi, sin
from art import brick, circle, glass, metal, warm

PLACE = dict(name="Brown Building", at=[-97.7440691, 30.2701837], angle=-17.47,
             group="building", order=74, view=[14, 2, 15, 18.8, 50, 264],
             detail=62, replace=[[0, 0, 3, 3]], anchor=[27, 0, 41.5])

# Heights are above local grade at PLACE. Plan axes follow the street grid.
W, E, S, N = 12.28, 41.06, -19.81, 19.79       # tower faces
WELL_S, WELL_N, WELL_E = -3.2, 3.35, 24.4      # west light court
COURSE, FLOOR, ROOF, PARAPET = 5.25, 3.355, 35.15, 36.35
SILL, PANE = .84, 2.16                         # within each storey
HEAD = 4.95+8*FLOOR+SILL+PANE                  # top of the highest window
RECESS = .26
EAST = [(s, 1.94) for s in (-17.2, -13.2, -9.2, -5.2)] + [(0, 3.9)] + \
       [(s, 1.94) for s in (5.2, 9.2, 13.2, 17.2)]
NORTH = [(s, 1.94) for s in (-11.7, -7.45, -4.2, 0, 4.2, 7.45, 11.7)]

BUFF = brick("cfb38b")
GRANITE = "ab7365"
PINK = "d2a899"
STONE = "ded5c2"
STEEL = metal("b5bdc3")
FRAME = "d5dad9"
ROOFING = "d9d7cf"
CONCRETE = "d3c8b2"
DECK = "cbc3b0"
SHADE = "4f5353"
PANES = [glass("5d727b"), glass("6b8088"), "b3beba"]    # last is a drawn blind
LIT = [warm("8d9590"), warm("7e8c8e")]


def pane(face, floor, bay):
    """Scattered occupied rooms, identical at both detail levels."""
    k = (face*73+floor*151+bay*89+(floor*bay+face)*37+floor*floor*17) % 101
    return LIT[k % 2] if k < 17 else PANES[k % 3]


def street(y):
    """Colorado Street falls about 2.9 m along the facade."""
    return -.5+.072*y


def notched(a, b, bays):
    """Wall line with shallow vertical window channels, open to the outside."""
    (x, y), (u, v) = a, b
    length = abs(u-x)+abs(v-y)
    dx, dy = (u-x)/length, (v-y)/length
    out = [a]
    for c, w in bays:
        for t, r in ((-w/2, 0), (-w/2, RECESS), (w/2, RECESS), (w/2, 0)):
            t += length/2+c
            out.append((x+dx*t-dy*r, y+dy*t+dx*r))
    return out


def frontage(m, wall, face, bays):
    """Recessed columns of steel casements and raised metal spandrels."""
    top = HEAD+.08
    for j, (c, w) in enumerate(bays):
        s = wall.length/2+c
        wall.panel(s, COURSE, w, top-COURSE, STEEL, .03-RECESS)
        m.quad(wall.pt(s-w/2, top, -RECESS), wall.pt(s+w/2, top, -RECESS),
               wall.pt(s+w/2, top), wall.pt(s-w/2, top), STONE)
        halves = (-1, 1) if w > 3 else (0,)
        for i in range(9):
            z = 4.95+i*FLOOR+SILL
            for h in halves:
                u, width = s+h*w/4, w/len(halves)-.12
                wall.panel(u, z, width, PANE, pane(face, i, j*2+(h > 0)), .09-RECESS)
                if m.detail:
                    # Lower floors keep narrow lights. The two added floors have wide ones.
                    for t in ((-.25, .25) if i > 6 else (-.25, 0, .25)):
                        wall.panel(u+t*width, z, .055, PANE, FRAME, .13-RECESS)
                    wall.panel(u, z+.47, width, .06, FRAME, .135-RECESS)
                    wall.panel(u, z-.09, width+.1, .1, FRAME, .14-RECESS)
                    if i:
                        wall.panel(u, z-.98, width-.24, .69, "c6cdd1", .075-RECESS)


def plain(m, wall, face, spots, width=1.75, first=0):
    """Punched rear windows with white stone sills."""
    for i in range(first, 9):
        z = 4.95+i*FLOOR+SILL
        for j, s in enumerate(spots):
            wall.panel(s, z, width, PANE-.15, pane(face, i, j), .035)
            if m.detail:
                wall.box(s, z-.15, width+.2, .16, .15, STONE, .07)
                for t in (-.25, 0, .25):
                    wall.panel(s+t*width, z, .05, PANE-.15, FRAME, .07)
                wall.panel(s, z+.47, width, .055, FRAME, .075)


def entrance(m, wall):
    """Curved metal soffit between three bands of rounded granite."""
    c = wall.length/2
    base = street(0)
    wall.panel(c, base, 4, 5.1-base, "51585a", -1.62)
    for i in range(4):
        wall.panel(c+(i-1.5)*.94, base+.08, .82, 2.55, warm("a49a83"), -1.56)
        if m.detail:
            wall.panel(c+(i-1.5)*.94, base+.08, .82, .16, STEEL, -1.52)
            wall.panel(c+(i-1.5)*.94, base+1.12, .7, .07, STEEL, -1.51)
    n = 10 if m.detail else 5
    arc = [(-.62+1.16*cos(a), 3.55+1.16*sin(a))
           for a in (pi*(.43-1.05*i/n) for i in range(n+1))]
    for (o, z), (p, q) in zip(arc, arc[1:]):
        m.quad(wall.pt(c-1.98, q, p), wall.pt(c+1.98, q, p),
               wall.pt(c+1.98, z, o), wall.pt(c-1.98, z, o), metal("c3c8c8"))
    for side in (-1, 1):
        for (o, z), (p, q) in zip(arc, arc[1:]):
            tip = wall.pt(c+side*1.98, 3.55, -.62)
            a, b = wall.pt(c+side*1.98, z, o), wall.pt(c+side*1.98, q, p)
            m.tri(tip, b, a, STEEL) if side > 0 else m.tri(tip, a, b, STEEL)
        for i in range(3):
            wall.box(c+side*(2.16+.32*i), base-1, .29, .58-.13*i, 5.48-base-.31*(2-i), PINK, .1)
            if m.detail:
                wall.box(c+side*1.72, 4.12+.31*i, .72, .5, .27, PINK, .3)
    wall.panel(c, 4.68, 4, .57, STEEL, .06)
    m.light(*wall.pt(c, base+1.7, 1.6), 5, "ffd59b")


def tower(m):
    # Red granite base, with a deep opening at the Colorado Street entrance.
    e, n = E+.1, N+.1
    foot = [(W, S), (e, S), (e, -2), (e-1.65, -2), (e-1.65, 2), (e, 2), (e, n), (W, n)]
    m.prism(foot, -5, COURSE, GRANITE, cap=False)
    m.cap([(W, S), (WELL_E+.1, S), (WELL_E+.1, N), (W, N)], 4.95, "aaa79d")

    shaft = notched((E, S), (E, N), EAST)+notched((E, N), (W, N), NORTH) + [
        (W, N), (W, WELL_N), (WELL_E, WELL_N), (WELL_E, WELL_S), (W, WELL_S), (W, S)]
    top = HEAD+.08
    m.prism(shaft, 4.9, top, BUFF, cap=False)
    outer = [(E, S), (E, N), (W, N), (W, WELL_N), (WELL_E, WELL_N),
             (WELL_E, WELL_S), (W, WELL_S), (W, S)]
    t = .33
    inner = [(E-t, S+t), (E-t, N-t), (W+t, N-t), (W+t, WELL_N+t), (WELL_E+t, WELL_N+t),
             (WELL_E+t, WELL_S-t), (W+t, WELL_S-t), (W+t, S+t)]
    m.sides(outer, top, outer, PARAPET, BUFF)
    m.cap(inner, ROOF, ROOFING)
    m.sides(inner[::-1], ROOF, inner[::-1], PARAPET, "c4b18f")
    k = len(outer)
    for i in range(k):
        j = (i+1) % k
        m.quad((*outer[i], PARAPET), (*outer[j], PARAPET),
               (*inner[j], PARAPET), (*inner[i], PARAPET), STONE)

    east, north = m.wall((E, S), (E, N)), m.wall((E, N), (W, N))
    south, west = m.wall((W, S), (E, S)), m.wall((W, N), (W, S))
    frontage(m, east, 0, EAST)
    frontage(m, north, 1, NORTH)
    plain(m, south, 2, [2.6+3.93*i for i in range(7)])
    # The rear: four banks on each wing, either side of the light court.
    plain(m, west, 3, [2.3+3.95*i for i in range(4)] +
          [west.length-14.15+3.95*i for i in range(4)], first=1)
    court = m.wall((WELL_E, WELL_N), (WELL_E, WELL_S))
    plain(m, court, 4, [1.15, court.length-1.15], 1.15)
    plain(m, m.wall((W, WELL_N), (WELL_E, WELL_N)), 5, [3.3, 8.6], 1.4)
    plain(m, m.wall((WELL_E, WELL_S), (W, WELL_S)), 6, [3.3, 8.6], 1.4)
    m.box(WELL_E-.72, .07, 4.95, 1.4, 1.5, 36.4, BUFF, top="70695f")

    # Brick returns onto the alley beside a narrow granite corner.
    low = m.wall((W, S), (E, S))
    low.panel((low.length-1.3)/2, -5, low.length-1.3, COURSE+5, BUFF, .03)
    for i in range(1, 7):
        low.panel(2.6+3.93*i, .15, 1.85, 3.9, PANES[i % 2], .06)
    back = m.wall((W, S+1.5), (W, S))
    back.panel(.75, -5, 1.5, COURSE+5, BUFF, .03)
    low.panel(2.6, -2.1, 3, 3, metal("8c9291"), .06)
    # String course on both formal fronts.
    front, side = m.wall((E+.1, S), (E+.1, N+.1)), m.wall((E+.1, N+.1), (W, N+.1))
    front.box(front.length/2, COURSE-.12, front.length+.2, .3, .3, PINK, -.02)
    side.box(side.length/2, COURSE-.12, side.length, .3, .3, PINK, -.02)

    mid = -S
    for j, (c, _) in enumerate(EAST):
        if c == 0:
            continue
        s = c+mid
        door = j == 3
        sill = street(c) if door else (1.75 if c > 0 else -.15)
        front.panel(s, sill, 2.06, 4.35-sill, warm("7b7f77") if j in (1, 3, 6) else PANES[0], .035)
        if m.detail:
            if not door:
                front.box(s, sill-.16, 2.3, .2, .16, PINK, .07)
            for u in ((-1, 0, 1) if door else (-1, -.34, .34, 1)):
                front.panel(s+u, sill, .075, 4.35-sill, FRAME, .075)
            for z in (sill+.62 if not door else sill+2.35, 3.5):
                front.panel(s, z, 2.06, .07, FRAME, .08)
    # Three narrow and two broad openings meet the higher Eighth Street pavement.
    for j, (c, w) in enumerate([(-12, 2), (-6.15, 6.1), (0, 2), (6.15, 6.1), (12, 2)]):
        s = side.length/2+c
        count = 1 if w < 3 else 4
        for i in range(count):
            u = s+((i+.5)/count-.5)*w
            z = 1.05 if count == 1 else 1.65
            side.panel(u, z, w/count, 4.15-z, warm("858478") if (i+j*3) in (0, 4, 10, 12) else PANES[0], .035)
            if m.detail:
                side.panel(u-w/count/2+.05, z, .08, 4.15-z, FRAME, .075)
                side.panel(u, 3.35, w/count, .08, FRAME, .08)
        if m.detail:
            side.panel(s+w/2-.05, 1.05, .08, 3.1, FRAME, .075)
            side.box(s, 4.15, w+.2, .18, .13, STEEL, .08)
    entrance(m, front)


def rooftop(m):
    # Main lift and plant enclosure.
    m.box(28.25, .95, ROOF, 7.8, 12.1, 40.5-ROOF, "ddd5c5", top="e6e4dd")
    m.box(32.6, -13.9, ROOF, 3.3, 5.4, 5, metal("adb4b4"), top="8f9796")
    m.box(25.7, -15, ROOF, 2.6, 6.4, 2.65, "c8c5bc", top="dbd9d1")
    # Raised resident deck on the northwest wing, with a rounded plan.
    ring = [(18.95+4.35*cos(a), 11.05+6.05*sin(a)*(1 if sin(a) > 0 else 1.08))
            for a in (2*pi*i/18 for i in range(18))]
    m.prism(ring, ROOF, ROOF+.98, "b7aa99", cap="94775f")
    if m.detail:
        for z in (1.45, 1.98):
            for a, b in zip(ring, ring[1:]+ring[:1]):
                m.wire((*a, ROOF+z), (*b, ROOF+z), .025, "626660")
        for a in ring[::2]:
            m.wire((*a, ROOF+.98), (*a, ROOF+1.98), .03, "626660")
        for i in range(1, 9):
            m.box(28.25, .95, ROOF+.58*i, 7.86, 12.16, .05, "c9c1b0", top=False, bottom=False)
        for dy in (-1.3, 1.3):
            m.cap(circle(32.6, -13.9+dy, 1.02, 14), 40.19, "59656a")
            m.cap(circle(32.6, -13.9+dy, .32, 8), 40.23, "b7bebe")
        for x, y in [(35.7, 12.2), (36.9, 5.4), (28.5, 14.1), (17, -9), (19.4, -13.7), (37, -6.3), (21.6, -7.1)]:
            m.box(x, y, ROOF, 1.05, .9, .72, "b9bdba", top="d2d4d0")
        for y in (-1.8, 3.7):
            m.wall((32.15, y-1), (32.15, y+1)).panel(1, ROOF+.05, 1, 2.1, "77807f", .04)
    # Slim mast behind the principal parapet.
    m.wire((37.2, -1.4, ROOF), (37.2, -1.4, ROOF+7.4), .055, "9ba1a0")


def garage(m):
    """Open deck over two ramps, with each edge following its measured grade."""
    X, L, C, S2, N2 = -41.07, -27.3, -1.4, -19.98, 19.79
    MID = -.95
    HIGH, FLAT, LOW = 10.15, 8.45, 6.9
    m.cap([(X, S2), (L, S2), (L, N2), (X, N2)], HIGH, DECK)
    m.quad((L, MID, LOW), (C, MID, FLAT), (C, N2, FLAT), (L, N2, LOW), DECK)
    m.quad((L, S2, HIGH), (C, S2, FLAT), (C, MID, FLAT), (L, MID, HIGH), DECK)
    m.cap([(C, S2), (6.67, S2), (6.67, S+1.42), (W, S+1.42), (W, N2), (C, N2)], FLAT, DECK)
    # Retained step beside the lower ramp, and the wedge between the aisles.
    m.quad((L, MID, LOW), (L, N2, LOW), (L, N2, HIGH+1), (L, MID, HIGH+1), CONCRETE)
    m.quad((L-.25, N2, HIGH), (L-.25, MID, HIGH), (L-.25, MID, HIGH+1), (L-.25, N2, HIGH+1), CONCRETE)
    m.quad((L-.25, MID, HIGH+1), (L, MID, HIGH+1), (L, N2, HIGH+1), (L-.25, N2, HIGH+1), STONE)
    m.quad((C, MID+.12, FLAT), (L, MID+.12, LOW), (L, MID+.12, HIGH+.9), (C, MID+.12, FLAT+.9), CONCRETE)
    m.quad((L, MID-.12, HIGH), (C, MID-.12, FLAT), (C, MID-.12, FLAT+.9), (L, MID-.12, HIGH+.9), CONCRETE)
    m.quad((L, MID-.12, HIGH+.9), (C, MID-.12, FLAT+.9), (C, MID+.12, FLAT+.9), (L, MID+.12, HIGH+.9), STONE)
    m.quad((C, MID-.12, FLAT), (C, MID+.12, FLAT), (C, MID+.12, FLAT+.9), (C, MID-.12, FLAT+.9), CONCRETE)

    # Perimeter runs: ends, deck level at each end, pavement and bay count.
    runs = [((X, S2), (L, S2), HIGH, HIGH, -.2, 2), ((L, S2), (C, S2), HIGH, FLAT, -1, 4),
            ((C, S2), (6.67, S2), FLAT, FLAT, -1.8, 1), ((6.67, S2), (6.67, S+1.42), FLAT, FLAT, -1.8, 0),
            ((6.67, S+1.42), (W, S+1.42), FLAT, FLAT, -1.8, 0),
            ((W, N2), (C, N2), FLAT, FLAT, 1.1, 2), ((C, N2), (L, N2), FLAT, LOW, 1.3, 4),
            ((L, N2), (X, N2), HIGH, HIGH, 1.4, 2), ((X, N2), (X, S2), HIGH, HIGH, 1.1, 6)]
    for r, (a, b, za, zb, grade, count) in enumerate(runs):
        w = m.wall(a, b)
        g = w.length
        rim = 1.05
        m.quad(w.pt(0, -5), w.pt(g, -5), w.pt(g, zb+rim), w.pt(0, za+rim), CONCRETE)
        m.quad(w.pt(g, zb, -.25), w.pt(0, za, -.25), w.pt(0, za+rim, -.25), w.pt(g, zb+rim, -.25), CONCRETE)
        m.quad(w.pt(0, za+rim), w.pt(g, zb+rim), w.pt(g, zb+rim, -.25), w.pt(0, za+rim, -.25), STONE)
        for i in range(count):
            s, t = g*i/count+.42, g*(i+1)/count-.42
            p, q = za+(zb-za)*s/g, za+(zb-za)*t/g
            for level in range(4):
                lo, hi = -2.2-3.1*level, -.8-3.1*level
                if min(p, q)+lo < grade+.45:
                    break
                tint = warm("6d6757") if (r*5+i*3+level*4) % 11 == 0 else SHADE
                m.quad(w.pt(s, p+lo, .04), w.pt(t, q+lo, .04), w.pt(t, q+hi, .04), w.pt(s, p+hi, .04), tint)
                if m.detail:
                    m.quad(w.pt(s, p+lo+.42, .075), w.pt(t, q+lo+.42, .075),
                           w.pt(t, q+lo+.49, .075), w.pt(s, p+lo+.49, .075), "9b9d97")
            if m.detail:
                w.box(g*i/count, -3, .5, .22, za+(zb-za)*i/count+3.2, "ddd3bf", .08)
    # A plain vehicle opening on Eighth Street, position estimated.
    gate = m.wall((W, N2), (C, N2))
    gate.panel(3.42, 1.05, 5.4, 3.2, SHADE, .09)
    if m.detail:
        gate.box(3.42, 4.25, 5.8, .5, .22, STEEL, .2)
        # Painted stalls on the open roof.
        def stripe(x, y, d, z, z2=None):
            z2 = z if z2 is None else z2
            m.quad((x-.05, y-d/2, z+.035), (x+.05, y-d/2, z+.035),
                   (x+.05, y+d/2, z+.035), (x-.05, y+d/2, z+.035), "f0eee3")
        for i in range(9):
            x = L+1.4+i*2.7
            f = (x-L)/(C-L)
            north, south = LOW+(FLAT-LOW)*f, HIGH+(FLAT-HIGH)*f
            for y, z in ((17, north), (2.2, north), (-4, south), (-17, south)):
                stripe(x, y, 4.9, z)
        for i in range(13):
            for x, z in ((X+3.1, HIGH), (L-3.1, HIGH), (W-2.9, FLAT)):
                m.box(x, -16.5+i*2.75, z+.03, 4.9, .1, .01, "f0eee3", bottom=False)
    m.light(8.9, N2+1.8, 2.5, 4, "ffd59b")


def build(m):
    tower(m)
    rooftop(m)
    garage(m)
