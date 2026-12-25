"""Central Criminal Court, Old Bailey, City of London.

The domed 1907 building and the joined South Block of 1972. Local frame: -Y faces
Old Bailey, -X faces Newgate Street. Origin is the middle of the 1907 plan.
"""
from math import cos, hypot, pi, sin, tau
from art import (ashlar, brass, circle, edges, glass, metal, scale,
                 standing_seam, warm)

GROUND, UPPER, CORNICE, TOP = 6.7, 16.7, 19, 20.7


def bow(y):
    return -31.65-2.4*(1-((y-1.35)/19.85)**2)


# Newgate Street runs from the east corner to Old Bailey, one break per bay.
BREAKS = [21.2, 18, 14.65, 11.3, 7.95, 3.55, -.85, -5.25, -8.6, -11.95, -15.3, -18.5]
NEWGATE = [(bow(y), y) for y in BREAKS]
# Old Bailey: three windows, pediment, open colonnade, pediment, three windows.
PAVILION, PEDIMENT = 15, 9.3
CO0, CO1 = -31.7+PAVILION+PEDIMENT, 31.7-PAVILION-PEDIMENT
OUTLINE = [(31.7, -18.5), (31.7, 18.5), (-24.4, 20.9)] + NEWGATE
RECESSED = ([(CO0, -18.5), (CO0, -16.3), (CO1, -16.3), (CO1, -18.5)] + OUTLINE[:3] + NEWGATE[:5]
            + [(x+2.1, y) for x, y in NEWGATE[4:8]] + NEWGATE[7:])
SOUTH = [(31.7, -18.5), (82, -18.5), (82, 18.5), (31.7, 18.5)]
LOT = [(-32.4, -19.4), (82.2, -19.4), (82.2, 18.8), (31.9, 18.8), (-24.4, 21.2), (-32.2, 21.6)] + [
    (bow(y)-.9, y) for y in (18, 11.3, 3.55, -5.25, -11.95)]

PLACE = dict(name="Old Bailey", at=[-0.1017514, 51.5157218], angle=-98.859,
             group="attraction", view=[16, -2, 22, 18, 58, 128], detail=70,
             replace=[OUTLINE, SOUTH], lot=dict(ground=LOT, surface="plaza"))

STONE = ashlar("d8d2c3")
TRIM = ashlar("e9e4d7")
RUSTIC = ashlar("aaa598")
SHADE = ashlar("b3ad9f")
JOINT = ashlar("8b877d")
PALE = ashlar("d2cbbb")
REAR = ashlar("c0b9a8")
PANE = glass("34414b")
ROOM = warm("b89b70")
LEAD = standing_seam("777d7e")
ASPHALT = "6d6e6c"
COPPER = standing_seam("56685f")
RIB = metal("7f9488")
GOLD = brass("dfab3c")
IRON = metal("30353a")
SKYLIGHT = glass("61757d")
TX, TY = 0, -2


def offset(ring, d):
    """Grow a counterclockwise outline by d metres with mitred corners."""
    out = []
    for a, b, c in zip(ring[-1:]+ring[:-1], ring, ring[1:]+ring[:1]):
        n = []
        for p, q in ((a, b), (b, c)):
            w = hypot(q[0]-p[0], q[1]-p[1])
            n.append(((q[1]-p[1])/w, -(q[0]-p[0])/w))
        k = d/(1+n[0][0]*n[1][0]+n[0][1]*n[1][1])
        out.append((b[0]+k*(n[0][0]+n[1][0]), b[1]+k*(n[0][1]+n[1][1])))
    return out


def occupied(face, i, floor):
    return (face*7+i*5+floor*11+i*floor*3) % 13 < 3


def sash(m, wall, s, z, w, h, on, out=0, frame=TRIM):
    """A tall window. The close view adds its blocked surround and bars."""
    if m.detail:
        wall.panel(s, z-.3, w+.9, h+.75, frame, out+.05)
        for i in range(0, 5, 2):
            wall.box(s, z+h*i/5, w+1.3, .16, h/5, frame, out+.08)
        wall.box(s, z-.42, w+1.5, .5, .24, frame, out+.2)
    wall.panel(s, z, w, h, ROOM if on else PANE, out+.18)
    if m.detail:
        wall.panel(s, z, .09, h, TRIM, out+.21)
        wall.panel(s, z+h*.52, w, .09, TRIM, out+.21)


def archway(m, wall, s, z, w, h, on, out=0):
    if m.detail:
        wall.arch(s, z-.05, w+.9, h+.5, SHADE, out+.05, 8)
        wall.box(s, z+h-.1, .5, .35, .95, TRIM, out+.12)
    wall.arch(s, z, w, h, ROOM if on else PANE, out+.09, 8 if m.detail else 4)
    if m.detail:
        wall.panel(s, z+h*.56, w, .22, SHADE, out+.13)
        wall.panel(s, z, .1, h*.56, TRIM, out+.12)


def column(m, x, y, z, h, r):
    m.column(x, y, z+.35, r, h-.95, TRIM, 10 if m.detail else 6, upper=r*.86, cap=False)
    if m.detail:
        m.box(x, y, z, r*2.5, r*2.5, .35, TRIM, bottom=False)
        m.box(x, y, z+h-.6, r*2.7, r*2.1, .6, TRIM, top=False)


def pilaster(m, wall, s, w=.95):
    wall.box(s, GROUND+.4, w, .5, UPPER-GROUND-.4, TRIM, .1)
    if m.detail:
        wall.box(s, UPPER-.65, w+.35, .7, .6, TRIM, .14)


def body(m):
    m.prism(OUTLINE, 0, GROUND, RUSTIC)
    m.prism(RECESSED, GROUND, UPPER, STONE, cap=False)
    m.prism(OUTLINE, UPPER, CORNICE-.5, STONE, cap=ASPHALT, bottom=True)
    m.prism(offset(OUTLINE, .06), GROUND-.05, GROUND+.4, TRIM)
    # The rear and party walls carry no cornice.
    street = NEWGATE + [(31.7, -18.5)]
    lip = offset(OUTLINE, .85)
    lip = lip[3:] + lip[:1]
    lip[0], lip[-1] = (lip[0][0], 21.2), (31.7, lip[-1][1])
    inner = offset(OUTLINE, -1.1)
    inner = inner[3:] + inner[:1]
    band = lip + inner[::-1]
    m.prism(band, CORNICE-.5, CORNICE, TRIM, bottom=True)
    if m.detail:
        mid = offset(OUTLINE, .4)
        mid = mid[3:] + mid[:1]
        mid[0], mid[-1] = (mid[0][0], 21.2), (31.7, mid[-1][1])
        m.prism(mid+inner[::-1], CORNICE-.95, CORNICE-.5, SHADE, cap=False, bottom=True)
    # Balustrade. Solid piers at each bay, open balusters between them.
    line = offset(OUTLINE, -.35)
    line = line[3:] + line[:1]
    for k, (a, b) in enumerate(zip(line, line[1:])):
        wall = m.wall(a, b)
        marks = [0, wall.length] if k < len(line)-2 else [
            0, 3.75, 7.5, 11.25, 15, 24.3, 29.1, 33.9, 38.7, 48, 51.75, 55.5, 59.25, wall.length]
        for i, (p, q) in enumerate(zip(marks, marks[1:])):
            solid = k in (0, len(line)-3) or q-p > 7
            c, w = (p+q)/2, q-p
            if solid:
                wall.box(c, CORNICE, w, .55, TOP-CORNICE, STONE)
                continue
            wall.box(c, CORNICE, w, .5, .5, STONE)
            wall.box(c, TOP-.3, w, .55, .3, TRIM)
            wall.box(p, CORNICE, .95, .62, TOP-CORNICE+.05, STONE)
            if m.detail:
                n = int((w-1)/.5)
                for j in range(n):
                    m.column(*wall.xy(p+.5+(w-1)*(j+.5)/n), CORNICE+.5, .15, .9, TRIM, 3, cap=False)
            else:
                wall.panel(c, CORNICE+.5, w, .9, SHADE, 0)
    # Plain parapets on the yard and South Block sides.
    for a, b in zip(OUTLINE[:3], OUTLINE[1:4]):
        wall = m.wall(a, b)
        wall.box(wall.length/2, CORNICE-.5, wall.length, .5, 1.3, REAR, -.25)


def old_bailey(m):
    wall = m.wall((-31.7, -18.5), (31.7, -18.5))
    if m.detail:
        for z in (1.1, 2.2, 3.3, 4.4, 5.5):
            for a, b in ((0, 28.2), (35.2, 63.4)):
                wall.panel((a+b)/2, z, b-a, .09, JOINT, .03)
        for z in range(8, 17):
            for a, b in ((0, 15), (48.4, 63.4)):
                wall.panel((a+b)/2, z, b-a, .06, SHADE, .03)
    for side, start in enumerate((0, 63.4-PAVILION)):
        for i in range(3):
            s = start+3.6+i*3.9
            archway(m, wall, s, 1.5, 1.75, 4.1, occupied(side, i, 0))
            sash(m, wall, s, 8.1, 1.6, 3.3, occupied(side, i, 1))
            sash(m, wall, s, 13.1, 1.6, 2.4, occupied(side, i, 2))
    for side, c in enumerate((PAVILION+PEDIMENT/2, 63.4-PAVILION-PEDIMENT/2)):
        archway(m, wall, c, 1.3, 2.5, 4.7, side == 1)
        sash(m, wall, c, 8.2, 1.9, 3.7, side == 0, .1)
        sash(m, wall, c, 14, 1.5, 1.9, False, .1)
        for t in (-3.75, -2.45, 2.45, 3.75):
            column(m, *wall.xy(c+t, .35), GROUND+.4, UPPER-GROUND-.4, .52)
        wall.box(c, GROUND-.3, PEDIMENT, 1.7, .7, TRIM, .3)
        wall.box(c, UPPER, PEDIMENT, 1.5, CORNICE-UPPER, TRIM, .3)
        # Triangular gable over the bay, with a real depth onto the roof.
        w = PEDIMENT/2+.75
        f = [wall.pt(c-w, CORNICE, 1.5), wall.pt(c+w, CORNICE, 1.5), wall.pt(c, CORNICE+2.9, 1.5)]
        b = [wall.pt(c-w, CORNICE, -2.4), wall.pt(c+w, CORNICE, -2.4), wall.pt(c, CORNICE+2.9, -2.4)]
        m.tri(*f, STONE)
        m.tri(b[1], b[0], b[2], STONE)
        m.quad(f[1], b[1], b[2], f[2], LEAD)
        m.quad(b[0], f[0], f[2], b[2], LEAD)
        m.quad(b[0], b[1], f[1], f[0], TRIM)
        for p in f[:2]:
            m.beam(p, f[2], .27, TRIM, 4)
        m.beam(f[0], f[1], .27, TRIM, 4)
        if m.detail:
            wall.box(c, 12.2, 3.1, .9, .3, TRIM, .4)
            wall.arch(c, 12.4, 2.7, 1.35, TRIM, .55, 8)
            wall.box(c, 7.1, 3.6, 1.1, .25, TRIM, .8)
            for j in range(9):
                m.beam(wall.pt(c-1.6+j*.4, 7.35, 1.25), wall.pt(c-1.6+j*.4, 8.2, 1.25), .035, IRON, 3)
            m.beam(wall.pt(c-1.65, 8.2, 1.25), wall.pt(c+1.65, 8.2, 1.25), .05, IRON, 3)
            wall.box(c, CORNICE+.5, 1.1, .35, 1.3, TRIM, 1.55)
    # Colonnade in front of the recessed wall.
    back = m.wall((CO0, -16.3), (CO1, -16.3))
    for i in range(3):
        s = back.length*(i+.5)/3
        sash(m, back, s, 8.2, 1.9, 3.7, i == 1)
        sash(m, back, s, 13.4, 1.7, 2, i == 0)
    for i in (1, 2):
        for t in (-.68, .68):
            column(m, *wall.xy(PAVILION+PEDIMENT+back.length*i/3+t, -.7), GROUND+.4, UPPER-GROUND-.4, .52)
    # Main entrance: deep arch, blocked jambs, hood and a plain sculpture mass.
    for t in (-4.9, 4.9):
        archway(m, wall, 31.7+t, 1.5, 1.7, 4, False)
    wall.box(31.7, 0, 5.6, .8, 6.5, RUSTIC, .4)
    wall.arch(31.7, .1, 2.7, 4.7, IRON, .85, 8)
    if m.detail:
        for t in (-2.1, 2.1):
            for i in range(4):
                wall.box(31.7+t, .3+i*1.4, 1.15, .3, .75, SHADE, .85)
        wall.panel(31.7, .1, 1.9, 2.7, warm("9a744c"), .9)
        wall.panel(31.7, .1, .08, 2.7, IRON, .94)
    wall.box(31.7, 6.4, 6.2, 1.5, .4, TRIM, .6)
    # Three seated allegorical figures, 1907, reduced to rough forms.
    for t, h in ((-1.75, 1.5), (0, 2.5), (1.75, 1.5)):
        x, y = wall.xy(31.7+t, .75)
        if m.detail:
            m.ellipsoid(x, y, 6.8+h*.36, .72, .55, h*.42, TRIM, 7, 4)
            m.ellipsoid(x, y, 6.8+h*.88, .25, .25, .32, TRIM, 6, 4)
        else:
            m.column(x, y, 6.8, .7, h, TRIM, 4, upper=.2)
    for t in (-3.4, 3.4):
        m.light(*wall.xy(31.7+t, 1.3), 3, 6, "ffc98a", m.detail)


def newgate(m):
    faces = [m.wall(a, b) for a, b in zip(NEWGATE, NEWGATE[1:])]
    for k, wall in enumerate(faces):
        c = wall.length/2
        if m.detail:
            for z in (1.1, 2.2, 3.3, 4.4, 5.5):
                wall.panel(c, z, wall.length, .09, JOINT, .03)
        if k in (0, 10):
            if m.detail:
                for z in range(8, 17):
                    wall.panel(c, z, wall.length, .06, SHADE, .03)
            continue
        archway(m, wall, c, 1.5, 1.75, 4.1, occupied(3, k, 0))
        if 4 <= k <= 6:
            back = m.wall(*[(x+2.1, y) for x, y in (NEWGATE[k], NEWGATE[k+1])])
            sash(m, back, c, 8.1, 1.7, 3.3, k == 4)
            sash(m, back, c, 13.2, 1.6, 2.2, k == 6)
        else:
            sash(m, wall, c, 8.1, 1.6, 3.3, occupied(3, k, 1))
            sash(m, wall, c, 13.1, 1.6, 2.4, occupied(3, k, 2))
            pilaster(m, wall, .05)
            pilaster(m, wall, wall.length-.05)
    for k in (5, 6):
        for t in (-.68, .68):
            column(m, *faces[k].xy(t, -.7), GROUND+.4, UPPER-GROUND-.4, .52)
    if m.detail:
        faces[5].box(2.2, 7.1, 3.4, 1.1, .25, TRIM, .4)
        door = faces[9]
        door.box(1.7, 0, 2.5, .7, 3.9, TRIM, .35)
        door.panel(1.7, .1, 1.2, 2.8, IRON, .75)


def rear(m):
    wall = m.wall((31.7, 18.5), (-24.4, 20.9))
    for f, (z, h) in enumerate(((1.5, 3), (8, 3), (13, 2.4))):
        for i in range(13):
            wall.panel(3+i*4.2, z, 1.5, h, ROOM if occupied(5, i, f) else PANE, .08)
            if m.detail:
                wall.box(3+i*4.2, z-.25, 1.9, .3, .2, TRIM, .1)


def tower(m):
    n = 32 if m.detail else 14

    def octagon(half, cut):
        return [(TX+x, TY+y) for x, y in (
            (-half+cut, -half), (half-cut, -half), (half, -half+cut), (half, half-cut),
            (half-cut, half), (-half+cut, half), (-half, half-cut), (-half, -half+cut))]

    base = octagon(8.5, 2.1)
    m.prism(base, CORNICE-.5, 25.7, RUSTIC, cap=False)
    m.prism(offset(base, .3), 25.7, 26.1, TRIM, bottom=True)
    m.prism(offset(base, -.15), 26.1, 27.4, STONE, cap=TRIM)
    for i in (0, 2, 4, 6):
        wall = m.wall(base[i], base[i+1])
        c = wall.length/2
        if m.detail:
            wall.arch(c, 20.9, 5, 3.3, SHADE, .05, 10)
            wall.box(c, 23.6, .7, .4, 1.4, TRIM, .12)
        wall.arch(c, 21.1, 4, 2.6, PANE, .1, 10 if m.detail else 5)
    if m.detail:
        for a, b in edges(base):
            wall = m.wall(a, b)
            for j in range(6):
                wall.panel(wall.length/2, 19.6+j, wall.length, .09, JOINT, .03)
    # Open Ionic stage around a round core. Four corner piers carry scrolls.
    m.column(TX, TY, 27.4, 5.9, 6.6, STONE, n, cap=False)
    for q in range(4):
        a = pi/4+q*pi/2
        c, s = cos(a), sin(a)
        m.box(TX+8.35*c, TY+8.35*s, 27.4, 2, 2.7, 6.6, STONE, a, top=False)
        for t in (-.85, .85):
            m.box(TX+9.4*c-t*s, TY+9.4*s+t*c, 27.4, .35, .8, 6.6, TRIM, a, top=False)
        m.box(TX+8.5*c, TY+8.5*s, 34, 3, 3.7, 1.55, TRIM, a)
        for t in (-.42, 0, .42):
            column(m, TX+7.75*cos(q*pi/2+t), TY+7.75*sin(q*pi/2+t), 27.4, 6.6, .44)
        if m.detail:
            for t in (-.21, .21):
                b = q*pi/2+t
                wall = m.wall((TX+5.95*cos(b)+.6*sin(b), TY+5.95*sin(b)-.6*cos(b)),
                              (TX+5.95*cos(b)-.6*sin(b), TY+5.95*sin(b)+.6*cos(b)))
                wall.panel(.6, 28.6, 1.1, 3.6, SHADE, .04)
        # Scroll buttress, a curved profile extruded across the diagonal.
        profile = [(6.2, 35.5), (9.5, 35.5), (9.75, 36.4), (9.2, 37.2), (8.4, 37.45),
                   (7.7, 38.2), (7.4, 39.4), (7.35, 40.3), (6.2, 40.3)]
        if not m.detail:
            profile = [profile[i] for i in (0, 1, 3, 5, 7, 8)]
        sides = [[(TX+r*c-t*s, TY+r*s+t*c, z) for r, z in profile] for t in (-.95, .95)]
        for i in range(len(profile)):
            j = (i+1) % len(profile)
            m.quad(sides[0][i], sides[0][j], sides[1][j], sides[1][i], STONE)
        for side, flip in zip(sides, (False, True)):
            for i in range(1, len(profile)-1):
                p, o = side[i], side[i+1]
                m.tri(side[0], *((o, p) if flip else (p, o)), STONE)
        if m.detail:
            for t in (-1, 1):
                ring = [(TX+(8.6+.55*cos(e))*c-t*s, TY+(8.6+.55*cos(e))*s+t*c, 36.45+.55*sin(e))
                        for e in [tau*i/8 for i in range(8)]]
                m.rail(ring, .06, SHADE, 3, True)
    m.lathe(TX, TY, [(5.9, 34), (8.4, 34), (8.4, 35.1), (8.85, 35.2), (8.85, 35.55), (7.3, 35.6),
                     (7.3, 37.1), (6.95, 37.2), (6.95, 40.3), (7.5, 40.4), (7.5, 40.9), (6.9, 41),
                     (6.9, 41.5)], TRIM, n)
    for q in range(4):
        for t in (-.31, 0, .31):
            b = q*pi/2+t
            c, s = cos(b), sin(b)
            wall = m.wall((TX+6.98*c+.8*s, TY+6.98*s-.8*c), (TX+6.98*c-.8*s, TY+6.98*s+.8*c))
            if m.detail:
                wall.panel(.8, 38, 1.5, 1.7, STONE, .06)
            wall.panel(.8, 38.2, 1.05, 1.25, PANE, .1)
    # Copper dome, slightly taller than a hemisphere, with raised ribs.
    steps = 7 if m.detail else 4

    def shell(t, extra=0):
        return (6.7+extra)*cos(t), 41.5+(7.7+extra)*sin(t)
    last = 1.29
    m.lathe(TX, TY, [shell(last*i/steps) for i in range(steps+1)], COPPER, n)
    count = 16 if m.detail else 7
    for i in range(count):
        a = tau*(i+.5)/count
        path = [shell(last*j/steps, .04) for j in range(steps+1)]
        m.rail([(TX+r*cos(a), TY+r*sin(a), z) for r, z in path], .13, RIB, 3)
    lantern(m)


def lantern(m):
    n = 12 if m.detail else 8
    m.lathe(TX, TY, [(2.25, 48.7), (2.25, 49.4), (1.9, 49.5), (1.9, 49.75), (0, 49.75)], TRIM, n)
    m.box(TX, TY, 49.7, 1.35, 1.35, 2.6, STONE, top=False)
    for q in range(4):
        a = pi/4+q*pi/2
        m.column(TX+1.5*cos(a), TY+1.5*sin(a), 49.7, .24, 2.6, TRIM, 6 if m.detail else 4, cap=False)
        if m.detail:
            b = q*pi/2
            wall = m.wall((TX+.7*cos(b)+.4*sin(b), TY+.7*sin(b)-.4*cos(b)),
                          (TX+.7*cos(b)-.4*sin(b), TY+.7*sin(b)+.4*cos(b)))
            wall.arch(.4, 49.9, .7, 2.1, IRON, .04, 6)
    m.box(TX, TY, 52.3, 3.1, 3.1, .4, TRIM)
    for z, r, top, u in ((52.7, 1.75, 53.4, 1.15), (53.4, 1.15, 54.2, .9)):
        m.column(TX, TY, z, r, top-z, RIB, 4, upper=u, cap=False, phase=pi/4)
    m.box(TX, TY, 54.2, 1.9, 1.9, .3, TRIM)
    # Lady Justice, 1906, facing Old Bailey. Sword to the north, scales south.
    k, rows = (10, 6) if m.detail else (6, 4)
    m.ellipsoid(TX, TY, 55.35, .95, .95, .92, GOLD, k, rows)
    m.lathe(TX, TY, [(.5, 56.1), (.42, 57.2), (.3, 58), (.4, 58.7), (.13, 59.05), (0, 59.05)], GOLD, 8 if m.detail else 5)
    m.ellipsoid(TX, TY, 59.33, .21, .23, .3, GOLD, 6, 4)
    m.beam((TX-.3, TY, 58.75), (TX-1.6, TY, 59.1), .12, GOLD, 4)
    m.beam((TX+.3, TY, 58.75), (TX+1.6, TY, 58.6), .12, GOLD, 4)
    m.beam((TX-1.6, TY, 58.8), (TX-1.6, TY, 61), .075, GOLD, 4, r2=.03)
    m.beam((TX+1.6, TY-.75, 58.65), (TX+1.6, TY+.75, 58.65), .05, GOLD, 4)
    for t in (-.7, .7):
        m.column(TX+1.6, TY+t, 57.95, .3, .1, GOLD, 8 if m.detail else 4)
        if m.detail:
            m.beam((TX+1.6, TY+t, 58.65), (TX+1.6, TY+t, 58), .025, GOLD, 3)
            m.beam((TX-1.95, TY, 59.2), (TX-1.25, TY, 59.2), .05, GOLD, 4)
    if m.detail:
        for i in range(5):
            a = pi*i/4
            m.beam((TX+.16*cos(a), TY, 59.5+.1*sin(a)), (TX+.42*cos(a), TY, 59.5+.4*sin(a)), .035, GOLD, 3, r2=.01)


def roof(m):
    z = CORNICE-.5

    def rooflight(x, y, w, d, h, rise):
        m.box(x, y, z, w, d, h, STONE, top=LEAD, bottom=False)
        ring = [(x-w*.38, y-d*.38), (x+w*.38, y-d*.38), (x+w*.38, y+d*.38), (x-w*.38, y+d*.38)]
        m.prism(ring, z+h+.03, z+h+rise, SKYLIGHT, roof=scale(ring, .12, x, y))
        if m.detail:
            for (a, b), (c, e) in zip(ring, scale(ring, .12, x, y)):
                m.beam((a, b, z+h+.06), (c, e, z+h+rise+.03), .07, TRIM, 3)
    # Stone lanterns either side of the tower, then the four courts behind it.
    rooflight(-13.6, -2, 8.2, 9.5, 2.6, 1.7)
    rooflight(13.6, -2, 8.2, 9.5, 2.6, 1.7)
    for x in (-19, -6.5, 6.5, 19):
        rooflight(x, 12.4, 8.5, 6.4, 1.3, 1.4)
    # Slate ranges behind the street parapets, low enough to stay hidden there.
    for x, w in ((-22.2, 9), (24.5, 9)):
        ring = [(x-w/2, -14.5), (x+w/2, -14.5), (x+w/2, 6), (x-w/2, 6)]
        top = [(x-.3, -11), (x+.3, -11), (x+.3, 2.5), (x-.3, 2.5)]
        m.prism(ring, z, z+2.7, LEAD, roof=top)
    m.box(1.5, 8.2, z, 1.5, 1.1, 4.4, "9d7053", top=SHADE, bottom=False)
    for x, y, w, d, h in ((26.7, 13, 3.2, 2.6, 1.5), (-26.6, 13.6, 2.6, 3.6, 1.6), (12.8, 7.2, 2.2, 1.6, 1.2)):
        m.box(x, y, z, w, d, h, "7e8381", bottom=False)
        if m.detail:
            m.column(x, y, z+h, .55, .25, IRON, 8)
    # Flagpole on the middle of the Newgate Street front. Plain flag.
    x, y = bow(1.35)+2.4, 1.35
    m.column(x, y, z, .15, 12.7, "eceae3", 6 if m.detail else 4, upper=.07)
    a, b, c, e = (x, y+.1, 29.1), (x+.4, y+2.8, 28.8), (x+.4, y+2.8, 30.4), (x, y+.1, 30.7)
    m.quad(a, b, c, e, "38537c")
    m.quad(e, c, b, a, "38537c")
    if m.detail:
        for u, v in ((3, 2.5), (3, -2.5), (-1, 0)):
            m.wire((x, y, 25.6), (x+u, y+v, z+.1), .02, IRON)


def south_block(m):
    """McMorran and Whitby's extension: sheer stone, tall strips, arched attic."""
    street, attic = 21.4, 26.8
    m.prism(SOUTH, 0, street, PALE, cap=TRIM)
    upper = [(31.7, -18), (81.6, -18), (81.6, 18.1), (31.7, 18.1)]
    m.prism(upper, street, attic, PALE, cap=ASPHALT)
    wall, top = m.wall(*SOUTH[:2]), m.wall(*upper[:2])
    bay = wall.length/6
    for i in range(7):
        # Broad piers leave each stack of windows in a shallow slot.
        a, b = max(0, i*bay-bay/2+1.6), min(wall.length, i*bay+bay/2-1.6)
        wall.box((a+b)/2, 0, b-a, .55, 17.7, PALE, .27)
    for i in range(6):
        c = bay*(i+.5)
        for f, (z, h) in enumerate(((3.6, 4.5), (9, 2.2), (12, 1.7), (14.6, 2.2))):
            tint = ROOM if (i*5+f*3) % 11 < 2 else PANE
            if m.detail:
                wall.arch(c, z, 2.4, h+.5, tint, .06, 4)
                for t in (-.4, .4):
                    wall.panel(c+t, z, .07, h-.5, TRIM, .1)
            else:
                wall.panel(c, z, 2.4, h, tint, .06)
        for t in (-1.35, 1.35):
            top.panel(c+t, 22.2, 1.9, 3.3, SHADE if m.detail else PANE, .05)
            if m.detail:
                top.arch(c+t, 22.4, 1.6, 1.1, PANE, .1, 4)
                top.arch(c+t, 24, 1.6, 1.8, IRON, .1, 4)
        if m.detail:
            wall.box(c, 16.9, 3.3, .5, .8, TRIM, .3)
            for j in range(5):
                wall.panel(bay*(i+(j+.5)/5), 19.2, .3, .65, IRON, .04)
            if i in (0, 2, 3, 5):
                wall.panel(c, .1, 1.8, 2.5, IRON, .07)
            wall.box(c, 2.7, 3.2, .7, .45, TRIM, .35)
    back = m.wall(*SOUTH[2:])
    for f in range(3):
        for i in range(8):
            back.panel(4+i*6.1, 4+f*5.4, 2.2, 2.6, ROOM if occupied(8, i, f) else PANE, .07)
    m.box(58, 3, attic, 24, 11, 1.6, SHADE, top=LEAD, bottom=False)
    for edge in m.walls(upper):
        edge.box(edge.length/2, attic, edge.length, .45, .8, TRIM, -.23)
    m.box(39, 9, attic, 7, 5, 1.2, SHADE, top=LEAD, bottom=False)
    m.box(76, -6, attic, 4, 8, 1.2, SHADE, top=LEAD, bottom=False)
    if m.detail:
        for x in (50, 58, 66):
            m.column(x, 3, attic+1.6, 1.1, .4, IRON, 8)


def build(m):
    body(m)
    old_bailey(m)
    newgate(m)
    rear(m)
    tower(m)
    roof(m)
    south_block(m)
