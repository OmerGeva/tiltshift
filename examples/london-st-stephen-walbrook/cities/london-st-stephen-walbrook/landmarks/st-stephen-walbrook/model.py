"""St Stephen Walbrook, 1672 to 1717, by Christopher Wren.

The origin is the centre of the rectangular church. +X runs east along the
nave, +Y north toward the Mansion House. The tower and porch front Walbrook
on the west. Body length and breadth are published. Other sizes are estimates.
"""
from math import cos, pi, sin, tau

from art import (ashlar, brass, circle, edges, glass, metal,
                 rectangle, standing_seam, warm, window)

L, B = 13.385, 9.88               # half of 87 ft 10 in and 64 ft 10 in
TX, TY, TW = -18.45, 4.75, 6.1    # tower centre and width
DX = 2.4                          # dome centre, east of the middle

PLACE = dict(
    name="St Stephen Walbrook", at=[-0.0897997, 51.5126148], angle=-22,
    group="attraction", view=[-4, 0, 12, 18.95, 49, 154], detail=60,
    replace=[[[-21.5, -9.6], [-13.385, -9.6], [-13.385, -9.88], [13.385, -9.88],
              [13.385, 9.88], [-12.2, 9.88], [-12.2, 10.4], [-15.8, 10.4],
              [-15.8, 7.8], [-21.5, 7.8]]],
    lot=dict(ground=[[-22.1, -9.95], [14.0, -9.95],
                     [14.0, 10.7], [-11.6, 10.7], [-11.6, 11.2], [-16.5, 11.2],
                     [-16.5, 8.6], [-22.1, 8.6]], surface="plaza"),
)

PORTLAND = ashlar("dcd8cb")
STONE = "d8d3c5"
TRIM = "e6e1d3"
RAG = ashlar("a59a83")
RUBBLE = ashlar("8b8171")
BROWN = ashlar("aa8b61")
OCHRE = "cba873"
RENDER = "c9c1af"
LEAD = standing_seam("8d969c")
FLAT = "8a9297"
COPPER = "9db596"
RIB = "b4c6aa"
GOLD = brass("e2b13c")
DARK = "3b3631"
PANE = glass("35424a")
LAMP = window("35424a")
IRON = metal("2c2e30")


def loop(m, x0, y0, x1, y1, z, h, out, tint, inner=.35):
    """A coping or stringcourse around a rectangle, open in the middle."""
    a = [(x0-out, y0-out), (x1+out, y0-out), (x1+out, y1+out), (x0-out, y1+out)]
    b = [(x0+inner, y0+inner), (x1-inner, y0+inner), (x1-inner, y1-inner), (x0+inner, y1-inner)]
    m.sides(a, z, a, z+h, tint)
    m.cap(a, z+h, tint, [b])
    m.sides(b[::-1], z, b[::-1], z+h, tint)
    c = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    for (p, q), (r, s) in zip(edges(a), edges(c)):
        m.quad((*q, z), (*p, z), (*r, z), (*s, z), tint)


def oval(m, w, s, z, rx, rz, tint, out):
    n = 16 if m.detail else 8
    for i in range(n):
        a, b = tau*i/n, tau*(i+1)/n
        m.tri(w.pt(s, z, out), w.pt(s+rx*cos(a), z+rz*sin(a), out),
              w.pt(s+rx*cos(b), z+rz*sin(b), out), tint)


def eye(m, w, s, z, rx, rz, lit=False, trim=STONE):
    oval(m, w, s, z, rx+.2, rz+.2, trim, .04)
    oval(m, w, s, z, rx, rz, LAMP if lit else PANE, .08)
    if m.detail:
        for d in (-.33, 0, .33):
            w.panel(s+d*rx*2, z-rz*.72, .035, rz*1.44, "77746b", .1)
            w.panel(s, z+d*rz*2-.02, rx*1.44, .035, "77746b", .11)


def arched(m, w, s, z, width, h, lit=False, trim=STONE, edge=.2, bars=3):
    n = 10 if m.detail else 5
    w.arch(s, z-edge*.5, width+2*edge, h+edge*1.5, trim, .04, n)
    w.arch(s, z, width, h, LAMP if lit else PANE, .08, n)
    if m.detail:
        for i in range(1, bars):
            w.panel(s-width/2+width*i/bars, z, .05, h-width*.32, "77746b", .1)
        for i in range(1, round(h/.8)):
            if i*.8 < h-width*.4:
                w.panel(s, z+i*.8, width, .05, "77746b", .11)


def body(m):
    ring = [(-L, -B), (L, -B), (L, B), (-L, B)]
    m.prism(ring, 0, 5.7, RUBBLE, cap=False)
    m.prism(ring, 5.7, 9.85, BROWN, cap=FLAT)
    loop(m, -L, -B, L, B, 9.75, .4, .16, STONE, .45)
    south, east, north, west = m.walls(ring)
    # The rendered south-west corner and the paler west return.
    south.panel(2.1, 6.3, 4.2, 3.45, RENDER, .025)
    west.panel(west.length/2, .02, west.length, 9.73, RENDER, .025)
    if m.detail:
        south.panel(south.length/2, 5.62, south.length, .14, "93866f", .05)
        for s in (.35, 18.9):
            x, y = south.xy(s, .14)
            m.beam((x, y, 0), (x, y, 9.5), .09, IRON, 5)
            m.box(x, y, 9.3, .4, .3, .4, IRON)
    for i, x in enumerate((-11.5, -7.2, -3.2, 1.8, 6.7, 10.8)):
        eye(m, south, x+L, 7.35, .92, .62, i in (1, 4))
        if x > -11:
            eye(m, north, L-x, 7.35, .92, .62, i == 3)
    # West return, seen above the lower street buildings.
    arched(m, west, B+5.7, 4.9, 1.45, 3.7, True)
    eye(m, west, B+8.2, 7.7, .72, .72)
    eye(m, west, B-8.1, 7.7, .75, .75)
    # East front to the churchyard.
    for y in (-5.9, 5.9):
        arched(m, east, B+y, 4.2, 1.5, 3.6, y > 0)
    for y in (-8.55, 8.55):
        eye(m, east, B+y, 7.6, .68, .68)
    east.panel(B+8.4, 0, 1.5, 2.7, STONE, .04)
    east.panel(B+8.4, 0, 1.15, 2.45, DARK, .08)


def clerestory(m):
    """The cross-shaped upper church under low lead roofs."""
    z, e, a, t, q = 9.8, 12.95, 3.75, 3.3, 6.1
    x0, x1 = DX-q, DX+q
    # One continuous outline: nave, crossing, transepts and chancel.
    ring = [(-L, -a), (x0, -a), (x0, -q), (DX-t, -q), (DX-t, -B), (DX+t, -B), (DX+t, -q),
            (x1, -q), (x1, -a), (L, -a), (L, a), (x1, a), (x1, q), (DX+t, q), (DX+t, B),
            (DX-t, B), (DX-t, q), (x0, q), (x0, a), (-L, a)]
    for k, (p, r) in enumerate(edges(ring)):
        if k == len(ring)-1:
            continue
        flush = k in (4, 9, 14)
        w = m.wall(p, r)
        w.panel(w.length/2, z, w.length, e-z, BROWN if flush else OCHRE, .02 if flush else 0)
        w.box(w.length/2, e-.12, w.length+.36, .36, .24, "6d6a62", .06)
    m.cap(ring, e, FLAT)
    south, north = m.wall((-L, -a), (x0, -a)), m.wall((x0, a), (-L, a))
    for i, s in enumerate((2.3, 6.4)):
        arched(m, south, s, 10.75, 1.45, 1.35, i == 1, OCHRE, .12)
        arched(m, north, s, 10.75, 1.45, 1.35, i == 0, OCHRE, .12)
    for side in (-1, 1):
        pairs = (((x0, side*q), (DX-t, side*q)), ((DX+t, side*q), (x1, side*q)), ((x1, side*a), (L, side*a)))
        for i, (p, r) in enumerate(pairs):
            w = m.wall(p, r) if side < 0 else m.wall(r, p)
            arched(m, w, w.length/2, 10.75, 1.4, 1.35, i == 1 and side < 0, OCHRE, .12)
        # The transept lunette, a half-round light with an inner ring.
        w = m.wall((DX-t, -B), (DX+t, -B)) if side < 0 else m.wall((DX+t, B), (DX-t, B))
        lunette(m, w, t, 10.3, 1.75, side < 0)
        for s in (-.25, 2*t+.25):
            w.box(s, 10.15, .55, .7, .95, STONE, -.35)
    # The tall east light, with its stepped arch below the gable.
    # The chancel front stands just proud of the aisle coping.
    m.box(L+.05, 0, 0, .4, 2*a, 5.7, RUBBLE, top=False, bottom=False)
    m.box(L+.05, 0, 5.7, .4, 2*a, 7.13, BROWN, bottom=False)
    east = m.wall((L+.25, -a), (L+.25, a))
    arched(m, east, a, 4.4, 3.3, 7.65, False, "bfa77e", .45, 5)
    # Low hipped lead roofs, meeting the drum.
    hip(m, (-L, -a), (x0+.4, a), e+.02, 14.15, west=0, east=0)
    hip(m, (x1-.4, -a), (L, a), e+.02, 14.05, west=0, east=2.2)
    for side in (-1, 1):
        y, inner = side*(B+.02), side*(q-.6)
        p = [(DX-t, y, e+.02), (DX+t, y, e+.02), (DX+t, inner, e+.02), (DX-t, inner, e+.02)]
        r, s = (DX, side*(B-2.3), 14.0), (DX, inner, 14.0)
        if side < 0:
            m.tri(p[0], p[1], r, LEAD); m.quad(p[1], p[2], s, r, LEAD); m.quad(p[3], p[0], r, s, LEAD)
        else:
            m.tri(p[1], p[0], r, LEAD); m.quad(p[2], p[1], r, s, LEAD); m.quad(p[0], p[3], s, r, LEAD)


def lunette(m, w, s, z, r, lit):
    n = 14 if m.detail else 7
    def fan(rad, tint, out):
        for i in range(n):
            a, b = pi*i/n, pi*(i+1)/n
            m.tri(w.pt(s, z, out), w.pt(s+rad*cos(a), z+rad*sin(a), out),
                  w.pt(s+rad*cos(b), z+rad*sin(b), out), tint)
    fan(r+.22, "c3a677", .06)
    fan(r, PANE, .1)
    fan(.92, STONE, .14)
    fan(.7, LAMP if lit else PANE, .18)
    if m.detail:
        for i in range(1, 8):
            a = pi*i/8
            m.beam(w.pt(s+.95*cos(a), z+.95*sin(a), .12), w.pt(s+r*cos(a), z+r*sin(a), .12), .025, "77746b", 4)


def hip(m, low, high, z, top, west, east):
    x0, y0 = low
    x1, y1 = high
    a, b = (x0+west, 0, top), (x1-east, 0, top)
    m.quad((x0, y0, z), (x1, y0, z), b, a, LEAD)
    m.quad((x1, y1, z), (x0, y1, z), a, b, LEAD)
    m.tri((x1, y0, z), (x1, y1, z), b, LEAD)
    if m.detail:
        m.beam(a, b, .08, "a4abaf", 4)


def dome(m):
    n = 32 if m.detail else 20
    base, r, h = 14.35, 6.2, 5.75
    m.lathe(DX, 0, [(7.15, 12.98), (6.75, 13.75), (6.4, 14.0), (6.4, base), (r, base)], "a8b0b3", n)
    top = 1.42
    steps = 8 if m.detail else 5
    end = .985*pi/2*(1-2*top/(pi*r))
    curve = [(r*cos(end*i/steps), base+h*sin(end*i/steps)) for i in range(steps+1)]
    m.lathe(DX, 0, curve, COPPER, n)
    if m.detail:
        for k in range(24):
            a = tau*k/24
            pts = [(DX+(p+.02)*cos(a), (p+.02)*sin(a), z+.02) for p, z in curve]
            m.rail(pts, .05, RIB, 3)
    z = curve[-1][1]
    # Lantern: a copper kerb, eight glazed lights, a bell-shaped cap and vane.
    m.lathe(DX, 0, [(1.75, z-.1), (1.75, z+.18), (1.35, z+.3)], "6f9a72", n//2)
    z += .28
    m.column(DX, 0, z, 1.32, .4, TRIM, 16)
    core = circle(DX, 0, 1.08, 8, pi/8)
    m.prism(core, z+.4, z+2.15, TRIM, cap=False)
    for i, w in enumerate(m.walls(core)):
        w.panel(w.length/2, z+.5, .56, 1.55, warm("4b5a5e") if i % 3 == 0 else PANE, .04)
        if m.detail:
            w.panel(w.length/2, z+1.25, .56, .04, TRIM, .07)
            w.panel(w.length/2, z+.5, .04, 1.55, TRIM, .07)
    if m.detail:
        for i in range(8):
            a = pi/8+tau*i/8
            m.box(DX+1.17*cos(a), 1.17*sin(a), z+.4, .24, .16, 1.75, TRIM, a)
    m.lathe(DX, 0, [(1.1, z+2.12), (1.5, z+2.2), (1.5, z+2.4), (1.32, z+2.45)], TRIM, 16)
    m.lathe(DX, 0, [(1.42, z+2.42), (1.14, z+2.75), (1.02, z+3.15), (.72, z+3.6), (.15, z+3.85)], COPPER, 16)
    finial(m, DX, 0, z+3.8, 2.6)


def finial(m, x, y, z, h):
    """A gilded ball, rod and plain swallow-tailed vane."""
    m.lathe(x, y, [(.12, z), (.14, z+.2), (.28, z+.36), (.28, z+.54), (.1, z+.72)], GOLD, 8)
    m.beam((x, y, z+.7), (x, y, z+h), .045, GOLD, 4)
    p = [(x-.38, y, z+h-.55), (x+.5, y, z+h-.55), (x+.36, y, z+h-.38), (x+.5, y, z+h-.2), (x-.38, y, z+h-.2)]
    for face in (p, p[::-1]):
        a = face[2]
        for i in (3, 4, 0):
            j = (i+1) % 5
            m.tri(a, face[i], face[j], GOLD)


def tower(m):
    h = TW/2
    x0, x1, y0, y1 = TX-h, TX+h, TY-h, TY+h
    ring = rectangle(TX, TY, TW, TW)
    top, bands = 23.0, (6.3, 11.8, 16.0)
    m.prism(ring, 0, 11.8, RAG, cap=False)
    south, east, north, west = m.walls(ring)
    m.prism(ring, 11.8, top, PORTLAND, cap=FLAT)
    # Older rubble continues for one more stage on the street's north side.
    north.panel(h, 11.9, TW, 4.1, RAG, .02)
    loop(m, x0, y0, x1, y1, 0, .75, .14, STONE)
    for z in bands:
        loop(m, x0, y0, x1, y1, z, .24, .09, TRIM)
    for w in (south, east, north, west):
        arched(m, w, h, 17.9, 1.6, 3.3, False, TRIM, .28, 1)
        w.panel(h, 17.95, 1.55, 2.5, DARK, .11)
        w.box(h, 17.62, 2.4, .3, .16, TRIM, .06)
        if m.detail:
            for i in range(11):
                w.box(h, 18.0+i*.24, 1.5, .12, .07, "5b4a3e", .15)
    if m.detail:
        # Dressed quoins stop the ragstone at each street corner.
        for w in (west, north, south):
            for i in range(14):
                z = .85+i*.78
                if not any(abs(z+.2-b) < .4 for b in bands):
                    for s in (.36, TW-.36):
                        w.panel(s, z, .72 if i % 2 else .5, .4, STONE, .03)
        x, y = north.xy(1.0, .12)
        m.beam((x, y, 0), (x, y, 22.4), .1, IRON, 5)
        x, y = north.xy(1.0, .2)
        m.box(x, y, 22.1, .45, .4, .5, IRON)
    eye(m, west, h, 13.9, .55, .7, trim=TRIM)
    for z, lit in ((2.6, False), (7.7, True)):
        west.panel(h, z-.2, 1.5, 2.9, STONE, .04)
        west.panel(h, z, 1.05, 2.45, LAMP if lit else PANE, .08)
        west.box(h, z+2.65, 1.8, .4, .2, TRIM, .1)
        west.box(h, z-.32, 1.6, .3, .16, TRIM, .08)
    # Cornice and balustrade.
    loop(m, x0, y0, x1, y1, top-.3, .22, .16, TRIM)
    loop(m, x0, y0, x1, y1, top-.08, .24, .4, TRIM)
    if m.detail:
        for w in m.walls(ring):
            for i in range(22):
                w.box((i+.5)*TW/22, top-.2, .13, .18, .12, TRIM, .24)
    z = top+.16
    loop(m, x0, y0, x1, y1, z, .16, .02, STONE, .32)
    loop(m, x0, y0, x1, y1, z+.86, .16, .05, STONE, .36)
    for w in m.walls(ring):
        for s in (.16, h-1.15, h+1.15):
            w.box(s, z+.1, .42, .36, .95, STONE, -.16)
        if m.detail:
            for a, b in ((.4, h-1.4), (h-.9, h+.9), (h+1.4, TW-.4)):
                n = round((b-a)/.31)
                for i in range(n):
                    x, y = w.xy(a+(i+.5)*(b-a)/n, -.15)
                    m.lathe(x, y, [(.05, z+.14), (.1, z+.38), (.05, z+.88)], STONE, 5)
        else:
            w.box(h, z+.14, TW-.4, .07, .74, "bcb7aa", -.15)
    for x, y in ((x0+.16, y0+.16), (x1-.16, y0+.16), (x1-.16, y1-.16), (x0+.16, y1-.16)):
        urn(m, x, y, z+1.02, .62)
    steeple(m, top)


def urn(m, x, y, z, h):
    r = h*.32
    m.lathe(x, y, [(r*.9, z), (r*.4, z+h*.2), (r, z+h*.45), (r*.8, z+h*.68), (r*.25, z+h*.8), (0, z+h)],
            STONE, 8 if m.detail else 4)


def steeple(m, z):
    """Five diminishing open stages, with Ionic columns grouped at the corners."""
    corners = [(a, b) for a in (-1, 1) for b in (-1, 1)]
    m.box(TX, TY, z, 3.1, 3.1, 1.25, PORTLAND, bottom=False)
    c0, c1, e1 = z+1.55, z+4.65, z+5.45
    for a, b in corners:
        x, y = TX+a*1.2, TY+b*1.2
        m.box(x, y, z, 1.12, 1.12, 1.55, PORTLAND, bottom=False)
        m.box(TX+a*.83, TY+b*.83, z+1.25, .5, .5, c1-z-1.25, PORTLAND, top=False, bottom=False)
        for u, v in ((1.53, 1.53), (1.53, .93), (.93, 1.53)):
            p, q = TX+a*u, TY+b*v
            m.column(p, q, c0, .155, c1-c0, TRIM, 10 if m.detail else 5, .13, False)
            if m.detail:
                m.box(p, q, c0, .4, .4, .12, TRIM)
                m.box(p, q, c1-.2, .42, .42, .2, TRIM)
        m.box(x, y, c1, 1.1, 1.1, .5, PORTLAND)
        m.box(x, y, c1+.5, 1.34, 1.34, .3, TRIM)
        m.prism(rectangle(x, y, .9, .9), e1, e1+.5, STONE, roof=rectangle(x, y, .5, .5))
        urn(m, x, y, e1+.5, .85)
    m.box(TX, TY, c1, 2.5, 2.5, .5, PORTLAND)
    m.box(TX, TY, c1+.5, 2.7, 2.7, .3, TRIM)
    m.box(TX, TY, e1, 2.0, 2.0, .45, PORTLAND, bottom=False)
    s0, s1 = e1+.45, e1+2.35
    for a, b in corners:
        x, y = TX+a*.66, TY+b*.66
        m.box(x, y, s0, .54, .54, s1-s0, PORTLAND, top=False, bottom=False)
        m.box(x, y, s1, .74, .74, .26, TRIM)
        m.lathe(x, y, [(.1, s1+.26), (.21, s1+.42), (.21, s1+.55), (0, s1+.7)], STONE, 8 if m.detail else 4)
    m.box(TX, TY, s1, 1.35, 1.35, .26, TRIM)
    o = s1+.26
    m.box(TX, TY, o, 1.05, 1.05, .95, PORTLAND, bottom=False)
    for w in m.walls(rectangle(TX, TY, 1.05, 1.05)):
        oval(m, w, .525, o+.5, .25, .25, DARK, .03)
    at = o+.95
    for width, height in ((.86, .6), (.62, .62), (.4, .65), (.22, .5)):
        m.box(TX, TY, at, width+.26, width+.26, .12, TRIM)
        m.prism(rectangle(TX, TY, width, width), at+.12, at+height, PORTLAND,
                roof=rectangle(TX, TY, width*.86, width*.86))
        at += height
    finial(m, TX, TY, at-.05, 1.95)


def west_end(m):
    # The rounded lobby between tower and nave, as tall as the clerestory.
    lobby = [(-L+.02, -3.75), (-14.6, -3.65), (-15.7, -3.2), (-16.5, -2.45), (-16.95, -1.5),
             (-17.05, 1.72), (-15.38, 1.72), (-15.38, 3.75), (-L+.02, 3.75)]
    lobby = lobby[::-1]
    m.prism(lobby, 0, 12.8, RENDER, cap=False)
    rim = [(x-.12 if x < -13.5 else x, y*1.03) for x, y in lobby]
    m.prism(rim, 12.8, 13.05, "6d6a62", cap=False, bottom=True)
    peak = (-L+.02, 0, 14.15)
    for a, b in edges(rim):
        if not (a[0] > -13.5 and b[0] > -13.5):
            m.tri((*a, 13.05), (*b, 13.05), peak, LEAD)
    # The corniced street porch.
    x, y0, y1, top = -21.2, -2.6, 1.72, 7.0
    ring = [(x, y0), (-16.9, y0), (-16.9, y1), (x, y1)]
    m.prism(ring, 0, top, ashlar("cdc6b5"), cap=FLAT)
    m.box((x-16.9)/2, (y0+y1)/2, top-.42, 4.6, 4.5, .2, TRIM, top=FLAT)
    m.box((x-16.9)/2-.06, (y0+y1)/2, top-.22, 4.85, 4.6, .3, TRIM, top=FLAT)
    w = m.wall((x, y1), (x, y0))
    s, n = w.length/2, 12 if m.detail else 6
    w.arch(s, 0, 2.35, 4.45, TRIM, .06, n)
    w.arch(s, 0, 1.75, 4.1, DARK, .1, n)
    w.panel(s, .35, 1.0, 2.7, warm("6a5238"), .13)
    for d in (-1.13, 1.13):
        w.box(s+d, 0, .4, .3, 3.05, TRIM, .1)
        w.box(s+d, 3.05, .56, .44, .22, TRIM, .12)
        w.box(s+d*1.65, 0, .4, .2, top-.5, STONE, .05)
    w.box(s, 0, 2.0, .7, .14, STONE, .2)
    eye(m, w, s, 5.45, .5, .6, trim=TRIM)
    if m.detail:
        w.box(s, 4.35, .34, .3, .45, TRIM, .1)
        # A plain swag over the oculus.
        pts = [w.pt(s+1.15*cos(pi*i/8), 5.75+.62*sin(pi*i/8), .12) for i in range(9)]
        m.rail(pts, .09, STONE, 5)
        x2, y2 = w.xy(w.length-.12, .12)
        m.beam((x2, y2, 0), (x2, y2, 6.5), .07, IRON, 5)
    m.light(x-.6, (y0+y1)/2, 3.1, 4.5, "ffc987")
    # The plain modern stair annex on the north.
    ax, ay, aw, ad = -14.0, 9.1, 3.6, 2.6
    m.box(ax, ay, 0, aw, ad, 5.85, ashlar("cfc8b8"), top=FLAT, bottom=False)
    loop(m, ax-aw/2, ay-ad/2, ax+aw/2, ay+ad/2, 5.35, .16, .08, TRIM, .3)
    loop(m, ax-aw/2, ay-ad/2, ax+aw/2, ay+ad/2, 5.85, .2, .08, TRIM, .3)
    # Recessed infill joining the annex to the tower.
    m.box(-14.42, 5.8, 0, 2.02, 4.1, 5.85, RENDER, top=FLAT, bottom=False)
    w = m.wall((ax+aw/2, ay+ad/2), (ax-aw/2, ay+ad/2))
    w.panel(aw/2, 1.75, 1.95, 1.7, TRIM, .03)
    w.arch(aw/2, 1.75, .85, 2.35, TRIM, .04, 8)
    w.arch(aw/2, 1.9, .55, 2.05, LAMP, .07, 8)
    for d in (-.68, .68):
        w.panel(aw/2+d, 1.9, .34, 1.4, PANE, .07)
    w = m.wall((ax-aw/2, ay+ad/2), (ax-aw/2, ay-ad/2))
    w.panel(1.4, 0, 1.45, 2.75, TRIM, .03)
    w.panel(1.4, 0, 1.1, 2.5, "55402f", .07)
    if m.detail:
        for i in range(12):
            m.beam((-15.7+i*.3, 10.2, 6.0), (-15.7+i*.3, 10.2, 6.95), .02, IRON, 4)
        m.beam((-15.7, 10.2, 6.95), (-12.3, 10.2, 6.95), .03, IRON, 4)
        m.beam((-15.7, 10.2, 6.95), (-15.7, 7.9, 6.95), .03, IRON, 4)


def corner(m):
    """The plain attached shop at 38 Walbrook, with a blank sign panel."""
    x0, x1, y0, y1, top = -21.3, -L-.03, -9.6, -2.62, 6.35
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.prism(ring, 0, top, "cfc6b6", cap=FLAT)
    loop(m, x0, y0, x1, y1, top-.1, .3, .07, "b9b1a3", .3)
    south, west = m.wall((x0, y0), (x1, y0)), m.wall((x0, y1), (x0, y0))
    for i, s in enumerate((1.35, 3.5, 5.65)):
        for j, z in enumerate((.95, 3.95)):
            west.panel(s, z-.08, 1.36, 1.86, "4a4640", .03)
            west.panel(s, z, 1.2, 1.7, LAMP if (i, j) in ((0, 0), (2, 1)) else PANE, .06)
            if m.detail:
                west.panel(s, z+.95, 1.2, .06, "4a4640", .08)
                west.box(s, z-.2, 1.5, .2, .12, STONE, .05)
    for i, s in enumerate((4.3, 6.5)):
        south.panel(s, 3.87, 1.36, 1.86, "4a4640", .03)
        south.panel(s, 3.95, 1.2, 1.7, LAMP if i else PANE, .06)
    south.panel(4.3, 0, 6.4, 2.75, "3b3f3d", .03)
    for i in range(4):
        south.panel(1.95+i*1.57, .3, 1.35, 2.2, LAMP if i == 2 else PANE, .06)
    south.panel(4.3, 2.85, 6.4, .5, "56605a", .05)


def paving(m):
    m.cap([tuple(p) for p in PLACE["lot"]["ground"]], .03, "aaa79f")


def build(m):
    paving(m)
    body(m)
    clerestory(m)
    dome(m)
    west_end(m)
    corner(m)
    tower(m)
