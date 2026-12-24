"""72-76 Clarendon Street. Gothic brick apartments on the wedge at Columbus Avenue.

The city survey joins this block to 286 and 290 Columbus Avenue. Only the
parcel at the corner is cut out of that mesh and rebuilt here.
"""
from math import hypot
from art import (brick, ashlar, shingle, glass, warm, metal, convex_parts, edges, along)

# Survey roof edge, counterclockwise. Edge 2 faces Clarendon Street, 3 is the
# clipped corner, 4 faces Columbus Avenue and 5 is the party wall with no. 286.
ROOF = [(-2.04, -3.97), (2.44, -14.26), (15.73, -8.62), (5.78, 19.79), (3.98, 20.54),
        (-12.35, 2.72), (-4.36, -4.78), (1.35, .66), (2.46, -1.99)]
STAIR = [(2.62, -2.37), (5.7, -1.08), (4.35, 2.15), (1.26, .86)]


def push(ring, out):
    """Move every edge outward by its own distance and rejoin the corners."""
    lines = []
    for (a, b), d in zip(edges(ring), out):
        x, y = b[0]-a[0], b[1]-a[1]
        k = d/hypot(x, y)
        lines.append((a[0]+y*k, a[1]-x*k, x, y))
    result = []
    for (x, y, u, v), (p, q, r, s) in zip(lines[-1:]+lines[:-1], lines):
        t = ((p-x)*s-(q-y)*r)/(u*s-v*r)
        result.append((x+u*t, y+v*t))
    return result


CUT = push(ROOF, [.25, .25, .3, .3, .3, .1, .25, .25, .25])

PLACE = dict(name="72–76 Clarendon Street", at=[-71.0736, 42.34683], angle=0,
             group="building", order=70, detail=62,
             view=[1.5, 7, 9.5, 19.85, 50, 178],
             buildingCut=convex_parts(CUT))

RED = brick("96483a")
DEEP = "6f3830"
REAR = brick("8d5145")
STONE = "c6b38f"
COPING = "75695a"
SLATE = shingle("5d6871")
ROSE = shingle("9c5a51")
FRAME = "2e4640"
DARK = glass("34454c")
LAMP = warm("56524a")
IRON = metal("2b3032")
ROOFING = "50565a"

EAVE, CURB, BASE = 16.9, 21.11, -1.2
# Sill, height and head: 2 arched with stone blocks, 1 flat stone lintel.
FLOORS = ((4.2, 2.75, 2), (8.6, 2.65, 2), (12.95, 2.35, 1))


def occupied(*key):
    n = 17
    for k in key:
        n = (n*1103+int(k*7)*7919+4139) % 65521
        n = (n*n+n//97) % 65521
    return n % 100 < 27


def ribbon(m, path, z, h, d, tint):
    """A stone or brick course following the street front, bays included."""
    normals = []
    for a, b in zip(path, path[1:]):
        x, y = b[0]-a[0], b[1]-a[1]
        r = hypot(x, y)
        normals.append((y/r, -x/r))
    rim = []
    for i, p in enumerate(path):
        u, v = normals[max(i-1, 0)], normals[min(i, len(normals)-1)]
        k = d/(1+u[0]*v[0]+u[1]*v[1])
        rim.append((p[0]+(u[0]+v[0])*k, p[1]+(u[1]+v[1])*k))
    for i in range(len(path)-1):
        a, b, c, e = path[i], path[i+1], rim[i], rim[i+1]
        m.quad((*c, z), (*e, z), (*e, z+h), (*c, z+h), tint)
        m.quad((*c, z+h), (*e, z+h), (*b, z+h), (*a, z+h), tint)
        m.quad((*a, z), (*b, z), (*e, z), (*c, z), tint)


def opening(w, s, z, width, h, head, on):
    pane = LAMP if on else DARK
    if not w.model.detail:
        w.panel(s, z, width, h, pane, .05)
        return
    w.panel(s, z, width+.2, h, FRAME, .04)
    w.panel(s, z+.1, width, h-.2, pane, .07)
    w.panel(s, z+h*.5, width, .1, FRAME, .12)
    if head == 2:
        # Shallow brick arch with a keystone and two stone springers.
        w.panel(s, z+h, width+.2, .13, FRAME, .04)
        w.panel(s, z+h+.13, width+.5, .3, DEEP, .04)
        w.box(s, z+h+.05, .27, .2, .55, STONE)
        for side in (-1, 1):
            w.box(s+side*(width/2+.25), z+h-.28, .24, .18, .5, STONE)
    elif head == 1:
        w.box(s, z+h, width+.6, .18, .34, STONE)


def slab(w, profile, s0, s1, tint, cap=None):
    """Sweep an (out, z) outline along a wall."""
    left = [w.pt(s0, z, o) for o, z in profile]
    right = [w.pt(s1, z, o) for o, z in profile]
    for i in range(len(profile)):
        j = (i+1) % len(profile)
        w.model.quad(left[i], right[i], right[j], left[j], cap or tint)
    for i in range(1, len(profile)-1):
        w.model.tri(left[0], left[i], left[i+1], tint)
        w.model.tri(right[0], right[i+1], right[i], tint)


def shopfront(w, s, width, on):
    """Tall basement window under a dark timber lintel."""
    w.panel(s, .45, width+.24, 2.2, FRAME, .05)
    n = max(1, round(width/1.05))
    for i in range(n):
        w.panel(s+width*((i+.5)/n-.5), .6, width/n-.12, 1.9, LAMP if on else DARK, .075)
    if w.model.detail:
        w.box(s, 2.62, width+.5, .3, .28, FRAME)
        w.panel(s, 1.85, width, .1, FRAME, .13)


def gable(m, w, s, width, out, back):
    """Brick gable in front of the mansard, stone coping and a small light."""
    z0, z1, peak = EAVE, EAVE+.45, 20.65
    def p(ds, z, o): return w.pt(s+ds, z, o)
    h = width/2
    front = [p(-h, z0, out), p(h, z0, out), p(h, z1, out), p(0, peak, out), p(-h, z1, out)]
    for i in range(1, 4):
        m.tri(front[0], front[i], front[i+1], RED)
    for side in (-1, 1):
        a, b, c, d = p(side*h, z0, out), p(side*h, z0, back), p(side*h, z1, back), p(side*h, z1, out)
        roof = [p(side*(h+.12), z1-.08, out+.04), p(side*(h+.12), z1-.08, back),
                p(0, peak+.08, back), p(0, peak+.08, out+.04)]
        if side < 0:
            m.quad(b, a, d, c, RED)
            m.quad(*roof[::-1], SLATE)
        else:
            m.quad(a, b, c, d, RED)
            m.quad(*roof, SLATE)
        m.beam(p(side*(h+.08), z1, out), p(0, peak+.08, out), .19, COPING, 4)
        if m.detail:
            m.box(*w.xy(s+side*(h+.02), out), z1-.35, .42, .42, .7, COPING, w.angle)
    upper = m.wall(w.xy(s-h, out), w.xy(s+h, out))
    opening(upper, h, 17.35, .82, 1.6, 1, occupied(s, 4))
    if m.detail:
        m.box(*w.xy(s, out), peak, .13, .13, .75, IRON, w.angle)
        m.box(*w.xy(s, out), peak+.36, .5, .13, .13, IRON, w.angle)


def dormer(m, w, s, width=1.4):
    """Stone-headed light with a steep slate cap set into the mansard."""
    def ring(a, front, back):
        return [w.xy(s-a, front), w.xy(s+a, front), w.xy(s+a, back), w.xy(s-a, back)]
    h = width/2
    m.prism(ring(h, .02, -.9), EAVE, 19.25, RED, cap=False)
    m.prism(ring(h+.16, .16, -.9), 19.25, 20.35, SLATE, roof=ring(.18, -.55, -.9))
    face = m.wall(w.xy(s-h, .02), w.xy(s+h, .02))
    opening(face, h, 17.2, width-.56, 1.65, 0, occupied(s, 5))
    if m.detail:
        face.box(h, 18.88, width+.16, .22, .34, STONE)


def street(m, w, bays, project):
    """Break a straight front around its projecting bays."""
    path = [w.a]
    for s, width in bays:
        path += [w.xy(s-width/2), w.xy(s-width/2, project),
                 w.xy(s+width/2, project), w.xy(s+width/2)]
    return path+[w.b]


def rooms(m, a, b, windows, tag, shop=None):
    w = m.wall(a, b)
    for f, (z, h, head) in enumerate(FLOORS):
        for i, (s, width) in enumerate(windows):
            opening(w, s, z, width, h, head, occupied(tag, f*3, i))
    if shop:
        shopfront(w, *shop)


def porch(m, w, s):
    """Pointed stone doorway under a small gable, with a flight to the walk."""
    depth, floor = 1.15, 3.1
    w.box(s, BASE, 3.1, depth, floor-BASE, STONE, depth/2)
    w.panel(s, floor, 1.55, 2.75, "2a2b29", .07)
    m.tri(w.pt(s-.775, floor+2.75, .07), w.pt(s+.775, floor+2.75, .07),
           w.pt(s, floor+3.75, .07), "2a2b29")
    for side in (-1, 1):
        w.box(s+side*1.23, floor, .42, .42, 2.45, STONE, depth-.24)
        if m.detail:
            w.box(s+side*1.23, floor+2.2, .6, .6, .25, ashlar("b7a27e"), depth-.24)
        # The front spandrel leaves a pointed opening between two solid halves.
        tip, foot, eave = (s, floor+3.75), (s+side*1.02, floor+2.45), (s+side*1.55, floor+2.45)
        top, shoulder = (s, floor+5.05), (s+side*1.55, floor+3.1)
        mid = (s+side*.72, floor+3.2)
        shape = [foot, eave, shoulder, top, tip, mid]
        pts = [w.pt(x, z, depth) for x, z in shape]
        for i, j, k in ((0, 1, 2), (0, 2, 5), (5, 2, 3), (5, 3, 4)):
            tri = (pts[i], pts[j], pts[k])
            m.tri(*(tri if side > 0 else tri[::-1]), STONE)
        a, b = w.pt(*eave, 0), w.pt(*eave, depth)
        c, d = w.pt(*shoulder, depth), w.pt(*shoulder, 0)
        m.quad(*((b, a, d, c) if side > 0 else (a, b, c, d)), STONE)
        r = [w.pt(s+side*1.72, floor+2.98, depth+.1), w.pt(s+side*1.72, floor+2.98, 0),
             w.pt(s, floor+5.15, 0), w.pt(s, floor+5.15, depth+.1)]
        m.quad(*(r if side > 0 else r[::-1]), "8b8769")
    n = 11 if m.detail else 3
    run, drop = 2.6, floor-.12
    for j in range(n):
        w.box(s, BASE, 2.2, run/n, floor-drop*(j+.5)/n-BASE, "b3a78f", depth+run*(j+.5)/n)
    if m.detail:
        for side in (-1.08, 1.08):
            hi, lo = w.pt(s+side, floor+.95, depth), w.pt(s+side, 1.05, depth+run)
            m.beam(hi, lo, .045, IRON, 4)
            for t in (0, .33, .67, 1):
                p = along(hi, lo, t)
                m.beam(p, (p[0], p[1], p[2]-.95), .032, IRON, 4)
        m.light(*w.pt(s, floor+2.5, .7), 4.2, "ffc98a")


def rear(m, a, b, count, tag):
    w = m.wall(a, b)
    for f in range(5):
        for i in range(count):
            s = w.length*(i+.5)/count
            z = (.9, 4.3, 8.6, 12.9, 17.2)[f]
            on = occupied(tag, f*5, i*2)
            if m.detail:
                w.panel(s, z-.1, 1.2, 2.05, STONE, .04)
            w.panel(s, z, 1, 1.85, LAMP if on else DARK, .06)


def build(m):
    eaves = push(ROOF, [0, 0, .5, .6, .9, .1, 0, 0, 0])
    curb = push(ROOF, [0, 0, 0, 0, 0, .1, 0, 0, 0])
    east, corner, west = (m.wall(eaves[i], eaves[i+1]) for i in (2, 3, 4))
    eb = [(3.3, 4.7), (east.length-5.1, 4.7)]
    wb = [(7.5, 4.9), (17.7, 4.7)]
    p_east, p_west = street(m, east, eb, .42), street(m, west, wb, .8)
    front = p_east+p_west

    # One continuous street wall up to the eave. Rear walls rise to the roof.
    for a, b in zip(front, front[1:]):
        m.quad((*a, BASE), (*b, BASE), (*b, EAVE), (*a, EAVE), RED)
    back = curb[5:]+curb[:2]
    # The party and south walls also close the small ends of the mansard.
    for i, (a, b) in enumerate(zip(back, back[1:]+[curb[2]])):
        lower = [eaves[5] if i == 0 else a, eaves[2] if b == curb[2] else b]
        m.quad((*lower[0], BASE), (*lower[1], BASE), (*lower[1], EAVE), (*lower[0], EAVE), REAR)
        m.quad((*lower[0], EAVE), (*lower[1], EAVE), (*b, CURB), (*a, CURB), REAR)
    m.cap(curb, CURB, ROOFING)

    # Alternate grey and rose courses on the steep street slopes.
    levels = [(0, SLATE), (.17, ROSE), (.29, SLATE), (.48, ROSE), (.6, SLATE),
              (.75, ROSE), (.85, SLATE), (1, None)]
    for i in (2, 3, 4):
        for (t, paint), (u, _) in zip(levels, levels[1:]):
            q = [(*eaves[i], EAVE), (*eaves[i+1], EAVE), (*curb[i+1], CURB), (*curb[i], CURB)]
            m.quad(along(q[0], q[3], t), along(q[1], q[2], t),
                   along(q[1], q[2], u), along(q[0], q[3], u), paint)
    ribbon(m, curb[2:6], CURB-.1, .3, .16, metal("4d565b"))
    # Stand the parapet just above the membrane without a coplanar cap.
    for a, b in zip(back, back[1:]):
        w = m.wall(a, b)
        w.box(w.length/2, CURB, w.length, .3, .22, "8a8f8d", -.15)

    # Stone and dark brick courses tie the bays together.
    ribbon(m, front, 3.15, .26, .13, STONE)
    ribbon(m, front, 7.95+.4, .24, .11, STONE)
    ribbon(m, front, 12.68, .24, .11, STONE)
    ribbon(m, front, EAVE-.18, .3, .3, IRON)
    if m.detail:
        ribbon(m, front, BASE, 1.55, .1, "5b4a43")
        for z in (6.35, 10.75, 14.85):
            ribbon(m, front, z, .17, .045, STONE)
        for z in (4.9, 9.35, 13.5):
            ribbon(m, front, z, .13, .035, DEEP)
        for a, b in zip(front, front[1:]):
            w = m.wall(a, b)
            n = int(w.length/.52)
            for i in range(n):
                s = w.length*(i+.5)/n
                w.box(s, 15.98, .25, .26, .74, DEEP, .06)

    # Columbus Avenue follows the photograph, from the corner to no. 286.
    c = p_west
    rooms(m, c[0], c[1], [(1.65, .95), (3.75, .95)], 1, (2.7, 3.1, True))
    rooms(m, c[2], c[3], [(1.45, .98), (3.45, .98)], 2, (2.45, 3, False))
    rooms(m, c[4], c[5], [(1.15, .92), (4.2, .92)], 3)
    rooms(m, c[6], c[7], [(1.4, .98), (3.3, .98)], 4, (2.35, 2.9, False))
    end = m.wall(c[8], c[9])
    rooms(m, c[8], c[9], [(1.4, .95)], 5, (1.45, 1.7, False))
    porch(m, west, 12.72)
    # The clipped corner carries one broad window above an entrance.
    rooms(m, corner.a, corner.b, [(corner.length/2, 1.15)], 6)
    corner.panel(corner.length/2, .15, 1.45, 2.65, STONE, .05)
    corner.panel(corner.length/2, .15, 1.05, 2.3, FRAME, .08)

    # Clarendon Street repeats the same order. Its rhythm is an estimate.
    c = p_east
    rooms(m, c[2], c[3], [(1.4, .98), (3.3, .98)], 7, (2.35, 2.9, False))
    middle = m.wall(c[4], c[5])
    n, bay = 5, middle.length/5
    rooms(m, c[4], c[5], [(bay*(i+.5)+d, .92) for i in range(n) for d in (-.85, .85)], 8)
    for i in range(n):
        if i == 2:
            middle.panel(bay*2.5, .15, 2, 2.75, STONE, .05)
            middle.panel(bay*2.5, .15, 1.45, 2.35, FRAME, .08)
        else:
            shopfront(middle, bay*(i+.5), 2.4, i == 3)
    rooms(m, c[6], c[7], [(1.4, .98), (3.3, .98)], 9, (2.35, 2.9, True))
    rooms(m, c[8], c[9], [(c_len(c[8], c[9])/2, .92)], 10, (c_len(c[8], c[9])/2, 1.5, False))

    # Narrow side lights on the deeper Columbus bays.
    if m.detail:
        for i, tag in ((1, 11), (5, 12)):
            w = m.wall(p_west[i], p_west[i+1])
            for z, h, _ in FLOORS:
                w.panel(.42, z, .5, h, FRAME, .05)
                w.panel(.42, z+.1, .36, h-.2, DARK, .07)

    for s, width in eb:
        gable(m, east, s, width, .42, -.45)
    for s, width in wb:
        gable(m, west, s, width, .8, -.8)
    for i in range(n):
        dormer(m, east, eb[0][0]+eb[0][1]/2+bay*(i+.5))
    for s in (2.7, 12.6, 21.7):
        dormer(m, west, s)
    dormer(m, corner, corner.length/2, 1.3)

    # Yard and light well windows are placed by estimate.
    rear(m, back[1], back[2], 3, 21)
    rear(m, back[3], back[4], 2, 22)
    rear(m, back[4], back[5], 4, 23)

    # A raised brick parapet joins four long, pale-capped stacks on the south
    # wall. One small stack stands where the light well meets the stair.
    south = m.wall(curb[1], curb[2])
    south.box(south.length/2, CURB, south.length-.1, .42, 1, REAR, -.24, "8a8f8d")
    for t in (.13, .38, .63, .87):
        south.box(south.length*t, CURB, 2.3, .66, 1.55, REAR, -.38)
        south.box(south.length*t, CURB+1.55, 2.44, .8, .14, "d0cabd", -.38)
    m.box(.5, .95, CURB, .62, .62, 1.25, REAR, .76, "d0cabd")
    party = m.wall(curb[5], curb[6])
    party.box(.45, EAVE-.5, 1.3, .42, CURB+.7-EAVE, REAR, -.24)

    m.prism(STAIR, CURB, 23.64, REAR, cap="666b6c")
    if m.detail:
        w = m.wall(STAIR[3], STAIR[0])
        w.panel(w.length/2, CURB+.05, .95, 2, FRAME)
        m.box(1.2, 6.6, CURB, 1.5, 2, .5, "d2d5d1", .75)
        m.box(8.2, -6.6, CURB, 1, 1, .4, "c9cfcf", .4)
        m.box(8.2, -6.6, CURB+.4, .72, .72, .06, DARK, .4)
        for x, y in ((-.7, 9.7), (3.1, 9.4), (3.7, 7.4), (-3.7, 1.5), (4.9, 3.6), (6.7, -.7),
                     (8.7, 1), (10.7, -5.8), (12, -7)):
            m.column(x, y, CURB, .17, .42, "a9afae", 6)
            m.column(x, y, CURB+.42, .31, .2, "ccd0cd", 6, .14)
        # Low iron fence at the areaway, with a gap for the stair.
        line = m.wall(west.xy(.2, 1.75), west.xy(west.length-.2, 1.75))
        for s0, s1 in ((0, 11.15), (13.9, line.length)):
            for z in (.25, 1.05):
                m.beam(line.pt(s0, z), line.pt(s1, z), .03, IRON, 4)
            k = round((s1-s0)/.75)
            for i in range(k+1):
                s = s0+(s1-s0)*i/k
                m.beam(line.pt(s, -.25), line.pt(s, 1.2), .024, IRON, 3)
        # Iron landings on the last bay beside no. 286.
        for z in (8.1, 12.5, 16.95):
            end.box(1.75, z, 2.7, .95, .1, IRON, .52)
            for zz in (.5, .95):
                m.beam(end.pt(.4, z+zz, .98), end.pt(3.1, z+zz, .98), .026, IRON, 3)
            for s in (.4, 1.3, 2.2, 3.1):
                m.beam(end.pt(s, z, .98), end.pt(s, z+.98, .98), .026, IRON, 3)
        for z0, z1 in ((8.2, 12.5), (12.6, 16.95)):
            for d in (.55, .95):
                m.beam(end.pt(.6, z0, d), end.pt(2.9, z1, d), .04, IRON, 3)


def c_len(a, b):
    return hypot(b[0]-a[0], b[1]-a[1])
