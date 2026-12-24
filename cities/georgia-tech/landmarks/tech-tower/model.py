"""Tech Tower, the Lettie Pate Whitehead Evans Administration Building.

Local origin is the middle of the tower. +Y is north, so the entrance faces -Y.
Roof planes, eaves and plan extents follow USGS 3DEP lidar returns. Window
sizes, trim depths, sign blocks and the finial are estimates by eye.
"""
from zlib import crc32

from art import brick, glass, lit, metal, shingle, washed, window

PLACE = dict(name="Tech Tower", at=[-84.39471018700567, 33.77234940109738], angle=0,
             group="attraction", view=[0, 5, 14, 19.25, 60, 28], detail=52, replace=[])

BRICK, BAND = brick("a9513f"), "e3d8c3"
RUST = brick("8f4234")
STONE = "85847f"
SLATE, COPPER = shingle("77766f"), shingle("83aaa0")
DARK, PANE = "33262a", glass("4a5963")
BASE = -3.2                     # below the lowest grade, on the east side
ROWS = ((1.0, 2.8, False), (6.2, 2.7, False), (10.9, 2.7, True))


def grow(ring, d):
    """Offset a counterclockwise convex ring."""
    out = []
    for i, (x, y) in enumerate(ring):
        (ax, ay), (bx, by) = ring[i-1], ring[(i+1) % len(ring)]
        n = []
        for u, v in ((x-ax, y-ay), (bx-x, by-y)):
            q = (u*u+v*v)**.5
            n.append((v/q, -u/q))
        k = d/(1+n[0][0]*n[1][0]+n[0][1]*n[1][1])
        out.append((x+k*(n[0][0]+n[1][0]), y+k*(n[0][1]+n[1][1])))
    return out


def rect(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def face(m, pts, toward, paint):
    """A flat convex face whose front looks along the given direction."""
    a, b, c = pts[:3]
    u, v = [q-p for p, q in zip(a, b)], [q-p for p, q in zip(a, c)]
    n = (u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0])
    if sum(p*q for p, q in zip(n, toward)) < 0:
        pts = pts[::-1]
    for i in range(1, len(pts)-1):
        m.tri(pts[0], pts[i], pts[i+1], paint)


def band(m, ring, z, h, out=.1, paint=BAND):
    """A projecting course with a top and an underside."""
    r = grow(ring, out)
    m.prism(r, z, z+h, paint, bottom=out > .2)


def body(m, ring, top, cornice=.5, belts=(4.9, 9.8), stone=False):
    m.prism(ring, BASE, top, BRICK, cap=False)
    if cornice:
        band(m, ring, top-cornice, cornice, .32)
    if stone:
        m.prism(grow(ring, .1), BASE, .9, STONE, cap=BAND)
    if m.detail:
        for z in belts:
            band(m, ring, z, .22, .07)


def gable(m, axis, start, end, middle, half, eave, ridge, ends=(1, 1), paint=SLATE):
    """Pitched roof along x or y. An end flag of 1 adds a brick gable wall."""
    def at(s, t, z):
        return (s, middle+t, z) if axis == "x" else (middle+t, s, z)
    lap, thick = .35, .24
    slope = (ridge-eave)/half
    low = eave-slope*lap*.4
    wide = half+lap*.4
    a, b = start-lap*ends[0], end+lap*ends[1]
    for side in (-1, 1):
        face(m, [at(a, side*wide, low), at(b, side*wide, low), at(b, 0, ridge), at(a, 0, ridge)],
             (0, 0, 1), paint)
        out = at(0, side, 0)
        out = (0, side, 0) if axis == "x" else (side, 0, 0)
        face(m, [at(a, side*wide, low), at(b, side*wide, low),
                 at(b, side*wide, low-thick), at(a, side*wide, low-thick)], out, BAND)
    for flag, s, wall, sign in ((ends[0], a, start, -1), (ends[1], b, end, 1)):
        if not flag:
            continue
        out = (sign, 0, 0) if axis == "x" else (0, sign, 0)
        face(m, [at(wall, -half, eave), at(wall, half, eave), at(wall, 0, ridge)], out, BRICK)
        for side in (-1, 1):
            face(m, [at(s, side*wide, low), at(s, 0, ridge),
                     at(s, 0, ridge-.42), at(s, side*wide, low-.42)], out, BAND)
            face(m, [at(s, side*wide, low-.42), at(s, 0, ridge-.42),
                     at(wall, 0, ridge-.42), at(wall, side*wide, low-.42)], (0, 0, -1), BAND)


def opening(m, w, s, z, wide, high, arched=False, lights=1, key=0):
    """Trim, panes and mullions. The same rooms are lit at both detail levels."""
    x, y = w.xy(s)
    seed = crc32(f"{x:.1f}/{y:.1f}/{z:.1f}/{key}/31".encode()) % 23
    pane = window(("ffd79a", "f7c987", "ffe0ac")[seed % 3]) if seed < 5 else PANE
    n = 8 if m.detail else 4
    if arched:
        w.arch(s, z-.14, wide+.36, high+.32, BAND, .06, n)
        w.arch(s, z, wide, high, pane, .11, n)
    else:
        w.panel(s, z-.14, wide+.36, high+.34, BAND, .06)
        w.panel(s, z, wide, high, pane, .11)
    for i in range(1, lights):
        t = (i/lights-.5)*wide
        rise = high-wide/2+((wide/2)**2-t*t)**.5 if arched else high
        w.panel(s+t, z, .24, rise-.03, BAND, .15)
    if m.detail:
        w.box(s, z-.3, wide+.5, .3, .18, BAND, .1)
        w.panel(s, z+(high-wide/2 if arched and lights > 1 else high*.52)-.05,
                wide, .1, BAND, .16)


def stack(m, w, spots, rows=ROWS, wide=1.15, lights=1):
    for i, s in enumerate(spots):
        for j, (z, h, arched) in enumerate(rows):
            opening(m, w, s, z, wide, h, arched and lights == 1, lights, i*5+j*3)


def turret(m, x, y, z, top, r=.5):
    n = 10 if m.detail else 6
    m.column(x, y, z, r, top-z, BRICK, n, cap=False)
    m.column(x, y, top, r*1.35, .3, BAND, n)
    m.column(x, y, top+.3, r*1.2, r*1.3, BAND, n, upper=0)


def west(m):
    block = rect(-17.8, -2.2, -9.5, 10.5)
    body(m, block, 15.1)
    gable(m, "x", -17.8, -9.2, 4.15, 6.5, 15.1, 20.3, (1, 0))
    w = m.wall((-17.8, 10.5), (-17.8, -2.2))
    stack(m, w, (5.4, 7.9, 10.9))
    opening(m, w, 6.35, 15.8, 2.7, 1.7, False, 3, 4)
    # South pavilion, with a round-headed triple window between turrets.
    m.box(-12.9, -1.2, BASE, 6, 2.5, 17.1-BASE, BRICK, top=False)
    gable(m, "y", -2.45, 4.1, -12.9, 3, 17.1, 20.3, (1, 0))
    w = m.wall((-15.9, -2.45), (-9.9, -2.45))
    opening(m, w, 3, 1, 3.6, 2.8, False, 3, 2)
    opening(m, w, 3, 5.9, 3.6, 2.9, False, 3, 3)
    opening(m, w, 3, 10.4, 3.6, 2.9, False, 3, 8)
    opening(m, w, 3, 14.2, 3.6, 2.9, True, 3, 1)
    for x in (-15.9, -9.9):
        turret(m, x, -2.45, 9.5, 19.2)
    w = m.wall((-17.8, -2.2), (-9.5, -2.2))
    stack(m, w, (.85,), wide=.9)
    # Stacked loggias beside the big west gable.
    m.box(-17.2, 10.4, BASE, 2.6, 4.2, 15-BASE, BRICK, top=False)
    gable(m, "x", -18.5, -14.5, 10.4, 2.1, 15, 16.9, (1, 0))
    w = m.wall((-18.5, 12.5), (-18.5, 8.3))
    w.arch(2.1, .9, 2.3, 3.4, DARK, .08, 8 if m.detail else 4)
    w.panel(2.1, 5.9, 2.3, 2.7, DARK, .08)
    w.arch(2.1, 10.6, 2.3, 2.9, DARK, .08, 8 if m.detail else 4)
    w.box(2.1, 4.9, 4.6, .8, .4, BAND, .3)
    w.box(2.1, 14.3, 4.4, .5, .35, BAND, .15)
    if m.detail:
        for z in (5.9, 10.6):
            w.box(2.1, z, 2.6, .2, .75, RUST, .1, top=BAND)


def northwest(m):
    block = rect(-15.2, 9, -7.1, 21.8)
    body(m, block, 15.1, stone=True)
    gable(m, "y", 4.6, 21.8, -11.15, 4.1, 15.1, 19.2, (0, 1))
    m.box(-14.4, 14.7, 14, 1.9, 5, 1.7, BRICK, top=False)
    gable(m, "x", -15.35, -11.2, 14.7, 2.5, 15.7, 18.6, (1, 0))
    w = m.wall((-15.2, 21.8), (-15.2, 9))
    stack(m, w, (2, 4.2))
    stack(m, w, (7.1,), wide=2.7, lights=3)
    m.wall((-15.35, 17.2), (-15.35, 12.2)).panel(2.5, 15.2, 2.2, 1.5, BAND, .07)
    m.wall((-15.35, 17.2), (-15.35, 12.2)).panel(2.5, 15.35, 1.8, 1.2, PANE, .12)
    w = m.wall((-7.1, 21.8), (-15.2, 21.8))
    stack(m, w, (2.3, 5.8))
    opening(m, w, 4.05, 15.3, 2.4, 1.6, False, 3, 2)


def middle(m):
    body(m, rect(-10, -2.2, 10.3, 8), 17.6, .45)
    gable(m, "x", -10, 10.3, 4.1, 6.4, 17.6, 20.3, (1, 1))
    for a, b in ((-9.9, -4), (4.4, 10.3)):
        w = m.wall((a, -2.2), (b, -2.2))
        mid = w.length/2+(.25 if a < 0 else -.25)
        stack(m, w, (mid-1.45, mid+1.45), wide=1.05)
        w.box(w.length/2, 14.4, w.length, .75, .4, BAND, .1)
        for i in range(4):
            opening(m, w, mid+(i-1.5)*1.18, 15.25, .62, 1.35, False, 1, i)
    m.prism(rect(-6.8, 6, 6.9, 16), 8, 18.2, BRICK, cap=False)
    band(m, rect(-6.8, 6, 6.9, 16), 17.8, .4, .32)
    w = m.wall((6.9, 16), (-6.8, 16))
    for i in range(4):
        opening(m, w, 2.6+i*2.85, 14.2, 1.1, 2.2, False, 1, i+3)
    top, base = [(.2, 6, 25.6), (.2, 2, 25.6)], 18.25
    x0, x1, y0, y1 = -7.2, 7.3, 2, 16.4
    face(m, [(x0, y1, base), (x1, y1, base), top[0]], (0, 1, 1), SLATE)
    face(m, [(x0, y0, base), (x0, y1, base), *top], (-1, 0, 1), SLATE)
    face(m, [(x1, y0, base), (x1, y1, base), *top], (1, 0, 1), SLATE)
    for i, side in ((x0, -1), (x1, 1)):
        face(m, [(i, y0, base), (side*4, y0, base), top[1]], (0, -1, 0), SLATE)
    # Brick chimney seen above the junction of the north wing.
    m.box(9.9, 12.9, 15, 1.8, 2.7, 6.2, RUST)
    m.box(9.9, 12.9, 21.2, 2.1, 3, .35, BAND)


def east(m):
    body(m, rect(9.8, -2.2, 18.6, 6), 15.1)
    z, r = 15.1, 20.3
    face(m, [(9.8, -2.6, z), (18.95, -2.6, z), (13.3, 4.1, r), (9.8, 4.1, r)], (0, -1, 1), SLATE)
    face(m, [(18.95, -2.6, z), (18.95, 6, z), (13.3, 6, r), (13.3, 4.1, r)], (1, 0, 1), SLATE)
    face(m, [(9.8, 4.1, r), (13.3, 4.1, r), (13.3, 6, r), (9.8, 6, r)], (0, 0, 1), SLATE)
    m.box(12.7, -.9, 14, 4.2, 3, 2.7, BRICK, top=False)
    gable(m, "y", -2.4, 3.5, 12.7, 2.1, 16.7, 18.4, (1, 0))
    m.wall((10.6, -2.4), (14.8, -2.4)).box(2.1, 16.35, 4.4, .3, .25, BAND)
    w = m.wall((10.3, -2.2), (18.6, -2.2))
    stack(m, w, (.95, 5.9), wide=1.0)
    stack(m, w, (3.1,), ((1, 2.8, False), (6.2, 2.7, False), (10.9, 2.8, False)), 2.3, 2)
    opening(m, m.wall((10.6, -2.4), (14.8, -2.4)), 2.1, 15.2, 2, 1.05, False, 3, 7)
    stack(m, m.wall((18.6, -2.2), (18.6, 5)), (2.3, 4.9), wide=1.0)
    # The east end is canted under a full-width gabled attic.
    ring = [(16, 4.9), (21.8, 4.9), (23.2, 6.3), (23.2, 10.7), (21.8, 12.1), (16, 12.1)]
    body(m, ring, 15.1)
    m.prism(rect(9, 5, 23.2, 12), 15.1, 18.7, BRICK, cap=False)
    m.prism(rect(21, 4.95, 23.25, 12.05), 14.9, 15.1, BAND, bottom=True)
    gable(m, "x", 9, 23.2, 8.5, 3.5, 18.7, 21.9, (1, 1))
    w = m.wall((23.2, 6.3), (23.2, 10.7))
    stack(m, w, (1.2, 3.2), wide=1.0)
    opening(m, m.wall((23.2, 5), (23.2, 12)), 3.5, 16, 2.7, 1.9, False, 3, 2)
    for a, b in ((ring[1], ring[2]), (ring[3], ring[4])):
        stack(m, m.wall(a, b), (.99,), wide=.8)
    # Northeast hip.
    body(m, rect(6.9, 9, 20.5, 22.2), 15.1, stone=True)
    a, b, c, d = (6.5, 9, z), (20.9, 9, z), (20.9, 22.6, z), (6.5, 22.6, z)
    e, f = (13.4, 9, 21.3), (13.4, 16, 21.3)
    face(m, [a, d, f, e], (-1, 0, 1), SLATE)
    face(m, [b, c, f, e], (1, 0, 1), SLATE)
    face(m, [c, d, f], (0, 1, 1), SLATE)
    m.box(13.2, 21, 14, 5.4, 2.7, 2, BRICK, top=False)
    gable(m, "y", 17, 22.35, 13.2, 2.7, 16, 19.1, (0, 1))
    stack(m, m.wall((20.5, 12.1), (20.5, 22.2)), (2.2, 5.1, 8))
    w = m.wall((20.5, 22.2), (6.9, 22.2))
    stack(m, w, (2, 4.7, 9.9), wide=1.15)
    opening(m, m.wall((15.9, 22.35), (10.5, 22.35)), 2.7, 15.4, 2.3, 1.6, False, 3, 5)


def north(m):
    """The former library wing, with tall round-headed windows."""
    block = rect(-7.3, 14, 8, 32.7)
    bay = [(5.6, 32), (3.8, 37), (-3.1, 37), (-4.9, 32)]
    for ring in (block, bay):
        m.prism(ring, BASE, 8.8, BRICK, cap=False)
        band(m, ring, 8.3, .5, .32)
        m.prism(grow(ring, .1), BASE, 1.2, STONE, cap=BAND)
        if m.detail:
            band(m, ring, 3.0, .2, .07)
    low = rect(-7.7, 14, 8.4, 33.1)
    high = rect(-2.7, 14, 3.2, 28)
    m.prism(low, 8.8, 13.1, SLATE, roof=high, cap=metal("8b8d88"))
    ring = grow(bay, .4)
    for p, q in zip(ring, ring[1:]):
        face(m, [(*p, 8.8), (*q, 8.8), (.3, 30.5, 12.9)], (0, .5, 1), SLATE)
    for a, b in (((-7.3, 32.7), (-7.3, 21.8)), ((8, 22.2), (8, 32.7))):
        w = m.wall(a, b)
        for i in range(4):
            s = w.length*(i+.5)/4
            opening(m, w, s, 3.4, 1.75, 4.5, True, 3, i*3)
            q = m.wall(*[(x+(-.1 if x < 0 else .1), y) for x, y in (a, b)])
            opening(m, q, s, -.5, 1.4, 1.25, False, 2, i+6)
    for a, b in zip(bay, bay[1:]):
        w = m.wall(a, b)
        n = 3 if w.length > 6 else 2
        for i in range(n):
            opening(m, w, w.length*(i+.5)/n, 3.4, 1.15, 3.6, False, 1, i*4)


def tower(m):
    h = 4.0
    ring = rect(-h+.1, -h, h+.1, h)
    m.prism(ring, BASE, 27.4, BRICK, cap=False)
    # The heavy courses of the main eaves wrap around the shaft.
    band(m, ring, 14.4, .45, .35)
    band(m, ring, 17.25, .4, .3)
    band(m, ring, 27.0, .35, .3)
    band(m, ring, 27.35, .45, .55)
    if m.detail:
        for z in (4.9, 9.8, 16.6, 21.2, 24.1):
            band(m, ring, z, .22, .07)
        band(m, ring, 26.2, .18, .07)
    # Steep copper pyramid. The lidar slope reaches a point near 39 m.
    foot, tip = rect(-3.6, -3.7, 3.8, 3.7), [(.1, 0)]*4
    for (a, b), side in zip(zip(foot, foot[1:]+foot[:1]), ((0, -1), (1, 0), (0, 1), (-1, 0))):
        face(m, [(*a, 27.6), (*b, 27.6), (.1, 0, 39.1)], (*side, .2), COPPER)
    m.column(.1, 0, 38.35, .32, 1.6, metal("b99b56"), 6, upper=0)
    for i, w in enumerate(m.walls(ring)):
        s = w.length/2
        opening(m, w, s, 24.5, 2.5, 1.7, False, 3, i)
        # Corbelled brick panel between belts.
        w.panel(s, 21.8, 3.5, 1.9, RUST, .05)
        if m.detail:
            for j in range(4):
                w.box(s, 21.95+j*.45, 3.1-.18*j, .14, .16, BRICK, .1)
        # Parapet gable, ball-topped turrets, and a blank four-part sign.
        x, y = w.xy(s, -.35)
        m.box(x, y, 27.8, 3.5, .7, 1.05, BRICK, w.angle, top=BAND)
        a, b, c = w.pt(s-1.75, 28.85), w.pt(s+1.75, 28.85), w.pt(s, 30.35)
        p, q, r = w.pt(s-1.75, 28.85, -2), w.pt(s+1.75, 28.85, -2), w.pt(s, 30.35, -2)
        out = (w.sn, -w.cs, 0)
        face(m, [a, b, c], out, BRICK)
        face(m, [a, c, r, p], (0, 0, 1), COPPER)
        face(m, [b, c, r, q], (0, 0, 1), COPPER)
        for u, v in ((w.pt(s-1.95, 28.8, .08), w.pt(s, 30.5, .08)),
                     (w.pt(s, 30.5, .08), w.pt(s+1.95, 28.8, .08))):
            m.beam(u, v, .13, BAND, 4)
        for d in (-1.95, 1.95):
            turret(m, *w.xy(s+d, -.3), 27.8, 29.7, .34)
        for j in range(4):
            w.box(s+(j-1.5)*1.72, 28.0, 1.2, .24, 1.35, washed("e2b866"), .42)
    south = m.wall(ring[0], ring[1])
    opening(m, south, 4, 6.9, 4.1, 2.3, False, 3, 1)
    opening(m, south, 4, 11, 4.1, 2.8, False, 3, 2)
    south.arch(4, 14.85, 5.0, 5.1, RUST, .04, 12 if m.detail else 5)
    opening(m, south, 4, 15, 4, 4.3, True, 3, 5)
    if m.detail:
        south.box(4, 19.45, .4, .3, .6, BAND, .1)


def porch(m):
    ring = rect(-3.4, -8.3, 3.7, -3.9)
    m.prism(ring, BASE, 6.0, BRICK, cap=False)
    band(m, ring, 5.35, .65, .35)
    m.prism(grow(ring, -.1), 5.9, 6.55, BRICK, cap="a9a69c")
    band(m, ring, 2.35, .35, .08)
    n = 10 if m.detail else 5
    w = m.wall(ring[0], ring[1])
    for s in (1.95, 5.15):
        w.arch(s, .25, 2.75, 4.4, RUST, .1, n)
        w.arch(s, .25, 2.4, 4.1, DARK, .14, n)
        w.panel(s, .3, 1.1, 2.1, window("eeb878"), .18)
        if m.detail:
            w.box(s, 4.25, .4, .25, .6, BAND, .15)
    m.column(.15, -8.5, .1, .26, 2.3, BAND, 10 if m.detail else 6, cap=False)
    m.box(.15, -8.5, 2.4, .8, .7, .4, BAND)
    for a, b in ((ring[1], ring[2]), (ring[3], ring[0])):
        m.wall(a, b).arch(2.2, .25, 2.4, 4.1, DARK, .1, n)
    for i in range(3):
        m.box(.15, -9.3-i*.35, BASE, 6.2, 1.8, .3-.16*i-BASE, "b8b5ac", bottom=False)
    m.light(.15, -9.2, 3.2, 7, "ffbf84")


def build(m):
    for part in (west, northwest, middle, east, north, tower, porch):
        part(m)
