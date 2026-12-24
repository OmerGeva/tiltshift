"""Tillman Hall (the Main Building, "Old Main") with its attached auditorium.

Local axes follow the building: +X is the clock tower front, +Y runs toward
Bowman Field. Plan and roof heights come from USGS 3DEP returns. Openings,
mouldings and materials are interpreted from reference photographs.
"""
from math import pi, sin, cos
from art import Paint, brick, ashlar, glass, warm, washed, standing_seam, shingle, metal, lit
from details import hip

PLACE = {'name': 'Tillman Hall',
 'at': [-82.8373492, 34.6799567],
 'angle': -7,
 'group': 'attraction',
 'view': [-4, 5, 13, 18.35, 60, 238],
 'detail': 60,
 'replace': [],
 'anchor': [11.85, .18, 45.5]}

RED = brick("9c4a39")
DEEP = brick("7f372c")
STONE = ashlar("c39a80")
WHITE = "efeee8"
SLATE = shingle("454a52")
DECK = "b4babd"
LEAD = standing_seam("7d868c")
PANE = glass("6f9296")
DARK = glass("2c3437")
ROOM = warm("8a8468")

EAVE = 16.4
TX, TY = 11.85, .18


class Rooms:
    """The same few occupied rooms at both detail levels."""
    def __init__(self):
        self.i = 0

    def pane(self):
        self.i += 1
        return ROOM if (self.i*37+self.i//5*11) % 17 < 3 else PANE


def opening(w, s, z, width, h, fill, arched=False, lights=1, transom=False, out=.06):
    """White timber sash. One lit or dark panel remains at a distance."""
    m = w.model
    if not m.detail:
        w.panel(s, z, width, h, fill, out)
        return
    f = .13
    if arched:
        w.arch(s, z-f, width+2*f, h+2*f, WHITE, out, 6)
        w.arch(s, z, width, h, fill, out+.05, 6)
    else:
        w.panel(s, z-f, width+2*f, h+2*f, WHITE, out)
        w.panel(s, z, width, h, fill, out+.05)
        w.panel(s, z+h+f, width+.5, .24, STONE, out+.02)
    for i in range(1, lights):
        w.panel(s-width/2+width*i/lights, z, .2, h, WHITE, out+.1)
    w.panel(s, z+h*(.44 if transom else .5), width, .1, WHITE, out+.1)
    if transom:
        w.panel(s, z+h*.76, width, .17, WHITE, out+.1)
    w.box(s, z-.36, width+.45, .3, .2, STONE, out)


def fan(w, s, z, r, fill, out=.06, bars=3, rim=.2):
    """Half-round window standing on a flat sill."""
    m = w.model
    n = 12 if m.detail else 6

    def half(radius, tint, d, base):
        for i in range(n):
            m.tri(w.pt(s, base, d), w.pt(s+radius*cos(pi*i/n), base+radius*sin(pi*i/n), d),
                  w.pt(s+radius*cos(pi*(i+1)/n), base+radius*sin(pi*(i+1)/n), d), tint)
    if m.detail:
        half(r+rim, WHITE, out, z)
        for i in range(1, bars):
            x = -r+2*r*i/bars
            w.panel(s+x, z, .17, (r*r-x*x)**.5, WHITE, out+.1)
        w.panel(s, z-.1, 2*(r+rim), .22, WHITE, out+.11)
    half(r, fill, out+.05, z)


def ring_arch(w, s, z, r, thick, tint, out, n=12):
    """Flat ring of voussoirs over an arch."""
    for i in range(n):
        a, b = pi*i/n, pi*(i+1)/n
        w.model.quad(w.pt(s+r*cos(a), z+r*sin(a), out), w.pt(s+(r+thick)*cos(a), z+(r+thick)*sin(a), out),
                     w.pt(s+(r+thick)*cos(b), z+(r+thick)*sin(b), out), w.pt(s+r*cos(b), z+r*sin(b), out), tint)


def block(m, x0, x1, y0, y1, z, top, tint, cap=False):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, tint, top=cap, bottom=False)


def cross_gable(m, wall, s, base, half, rise, back, face, over=.3, out=.12, rake=WHITE):
    """Gable flush with a wall, running back into the main roof."""
    a, b, c = wall.pt(s-half, base, out), wall.pt(s+half, base, out), wall.pt(s, base+rise, out)
    m.tri(a, b, c, face)
    k = 1+over/half
    f = out+over
    drop = rise*over/half
    top, rear = wall.pt(s, base+rise+.08, f), wall.pt(s, base+rise+.08, -back)
    left, lback = wall.pt(s-half*k, base-drop+.08, f), wall.pt(s-half*k, base-drop+.08, -back)
    right, rback = wall.pt(s+half*k, base-drop+.08, f), wall.pt(s+half*k, base-drop+.08, -back)
    m.quad(left, top, rear, lback, SLATE)
    m.quad(top, right, rback, rear, SLATE)
    # White raking boards keep the gable crisp from the lawn.
    t = .42
    for foot, sign in ((left, -1), (right, 1)):
        low = wall.pt(s+sign*half*k, base-drop+.08-t, f)
        peak = wall.pt(s, base+rise+.08-t, f)
        if sign < 0:
            m.quad(low, peak, top, foot, rake)
        else:
            m.quad(peak, low, foot, top, rake)


def dormer(m, wall, s, base, width, eave, top, back, fill):
    """White timber dormer with a small hipped roof."""
    h = width/2
    m.box(*wall.xy(s, -back/2), base, width, back, eave-base, WHITE, wall.angle, top=False, bottom=False)
    e = h+.3
    a, b = wall.pt(s-e, eave, .3), wall.pt(s+e, eave, .3)
    c, d = wall.pt(s+e, eave, -back), wall.pt(s-e, eave, -back)
    p, q = wall.pt(s, top, -h), wall.pt(s, top, -back-.8)
    m.tri(a, b, p, SLATE)
    m.quad(b, c, q, p, SLATE)
    m.quad(d, a, p, q, SLATE)
    opening(wall, s, base+.75, width*.46, eave-base-1.15, fill, lights=2)
    if m.detail:
        wall.box(s, eave-.22, width+.6, .3, .22, WHITE, .16)


FLOORS = ((1.5, 3.05), (6.25, 3.2), (10.85, 3.35))


def column_of(w, s, width, rooms, lights=1, arched=False, transom=False, floors=(0, 1, 2)):
    for i in floors:
        z, h = FLOORS[i]
        last = i == 2
        opening(w, s, z, width, h+(.35 if last and (arched or transom) else 0), rooms.pane(),
                arched=arched and last, lights=lights, transom=transom and last)


def trim_wall(w, base=0, cornice=True):
    """Water table, sill course and the white eaves cornice."""
    mid = w.length/2
    if cornice:
        w.box(mid, EAVE-.75, w.length+.3, .5, .75, WHITE, .15)
    if w.model.detail:
        w.box(mid, base+.55, w.length+.1, .2, .3, STONE, .05)
        w.panel(mid, 10.05, w.length, .24, STONE, .05)


def main_block(m, rooms):
    block(m, -16.9, 13.35, -10.2, 10.2, -1.2, EAVE, RED)
    for s in (-1, 1):
        block(m, -17.05, 14.65, *sorted((10.05*s, 20.55*s)), -1.2, EAVE, RED)
        hip(m, -1.2, 15.3*s, EAVE, 32.4, 11.2, 5.35, SLATE, ridge=21.8)
        # Metal ventilator where the ridges cross.
        n = 10 if m.detail else 6
        m.column(-1.85, 15.25*s, 21.4, .62, 1.75, metal("b5bcc0"), n, cap=False)
        m.column(-1.85, 15.25*s, 23.15, .8, 2.3, metal("c5cbce"), n, upper=.05, cap=False)
    # Nearly flat upper deck, then the steep slate skirts.
    for a, b in ((-13, -1.85), (-1.85, 9)):
        za, zb = (20.25, 21.85) if a == -13 else (21.85, 20.25)
        m.quad((a, -15.3, za), (b, -15.3, zb), (b, 15.3, zb), (a, 15.3, za), DECK)
    m.quad((9, -15.3, 20.25), (13.75, -15.3, EAVE), (13.75, 15.3, EAVE), (9, 15.3, 20.25), SLATE)
    # The rear skirt starts higher between the end pavilions.
    m.quad((-17.2, -10.1, 18.35), (-13, -10.1, 20.25), (-13, 6.8, 20.25), (-17.2, 6.8, 18.35), SLATE)
    m.tri((-17.2, -10.1, EAVE), (-13, -10.1, 20.25), (-17.2, -10.1, 18.35), SLATE)
    for a, b in ((-15.3, -10.1), (12.3, 15.3)):
        m.quad((-17.3, a, EAVE), (-13, a, 20.25), (-13, b, 20.25), (-17.3, b, EAVE), SLATE)
    block(m, -16.9, -13, -10, 6.8, EAVE, 18.3, RED)
    block(m, -16.8, -13, -1.5, 1.5, 18, 20.15, RED, DECK)
    block(m, -17.7, -13, 6.7, 12.4, EAVE, 20.25, RED, DECK)

    # Tower front. The two end pavilions carry small white pediments.
    for s in (-1, 1):
        y0, y1 = sorted((10.05*s, 20.55*s))
        w = m.wall((14.65, y0), (14.65, y1))
        trim_wall(w)
        c = 5.25
        w.box(c, -1.2, 3.7, .7, EAVE+.45, RED, .05)
        for u in (1.45, 9.05):
            column_of(w, u, 1.05, rooms, arched=True)
        bay = m.wall((15.05, y0), (15.05, y1))
        for i, (z, h) in enumerate(FLOORS):
            opening(bay, c, z, 2.3, h+(.6 if i == 2 else 0), rooms.pane(), lights=2, transom=i == 2)
        w.box(c, EAVE-.75, 4.4, .75, .85, WHITE, .5)
        cross_gable(m, w, c, EAVE, 3.1, 3.4, 4, WHITE, out=.5)
        fan(w, c, EAVE+.55, .75, PANE, out=.56, bars=1, rim=.14)
        if m.detail:
            for u in (c-1.75, c+1.75):
                w.box(u, 10.2, .5, .3, 5.5, RED, .45)
                w.box(u, 13.7, .6, .36, .3, STONE, .45)
        # Recessed centre beside the tower, under one dormer.
        y0, y1 = sorted((3.4*s, 10.05*s))
        w = m.wall((13.35, y0), (13.35, y1))
        trim_wall(w)
        mid = abs(6.5*s-y0)
        column_of(w, mid, 2.05, rooms, lights=2)
        for u in (mid-2.3, mid+2.3):
            column_of(w, u, .95, rooms)
        dormer(m, w, mid, EAVE-.1, 3.1, 19.1, 20.9, 3.6, rooms.pane())

    # Field side. The auditorium covers the lower western part.
    w = m.wall((14.65, 20.55), (-17.05, 20.55))
    trim_wall(w)
    for u in (12.4, 9.1, 5.8):
        column_of(w, 14.65-u, 1.1, rooms, arched=True)
    for u in (1.1, -4.8, -9.4, -12.6, -15.4):
        column_of(w, 14.65-u, 1.1, rooms, arched=True, floors=(2,))
    cross_gable(m, w, 16.5, EAVE, 5.1, 5.35, 5.4, RED)
    fan(w, 16.5, EAVE+.75, 1.9, PANE, out=.18)
    dormer(m, w, 14.65-7.3, EAVE-.1, 2.8, 19.2, 20.6, 2.6, rooms.pane())
    cross_gable(m, w, 27.1, EAVE, 2.4, 2.5, 3, WHITE)
    fan(w, 27.1, EAVE+.35, 1.1, PANE, out=.18)

    # Opposite end, with a projecting gabled bay.
    w = m.wall((-17.05, -20.55), (14.65, -20.55))
    trim_wall(w)
    for u in (-15.4, -12.3, 8.6, 12.3):
        column_of(w, u+17.05, 1.1, rooms, arched=True)
    block(m, -10, 6.1, -22.9, -20, -1.6, 16, RED, SLATE)
    f = m.wall((-10, -22.9), (6.1, -22.9))
    f.box(f.length/2, 15.45, f.length+.5, .5, .6, WHITE, .1)
    block(m, -6.75, 2.85, -23.1, -20, 15, EAVE, RED)
    g = m.wall((-10, -23.1), (6.1, -23.1))
    cross_gable(m, g, 8.05, EAVE, 4.8, 5.35, 8, RED, out=.05)
    for u in (2, 14.1):
        column_of(f, u, 1.1, rooms)
    for i in (0, 1):
        opening(f, 8.05, FLOORS[i][0], 3.6, FLOORS[i][1], rooms.pane(), lights=3)
    opening(f, 8.05, 10.85, 3, 3.6, rooms.pane(), lights=3)
    fan(g, 8.05, 16.9, 1.65, PANE, out=.12)
    if m.detail:
        f.box(8.05, -.3+.55, f.length, .2, .3, STONE, .05)
        ring_arch(g, 8.05, 16.9, 1.95, .35, STONE, .1)

    # Rear, plain punched windows.
    w = m.wall((-17.05, -10.05), (-17.05, -20.55))
    trim_wall(w)
    for u in (2, 5.25, 8.5):
        column_of(w, u, 1.1, rooms)
    w = m.wall((-16.9, 1.5), (-16.9, -10.05))
    for u in (2, 4.9, 7.8, 10.4):
        column_of(w, u, 1.1, rooms)
    w.box(w.length/2, 17.85, w.length, .4, .5, WHITE, .12)
    w = m.wall((-17.05, 20.55), (-17.05, 12.5))
    trim_wall(w)
    for u in (2.3, 5.6):
        column_of(w, u, 1.1, rooms, floors=(2,))


def tower(m, rooms):
    def slab(z, w, h, tint, cap=None):
        m.box(TX, TY, z, w, w, h, tint, top=cap)
    # Wider entrance stage and its metal skirt.
    a, b = 3.45, 3.12
    m.box(TX, TY, -1.2, 2*a, 2*a, 16.6, RED, top=False, bottom=False)
    slab(15.05, 7.5, .5, WHITE)
    base = [(TX-a, TY-a), (TX+a, TY-a), (TX+a, TY+a), (TX-a, TY+a)]
    shaft = [(TX-b, TY-b), (TX+b, TY-b), (TX+b, TY+b), (TX-b, TY+b)]
    m.prism(base, 15.55, 16.5, LEAD, cap=False, roof=shaft)
    m.prism(shaft, 15.6, 33.75, RED, cap=False)
    slab(16.5, 6.5, .3, STONE)
    slab(22.55, 6.52, .35, STONE)
    slab(27.55, 6.52, .32, STONE)
    slab(29.4, 6.55, 1.65, WHITE)
    slab(31.05, 7.25, .42, WHITE)
    slab(33.7, 6.6, .75, WHITE)
    slab(34.45, 7.1, .4, WHITE)
    slab(34.85, 7.65, .37, WHITE)
    # Bell-cast pyramid measured from the roof returns.
    rings = [(3.82, 35.22), (2.95, 35.7), (2.4, 36.8), (1.12, 40.1), (.36, 42.2)]
    for (r, z), (q, t) in zip(rings, rings[1:]):
        lo = [(TX+i*r, TY+j*r) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        hi = [(TX+i*q, TY+j*q) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        m.prism(lo, z, t, LEAD, cap=False, roof=hi)
    m.column(TX, TY, 42.3, .5, .75, WHITE, 6, upper=.1)
    m.column(TX, TY, 42.9, .09, 1.35, "39424a", 5, upper=.02)
    if m.detail:
        m.ellipsoid(TX, TY, 43.35, .22, .22, .22, "39424a", 6, 4)

    faces = m.walls(shaft)
    for i, w in enumerate(faces):
        c = w.length/2
        # Sunken brick field and dial on all four sides.
        w.panel(c, 23.15, 4.5, 4.2, DEEP, .05)
        if m.detail:
            for u in (c-2.32, c+2.32):
                w.box(u, 22.9, .16, .16, 4.6, RED, .06)
            w.clock(c, 25.25, 1.3, out=.14, hour=1, minute=50, face=washed("f4eedb"))
        else:
            for j in range(10):
                p, q = 2*pi*j/10, 2*pi*(j+1)/10
                m.tri(w.pt(c, 25.25, .14), w.pt(c+1.3*cos(p), 25.25+1.3*sin(p), .14),
                      w.pt(c+1.3*cos(q), 25.25+1.3*sin(q), .14), washed("f4eedb"))
        for j in (-1, 0, 1):
            u = c+j*1.62
            if m.detail:
                w.arch(u, 31.47, 1.02, 1.6, DARK, .06, 8)
                ring_arch(w, u, 32.56, .53, .24, STONE, .09, 8)
                w.box(u+.81, 31.47, .5, .14, 1.05, RED, .03)
            else:
                w.panel(u, 31.47, 1, 1.5, DARK, .06)
        if m.detail:
            w.panel(c, 32.42, w.length, .16, STONE, .055)
            # Plain dentils replace the ornamental terra cotta relief.
            for j in range(13):
                w.box(.3+j*(w.length-.6)/12, 30.72, .2, .3, .3, WHITE, .22)
                w.box(.3+j*(w.length-.6)/12, 34.17, .2, .3, .28, WHITE, .3)
        if i in (0, 2):
            opening(w, c+.9, 20.1, .75, 1.55, PANE)
    w = faces[1]
    c = w.length/2
    for j in (-1, 0, 1):
        u = c+j*1.16
        for z, h in ((17.15, 2.25), (19.85, .85), (21.15, .95)):
            if m.detail:
                w.panel(u, z-.1, 1.06, h+.2, WHITE, .06)
                w.panel(u, z, .82, h, PANE, .11)
            else:
                w.panel(u, z, .82, h, PANE, .08)
    # Entrance stage, field and approach sides share one deep round arch.
    w = m.walls(base)[1]
    c = w.length/2
    opening(w, c, 6.35, 3.3, 3, rooms.pane(), lights=3)
    fan(w, c, 10.95, 1.7, ROOM)
    w.arch(c, .1, 3.7, 4.95, WHITE, .06, 12 if m.detail else 6)
    w.arch(c, .1, 3.2, 4.65, DARK, .11, 12 if m.detail else 6)
    w.panel(c, .25, 1.7, 2.5, lit("e0b276"), .16)
    if m.detail:
        ring_arch(w, c, 10.95, 1.95, .5, DEEP, .07)
        ring_arch(w, c, 3.2, 1.88, .75, DEEP, .09)
        w.box(c, 5.45, w.length+.2, .3, .6, STONE, .08)
        w.box(c, 13.9, w.length+.1, .2, .25, STONE, .05)
        w.box(c, 9.75, w.length+.1, .2, .25, STONE, .05)
        for u in (.72, w.length-.72):
            w.box(u, -.4, 1.4, .3, 3.2, STONE, .1)
            w.box(u, 2.8, 1.5, .45, .35, STONE, .12)
        w.panel(c, .25, .12, 2.5, "5a4032", .2)
    for j in range(3):
        w.box(c, -.5, 4.6+j*.5, .5, .72-j*.2, STONE, .35+j*.45)


def annex(m):
    """Tall brick volume behind the hall, with two sloping metal roof planes."""
    z = -1.5
    e, w0, s, n = -16.9, -34.6, 1.5, 12.4
    A, B, C, D = (e, n, 23.8), (-30, n, 23.8), (-30, 6.1, 23.8), (e, 6.1, 23.8)
    E, F, G = (e, s, 20.7), (w0, s, 20.2), (w0, n, 19.6)
    m.quad(D, A, B, C, "83898c")
    m.quad(F, E, D, C, LEAD)
    m.quad(G, F, C, B, LEAD)
    foot = lambda p: (p[0], p[1], z)
    m.quad(foot(F), foot(E), E, F, RED)
    m.quad(foot(G), foot(F), F, G, RED)
    m.quad(foot(A), foot(G), G, A, RED)
    m.tri(G, B, A, RED)
    m.quad((e, s, EAVE), (e, n, EAVE), A, (e, s, 20.7), RED)
    m.tri(E, A, D, RED)
    block(m, -38.4, w0, 7.6, n, z-1, 16, RED, "83898c")
    if m.detail:
        w = m.wall((w0, s), (e, s))
        for h in (5.6, 10.2, 15):
            w.panel(w.length/2, h, w.length, .22, STONE, .05)
        opening(w, 5, .2, 1.3, 2.4, DARK)


def auditorium(m, rooms):
    """The former chapel, a cruciform hall reached from the field side."""
    z = -3.2
    ridge, y = 15.95, 27.9
    # Nave across the end of the main block and its low northern aisle.
    block(m, -38.8, 3.4, 20.6, 33.9, z, 8.3, RED)
    block(m, -17, 3.4, 22.1, 33.9, 8.2, 9.91, RED)
    block(m, -38.8, 1.8, 33.5, 36.8, z, 7.9, RED)
    m.quad((-39.1, y, ridge), (-39.1, 19.6, 8), (-17.2, 19.6, 8), (-17.2, y, ridge), SLATE)
    m.quad((-17.2, y, ridge), (-17.2, 20.6, 9), (1, 20.6, 9), (1, y, ridge), SLATE)
    m.quad((1, y, ridge), (1, 21.8, 9.75), (3.7, 21.8, 9.75), (3.7, y, ridge), SLATE)
    m.quad((2.1, y, ridge), (2.1, 37.1, 7.75), (-39.1, 37.1, 7.75), (-39.1, y, ridge), SLATE)
    m.quad((3.7, y, ridge), (3.7, 34.2, 9.54), (2.1, 34.2, 9.54), (2.1, y, ridge), SLATE)
    # Cheeks where the slightly different roof pitches meet.
    m.tri((2.1, y, ridge), (2.1, 34.2, 9.5), (2.1, 34.2, 10.6), SLATE)
    m.tri((2.1, y, ridge), (2.1, 34.2, 10.6), (2.1, 34.2, 9.5), SLATE)
    m.tri((1, y, ridge), (1, 21.6, 9.4), (1, 21.6, 10.0), SLATE)
    m.tri((1, y, ridge), (1, 21.6, 10.0), (1, 21.6, 9.4), SLATE)
    # Western gable and its lean-to roof.
    m.tri((-38.8, 34.2, 10), (-38.8, 21.6, 10), (-38.8, y, 15.85), RED)
    block(m, -42, -38.8, 21, 35, z, 9.2, RED)
    m.quad((-42.3, 20.8, 9.1), (-38.8, 24.4, 12.4), (-38.8, 31.4, 12.4), (-42.3, 35.2, 9.1), SLATE)
    m.tri((-42.3, 20.8, 9.1), (-38.8, 20.8, 9.1), (-38.8, 24.4, 12.4), SLATE)
    m.tri((-38.8, 35.2, 9.1), (-42.3, 35.2, 9.1), (-38.8, 31.4, 12.4), SLATE)
    # Close the end of the aisle roof beside the entrance gable.
    m.tri((1.8, 33.8, 7.8), (1.8, 36.8, 7.8), (1.8, 33.8, 10.7), RED)
    m.quad((1.8, 33.9, 9.4), (3.4, 33.9, 9.4), (3.4, 33.9, 9.8), (1.8, 33.9, 9.8), RED)
    # Northern arm: steep centre roof between nearly flat aisles.
    block(m, -33.1, -8.9, 36.5, 49.1, z, 8, RED, "70777c")
    for s in (-1, 1):
        p, q = (-21, 49.4, 15.85), (-21, y, 15.85)
        a, b = (-21+s*6.55, 49.4, 8.05), (-21+s*6.55, y, 8.05)
        m.quad(*((p, q, b, a) if s < 0 else (q, p, a, b)), SLATE)
    m.tri((-14.6, 49.1, 7.9), (-27.4, 49.1, 7.9), (-21, 49.1, 15.7), RED)
    block(m, -37.9, -33.1, 42.8, 47.2, z, 4.2, RED, "70777c")
    # Low link between the annex and the hall.
    block(m, -26, -17.05, 12.4, 21, z, 9, RED)
    m.quad((-21, 12.4, 12.7), (-17.05, 12.4, 10.1), (-17.05, 24.6, 10.1), (-21, 24.6, 12.7), SLATE)
    m.quad((-26.2, 12.4, 8.8), (-21, 12.4, 12.7), (-21, 24.6, 12.7), (-26.2, 24.6, 8.8), SLATE)
    block(m, -37.8, -26, 13, 18.9, z, 10, RED, "70777c")
    block(m, -37.8, -31, 13, 18.9, 9.9, 11, RED, "70777c")

    # Entrance gable: paired portals, three tall lights and a round panel above.
    w = m.wall((3.4, 22.1), (3.4, 33.9))
    c = w.length/2
    cross_gable(m, w, c, 9.9, 5.9, 6, .9, RED, out=.03)
    for u in (c-1.65, c+1.65):
        w.arch(u, .15, 2.35, 4.35, DARK, .12, 10 if m.detail else 6)
        w.panel(u, .2, 1.5, 2.3, lit("e0b276"), .17)
        if m.detail:
            ring_arch(w, u, 3.32, 1.2, .45, STONE, .15)
            w.panel(u, .2, .1, 2.3, "5a4032", .21)
            w.box(u, -.4, 2.7, .9, .55, STONE, .5)
    for j in range(4):
        w.panel(c+(j-1.5)*.98, 7.5, .74, 2.3, PANE if j != 2 else ROOM, .1)
    if m.detail:
        w.panel(c, 7.3, 4.3, 2.7, WHITE, .06)
        w.box(c, 6.55, 5.6, .24, .6, STONE, .08)
        w.box(c, 10.1, 5, .22, .3, STONE, .08)
        ring_arch(w, c, 10.4, 1.05, .35, STONE, .1)
        for i in range(10):
            p, q = pi*i/10, pi*(i+1)/10
            m.tri(w.pt(c, 10.4, .08), w.pt(c+1.05*cos(p), 10.4+1.05*sin(p), .08),
                  w.pt(c+1.05*cos(q), 10.4+1.05*sin(q), .08), STONE)
        for u in (c-3.35, c, c+3.35):
            w.box(u, -.4, .5, .28, 3.6, RED, .13)
            w.box(u, 3.1, .62, .36, .25, STONE, .13)
        for h in (5.7, 9.2):
            for u in (1.25, w.length-1.25):
                w.panel(u, h, 2.4, .22, STONE, .06)

    def low(wall, places, sill=1.6, h=3, width=1.25):
        for u in places:
            opening(wall, u, sill, width, h, rooms.pane(), arched=True, lights=2)
        if m.detail:
            wall.box(wall.length/2, 6.95, wall.length, .3, .3, WHITE, .1)
            wall.panel(wall.length/2, .3, wall.length, .25, STONE, .05)
    low(m.wall((1.8, 36.8), (-8.9, 36.8)), (2.2, 5.3, 8.4))
    low(m.wall((-8.9, 36.8), (-8.9, 49.1)), (2.2, 6.15, 10.1))
    w = m.wall((-8.9, 49.1), (-33.1, 49.1))
    low(w, (3, 21.2))
    for u in (9.4, 12.1, 14.8):
        opening(w, u, 3, 1.4, 5 if u == 12.1 else 4.2, rooms.pane(), arched=True, lights=2)
    low(m.wall((-33.1, 36.8), (-38.8, 36.8)), (2.85,))
    low(m.wall((-42, 35), (-42, 21)), (3, 7, 11))


def build(m):
    rooms = Rooms()
    main_block(m, rooms)
    tower(m, rooms)
    annex(m)
    auditorium(m, rooms)
    m.light(18.6, .2, 3.2, 7, "ffcf91")
    m.light(6.2, 28, 3, 6, "ffcf91")
