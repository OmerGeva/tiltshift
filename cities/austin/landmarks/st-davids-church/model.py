"""St. David’s Episcopal Church · Austin, Texas.

Heights are metres above the local ground at PLACE['at'] (156.6 m elevation).
Roof planes were fitted to the 2017 USGS lidar in this rotated frame.
"""
from art import ashlar, glass, lit_stone, metal, rectangle, standing_seam, warm
from architecture import mechanical
from details import roundel, shrub

PLACE = {'name': 'St. David’s Episcopal Church',
 'at': [-97.73934741, 30.26863304],
 'angle': -17.66,
 'group': 'attraction',
 'order': 61,
 'view': [-27, -27, 8, 19.55, 54, 27],
 'detail': 67,
 'replace': [[6.99, -0.33, 3, 3]],
 'anchor': [-34.8, -38.4, 25.2]}

STUCCO = "e2d3ba"
PARISH = "dccdb4"
TRIM = lit_stone("efe5d3")
CAP = "f1e8d8"
ROOF = standing_seam("b9bebf")
FASCIA = "8e9698"
FLAT = "cfcfc9"
STONE = ashlar("cbbb9d")
STAINED = warm("3d5262")
DARK = glass("3f5261")
ROOM = warm("5a6c76")
FRAME = "6d5f52"
GARAGE = "d6c9b0"
IRON = "8a4c42"


def loft(m, prof, a, b, axis, wall, *, inset=.35, ends=(.35, .35), base=-6, skin=ROOF):
    """A roof profile of (offset, height) carried along x or y over its walls."""
    def p(t, u, z):
        return (t, u, z) if axis == 'x' else (u, t, z)
    def face(q, tint):
        m.quad(*(q if axis == 'x' else q[::-1]), tint)
    def height(u):
        for (u0, z0), (u1, z1) in zip(prof, prof[1:]):
            if u <= u1:
                return z0+(z1-z0)*(u-u0)/(u1-u0)
    lo, hi = a-ends[0], b+ends[1]
    for (u0, z0), (u1, z1) in zip(prof, prof[1:]):
        face([p(lo, u0, z0), p(hi, u0, z0), p(hi, u1, z1), p(lo, u1, z1)], skin)
        face([p(lo, u1, z1-.3), p(lo, u0, z0-.3), p(lo, u0, z0), p(lo, u1, z1)], FASCIA)
        face([p(hi, u0, z0-.3), p(hi, u1, z1-.3), p(hi, u1, z1), p(hi, u0, z0)], FASCIA)
    u, z = prof[0]
    face([p(lo, u, z-.3), p(hi, u, z-.3), p(hi, u, z), p(lo, u, z)], FASCIA)
    u, z = prof[-1]
    face([p(hi, u, z-.3), p(lo, u, z-.3), p(lo, u, z), p(hi, u, z)], FASCIA)
    if wall is None:
        return
    cut = [prof[0][0]+inset]+[u for u, _ in prof[1:-1]]+[prof[-1][0]-inset]
    body = [(u, height(u)-.04) for u in cut]
    for (u0, z0), (u1, z1) in zip(body, body[1:]):
        face([p(a, u1, base), p(a, u0, base), p(a, u0, z0), p(a, u1, z1)], wall)
        face([p(b, u0, base), p(b, u1, base), p(b, u1, z1), p(b, u0, z0)], wall)
    u, z = body[0]
    face([p(a, u, base), p(b, u, base), p(b, u, z), p(a, u, z)], wall)
    u, z = body[-1]
    face([p(b, u, base), p(a, u, base), p(a, u, z), p(b, u, z)], wall)


def plate(m, pts, y0, y1, tint, top=None):
    """An upright slab facing south. Convex outline, counterclockwise in x, z."""
    for i in range(1, len(pts)-1):
        a, b, c = pts[0], pts[i], pts[i+1]
        m.tri(*[(x, y0, z) for x, z in (a, b, c)], tint)
        m.tri(*[(x, y1, z) for x, z in (c, b, a)], tint)
    for (x, z), (u, v) in zip(pts, pts[1:]+pts[:1]):
        m.quad((x, y1, z), (u, y1, v), (u, y0, v), (x, y0, z), top if top and u < x else tint)


def lancet(w, s, z, width, h, fill, *, out=.08, blocks=False, sill=True):
    """Pointed opening. The scored block surround is close-up work only."""
    m = w.model
    r = width/2
    rise = min(1.35*r, h*.45)
    spring = z+h-rise
    w.panel(s, z, width, h-rise, fill, out)
    n = 4 if m.detail else 1
    for sign in (-1, 1):
        def p(t, grow=0):
            return w.pt(s+sign*(r+grow)*(1-t*t), spring+(rise+grow*1.2)*t, out)
        for j in range(n):
            a, b = p(j/n), p((j+1)/n)
            tri = (w.pt(s, spring, out), a, b)
            m.tri(*(tri if sign > 0 else tri[::-1]), fill)
            if m.detail:
                c, d = p((j+1)/n, .2), p(j/n, .2)
                q = (a, d, c, b)
                m.quad(*(q if sign > 0 else q[::-1]), CAP)
        if m.detail:
            w.panel(s+sign*(r+.1), z, .2, h-rise, CAP, out)
            if blocks:
                for j in range(int((h-rise)/.62)):
                    w.panel(s+sign*(r+.36), z+.2+j*.62, .34, .31, CAP, out-.02)
    if m.detail:
        if sill:
            w.box(s, z-.2, width+.7, .3, .2, CAP, .08)
        w.panel(s, z, .06, h-rise*.5, FRAME, out+.03)
        w.panel(s, z+(h-rise)*.52, width, .06, FRAME, out+.03)


def buttress(w, s, z, mid, top, width=.72, depth=.8):
    """Two stages, each with a pale sloping shoulder against the wall."""
    m = w.model
    for lo, hi, d in ((z, mid, depth), (mid, top, depth*.55)):
        w.box(s, lo, width, 2*d, hi-lo, STUCCO, 0, FLAT)
        a, b = s-width/2, s+width/2
        inner = 0 if lo == mid else depth*.55
        m.quad(w.pt(a, hi, d), w.pt(b, hi, d), w.pt(b, hi+.55, inner), w.pt(a, hi+.55, inner), CAP)
        m.tri(w.pt(b, hi, d), w.pt(b, hi, inner), w.pt(b, hi+.55, inner), CAP)
        m.tri(w.pt(a, hi, inner), w.pt(a, hi, d), w.pt(a, hi+.55, inner), CAP)


def windows(w, stations, rows, width, seed, *, pair=0):
    """Punched openings. The same few rooms stay lit at both levels of detail."""
    m = w.model
    for i, (z, h) in enumerate(rows):
        for j, s in enumerate(stations):
            fill = ROOM if (i*5+j*7+seed*3) % 9 < 2 else DARK
            for off in ((-pair/2, pair/2) if pair else (0,)):
                w.panel(s+off, z, width, h, fill, .06)
                if m.detail:
                    w.panel(s+off, z, .07, h, FRAME, .09)
                    w.panel(s+off, z+h*.6, width, .07, FRAME, .09)
            if m.detail:
                w.box(s, z-.16, width+pair+.3, .24, .16, CAP, .06)


def spread(a, b, n):
    return [a+(b-a)*(i+.5)/n for i in range(n)]


def crown(w, a, b):
    """Battlements with narrow slots over a band of blind, corbelled strips."""
    s, length = (a+b)/2, b-a
    w.box(s, 11.8, length, .5, 2.2, STUCCO, -.25)
    w.box(s, 14, length+.1, .72, .95, STUCCO, -.2, CAP)
    n = max(3, round(length/.78))
    for j in range(n):
        w.box(a+length*(j+.5)/n, 14.95, length/n-.17, .6, .8, STUCCO, -.18, CAP)
    if w.model.detail:
        for j in range(n):
            w.box(a+length*(j+.5)/n, 12.95, length/n*.48, .16, 1.06, CAP, .06)


def vent(m, x, y, z, side, axis='x'):
    """Triangular louvred roof vent, facing down its slope."""
    def p(u, v, h):
        return (x+side*u, y+v, z+h) if axis == 'x' else (x+v, y+side*u, z+h)
    a, b, c, d = p(.75, -.5, -.72), p(.75, .5, -.72), p(.75, 0, .42), p(-.42, 0, .42)
    flip = (side > 0) == (axis == 'x')
    for t, tint in (((a, b, c), "59605f"), ((b, d, c), ROOF), ((a, c, d), ROOF)):
        m.tri(*(t if flip else t[::-1]), tint)


def terrace(m):
    """The church stands about three metres above the Seventh Street sidewalk."""
    wall, ground = "d9cdb9", "c9c1b0"
    m.prism([(-44.6, -43.8), (-22.9, -43.8), (-22.9, -35.2), (-24.4, -22.7),
             (-41, -22.7), (-41, -14.2), (-44.6, -14.2)], -6, 3.2, wall, ground)
    m.box(-33.75, -43.7, 3.2, 21.8, .28, .24, CAP)
    m.box(-44.5, -29, 3.2, .28, 29.2, .24, CAP)
    # Entrance steps at the south door.
    m.box(-34.8, -41.9, 3.2, 3.4, 1.5, .18, CAP)
    m.box(-34.8, -41.7, 3.38, 2.9, 1.1, .18, CAP)
    if not m.detail:
        return
    for a, b in (((-44.5, -43.7), (-22.95, -43.7)), ((-44.5, -43.7), (-44.5, -34)),
                 ((-22.95, -43.7), (-22.95, -35.4))):
        for z in (3.62, 4.28):
            m.wire((*a, z), (*b, z), .035, IRON)
        n = round((abs(b[0]-a[0])+abs(b[1]-a[1]))/1.35)
        for j in range(n+1):
            q = [u+(v-u)*j/n for u, v in zip(a, b)]
            m.wire((*q, 3.4), (*q, 4.28), .032, IRON)
    for j, (x, y, r) in enumerate([(-42.6, -42.8, .75), (-40.4, -42.9, .55), (-38.6, -42.9, .6),
                                   (-31, -42.9, .65), (-29.2, -42.8, .8), (-27.2, -42.6, .7),
                                   (-24.6, -42.3, .9), (-24.4, -39.6, .8), (-24.8, -33, 1.1),
                                   (-24.9, -29, 1), (-25, -25.4, .9), (-43.2, -37, .8),
                                   (-43.3, -31, 1), (-43.2, -26.8, .8), (-43.3, -23, 1.1),
                                   (-43.2, -18.6, .9)]):
        shrub(m, x, y, 3.15, r, ("5f8655", "759565", "4f7a50")[j % 3], 7)


def church(m):
    # Nave with a steep west slope and the broad, shallow east aisle of 1887.
    nave = [(-40.5, 10.9), (-34.75, 17.3), (-31.6, 14), (-26.1, 12.5)]
    loft(m, nave, -40.2, -9.3, 'y', STUCCO, ends=(0, 0), base=-1)
    r, p1, p2 = (-34.75, -9.3, 17.3), (-39.33, -5.1, 12.2), (-31.6, -6.58, 14)
    p3, e = (-26.1, -5.35, 12.5), (-26.1, -5.1, 12.2)
    m.quad((-40.5, -9.3, 10.9), r, p1, (-40.5, -5.1, 10.9), ROOF)
    m.tri((-31.6, -9.3, 14), p2, r, ROOF)
    m.quad((-31.6, -9.3, 14), (-26.1, -9.3, 12.5), p3, p2, ROOF)
    m.quad(r, p2, p3, e, ROOF)
    m.tri(r, e, p1, ROOF)
    m.box(-33.28, -7.3, -1, 13.75, 4, 11.8, STUCCO)
    m.box(-32.8, -7.3, 10.8, 12.8, 4, 1.35, STUCCO)
    # Apse and the gabled San Jacinto porch.
    m.prism([(-40.1, -5.3), (-29.3, -5.3), (-30.9, -3.2), (-38.7, -3.2)], -1, 11, STUCCO)
    loft(m, [(-39, 10.8), (-34.8, 13.9), (-30.6, 10.8)], -8, -3.2, 'y', STUCCO, base=-1)
    loft(m, [(-14.2, 9.7), (-11.8, 12.6), (-9.4, 9.7)], -43, -38, 'x', STUCCO, ends=(.3, 0), base=-1)
    for j in range(5):
        y = -31.6+4.5*j
        vent(m, -37.6, y, 14.12, -1)
        vent(m, -33, y, 15.47, 1)
    north = m.wall((-30.9, -3.2), (-38.7, -3.2))
    for u in (1.9, 3.9, 5.9):
        lancet(north, u, 5, 1.1, 4.4, STAINED)
    roundel(north, 3.9, 11.6, .7, STAINED, CAP, .1, .14, 16 if m.detail else 8)
    porch = m.wall((-43, -9.75), (-43, -13.85))
    lancet(porch, 2.05, 3.3, 1.7, 4.6, "5d3a33", blocks=True, sill=False)

    west = m.wall((-40.15, -5.3), (-40.15, -34.2))
    for y in (-33, -28.9, -24.8, -20.7, -16.6):
        buttress(west, -5.3-y, -1, 6.9, 9.7)
    for i, y in enumerate((-30.95, -26.85, -22.75, -18.65, -7.4)):
        lancet(west, -5.3-y, 5.1, 1.15, 4.5, DARK if i in (1, 4) else STAINED)
    east = m.wall((-26.45, -35.3), (-26.45, -21))
    for y in (-34.7, -30.8, -26.9, -23):
        buttress(east, y+35.3, -1, 6.9, 10.4)
    for i, y in enumerate((-32.75, -28.85, -24.95)):
        lancet(east, y+35.3, 5.1, 1.15, 4.7, DARK if i == 1 else STAINED)

    # South front: plain scored stucco rising into a tall stepped bell gable.
    for x, d, w in ((-39.45, -37.6, 3.4), (-30.15, -37.6, 3.4)):
        m.box(x, d, -1, w, 6.8, 13.1, STUCCO, top=FLAT)
    plate(m, [(-37.9, -1), (-31.7, -1), (-31.7, 13.7), (-32.8, 15.8), (-36.8, 15.8), (-37.9, 13.7)],
          -41, -39.9, STUCCO, CAP)
    cx = -34.8
    m.box(cx, -40.65, -1, 4.9, 1.2, 7.9, STUCCO)
    m.quad((cx-2.45, -41.25, 6.9), (cx+2.45, -41.25, 6.9), (cx+2.3, -41, 7.5), (cx-2.3, -41, 7.5), CAP)
    front = m.wall((-41.15, -41.12), (-28.45, -41.12))
    c = cx+41.15
    for y0, y1 in ((-41.12, -40.1), (-36.75, -35.95)):
        plate(m, [(cx-1.95, -1 if y0 < -40 else 12), (cx+1.95, -1 if y0 < -40 else 12),
                  (cx+1.95, 19.75), (cx, 21.95), (cx-1.95, 19.75)], y0, y1, STUCCO, CAP)
        # Sloping merlons step up the gable to a pointed central one.
        for side in (-1, 1):
            for u, v in ((.52, 1.06), (1.36, 1.95)):
                hi, lo = 22.52-u*1.128, 22.52-v*1.128
                ring = [(cx+side*u, hi-.75), (cx+side*v, lo-.75), (cx+side*v, lo), (cx+side*u, hi)]
                plate(m, ring if side > 0 else ring[::-1], y0, y1, STUCCO, CAP)
        plate(m, [(cx-.33, 21.3), (cx+.33, 21.3), (cx+.33, 22.15), (cx, 22.52), (cx-.33, 22.15)],
              y0, y1, STUCCO, CAP)
    # Timber belfry between the two gables, with its cross.
    m.box(cx, -38.43, 14, 3, 3.4, 5, "5b5a50")
    loft(m, [(cx-1.85, 18.9), (cx, 20.75), (cx+1.85, 18.9)], -40.1, -36.75, 'y', None, ends=(0, 0))
    for w in (m.wall((cx-1.5, -36.75), (cx-1.5, -40.1)), m.wall((cx+1.5, -40.1), (cx+1.5, -36.75))):
        for s in (.95, 2.4):
            w.arch(s, 16.2, 1.05, 2.5, "34362f", .05, 6 if m.detail else 2)
            if m.detail:
                for j in range(5):
                    w.panel(s, 16.4+.36*j, 1, .09, "77766a", .08)
    m.column(cx, -38.43, 20.5, .34, .95, "77786f", 6, .16)
    m.box(cx, -38.43, 21.4, .18, .18, 2.8, "4a3a3a")
    m.box(cx, -38.43, 23.05, 1.05, .18, .2, "4a3a3a")
    if m.detail:
        for u, z in ((-.53, 23.15), (.53, 23.15), (0, 24.05)):
            m.box(cx+u, -38.43, z-.14, .28, .22, .28, "4a3a3a")

    lancet(front, c, 17.35, .85, 2.2, "30342f", out=.06, blocks=True)
    if m.detail:
        for side in (-1, 1):
            m.quad(*[front.pt(c+side*u, z, .1) for u, z in
                     (((0, 20.8), (0, 20.45), (1.6, 18.45), (1.6, 18.8))
                      if side > 0 else ((0, 20.45), (0, 20.8), (1.6, 18.8), (1.6, 18.45)))], CAP)
            front.box(c+side*1.72, 17.9, .34, .2, 1, CAP, .04)
    lancet(front, c, 8.95, 1.5, 3.5, STAINED, blocks=True)
    door = m.wall((-41.15, -41.27), (-28.45, -41.27))
    lancet(door, c, 3.56, 2.15, 4.4, STAINED, sill=False)
    door.panel(c, 3.56, 2, 2.7, "633a34", .13)
    if m.detail:
        door.panel(c, 3.56, .07, 2.7, "432a28", .17)
        door.panel(c, 6.24, 2.2, .14, CAP, .17)
        for side in (-1, 1):
            for z in (3.85, 4.95):
                door.panel(c+side*.5, z, .62, .85, "74463e", .16)
            door.box(c+side*1.72, 5.95, .3, .3, .55, "3c3a37", .2)
    for x in (-39.45, -30.15):
        s = x+41.15
        lancet(front, s, 6.55, .85, 3.45, STAINED, blocks=True)
        for off in (-1.33, 1.33):
            buttress(front, s+off, -1, 6.75, 12.05, .66)
    # Two U-shaped battlemented towers leave the nave roof visible between them.
    crown(front, -.2, 3.45)
    crown(front, 9.25, 12.9)
    left = m.wall((-41.3, -34.2), (-41.3, -41.1))
    right = m.wall((-28.3, -41.1), (-28.3, -34.2))
    for w, lit in ((left, STAINED), (right, DARK)):
        crown(w, .1, 6.7)
        lancet(w, 3.45, 6.55, .95, 3.6, lit, out=.0, blocks=True)
        for s in (.5, 6.3):
            buttress(w, s, -1, 6.75, 12.05, .66, .6)
    back = m.wall((-28.3, -34.2), (-41.3, -34.2))
    crown(back, .1, 2.6)
    crown(back, 10.6, 12.9)


def parish(m):
    # Low roofs behind the long gallery, then its ridge in two offset lengths.
    m.box(-6.5, -5.4, -6, 42.2, 5.6, 16.15, PARISH, top=FLAT)
    m.box(-21.3, -2.3, -6, 12.6, 1.2, 16.15, PARISH, top=FLAT)
    m.box(-18.25, -21.7, -6, 8.7, 1.8, 16.8, PARISH, top=FLAT)
    m.box(13.2, -24.3, -6, 3.4, 7, 17.2, PARISH, top=FLAT)
    loft(m, [(-21.2, 10.95), (-17.3, 12.1), (-13.3, 16.55), (-7.9, 10.4)], -34, -14, 'x', PARISH, ends=(0, 0))
    loft(m, [(-21.2, 10.95), (-17.3, 12.1), (-12.85, 16.75), (-8.4, 12.1), (-4.9, 11)], -14, 20.5, 'x',
         PARISH, ends=(0, 0))
    for x in (-23.5, -19.4, -15.3):
        vent(m, x, -10.6, 13.5, 1, 'y')
    for x, y, w, d in ((-3.6, -4.1, 10, .9), (5.8, -4.1, 3, .9), (9.6, -4.1, 1.8, .9)):
        m.box(x, y, 10.6, w, d, .72, CAP, top="e9eef0")
    m.box(7.6, -9.8, 13.1, 1, 1, .85, CAP)
    # Cross-gabled parish hall of 2001.
    loft(m, [(14.3, 11.1), (20.95, 17.45), (27.5, 11.1)], -34.4, 1.2, 'y', PARISH, ends=(0, .4))
    loft(m, [(-41.3, 11), (-34.4, 17.6), (-27.2, 10.9)], 1.7, 42.3, 'x', PARISH, ends=(.45, .45))
    loft(m, [(18.6, 11), (25.5, 17.7), (32.4, 11)], -42.8, -34.4, 'y', PARISH, ends=(.4, 0))
    loft(m, [(27.2, 9), (41.9, 6.7)], -27.5, -3.8, 'y', PARISH, ends=(0, .2))
    m.box(17.2, -5, 12.5, 1.5, 2.3, 4.2, PARISH, top="7c8385")

    # Two storeys of glazing face the oak court.
    court = m.wall((-13.8, -20.85), (11.5, -20.85))
    windows(court, spread(.4, 25, 8), [(.5, 3.7), (5.5, 3.9)], 2.35, 1)
    windows(m.wall((-22.6, -22.6), (-13.9, -22.6)), spread(.3, 8.4, 3), [(.5, 3.7), (5.5, 3.9)], 2, 2)
    windows(m.wall((14.6, -2.6), (-15, -2.6)), spread(.8, 29, 9), [(.6, 1.7), (4, 1.7), (7.3, 1.7)], 1.05, 4, pair=1.35)
    windows(m.wall((-15, -1.7), (-27.6, -1.7)), spread(.6, 12, 4), [(4.2, 1.6), (7.4, 1.6)], 1.05, 2, pair=1.35)
    rows = [(-.9, 1.8), (4.1, 1.7), (7.6, 1.7)]
    south = m.wall((1.7, -40.95), (42.3, -40.95))
    windows(south, spread(1.2, 16.2, 4)+spread(31.4, 39.6, 2), rows, 1.05, 3, pair=1.35)
    windows(m.wall((19, -42.8), (32, -42.8)), [2.2, 10.8], rows, 1, 5, pair=1.3)
    windows(m.wall((11.4, -27.6), (1.7, -27.6)), spread(.6, 9.2, 3), rows, 1.05, 1, pair=1.35)
    windows(m.wall((26.9, 1.2), (15, 1.2)), spread(.8, 11.2, 3), rows, 1.05, 6, pair=1.35)
    windows(m.wall((27.15, -3.8), (27.15, 1.2)), [2.5], rows, 1.05, 2, pair=1.35)
    windows(m.wall((14.65, 1.2), (14.65, -2.5)), [1.8], rows, 1.05, 3)
    windows(m.wall((41.55, -27.4), (41.55, -3.9)), spread(.8, 22.8, 6), [(-2.4, 1.7), (1.1, 1.6), (4.1, 1.5)], 1.05, 7, pair=1.35)
    windows(m.wall((41.6, -3.8), (27.6, -3.8)), spread(.8, 13.4, 4), [(-1.4, 1.8), (3, 1.7)], 1.05, 1, pair=1.35)
    west = m.wall((1.7, -27.6), (1.7, -40.95))
    east = m.wall((42.3, -40.95), (42.3, -27.6))
    for w, seed in ((west, 2), (east, 8)):
        windows(w, [2.2, 6.65, 11.1], rows[:2], 1.5, seed)
    # Large divided windows centred below the gables.
    dormer = m.wall((19, -42.8), (32, -42.8))
    for w, s, width, h, fill in ((west, 6.65, 3.3, 5.1, ROOM), (east, 6.65, 3.3, 5.1, DARK)):
        w.panel(s, 8.2, width, h, fill, .07)
        if m.detail:
            for j in range(5):
                w.panel(s+width*(j/4-.5), 8.2, .11, h, FRAME, .11)
                w.panel(s, 8.2+h*j/4, width, .11, FRAME, .11)
            w.box(s, 8, width+.5, .3, .2, CAP, .08)
    lancet(dormer, 6.5, 6.6, 1.5, 7.6, ROOM, blocks=False)
    # Limestone corner piers and the metal awnings above Seventh Street.
    for x, y in ((1.7, -40.95), (42.3, -40.95), (19, -42.8), (32, -42.8), (1.7, -27.6)):
        m.box(x, y, -6, 1.1, 1.1, 11.6, STONE, top=CAP)
    for a, b in ((3, 18.2), (32.8, 41.4)):
        m.quad((a, -42.7, 2.75), (b, -42.7, 2.75), (b, -40.95, 3.55), (a, -40.95, 3.55), ROOF)
        m.quad((a, -42.7, 2.55), (b, -42.7, 2.55), (b, -42.7, 2.75), (a, -42.7, 2.75), FASCIA)

    # Courtyard pergola beside the sidewalk.
    timber = "75614f"
    for y in (-42.2, -38):
        m.box(-6.7, y, 2.45, 14.6, .22, .26, timber)
        for x in spread(-14.2, .8, 6):
            m.box(x, y, -2.5, .5 if y < -40 else .28, .5 if y < -40 else .28, 4.95,
                  PARISH if y < -40 else timber)
    if m.detail:
        for x in spread(-14, .6, 19):
            m.box(x, -40.1, 2.71, .11, 5.3, .16, timber, bottom=False)
    # Blue shade over the play yard.
    blue = "3c62c6"
    loft(m, [(-22.1, 5.75), (-19.1, 6.65), (-16.2, 6)], 6, 21, 'y', None, ends=(0, 0), skin=blue)
    loft(m, [(-15.6, 5.35), (-12.6, 5.75), (-9.7, 5.35)], -1.7, 7, 'y', None, ends=(0, 0), skin=blue)
    for x in (-22, -16.3):
        for y in (6.2, 13.5, 20.8):
            m.box(x, y, 1.2, .16, .16, 4.4, "dfe2e2")


def garage(m):
    x0, x1, y0, y1, deck = -13.9, 41.9, 8.9, 42.2, 20.7
    cx, cy = (x0+x1)/2, (y0+y1)/2
    plan = rectangle(cx, cy, x1-x0, y1-y0)
    m.box(cx, cy, -6, x1-x0, y1-y0, deck+6, GARAGE, top="c3bcab")
    walls = m.walls(plan)
    for k, w in enumerate(walls):
        w.box(w.length/2, deck, w.length, .3, .85, GARAGE, -.15, CAP)
        n = round(w.length/6.8)
        step = w.length/n
        for i in range(8):
            z = -2.05+i*2.9
            if z < (1.7 if k == 3 else -3):
                continue
            for j in range(n):
                w.panel((j+.5)*step, z, step-.95, 1.35, "4b4c4b", .05)
            if m.detail:
                w.box(w.length/2, z-.14, w.length, .16, .14, CAP, .05)
    # Stair and lift towers, ramp head and plant.
    for x, y, w, d, top in ((-4.5, 6.45, 8.8, 5.1, 28.55), (38.95, 7.3, 5.9, 3.7, 24.7)):
        m.box(x, y, -6, w, d, top+6, GARAGE, top="5a5d5d")
        for s in m.walls(rectangle(x, y, w, d)):
            s.box(s.length/2, top, s.length, .3, .45, CAP, -.15)
    m.box(6.7, 21.7, deck, 5, 6.4, 2.35, GARAGE, top="cfc8b4")
    for y in (10.8, 13.6, 16.4):
        m.box(6.7, y, deck, 3.6, 2, 2.4, "dadedd", top="8f9697")
    mechanical(m, 37.85, 38.9, deck, 4.1, 6, 3.85, "cfc5b1")
    # Solar arrays stand well clear of the parking deck and tilt in opposite directions.
    for a, b, c, d, za, zb in ((-9.8, 23.4, 26.4, 41.5, 25.5, 27.6), (9.7, 41.9, 9, 25, 26.45, 24.75)):
        def at(x, y, lift=0):
            return (x, y, za+(zb-za)*(x-a)/(b-a)+lift)
        m.quad(at(a, c), at(b, c), at(b, d), at(a, d), glass("33435c"))
        for q in ((a, c, b, c), (b, c, b, d), (b, d, a, d), (a, d, a, c)):
            m.quad(at(*q[:2], -.28), at(*q[2:], -.28), at(*q[2:]), at(*q[:2]), metal("d5dadc"))
        for x in spread(a, b, 5):
            for y in (c+1.2, d-1.2):
                m.box(x, y, deck, .3, .3, at(x, y)[2]-deck-.25, "b9bebe", top=False, bottom=False)
        if m.detail:
            for x in [a+(b-a)*j/16 for j in range(1, 16)]:
                m.quad(at(x-.05, c, .04), at(x+.05, c, .04), at(x+.05, d, .04), at(x-.05, d, .04), "a9b4c0")
            for y in [c+(d-c)*j/9 for j in range(1, 9)]:
                m.quad(at(a, y-.05, .04), at(b, y-.05, .04), at(b, y+.05, .04), at(a, y+.05, .04), "a9b4c0")


def build(m):
    terrace(m)
    church(m)
    parish(m)
    garage(m)
    for side in (-1, 1):
        m.light(-34.8+side*1.72, -42, 6.1, 4.2, "ffd39b")
    for x, y, z, r in ((-43.9, -11.8, 6, 3.6), (-6.7, -40, 2, 5), (-2, -23, 2.5, 5)):
        m.light(x, y, z, r, "ffcf96")
