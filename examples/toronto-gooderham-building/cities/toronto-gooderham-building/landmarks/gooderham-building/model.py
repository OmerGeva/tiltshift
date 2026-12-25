"""The Gooderham Building, a brick wedge where Wellington and Front Streets meet.

The outline, tower circle and overall height follow City Planning massing
record 2775. Storey levels, bay spacing and ornament are drawn by eye.
"""
from math import cos, pi, radians, sin, tau

from art import Wall, ashlar, brick, circle, glass, metal, shingle, standing_seam, warm

# Survey points, metres east and north of the origin.
NW, SW, SE, NE = (-11.47, -1.27), (-3.23, -13.6), (27.18, 6.70), (25.64, 9.96)
TOWER, RADIUS = (26.17, 8.22), 1.82
AXIS = radians(25.5)      # the tower looks up Front Street
WEDGE = [NW, SW, SE, NE]
APRON = [(-13.1, -1.0), (-3.6, -15.2), (28.6, 6.2), (29.4, 8.3), (28.2, 10.9), (25.7, 11.4)]

PLACE = dict(name="Gooderham Building", at=[-79.3744, 43.64838], angle=0,
             group="attraction", view=[9, .5, 12.5, 19.3, 60, -84], detail=60,
             replace=[[NW, SW, (27.48, 6.96), (27.98, 8.06), (27.5, 9.47), (26.1, 10.04), (25.64, 9.96)]],
             lot=dict(ground=APRON, surface="plaza"))

BRICK = brick("a9513c")
PIER = brick("b45a43")
PLAIN = brick("98483a")
STONE = ashlar("a8614c")
TRIM = ashlar("bb735a")
COPPER = standing_seam("73ab94")
PATINA = metal("669c87")
SLATE = shingle("59615f")
ROOF = "8d8f8b"
PANE = glass("34414a")
FRAME = metal("34302e")
IRON = metal("262829")
UNIT = metal("a9adab")

BASE, BELT, FRIEZE, EAVE, CURB, TOP = 2.3, 11.6, 19.0, 20.4, 21.1, 24.0
# Sill and head of each ordinary storey.
FLOORS = [(2.95, 6.15), (7.25, 10.6), (12.55, 15.0), (15.95, 18.25)]


def occupied(face, bay, floor):
    """The same sparse rooms are lit in both levels of detail."""
    return (face*7+bay*5+floor*11+bay*floor*3) % 13 < 2


def pane(face, bay, floor):
    return warm("c49a68") if occupied(face, bay, floor) else PANE


def arch_band(wall, s, spring, inner, outer, out, tint, n=6):
    """A raised semicircular hood, with its shaded underside."""
    def at(r, i, d):
        return wall.pt(s+r*cos(pi*i/n), spring+r*sin(pi*i/n), d)
    for i in range(n):
        wall.model.quad(at(inner, i, out), at(outer, i, out), at(outer, i+1, out), at(inner, i+1, out), tint)
        wall.model.quad(at(outer, i, .02), at(outer, i+1, .02), at(outer, i+1, out), at(outer, i, out), tint)


def opening(m, wall, s, z0, z1, w, paint, arched=False, transom=False):
    if arched:
        wall.arch(s, z0, w, z1-z0, paint, .05, 6 if m.detail else 3)
    else:
        wall.panel(s, z0, w, z1-z0, paint, .05)
    if m.detail:
        wall.panel(s, z0+(z1-z0)*(.72 if transom else .47), w, .1, FRAME, .08)
        wall.box(s, z0-.2, w+.16, .24, .2, TRIM, .06)


def bay(m, wall, face, first, centre, count, pitch, arched=True):
    """Tall grouped windows between brick piers, rounded on the fourth floor."""
    w = pitch-.82
    left = centre-pitch*(count-1)/2
    for i in range(count):
        s = left+i*pitch
        for f, (a, b) in enumerate(FLOORS):
            round_top = arched and f == 3
            opening(m, wall, s, a, b, w, pane(face, first+i, f), round_top, f < 2)
        if m.detail:
            wall.panel(s, .55, w, 1.25, PANE, .35)
            wall.panel(s, 6.3, w, .72, STONE, .045)
            wall.panel(s, 15.1, w, .6, STONE, .045)
        if arched:
            arch_band(wall, s, FLOORS[3][1]-w/2, w/2, pitch/2 if m.detail else w/2+.3, .19, TRIM,
                      7 if m.detail else 3)
    for i in range(count+1):
        s = left+(i-.5)*pitch
        spring = FLOORS[3][1]-w/2 if arched else 18.4
        if m.detail:
            wall.box(s, BASE, .5, .34, BELT-BASE-.55, PIER, .02)
            wall.box(s, BELT+.4, .44, .34, spring-BELT-.4, PIER, .02)
        else:
            wall.panel(s, BASE, .5, BELT-BASE-.55, PIER, .16)
            wall.panel(s, BELT+.4, .44, spring-BELT-.4, PIER, .16)


def finial(m, x, y, z, h):
    m.column(x, y, z, .17, h*.55, PATINA, 5, .06, cap=False)
    if m.detail:
        m.ellipsoid(x, y, z+h*.62, .14, .14, .16, PATINA, 6, 4)
    m.column(x, y, z+h*.5, .06, h*.5, PATINA, 4, 0)


def dormer(m, wall, face, n, s, width=2.3, eaves=22.75, peak=24.35, lights=2, out=.1):
    """Brick gable flush with the street wall, running back into the mansard."""
    h = width/2
    back = -1.75
    front = [(s-h, EAVE), (s+h, EAVE), (s+h, eaves), (s, peak), (s-h, eaves)]
    p = [wall.pt(a, z, out) for a, z in front]
    q = [wall.pt(a, z, back) for a, z in front]
    m.tri(p[0], p[1], p[2], BRICK)
    m.tri(p[0], p[2], p[4], BRICK)
    m.tri(p[4], p[2], p[3], PIER)
    m.quad(p[1], q[1], q[2], p[2], BRICK)
    m.quad(q[0], p[0], p[4], q[4], BRICK)
    # Copper slopes sit just above the brick and overhang it.
    e, lift = .2, .1
    slope = (peak-eaves)/h
    lo = eaves-e*slope+lift
    ridge, tail = wall.pt(s, peak+lift, out+.16), wall.pt(s, peak+lift, back)
    a, b = wall.pt(s+h+e, lo, out+.16), wall.pt(s+h+e, lo, back)
    c, d = wall.pt(s-h-e, lo, out+.16), wall.pt(s-h-e, lo, back)
    m.quad(a, b, tail, ridge, COPPER)
    m.quad(c, ridge, tail, d, COPPER)
    if m.detail:
        m.beam(a, ridge, .09, PATINA, 4)
        m.beam(c, ridge, .09, PATINA, 4)
        wall.box(s, eaves-.15, width+.16, .22, .15, TRIM, out)
    w = (width-.5)/lights
    for i in range(lights):
        t = s+(i-(lights-1)/2)*w
        wall.panel(t, 21.15, w-.22, 1.32, pane(face+2, n+i, 4), out+.04)
        if m.detail:
            wall.panel(t, 21.8, w-.22, .08, FRAME, out+.07)
    finial(m, *wall.xy(s, out), peak, 1.0)


def chimney(m, wall, s, top=24.9):
    wall.box(s, EAVE, .95, .9, top-EAVE-.4, BRICK, -.42, False)
    wall.box(s, top-.4, 1.2, 1.12, .22, TRIM, -.42)
    wall.box(s, top-.18, .8, .7, .18, PATINA, -.42)


def fire_escape(m, wall, s, run, levels):
    """Black iron balconies at the floors, half landings and two flights between."""
    def stair(a, b, za, zb, out):
        for d in ((out-.32, out+.32) if m.detail else (out,)):
            m.beam(wall.pt(a, za, d), wall.pt(b, zb, d), .055 if m.detail else .13, IRON, 4)
        if m.detail:
            for i in range(1, 8):
                t = i/8
                wall.box(a+(b-a)*t, za+(zb-za)*t, .26, .62, .05, IRON, out)
            m.wire(wall.pt(a, za+.95, out+.34), wall.pt(b, zb+.95, out+.34), .035, IRON)

    def landing(c, z, w):
        wall.box(c, z-.1, w, 1.45, .1, IRON, .82)
        if m.detail:
            a, b = c-w/2, c+w/2
            for h in (.5, 1.0):
                m.wire(wall.pt(a, z+h, 1.52), wall.pt(b, z+h, 1.52), .035, IRON)
                for t in (a, b):
                    m.wire(wall.pt(t, z+h, .1), wall.pt(t, z+h, 1.52), .03, IRON)
            for t in (a, c, b):
                m.wire(wall.pt(t, z, 1.52), wall.pt(t, z+1, 1.52), .035, IRON)
            for t in (a+.2, b-.2):
                m.beam(wall.pt(t, z-1.1, .1), wall.pt(t, z-.1, 1.3), .045, IRON, 4)

    for i, z in enumerate(levels):
        landing(s, z, 2.3)
        if i+1 < len(levels):
            mid = (z+levels[i+1])/2
            landing(s+run, mid, 1.5)
            stair(s+run*.22, s+run*.82, z, mid, 1.15)
            stair(s+run*.82, s+run*.22, mid, levels[i+1], .48)
    if m.detail:
        # Drop ladder hanging from the lowest balcony.
        for t in (s-.95, s-.5):
            m.wire(wall.pt(t, 3.4, 1.5), wall.pt(t, levels[0], 1.5), .04, IRON)
        for i in range(7):
            m.wire(wall.pt(s-.95, 3.6+i*.45, 1.5), wall.pt(s-.5, 3.6+i*.45, 1.5), .03, IRON)


def side(m, wall, face, bays, pipes):
    """Belts, frieze and cornice shared by the two street walls."""
    n = wall.length/2
    wall.box(n, 0, wall.length, .5, BASE-.25, STONE, .05)
    wall.box(n, BASE-.25, wall.length, .42, .25, TRIM, .04)
    wall.box(n, BELT-.55, wall.length, .36, .55, STONE, .02)
    wall.box(n, BELT, wall.length, .62, .3, TRIM, .02)
    wall.box(n, FRIEZE, wall.length, .34, EAVE-FRIEZE-.4, STONE, .0)
    wall.box(n, EAVE-.4, wall.length+.1, .96, .4, PATINA, .06, COPPER)
    if m.detail:
        # Interlaced terracotta reads as a chain of small lozenges.
        count = int(wall.length/.95)
        for i in range(count):
            s = wall.length*(i+.5)/count
            a, z = .36, (FRIEZE+EAVE-.4)/2
            wall.model.quad(wall.pt(s-a, z, .2), wall.pt(s, z-.3, .2), wall.pt(s+a, z, .2),
                            wall.pt(s, z+.3, .2), TRIM)
        for s in pipes:
            wall.box(s, .3, .16, .2, EAVE-.8, FRAME, .16, False)
    first = 0
    for centre, count, pitch, arched in bays:
        bay(m, wall, face, first, centre, count, pitch, arched)
        first += count


def mansard(m, south, north):
    """Steep slate on the two streets, a flat roof and a stepped west wall."""
    inset = 1.2
    s0, s1 = south.xy(.3, -inset), south.xy(south.length-1.1, -inset)
    n0, n1 = north.xy(.1, -inset), north.xy(north.length-.3, -inset)
    curb_s = [south.pt(0, CURB, -.04), south.pt(south.length, CURB, -.04)]
    curb_n = [north.pt(0, CURB, -.04), north.pt(north.length, CURB, -.04)]
    for wall in (south, north):
        wall.box(wall.length/2, EAVE, wall.length, .34, CURB-EAVE, BRICK, -.17)
    m.quad(curb_s[0], curb_s[1], (*s1, TOP), (*s0, TOP), SLATE)
    m.quad(curb_n[0], curb_n[1], (*n1, TOP), (*n0, TOP), SLATE)
    deck = [n1, s0, s1, n0]
    m.cap(deck, TOP, ROOF)
    # Copper flashing at the break in the roof.
    for a, b in ((s0, s1), (n0, n1)):
        w = Wall(m, a, b)
        w.box(w.length/2, TOP-.1, w.length, .34, .26, PATINA, 0, COPPER)
    if m.detail:
        for wall, spots in ((south, (31, 32.5, 34)), (north, (3.4, 5, 6.5))):
            for s in spots:
                m.beam(wall.pt(s, CURB, .0), wall.pt(s, TOP, -inset+.06), .06, FRAME, 4)


def west(m, wall):
    """The rear party wall. Its painted mural is protected art and stays out."""
    length = wall.length
    # One stepped sheet on each side, so no hidden courses meet at a seam.
    steps = ((0, 21.4), (.75, 22.7), (1.5, 24.7))
    left = [q for i, (t, z) in enumerate(steps) for q in ((t, steps[i-1][1] if i else 0), (t, z))]
    outline = left+[(length-t, z) for t, z in reversed(left)]
    low = 0
    for t, z in steps:
        for near, a, b in ((.04, t, length-t), (-.42, length-t, t)):
            m.quad(wall.pt(a, low, near), wall.pt(b, low, near), wall.pt(b, z, near), wall.pt(a, z, near), PLAIN)
        low = z
    for (a, za), (b, zb) in zip(outline, outline[1:]):
        m.quad(wall.pt(a, za, .04), wall.pt(a, za, -.42), wall.pt(b, zb, -.42), wall.pt(b, zb, .04),
               PATINA if za == zb else PLAIN)
    for s in (3.1, length-3.1):
        wall.box(s, EAVE, 1.25, .95, 4.6, PLAIN, -.2, PATINA)
    for k, (s, z) in enumerate(((5.8, 16.0), (8.8, 16.0), (5.8, 12.6), (7.4, 12.6), (9.2, 12.6))):
        wall.panel(s, z, 1.05, 1.95, warm("c49a68") if k == 3 else PANE, .06)
        if m.detail:
            wall.box(s, z-.18, 1.25, .2, .18, TRIM, .06)
            wall.panel(s, z+.93, 1.05, .09, FRAME, .09)


def entrance(m, wall, s):
    """Wellington Street door under a tall stone gable, with no lettering."""
    wall.box(s, 0, 3.5, .7, 5.2, STONE, .2, TRIM)
    a, b, c = wall.pt(s-1.75, 5.2, .55), wall.pt(s+1.75, 5.2, .55), wall.pt(s, 7.1, .55)
    ai, bi, ci = wall.pt(s-1.75, 5.2, .05), wall.pt(s+1.75, 5.2, .05), wall.pt(s, 7.1, .05)
    m.tri(a, b, c, STONE)
    m.quad(b, bi, ci, c, TRIM)
    m.quad(ai, a, c, ci, TRIM)
    wall.arch(s, .35, 2.0, 4.1, FRAME, .6, 8 if m.detail else 4)
    wall.arch(s, 2.75, 1.5, 1.45, warm("e0ac6a"), .64, 6 if m.detail else 3)
    if m.detail:
        arch_band(wall, s, 3.45, 1.0, 1.4, .74, TRIM, 8)
        for t in (-1.2, 1.2):
            m.column(*wall.xy(s+t, .68), .35, .15, 3.1, TRIM, 6)
        wall.panel(s-.45, .5, .72, 2.0, glass("4a3428"), .64)
        wall.panel(s+.45, .5, .72, 2.0, glass("4a3428"), .64)
        for i in range(2):
            wall.box(s, 0, 2.7-.4*i, .9-.35*i, .16*(i+1), STONE, .85-.1*i)
    m.light(*wall.xy(s, 1.3), 2.8, 4.2, "ffc98a")


def arc(m, centre, half, z0, z1, r, tint, n):
    """A strip bent around the tower."""
    x, y = TOWER
    p = [(x+r*cos(centre+half*(2*i/n-1)), y+r*sin(centre+half*(2*i/n-1))) for i in range(n+1)]
    for a, b in zip(p, p[1:]):
        m.quad((*a, z0), (*b, z0), (*b, z1), (*a, z1), tint)


def tower(m):
    x, y = TOWER
    n = 32 if m.detail else 16
    ring = lambda r, z, h, t, u=None, cap=None: m.column(x, y, z, r, h, t, n, u, cap)
    ring(RADIUS+.24, 0, BASE-.25, STONE, RADIUS+.12)
    ring(RADIUS+.2, BASE-.25, .25, TRIM)
    ring(RADIUS, BASE, 24.2-BASE, BRICK, cap=False)
    ring(RADIUS+.14, BELT-.55, .55, STONE, RADIUS+.2, False)
    ring(RADIUS+.34, BELT, .3, TRIM)
    ring(RADIUS+.15, FRIEZE, EAVE-FRIEZE-.4, STONE, cap=False)
    ring(RADIUS+.2, EAVE-.4, .4, PATINA, RADIUS+.52, COPPER)
    # Flared eaves, cone and ball finial, 30 m overall.
    ring(RADIUS+.08, 23.75, .4, TRIM, RADIUS+.3, False)
    ring(RADIUS+.3, 24.15, .3, PATINA, RADIUS+.56, False)
    ring(RADIUS+.56, 24.45, .2, PATINA, cap=COPPER)
    ring(RADIUS+.24, 24.65, 4.05, COPPER, .13, False)
    m.lathe(x, y, [(.3, 28.5), (.3, 28.66), (.13, 28.9), (.24, 29.12), (.09, 29.36)], PATINA, 8)
    m.ellipsoid(x, y, 29.52, .2, .2, .2, PATINA, 8 if m.detail else 5, 4)
    m.column(x, y, 29.64, .07, .36, PATINA, 5, 0)
    k = 6 if m.detail else 3
    floors = FLOORS+[(21.0, 23.1)]
    for j, turn in enumerate((-.62, .62)):
        a = AXIS+turn
        arc(m, a, .3, .5, 1.75, RADIUS+.25, PANE, k)
        for f, (z0, z1) in enumerate(floors):
            paint = pane(4, j, f)
            half = .37
            r = RADIUS+.05
            arc(m, a, half, z0, z1-(.62 if f == 4 else 0), r, paint, k)
            if f == 4:
                # The top storey ends in round-headed lights below an ogee hood.
                steps = 6 if m.detail else 3
                for i in range(steps):
                    t0, t1 = i/steps, (i+1)/steps
                    arc(m, a, half*(1-((t0+t1)/2)**2)**.5, z1-.62+.62*t0, z1-.62+.62*t1, r, paint, 2)
            if m.detail:
                arc(m, a, half, z0+(z1-z0)*(.72 if f < 2 else .47), z0+(z1-z0)*(.72 if f < 2 else .47)+.1,
                    r+.03, FRAME, k)
                arc(m, a, half+.07, z0-.24, z0, r+.1, TRIM, k)
                arc(m, a, half+.05, z1, z1+.2, r+.06, TRIM, k) if f < 4 else None
        if m.detail:
            def hood(t, d=.14):
                q = abs(t)
                h = 22.45+.86*(1-q*q)**.5 if q > .3 else 23.27+(.3-q)*1.2
                b = a+t*.5
                return (x+(RADIUS+d)*cos(b), y+(RADIUS+d)*sin(b), h)
            for i in range(10):
                m.beam(hood(i/5-1), hood((i+1)/5-1), .075, TRIM, 4)
    for turn in (-1.2, 0, 1.2):
        for z0, z1 in ((BASE, BELT-.55), (BELT+.3, FRIEZE), (EAVE, 23.75)):
            arc(m, AXIS+turn, .15, z0, z1, RADIUS+.13, PIER, 2)
            if m.detail:
                for e in (-1, 1):
                    b = AXIS+turn+e*.15
                    u, v = (x+RADIUS*cos(b), y+RADIUS*sin(b)), (x+(RADIUS+.13)*cos(b), y+(RADIUS+.13)*sin(b))
                    u, v = (v, u) if e > 0 else (u, v)
                    m.quad((*u, z0), (*v, z0), (*v, z1), (*u, z1), PIER)
    if m.detail:
        for i in range(16):
            b = tau*i/16
            q = (x+(RADIUS+.5)*cos(b), y+(RADIUS+.5)*sin(b))
            m.wire((*q, 24.65), (*q, 24.95), .03, PATINA)
        guard = circle(x, y, RADIUS+.5, 16)
        for a, b in zip(guard, guard[1:]+guard[:1]):
            m.wire((*a, 24.95), (*b, 24.95), .035, PATINA)
        for i in range(12):
            b = tau*(i+.5)/12
            c, s = cos(b), sin(b)
            m.wire((x+(RADIUS+.26)*c, y+(RADIUS+.26)*s, 24.66), (x+.14*c, y+.14*s, 28.7), .035, PATINA)
    m.light(x+1.9*cos(AXIS), y+1.9*sin(AXIS), 23.9, 2.6, "ffc27a")


def rooftop(m):
    """Skylights, vents and cooling units on the flat roof, as seen from above."""
    a = radians(25)
    for x, y in ((21.4, 4.9), (20.6, 6.1), (14.0, 1.4), (13.2, 2.8), (12.4, 4.2), (9.2, -1.6), (-7.6, -1.8)):
        m.box(x, y, TOP, 1.1, 1.0, .35, UNIT, a, PANE, False)
    for x, y, w, d, h in ((7.6, 1.4, 2.4, 1.3, 1.1), (1.2, .4, 1.8, 1.5, 1.0), (2.2, -5.6, 1.1, 1.5, .9),
                          (-3.2, -8.8, 1.0, 1.0, .7), (-2.4, -4.8, 1.1, 1.1, .6)):
        m.box(x, y, TOP, w, d, h, UNIT, a, None, False)
    m.column(5.4, 2.2, TOP, .75, .9, UNIT, 12 if m.detail else 6)
    if m.detail:
        for x, y in ((4.2, -.6), (5.6, -1.4), (10.2, 2.2), (11.0, 1.2), (3.2, -2.4), (.6, -3.0), (-1.0, -6.6)):
            m.box(x, y, TOP, .75, .75, .55, UNIT, a, FRAME, False)
        m.beam((2.2, -5.0, TOP+.25), (7.0, .8, TOP+.25), .1, UNIT, 4)


def build(m):
    m.prism(WEDGE, 0, EAVE, BRICK, cap=False)
    south, north, rear = m.wall(SW, SE), m.wall(NE, NW), m.wall(NW, SW)
    # Bays run west to east on Front Street and east to west on Wellington.
    side(m, south, 0, [(4.6, 3, 1.95, True), (11.1, 1, 1.95, True), (17.5, 3, 1.95, True),
                       (24.9, 3, 2.05, True), (33.7, 1, 1.9, False)], (21.2,))
    side(m, north, 1, [(2.7, 1, 1.9, False), (9.2, 3, 1.95, True), (16.3, 2, 2.0, True),
                       (23.6, 3, 1.55, True), (32.8, 4, 2.0, True)], (12.6,))
    mansard(m, south, north)
    west(m, rear)
    for i, s in enumerate((4.6, 11.1, 17.5, 25.3)):
        dormer(m, south, 0, i*2, s, 1.7 if i == 1 else 2.3, lights=1 if i == 1 else 2)
    for i, s in enumerate((9.2, 16.3, 32.8)):
        dormer(m, north, 1, i*2, s)
    dormer(m, north, 1, 7, 23.6, 3.7, 23.0, 25.5, 3, .16)
    for s in (21.4, 25.8):
        x, y = north.xy(s, .05)
        north.box(s, EAVE, .62, .62, 2.9, PIER, .05)
        m.column(x, y, EAVE+2.9, .48, 1.5, COPPER, 4, .05, phase=north.angle+pi/4)
        finial(m, x, y, EAVE+4.3, .8)
    chimney(m, south, 7.9)
    chimney(m, north, 12.7)
    chimney(m, north, 19.7)
    entrance(m, north, 23.6)
    fire_escape(m, south, 25.0, 4.2, (6.9, 12.2, 15.6, 20.5))
    fire_escape(m, north, 20.9, 4.6, (6.9, 12.2, 15.6, 20.5))
    fire_escape(m, north, 31.8, 3.8, (6.9, 12.2, 15.6))
    tower(m)
    rooftop(m)
