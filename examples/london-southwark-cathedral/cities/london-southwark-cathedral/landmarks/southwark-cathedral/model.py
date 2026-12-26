"""Southwark Cathedral. +X runs along the choir to the east, origin under the tower."""
from math import cos, pi, sin, tau
from art import (ashlar, brass, glass, metal, rectangle,
                 shingle, standing_seam, warm)

OUTLINE = [(-40.1, -6.4), (-38.3, -6.4), (-38.3, -11.8), (-6.4, -11.6), (-6.4, -19.8), (6.4, -19.8), (6.4, -13.8),
           (28.4, -13.8), (28.4, -11.6), (41.8, -11.6), (41.8, 11.6),
           (28.4, 11.6), (28.4, 13.8), (14, 13.8), (14, 26.2), (11.9, 52.2),
           (4.9, 51.6), (6.4, 28.2), (-15.4, 26.2), (-16.5, 36.6), (-35.8, 34.95),
           (-35.7, 11.8), (-38.3, 11.8),
           (-38.3, 6.4), (-40.1, 6.4)]

PLACE = dict(name="Southwark Cathedral", at=[-0.089596, 51.506122], angle=-20.8,
             group="attraction", view=[2, 2, 15, 18.35, 56, 24], detail=95,
             replace=[OUTLINE],
             lot=dict(ground=[(-40.8, -13.2), (-7.8, -13.2), (-7.8, -21.2), (7.8, -21.2),
                              (7.8, -15), (29.6, -15), (29.6, -13.2), (43, -13.2),
                              (43, 12.8), (29.6, 12.8), (29.6, 15), (15.4, 15),
                              (15.4, 26.4), (13.2, 53.7), (3.4, 52.9), (4.9, 29.6),
                              (-14.1, 27.8), (-15.2, 36.95), (-36.8, 35.05),
                              (-36.8, 12.9), (-40.8, 12.9)],
                      surface="plaza"))

STONE = ashlar("dccfb2")       # Bath stone transepts and dressings
TOWER = ashlar("cfc6b1")
TRIM = ashlar("e9dfc6")
SHADE = ashlar("b9aa8b")
FLINT = ashlar("77726a")
PALE = ashlar("a59d8d")       # paler flint of the choir gable
LEAD = standing_seam("98a4ab")
AISLE = standing_seam("7f8a91")
GREEN = standing_seam("a2a07c")   # weathered choir roof
BROWN = shingle("806a5b")
SLATE = shingle("78746f")
PANE = glass("35414c")
LOUVRE = metal("4a463f")
GLOW = warm("a98f62")
GOLD = brass("d3a64c")
BLACK = metal("38383a")


def lit(*key):
    """The same few occupied windows at both levels."""
    n = 7
    for k in key:
        n = (n*31 + int(k*10) + 17) % 9973
    return n % 6 == 0


def lancet(m, face, s, z, w, h, seed=1, surround=TRIM, pane=None, mull=0, out=0.):
    """A pointed window. Each side of the head is centred on the opposite jamb."""
    def shape(width, z0, z1, d):
        r = width/2
        spring = z1 - width*.85
        k = 3 if m.detail else 1
        side = [(r*(2*cos(pi/3*i/k)-1), spring+width*sin(pi/3*i/k)*.85/sin(pi/3))
                for i in range(k+1)]
        pts = [(-r, z0), (r, z0)] + side + [(-x, y) for x, y in side[-2::-1]]
        return [face.pt(s+x, y, d) for x, y in pts]

    def fan(p, tint):
        for i in range(1, len(p)-1):
            m.tri(p[0], p[i], p[i+1], tint)

    fill = pane or (GLOW if lit(seed, s, z) else PANE)
    if m.detail and surround:
        fan(shape(w+.56, z-.3, z+h+.36, out+.06), surround)
    fan(shape(w, z, z+h, out+.12), fill)
    if m.detail:
        for i in range(mull):
            face.panel(s - w/2 + w*(i+1)/(mull+1), z, .15, h-w*.52, surround or TRIM, out+.17)


def spire(m, x, y, z, r, h, tint=TRIM, base=1.6, n=8, vane=False, crockets=0):
    k = n if m.detail else 4
    turn = pi/k
    if base:
        m.column(x, y, z, r, base, tint, k, cap=False, phase=turn)
    if m.detail:
        m.column(x, y, z+base-.12, r*1.2, .24, SHADE, k, phase=turn)
    m.column(x, y, z+base, r*.96, h-base, tint, k, upper=.07, cap=False, phase=turn)
    if m.detail:
        for i in range(crockets):
            t = (i+.7)/(crockets+.5)
            q = r*(1-t)*.98+.1
            m.column(x, y, z+base+(h-base)*t, q+.13, .17, tint, 4, upper=q, phase=pi/4)
        if not vane:
            m.box(x, y, z+h-.1, .16, .16, .62, tint, bottom=False)
            m.box(x, y, z+h+.12, .5, .5, .16, tint)


def gable(m, axis, u0, u1, v, half, eave, ridge, roof, wall, ends=(True, True)):
    """A pitched roof between two stations, with stone or flint gables."""
    def p(u, w, z):
        return (u, v+w, z) if axis == "x" else (v-w, u, z)
    m.quad(p(u0, -half, eave), p(u1, -half, eave), p(u1, 0, ridge), p(u0, 0, ridge), roof)
    m.quad(p(u1, half, eave), p(u0, half, eave), p(u0, 0, ridge), p(u1, 0, ridge), roof)
    if ends[0]:
        m.tri(p(u0, half, eave), p(u0, -half, eave), p(u0, 0, ridge), wall)
    if ends[1]:
        m.tri(p(u1, -half, eave), p(u1, half, eave), p(u1, 0, ridge), wall)


def coping(m, a, apex, b, r=.27, tint=TRIM):
    if m.detail:
        m.beam(a, apex, r, tint, 4)
        m.beam(apex, b, r, tint, 4)
        m.box(*apex, .2, .2, 1.45, tint, bottom=False)
        m.box(apex[0], apex[1], apex[2]+.8, .74, .74, .2, tint)


def lean(m, x0, x1, y0, z0, y1, z1, tint):
    """A lean-to roof falling from y1, z1 to the outside at y0, z0."""
    a, b, c, d = (x0, y0, z0), (x1, y0, z0), (x1, y1, z1), (x0, y1, z1)
    if y0 < y1:
        m.quad(a, b, c, d, tint)
    else:
        m.quad(b, a, d, c, tint)
    for x, flip in ((x0, y0 < y1), (x1, y0 > y1)):
        t = [(x, y0, z0), (x, y1, z1), (x, y1, z0)]
        m.tri(*(t if not flip else t[::-1]), FLINT)

def flyer(m, x, y0, z0, y1, z1, width=.62, depth=.85, tint=TRIM):
    """Sloping strut in the cross section, with a real gap beneath it."""
    if y0 > y1:
        y0, y1, z0, z1 = y1, y0, z1, z0
    w = width/2
    lo = [(x-w, y0, z0-depth), (x+w, y0, z0-depth), (x+w, y1, z1-depth), (x-w, y1, z1-depth)]
    hi = [(a, b, c+depth) for a, b, c in lo]
    m.quad(*hi, tint)
    m.quad(*lo[::-1], tint)
    m.quad(lo[1], lo[2], hi[2], hi[1], tint)
    m.quad(lo[3], lo[0], hi[0], hi[3], tint)


def buttress(m, x, y, sign, top, depth=1.25, width=.95, tint=STONE):
    """Two diminishing stages. The wall side is buried."""
    m.box(x, y+sign*depth/2, 0, width, depth, top*.62, tint, bottom=False)
    m.box(x, y+sign*depth*.31, top*.62, width*.86, depth*.62, top*.38, tint, bottom=False)
    if m.detail:
        m.box(x, y+sign*depth*.52, top*.62-.1, width+.16, depth*1.02, .24, TRIM)


def pinnacle_pier(m, x, y, sign, z, h, reach=0.):
    y += sign*reach
    m.box(x, y+sign*.62, 0, 1.15, 1.75, z, STONE, bottom=False)
    if m.detail:
        m.box(x, y+sign*.62, z-.12, 1.38, 1.94, .24, TRIM)
        for dx in (-.34, .34):
            m.box(x+dx, y+sign*.62, z+.1, .25, .95, 1.5, TRIM, bottom=False)
        m.box(x, y+sign*.62, z+.1, .4, .6, 1.5, SHADE, bottom=False)
        m.box(x, y+sign*.62, z+1.55, 1.1, 1.1, .22, TRIM)
        spire(m, x, y+sign*.62, z+1.75, .58, h-1.75, base=0, n=6)
    else:
        spire(m, x, y+sign*.62, z, .62, h, base=1.7)


def vessel(m, x0, x1, bays, roof, eave, ridge, seed, porch=None, reach=0.):
    """Aisles, clerestory and struts, shared by the nave and choir."""
    m.box((x0+x1)/2, 0, 0, x1-x0, 20.3, 8, FLINT, top=False, bottom=False)
    m.box((x0+x1)/2, 0, 8, x1-x0, 10.9, eave-8, FLINT, top=SHADE, bottom=False)
    gable(m, "x", x0+.15, x1, 0, 5.15, eave+.05, ridge, roof, FLINT, (False, False))
    step = (x1-x0)/bays
    for sign in (-1, 1):
        lean(m, x0, x1, sign*10.15, 8, sign*5.45, 10.65, AISLE)
        ends = ((x0, x1) if sign < 0 else (x1, x0))
        low = m.wall((ends[0], sign*10.15), (ends[1], sign*10.15))
        high = m.wall((ends[0], sign*5.45), (ends[1], sign*5.45))
        for wall, z in ((low, 7.35), (high, eave-.85)):
            wall.box(wall.length/2, z, wall.length, .3, .78, TRIM, .1)
        if m.detail:
            low.box(low.length/2, 0, low.length, .36, 1.05, SHADE, .1)
            low.box(low.length/2, 2.7, low.length, .2, .2, TRIM, .04)
            high.box(high.length/2, 11.35, high.length, .16, .2, TRIM, .04)
        for i in range(bays):
            s = low.length*(i+.5)/bays
            x = low.xy(s)[0]
            lancet(m, high, s, 11.65, 1.35, 3.95, seed+sign)
            if porch is not None and sign < 0 and abs(x-porch) < step/2:
                continue
            if sign < 0 and seed == 3 and i == bays-1:
                lancet(m, low, s, 2.95, 2.5, 3.9, seed, mull=2)
            else:
                lancet(m, low, s, 2.95, 1.15, 3.5, seed+sign*2)
        for i in range(bays+1):
            x = x0+step*i
            if i == 0 or i == bays:
                continue
            high.box(abs(x-ends[0]), 10, .72, .5, eave-9.1, STONE, .18)
            if m.detail:
                high.box(abs(x-ends[0]), eave-1.2, .92, .7, 1.7, TRIM, .2)
            if i % 2 == 0:
                pinnacle_pier(m, x, sign*10.15, sign, 9.4+reach*.6, 5.6, reach)
                flyer(m, x, sign*(10.6+reach), 10.1, sign*5.4, 14.3)
                if reach:
                    m.box(x, sign*11, 0, .8, 1.9, 7.2, STONE, bottom=False)
            else:
                buttress(m, x, sign*10.15, sign, 8.6)
                flyer(m, x, sign*10.25, 8.9, sign*5.4, 13.2, .5, .7)


def nave(m):
    vessel(m, -37, -5, 7, LEAD, 17, 22.4, 3, porch=-30.15)
    # South-west porch: a deep gabled arch and paired doors.
    m.box(-30.15, -10.75, 0, 5, 1.7, 6.9, FLINT, top=False, bottom=False)
    gable(m, "y", -11.6, -5.45, -30.15, 2.7, 6.9, 10.35, AISLE, FLINT, (True, False))
    front = m.wall((-32.65, -11.6), (-27.65, -11.6))
    lancet(m, front, 2.5, .1, 3.5, 7.1, pane=SHADE)
    for t in (-.78, .78):
        lancet(m, front, 2.5+t, .1, 1.2, 3.3, surround=None, pane=BLACK, out=.1)
    coping(m, (-32.85, -11.6, 6.9), (-30.15, -11.6, 10.35), (-27.45, -11.6, 6.9), .22)
    m.light(-30.15, -12.7, 3, 5, "ffcf8f")
    # The west front: three tall lights between blind panels.
    m.tri((-37, 5.45, 17), (-37, -5.45, 17), (-37, 0, 23.1), FLINT)
    m.tri((-36.85, -5.45, 17), (-36.85, 5.45, 17), (-36.85, 0, 23.1), SHADE)
    coping(m, (-37, 5.45, 17), (-37, 0, 23.1), (-37, -5.45, 17))
    west = m.wall((-37, 10.15), (-37, -10.15))
    c = west.length/2
    for t, h in ((-3.4, 5.7), (-1.7, 7.2), (0, 8.5), (1.7, 7.2), (3.4, 5.7)):
        blind = abs(t) > 3
        if not blind or m.detail:
            lancet(m, west, c+t, 6.1, 1.05, h, 23, pane=PALE if blind else (PANE if t else GLOW))
    if m.detail:
        west.box(c, 5.65, 9.3, .34, .28, TRIM, .1)
        west.box(c, 15.75, 9.8, .34, .3, TRIM, .1)
        for t in (-4, -3, -2, 2, 3, 4):
            lancet(m, west, c+t, 16.1, .5, 1.75-.2*abs(abs(t)-2), pane=SHADE)
        lancet(m, west, c, 16.1, 1.9, 3.4, pane=LOUVRE)
    for y, t in ((-7.75, 2.4), (7.75, -2.4)):
        lancet(m, west, c-y, 2.2, 1.15, 3.6, 29)
    for y in (-5.5, 5.5):
        m.box(-37.1, y, 0, 1.9, 1.5, 13.6, STONE, bottom=False)
        # The deep lower stage ends in a small gablet facing the street.
        m.box(-38.7, y, 0, 2.2, 1.4, 6.6, STONE, bottom=False)
        gable(m, "x", -39.8, -37.6, y, .72, 6.6, 8.1, TRIM, STONE, (True, False))
        m.box(-36.8, y, 13.6, 1.7, 1.45, 5.3, STONE, bottom=False)
        if m.detail:
            for z in (5.6, 13.5, 18.8):
                m.box(-37, y, z, 2.15, 1.72, .28, TRIM)
        spire(m, -36.8, y, 18.9, .72, 4.8, n=8)
    for y in (-10.1, 10.1):
        m.box(-36.7, y, 0, 2.7, 2.7, 8.4, FLINT, bottom=False)
        k = 8 if m.detail else 6
        m.column(-36.7, y, 8.4, 1.5, 2.5, FLINT, k, phase=pi/8)
        m.column(-36.7, y, 10.9, 1.68, .5, TRIM, k, phase=pi/8)
        m.column(-36.7, y, 11.4, 1.6, 5.3, AISLE, k, upper=.06, cap=False, phase=pi/8)
        if m.detail:
            for x1, y1 in rectangle(-36.7, y, 2.7, 2.7):
                m.box(x1, y1, 0, .42, .42, 8.45, TRIM, bottom=False)


def choir(m):
    vessel(m, 5, 28, 5, GREEN, 16.5, 20.9, 5, reach=1.9)
    # High east gable, seen above the four retrochoir roofs.
    m.tri((28, -5.45, 16.5), (28, 5.45, 16.5), (28, 0, 21.7), PALE)
    m.tri((27.85, 5.45, 16.5), (27.85, -5.45, 16.5), (27.85, 0, 21.7), SHADE)
    east = m.wall((28, -5.45), (28, 5.45))
    coping(m, (28, -5.45, 16.5), (28, 0, 21.7), (28, 5.45, 16.5))
    for t, h in ((-1.5, 3.5), (0, 4.6), (1.5, 3.5)):
        lancet(m, east, 5.45+t, 11.2, 1, h, 41)
    x, y, z = 28.13, 0, 18.25
    ring = [(x, 1.12*cos(tau*i/12), z+1.12*sin(tau*i/12)) for i in range(12)]
    for a, b in zip(ring, ring[1:]+ring[:1]):
        m.tri((x, y, z), a, b, PANE)
        if m.detail:
            m.beam(a, b, .15, TRIM, 4)
    if m.detail:
        for i in range(4):
            q = i*pi/4
            m.wire((x+.08, cos(q), z+sin(q)), (x+.08, -cos(q), z-sin(q)), .06, TRIM)
    for y in (-5.7, 5.7):
        m.box(27.7, y, 8, 1.9, 1.65, 9.6, STONE, bottom=False)
        if m.detail:
            m.box(27.7, y, 17.5, 2.1, 1.85, .28, TRIM)
        spire(m, 27.7, y, 17.6, .72, 4.9)
    # Retrochoir, one storey under four parallel gabled roofs.
    m.box(34.5, 0, 0, 13, 20.3, 7.6, FLINT, top=False, bottom=False)
    front = m.wall((41, -10.15), (41, 10.15))
    for i in range(4):
        y = -7.61+i*5.075
        gable(m, "x", 28, 41, y, 2.5375, 7.6, 11.5, BROWN, FLINT, (False, True))
        coping(m, (41, y-2.5, 7.65), (41, y, 11.5), (41, y+2.5, 7.65), .19)
        for t, h in ((-1.15, 3.2), (0, 4), (1.15, 3.2)):
            if m.detail:
                lancet(m, front, y+10.15+t, 2.1, .78, h, 47)
            elif t == 0:
                lancet(m, front, y+10.15, 2.1, 2.3, 4, 47, pane=GLOW if lit(47, i) else PANE)
        if m.detail:
            for t, h in ((-.78, 1.35), (0, 2), (.78, 1.35)):
                lancet(m, front, y+10.15+t, 7.95, .42, h, pane=PANE)
    if m.detail:
        front.box(10.15, 7.25, 20.3, .28, .26, TRIM, .1)
        front.box(10.15, 0, 20.3, .4, 1.2, SHADE, .1)
    for i in range(5):
        y = -10.15+i*5.075
        m.box(41.2, y, 0, 1.15, .9, 5.1, STONE, bottom=False)
        m.box(41, y, 5.1, .75, .8, 2.9, STONE, bottom=False)
    for sign in (-1, 1):
        side = m.wall((28, -10.15), (41, -10.15)) if sign < 0 else m.wall((41, 10.15), (28, 10.15))
        side.box(6.5, 7.2, 13, .25, .5, TRIM, .08)
        for s in (2.2, 6.5, 10.8):
            lancet(m, side, s, 2.1, 2.1, 4.1, 53+sign, mull=2)
        for x in (28.2, 32.35, 36.65):
            buttress(m, x, sign*10.15, sign, 7.2)
    # Vestry in the south angle with the choir.
    m.box(8.4, -10.4, 0, 5.4, 3.9, 7.7, STONE, top=AISLE, bottom=False)


def transepts(m):
    for sign in (-1, 1):
        y = sign*12
        m.box(0, y, 0, 11.6, 13.8, 16.4, STONE, top=SHADE, bottom=False)
        gable(m, "y", *sorted((sign*5, sign*18.75)), 0, 5.55, 16.45, 21.9, LEAD, STONE, (False, False))
        edge = sign*18.9
        a, b = (-5.8*-sign, edge), (5.8*-sign, edge)
        end = m.wall(a, b)
        m.tri((*a, 16.4), (*b, 16.4), (0, edge, 22.4), STONE)
        m.tri((*b, 16.4), (*a, 16.4), (0, edge-sign*.18, 22.4), SHADE)
        coping(m, (*a, 16.4), (0, edge, 22.4), (*b, 16.4), .3)
        lancet(m, end, 5.8, 16.9, 1.5, 2.8, 61, mull=1)
        # South has five tall lights, north a circular tracery head.
        lancet(m, end, 5.8, 3.6 if sign < 0 else 5.2, 5.4, 9.6 if sign < 0 else 8,
               67, pane=PANE, mull=4)
        if m.detail:
            z = 11 if sign < 0 else 10.85
            r = .85 if sign < 0 else 1.3
            pts = [end.pt(5.8+r*cos(tau*i/12), z+r*sin(tau*i/12), .22) for i in range(12)]
            for p, q in zip(pts, pts[1:]+pts[:1]):
                m.beam(p, q, .1, TRIM, 4)
            for i in range(3):
                q = i*pi/3
                m.wire(end.pt(5.8+r*cos(q), z+r*sin(q), .24), end.pt(5.8-r*cos(q), z-r*sin(q), .24), .07, TRIM)
            # Small pointed heads over the five lights.
            top, wide = 9.5, 5.4/5
            for i in range(5):
                q = 5.8+(i-2)*wide
                for t in (-.5, .5):
                    m.wire(end.pt(q+t*wide, top-.85, .24), end.pt(q, top, .24), .08, TRIM)
            for i in (-2, 0):
                panel = 5.8+(i+1)*1.08
                end.panel(panel, 4.2 if sign < 0 else 5.8, .78, 3.4, GLOW, .145)
            end.box(5.8, 15.95, 11.7, .34, .34, TRIM, .1)
            end.box(5.8, 3, 11.7, .3, .28, TRIM, .1)
        else:
            for i in (-2, 0):
                end.panel(5.8+(i+1)*1.08, 4.2 if sign < 0 else 5.8, .78, 3.4, GLOW, .145)
        for x in (-5.8, 5.8):
            m.box(x, edge-sign*.35, 0, 1.75, 1.75, 11.4, STONE, bottom=False)
            m.box(x, edge-sign*.45, 11.4, 1.45, 1.45, 5.9, STONE, bottom=False)
            if m.detail:
                m.box(x, edge-sign*.35, 11.3, 1.95, 1.95, .28, TRIM)
                m.box(x, edge-sign*.45, 17.2, 1.7, 1.7, .26, TRIM)
            spire(m, x, edge-sign*.45, 17.3, .66, 4.1)
        for x in (-5.8, 5.8):
            # South to north for the east wall, the reverse for the west.
            lo, hi = sorted((sign*10.6, sign*18))
            wall = m.wall((x, lo), (x, hi)) if x > 0 else m.wall((x, hi), (x, lo))
            wall.box(wall.length/2, 15.7, wall.length, .3, .72, TRIM, .1)
            for i in range(2):
                lancet(m, wall, wall.length*(i+.5)/2, 9.3, 1.9, 5.2, 71+sign, mull=1)
                if m.detail:
                    wall.box(wall.length*i/2+.1, 0, .6, .7, 15.6, STONE, .2)


def dial(m, face):
    """Skeleton clock in front of the belfry windows, with plain hour marks."""
    def at(a, r, d=0):
        return face.pt(face.length/2+r*sin(a), 34+r*cos(a), .34+d)
    n = 24 if m.detail else 10
    for r in (1.42, .98):
        for i in range(n):
            if m.detail or r > 1:
                m.wire(at(tau*i/n, r), at(tau*(i+1)/n, r), .07 if m.detail else .11, GOLD)
    for i in range(12 if m.detail else 4):
        a = i*tau/12 if m.detail else i*tau/4
        m.wire(at(a, 1), at(a, 1.4), .085, GOLD)
    for a, r in ((tau*.86, .8), (tau*.17, 1.24)):
        m.wire(at(a, -.2, .06), at(a, r, .06), .08, GOLD)


def tower(m):
    m.box(0, 0, 15, 10.67, 10.67, 7.9, TOWER, top=False, bottom=False)
    m.box(0, 0, 22.9, 10.5, 10.5, 7.5, TOWER, top=False, bottom=False)
    # The belfry corners are chamfered.
    q, c = 5.12, .8
    ring = [(-q+c, -q), (q-c, -q), (q, -q+c), (q, q-c), (q-c, q), (-q+c, q), (-q, q-c), (-q, -q+c)]
    m.prism(ring, 30.4, 37.9, TOWER, cap=LEAD)
    for z, w in ((22.75, 11), (30.25, 10.86), (37.7, 10.65)):
        m.box(0, 0, z, w, w, .34, TRIM)
    m.box(0, 0, 38.04, 9.5, 9.5, .18, LEAD, bottom=False)
    for j, face in enumerate(m.walls(rectangle(0, 0, 10.5, 10.5))):
        for i in (-1, 1):
            lancet(m, face, 5.25+i*1.72, 23.8, 1.55, 4.9, 83+j, mull=1)
            if m.detail:
                face.panel(5.25+i*1.72, 25.9, 1.55, .16, TRIM, .19)
    for j, face in enumerate(m.walls(rectangle(0, 0, 10.24, 10.24))):
        for i in (-1, 1):
            lancet(m, face, 5.12+i*1.72, 31.4, 1.5, 5, pane=LOUVRE, mull=1)
            if m.detail:
                for z in (32, 32.6, 33.2, 34.4, 35):
                    face.panel(5.12+i*1.72, z, 1.5, .11, SHADE, .15)
        dial(m, face)
        # Chequered flint and stone parapet with raised merlons.
        face.box(5.12, 38, 9.2, .36, .85, TRIM, -.2)
        for i in range(6):
            face.box(1.12+i*1.6, 38.85, .86, .36, .62, TRIM, -.2)
        if m.detail:
            for row in range(3):
                for i in range(9):
                    s = 1.1+i*.95+(.475 if row % 2 else 0)
                    if s < 9.3:
                        face.panel(s, 38.06+row*.26, .475, .26, FLINT, .02)
            for i in range(6):
                face.panel(1.12+i*1.6, 39.1, .4, .26, FLINT, .02)
    for x in (-4.7, 4.7):
        for y in (-4.7, 4.7):
            m.column(x, y, 37.9, .95, 3.9, TOWER, 8 if m.detail else 6, phase=pi/8)
            spire(m, x, y, 41.8, .85, 7.2, TOWER, base=.25, n=8, vane=True, crockets=7)
            m.beam((x, y, 48.8), (x, y, 49.85), .07, BLACK, 3)
            m.quad((x, y, 49.3), (x+.62, y, 49.3), (x+.62, y, 49.72), (x, y, 49.72), GOLD)
            m.quad((x, y, 49.72), (x+.62, y, 49.72), (x+.62, y, 49.3), (x, y, 49.3), GOLD)
    m.beam((0, 0, 37.9), (0, 0, 53.2), .13, metal("f2efe4"), 5, .08)
    m.box(0, 0, 53.1, .42, .42, .4, GOLD)
    # Plain flag, without its heraldry.
    flag = [(.1, 0, 50.7), (2.9, .5, 50.35), (2.9, .5, 51.95), (.1, 0, 52.3)]
    m.quad(*flag, "b8463d")
    m.quad(*flag[::-1], "b8463d")
    m.light(0, -6.5, 24, 9, "ffdba4")
    m.light(0, 6.5, 24, 9, "ffdba4")


def hipped(m, ring, z, top, wall, inset):
    m.prism(ring, 0, z, wall, cap=False)
    cx = sum(p[0] for p in ring)/len(ring)
    cy = sum(p[1] for p in ring)/len(ring)
    m.prism([(cx+(x-cx)*1.03, cy+(y-cy)*1.03) for x, y in ring], z, top, SLATE,
            roof=[(cx+(x-cx)*inset, cy+(y-cy)*inset) for x, y in ring])


def north_range(m):
    """Refectory, library and glazed cloister link, simplified as low blocks."""
    blocks = [([(-35.4, 24.6), (-26.4, 25.4), (-27.2, 35.6), (-35.6, 34.8)], 7.1, 9.7),
              ([(-26, 25.4), (-15.7, 26.3), (-16.7, 36.4), (-26.8, 35.5)], 5.6, 8.3),
              ([(-35, 14.1), (-22.8, 14.1), (-23.7, 25), (-35.2, 24.2)], 7.6, 10.4),
              ([(-21.6, 14.4), (-7.6, 14.4), (-7.6, 26.2), (-22.3, 25)], 5.2, 7.7),
              ([(7.4, 20.2), (13.6, 20.2), (13.4, 27.6), (7, 27.3)], 5.2, 7.5),
              ([(6.7, 27.9), (12.9, 28.4), (11.4, 51.7), (5.2, 51.1)], 4.4, 6.9)]
    for b, (ring, z, top) in enumerate(blocks):
        hipped(m, ring, z, top, STONE, .3)
        for j, face in enumerate(m.walls(ring)):
            n = max(2, round(face.length/2.6))
            if m.detail:
                face.box(face.length/2, z-.5, face.length, .26, .5, TRIM, .06)
            for i in range(n):
                s = face.length*(i+.5)/n
                if (i+j) % 3 == 2:
                    if m.detail:
                        for q in (.8, z/2+.2):
                            face.panel(s, q, 1.55, z/2-1.2, FLINT, .05)
                else:
                    light = lit(b, j, i)
                    for t in (-.52, .52):
                        if m.detail or light:
                            face.panel(s+t, .9, .56, z-2.1, GLOW if light else PANE, .06)
    # The covered street follows the old lane between church and library.
    m.box(-14, 12.4, 0, 41, 3.7, 4.2, STONE, top=False, bottom=False)
    lean(m, -34.5, 6.5, 14.25, 4.2, 10.2, 5.5, glass("6f868f"))
    if m.detail:
        for i in range(21):
            x = -34+i*2
            m.beam((x, 14.25, 4.28), (x, 10.3, 5.56), .06, TRIM, 4)
    m.box(-34.2, 13.2, 0, 3, 3, 7.4, FLINT, top=SLATE, bottom=False)
    m.box(10, 15.7, 0, 7, 9, 5.6, FLINT, top=AISLE, bottom=False)


def build(m):
    nave(m)
    choir(m)
    transepts(m)
    tower(m)
    north_range(m)
