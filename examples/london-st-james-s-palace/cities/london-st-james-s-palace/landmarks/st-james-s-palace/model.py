"""St James's Palace, London. Tudor gatehouse and brick ranges around four courts.

Local -Y faces Cleveland Row and Pall Mall, -X faces Marlborough Road and +Y the
garden. The generalized plan comes from OS OpenMap Local. Heights, bays, roofs
and chimneys are original estimates. Clarence House and the Queen's Chapel are
separate buildings and are left out.
"""
from math import cos, hypot, pi, sin, tau

import mapbox_earcut as earcut
import numpy as np
from art import ashlar, brass, brick, circle, clay, glass, setts, shingle, standing_seam, warm, washed

PLACE = dict(
    name="St James's Palace", at=[-0.13796224, 51.50450519], angle=-147.7669,
    group="attraction", view=[-3, -2, 5, 17.95, 56, 171], anchor=[-41, -36, 23], detail=62,
    replace=[[(-68.6, -35.8), (-62.6, -38.2), (69.8, -38.1), (75.8, -30.3), (75.4, -7.8),
              (48.9, -8.2), (49.2, -24.6), (-8, -25.7), (-6.9, -2.3), (26.6, -3.8), (30, -1.5),
              (62.5, -1.7), (61.8, 13.9), (31, 13.9), (31, 45.4), (-61.5, 50.4), (-62, 42.9),
              (-28.3, 41.4), (-28.3, 12.3), (-65.8, 14.5)]],
    lot=dict(surface="plaza",
             ground=[(-69.8, -36.6), (-62.9, -39.5), (-48, -39.5), (-47.7, -41.5), (-34.3, -41.5),
                     (-34, -39.5), (70.5, -39.4), (77, -30.7), (76.6, -6.7),
                     (63.7, -2.7), (62.9, 15), (32, 15), (32, 46.5), (-62.4, 51.6), (-67, 15.6)]),
)

RED = brick("9a6049")        # Tudor gatehouse
BROWN = brick("8a6b57")      # north and east ranges
STATE = brick("93644f")      # garden front and Friary Court
YORK = brick("947860")
STONE = ashlar("d3c19c")
COPE = "b9a78b"
WHITE = "eeeae0"
SHADE = "4a3630"
PANE = glass("414c55")
ROOM = warm("7d7364")
DOOR = "202c3d"
LEAD = "898a86"
SLATE = shingle("666b73")
GREEN = standing_seam("7f9988")
POT = clay("b0573c")
GOLD = brass("d6a743")
YARD = setts("8d877e")
ROSE = setts("a9857b")


def at(ring, i):
    return ring[i], ring[(i+1) % len(ring)]


def crenels(m, w, z, tint, h=.85, pitch=2.15, start=0, end=None):
    """Battlements stand just inside the wall face."""
    end = w.length if end is None else end
    if not m.detail:
        a, b = start, end
        m.quad(w.pt(a, z), w.pt(b, z), w.pt(b, z+h), w.pt(a, z+h), tint)
        m.quad(w.pt(b, z, -.5), w.pt(a, z, -.5), w.pt(a, z+h, -.5), w.pt(b, z+h, -.5), tint)
        m.quad(w.pt(a, z+h), w.pt(b, z+h), w.pt(b, z+h, -.5), w.pt(a, z+h, -.5), COPE)
        return
    n = max(1, round((end-start)/pitch))
    step = (end-start)/n
    for i in range(n):
        w.box(start+(i+.5)*step, z, step*.6, .5, h, tint, -.25, COPE)
    w.panel((start+end)/2, z-.42, end-start, .2, COPE, .07)


def block(m, ring, h, tint, open_edges, steps=(), deck=LEAD, plain=False):
    """Brick range with a flat lead roof. Shared inner walls are drawn only
    above the lower neighbor, where `steps` lists the edge."""
    for i in steps:
        w = m.wall(*at(ring, i))
        m.quad(w.pt(0, 7.5), w.pt(w.length, 7.5), w.pt(w.length, h), w.pt(0, h), tint)
    for i in open_edges:
        w = m.wall(*at(ring, i))
        m.quad(w.pt(0, 0), w.pt(w.length, 0), w.pt(w.length, h), w.pt(0, h), tint)
        if plain:
            w.box(w.length/2, h, w.length, .4, .8, tint, -.2, COPE)
            w.box(w.length/2, h-.3, w.length, .3, .25, COPE, .05)
        else:
            crenels(m, w, h, tint)
    m.cap(ring, h, deck)


def sash(m, w, s, z, wide, h, seed, trim=WHITE, main=True):
    """One dark pane. A few scattered rooms are occupied at both scales."""
    x, y = w.xy(s)
    on = (int(abs(x)*13+abs(y)*29+z*37)+seed*17) % 11 == 0
    if m.detail:
        w.panel(s, z-.14, wide+.36, h+.3, trim, .05)
        w.panel(s, z, wide, h, ROOM if on else PANE, .09)
        w.panel(s, z, .09, h, WHITE, .12)
        if h > 1.3:
            w.panel(s, z+h*.5, wide, .09, WHITE, .12)
    elif main or on:
        w.panel(s, z, wide, h, ROOM if on else PANE, .09)


def bays(m, w, n, floors, seed, a=1.2, b=None, wide=1.15, trim=WHITE, skip=()):
    b = w.length-1.2 if b is None else b
    for f, (z, h) in enumerate(floors):
        for i in range(n):
            if (i, f) not in skip:
                sash(m, w, a+(b-a)*(i+.5)/n, z, wide, h, seed+f*3+i, trim, h > 1.55)


def tudor(wide, h, n=5, k=.38):
    """Four-centred head from the right springing to the left, about s=0."""
    rise = wide*k
    out = []
    for i in range(n+1):
        t = pi*i/n
        out.append((wide/2*cos(t), h-rise+rise*(.78*sin(t)+.22*(1-abs(cos(t))))))
    return out


def fan(m, w, s, z, outline, tint, out):
    pts = [(outline[0][0], 0)]+outline+[(outline[-1][0], 0)]
    for a, b in zip(pts[1:], pts[2:]):
        m.tri(w.pt(s+pts[0][0], z, out), w.pt(s+a[0], z+a[1], out), w.pt(s+b[0], z+b[1], out), tint)


def doorway(m, w, s, wide, h, tint=DOOR):
    n = 8 if m.detail else 4
    if m.detail:
        fan(m, w, s, 0, tudor(wide+.9, h+.45, n), STONE, .07)
    fan(m, w, s, 0, tudor(wide, h, n), tint, .12)


def arcade(m, w, n, top, tint, wide, head, back=3.2, start=0):
    """Open Tudor arches cut through the front wall."""
    step = (w.length-start)/n
    seg = 6 if m.detail else 3
    line = [(0, 0)]
    for i in range(n):
        s = start+(i+.5)*step
        arch = [(s-x, z) for x, z in tudor(wide, head, seg)]
        line += [(s-wide/2, 0)]+arch+[(s+wide/2, 0)]
        for a, b in zip(arch, arch[1:]):
            m.quad(w.pt(*b), w.pt(*a), w.pt(*a, -.6), w.pt(*b, -.6), STONE)
        for q, r in (((s-wide/2, 0), arch[0]), (arch[-1], (s+wide/2, 0))):
            m.quad(w.pt(*r), w.pt(*q), w.pt(*q, -.6), w.pt(*r, -.6), STONE)
        if m.detail:
            outer = [(s-x, z) for x, z in tudor(wide+.62, head+.3, seg)]
            for a, b, c, d in zip(arch, arch[1:], outer[1:], outer):
                m.quad(w.pt(*a, .05), w.pt(*b, .05), w.pt(*c, .05), w.pt(*d, .05), STONE)
            for side in (-1, 1):
                w.panel(s+side*(wide/2+.155), 0, .31, outer[0][1], STONE, .05)
            w.panel(s, .9, wide*.5, 1.7, WHITE, .05-back)
            w.panel(s, 1, wide*.43, 1.5, ROOM if i % 3 == 1 else PANE, .1-back)
    line += [(w.length, 0), (w.length, top), (0, top)]
    p = np.array(line, dtype=np.float64)
    for i, j, k in earcut.triangulate_float64(p, np.array([len(p)], dtype=np.uint32)).reshape(-1, 3):
        m.tri(*(w.pt(*line[q]) for q in (i, j, k)), tint)
    m.quad(w.pt(0, 0, -back), w.pt(w.length, 0, -back), w.pt(w.length, top, -back), w.pt(0, top, -back), SHADE)
    crenels(m, w, top, tint, .7, 1.95)


def gable(m, a, b, half, z, rise, tint, hip=0.):
    """Pitched roof along a to b."""
    d = hypot(b[0]-a[0], b[1]-a[1])
    u, v = (b[0]-a[0])/d, (b[1]-a[1])/d
    q = [(a[0]+v*half, a[1]-u*half), (b[0]+v*half, b[1]-u*half),
         (b[0]-v*half, b[1]+u*half), (a[0]-v*half, a[1]+u*half)]
    r, s = (a[0]+u*hip, a[1]+v*hip, z+rise), (b[0]-u*hip, b[1]-v*hip, z+rise)
    e = [(*p, z) for p in q]
    m.quad(e[0], e[1], s, r, tint)
    m.quad(e[2], e[3], r, s, tint)
    m.tri(e[1], e[2], s, tint)
    m.tri(e[3], e[0], r, tint)


def chimney(m, x, y, z, top, wide=2.2, deep=.95, pots=4, turn=0., tint=BROWN):
    body = top-.75
    m.box(x, y, z, wide, deep, body-z, tint, turn, COPE, False)
    if m.detail:
        m.box(x, y, body-.35, wide+.24, deep+.24, .35, tint, turn, COPE, True)
        for i in range(pots):
            t = (i+.5)/pots*wide-wide/2
            m.column(x+t*cos(turn), y+t*sin(turn), body, .19, .75, POT, 5)
    else:
        m.box(x, y, body, wide*.84, .36, .75, POT, turn, None, False)


def turret(m, x, y, r, top, tint, faces=()):
    """Octagonal stair tower with its own battlements."""
    ring = circle(x, y, r, 8, pi/8)
    h = top-.95
    m.prism(ring, 0, h, tint, cap=LEAD)
    if not m.detail:
        m.prism(ring, h, top, tint, cap=LEAD)
        return
    for z in (4.35, 9.3, h-2.6, h-.25):
        if z < h:
            m.prism(circle(x, y, r+.1, 8, pi/8), z, z+.2, COPE, bottom=True)
    for w in m.walls(ring):
        w.box(w.length/2, h, w.length*.56, .42, .95, tint, -.21, COPE)
    # The first face carries the main column of stair windows.
    for j, i in enumerate(faces):
        w = m.wall(*at(ring, i))
        for k, z in enumerate((3.05, 5.5, 7.8, 10.5, 13, 15.75)):
            if z < h-1.2 and (j == 0 or k in (1, 4)):
                sash(m, w, w.length/2, z, .58, 1.1, i+k*5, STONE)
        if j == 0 and top > 15:
            w.panel(w.length/2, 0, 1.3, 2.6, STONE, .06)
            fan(m, w, w.length/2, 0, tudor(.92, 2.2, 5), DOOR, .11)


def clock(m, w, s, z, face, ink):
    """Lozenge dial, blank apart from hour ticks and hands."""
    r = 1.62
    def p(a, b, out): return w.pt(s+a, z+b, out)
    m.quad(p(0, -r, .1), p(r, 0, .1), p(0, r, .1), p(-r, 0, .1), GOLD)
    d = r-.14
    m.quad(p(0, -d, .14), p(d, 0, .14), p(0, d, .14), p(-d, 0, .14), "293342")
    n = 20 if m.detail else 8
    for i in range(n):
        a, b = tau*i/n, tau*(i+1)/n
        m.tri(p(0, 0, .19), p(cos(a), sin(a), .19), p(cos(b), sin(b), .19), face)
    if m.detail:
        for i in range(12):
            a = tau*i/12
            m.beam(p(.76*cos(a), .76*sin(a), .23), p(.94*cos(a), .94*sin(a), .23), .035, ink, 3)
        for a, q in ((tau*.17, .5), (tau*.42, .78)):
            m.beam(p(0, 0, .25), p(q*cos(a), q*sin(a), .25), .045, ink, 3)


def gatehouse(m):
    x0, half, y0, y1, h = -41, 4.4, -38.4, -28.6, 15.7
    m.box(x0, (y0+y1)/2, 0, half*2, y1-y0, h, RED, top=LEAD, bottom=False)
    front = m.wall((x0-half, y0), (x0+half, y0))
    rear = m.wall((x0+half, y1), (x0-half, y1))
    for k, w in enumerate((front, rear)):
        s = half
        for wide, z, rise in ((5.2, h, .55), (4, h+.55, .55), (2.6, h+1.1, .65)):
            w.box(s, z, wide, .6, rise, RED, -.3, COPE)
        doorway(m, w, s, 3.3, 4.55)
        for z, wide, high, lights in ((5.9, 2.5, 2.5, 3), (9.65, 2, 1.35, 3), (12, 1.8, 1.1, 2)):
            if m.detail:
                w.panel(s, z-.22, wide+.62, high+.46, STONE, .06)
            w.panel(s, z, wide, high, PANE, .1)
            if k == 0 and z > 11 or k == 1 and z < 6:
                w.panel(s-wide/lights/2, z, wide/lights, high, ROOM, .12)
            if m.detail:
                for i in range(1, lights):
                    w.panel(s-wide/2+i*wide/lights, z, .13, high, WHITE, .15)
        clock(m, w, s, h+.05, washed("e8e2cf") if k == 0 else "2a3342", "2a3342" if k == 0 else GOLD)
        m.light(*w.xy(s, 1.5), 3, 6.5, "ffcf94")
    for sx in (-1, 1):
        turret(m, x0+sx*4, y0-.1, 2, 18.6, RED, (5, 4) if sx < 0 else (5, 6))
        turret(m, x0+sx*4, y1+.1, 2.05, 18, RED, (1, 0))
    # Four pale stone lamp posts stand clear of the front turrets.
    for x in (-5.95, -2.2, 2.2, 5.95):
        n = 8 if m.detail else 4
        m.column(x0+x, -40.85, 0, .4, 1, "d8d0bd", n)
        m.column(x0+x, -40.85, 1, .25, 4.1, "d8d0bd", n)
        m.column(x0+x, -40.85, 5.1, .32, .9, "d8d0bd", n, upper=.06)
    # White timber bell lantern and gilded vane.
    y = -33.4
    n = 8
    m.column(x0, y, h, 1.25, 1.9, WHITE, n, phase=pi/8)
    if m.detail:
        for a in range(8):
            t = tau*a/8+pi/8
            m.column(x0+1.02*cos(t), y+1.02*sin(t), h+1.9, .13, 1.2, WHITE, 4)
        m.column(x0, y, h+1.9, .62, 1.2, "555a5d", 6)
    else:
        m.column(x0, y, h+1.9, 1, 1.2, WHITE, n, phase=pi/8)
    m.column(x0, y, h+3.1, 1.3, .18, WHITE, n, phase=pi/8)
    m.lathe(x0, y, [(1.2, h+3.28), (.95, h+3.85), (.42, h+4.4), (.1, h+5.05)], LEAD, n)
    m.ellipsoid(x0, y, h+5.05, .23, .23, .23, GOLD, 6, 4)
    m.beam((x0, y, h+5.2), (x0, y, h+7), .05, GOLD, 4)
    m.box(x0+.2, y, h+6.35, 1.1, .07, .3, GOLD)


def north_and_east(m):
    ne = [(-68.6, -35.8), (-62.6, -38.2), (-45, -38.2), (-45, -28.2), (-57.5, -27.5), (-56.6, -13), (-67.4, -14)]
    block(m, ne, 10, BROWN, (0, 1, 3, 4, 6), (5,))
    floors = ((1.1, 1.5), (4.2, 2.35), (7.55, 1.6))
    corner, north = m.wall(*at(ne, 0)), m.wall(*at(ne, 1))
    bays(m, corner, 2, floors, 1, .7, corner.length-.7)
    bays(m, north, 7, floors, 4, .6, north.length-2, skip=((2, 0), (5, 1), (6, 0)))
    if m.detail:
        doorway(m, north, 5.95, 1.1, 2.45)
        north.box(12.1, 3.6, 2, .7, 3.4, WHITE, .35, LEAD)       # small oriel
        for t in (-.42, .42):
            north.panel(12.1+t, 4.2, .66, 2.05, PANE, .74)
    bays(m, m.wall(*at(ne, 3)), 3, floors, 3)
    bays(m, m.wall(*at(ne, 4)), 4, floors, 2)
    east = m.wall(*at(ne, 6))
    bays(m, east, 7, floors, 5, 2.6, 21.2, skip=((1, 0), (2, 1), (4, 0), (5, 1), (5, 2)))
    turret(m, -67.2, -13.5, 2.45, 12.4, RED, (3, 4))
    for i in range(5):
        chimney(m, -64.9+i*.16, -32+i*3.7, 10, 13.2, 1.5, .95, 3, pi/2)
    chimney(m, -61, -34.6, 10, 14.7, 3, 1.3, 5)
    for x, top in ((-57.6, 13.3), (-54, 13), (-50.6, 13.4), (-47.6, 13.8)):
        chimney(m, x, -31.6, 10, top, 1.9, 1, 4)

    # Two-storey range behind the Marlborough Road arcade.
    e1 = [(-62.4, -13.5), (-56.6, -13), (-55.9, -3.2), (-53.5, -3.3), (-53.5, 10), (-61.9, 10)]
    e2 = [(-53.5, -3.3), (-28, -4.6), (-28.3, 12.3), (-53.5, 13.6)]
    block(m, e1, 8.7, STATE, (1, 2, 4, 5))
    block(m, e2, 8.7, STATE, (0, 2))
    bays(m, m.wall(*at(e1, 5)), 3, ((6.35, 1.3),), 8, 10, 22, 1.3, STONE)
    bays(m, m.wall(*at(e1, 4)), 2, ((6.2, 1.5),), 6, trim=STONE)
    court = m.wall(*at(e2, 2))
    bays(m, court, 7, ((1.2, 1.7), (5.2, 1.85)), 2, trim=STONE, skip=((0, 0), (3, 1)))
    bays(m, m.wall(*at(e2, 0)), 7, ((1.2, 1.7), (5.1, 1.9)), 7, trim=STONE)
    m.quad(court.pt(25.23, 0), (-53.5, 10, 0), (-53.5, 10, 8.7), court.pt(25.23, 8.7), STATE)
    gable(m, (-51, 5), (-31, 3.7), 5.2, 8.7, 2.5, SLATE, 3.5)
    for x, y, top, t in ((-60.6, 1, 12.6, pi/2), (-59.4, 8.6, 12.7, 0), (-48.5, 11.8, 12.2, 0),
                         (-40, 11.3, 11.9, 0), (-32, 10.6, 11.7, 0)):
        chimney(m, x, y, 8.7, top, 2, 1, 4, t)

    # Low arcade, returned around the corner.
    low = [(-67.2, -12), (-62.4, -12), (-61.9, 10), (-53.5, 10), (-53.5, 13.85), (-65.8, 14.5)]
    m.cap(low, 4.55, LEAD)
    arcade(m, m.wall((-65.8, 14.5), (-67.2, -12)), 6, 4.55, STATE, 3.1, 3.5, 3.5)
    arcade(m, m.wall((-53.5, 13.85), (-65.8, 14.5)), 3, 4.55, STATE, 3.1, 3.5, 3.4)


def chapel_and_ambassadors(m):
    chapel = [(-37, -38.2), (-20, -38.2), (-20, -3.8), (-28, -4.6), (-28.2, -29.1), (-37, -28.6)]
    block(m, chapel, 9.1, BROWN, (0, 3, 4), (2,))
    front = m.wall(*at(chapel, 0))
    # Broad stone chapel window.
    s = 9.2
    front.panel(s, 2.35, 5.2, 5.3, STONE, .06)
    front.panel(s, 2.7, 4.6, 4.6, glass("37424c"), .1)
    front.panel(s+1.15, 4.95, 1, 2.1, ROOM, .13)
    if m.detail:
        for i in range(1, 6):
            front.panel(s-2.3+i*4.6/6, 2.7, .15, 4.6, STONE, .16)
        front.panel(s, 4.75, 4.6, .16, STONE, .17)
    sash(m, front, 4.6, 5.4, 1.25, 1.7, 2, STONE)
    sash(m, front, 14.7, 5.4, 1.1, 1.7, 4, STONE)
    west = m.wall(*at(chapel, 3))
    for i in range(6):
        sash(m, west, 2.2+i*4, 5.15, 2.15, 2.5, i+3, STONE)
        if m.detail:
            west.panel(2.2+i*4, 5.15, .11, 2.5, STONE, .14)
            sash(m, west, 2.2+i*4, 1.1, 1.5, 1.75, i+8)
    gable(m, (-24, -36.6), (-24, -5.6), 3.3, 9.1, 2.6, SLATE)
    # Colour Court colonnade.
    m.quad((-31, -28.4, 4.15), (-28.2, -28.4, 4.35), (-28.02, -5, 4.35), (-30.8, -5, 4.15), LEAD)
    m.beam((-31, -28.4, 3.9), (-30.8, -5, 3.9), .3, WHITE, 4)
    for i in range(8):
        m.column(-30.95+i*.025, -27.6+i*3.15, 0, .26, 3.7, STONE, 8 if m.detail else 4)

    link = [(-20, -38.2), (-8, -38.2), (-8, -25.7), (-6.9, -2.3), (-20, -3.8)]
    block(m, link, 9.1, BROWN, (0, 2), (1, 3))
    w = m.wall(*at(link, 0))
    bays(m, w, 3, ((1.2, 1.5), (4.4, 1.9), (7, 1.15)), 3, trim=STONE)
    bays(m, m.wall(*at(link, 2)), 6, ((1.2, 1.7), (4.8, 2.1)), 9)
    gable(m, (-13.2, -35.5), (-13.2, -5), 4.2, 9.1, 2.3, SLATE, 3)

    row = [(-8, -38.2), (49, -38.1), (49.2, -24.6), (-8, -25.7)]
    block(m, row, 8.6, BROWN, (0, 2))
    w = m.wall(*at(row, 0))
    doorway(m, w, 5.6, 3.1, 4.4)
    if m.detail:
        w.panel(5.6, 5.5, 2.3, 1.9, STONE, .05)
    w.panel(5.6, 5.7, 1.8, 1.5, PANE, .1)
    bays(m, w, 14, ((1.1, 1.55), (4.05, 1.9), (6.75, 1.05)), 6, 9.2, w.length-.6)
    back = m.wall(*at(row, 2))
    bays(m, back, 15, ((1.1, 1.7), (4.4, 2)), 5, skip=((13, 0),))
    doorway(m, back, 51.6, 3, 4)
    gable(m, (1, -31.7), (46.5, -31.4), 4.4, 8.6, 2.3, SLATE, 3)
    for i in range(9):
        chimney(m, 1.5+i*5.4, -36.6, 8.6, 12+(i % 3)*.25, 1.7, 1, 3)
    for i in range(4):
        chimney(m, 8+i*10.4, -26.8, 8.6, 11.9, 1.8, .95, 3)

    nw = [(49, -38.1), (69.8, -38.1), (75.8, -30.3), (75.4, -7.8), (48.9, -8.2), (49.2, -24.6)]
    block(m, nw, 9.2, YORK, (0, 1, 2, 3, 4), (5,), plain=True)
    fl = ((1.1, 1.6), (4.1, 2.1), (7.15, 1.3))
    for e, n in ((0, 6), (1, 2), (2, 6), (3, 7), (4, 4)):
        bays(m, m.wall(*at(nw, e)), n, fl, e*4+1)
    gable(m, (52.5, -31.2), (70, -31), 4.9, 9.2, 2.6, SLATE, 4)
    gable(m, (62.5, -24.5), (62.3, -10), 8.4, 9.2, 2.9, SLATE, 5)
    for x, y in ((57, -36.4), (66, -36.4), (73.7, -24), (73.5, -13), (51, -14)):
        chimney(m, x, y, 9.2, 13, 1.9, 1, 4, 0 if y < -30 else pi/2)


def south(m):
    # Friary Court west range, its bay windows and the guard colonnade.
    mid = [(-28, -4.7), (-20, -3.8), (-6.9, -2.3), (-4.3, 10.3), (-2.9, 35.8), (-23.8, 36.5), (-24.1, 12.1), (-28.3, 12.3)]
    block(m, mid, 8.5, STATE, (3, 5))
    w = m.wall(*at(mid, 5))
    for s, wide in ((4.6, 3.3), (15.7, 2.6), (20.2, 2.2)):
        if s != 20.2:
            m.prism([w.xy(s-wide/2-.3, 0), w.xy(s-wide/2+.3, .8), w.xy(s+wide/2-.3, .8), w.xy(s+wide/2+.3, 0)][::1],
                    4.6, 7.55, WHITE, cap=LEAD)
        out = .8 if s != 20.2 else 0
        w.panel(s, 5.2, wide-.75, 2.05, PANE, out+.05)
        if s == 15.7:
            w.panel(s-.45, 5.2, .85, 2.05, ROOM, out+.08)
        if m.detail:
            for t in (-.25, .25):
                w.panel(s+t*(wide-.75), 5.2, .1, 2.05, WHITE, out+.1)
            w.panel(s, 6.2, wide-.75, .1, WHITE, out+.1)
    gable(m, (-19.2, 13), (-18.9, 35.8), 4.1, 8.5, 2.5, GREEN)
    gable(m, (-25, 3.6), (-8, 5), 4.9, 8.5, 2.3, SLATE, 3.5)
    gable(m, (-9.6, 11), (-8.7, 35), 4, 8.5, 2.2, SLATE, 3)
    bays(m, m.wall(*at(mid, 3)), 7, ((1.2, 1.7), (4.8, 2.2)), 7)
    for y, top in ((14.8, 12.5), (22, 13.1), (31, 13.1)):
        chimney(m, -14.3, y, 8.5, top, 2.1, 1.1, 4, pi/2, STATE)
    m.cap([(-28.3, 12.3), (-24.1, 12.1), (-23.8, 36.5), (-28.1, 36.6)], 4.5, LEAD)
    arcade(m, m.wall((-28.1, 36.6), (-28.3, 12.3)), 5, 4.5, STATE, 3.7, 3.55, 3.8)

    # State Apartments. Seventeen bays toward the garden.
    state = [(-31, 36.6), (-2.9, 35.8), (31, 33.2), (31, 45.44), (-31, 48.76)]
    block(m, state, 13, STATE, (0, 1, 2, 3, 4))
    garden = m.wall(*at(state, 3))
    bays(m, garden, 17, ((1.3, 1.9), (5.35, 3.35)), 1, .6, garden.length-.6, 1.25)
    for i in range(17):
        s = .6+(garden.length-1.2)*(i+.5)/17
        if i < 3:
            sash(m, garden, s, 9.45, 1.25, 1.35, i)
        elif m.detail:
            garden.panel(s, 9.45, 1.25, 1.35, "754638", .05)     # blind attic panels
    if m.detail:
        garden.panel(garden.length/2, 11.35, garden.length, .24, COPE, .09)
    inner = m.wall(*at(state, 1))
    bays(m, inner, 9, ((1.3, 1.9), (5.3, 3.1), (9.4, 1.3)), 6)
    end = m.wall(*at(state, 4))
    sash(m, end, 9.8, 1.3, .7, 1.5, 1)
    m.box(-31.35, 39.4, 0, 1, 2.7, 13.9, STATE, top=COPE, bottom=False)
    chimney(m, -31.2, 39.4, 13.9, 16.9, 2.6, 1.3, 4, pi/2, STATE)
    gable(m, (-28, 42.5), (28.5, 39.5), 3.5, 13, 1.5, SLATE, 3)
    for x, y, wide in ((-19, 38.4, 2.2), (-3, 38, 2), (11, 37.2, 2.4), (25.5, 36, 4.2)):
        chimney(m, x, y, 13, 17.2, wide, 1.3, int(wide*1.8), -.06, STATE)

    # Low south wing of Friary Court steps down toward the road.
    a = [(-50, 42.4), (-31, 41.6), (-31, 48.76), (-50, 49.78)]
    b = [(-62, 42.9), (-50, 42.4), (-50, 49.78), (-61.5, 50.4)]
    block(m, a, 7.2, BROWN, (0, 2, 3))
    block(m, b, 4.1, BROWN, (0, 2, 3))
    bays(m, m.wall(*at(a, 0)), 5, ((1.2, 1.6), (4.6, 1.55)), 2, trim=STONE)
    bays(m, m.wall(*at(a, 2)), 5, ((1.2, 1.6), (4.6, 1.55)), 5, trim=STONE)
    bays(m, m.wall(*at(b, 0)), 3, ((1.2, 1.7),), 4, wide=1.9, trim=STONE)
    bays(m, m.wall(*at(b, 3)), 2, ((1.2, 1.7),), 7, trim=STONE)

    # Banqueting Room and Engine Court ranges.
    hall = [(-6.9, -2.3), (26.6, -3.8), (27.9, 19.8), (19.8, 27.8), (12.1, 28.2), (8.1, 25), (7.3, 9.8), (-4.3, 10.3)]
    block(m, hall, 10, STATE, range(7), (7,))
    for e, n in ((0, 9), (1, 6), (2, 3), (3, 2), (5, 4), (6, 3)):
        bays(m, m.wall(*at(hall, e)), n, ((1.2, 1.7), (4.6, 2.5), (8, 1.1)), e*2+3)
    gable(m, (17.6, 1), (18, 24), 6.6, 10, 2.8, SLATE, 5)
    gable(m, (-3.8, 3.4), (10, 2.9), 5, 10, 2.4, SLATE, 4)
    for x, y, t in ((9.7, 8, pi/2), (26, 8, pi/2), (26.5, 16, pi/2), (3, -1.1, 0), (20, -2, 0)):
        chimney(m, x, y, 10, 13.8, 2, 1, 4, t)

    york = [(30, -1.5), (62.5, -1.7), (61.8, 13.9), (31, 13.9)]
    block(m, york, 11.8, YORK, range(4), plain=True)
    front = m.wall(*at(york, 0))
    bays(m, front, 9, ((5.1, 2.3), (8.8, 1.6)), 4)
    for i in range(9):                                        # round-headed ground arcade
        s = 1.2+(front.length-2.4)*(i+.5)/9
        if m.detail:
            front.arch(s, 0, 2.7, 3.85, STONE, .05, 6)
        front.arch(s, 0, 2.2, 3.5, SHADE, .1, 6 if m.detail else 3)
    front.box(front.length/2, 4.2, front.length, .25, .25, COPE, .05)
    bays(m, m.wall(*at(york, 1)), 4, ((1.2, 2), (4.7, 2.5), (8.7, 1.6)), 8)
    gable(m, (32.8, 6.2), (59.6, 6.1), 5.9, 11.8, 2.6, SLATE, 5)
    for x, y in ((33.2, 12.4), (46, 12.6), (59, 12.4), (39, -.2), (53, -.3)):
        chimney(m, x, y, 11.8, 15.7, 2.3, 1.1, 4)


def courts(m):
    m.cap([(-57.5, -27.5), (-28.2, -29.1), (-27.6, -4.8), (-55.9, -3.2)], .07, YARD)
    m.cap([(-65.4, 14.5), (-24.1, 12.1), (-23.8, 36.5), (-28.1, 41.4), (-62, 42.8)], .07, ROSE)
    m.cap([(-67.1, -12), (-62.4, -12), (-61.9, 10), (-53.5, 10), (-53.5, 13.8), (-65.4, 14.5)], .07, YARD)
    m.cap([(-4.3, 10.3), (7.3, 9.8), (8.1, 25), (12.1, 28.2), (19.8, 27.8), (27.9, 19.8), (26.6, -3.8), (30, -1.6), (31, 33.2), (-2.9, 35.8)], .07, YARD)
    m.cap([(-8, -25.7), (49.2, -24.6), (48.9, -8.2), (62, -1.8), (30, -1.6), (26.6, -3.8), (-6.9, -2.3)], .07, YARD)
    # Railings and gates between Friary Court and Marlborough Road.
    a, b = (-65.5, 15.2), (-62.2, 42.5)
    if m.detail:
        w = m.wall(b, a)
        for z in (.35, 1.45):
            m.wire(w.pt(0, z), w.pt(w.length, z), .035, "25282b")
        for i in range(29):
            s = w.length*i/28
            m.wire(w.pt(s, 0), w.pt(s, 1.85 if i % 4 == 0 else 1.6), .045 if i % 4 == 0 else .025, "25282b")
    for x, y in ((-31, 16), (-31, 33), (-31.6, -8), (0, -23.4), (28, -22.8), (-66.4, 28)):
        m.light(x, y, 3.2, 6, "ffc98a")
    # Sentry boxes flank the Friary Court colonnade.
    for y in (17.2, 31.8):
        m.box(-29.2, y, 0, 1, 1.05, 2.25, "2b3950", bottom=False)
        gable(m, (-29.85, y), (-28.6, y), .65, 2.25, .5, "39424b")
        if m.detail:
            m.wall((-29.7, y+.5), (-29.7, y-.5)).panel(.5, .15, .62, 1.75, "d9d6cc", .03)


def build(m):
    courts(m)
    north_and_east(m)
    chapel_and_ambassadors(m)
    south(m)
    gatehouse(m)
