"""Limestone nave with deep arched bays and a stepped carillon tower.

Local frame: origin on the nave ridge, +Y up the nave towards the chancel.
Plan positions and roof heights follow the 2017 USGS lidar points.
Openings, tracery and carving are simplified interpretations.
"""
from math import cos, pi, sin
import numpy as np
from art import (ashlar, circle, earcut, edges, glass, metal, rectangle,
                 shingle, warm, washed)

PLACE = dict(
    name="Rockefeller Memorial Chapel",
    at=[-87.59704839, 41.78853245],
    angle=1.09,
    group="landmark",
    order=10,
    detail=66,
    replace=[],
    view=[4, -2, 24, 18.2, 60, -36],
    anchor=[12.6, 10.4, 63],
)

STONE = ashlar("d3c8b3")
PLAIN = washed("d0c5b0")
TRIM = washed("e0d6c2")
SHADE = washed("b9ad98")
WEATHER = washed("aaa08f")
SLATE = shingle("7b838b")
LEAD = metal("626f77")
PANE = glass("3b4a59")
LOUVRE = glass("39414a")
ROOM = warm("4b4c50")
DOOR = washed("5d4031")
BASE = -1.2


# -- pieces in the plane of a wall: s along, z up, out towards the viewer

def arch(s, z, width, spring, rise, n):
    """Counterclockwise outline of a flat-pointed opening."""
    top = []
    for i in range(2*n+1):
        a = pi*i/(2*n)
        t = min(a, pi-a)
        top.append((s+width/2*cos(a), spring+rise*(.8*sin(t)+.4*t/pi)))
    return [(s-width/2, z), (s+width/2, z)] + top


def sheet(w, ring, tint, out=0., holes=()):
    points = list(ring)+[p for h in holes for p in h]
    ends = np.cumsum([len(ring)]+[len(h) for h in holes], dtype=np.uint32)
    xyz = [w.pt(s, z, out) for s, z in points]
    flat = np.array(points, dtype=np.float64)
    for i, j, k in earcut.triangulate_float64(flat, ends).reshape(-1, 3):
        w.model.tri(xyz[i], xyz[j], xyz[k], tint)


def reveal(w, ring, front, back, tint):
    for a, b in edges(ring[::-1]):
        w.model.quad(w.pt(*a, back), w.pt(*b, back), w.pt(*b, front), w.pt(*a, front), tint)


def bar(w, a, b, r, out, tint=TRIM):
    w.model.beam(w.pt(*a, out), w.pt(*b, out), r, tint, 4)


def tracery(w, s, z, width, spring, rise, lights, out, lit=()):
    """Glass, mullions and simple curved bars. Lit lights match at both scales."""
    m = w.model
    n = 5 if m.detail else 3
    sheet(w, arch(s, z, width, spring, rise, n), PANE, out)
    step = width/lights
    for i in lit:
        w.panel(s-width/2+step*(i+.5), z+.25, step-.3, spring-z-.5, ROOM, out+.04)
    for i in range(1, lights):
        w.box(s-width/2+step*i, z, .24, .24, spring-z+.12*rise, TRIM, out+.1)
    if not m.detail:
        return
    for i in range(lights):
        c = s-width/2+step*(i+.5)
        bar(w, (c-step/2, spring-.45), (c, spring+.4*step), .1, out+.1)
        bar(w, (c+step/2, spring-.45), (c, spring+.4*step), .1, out+.1)
    # A central eyelet and two flanking ones fill the head.
    for dx, dz, r in ((0, .62, .19), (-.25, .4, .13), (.25, .4, .13)):
        ring = circle(s+dx*width, spring+dz*rise, min(r*width, .27*rise), 8, pi/8)
        for a, b in edges(ring):
            bar(w, a, b, .09, out+.1)
    for k in range(1, int((spring-z)/1.5)):
        w.panel(s, z+1.5*k, width, .07, "2c343d", out+.06)


def lancet(w, s, z, width, h, tint, out=.06):
    n = 3 if w.model.detail else 1
    rise = width*.7
    sheet(w, arch(s, z, width, z+h-rise, rise, n), tint, out)


def wedge(w, s, width, out, z, back, front, tint=STONE, inner=0.):
    """A buttress stage with a weathered slope from the wall to its face."""
    m = w.model
    l, r = s-width/2, s+width/2
    m.quad(w.pt(l, z, out), w.pt(r, z, out), w.pt(r, front, out), w.pt(l, front, out), tint)
    m.quad(w.pt(l, front, out), w.pt(r, front, out), w.pt(r, back, inner), w.pt(l, back, inner), WEATHER)
    m.quad(w.pt(r, z, out), w.pt(r, z, inner), w.pt(r, back, inner), w.pt(r, front, out), tint)
    m.quad(w.pt(l, z, inner), w.pt(l, z, out), w.pt(l, front, out), w.pt(l, back, inner), tint)


def gablet(w, s, width, out, z, eave, peak, inner=0.):
    """A buttress stage finished by the chapel's steep little stone gable."""
    m = w.model
    l, r = s-width/2, s+width/2
    sheet(w, [(l, z), (r, z), (r, eave), (s, peak), (l, eave)], STONE, out)
    m.quad(w.pt(r, z, out), w.pt(r, z, inner), w.pt(r, eave, inner), w.pt(r, eave, out), STONE)
    m.quad(w.pt(l, z, inner), w.pt(l, z, out), w.pt(l, eave, out), w.pt(l, eave, inner), STONE)
    m.quad(w.pt(r, eave, out), w.pt(r, eave, inner), w.pt(s, peak, inner), w.pt(s, peak, out), WEATHER)
    m.quad(w.pt(l, eave, inner), w.pt(l, eave, out), w.pt(s, peak, out), w.pt(s, peak, inner), WEATHER)


def coping(w, a, b, z, tint=TRIM):
    w.box((a+b)/2, z, b-a, .5, .28, tint, -.12)


# -- the body

def side(m, sign):
    """One long nave wall. s runs with the wall, y converts from the site."""
    lo, hi = -38.3, 31.9
    if sign > 0:
        w = m.wall((8.9, lo), (8.9, hi))
        at = lambda y: y-lo
    else:
        w = m.wall((-8.9, hi), (-8.9, lo))
        at = lambda y: hi-y
    n = 5 if m.detail else 3
    top = 25.5 if sign > 0 else 26.05
    bays = [(-26.2, 8.6, (0,)), (-14, 8.6, ()), (-2.7, 7.6, (1,)), (23.1, 7.8, (1,) if sign > 0 else (0,))]
    holes = [arch(at(y), 8.5, width, 17.4, 5.5, n) for y, width, _ in bays]
    sheet(w, [(0, BASE), (w.length, BASE), (w.length, top), (0, top)], STONE, 0, holes)
    # A shared inner face closes the parapet towards the roof.
    m.quad(w.pt(w.length, 24.6, -.4), w.pt(0, 24.6, -.4), w.pt(0, top, -.4), w.pt(w.length, top, -.4), PLAIN)
    coping(w, 0, w.length, top)
    for hole, (y, width, lit) in zip(holes, bays):
        reveal(w, hole, 0, -.95, SHADE)
        sheet(w, hole, PLAIN, -.95)
        tracery(w, at(y), 8.7, 3.9, 17.1, 3.9, 2, -.86, lit)
        if m.detail:
            # Moulded hood around the deep arch.
            for a, b in zip(hole[2:], hole[3:]):
                bar(w, a, b, .17, .05)
    if m.detail:
        for i in range(24):
            w.panel(1.5+i*2.93, top-.85, .5, .5, WEATHER, .03)
    for y in (-36.5, -32.5, -20, -8, 28.5):
        gablet(w, at(y), 1.5, .72, 8, 22.1, 23.9)
        wedge(w, at(y), 1.9, 1.05, 8, 20.6, 19.3)
        if sign > 0 and y > 20:
            continue            # the north-east wing is built against this one
        wedge(w, at(y), 1.7, 2.05, BASE, 11, 9.6)
    # Low aisles with a slate lean-to roof.
    runs = [(-31.2, 3.2)] + ([] if sign > 0 else [(17.7, 28.5)])
    for y0, y1 in runs:
        a, b = sorted((at(y0), at(y1)))
        for s0, s1, u0, u1, z0, z1, tint in (
                (a, b, 1.5, 1.5, BASE, 5.8, STONE), (a, b, 1.7, 0, 5.8, 8.3, SLATE)):
            m.quad(w.pt(s0, z0, u0), w.pt(s1, z0, u0), w.pt(s1, z1, u1), w.pt(s0, z1, u1), tint)
        for s, flip in ((a, 1), (b, -1)):
            tri = [w.pt(s, BASE, 0), w.pt(s, BASE, 1.5), w.pt(s, 5.8, 1.5), w.pt(s, 8.2, 0)]
            m.quad(*(tri if flip > 0 else tri[::-1]), STONE)
        w.box((a+b)/2, 5.45, b-a, .3, .3, TRIM, 1.6)
        w.box((a+b)/2, .7, b-a, .24, .3, TRIM, 1.55)
        if m.detail:
            for y in (-29, -26.2, -23.4, -17, -14, -11, -5, -2, 20.2, 23, 25.8):
                if y0 < y < y1:
                    lancet(w, at(y), 2.1, .75, 2.5, PANE, 1.54)


def turret(m, x, y, r, z, belt, eave, tip):
    """Octagonal pinnacle with an open-looking lantern and a pyramid cap."""
    m.column(x, y, z, r, eave-z, PLAIN, 8, r*.94, cap=False, phase=pi/8)
    m.column(x, y, eave, r*1.02, tip-eave, TRIM, 8, .06, phase=pi/8)
    for h in (belt, eave-.2):
        m.column(x, y, h, r*1.1, .26, TRIM, 8, phase=pi/8)
    if m.detail:
        for w in m.walls(circle(x, y, r*.97, 8, pi/8)):
            lancet(w, w.length/2, belt+.5, w.length*.42, eave-belt-1, SHADE, .06)


def front(m):
    """South gable, great window, sculptural band and recessed doors."""
    w = m.wall((-8.9, -38.3), (8.9, -38.3))
    c = w.length/2
    n = 7 if m.detail else 4
    window = arch(c, 10.4, 10.2, 19.2, 5, n)
    crown = [(c-6, 27.8), (c, 30.6), (c+6, 27.8)]
    outline = [(0, BASE), (2*c, BASE), (2*c, 26)] + crown[::-1] + [(0, 26)]
    sheet(w, outline, STONE, 0, [window])
    m.quad(w.pt(c+6, 25.6, -.7), w.pt(c, 25.6, -.7), w.pt(*crown[1], -.7), w.pt(*crown[2], -.7), PLAIN)
    m.quad(w.pt(c, 25.6, -.7), w.pt(c-6, 25.6, -.7), w.pt(*crown[0], -.7), w.pt(*crown[1], -.7), PLAIN)
    for a, b in zip(crown, crown[1:]):
        m.quad(w.pt(*a, .25), w.pt(*b, .25), w.pt(*b, -.75), w.pt(*a, -.75), TRIM)
        bar(w, a, b, .23, .1)
    reveal(w, window, 0, -1.3, SHADE)
    sheet(w, window, PLAIN, -1.3)
    tracery(w, c, 10.7, 8.2, 18.2, 4.7, 4, -1.2, (1, 3))
    w.box(c, 30.2, .95, .8, 1.15, TRIM, .1)
    if m.detail:
        for a, b in zip(window[2:], window[3:]):
            bar(w, a, b, .22, .08)
        # Blank canopied niches step up with the gable. No figures are drawn.
        for i in range(-5, 6):
            z = 27.35+2.8*(1-abs(i)/6)
            w.box(c+i*1.02, z-2.35, .16, .3, 2.2, TRIM, .12)
            if i:
                w.panel(c+(i-.5*(1 if i > 0 else -1))*1.02, z-2.1, .56, 1.75, SHADE, .05)
        for side in (-1, 1):
            for z in (11.6, 14, 16.4):
                w.box(c+side*4.55, z, .42, .5, 1.7, TRIM, -.9)
    # The shallow entrance block ends at the parapet below the window.
    porch = m.wall((-5, -39.75), (5, -39.75))
    door = arch(5, 0, 6.9, 4.1, 3.4, n)
    sheet(porch, [(0, BASE), (10, BASE), (10, 9.6), (0, 9.6)], STONE, 0, [door])
    reveal(porch, door, 0, -1.25, SHADE)
    sheet(porch, door, PLAIN, -1.25)
    m.quad(porch.pt(0, 9.6), porch.pt(10, 9.6), porch.pt(10, 9.6, -1.5), porch.pt(0, 9.6, -1.5), TRIM)
    porch.box(5, 9.2, 10, .4, .5, TRIM, .05)
    porch.panel(5, 8.1, 8.6, .95, SHADE, .04)
    for x in (3.35, 6.65):
        porch.panel(x, .3, 2.35, 3.1, DOOR, -1.18)
        lancet(porch, x, 3.45, 2.35, 1.6, ROOM, -1.18)
        porch.panel(x, .3, .07, 3.1, "33251f", -1.13)
    porch.box(5, 0, .55, .6, 6, TRIM, -1)
    if m.detail:
        for i in range(9):
            porch.box(1.06+i*.985, 8.05, .17, .22, 1.1, TRIM, .1)
        for a, b in zip(door[2:], door[3:]):
            bar(porch, a, b, .2, .05)
    for i in range(3):
        porch.box(5, -.55+.28*i, 9.4-.8*i, 2.2-.6*i, .3, TRIM, .7-.3*i)
    for side in (-1, 1):
        gablet(w, c+side*6.95, 2.6, 1.7, BASE, 21, 23.3)
        gablet(w, c+side*6.95, 2, 3.05, BASE, 9.4, 11.2)
        gablet(w, c+side*5.25, 1, 2.05, 9, 13.6, 15.4)
        turret(m, side*7, -37.85, 1.55, 20, 26.4, 29.6, 32.5)
        # Broad octagonal stair bases at the corners.
        x = side*9.35
        ring = [(x-2.1, -31.2), (x-2.1, -38.2), (x-1.1, -39.2), (x+1.1, -39.2),
                (x+2.1, -38.2), (x+2.1, -31.2)]
        m.prism(ring, BASE, 10.1, STONE, WEATHER)
        for a in m.walls(ring)[1:4]:
            a.box(a.length/2, 9.6, a.length+.1, .22, .5, TRIM, .03)
            a.panel(a.length/2, 3.2, .3, 1.7, PANE)
        for lx in (-2.3, 2.3):
            m.light(lx, -41.2, 3, 7, "ffc682")


def chancel(m):
    """Canted north end, paired buttresses and small corner turrets."""
    ring = [(8.9, 31.9), (7.3, 38.4), (-7.3, 38.4), (-8.9, 31.9)]
    for i, (a, b) in enumerate(zip(ring, ring[1:])):
        w = m.wall(a, b)
        c = w.length/2
        if i == 1:
            window = arch(c, 9, 8, 17, 5, 5 if m.detail else 3)
            sheet(w, [(0, BASE), (2*c, BASE), (2*c, 26.2), (0, 26.2)], STONE, 0, [window])
            reveal(w, window, 0, -.9, SHADE)
            sheet(w, window, PLAIN, -.9)
            tracery(w, c, 9.2, 6.4, 16.8, 4.2, 3, -.8, (0,))
            for side in (-1, 1):
                gablet(w, c+side*5.75, 2.2, 1.15, BASE, 18.2, 20.4)
        else:
            w.panel(c, BASE, w.length, 26.05-BASE, STONE, 0)
        coping(w, 0, w.length, 26.05)
        m.quad(w.pt(w.length, 24.6, -.4), w.pt(0, 24.6, -.4), w.pt(0, 26.1, -.4), w.pt(w.length, 26.1, -.4), PLAIN)
    for side in (-1, 1):
        turret(m, side*8.15, 31.9, 1.05, 6, 24.4, 26.9, 28.3)


def roofs(m):
    """Slate planes meet at the measured 29.8 metre ridge."""
    z = 25.05
    a, b, c, d, e, f = [(8.5, -37.6, z), (8.5, 31.9, z), (7, 38, z+.6),
                        (-7, 38, z+.6), (-8.5, 31.9, z), (-8.5, -37.6, z)]
    p, q = (0, -37.6, 29.8), (0, 30.4, 29.8)
    m.quad(a, b, q, p, SLATE)
    m.tri(b, c, q, SLATE)
    m.tri(c, d, q, SLATE)
    m.tri(d, e, q, SLATE)
    m.quad(e, f, p, q, SLATE)
    m.box(0, -3.6, 29.7, .3, 67.8, .18, LEAD, bottom=False)
    # The cross ridge runs from the nave to the inner tower face.
    i, j = (0, 10.4, 29.82), (7.4, 10.4, 29.82)
    m.tri(i, (7.4, 4.6, 25.7), j, SLATE)
    m.tri(i, j, (7.4, 16.2, 25.7), SLATE)


def transept(m):
    """The low-pitched west arm, opposite the tower."""
    u0, u1, y0, y1, mid = -15.2, -8.7, 3.5, 17.5, 10.5
    faces = [((u0, y0), (u1, y0)), ((u1, y1), (u0, y1))]
    for a, b in faces:
        w = m.wall(a, b)
        w.panel(w.length/2, BASE, w.length, 25.3-BASE, STONE, 0)
        coping(w, 0, w.length, 25.2)
        lancet(w, w.length/2, 9.4, 1.7, 10.5, PANE)
    w = m.wall((u0, y1), (u0, y0))
    c = w.length/2
    n = 6 if m.detail else 3
    hole = arch(c, 8.2, 8.4, 16.4, 5.6, n)
    sheet(w, [(0, BASE), (2*c, BASE), (2*c, 25.1), (c, 26.1), (0, 25.1)], STONE, 0, [hole])
    reveal(w, hole, 0, -1, SHADE)
    sheet(w, hole, PLAIN, -1)
    tracery(w, c, 8.5, 6, 16, 4.7, 3, -.9, (1,))
    for a, b in (((0, 25.1), (c, 26.1)), ((c, 26.1), (2*c, 25.1))):
        bar(w, a, b, .22, 0)
    for s in (1.1, 2*c-1.1):
        gablet(w, s, 2.1, .45, BASE, 24, 26.1, -.6)
        gablet(w, s, 1.8, 1, BASE, 13.6, 15.4)
    m.quad((u0+.2, y0+.3, 24.35), (u1+.4, y0+.3, 24.35), (u1+.4, mid, 25.5), (u0+.2, mid, 25.5), SLATE)
    m.quad((u0+.2, mid, 25.5), (u1+.4, mid, 25.5), (u1+.4, y1-.3, 24.35), (u0+.2, y1-.3, 24.35), SLATE)
    if m.detail:
        for a, b in zip(hole[2:], hole[3:]):
            bar(w, a, b, .18, .06)
        lancet(w, c, 0, 1.8, 3.4, DOOR)


def wing(m):
    """Slate-roofed north-east wing between chancel and tower."""
    x0, x1, y0, y1 = 8.9, 17.2, 17.2, 30.3
    e = m.wall((x1, y0), (x1, y1))
    n = m.wall((x1, y1), (x0, y1))
    e.panel(e.length/2, BASE, e.length, 10.1-BASE, STONE, 0)
    sheet(n, [(0, BASE), (n.length, BASE), (n.length, 14.3), (x1-11.9, 17.1), (0, 10.4)], STONE)
    m.quad((x1+.2, y0, 9.9), (x1+.2, y1-.3, 9.9), (11.9, y1-.3, 16.9), (11.9, y0, 16.9), SLATE)
    m.quad((11.9, y0, 16.9), (11.9, y1-.3, 16.9), (x0, y1-.3, 13.4), (x0, y0, 13.4), SLATE)
    e.box(e.length/2, 9.55, e.length, .24, .35, TRIM, .04)
    for i in range(3):
        s = 2.5+i*4.1
        e.panel(s, 3, 1.9, 3.9, ROOM if i == 1 else PANE)
        e.box(s, 3, .15, .15, 3.9, TRIM, .06)
    n.panel(4.4, 4, 2.4, 5.5, PANE)
    n.box(4.4, 4, .16, .16, 5.5, TRIM, .06)
    # Small stair block tucked beside the canted chancel wall.
    m.box(8.8, 33.6, BASE, 1.9, 5, 14.4-BASE, STONE, top=WEATHER, bottom=False)


def porte(m):
    """Covered carriage doorway outside the south-east stair base."""
    x0, x1, y0, y1, z = 11.4, 16.1, -37.2, -31.3, 5
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    for w in m.walls(ring)[:3]:
        c = w.length/2
        gate = arch(c, -.35, w.length-1.9, 2.3, 1.6, 5 if m.detail else 3)
        lift = .5 if w.length > 5 else 0
        sheet(w, [(0, BASE), (2*c, BASE), (2*c, z), (c, z+lift), (0, z)], STONE, 0, [gate])
        reveal(w, gate, 0, -.6, SHADE)
        sheet(w, [(2*c-s, h) for s, h in arch(c, -.35, w.length-1.9, 2.3, 1.6, 2)], "4b443c", -.6)
        w.box(c, z-.25, 2*c, .24, .3, TRIM, .04)
        for s in (.42, 2*c-.42):
            wedge(w, s, .7, .4, BASE, 4, 3.2)
    m.cap(ring, z, WEATHER)
    m.light(13.7, -39, 2.6, 6, "ffc682")


# -- the carillon tower

CX, CY = 12.55, 10.4
HALF = 5.3


def tower(m):
    # Solid lower stage, open only at the tall east arch.
    x0, x1, y0, y1 = 7.2, 19.3, 3.5, 17.3
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    low = m.walls(ring)
    n = 6 if m.detail else 3
    for i in (0, 2):
        low[i].panel(low[i].length/2, BASE, low[i].length, 27-BASE, STONE, 0)
    e = low[1]
    c = e.length/2
    hole = arch(c, 7.2, 6.6, 17.8, 4.8, n)
    sheet(e, [(0, BASE), (2*c, BASE), (2*c, 27), (0, 27)], STONE, 0, [hole])
    reveal(e, hole, 0, -1.1, SHADE)
    sheet(e, hole, PLAIN, -1.1)
    lancet(e, c, 7.6, 1.8, 11.8, PANE, -1)
    e.panel(c, 8.2, 1.5, 3.4, ROOM, -.96)
    e.panel(c, 0, 1.9, 3, DOOR, .05)
    if m.detail:
        for a, b in zip(hole[2:], hole[3:]):
            bar(e, a, b, .2, .05)
        for dx in (-1.9, 0, 1.9):
            ring8 = circle(c+dx, 19.7+(.9 if not dx else 0), .85, 8, pi/8)
            for a, b in edges(ring8):
                bar(e, a, b, .1, -.95)
        for dx in (-1.05, 1.05):
            e.box(c+dx, 7.6, .24, .24, 11.2, TRIM, -.95)
    m.cap(ring, 27, WEATHER)
    # Stepped battlement on the ledge and the stair bulge facing the forecourt.
    for w in low[:3]:
        for dx in (-1.55, 1.55):
            w.box(w.length/2+dx, 27, .95, 1, 1.4, TRIM, -.55)
    m.column(CX-1, 3.6, BASE, 2.05, 24.2-BASE, STONE, 8, cap=False, phase=pi/8)
    m.column(CX-1, 3.6, 23.6, 2.15, .5, TRIM, 8, cap=False, phase=pi/8)
    m.column(CX-1, 3.6, 24.1, 2.1, 2, WEATHER, 8, .5, phase=pi/8)

    # Upper shaft with twin louvred bays on every face.
    shaft = rectangle(CX, CY, 2*HALF, 2*HALF)
    m.prism(shaft, 26, 57, STONE, WEATHER)
    for k, w in enumerate(m.walls(shaft)):
        c = w.length/2
        for dx in (-1.35, 1.35):
            s = c+dx
            lancet(w, s, 37.6, 1.6, 12.3, LOUVRE)
            w.panel(s, 41.2, 1.6, .85, TRIM, .1)
            lancet(w, s, 31.1, 1.75, 3.6, SHADE)
            for d in (-.43, .43):
                lancet(w, s+d, 52.3, .62, 2.9, LOUVRE)
            if m.detail:
                w.panel(s, 31.3, .4, 1.2, LOUVRE, .1)
                for j in range(13):
                    z = 38+.72*j
                    if not 40.6 < z < 42.1:
                        w.box(s, z, 1.6, .2, .2, WEATHER, .13)
                for a, b in ((-.8, 0), (.8, 0)):
                    bar(w, (s+a, 48.55), (s+b, 49.95), .11, .12)
                    bar(w, (s+a, 47.6), (s+b, 48.5), .08, .12)
                    bar(w, (s+a, 48.5), (s+b, 47.6), .08, .12)
                for j in range(4):
                    w.box(s, 52.6+.55*j, 1.4, .14, .14, TRIM, .1)
                w.panel(s, 50.75, 1.3, .8, SHADE, .06)
        # Narrow pier between the pairs, carried up through the parapet.
        w.box(c, 30.4, .55, .5, 26.9, TRIM, .15)
        for z in (36.4, 51.6, 56.5):
            w.box(c, z, 6.4, .34, .32, TRIM, .08)
        # Buttresses step back at the heights seen in the point profile.
        for sgn in (-1, 1):
            s = c+sgn*4.15
            for width, out, z, eave, peak in (
                    (2.75, 2.25, BASE, 17.5, 21), (2.6, 1.75, BASE, 30.6, 33.8),
                    (2.45, 1.3, 26, 37.6, 40.4), (2.3, .9, 33, 42.2, 45),
                    (2.1, .5, 40, 48.6, 51)):
                if k == 3 and z < 0:
                    if peak < 30:
                        continue
                    z = 24.8
                gablet(w, s, width, out, z, eave, peak)
    # Corner turrets rise above a shallow metal pyramid.
    for sx in (-1, 1):
        for sy in (-1, 1):
            x, y = CX+sx*4.2, CY+sy*4.3
            # Diagonal fill binds each pair of buttresses into one corner.
            for size, z, top in ((1.5, 24.8, 30.5), (1.05, 30.5, 37.5), (.65, 37.5, 42)):
                a = CX+sx*(HALF+size/2-.25)
                b = CY+sy*(HALF+size/2-.25)
                m.box(a, b, z, size+.5, size+.5, top-z, STONE, top=WEATHER, bottom=False)
            m.column(x, y, 46, 1.62, 14.1, PLAIN, 8, 1.42, cap=False, phase=pi/8)
            m.column(x, y, 60.1, 1.55, .35, TRIM, 8, 1.4, phase=pi/8)
            for h in (51.6, 57.6):
                m.column(x, y, h, 1.68, .28, TRIM, 8, phase=pi/8)
            if m.detail:
                for w in m.walls(circle(x, y, 1.47, 8, pi/8)):
                    lancet(w, w.length/2, 58.1, .55, 1.7, SHADE, .07)
                    lancet(w, w.length/2, 53, .6, 3.6, SHADE, .13)
    base = rectangle(CX, CY, 9.4, 9.4)
    neck = rectangle(CX, CY, 7.4, 7.4)
    m.prism(base, 57, 60, LEAD, cap=False, roof=neck)
    m.prism(neck, 60, 61.6, LEAD, roof=rectangle(CX, CY, .5, .5))
    if m.detail:
        for w in m.walls(neck):
            for i in range(7):
                s = w.length*i/6
                foot = w.length/2+(s-w.length/2)*9.4/7.4
                m.beam(w.pt(s, 60.05), w.pt(foot, 57.1, 1), .08, "4c565c", 4)
        for x, y in neck:
            m.beam((x, y, 60.05), (CX, CY, 61.65), .09, "4c565c", 4)


def build(m):
    for sign in (-1, 1):
        side(m, sign)
    front(m)
    chancel(m)
    roofs(m)
    transept(m)
    wing(m)
    porte(m)
    tower(m)
