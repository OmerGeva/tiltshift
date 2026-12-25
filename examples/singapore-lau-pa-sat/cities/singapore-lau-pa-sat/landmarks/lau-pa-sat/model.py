"""Lau Pa Sat, the octagonal cast-iron market of 1894 on Raffles Quay.

Eight gabled entrances face the middle of each side. Eight passages run from
them to a central lantern, with an open air well between each pair.
"""
from math import cos, pi, sin, tau
from art import (along, ashlar, clear_glass, edges, glass, metal,
                 rectangle, shingle, standing_seam, warm, washed)

T = pi/8


def octagon(apothem):
    r = apothem/cos(T)
    return [(r*cos(tau*i/8-T), r*sin(tau*i/8-T)) for i in range(8)]


def by_side(k, r, u):
    a = k*pi/4
    return r*cos(a)-u*sin(a), r*sin(a)+u*cos(a)


# The low western annex, set off the diagonal side. Center distance, offset
# along that side, depth and length come from the cited building outline.
ANNEX_SIDE, ANNEX_R, ANNEX_U, ANNEX_W, ANNEX_L = 5, 45.2, 7.0, 9.6, 15.5


def annex_ring(grow=0):
    w, d = ANNEX_W/2+grow, ANNEX_L/2+grow
    return [by_side(ANNEX_SIDE, ANNEX_R+x, ANNEX_U+y)
            for x, y in ((-w, -d), (w, -d), (w, d), (-w, d))]


def lot_ground():
    ring = octagon(39.9)
    lo, hi = ANNEX_U-ANNEX_L/2-1, ANNEX_U+ANNEX_L/2+1
    far = ANNEX_R+ANNEX_W/2+1
    bay = [by_side(ANNEX_SIDE, *p) for p in ((39.9, lo), (far, lo), (far, hi), (39.9, hi))]
    return ring[:ANNEX_SIDE+1]+bay+ring[ANNEX_SIDE+1:]


PLACE = dict(name="Lau Pa Sat", at=[103.850409, 1.280611], angle=-33.4,
             group="attraction", view=[0, 0, 7, 18.95, 56, 40], detail=52,
             replace=[octagon(37.0), annex_ring()],
             lot=dict(ground=lot_ground(), surface="plaza"))

# Half plan widths from the center, then heights.
EAVE, VENT, RIDGE, WELL, HUB = 37.0, 27.2, 24.9, 21.0, 10.6
EAVE_Z, VENT_Z, RIDGE_Z = 5.9, 10.0, 11.9
TIP, GABLE, APEX_Z = 38.5, 6.9, 10.8      # entrance gables
PASS, PASS_Z, PASS_EAVE = 4.2, 11.3, 8.7  # roofs over the eight passages
DECK = .75

TILE = shingle("a85a42")
TILE_SHADE = shingle("9c5039")
SHEET = standing_seam("9a4a3c")
WHITE = "ece6da"
TRIM = metal("e6e1d5")
MORTAR = "dcc9b6"
IRON = metal("2f5140")
IRON_LIGHT = metal("4d7458")
CREAM = ashlar("dccdae")
SHADOW = "3d3a35"
FLOOR = "ab866d"   # solid paint, since paving fades into the live map
STEP = ashlar("a9a198")
FAN = washed("cdbf8e")
PANE = glass("4a5a5c")
SIGNS = ("7b3f38", "355a52", "8b6a3c", "4c5661")


class Side:
    """Coordinates of one side: r outward, u along it, z up."""
    def __init__(self, k):
        a = k*pi/4
        self.k, self.c, self.s = k, cos(a), sin(a)

    def __call__(self, r, u, z):
        return (r*self.c-u*self.s, r*self.s+u*self.c, z)

    def xy(self, r, u):
        return self(r, u, 0)[:2]


def half(r):
    return r*sin(T)/cos(T)


def ring_roof(m, p):
    e, v, d = half(EAVE), half(VENT), half(RIDGE)
    top = APEX_Z-VENT_Z
    valley = top*GABLE/(APEX_Z-EAVE_Z)
    for q in (-1, 1):
        pts = [p(EAVE, q*GABLE, EAVE_Z), p(EAVE, q*e, EAVE_Z),
               p(VENT, q*v, VENT_Z), p(VENT, q*valley, VENT_Z)]
        m.quad(*(pts if q > 0 else pts[::-1]), TILE)
        # Two planes of the entrance gable, running back into the main slope.
        pts = [p(TIP, q*GABLE, EAVE_Z), p(EAVE, q*GABLE, EAVE_Z),
               p(VENT, q*valley, VENT_Z), p(VENT-.4, 0, APEX_Z), p(TIP, 0, APEX_Z)]
        for tri in ((0, 1, 2), (0, 2, 3), (0, 3, 4)):
            m.tri(*[pts[i] for i in (tri if q > 0 else tri[::-1])], TILE_SHADE)
        # Pale underside of the projecting gable.
        soffit = [p(TIP-.05, 0, APEX_Z-.16), p(EAVE-1, 0, APEX_Z-.16),
                  p(EAVE-1, q*GABLE, EAVE_Z-.16), p(TIP-.05, q*GABLE, EAVE_Z-.16)]
        m.quad(*(soffit if q > 0 else soffit[::-1]), WHITE)
    # Shadow gap under the raised ventilating ridge.
    m.quad(p(VENT-.3, -v, VENT_Z-.1), p(VENT-.3, v, VENT_Z-.1),
           p(VENT-.3, v, VENT_Z+.75), p(VENT-.3, -v, VENT_Z+.75), SHADOW)
    w = half(VENT+.5)
    m.quad(p(VENT+.5, -w, VENT_Z+.62), p(VENT+.5, w, VENT_Z+.62),
           p(RIDGE, d, RIDGE_Z), p(RIDGE, -d, RIDGE_Z), SHEET)
    i = half(WELL)
    m.quad(p(RIDGE, -d, RIDGE_Z), p(RIDGE, d, RIDGE_Z),
           p(WELL, i, 9.55), p(WELL, -i, 9.55), TILE_SHADE)
    # Low walls and tiled roof over one passage.
    b = RIDGE-1.0
    for q in (-1, 1):
        pts = [p(b, q*PASS, PASS_EAVE), p(HUB-.6, q*PASS, PASS_EAVE),
               p(HUB-.6, 0, PASS_Z), p(b, 0, PASS_Z)]
        m.quad(*(pts[::-1] if q < 0 else pts), TILE if q > 0 else TILE_SHADE)
        wall = [p(WELL+1, q*PASS, 7.1), p(HUB-.6, q*PASS, 7.1),
                p(HUB-.6, q*PASS, PASS_EAVE), p(WELL+1, q*PASS, PASS_EAVE)]
        m.quad(*(wall if q > 0 else wall[::-1]), CREAM)


def ridges(m, p):
    """Pale mortar lines over the hips and passages."""
    r = .15
    n = 4 if m.detail else 3
    m.beam(p(HUB-.4, 0, PASS_Z+.02), p(RIDGE, 0, PASS_Z+.02), r, MORTAR, n)
    h = half
    m.beam(p(EAVE, h(EAVE), EAVE_Z+.03), p(VENT, h(VENT), VENT_Z+.03), r, "c98d74", n)
    m.beam(p(VENT+.5, h(VENT+.5), VENT_Z+.64), p(RIDGE, h(RIDGE), RIDGE_Z), r, MORTAR, n)
    m.beam(p(RIDGE, -h(RIDGE), RIDGE_Z), p(RIDGE, h(RIDGE), RIDGE_Z), .17, MORTAR, n)
    m.beam(p(TIP, 0, APEX_Z+.03), p(VENT, 0, APEX_Z+.03), .13, "8f4a3a", n)


def cresting(m, p):
    w = half(RIDGE)
    m.wire(p(RIDGE, -w, RIDGE_Z+.62), p(RIDGE, w, RIDGE_Z+.62), .04, TRIM)
    if not m.detail:
        return
    m.wire(p(RIDGE, -w, RIDGE_Z+.28), p(RIDGE, w, RIDGE_Z+.28), .03, TRIM)
    n = 22
    for i in range(n):
        a, b = -w+2*w*i/n, -w+2*w*(i+1)/n
        c = (a+b)/2
        m.wire(p(RIDGE, a, RIDGE_Z), p(RIDGE, c, RIDGE_Z+.62), .025, TRIM)
        m.wire(p(RIDGE, c, RIDGE_Z+.62), p(RIDGE, b, RIDGE_Z), .025, TRIM)
        m.wire(p(RIDGE, c, RIDGE_Z+.5), p(RIDGE, c, RIDGE_Z+.95), .03, TRIM)


def air_well(m, k):
    """Glazed cover in the open well at one corner of the octagon."""
    a = k*pi/4+T
    c, s = cos(a), sin(a)

    def at(x, y, z):
        return (x*c-y*s, x*s+y*c, z)

    inner = PASS/sin(T)
    corner = WELL/cos(T)
    sx, sy = WELL*cos(T)+PASS*sin(T), WELL*sin(T)-PASS*cos(T)
    m.quad(at(inner, 0, 7.15), at(sx, -sy, 7.15), at(corner, 0, 7.15), at(sx, sy, 7.15), "625b53")
    x0, x1, w0, w1 = inner+2.1, sx-.3, .55, sy-.85
    z0, z1 = 8.0, 9.5
    pane = clear_glass("c9d6d6") if m.detail else glass("9fb0b1")
    ends = [(x0, w0, z0, z0+.65), (x1, w1, z0, z1)]
    (xa, wa, za, ta), (xb, wb, zb, tb) = ends
    if m.detail:
        # An opaque pale tray keeps the skylight readable through its glass.
        m.quad(at(xa, -wa, za-.1), at(xb, -wb, zb-.1), at(xb, wb, zb-.1), at(xa, wa, za-.1), "a9b2ae")
    m.quad(at(xa, -wa, za), at(xb, -wb, zb), at(xb, 0, tb), at(xa, 0, ta), pane)
    m.quad(at(xa, 0, ta), at(xb, 0, tb), at(xb, wb, zb), at(xa, wa, za), pane)
    m.tri(at(xb, -wb, zb), at(xb, wb, zb), at(xb, 0, tb), TRIM)
    m.wire(at(xa, 0, ta+.04), at(xb, 0, tb+.04), .08, TRIM)
    for q in (-1, 1):
        m.wire(at(xa, q*wa, za+.04), at(xb, q*wb, zb+.04), .08, TRIM)
        if m.detail:
            for i in range(1, 7):
                t = i/6
                x, w, z, top = (u+(v-u)*t for u, v in zip(*ends))
                m.wire(at(x, q*w, z+.04), at(x, 0, top+.04), .045, TRIM)


def fascia(m, p):
    """White boards with a scalloped lower edge."""
    e = half(EAVE)
    drop = .42

    def board(a, b, n):
        low = [(x, y, z-drop) for x, y, z in (a, b)]
        m.quad(low[0], low[1], b, a, WHITE)
        if m.detail:
            for i in range(n):
                u, v = along(*low, i/n), along(*low, (i+1)/n)
                x, y, z = along(u, v, .5)
                m.tri((x, y, z-.24), v, u, WHITE)

    board(p(EAVE+.05, -e, EAVE_Z), p(EAVE+.05, -GABLE, EAVE_Z), 17)
    board(p(EAVE+.05, GABLE, EAVE_Z), p(EAVE+.05, e, EAVE_Z), 17)
    board(p(TIP+.04, -GABLE-.05, EAVE_Z+.06), p(TIP+.04, 0, APEX_Z+.1), 16)
    board(p(TIP+.04, 0, APEX_Z+.1), p(TIP+.04, GABLE+.05, EAVE_Z+.06), 16)


def fanlight(m, p):
    """Semicircular iron fan in the gable over each entrance."""
    r, base, radius = EAVE-.6, 5.5, 4.15
    front = r+.12

    def at(a, d, out=0):
        return p(front+out, d*cos(a), base+d*sin(a))

    # Dark lacework behind the glazed fan fills the triangle.
    x = GABLE*(APEX_Z-base-.2)/(APEX_Z-EAVE_Z)
    m.tri(p(r, -x, base), p(r, x, base), p(r, 0, APEX_Z-.2), "4c5748")
    n = 16 if m.detail else 8
    for i in range(n):
        m.tri(at(0, 0), at(pi*i/n, radius), at(pi*(i+1)/n, radius), FAN)
        m.wire(at(pi*i/n, radius, .1), at(pi*(i+1)/n, radius, .1), .13, IRON)
    ribs = 10 if m.detail else 5
    for i in range(1, ribs):
        a = pi*i/ribs
        m.wire(at(a, 1.0, .1), at(a, radius, .1), .075, IRON)
    hub = 8 if m.detail else 4
    for i in range(hub):
        m.tri(at(0, 0, .1), at(pi*i/hub, 1.05, .1), at(pi*(i+1)/hub, 1.05, .1), IRON_LIGHT)
        if m.detail:
            m.wire(at(pi*i/hub, 2.75, .1), at(pi*(i+1)/hub, 2.75, .1), .05, IRON)
    m.box(*p.xy(r+.1, 0), base-.32, .34, 9.4, .36, IRON, p.k*pi/4)
    if m.detail:
        # A small open rosette under the apex.
        for i in range(8):
            a, b = tau*i/8, tau*(i+1)/8
            m.wire(p(front+.05, .42*cos(a), APEX_Z-.95+.42*sin(a)),
                   p(front+.05, .42*cos(b), APEX_Z-.95+.42*sin(b)), .05, "a9b69a")


def arcade(m, p):
    """Iron columns, set-back stalls and one open passage."""
    a = p.k*pi/4
    line, wall, back = EAVE-1.4, EAVE-5, 24.5
    w = half(wall)
    # Soffit between the stalls and the eaves.
    e = half(EAVE-.1)
    m.quad(p(wall, -w, EAVE_Z-.4), p(wall, w, EAVE_Z-.4),
           p(EAVE-.1, e, EAVE_Z-.4), p(EAVE-.1, -e, EAVE_Z-.4), "bfb298")
    for u in (-13.6, -9.1, -4.7, 4.7, 9.1, 13.6):
        x, y = p.xy(line, u)
        m.column(x, y, DECK, .17, EAVE_Z-DECK-.4, IRON, 8 if m.detail else 4, cap=False)
        if not m.detail:
            continue
        m.column(x, y, DECK, .29, .75, IRON, 8, .2)
        m.column(x, y, 4.0, .19, .4, IRON_LIGHT, 8, .36)
        for q in (-1, 1):
            if (abs(u) == 4.7 and u*q < 0) or (abs(u) == 13.6 and u*q > 0):
                continue
            # Quarter-round brackets form shallow arches between columns.
            arc = [p(line, u+q*1.9*(1-cos(t*pi/6)), 4.05+1.4*sin(t*pi/6)) for t in range(4)]
            for s, t in zip(arc, arc[1:]):
                m.wire(s, t, .08, IRON)
            m.wire(p(line, u, 4.95), p(line, u+q*.75, 5.42), .05, IRON_LIGHT)
    for q in (-1, 1):
        lo, hi = sorted((q*w, q*4.6))
        m.quad(p(wall, lo, DECK), p(wall, hi, DECK), p(wall, hi, EAVE_Z-.35), p(wall, lo, EAVE_Z-.35), CREAM)
        # One side of the passage.
        side = [p(back, q*4.6, DECK), p(wall, q*4.6, DECK),
                p(wall, q*4.6, EAVE_Z-.35), p(back, q*4.6, EAVE_Z-.35)]
        m.quad(*(side if q < 0 else side[::-1]), "8d7f68")
        bay = (hi-lo)/2
        for j in range(2):
            u = lo+bay*(j+.5)
            on = (p.k*5+j*3+(q > 0)*2) % 7 < 3
            f = wall+.06
            tint = warm("c9a26a") if on else PANE
            m.quad(p(f, u-1.55, 1.75), p(f, u+1.55, 1.75), p(f, u+1.55, 3.35), p(f, u-1.55, 3.35), tint)
            # Plain fascia panel. It carries no lettering.
            sign = SIGNS[(p.k*3+j+(q > 0)*2) % 4]
            m.quad(p(f+.05, u-1.8, 3.5), p(f+.05, u+1.8, 3.5), p(f+.05, u+1.8, 4.2), p(f+.05, u-1.8, 4.2), sign)
            if m.detail:
                m.box(*p.xy(wall+.3, u), 1.5, .7, 3.5, .14, TRIM, a)
                m.quad(p(f, u-1.75, DECK), p(f, u+1.75, DECK), p(f, u+1.75, 1.5), p(f, u-1.75, 1.5), "6d5d4c")
                for z in (4.5, 4.75, 5.0, 5.25):
                    m.wire(p(f, lo+.1, z), p(f, hi-.1, z), .035, "9c8f75")
    m.quad(p(back, -4.6, DECK), p(back, 4.6, DECK), p(back, 4.6, EAVE_Z-.35), p(back, -4.6, EAVE_Z-.35), "50473c")
    m.quad(p(back+.1, -2.6, 1.7), p(back+.1, 2.6, 1.7), p(back+.1, 2.6, 3.2), p(back+.1, -2.6, 3.2), warm("b98f5c"))
    m.light(*p(EAVE-3.4, 0, 3.4), 7.5, "ffc27a")
    if m.detail:
        for q in (-1, 1):
            m.light(*p(EAVE-2.6, q*9.1, 3.9), 4.2, "ffcf90")


def deck(m):
    # The outer edge of the steps encloses the published 5,100 square metres.
    for i, (r, z) in enumerate(((39.2, .25), (38.75, .5), (38.3, DECK))):
        if m.detail or i == 2:
            m.prism(octagon(r), 0 if i == 0 or not m.detail else z-.25, z, STEP,
                    cap=FLOOR if i == 2 else STEP)

def annex(m):
    """Low hipped annex with plain openings toward the plaza."""
    ring = annex_ring(-.55)
    m.prism(ring, 0, 3.7, CREAM, cap=False)
    eaves = annex_ring()
    m.prism(eaves, 3.35, 3.65, WHITE, cap=False, bottom=True)
    ends = [by_side(ANNEX_SIDE, ANNEX_R, ANNEX_U+q*(ANNEX_L-ANNEX_W)/2) for q in (-1, 1)]
    a, b = [(*p, 6.0) for p in ends]
    e = [(*p, 3.65) for p in eaves]
    m.tri(e[0], e[1], a, TILE_SHADE)
    m.quad(e[1], e[2], b, a, TILE)
    m.tri(e[2], e[3], b, TILE_SHADE)
    m.quad(e[3], e[0], a, b, TILE)
    for p, q in ((e[0], a), (e[1], a), (e[2], b), (e[3], b), (a, b)):
        m.beam(p, q, .1, MORTAR, 4 if m.detail else 3)
    for j, face in enumerate(m.walls(ring)):
        n = 3 if j % 2 else 2
        for i in range(n):
            s = face.length*(i+.5)/n
            face.panel(s, .9, 2.6, 1.9, warm("c9a26a") if (j*2+i) % 5 == 1 else PANE)
            if m.detail:
                face.box(s, .75, 2.9, .3, .15, TRIM, .1)


def square(h):
    return rectangle(0, 0, 2*h, 2*h)


def tower(m):
    """Raised central roof, lantern and four-faced clock turret."""
    hub = octagon(HUB)
    m.prism(hub, 8.4, 12.0, CREAM, cap=False)
    m.prism(octagon(HUB+.55), 11.95, 15.5, TILE, cap=TILE, roof=octagon(3.4))
    for a, b in zip(octagon(HUB+.55), octagon(3.4)):
        m.beam((*a, 12.0), (*b, 15.52), .13, MORTAR, 4 if m.detail else 3)
    rim = octagon(HUB+.55)
    for a, b in edges(rim):
        m.beam((*a, 11.95), (*b, 11.95), .16, MORTAR, 4 if m.detail else 3)

    # Glazed lantern.
    m.prism(square(2.5), 14.9, 20.2, WHITE, cap=False)
    m.prism(square(2.62), 14.9, 15.65, TRIM)
    for j, face in enumerate(m.walls(square(2.5))):
        c = face.length/2
        for q in (-1, 1):
            tint = warm("a58d68") if (j+q) % 4 == 0 else PANE
            if m.detail:
                face.arch(c+q*.52, 16.0, .86, 3.75, tint, .05, 6)
                for z in (17.1, 18.2):
                    face.panel(c+q*.52, z, .86, .07, TRIM, .08)
                for z in (15.95, 17.25, 18.55):
                    face.panel(c+q*1.8, z, .92, 1.05, "d5cec1", .04)
                face.box(c+q*1.12, 15.7, .13, .2, 4.2, TRIM, .06)
            else:
                face.panel(c+q*.52, 16.0, .86, 3.6, tint)
        if m.detail:
            face.box(c, 15.7, .13, .2, 4.2, TRIM, .06)
    m.prism(square(2.95), 20.2, 20.45, TRIM, bottom=m.detail)
    m.prism(square(2.85), 20.45, 21.55, "aaa79f", cap=False, roof=square(1.66))
    # Arched pediments with finials flank every corner of the lantern.
    for face in m.walls(square(2.88)):
        for s in (.62, face.length-.62):
            face.arch(s, 20.4, 1.0, .95, WHITE, .08, 5 if m.detail else 3)
            m.wire(face.pt(s, 21.3, .05), face.pt(s, 22.25, .05), .05, TRIM)
            if m.detail:
                face.arch(s, 20.48, .64, .66, "b8b3a8", .11, 5)

    m.prism(square(1.62), 21.45, 22.35, WHITE, cap=False)
    m.prism(square(1.95), 22.35, 22.6, TRIM, bottom=m.detail)
    m.prism(square(1.72), 22.6, 25.1, WHITE, cap=False)
    gable = 1.05
    for face in m.walls(square(1.72)):
        c = face.length/2
        if m.detail:
            for i in range(9):
                face.panel(c-1.36+i*.34, 21.72, .17, .42, "bcb5a8")
        # A crossed gable roof covers the turret, one gable over each dial.
        x = [face.pt(c-2.0, 25.0, .22), face.pt(c+2.0, 25.0, .22), face.pt(c, 25.1+gable, .22)]
        m.tri(*x, WHITE)
        top = (0, 0, 25.1+gable)
        m.tri(x[1], top, x[2], "b9b5ac")
        m.tri(x[2], top, x[0], "b9b5ac")
        m.wire(x[0], x[2], .08, TRIM)
        m.wire(x[2], x[1], .08, TRIM)
        dial(m, face, c, 23.92)
        m.light(*face.pt(c, 23.9, 1.2), 3.2, "ffe7bd")
    crown(m)


def dial(m, face, c, z):
    radius = 1.12

    def at(a, d, out=.09):
        return face.pt(c+d*sin(a), z+d*cos(a), out)

    n = 20 if m.detail else 10
    for i in range(n):
        a, b = tau*i/n, tau*(i+1)/n
        m.tri(at(0, 0), at(b, radius), at(a, radius), washed("f3ead2"))
        m.wire(at(a, radius, .13), at(b, radius, .13), .06, "2c3234")
    if m.detail:
        for i in range(12):
            a = tau*i/12
            m.wire(at(a, .82, .13), at(a, 1.02, .13), .055, "2c3234")
    for a, d in ((10.15*tau/12, .55), (9*tau/60, .88)):
        m.wire(at(a, -.12, .16), at(a, d, .16), .06, "2c3234")


def crown(m):
    """Open ogee ribs, spire and weather vane."""
    profile = [(1.22, 25.75), (1.18, 26.5), (.82, 27.3), (.3, 27.95), (.12, 28.4)]
    ribs = 8
    for i in range(ribs):
        a = tau*i/ribs+T
        pts = [(r*cos(a), r*sin(a), z) for r, z in profile]
        for u, v in zip(pts, pts[1:]):
            m.wire(u, v, .07, TRIM)
        if m.detail:
            b = a+tau/ribs
            for r, z in profile[1:3]:
                m.wire((r*cos(a), r*sin(a), z), (r*cos(b), r*sin(b), z), .04, TRIM)
    m.column(0, 0, 25.9, .07, 3.6, TRIM, 6 if m.detail else 4, .03)
    m.column(0, 0, 28.35, .2, .3, TRIM, 6 if m.detail else 4, .08)
    m.wire((-.6, 0, 29.05), (.6, 0, 29.05), .04, TRIM)
    m.wire((0, -.6, 29.05), (0, .6, 29.05), .04, TRIM)


def build(m):
    deck(m)
    annex(m)
    for k in range(8):
        p = Side(k)
        ring_roof(m, p)
        ridges(m, p)
        cresting(m, p)
        fascia(m, p)
        fanlight(m, p)
        arcade(m, p)
        air_well(m, k)
        x, y, z = p(RIDGE, half(RIDGE), RIDGE_Z)
        m.wire((x, y, z), (x, y, z+1.5), .07, TRIM)
    tower(m)
