"""Church of the Holy Trinity, Rittenhouse Square, Philadelphia.

Local -Y is the front on the square, +X the Walnut Street flank. Metres.
"""
from math import cos, pi, sin
from art import (ashlar, brick, glass, metal, rectangle, shingle,
                 standing_seam, warm)


PLACE = dict(name="Church of the Holy Trinity", at=[-75.1731732, 39.9502562],
             group="attraction", angle=80.82, view=[0, -8, 18, 18.95, 56, -91], detail=62,
             replace=[[[-13.3, -24.2], [4.7, -24.2], [4.7, -25], [14.1, -25], [14.1, -15.4],
                       [12.7, -15.4], [12.7, 15.5], [11.4, 15.6], [11.4, 18.6], [13.8, 18.6],
                       [13.8, 25.1], [-11.6, 25.1], [-11.6, 14.2], [-12.7, 10.8], [-12.7, -21]]],
             lot=dict(ground=[[-13.6, -25.6], [14.8, -25.6], [14.8, 25.7], [-12, 25.7],
                              [-12, 14.1], [-12.9, 11.6], [-12.9, -20.6], [-13.6, -20.9]],
                      surface="plaza"))

STONE = ashlar("90695c")
DEEP = ashlar("714b42")
PALE = ashlar("b6907c")
BUFF = ashlar("c4a888")
REVEAL = ashlar("5b3e38")
SLATE = shingle("454a53")
CAP = shingle("6e5148")
FLAT = standing_seam("b9bcbd")
RED = standing_seam("8f3e39")
PANE = glass("8ba4ad")
VOID = glass("272a30")
LEAD = glass("37434f")
DOOR = metal("9c2c35")
LOUVER = metal("8f7962")
IRON = metal("3b3a3a")
BRICK = brick("7b5a4e")
LIT = warm("58564f")

NAVE, FRONT, BACK = 11.6, -22.3, 10.2
RIDGE, PITCH = 25.1, .973
TX, TY = 9.35, -20.05


def solid(m, x0, y0, x1, y1, z0, z1, tint, top=None):
    m.box((x0+x1)/2, (y0+y1)/2, z0, x1-x0, y1-y0, z1-z0, tint, top=top, bottom=False)


def arch(m, side, s, z, w, h, tint, out=.05):
    side.arch(s, z, w, h, tint, out, 8 if m.detail else 4)


def hood(m, side, s, z, w, h, band, tint, out=.1, jambs=True):
    """Round arch surround, with its feet carried to z."""
    n, spring = 8 if m.detail else 4, z+h-w/2
    r, R = w/2, w/2+band
    for i in range(n):
        a, b = pi*i/n, pi*(i+1)/n
        m.quad(*[side.pt(s+q*cos(t), spring+q*sin(t), out)
                 for q, t in ((r, a), (R, a), (R, b), (r, b))], tint)
    if jambs:
        for d in (-1, 1):
            side.panel(s+d*(r+band/2), z, band, spring-z, tint, out)


def twin(m, side, s, z, w, h, lit=False):
    """Two lancets beneath one round arch."""
    if m.detail:
        hood(m, side, s, z, w, h, .28, PALE, .14)
        arch(m, side, s, z, w, h, REVEAL, .08)
    for d in (-1, 1):
        arch(m, side, s+d*w*.235, z+.1, w*.34, h*.76, LIT if lit else LEAD, .12)
    side.box(s, z-.25, w+.6, .3, .25, PALE, .12)


def portal(m, side, s, w, h, lit=True):
    """Shallow nested orders that read as a deep Romanesque doorway."""
    orders = ((.0, BUFF, .3), (.17, DEEP, .24), (.34, BUFF, .18)) if m.detail else ((0, BUFF, .22),)
    for inset, tint, out in orders:
        hood(m, side, s, .55, w-2*inset, h-.55-inset, .19 if m.detail else .42, tint, out)
    inner = w-(.68 if m.detail else 0)
    top = h-(.89 if m.detail else .55)
    arch(m, side, s, .55, inner, top, REVEAL, .1)
    side.panel(s, .55, inner*.8, top-inner/2-.2, DOOR, .15)
    arch(m, side, s, .55+top-inner/2, inner*.76, inner*.38, LIT if lit else LEAD, .15)
    if m.detail:
        side.panel(s, .55, .07, top-inner/2-.2, REVEAL, .18)
        for i in range(3):
            side.box(s, 0, w+1.3-.5*i, .45, .18*(i+1), BUFF, .85-.3*i)


def corbels(m, side, a, b, z, n, tint=PALE, h=.55):
    side.box((a+b)/2, z+h, b-a, .5, .3, tint, .12)
    if m.detail:
        for i in range(n):
            side.panel(a+(b-a)*(i+.5)/n, z, (b-a)/n*.5, h, REVEAL, .05)


def gable(m, x, y0, y1, half, base, apex, tint, coping=None):
    """Upright slab with a triangular head, facing -Y."""
    a, b, c = (x-half, base), (x+half, base), (x, apex)
    p = lambda q, y: (q[0], y, q[1])
    m.tri(p(a, y0), p(b, y0), p(c, y0), tint)
    m.tri(p(b, y1), p(a, y1), p(c, y1), tint)
    m.quad(p(b, y0), p(b, y1), p(c, y1), p(c, y0), coping or tint)
    m.quad(p(c, y0), p(c, y1), p(a, y1), p(a, y0), coping or tint)


def turret(m, x, y, r, z, tip=None):
    phase = pi/8
    m.column(x, y, 0, r*1.08, 5, STONE, 8, cap=False, phase=phase)
    m.column(x, y, 5, r, z-5, STONE, 8, cap=False, phase=phase)
    for level in ((5, 10.4, z-.5) if m.detail else (z-.5,)):
        m.column(x, y, level, r*1.13, .32, PALE, 8, phase=phase)
    if tip:
        m.column(x, y, z-.18, r*1.15, tip-z+.18, CAP, 8, 0, phase=phase)
        if m.detail:
            for i in range(1, 6):
                t = i/6
                m.column(x, y, z+(tip-z)*t, r*1.15*(1-t)+.1, .1, DEEP, 8, phase=phase)
    else:
        m.column(x, y, z-.18, r*1.15, .2, PALE, 8, phase=phase)


def nave(m):
    eave = RIDGE-PITCH*(NAVE+.15)
    solid(m, -NAVE, FRONT+.6, NAVE, BACK, 0, 13.8, STONE, top=False)
    # Main slate roof and the raised gables at each end.
    y0, y1 = FRONT+.5, BACK
    for d in (-1, 1):
        pts = [(d*(NAVE+.15), y0, eave), (d*(NAVE+.15), y1, eave), (0, y1, RIDGE), (0, y0, RIDGE)]
        m.quad(*(pts if d > 0 else pts[::-1]), SLATE)
        m.box(d*(NAVE+.1), (y0+y1)/2, 13.75, .5, y1-y0, .72, PALE, bottom=False)
    # Close the roof end beside the narrower front gable.
    x = -NAVE-.15
    m.quad((x, y0, 13.7), (-6.2, y0, 13.7), (-6.2, y0, RIDGE-PITCH*6.2), (x, y0, eave), STONE)
    gable(m, 0, BACK-.25, BACK+.25, NAVE+.1, 13.9, 25.45, STONE, PALE)
    # Front gable is narrower than the roof behind it.
    front = m.wall((-6.3, FRONT), (6.3, FRONT))
    mid = 6.3
    solid(m, -6.3, FRONT, 6.3, FRONT+.8, 0, 20.1, STONE, top=False)
    gable(m, 0, FRONT, FRONT+.8, 6.3, 20.1, 26.25, STONE, PALE)
    m.box(0, FRONT+.4, 25.9, .8, .9, .75, PALE, bottom=False)
    corbels(m, front, .5, 10.8, 19.1, 15)
    for d in (-1, 1):
        m.beam((d*6.2, FRONT-.12, 20.0), (0, FRONT-.12, 26.05), .2, PALE, 4)
    if m.detail:
        for i in range(1, 6):
            for d in (-1, 1):
                u = 5.65-i*.93
                front.panel(mid+d*u, 25.35-u*.976-.8, .34, .8, REVEAL, .05)
    for x, z, h in ((-1.25, 20.5, 1.75), (0, 20.6, 2.9), (1.25, 20.5, 1.75)):
        arch(m, front, mid+x, z, .72, h, REVEAL, .08)
        if m.detail:
            hood(m, front, mid+x, z, .72, h, .15, BUFF, .12)
            arch(m, front, mid+x, z+.15, .38, h-.4, LEAD, .12)
    rose(m, front, mid-.35, 16.35)
    vestibule(m)
    flanks(m)


def rose(m, side, s, z):
    n = 20 if m.detail else 12

    def at(i, r, out):
        return side.pt(s+r*sin(2*pi*i/n), z+r*cos(2*pi*i/n), out)
    for i in range(n):
        m.tri(at(0, 0, .1), at(i+1, 1.85, .1), at(i, 1.85, .1), LIT)
        for r, q, tint, out in (((1.8, 2.06, DEEP, .15), (2.06, 2.4, BUFF, .22)) if m.detail
                                else ((1.8, 2.4, BUFF, .2),)):
            m.quad(at(i, r, out), at(i+1, r, out), at(i+1, q, out), at(i, q, out), tint)
    spokes = 12 if m.detail else 6
    for i in range(spokes):
        a = 2*pi*i/spokes
        m.beam(side.pt(s+.3*sin(a), z+.3*cos(a), .16), side.pt(s+1.85*sin(a), z+1.85*cos(a), .16),
               .055 if m.detail else .09, DEEP, 3)
        if m.detail:
            b = a+pi/12
            m.beam(side.pt(s+1.42*sin(a), z+1.42*cos(a), .16),
                   side.pt(s+1.42*sin(a+pi/6), z+1.42*cos(a+pi/6), .16), .05, DEEP, 3)
    if m.detail:
        m.column(*side.xy(s, .12), z-.02, .02, .04, DEEP, 4)
        for i in range(12):
            a, b = 2*pi*i/12, 2*pi*(i+1)/12
            m.tri(side.pt(s, z, .2), side.pt(s+.36*sin(b), z+.36*cos(b), .2),
                  side.pt(s+.36*sin(a), z+.36*cos(a), .2), BUFF)


def vestibule(m):
    """Projecting portal bay with its lean-to roof and nine-arch gallery."""
    x0, x1, y = -5.8, 4.9, -23.55
    solid(m, x0, y, x1, FRONT, 0, 12.6, STONE, top=False)
    m.quad((x0, y-.2, 12.55), (x1, y-.2, 12.55), (x1, FRONT, 13.8), (x0, FRONT, 13.8), SLATE)
    side = m.wall((x0, y), (x1, y))
    side.box((x1-x0)/2, 12.15, x1-x0, .35, .4, PALE, .1)
    side.box((x1-x0)/2, 6.85, x1-x0, .4, .35, PALE, .12)
    step = 10/9
    for i in range(9):
        s = .35+step*(i+.5)
        # Every other arch is a blind stone panel.
        if m.detail or not i % 2:
            tint = PALE if i % 2 else LIT if i in (2, 6) else LEAD
            arch(m, side, s, 7.4, .82, 4, tint, .08)
        if m.detail:
            hood(m, side, s, 10.5, .82, .9, .15, BUFF, .16)
            m.column(*side.xy(s-step/2, .14), 7.2, .13, 3.3, BUFF, 6)
            m.box(*side.xy(s-step/2, .14), 10.45, .38, .34, .28, PALE)
    if m.detail:
        m.column(*side.xy(.35+10, .14), 7.2, .13, 3.3, BUFF, 6)
    portal(m, side, (x1-x0)/2, 4.5, 5.9)
    # Blank notice panels beside the doorway.
    for s in (1.15, 9.55):
        side.box(s, 1.6, .95, .14, 1.35, IRON, .1)
    m.light(*side.xy((x1-x0)/2, 1.6), 2.6, 7, "ffc987")


def flanks(m):
    """Eight-bay rhythm: tall window, low window, stepped buttress."""
    step = 3.714
    for d, lit in ((1, (1, 2, 5)), (-1, (0, 3, 4))):
        side = m.wall((NAVE, -15.8), (NAVE, 14)) if d > 0 else m.wall((-NAVE, 14), (-NAVE, -15.8))

        def s_of(y):
            return y+15.8 if d > 0 else 14-y
        for i in range(7):
            y = -15.8+step*(i+.5)
            s = s_of(y)
            arch(m, side, s, 6, 1.5, 6.1, LIT if i in lit else LEAD, .1)
            arch(m, side, s, 1.7, 1.15, 2.5, LEAD, .1)
            if m.detail:
                hood(m, side, s, 6, 1.5, 6.1, .24, PALE, .14)
                hood(m, side, s, 1.7, 1.15, 2.5, .2, PALE, .14)
                side.panel(s, 6, .09, 5.3, DEEP, .14)
                for z in (7.7, 9.4, 11.1):
                    side.panel(s, z, 1.48, .08, DEEP, .14)
                side.box(s, 5.75, 2, .3, .25, PALE, .12)
                for j in range(5):
                    side.panel(s+(j-2)*.55, 13.05, .28, .5, REVEAL, .05)
            if i:
                y = -15.8+step*i
                x = d*(NAVE+.42)
                m.box(x, y, 0, 1.1, 1.22, 5, STONE, top=PALE, bottom=False)
                m.box(d*(NAVE+.32), y, 5, .8, .96, 5.8, STONE, top=False, bottom=False)
                # Weathered saddle on each buttress.
                m.prism(rectangle(d*(NAVE+.32), y, 1, 1.14), 10.8, 11.6, PALE,
                        roof=rectangle(d*(NAVE+.1), y, .3, .3))
        if m.detail:
            side.box(side.length/2, 4.85, side.length, .24, .24, PALE, .06)
            side.box(side.length/2, 0, side.length, .4, .7, DEEP, .08)


def south_porch(m):
    """Lower stair bay left of the nave, with a gable on two streets."""
    x0, x1, y0, y1 = -12.55, -6.9, -22.75, -16.9
    solid(m, x0, y0, x1, y1, 0, 17.1, STONE, top=DEEP)
    gable(m, -9.05, y0, y0+.6, 2.15, 17.1, 19.9, STONE, PALE)
    c, half = -19.45, 2.35
    a, b, top = (x0, c+half, 17.1), (x0, c-half, 17.1), (x0, c, 20)
    e, f, g = (-5.5, c+half, 17.1), (-5.5, c-half, 17.1), (-5.5, c, 20)
    m.tri(a, b, top, STONE)
    m.quad(b, f, g, top, SLATE)
    m.quad(e, a, top, g, SLATE)
    front, south = m.wall((-11, y0), (x1, y0)), m.wall((x0, y1), (x0, y0))
    for side, s, door in ((front, 2, True), (south, 2.6, False)):
        twin(m, side, s, 6.4, 1.95, 4)
        corbels(m, side, s-1.8, s+1.8, 12.6, 6)
        for i in range(5):
            arch(m, side, s+(i-2)*.68, 13.9, .4, 2, REVEAL, .06)
        side.box(s, 16.65, 3.8, .4, .3, PALE, .1)
        side.box(s, 4.8, 3.9, .3, .25, PALE, .08)
        if door:
            portal(m, side, s, 2.45, 4.35, False)
    # Tall pier dividing the stair bay from the nave.
    solid(m, -7.1, -23.75, -5.75, -22, 0, 15, STONE, PALE)
    solid(m, -7.05, -22.9, -5.8, -21.3, 15, 21.3, STONE, False)
    m.prism(rectangle(-6.42, -22.1, 1.45, 1.8), 21.3, 22.5, PALE, roof=rectangle(-6.42, -22.1, .2, 1.5))
    turret(m, -11.9, -22.7, 1.42, 19.7, 24.5)


def tower(m):
    solid(m, TX-4.35, TY-4.35, TX+4.35, TY+4.35, 0, 13.4, STONE, top=PALE)
    for a in (-1, 1):
        for b in (-1, 1):
            x, y = TX+a*3.75, TY+b*3.75
            m.box(x, y, 0, 1.95, 1.95, 4.9, STONE, top=PALE, bottom=False)
            m.box(x, y, 4.9, 1.7, 1.7, 5.2, STONE, top=False, bottom=False)
            m.prism(rectangle(x, y, 1.75, 1.75), 10.1, 10.9, PALE,
                    roof=rectangle(TX+a*3.6, TY+b*3.6, 1.45, 1.45))
            # Clasping piers climb to the parapet.
            u, w = TX+a*3.1, TY+b*3.1
            m.box(u, w, 13.4, 1.55, 1.55, 25.7, STONE, top=False, bottom=False)
            if m.detail:
                m.prism(rectangle(u, w, 1.95, 1.95), 16.6, 17.8, PALE, roof=rectangle(u, w, 1.4, 1.4))
                m.box(u, w, 13.4, 1.8, 1.8, 3.2, STONE, top=False, bottom=False)
            pinnacle(m, TX+a*3.15, TY+b*3.15)
    solid(m, TX-3.6, TY-3.6, TX+3.6, TY+3.6, 13.4, 39.1, STONE, top=False)
    for z, w, h in ((13.4, 8.8, .3), (24.5, 8.2, .38), (27.2, 8.15, .35), (38.75, 8.25, .85)):
        m.box(TX, TY, z, w, w, h, PALE, bottom=z > 20)
    if m.detail:
        m.box(TX, TY, 38.35, 8, 8, .4, DEEP, top=False)
        m.box(TX, TY, 39.6, 6.2, 6.2, .12, FLAT, bottom=False)
    for i, side in enumerate(m.walls(rectangle(TX, TY, 7.2, 7.2))):
        s = side.length/2
        belfry(m, side, s)
        blind_arcades(m, side, s)
        balustrade(m, side, s)
        m.light(*side.xy(s, 1.6), 27.6, 7.5, "ffce93")
    for i, side in enumerate(m.walls(rectangle(TX, TY, 8.7, 8.7))):
        s = side.length/2
        if i in (0, 1):
            twin(m, side, s, 6.5, 2.35, 4.35, i == 0)
            corbels(m, side, 1.9, 6.8, 12.5, 8)
            side.box(s, 4.7, 5.2, .3, .28, PALE, .1)
        if i == 0:
            portal(m, side, s, 2.9, 4.45)
            # Blank arched church board on the corner pier.
            arch(m, side, 8.05, 1.3, 1.05, 2.3, DOOR, .55)


def pinnacle(m, x, y):
    m.box(x, y, 39.6, 1.3, 1.3, 2.35, STONE, top=PALE, bottom=False)
    n = 8 if m.detail else 5
    m.column(x, y, 41.95, .46, 2.05, STONE, n, cap=False)
    m.column(x, y, 43.75, .6, .36, DEEP, n)
    m.column(x, y, 44.11, .47, 2.5, PALE, n, .05)
    if m.detail:
        m.box(x, y, 41.95, 1.42, 1.42, .16, PALE)
        for i in range(4):
            a = pi*i/2
            m.box(x+.5*cos(a), y+.5*sin(a), 44.1, .15, .15, .3, DEEP)
    m.box(x, y, 46.35, .22, .22, .4, DEEP)


def belfry(m, side, s):
    """Paired louvred openings with pale orders."""
    side.box(s, 28, 4.5, .42, .45, BUFF, .12)
    for d in (-1, 1):
        t = s+d*1.12
        arch(m, side, t, 28.5, 1.52, 8, VOID, .06)
        hood(m, side, t, 28.5, 1.52, 8, .3, BUFF, .2)
        if m.detail:
            hood(m, side, t, 28.5, 2.12, 8.3, .1, DEEP, .16, False)
            for i in range(10):
                z = 28.9+.66*i
                m.quad(side.pt(t-.75, z, .2), side.pt(t+.75, z, .2),
                       side.pt(t+.75, z+.36, .08), side.pt(t-.75, z+.36, .08), LOUVER)
            for e in (-1, 1):
                m.column(*side.xy(t+e*.92, .2), 28.5, .13, 6.95, BUFF, 6)
                m.box(*side.xy(t+e*.92, .2), 35.4, .42, .42, .4, PALE, side.angle)
        else:
            for i in range(5):
                side.panel(t, 29.1+1.32*i, 1.5, .5, LOUVER, .1)


def blind_arcades(m, side, s):
    # Tall narrow panels below, a small colonnade above, then deep corbels.
    n = 6
    for i in range(n):
        t = s+(i-(n-1)/2)*.76
        arch(m, side, t, 17.3, .4, 6.8, REVEAL, .05)
        arch(m, side, t, 25.2, .44, 1.65, REVEAL, .05)
        arch(m, side, t, 14, .42, 2.5, REVEAL, .05)
        if m.detail:
            m.column(*side.xy(t+.38, .08), 17.3, .09, 6.3, PALE, 4)
            m.column(*side.xy(t+.38, .08), 25.1, .09, 1.35, BUFF, 4)
            m.column(*side.xy(t+.38, .08), 14, .09, 2.1, PALE, 4)
    side.box(s, 16.8, 4.7, .3, .35, PALE, .1)
    if m.detail:
        for i in range(8):
            side.panel(s+(i-3.5)*.58, 37.35, .3, .95, REVEAL, .05)


def balustrade(m, side, s):
    side.box(s, 39.6, 5, .5, .25, PALE, -.42)
    side.box(s, 41.15, 5, .42, .32, PALE, -.42)
    n = 8 if m.detail else 4
    for i in range(n):
        x, y = side.xy(s+(i-(n-1)/2)*5/n, -.42)
        if m.detail:
            m.column(x, y, 39.85, .12, 1.3, BUFF, 5, .17, cap=False)
        else:
            m.box(x, y, 39.85, .3, .3, 1.3, BUFF, top=False, bottom=False)


def rear(m):
    """Chancel, its glazed roof, and the slate-fronted parish house."""
    ring = [(-6, BACK+.25), (6, BACK+.25), (6, 13.5), (3, 17), (-3, 17), (-6, 13.5)]
    solid(m, -NAVE, BACK, NAVE, 14.2, 0, 14.6, STONE, top=FLAT)
    m.prism(ring, 14.6, 15.9, DEEP, RED)
    base = [(-4.2, BACK+.3), (4.2, BACK+.3), (4.1, 12.6), (2, 15.1), (-2, 15.1), (-4.1, 12.6)]
    peak = (0, BACK+.35, 18.25)
    for a, b in list(zip(base, base[1:]+base[:1]))[1:]:
        m.tri((*a, 15.95), (*b, 15.95), peak, PANE)
        m.beam((*a, 15.97), peak, .07, PALE, 3)
        if m.detail:
            for t in (1/3, 2/3):
                c = (a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t, 15.97)
                m.beam(c, peak, .045, PALE, 3)
    # Annex steps around the apse and slopes down to its street front.
    hall = [(-11.4, 14.2), (-6.5, 14.2), (-3.3, 17.6), (3.3, 17.6), (6.5, 14.2), (8.9, 14.2),
            (8.9, 24.85), (-11.4, 24.85)]
    m.prism(hall, 0, 17.75, BRICK, FLAT)
    m.box(-1.25, 24.7, 17.75, 20.3, .3, .35, PALE, bottom=False)
    solid(m, 8.9, 14.2, 10.6, 18.7, 0, 14.1, STONE, top=False)
    m.quad((10.65, 14.2, 14.1), (10.65, 18.7, 14.1), (8.9, 18.7, 17.75), (8.9, 14.2, 17.75), SLATE)
    solid(m, 10.6, 15.4, 11.35, 18.7, 0, 6.4, STONE, top=PALE)
    # Projecting north pavilion under a clipped slate roof and small gable.
    solid(m, 8.9, 18.7, 13.55, 24.95, 0, 15.1, STONE, top=False)
    m.prism([(8.9, 18.6), (13.65, 18.6), (13.65, 25.05), (8.9, 25.05)], 15.1, 18, SLATE, FLAT,
            roof=[(8.9, 20.6), (11.5, 20.6), (11.5, 24.2), (8.9, 24.2)])
    c = 21.9
    m.tri((13.7, c-1.6, 15.1), (13.7, c+1.6, 15.1), (13.7, c, 18.7), STONE)
    m.quad((13.7, c+1.6, 15.1), (10.6, c+1.6, 15.1), (10.6, c, 18.7), (13.7, c, 18.7), SLATE)
    m.quad((10.6, c-1.6, 15.1), (13.7, c-1.6, 15.1), (13.7, c, 18.7), (10.6, c, 18.7), SLATE)
    m.box(8.8, 24.55, 17.75, 1.5, .8, 1.8, BRICK, top=DEEP, bottom=False)
    skylight(m, 1, 20.9)
    north = m.wall((13.55, 18.7), (13.55, 24.95))
    for f, z in enumerate((1.3, 5.6, 10.4)):
        for j, s in enumerate((1.6, 4.6)):
            arch(m, north, s, z, 1.45, 3.1, LIT if (f, j) in ((1, 0), (2, 1)) else LEAD, .1)
            if m.detail:
                hood(m, north, s, z, 1.45, 3.1, .2, PALE, .14)
                north.panel(s, z, .08, 2.8, DEEP, .14)
        north.box(3.12, z-.35, 6.2, .3, .25, PALE, .08)
    arch(m, north, 3.2, 15.6, .6, 1.5, LEAD, .2)
    inner = m.wall((10.6, 14.9), (10.6, 18.7))
    for z in (8, 11.2):
        arch(m, inner, 2.4, z, 1.1, 2.2, LEAD, .08)
    porch = m.wall((NAVE, BACK), (NAVE, 13))
    arch(m, porch, 1.3, .5, 1.5, 3.7, REVEAL, .1)
    porch.panel(1.3, .5, 1.2, 2.5, DOOR, .15)
    if m.detail:
        hood(m, porch, 1.3, .5, 1.5, 3.7, .28, BUFF, .16)
    turret(m, 11.15, 14.1, 1.36, 16.1)
    # Quiet, mostly unseen elevations toward the parking lot and hotel.
    back = m.wall((8.9, 24.85), (-11.4, 24.85))
    south = m.wall((-11.4, 24.85), (-11.4, 14.2))
    for side, n in ((back, 5), (south, 3)):
        for f in range(3):
            for i in range(n):
                s = side.length*(i+.5)/n
                lit = (i*3+f*5+n) % 11 == 0
                if m.detail or lit:
                    side.panel(s, 2+f*5, 1.15, 2.2, LIT if lit else LEAD, .06)


def skylight(m, x, y):
    w = 3.4
    ring = rectangle(x, y, w, w)
    m.box(x, y, 17.75, w+.2, w+.2, .25, PALE, bottom=False)
    top = (x, y, 19.1)
    for a, b in zip(ring, ring[1:]+ring[:1]):
        m.tri((*a, 18.02), (*b, 18.02), top, PANE)
        if m.detail:
            m.beam((*a, 18.04), top, .055, PALE, 3)
            m.beam(((a[0]+b[0])/2, (a[1]+b[1])/2, 18.04), top, .045, PALE, 3)


def build(m):
    nave(m)
    south_porch(m)
    tower(m)
    rear(m)
