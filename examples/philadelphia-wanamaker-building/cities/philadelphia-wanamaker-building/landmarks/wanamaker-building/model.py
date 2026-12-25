"""The Wanamaker Building, 1911, a full block beside Philadelphia City Hall.

The origin is the middle of the block. Market Street is on the positive Y side,
Chestnut Street on the negative, Juniper Street west and 13th Street east.
Walls, cornices, sill levels and roof volumes follow the 2015 federal lidar.
"""
from math import cos, pi, sin

from art import (ashlar, glass, metal, rectangle,
                 standing_seam, warm)

PLACE = dict(
    name="Wanamaker Building",
    at=[-75.16215623, 39.95139468],
    angle=-9.5,
    group="attraction",
    view=[0, 0, 32, 17.25, 57, 150],
    detail=95,
    replace=[[-38.2, -73.3, 38.2, 73.3]],
    lot=dict(ground=[-39.7, -74.8, 39.7, 74.8], surface="plaza"),
)

GRANITE = ashlar("d3c8b7")
LIMESTONE = ashlar("ddd2bf")
TRIM = "dfd6c6"
SHADE = "a99e8d"
DEEP = "877e70"
PANE = glass("35424a")
ROOM = warm("5b5a50")                # the same glass by day, lit at night
FRAME = metal("3e5a50")              # green painted sash and shopfronts
SHOP = glass("3d4b4d")
DECK = "a5a7a5"
MEMBRANE = "d9dad8"
FELT = "747674"
PLANT = "b9b6ac"
STEEL = metal("9da2a2")
DARK = metal("484c4c")
SKY = glass("596e76")

W, D = 76.4, 146.6                   # wall to wall
END = 7.75                           # single-window bay at every corner
SILLS = (17.95, 24.15, 29.4, 34.65, 39.9, 45.4)
HEADS = (21.75, 27.35, 32.6, 37.85, 43.1, 48.55)
NINTH, ATTIC = 50.65, 56.2           # sill of the big arches, foot of the crown
ROOF, TOP = 73.0, 74.55


def outline(off):
    return rectangle(0, 0, W+2*off, D+2*off)


def rings(m, steps, tint):
    """Mouldings that run right round the block, as (height, projection)."""
    for (z0, a), (z1, b) in zip(steps, steps[1:]):
        m.sides(outline(a), z0, outline(b), z1, tint)


def quad(f, s0, s1, z0, z1, tint, out=0.):
    f.model.quad(f.pt(s0, z0, out), f.pt(s1, z0, out), f.pt(s1, z1, out), f.pt(s0, z1, out), tint)


def curve(s, r, z, n):
    return [(s-r*cos(pi*i/n), z+r*sin(pi*i/n)) for i in range(n+1)]


def fan(f, s, r, z, tint, out, n):
    p = curve(s, r, z, n)
    for a, b in zip(p[1:], p[2:]):
        f.model.tri(f.pt(*p[0], out), f.pt(*b, out), f.pt(*a, out), tint)


def occupied(side, bay, floor):
    """A few scattered rooms, the same ones at both levels of detail."""
    return (side*37+bay*bay*11+floor*29+bay*floor*7) % 31 < 4


def bays(f):
    n = 9 if f.length < 100 else 19
    pitch = (f.length-2*END)/n
    return n, pitch, [END+pitch*(i+.5) for i in range(n)]


def windows(f, side):
    """Six floors of paired sash between plain rusticated piers."""
    n, pitch, mids = bays(f)
    row = [(3.85, .95, 0)]
    for i, s in enumerate(mids):
        row += [(s-1.5, .95, 2*i+1), (s+1.5, .95, 2*i+2)]
    row.append((f.length-3.85, .95, 2*n+1))
    base = 17.4
    for k, (sill, head) in enumerate(zip(SILLS, HEADS)):
        if f.model.detail:
            quad(f, 0, f.length, base, sill, GRANITE)
            last, mid = 0, (sill+head)/2
            for s, h, i in row:
                quad(f, last, s-h, sill, head, GRANITE)
                last = s+h
                for t, a, b in ((s-h, 0, -.5), (s+h, -.5, 0)):
                    f.model.quad(f.pt(t, sill, a), f.pt(t, sill, b), f.pt(t, head, b), f.pt(t, head, a), SHADE)
            quad(f, last, f.length, sill, head, GRANITE)
            # Sill, glass and meeting rail pass unseen behind the pier of each pair.
            pairs = [(3.85, .95, (0,))] + [(s, 2.45, (2*i+1, 2*i+2)) for i, s in enumerate(mids)]
            for s, h, rooms in pairs+[(f.length-3.85, .95, (2*n+1,))]:
                f.model.quad(f.pt(s-h, sill), f.pt(s+h, sill), f.pt(s+h, sill, -.5), f.pt(s-h, sill, -.5), TRIM)
                quad(f, s-h, s+h, mid-.09, mid+.09, FRAME, -.44)
                on = [occupied(side, i, k) for i in rooms]
                if len(set(on)) == 1:
                    quad(f, s-h, s+h, sill, head, ROOM if on[0] else PANE, -.5)
                else:
                    quad(f, s-h, s, sill, head, ROOM if on[0] else PANE, -.5)
                    quad(f, s, s+h, sill, head, ROOM if on[1] else PANE, -.5)
        else:
            for s, h, i in row:
                quad(f, s-h, s+h, sill, head, ROOM if occupied(side, i, k) else PANE, .05)
        base = head
    if f.model.detail:
        quad(f, 0, f.length, base, NINTH, GRANITE)


def arched(f, s, half, r, z0, spring, z1, n):
    """One bay of wall around a round-headed opening, with its reveal."""
    quad(f, s-half, s-r, z0, z1, GRANITE)
    quad(f, s+r, s+half, z0, z1, GRANITE)
    p = curve(s, r, spring, n)
    for (a, za), (b, zb) in zip(p, p[1:]):
        f.model.quad(f.pt(a, za), f.pt(b, zb), f.pt(b, z1), f.pt(a, z1), GRANITE)
        f.model.quad(f.pt(a, za, -.55), f.pt(b, zb, -.55), f.pt(b, zb), f.pt(a, za), SHADE)
    if spring > z0:
        f.model.quad(f.pt(s-r, z0), f.pt(s-r, z0, -.55), f.pt(s-r, spring, -.55), f.pt(s-r, spring), SHADE)
        f.model.quad(f.pt(s+r, z0, -.55), f.pt(s+r, z0), f.pt(s+r, spring), f.pt(s+r, spring, -.55), SHADE)
    f.model.quad(f.pt(s-r, z0), f.pt(s+r, z0), f.pt(s+r, z0, -.55), f.pt(s-r, z0, -.55), TRIM)


def crown(f, side):
    """Ninth-floor arches, then the two-storey arcade and small attic lights."""
    near = f.model.detail
    n, pitch, mids = bays(f)
    back = -.55 if near else .04
    k = 8 if near else 3
    for i, s in enumerate(mids):
        room = ROOM if occupied(side, i, 7) else PANE
        if near:
            arched(f, s, pitch/2, 2.45, NINTH, NINTH+.75, 54.6, 8)
        quad(f, s-2.45, s+2.45, NINTH, NINTH+.75, room, back)
        fan(f, s, 2.45, NINTH+.75, room, back, k)
        if near:
            for t in (-.8, .8):
                quad(f, s+t-.09, s+t+.09, NINTH, NINTH+2.95, FRAME, back+.06)
            arched(f, s, pitch/2, 2.5, ATTIC, 64.35, 67.75, 7)
            quad(f, s-2.5, s+2.5, ATTIC, 64.35, TRIM, -.55)
            fan(f, s, 2.5, 64.35, TRIM, -.55, 7)
        for j, t in enumerate((-1.2, 1.2)):
            room = ROOM if occupied(side, 2*i+j, 9) else PANE
            high = ROOM if occupied(side, 2*i+j, 10) else PANE
            o = -.48 if near else .05
            quad(f, s+t-.95, s+t+.95, ATTIC+.25, 60.1, room, o)
            quad(f, s+t-.95, s+t+.95, 61.2, 64.2, high, o)
            fan(f, s+t, .95, 64.2, high, o, 4 if near else 3)
            if near:
                quad(f, s+t-.95, s+t+.95, 60.1, 61.2, FRAME, o)
        if near:
            f.box(s, ATTIC, .36, .36, 8.1, TRIM, -.3)
            quad(f, s-.45, s+.45, 68.75, 69.55, PANE, .04)
    for j, s in enumerate((3.85, f.length-3.85)):
        if near:
            left = 0 if j == 0 else f.length-END
            quad(f, left, left+END, NINTH, 54.6, GRANITE)
            quad(f, left, left+END, ATTIC, 67.75, GRANITE)
        quad(f, s-.95, s+.95, NINTH, 53.55, PANE, .05)
        quad(f, s-.95, s+.95, ATTIC+.25, 59.7, PANE, .05)
        quad(f, s-.95, s+.95, 61.2, 64.2, PANE, .05)
        fan(f, s, .95, 64.2, PANE, .05, 4 if near else 3)


def flutes(f, s, w):
    if f.model.detail:
        for t in (-.3, 0, .3):
            quad(f, s+t*w-.075, s+t*w+.075, 1.3, 12.4, SHADE, .39)


def pilaster(f, s, w):
    quad(f, s-w/2, s+w/2, 0, 13.3, LIMESTONE, .35)
    if not f.model.detail:           # shopfronts run on behind it instead
        return
    for a, b in ((-.7, .35), (.35, -.7)):
        t = s-w/2 if a < b else s+w/2
        f.model.quad(f.pt(t, 0, a), f.pt(t, 0, b), f.pt(t, 13.3, b), f.pt(t, 13.3, a), SHADE)
    if f.model.detail:
        quad(f, s-w/2-.12, s+w/2+.12, 12.55, 13.3, TRIM, .47)
        quad(f, s-w/2-.08, s+w/2+.08, 0, .95, TRIM, .45)
    flutes(f, s, w)


def shopfront(f, s0, s1, side, i):
    """Two tiers of green-framed glass with a stone panel between."""
    glow = (side*5+i*7) % 6 == 0
    if f.model.detail:
        quad(f, s0, s1, 0, .75, SHADE, -.35)
    else:
        s0, s1 = s0-.9, s1+.9
    quad(f, s0, s1, .75 if f.model.detail else 0, 6.6, ROOM if glow else SHOP, -.6)
    quad(f, s0, s1, 6.6, 8.6, LIMESTONE, -.3)
    quad(f, s0, s1, 8.6, 13.3, ROOM if (side+i*5) % 9 == 0 else PANE, -.6)
    if f.model.detail:
        f.model.quad(f.pt(s0, 8.6, -.3), f.pt(s1, 8.6, -.3), f.pt(s1, 8.6, -.6), f.pt(s0, 8.6, -.6), TRIM)
        quad(f, s0, s1, 4.75, 4.98, FRAME, -.52)
        quad(f, s0, s1, 11.55, 11.75, FRAME, -.52)
        w = (s1-s0)/3
        for t in (s0+w, s1-w):
            quad(f, t-.1, t+.1, .75, 6.6, FRAME, -.54)
            quad(f, t-.1, t+.1, 8.6, 13.3, FRAME, -.54)
        quad(f, s0+.45, s1-.45, 7, 8.2, TRIM, -.24)


def portal(f, s0, s1, pitch):
    """Three open bays, two free-standing Tuscan columns and doors set deep."""
    m, deep = f.model, -4.6
    m.quad(f.pt(s0, .06, .2), f.pt(s1, .06, .2), f.pt(s1, .06, deep), f.pt(s0, .06, deep), SHADE)
    m.quad(f.pt(s0, 13.3, deep), f.pt(s1, 13.3, deep), f.pt(s1, 13.3, .2), f.pt(s0, 13.3, .2), DEEP)
    m.quad(f.pt(s0, 0, .2), f.pt(s0, 0, deep), f.pt(s0, 13.3, deep), f.pt(s0, 13.3, .2), SHADE)
    m.quad(f.pt(s1, 0, deep), f.pt(s1, 0, .2), f.pt(s1, 13.3, .2), f.pt(s1, 13.3, deep), SHADE)
    quad(f, s0, s1, 0, 13.3, DARK, deep)
    for i in range(3):
        c = s0+(s1-s0)*(i+.5)/3
        quad(f, c-2.1, c+2.1, .2, 3.6, ROOM, deep+.08)
        quad(f, c-2.1, c+2.1, 4.2, 12.3, PANE, deep+.08)
        if m.detail:
            for t in (-.7, .7):
                quad(f, c+t-.09, c+t+.09, .2, 12.3, FRAME, deep+.16)
            for z in (6.8, 9.5):
                quad(f, c-2.1, c+2.1, z, z+.2, FRAME, deep+.16)
    mid = (s0+s1)/2
    for s in (mid-pitch/2, mid+pitch/2):
        x, y = f.xy(s, -.62)
        m.column(x, y, 0, .98, 12.6, LIMESTONE, 14 if m.detail else 7, .84, cap=False)
        f.box(s, 12.6, 2.1, 2.1, .7, TRIM, -.62)
        if m.detail:
            m.column(x, y, 0, 1.2, .55, TRIM, 14)
    m.light(*f.xy(mid, -1.5), 4.5, 9, "ffcf94")


def base(f, side):
    n, pitch, mids = bays(f)
    first, last = n//2-1, n//2+1
    for i in range(n+1):
        pilaster(f, END+i*pitch, 1.8)
    for i, s in enumerate(mids):
        if not first <= i <= last:
            shopfront(f, s-pitch/2+.9, s+pitch/2-.9, side, i)
    portal(f, END+first*pitch+.9, END+(last+1)*pitch-.9, pitch)
    for j, (a, b) in enumerate(((0, 2.6), (f.length-2.6, f.length))):
        c = (a+b)/2
        quad(f, a-(.35 if j == 0 else 0), b+(.35 if j else 0), 0, 13.3, LIMESTONE, .35)
        t = b if j == 0 else a
        ends = (.35, -.7) if j == 0 else (-.7, .35)
        f.model.quad(f.pt(t, 0, ends[0]), f.pt(t, 0, ends[1]), f.pt(t, 13.3, ends[1]), f.pt(t, 13.3, ends[0]), SHADE)
        flutes(f, c, 2.4)
        s0, s1 = (2.6, END-.9) if j == 0 else (f.length-END+.9, f.length-2.6)
        if f.length < 100:
            shopfront(f, s0, s1, side, 20+j)
        else:                        # the long fronts end in plain stone
            quad(f, s0, s1, 0, 13.3, LIMESTONE, -.1)


def cornices(m):
    rings(m, [(13.3, .2), (14.1, .3), (14.12, .42), (14.35, .42), (14.36, .25), (15.9, .25),
              (16.35, .6), (16.75, .65), (16.95, 1.4), (17.4, 1.5)] if m.detail else
             [(13.3, .3), (16.2, .3), (16.9, 1.45), (17.4, 1.5)], LIMESTONE)
    m.cap(outline(1.5), 17.4, TRIM, [outline(-.02)])
    rings(m, [(54.6, 0), (55, .15), (55.4, .3), (55.7, .95), (56.0, 1.05)] if m.detail else
             [(54.8, 0), (55.7, 1), (56.0, 1.05)], TRIM)
    m.cap(outline(1.05), 56.0, TRIM, [outline(-.02)])
    if m.detail:
        rings(m, [(56.0, 0), (ATTIC, 0)], GRANITE)
        rings(m, [(67.75, 0), (67.76, .25), (68.15, .25), (68.16, 0), (70.6, 0), (71.0, .4), (71.7, .5),
                  (71.71, .85), (72.9, .95), (73.05, 2.45), (73.7, 2.5), (TOP, 2.75)], GRANITE)
    else:
        rings(m, [(67.76, .15), (68.15, .15)], TRIM)
        rings(m, [(70.6, 0), (71.7, .7), (72.9, .95), (73.05, 2.45), (TOP, 2.75)], GRANITE)
    inner = outline(-1.3)
    m.cap(outline(2.75), TOP, TRIM, [inner])
    m.sides(inner[::-1], ROOF, inner[::-1], TOP, SHADE)
    m.cap(inner, ROOF, DECK)
    if not m.detail:
        return
    for f in m.walls(rectangle(0, 0, W, D)):
        n, pitch, mids = bays(f)
        at = [END*(i+.5)/4 for i in range(4)]
        at += [END+pitch*(i+.5)/4 for i in range(4*n)]
        at += [f.length-END*(3.5-i)/4 for i in range(4)]
        for s in at:                 # brackets below the main eave, dentils below the lower one
            a, b = s-.42, s+.42
            quad(f, a, b, 72.05, 73.0, TRIM, 2.05)
            m.quad(f.pt(a, 72.05, .8), f.pt(a, 72.05, 2.05), f.pt(a, 73, 2.05), f.pt(a, 73, .8), SHADE)
            m.quad(f.pt(b, 72.05, 2.05), f.pt(b, 72.05, .8), f.pt(b, 73, .8), f.pt(b, 73, 2.05), SHADE)
            quad(f, s-.45, s+.45, 16.4, 16.85, DEEP, .72)


def span(m, x0, x1, y0, y1, z0, z1, tint, top=None):
    m.box((x0+x1)/2, (y0+y1)/2, z0, x1-x0, y1-y0, z1-z0, tint, top=top, bottom=False)


def hip(m, x0, x1, y0, y1, z0, eave, peak, inset, wall, tint, along_x):
    span(m, x0, x1, y0, y1, z0, eave, wall, top=False)
    cx, cy = (x0+x1)/2, (y0+y1)/2
    if along_x:
        a, b = (x0+inset, cy), (x1-inset, cy)
        m.quad((x0, y0, eave), (x1, y0, eave), (*b, peak), (*a, peak), tint)
        m.quad((x1, y1, eave), (x0, y1, eave), (*a, peak), (*b, peak), tint)
        m.tri((x0, y1, eave), (x0, y0, eave), (*a, peak), tint)
        m.tri((x1, y0, eave), (x1, y1, eave), (*b, peak), tint)
    else:
        a, b = (cx, y0+inset), (cx, y1-inset)
        m.quad((x1, y0, eave), (x1, y1, eave), (*b, peak), (*a, peak), tint)
        m.quad((x0, y1, eave), (x0, y0, eave), (*a, peak), (*b, peak), tint)
        m.tri((x0, y0, eave), (x1, y0, eave), (*a, peak), tint)
        m.tri((x1, y1, eave), (x0, y1, eave), (*b, peak), tint)


def fan_drum(m, x, y, z, r, h):
    m.column(x, y, z, r, h, STEEL, 10 if m.detail else 6, cap=DARK)


def roof(m):
    z = ROOF
    white = standing_seam(MEMBRANE)
    for y, half in ((54.9, 12.3), (-55.2, 13.6)):
        hip(m, -24.4, 24.4, y-11.4, y+11.4, z, 74.8, 78.45, 11, MEMBRANE, white, True)
        m.box(0, y, 78.05, 2*half, 1.7, .55, SKY, bottom=False)
        if m.detail:
            for i in range(12):
                m.box((i-5.5)*half/5.7, y, 78.62, .12, 1.72, .06, STEEL, bottom=False)
    # The great skylight over the Grand Court.
    hip(m, -11.9, 11.9, -17.5, 17.5, z, 75.6, 80.95, 7, PLANT, SKY, False)
    m.beam((0, -10.5, 80.98), (0, 10.5, 80.98), .16, STEEL, 4)
    for i in (-1, 1):
        for j in (-1, 1):
            m.beam((i*11.9, j*17.5, 75.65), (0, j*10.5, 81), .13, STEEL, 3)
    if m.detail:
        for i in range(15):
            y = -10.5+i*1.5
            for s in (-1, 1):
                m.quad((s*11.9, y-s*.07, 75.66), (s*11.9, y+s*.07, 75.66),
                       (0, y+s*.07, 81.02), (0, y-s*.07, 81.02), STEEL)
    # Lift and stair towers either side of it, the highest parts of the roof.
    for y0, y1 in ((22.7, 39), (-39.3, -23)):
        hip(m, -4.6, 4.7, y0, y1, z, 89.1, 90.05, 4.6, PLANT, FELT, False)
    span(m, -18, -4.6, 23, 39, z, 78.25, PLANT, FELT)
    span(m, 4.7, 18.3, 31.5, 39, z, 78.75, PLANT, MEMBRANE)
    span(m, 4.7, 23.5, 23, 31.5, z, 79.75, PLANT, MEMBRANE)
    span(m, 23.5, 31.5, 22.6, 32, z, 83.8, PLANT, MEMBRANE)
    span(m, 31.5, 35.4, 23, 32, z, 75.65, PLANT, DECK)
    span(m, -18, -4.6, -39, -23, z, 78.1, PLANT, FELT)
    span(m, 4.7, 18, -32, -23, z, 78.3, PLANT, MEMBRANE)
    span(m, 13, 23, -34.4, -21.6, z, 77.5, PLANT, DECK)
    span(m, 23, 29.6, -32, -23.4, z, 79.8, PLANT, MEMBRANE)
    span(m, 29.6, 35.4, -32, -23.4, z, 75.8, PLANT, MEMBRANE)
    span(m, 29.6, 38.0, -11, -2.6, z, 81.5, PLANT, MEMBRANE)
    span(m, 29.6, 38.0, -18.4, -11, z, 85.9, PLANT, MEMBRANE)
    # Four raised monitors flank the skylight.
    for x0, x1, x2, x3, y0, y1 in ((-34.6, -29.6, -22, -18, 11.5, 28), (-34.6, -29.6, -22, -18, -21.6, -5),
                                   (12.6, 16.3, 23.7, 29.2, 4.7, 21.4), (12.6, 16.3, 23.7, 29.2, -21.6, -5)):
        span(m, x0, x3, y0, y1, z, 77.45, PLANT, DECK)
        span(m, x1, x2, y0, y1, 77.45, 80.85, PLANT, FELT)
        if m.detail:
            for x, s in ((x1, -1), (x2, 1)):
                for i in range(5):
                    y = y0+(y1-y0)*(i+.5)/5
                    a, b = (y+1.2, y-1.2) if s < 0 else (y-1.2, y+1.2)
                    m.quad((x+s*.05, a, 78.1), (x+s*.05, b, 78.1), (x+s*.05, b, 80.2), (x+s*.05, a, 80.2), PANE)
    # Plant rooms, ducts, fans and the cooling tower.
    span(m, -35.4, -29.6, 30, 38.2, z, 75.7, PLANT, MEMBRANE)
    span(m, -28.4, -25.2, 28, 38, z, 80.2, STEEL)
    span(m, -35.4, -29.6, -32, -23.4, z, 75.85, PLANT, MEMBRANE)
    span(m, 7.5, 19.4, -43.4, -38.2, 75.2, 80.1, STEEL, PLANT)
    span(m, 27.6, 30.9, -59.4, -51.1, z, 78.4, STEEL, PLANT)
    span(m, -32.4, -25.6, -54.4, -51.1, z, 76.0, STEEL, PLANT)
    span(m, -32.5, -28.6, -61.5, -57.5, z, 77.1, PLANT, MEMBRANE)
    for x, y, h in ((-29, -34.2, 7.1), (-25.2, -34.1, 7.1), (29.3, -36.3, 6.6), (32.7, -35.6, 6.6),
                    (-23.2, 36.2, 5.6), (-23.2, 32.6, 5.6)):
        fan_drum(m, x, y, z, 1.45, h)
    for x in (9.6, 13.4, 17.2):
        fan_drum(m, x, -40.8, 80.1, 1.5, .5)
    for y in (-57.2, -53.4):
        fan_drum(m, 29.25, y, 78.4, 1.3, .4)
    if m.detail:
        for x in (7.9, 13.4, 19):
            for y in (-43, -38.6):
                m.box(x, y, z, .3, .3, 2.2, STEEL, top=False, bottom=False)
        for i in range(5):           # open pipe rack in the south-west corner
            x = -33+i*3.1
            m.box(x, -41, 75, .22, 7.6, .22, STEEL, bottom=False)
            for y in (-44.6, -37.4):
                m.box(x, y, z, .22, .22, 2, STEEL, top=False, bottom=False)
        for y in (-44.6, -41, -37.4):
            m.box(-26.8, y, 75.25, 12.8, .26, .26, STEEL, bottom=False)
        for y in (-43.3, -42.6):
            m.beam((-14, y, 73.7), (7, y, 73.7), .22, STEEL, 4)
        for x, y in ((-14.6, 27.5), (-12.2, 36), (-14.6, -29), (-11.4, -34.5), (-14.8, -34.8)):
            m.box(x, y, 78, 2.5, 2.1, 1.8, STEEL, bottom=False)
        for x in (-32.6, 28.2):
            for y in (13.5, 18.5, -8.5, -15) if x < 0 else (8, 15, -8, -15.5):
                m.box(x, y, 77.45, 1.7, 2.3, 1.1, STEEL, bottom=False)
    # Dishes, and the lamp frames on the Juniper Street edge that light City Hall.
    for x, y, foot, r in ((-34.2, -63.4, z, 1.6), (-32.6, -67.2, z, 1.4), (8.6, 26.6, 79.75, 1.9)):
        m.beam((x, y, foot), (x, y, foot+1.7), .16, STEEL, 4)
        m.beam((x, y, foot+1.7), (x-.3, y-.55, foot+2.4), .25, MEMBRANE, 12 if m.detail else 7, r)
    for y in (-.4, 69.3):
        for t in (-2.6, 2.6) if m.detail else ():
            m.beam((-39.6, y+t, TOP), (-39.6, y+t, 76.9), .1, DARK, 3)
        m.beam((-39.6, y-2.6, 76.6), (-39.6, y+2.6, 76.6), .12, DARK, 3)
        for t in (-2, 0, 2):
            m.box(-40.0, y+t, 76.3, .8, .95, .95, DARK)


def build(m):
    if not m.detail:                 # one plain body behind the distant windows
        m.prism(rectangle(0, 0, W, D), 17.4, 70.6, GRANITE, cap=False)
    for side, f in enumerate(m.walls(rectangle(0, 0, W, D))):
        base(f, side)
        windows(f, side)
        crown(f, side)
    cornices(m)
    roof(m)
