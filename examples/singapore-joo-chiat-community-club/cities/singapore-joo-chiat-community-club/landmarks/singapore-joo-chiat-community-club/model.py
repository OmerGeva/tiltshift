"""Joo Chiat Community Club, 405 Joo Chiat Road.

The street is on the negative Y side. X runs south along the frontage.
From left to right: north wing with its stair tower, open gateway, hall.
"""
from math import cos, pi, sin

import numpy as np
from art import earcut, edges, glass, lit, metal, pavers, standing_seam, warm

PLACE = dict(
    name="Joo Chiat Community Club",
    at=[103.90427512, 1.30736939],
    angle=-54,
    group="attraction",
    view=[-13, -10, 6, 19.15, 58, 22],
    detail=60,
    replace=[[-9.5, -18.3, 9.5, 12], [-20, -18, -9.5, -13.8],
             [-24, -25.4, -20, -18.4], [-37.5, -26.4, -24, 11]],
    lot=dict(ground=[-38.4, -27.2, 12.4, 13],
             driveway=dict(path=[[-14.75, -18.5], [-14.75, -27.1]], width=6, color="a3958a")),
)

WALL = "eee8dd"
SHADE = "ded6ca"
PINK = "e2b3a8"
BLUSH = "ecd3ca"
RED = standing_seam("a5473b")
ROOF = "bdb9b0"
BLOCK = glass("9fb0b0")
DARK = glass("2b3540")
SHUTTER = "a3a5a3"
STEEL = metal("d3d4d1")
IRON = metal("4b4d50")
DRIVE = "a3958a"


def bow(x, z, r, n, rise=None, start=0., end=pi):
    """Points over an arch, right to left."""
    k = r if rise is None else rise
    return [(x+r*cos(start+(end-start)*i/n), z+k*sin(start+(end-start)*i/n)) for i in range(n+1)]


def plate(m, outline, front, back, tint, holes=(), side=None, rear=True):
    """Extrude a counterclockwise XZ outline from the street toward the rear."""
    pts = outline+[p for h in holes for p in h]
    ends = np.cumsum([len(outline)]+[len(h) for h in holes], dtype=np.uint32)
    for tri in earcut.triangulate_float64(np.array(pts, dtype=np.float64), ends).reshape(-1, 3):
        a, b, c = (pts[i] for i in tri)
        m.tri(*[(x, front, z) for x, z in (a, b, c)], tint)
        if rear:
            m.tri(*[(x, back, z) for x, z in (c, b, a)], tint)
    for path in [outline]+[h[::-1] for h in holes]:
        for (x, z), (u, w) in edges(path):
            if max(z, w) > .01:
                m.quad((x, front, z), (x, back, z), (u, back, w), (u, front, w), side or tint)


def rect(x0, z0, x1, z1):
    return [(x0, z0), (x1, z0), (x1, z1), (x0, z1)]


def pane(m, x, z, w, h, y, tint):
    m.quad((x-w/2, y, z), (x+w/2, y, z), (x+w/2, y, z+h), (x-w/2, y, z+h), tint)


def vault(m, x, z, r, front, back, tint, n, seams=0):
    arc = bow(x, z, r, n)
    for (a, b), (c, d) in zip(arc, arc[1:]):
        m.quad((a, front, b), (a, back, b), (c, back, d), (c, front, d), tint)
    end = [(x, z)]+arc
    for a, b in zip(end[1:], end[2:]):
        m.tri((b[0], back, b[1]), (a[0], back, a[1]), (x, back, z), WALL)
    if m.detail:
        for i in range(seams):
            y = front+(back-front)*(i+.5)/seams
            rim = [(p, y, q) for p, q in bow(x, z, r+.02, n)]
            m.rail(rim, .045, "8b392f", 3)


def porthole(m, x, z, r, y, out=.45):
    """A deep round reveal with a pale rim and dark louvres."""
    n = 20 if m.detail else 8
    outer, inner = bow(x, z, r, n, end=2*pi)[:-1], bow(x, z, r*.76, n, end=2*pi)[:-1]
    plate(m, outer, y-out, y, BLUSH, [inner[::-1]], rear=False)
    for a, b in edges(inner):
        m.tri((x, y-.06, z), (a[0], y-.06, a[1]), (b[0], y-.06, b[1]), DARK)
    if m.detail:
        for i in range(-3, 4):
            w = 2*((r*.74)**2-(i*r*.2)**2)**.5
            m.box(x, y-.11, z+i*r*.2, w, .05, .05, "59636a")


def fan(m, x, z, r, y, bars=6):
    """A dark half-round window with a stepped foot."""
    n = 18 if m.detail else 8
    arc = bow(x, z, r, n)
    for a, b in zip(arc, arc[1:]):
        m.tri((x, y, z), (a[0], y, a[1]), (b[0], y, b[1]), DARK)
    if m.detail:
        for i in range(bars+1):
            t = pi*i/bars
            m.beam((x+.3*r*cos(t), y-.03, z+.3*r*sin(t)), (x+r*cos(t), y-.03, z+r*sin(t)), .035, IRON, 3)
        for k in (.32, .66):
            m.rail([(p, y-.03, q) for p, q in bow(x, z, r*k, 12)], .035, IRON, 3)


def railing(m, a, b, z, posts=5):
    if m.detail:
        for h in (.3, .55, .8, 1.05):
            m.beam((*a, z+h), (*b, z+h), .028, STEEL, 3)
        for i in range(posts):
            t = i/(posts-1)
            m.box(a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t, z, .06, .06, 1.08, STEEL)
    else:
        m.wire((*a, z+1.05), (*b, z+1.05), .04, STEEL)
        m.wire((*a, z+.55), (*b, z+.55), .03, STEEL)


def grooves(m, x0, x1, y, zs):
    """Shallow horizontal joints in the pale render."""
    if m.detail:
        for z in zs:
            pane(m, (x0+x1)/2, z, x1-x0, .055, y-.012, "cfc7bb")


def hall(m):
    y = -18
    # Flat shoulder roofs flank a higher centre and its red barrel vault.
    m.box(0, -2.9, 0, 19, 29.8, 11.1, WALL, top=ROOF, bottom=False)
    m.box(0, -2.9, 11.1, 10.8, 29.8, 1.3, WALL, top=ROOF, bottom=False)
    vault(m, 0, 12.4, 3.7, y+.35, 12, RED, 16 if m.detail else 8, 14)
    for x in (-9.35, 9.35):
        m.box(x, -2.9, 11.1, .3, 29.8, .5, WALL, bottom=False)
    m.box(0, 11.85, 11.1, 19, .3, .5, WALL, bottom=False)
    arch = bow(0, 12.4, 3.9, 24 if m.detail else 10)
    crown = [(-9.5, 8.5), (9.5, 8.5), (9.5, 11.6), (7, 11.6), (7, 12.2), (5.4, 12.2), (5.4, 12.8), (3.88, 12.8)]
    crown += [p for p in arch if p[1] > 12.85]
    crown += [(-3.88, 12.8), (-5.4, 12.8), (-5.4, 12.2), (-7, 12.2), (-7, 11.6), (-9.5, 11.6)]
    plate(m, crown, y-.22, y+.35, WALL)
    fan(m, 0, 12.3, 2.25, y-.26)
    pane(m, 0, 11.5, 2.9, .8, y-.26, DARK)
    pane(m, 0, 10.5, 1.6, 1., y-.26, DARK)
    if m.detail:
        for z in (10.62, 10.8, 10.98, 11.16, 11.34):
            pane(m, 0, z, 1.5, .05, y-.29, "65707a")
        for z in (11.64, 11.82, 12.0, 12.18):
            pane(m, 0, z, 2.8, .05, y-.29, "65707a")
    for a, b in ((-9.5, -1.7), (1.7, 9.5)):
        grooves(m, a, b, y-.22, (11.05,))
    grooves(m, -4.2, 4.2, y-.22, (9.2, 9.9))
    # Five shuttered bays, glass block above, and fluted piers.
    bays = [(-7.95, 1.7), (-5.2, 1.7), (0, 6.5), (5.2, 1.7), (7.95, 1.7)]
    for i, (x, w) in enumerate(bays):
        pane(m, x, 0, w, 3.35, y-.07, SHUTTER)
        m.box(x, y-.1, 3.4, w+.4, .3, .95, BLUSH if m.detail else PINK, bottom=False)
        pane(m, x, 4.5, w, 3.2, y-.07, BLOCK)
        if m.detail:
            for j in range(1, 5):
                pane(m, x, .67*j, w, .09, y-.11, "979a98")
            for j in range(1, 8):
                pane(m, x, 4.5+.4*j, w, .035, y-.11, "d9dfdb")
            for j in range(1, round(w/.4)):
                pane(m, x-w/2+j*w/round(w/.4), 4.5, .035, 3.2, y-.11, "d9dfdb")
        if i != 2:
            pane(m, x, 8.55, 1.75, 1.75, y-.24, PINK)
            porthole(m, x, 10.2, .82, y-.22)
    # A few blocks glow at night, never a whole bay.
    for x, z in ((-1.6, 4.9), (1.2, 6.1), (5.2, 5.3)):
        pane(m, x, z, 1.15, .75, y-.14, warm("b7bcae"))
    for x in (-9.1, -6.58, -3.77, 3.77, 6.58, 9.1):
        m.box(x, y-.25, 0, .78, .5, 7.85, BLUSH, top=False, bottom=False)
        if m.detail:
            m.prism([(x-.39, y-.5), (x+.39, y-.5), (x+.39, y), (x-.39, y)], 7.25, 7.85, BLUSH,
                    roof=[(x-.55, y-.66), (x+.55, y-.66), (x+.55, y), (x-.55, y)])
            for dx in (-.2, 0, .2):
                pane(m, x+dx, .5, .06, 6.6, y-.515, "d3b4aa")
    m.box(0, y-.3, 7.85, 19.3, .74, .7, PINK)
    # Side and rear openings are estimated.
    for i in range(5):
        for z in (4.9, 8.3):
            ry = -13+i*5.2
            on = (i*3+int(z)) % 5 == 1
            t = warm("b9aa8e") if on else DARK
            m.quad((9.53, ry-.9, z), (9.53, ry+.9, z), (9.53, ry+.9, z+1.3), (9.53, ry-.9, z+1.3), t)
            if i:
                m.quad((-9.53, ry+.9, z), (-9.53, ry-.9, z), (-9.53, ry-.9, z+1.3), (-9.53, ry+.9, z+1.3),
                       DARK if on else glass("41505a"))
    if m.detail:
        for yy in (1, 3.2, 5.4):
            m.box(7.4, yy, 11.1, 1.2, 1.5, 1.1, metal("cfd1cd"))
            m.column(7.4, yy, 12.2, .42, .05, IRON, 10)


def gateway(m):
    front, back, x = -18, -14, -14.75
    n = 16 if m.detail else 8
    low = [(x+3.05, 0), (x+3.05, 2.4)]+bow(x, 2.4, 3.05, n, 1.35)[1:-1]+[(x-3.05, 2.4), (x-3.05, 0)]
    ground = [(-20, 0)]+low[::-1]+[(-9.5, 0), (-9.5, 3.9), (-20, 3.9)]
    gates = [rect(-19.55, .15, -18.45, 3.1)[::-1], rect(-11.05, .15, -9.95, 3.1)[::-1]]
    plate(m, ground, front, front+.5, WALL, gates)
    # The pink screen has a genuine round opening.
    eye = bow(x, 5.75, .98, 20 if m.detail else 8, end=2*pi)[:-1]
    plate(m, rect(x-3.45, 3.9, x+3.45, 7.35), front-.3, front, PINK, [eye[::-1]])
    ring = bow(x, 5.75, 1.18, 20 if m.detail else 8, end=2*pi)[:-1]
    plate(m, ring, front-.55, front-.3, BLUSH, [eye[::-1]], rear=False)
    # The top edge swells into a low curve between two short balustrades.
    top = [(-20, 10.2), (-9.5, 10.2), (-9.5, 11.2), (x+3.6, 11.2)]+bow(x, 11.35, 3.6, n, 1.35)+[(x-3.6, 11.2), (-20, 11.2)]
    plate(m, top, front, front+.5, WALL)
    grooves(m, x-3.5, x+3.5, front, (11.3, 11.9))
    for px, w in ((-19.78, .45), (-18.12, .66), (-11.38, .66), (-9.72, .45)):
        m.box(px, front+.25, 3.9, w, .5, 6.3, WALL, top=False, bottom=False)
        m.box(px, back-.25, 0, w, .5, 10.9, WALL, top=False, bottom=False)
    for z in (3.6, 7.2):
        m.box(x, -15.9, z, 10.5, 3.9, .3, SHADE)
        m.box(x, back-.08, z+.3, 10.5, .16, .95, BLUSH, bottom=False)
        for px in (-19, -10.5):
            m.box(px, front-.12, z+.05, 1.7, .5, .85, PINK)
    m.box(x, front-.1, 7.25, 7.3, .6, .75, PINK)
    m.box(x, -15.9, 10.9, 10.5, 4.1, .3, WALL, top=ROOF)
    for a, b in ((-20, x-3.6), (x+3.6, -9.5)):
        railing(m, (a, front+.2), (b, front+.2), 11.2, 4)
    railing(m, (-20, back-.1), (-9.5, back-.1), 11.2, 8)
    # Small round-headed turret behind the curve.
    cap = [(-17.6, 11.2), (-15, 11.2), (-15, 12.5), (-15.45, 12.5)]+bow(-16.3, 13.1, .85, 12 if m.detail else 6)+[(-17.15, 12.5), (-17.6, 12.5)]
    plate(m, cap, -15.6, -14.1, WALL)
    porthole(m, -16.3, 13.1, .55, -15.6, .12)
    # Thin entrance canopy and iron gates.
    m.box(x, front-.75, 3.82, 7.7, 1.2, .1, IRON)
    if m.detail:
        for gx in (-19, -10.5):
            for i in range(7):
                m.box(gx-.48+i*.16, front+.12, .15, .035, .035, 2.95, IRON)
            for z in (.8, 1.7, 2.6):
                m.box(gx, front+.12, z, 1.1, .035, .035, IRON)
        m.beam((x-3.2, front-.6, 3.68), (x+3.2, front-.6, 3.68), .02, IRON, 3)
        for i in range(5):
            m.column(x-2.6+i*1.3, front-.6, 3.3, .17, .35, ("c66f58", "d5a34f", "7e9d8d")[i % 3], 8)
    for dx in (-2, 2):
        m.box(x+dx, -16, 3.48, .5, .5, .1, lit("ffd8a0"))
        m.light(x+dx, -16, 3.3, 4.5, "ffc583")
    m.box(-18.8, -14.5, 7.5, .9, .1, 2.1, warm("ad9d83"))


def wing(m):
    f = -25.2
    # The main volume steps around the lower street pavilion.
    outline = [(-30.5, f), (-24, f), (-24, 11), (-37.5, 11), (-37.5, -19.5), (-30.5, -19.5)]
    m.prism(outline, 0, 11.6, WALL, cap=False)
    inner = [(-30.2, f+.3), (-24.3, f+.3), (-24.3, 10.7), (-37.2, 10.7), (-37.2, -19.2), (-30.2, -19.2)]
    m.cap(outline, 11.6, WALL, [inner[::-1]])
    m.sides(inner[::-1], 11.1, inner[::-1], 11.6, WALL)
    m.cap(inner, 11.1, ROOF)
    # Street pavilion with its red barrel roof.
    m.box(-34, -22.95, 0, 7, 6.9, 7.8, WALL, top=ROOF, bottom=False)
    vault(m, -34, 7.9, 2.75, -26.1, -19.5, RED, 14 if m.detail else 8, 8)
    n = 18 if m.detail else 8
    plate(m, [(-37.5, 7.8), (-30.5, 7.8), (-30.5, 8.3)]+[p for p in bow(-34, 7.9, 2.95, n) if p[1] > 8.3]+[(-37.5, 8.3)],
          -26.4, -26.05, WALL)
    fan(m, -34, 8, 2.15, -26.44)
    pane(m, -34, 7, 2.7, 1, -26.44, DARK)
    m.box(-34, -26.5, 3.7, 7.2, .5, .5, PINK)
    for x in (-37.1, -34.9, -33.1, -30.9):
        m.box(x, -26.55, 0, .6, .4, 3.7, PINK, top=False, bottom=False)
    for i, x in enumerate((-36, -34, -32)):
        pane(m, x, .5, 1.45 if i != 1 else 1.1, 2.4, -26.43, warm("b6a181") if i == 2 else DARK)
        pane(m, x, 4.8, 1.2, 1.5, -26.43, DARK)
    # Glass block and a canopy fill the setback beside the tower.
    for z in (4.6, 8.):
        pane(m, -27.9, z, 2, 2.7, f-.04, BLOCK)
        if m.detail:
            for j in range(1, 7):
                pane(m, -27.9, z+j*.386, 2, .035, f-.06, "d9dfdb")
            for j in range(1, 5):
                pane(m, -28.9+j*.4, z, .035, 2.7, f-.06, "d9dfdb")
    pane(m, -27.6, 8.9, .8, .9, f-.07, warm("c0bba7"))
    m.quad((-30.4, f-1.4, 2.75), (-24.4, f-1.4, 2.75), (-24.4, f, 3.35), (-30.4, f, 3.35), metal("666d70"))
    m.quad((-30.4, f, 3.33), (-24.4, f, 3.33), (-24.4, f-1.4, 2.73), (-30.4, f-1.4, 2.73), metal("666d70"))
    pane(m, -28.5, 0, 2.2, 2.4, f-.04, DARK)
    grooves(m, -30.5, -20, f, [1.1*i for i in range(3, 11)])
    # Tall stair tower. Its side wall stays blank.
    m.box(-22, -21.8, 0, 4, 6.8, 14.5, WALL, bottom=False)
    vault(m, -22, 14.5, 1.5, f+.2, -18.4, RED, 12 if m.detail else 6, 7)
    plate(m, [(-24, 14.5), (-20, 14.5), (-20, 14.75), (-20.3, 14.75)]+[p for p in bow(-22, 14.5, 1.7, n) if p[1] > 14.76]+[(-23.7, 14.75), (-24, 14.75)],
          f, f+.3, WALL)
    fan(m, -22, 14.55, 1.1, f-.04, 4)
    pane(m, -22, 14, .8, .56, f-.04, DARK)
    for z, h in ((4.1, 3.2), (8.1, 3.5)):
        pane(m, -22.9, z, 1.05, h, f-.04, DARK)
        if m.detail:
            for j in range(1, 5):
                pane(m, -22.9, z+h*j/5, 1.05, .06, f-.06, "59636c")
            m.box(-22.9, f-.05, z, .05, .06, h, "59636c")
    pane(m, -21.3, 1.2, 1, 1, f-.04, DARK)
    if m.detail:
        for i in range(1, 13):
            z = 1.1*i
            m.quad((-19.985, f, z), (-19.985, -18.4, z), (-19.985, -18.4, z+.055), (-19.985, f, z+.055), "cfc7bb")
    # Estimated rooms on the north and rear walls.
    for level in range(3):
        for i in range(8):
            y, z = -16.5+i*3.55, 1+level*3.6
            t = warm("b5a68d") if (i*5+level*3) % 11 in (2, 7) else DARK
            m.quad((-37.54, y+.8, z), (-37.54, y-.8, z), (-37.54, y-.8, z+1.5), (-37.54, y+.8, z+1.5), t)
        for i in range(4):
            x, z = -26+i*-3.1, 1+level*3.6
            t = warm("b5a68d") if (i+level*3) % 7 == 2 else DARK
            m.quad((x+.8, 11.04, z), (x-.8, 11.04, z), (x-.8, 11.04, z+1.5), (x+.8, 11.04, z+1.5), t)
    # Rooftop plant and a water tank.
    m.box(-31, 5.5, 11.1, 5, 4, 2, WALL, top=ROOF, bottom=False)
    for i in range(4):
        m.box(-34.8, -14+i*3, 11.1, 1.6, 1.5, 1.15, metal("cfd1cd"), bottom=False)
        if m.detail:
            m.column(-34.8, -14+i*3, 12.25, .5, .05, IRON, 10)
    if m.detail:
        m.beam((-33.3, -14.5, 11.4), (-33.3, 3.5, 11.4), .13, STEEL, 5)


def court(m):
    """Open walkways, a stair and a low rear link around the courtyard."""
    m.box(-22.3, -3.5, 0, 3.4, 8, 10.8, BLUSH, top=ROOF, bottom=False)
    for z in (3.5, 7.1):
        for y0, y1 in ((-18.4, -7.5), (.5, 11)):
            y, d = (y0+y1)/2, y1-y0
            m.box(-23.05, y, z, 1.9, d, .25, SHADE)
            m.box(-22.17, y, z+.25, .14, d, .95, BLUSH, bottom=False)
    for level in range(3):
        for i, y in enumerate((-16.5, -13, -9.5, 2.5, 5.8, 9)):
            z = .1+level*3.6+(.15 if level else 0)
            t = warm("b8a589") if (i*2+level) % 7 == 3 else glass("48565d")
            m.quad((-23.96, y-.6, z), (-23.96, y+.6, z), (-23.96, y+.6, z+2.1), (-23.96, y-.6, z+2.1), t)
        pane_z = 1+level*3.6
        m.quad((-20.56, -5, pane_z), (-20.56, -2.8, pane_z), (-20.56, -2.8, pane_z+1.4), (-20.56, -5, pane_z+1.4), DARK)
    m.box(-16.75, 8.75, 3.4, 14.5, 4.5, .3, WALL, top=ROOF)
    for x in (-20, -16.75, -13.5):
        m.box(x, 6.8, 0, .45, .45, 3.4, BLUSH, top=False, bottom=False)
    m.box(-16.75, 10.85, 0, 14.5, .3, 3.4, WALL, top=False, bottom=False)
    a, b = (-19.6, -13.5), (-19.6, -6.5)
    if m.detail:
        for i in range(14):
            m.box(-19.6, -13.3+i*.5, i*.257, 1.6, .5, .26, SHADE)
        for x in (-20.4, -18.8):
            m.beam((x, a[1], 1), (x, b[1], 4.55), .05, IRON, 4)
    else:
        m.quad((-20.4, a[1], .1), (-18.8, a[1], .1), (-18.8, b[1], 3.6), (-20.4, b[1], 3.6), SHADE)
        m.quad((-20.4, b[1], 3.5), (-18.8, b[1], 3.5), (-18.8, a[1], 0), (-20.4, a[1], 0), SHADE)
    m.light(-15, -4, 3, 6, "ffc583")
    m.light(-15, 4, 3, 5, "ffc583")


def pole(m, x, y, h, colors=()):
    m.column(x, y, 0, .055, h, STEEL, 6, .035)
    # A furled cloth, deliberately without an emblem.
    for i, c in enumerate(colors):
        z = h-1.35-i*.62
        a, b, d = (x+.06, y, z), (x+1.15, y-.12, z-.42), .62
        for flip in (0, 1):
            q = [a, b, (b[0], b[1], b[2]+d), (a[0], a[1], a[2]+d)]
            m.quad(*(q[::-1] if flip else q), c)


def forecourt(m):
    m.box(-14.75, -22.8, .02, 6, 8.6, .07, DRIVE)
    m.box(-16.75, -3.6, .02, 14.5, 29.2, .06, pavers("b5a89d"))
    m.box(0, -21.2, .02, 19.6, 6.2, .055, pavers("b9ada2"))
    for x, c in ((-6.2, ("f0eeea",)), (-4.3, ("c8453f", "f2efea")), (-2.4, ())):
        pole(m, x, -21.4, 10.4, c)
    # Blank sign walls and the clipped hedge along the verge.
    m.box(-21.3, -26.2, .1, 5.6, .35, 1.75, "e9e2d8")
    m.box(-21.3, -26.2, 0, 5.8, .5, .12, SHADE)
    for x, w in ((-8.2, 4.6), (6.3, 9.2)):
        m.box(x, -25.4, 0, w, .7, .85, "647f4c", bottom=False)
    for x in (-18.2, -11.2):
        m.column(x, -24.3, 0, .07, 4, metal("777b7d"), 6)
        m.column(x, -24.3, 3.8, .12, .42, lit("e8d5b4"), 8, .42)
        m.light(x, -24.3, 3.8, 5, "ffce94")
    if m.detail:
        m.box(-11.45, -23.6, 0, .35, .45, 1.05, "49525c")
        m.beam((-11.6, -23.6, .92), (-17.6, -23.6, .92), .045, "f1eee8", 4)
        for i in range(4):
            m.box(-12.6-i*1.35, -23.6, .87, .5, .1, .1, "c8473e")
        for x in (-18.4, -11.1):
            for i in range(9):
                m.box(x, -26.6+i*.22, .1, .035, .035, .95, STEEL)
            m.beam((x, -26.6, 1.05), (x, -24.84, 1.05), .035, STEEL, 4)
    for x, y, h in ((3.2, -26, 6), (-28.7, -26.4, 3.2), (10.8, -23.5, 5)):
        m.tree(x, y, 0, h, "oak")


def build(m):
    hall(m)
    gateway(m)
    wing(m)
    court(m)
    forecourt(m)
