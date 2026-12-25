"""Bapst Library, a Collegiate Gothic hall with a tower at its north end.

Local +y runs along the hall toward Commonwealth Avenue. The origin is on the
hall's axis. Heights are above the lawn on the Linden Lane side.
"""
from math import acos, cos, pi, sin, tau
from art import ashlar, circle, glass, metal, rectangle, shingle, warm

PLACE = dict(name="Bapst Library", group="civic", at=[-71.17137028, 42.33670042],
             angle=14.3, view=[-2, 1, 12, 18.75, 59, 212], detail=80,
             anchor=[9.65, 21.75, 38],
             # Only the surveyed library's own reference point lies in this ring.
             replace=[[(-10, -27), (5, -35), (10, -27), (10, 27), (-10, 27)]],
             # Furniture and misread treetops inside the footprint only.
             clear=[[0, -21.4, 32, 12.4], [.2, -32, 11.4, 9.6], [-.2, 0, 22, 32],
                    [-11, 21.5, 31, 13], [9.65, 21.75, 13.6, 13.6], [9.4, 31.5, 7.5, 8]])

STONE = ashlar("ab9c81")
LIME = "ddd2b9"
SHADOW = "b9ac91"
SLATE = shingle("a2a37f")
MEMBRANE = "565c62"
COPPER = metal("6d7c70")
DARK = glass("39444f")
LEAD = glass("475461")
OAK = "4a352b"
STEP = "cfc7b6"
BASE = -1.3


def pane(floor, bay):
    """A few steady reading rooms, identical at both levels of detail."""
    return warm("6a5a45") if (bay*7+floor*5) % 11 in (0, 4) else DARK if bay % 2 else LEAD


def pointed(w, s, z, width, h, paint, out, n=3):
    """Two-centred arch, drawn as a fan above its springing."""
    if not w.model.detail:
        n = 2
    r = width*.5
    long = r*1.4
    turn = acos((long-r)/long)
    rise = long*sin(turn)
    spring = z+h-rise
    w.panel(s, z, width, h-rise, paint, out)
    curve = [(long*cos(turn*i/n)-long+r, long*sin(turn*i/n)) for i in range(n+1)]
    pts = curve + [(-x, y) for x, y in curve[-2::-1]]
    for (x, y), (u, v) in zip(pts, pts[1:]):
        w.model.tri(w.pt(s, spring, out), w.pt(s+x, spring+y, out),
                    w.pt(s+u, spring+v, out), paint)


def tall(w, s, z, width, h, paint, lights=2):
    """Square-headed Gothic window with cusped lights and a transom."""
    if w.model.detail:
        w.panel(s, z-.22, width+.62, h+.5, LIME, .045)
    w.panel(s, z, width, h, paint, .09)
    if not w.model.detail:
        return
    step = width/lights
    for i in range(lights):
        a = s-width/2+step*i
        for side in (0, 1):
            x = a+step*side
            t, q, p = (w.pt(x, z+h, .12), w.pt(x, z+h-step*.62, .12),
                       w.pt(a+step/2, z+h, .12))
            w.model.tri(*((t, q, p) if side == 0 else (t, p, q)), LIME)
        if i:
            w.panel(a, z, .15, h, LIME, .125)
    w.panel(s, z+h*.5, width, .16, LIME, .13)
    w.box(s, z-.32, width+.8, .34, .2, LIME, .12)


def low(w, s, z, width, h, paint, lights=3):
    """Broad pointed window of the lower reading rooms."""
    if w.model.detail:
        pointed(w, s, z-.2, width+.75, h+.55, LIME, .045)
    pointed(w, s, z, width, h, paint, .09)
    if w.model.detail:
        for i in range(1, lights):
            w.panel(s+width*(i/lights-.5), z, .13, h*.74, LIME, .125)
        w.panel(s, z+h*.6, width, .12, LIME, .13)


def cellar(w, s, z=.35, width=1.5):
    if w.model.detail:
        w.panel(s, z-.12, width+.35, 1.2, LIME, .045)
        w.panel(s, z, width, .95, DARK, .09)
        w.panel(s, z, .12, .95, LIME, .125)


def bands(w, heights, a=0, b=None):
    b = w.length if b is None else b
    # The plinth course is too fine to read from a distance.
    for z in heights if w.model.detail else heights[1:]:
        w.box((a+b)/2, z, b-a, .3, .24, LIME, .04)


def buttress(w, s, stages, width=1.05):
    """Stages run (depth, top). Weathered limestone caps slope to the wall."""
    z = BASE
    for i, (depth, top) in enumerate(stages):
        back = stages[i+1][0] if i+1 < len(stages) else 0
        half = width/2
        def p(x, d, h):
            return w.pt(s+x, h, d)
        m = w.model
        m.quad(p(-half, depth, z), p(half, depth, z), p(half, depth, top), p(-half, depth, top), STONE)
        lift = top+(depth-back)*1.25
        for x in (-half, half):
            ring = [p(x, 0, z), p(x, depth, z), p(x, depth, top), p(x, back, lift), p(x, 0, lift)]
            if x > 0:
                ring.reverse()
            for j in range(1, 4):
                m.tri(ring[0], ring[j], ring[j+1], STONE)
        m.quad(p(-half, depth, top), p(half, depth, top), p(half, back, lift), p(-half, back, lift), LIME)
        if m.detail:
            for x in (-half+.13, half-.13):
                w.panel(s+x, z, .26, top-z, LIME, depth+.03)
        z = top


BAY = [(1.45, 6.3), (.95, 11), (.45, 14.3)]


def gable(w, eave, peak, at=.5, raised=.62, thick=.55):
    """End wall carried above its roof, with a sloping limestone coping."""
    m = w.model
    s = w.length*at
    e, p = eave+raised, peak+raised
    a, b, c = w.pt(0, eave, 0), w.pt(w.length, eave, 0), w.pt(s, p, 0)
    a2, b2 = w.pt(0, e, 0), w.pt(w.length, e, 0)
    m.tri(a, b, b2, STONE)
    m.tri(a, b2, a2, STONE)
    m.tri(a2, b2, c, STONE)
    ia, ib, ic = (w.pt(x, z, -thick) for x, z in ((0, e), (w.length, e), (s, p)))
    m.tri(ia, ic, ib, STONE)
    for x, y, u, v in ((c, a2, ia, ic), (b2, c, ic, ib)):
        m.quad(x, y, u, v, LIME)
    for x in (.28, w.length-.28):
        w.box(x, eave-.35, .62, .8, 1.35, LIME, -.12)
    if m.detail:
        m.beam(w.pt(0, e, .06), w.pt(s, p, .06), .13, LIME, 4)
        m.beam(w.pt(w.length, e, .06), w.pt(s, p, .06), .13, LIME, 4)


def pinnacle(m, x, y, z, shoulder, top, r):
    """Square shaft and crocketed spire."""
    m.column(x, y, z, r, shoulder-z, LIME, 4, phase=pi/4)
    m.column(x, y, shoulder, r*1.18, top-shoulder-.25, LIME, 4, .05, phase=pi/4)
    if m.detail:
        for t in (.12, .32, .52, .7):
            q = r*1.18*(1-t)+.13
            m.box(x, y, shoulder+(top-shoulder)*t, q*1.9, q*1.9, .17, LIME, pi/4)
        m.box(x, y, top-.45, .42, .13, .14, LIME)
        m.box(x, y, top-.62, .1, .1, .62, LIME)


def stairs(m, x, y, width, rise, count, sign, tread=.36):
    """A landing edge at y, with steps descending along sign * y."""
    for i in range(count):
        depth = tread*(count-i)
        m.box(x, y+sign*depth/2, BASE, width+.36*(count-i-1), depth,
              rise*(i+1)/count-BASE, STEP, bottom=False)


def portal(m, w, s, z, width, h, paint=OAK):
    """Deep limestone arch around plain doors. The carving is left out."""
    pointed(w, s, z, width+1.5, h+.95, SHADOW, .05, 5)
    pointed(w, s, z, width+.9, h+.6, LIME, .1, 5)
    pointed(w, s, z, width+.35, h+.25, SHADOW, .15, 5)
    w.panel(s, z, width, h*.62, paint, .2)
    if m.detail:
        w.panel(s, z, .08, h*.62, "2c211c", .23)
        w.box(s, z+h*.62, width+.3, .16, .2, LIME, .22)
        for side in (-.25, .25):
            w.panel(s+side*width, z+h*.36, width*.2, .55, DARK, .23)


def crest(w, z, count, h=.55, out=-.16):
    """Regular battlements along one parapet."""
    step = w.length/count
    for i in range(count):
        w.box(step*(i+.5), z, step*.56, .32, h, LIME, out)


def hall(m):
    x0, x1, a, b = -10.8, 10.4, -21.4, 21.45
    m.quad((x1, a, 16.75), (x1, b, 16.75), (6.8, b, 21.75), (6.8, a, 21.75), SLATE)
    m.quad((x0, b, 16.75), (x0, a, 16.75), (-7.1, a, 21.75), (-7.1, b, 21.75), SLATE)
    m.cap([(-7.1, a), (6.8, a), (6.8, b), (-7.1, b)], 21.75, MEMBRANE)
    m.box(-.4, 17.4, 21.4, 3.5, 2.6, 2.0, "8b8f8c", top=MEMBRANE, bottom=False)
    # Side walls. The six buttress lines follow the survey returns.
    piers = [-11.85, -7.1, -2.4, 2.35, 7.05, 11.75]
    for side, p, q in ((0, (x1, -15.45), (x1, 16.2)), (1, (x0, 15.55), (x0, -15.45))):
        w = m.wall(p, q)
        m.quad(w.pt(0, BASE, 0), w.pt(w.length, BASE, 0), w.pt(w.length, 16.8, 0), w.pt(0, 16.8, 0), STONE)
        bands(w, (2.0, 7.0, 16.45))
        at = (lambda y: y-p[1]) if side == 0 else (lambda y: p[1]-y)
        for i, y in enumerate(piers):
            if side and y > 9:
                continue
            buttress(w, at(y), BAY)
        ends = [-15.45] + piers + [15.6]
        for i, (c, d) in enumerate(zip(ends, ends[1:])):
            if side and d > 9:
                continue
            s = at((c+d)/2)
            tall(w, s, 8.5, 2.1, 6.7, pane(2, i+side*4))
            low(w, s, 3, 2.35, 3.05, pane(1, i+side*3))
            cellar(w, s)


def front(m):
    """South cross range, central pavilion and main entrance."""
    x0, x1, y0, y1, mid = -15.7, 15.8, -27.3, -15.45, -21.4
    m.quad((x0, y0, 15.05), (x1, y0, 15.05), (x1, mid, 21.9), (x0, mid, 21.9), SLATE)
    m.quad((x1, y1, 15.05), (x0, y1, 15.05), (x0, mid, 21.9), (x1, mid, 21.9), SLATE)
    left, right, tip, ridge = -5.2, 5.7, -35.3, .25
    m.quad((right, tip, 15.05), (right, mid, 15.05), (ridge, mid, 21.75), (ridge, tip, 21.75), SLATE)
    m.quad((left, mid, 15.05), (left, tip, 15.05), (ridge, tip, 21.75), (ridge, mid, 21.75), SLATE)
    if m.detail:
        m.box(0, mid, 21.8, 31, .34, .24, SHADOW, bottom=False)
        m.box(ridge, -28.4, 21.65, .34, 13, .24, SHADOW, bottom=False)

    def face(p, q):
        w = m.wall(p, q)
        m.quad(w.pt(0, BASE, 0), w.pt(w.length, BASE, 0), w.pt(w.length, 15.1, 0), w.pt(0, 15.1, 0), STONE)
        bands(w, (2.0, 6.95, 14.75))
        return w
    for k, (p, q) in enumerate((((x0, y0), (left, y0)), ((right, y0), (x1, y0)))):
        w = face(p, q)
        buttress(w, w.length*.5, [(.95, 6.4), (.6, 13.4)], .95)
        buttress(w, .55 if k == 0 else w.length-.55, [(1.0, 6.4), (.6, 13.6)], 1.0)
        for i, t in enumerate((.29, .74) if k == 0 else (.26, .71)):
            s = w.length*t
            tall(w, s, 8.2, 1.65, 5.9, pane(2, 2*k+i+2))
            low(w, s, 2.95, 1.8, 2.7, pane(1, 2*k+i+5), 2)
            cellar(w, s, width=1.3)
    for k, (p, q) in enumerate((((x1, y0), (x1, y1)), ((x0, y1), (x0, y0)))):
        w = face(p, q)
        gable(w, 15.1, 21.9)
        for s in (.6, w.length-.6):
            buttress(w, s, [(1.1, 6.4), (.65, 14)], 1.05)
        for t in ((.27, .73) if k == 0 else (.5,)):
            tall(w, w.length*t, 8.2, 1.5 if k == 0 else 3, 5.9, pane(2, k+8), 2 if k == 0 else 3)
            low(w, w.length*t, 2.95, 1.8, 2.8, pane(1, k+6), 2)
        if k:
            for t in (.18, .82):
                buttress(w, w.length*t+(.9 if t < .5 else -.9), [(.8, 7), (.5, 13)], .8)
    # The east gable carries the large chimney.
    m.box(14.75, -21.25, 12.9, 2.5, 3.3, 10.75, STONE, bottom=True)
    m.box(14.75, -21.25, 23.65, 2.85, 3.65, .45, LIME)
    if m.detail:
        for y in (-22.1, -20.4):
            m.box(14.75, y, 24.1, 1.2, .8, .3, "7d6f5f", bottom=False)
    w = m.wall((x1, y0), (x1, y1))
    w.box(6.05, BASE, 3.3, .85, 14.4, STONE, .4, top=LIME)
    for k, (p, q) in enumerate((((x1, y1), (10.4, y1)), ((-10.8, y1), (x0, y1)))):
        w = face(p, q)
        tall(w, w.length*.5, 8.2, 1.6, 5.9, pane(2, 9+k))
        low(w, w.length*.5, 2.95, 1.8, 2.7, pane(1, 3+k), 2)
    # Pavilion sides, each reached by its own path.
    for k, (p, q) in enumerate((((left, y0), (left, tip)), ((right, tip), (right, y0)))):
        w = face(p, q)
        s = w.length*.5
        tall(w, s, 8.2, 1.7, 5.9, pane(2, 6+k))
        portal(m, w, s, .75, 1.5, 3.7)
        w.box(s, BASE, 3.2, 1.4, .75-BASE, STEP, .7)
        buttress(w, .55 if k else w.length-.55, [(1.0, 6.4), (.6, 13.6)], 1.0)
    w = face((left, tip), (right, tip))
    gable(w, 15.1, 21.75)
    s = w.length/2+.1
    for t in (.55, w.length-.55):
        buttress(w, t, [(1.0, 6.4), (.6, 13.6)], 1.0)
    # A single great window is framed as one piece with the entrance.
    w.box(s, 7.1, 5.3, .5, 7.95, LIME, .2)
    outer = m.wall(w.xy(0, .46), w.xy(w.length, .46))
    tall(outer, s, 8, 3.9, 6.3, warm("6a5a45"), 4)
    w.box(s, 15.05, 5.9, .75, .32, LIME, .3)
    w.panel(s, 17.1, .62, 1.9, LIME, .05)
    w.panel(s, 17.3, .32, 1.5, DARK, .09)
    if m.detail:
        w.box(s, 16.4, 6.9, .26, .2, LIME, .05)
        for side in (-1, 1):
            pinnacle(m, *w.xy(s+side*2.85, .5), 7.1, 14.8, 16.2, .24)
    w.box(s, BASE, 7.2, 1.35, 7.9, LIME, .67)
    entry = m.wall(w.xy(s-3.6, 1.36), w.xy(s+3.6, 1.36))
    portal(m, entry, 3.6, 1.1, 2.6, 4.7)
    crest(entry, 6.6, 9 if m.detail else 5)
    for t in (.4, 1.75, 5.45, 6.8):
        entry.box(t, BASE, .55, .55, 7.6 if t in (.4, 6.8) else 7.1, LIME, .14)
        if m.detail:
            m.column(*entry.xy(t, .14), 5.8 if t in (1.75, 5.45) else 6.3, .37, 1.2, LIME, 4, .04, phase=pi/4)
    if m.detail:
        for t in (1.08, 6.12):
            pointed(entry, t, 3.1, .5, 2.4, SHADOW, .04)
    m.box(.35, -38.05, BASE, 8.2, 2.8, 1.1-BASE, STEP, bottom=False)
    stairs(m, .35, -39.45, 6.4, 1.1, 5, -1)
    for side in (-1, 1):
        m.box(.35+side*3.75, -39.9, BASE, .7, 2.4, 1.45-BASE, LIME, bottom=False)


def north_range(m):
    x0, x1, s0, n1 = -25.9, 4.3, 15.55, 27.45
    mid = 21.45
    m.quad((x0, s0, 16.9), (x1, s0, 16.9), (x1, mid, 23.8), (x0, mid, 23.8), SLATE)
    m.quad((x1, n1, 16.9), (x0, n1, 16.9), (x0, mid, 23.8), (x1, mid, 23.8), SLATE)
    if m.detail:
        m.box(-10.8, mid, 23.7, 30, .34, .24, SHADOW, bottom=False)
    m.box(-5.95, 21.7, 21.3, 2.0, 2.4, 4.25, STONE, bottom=False)
    m.box(-5.95, 21.7, 25.55, 2.3, 2.7, .4, LIME)

    def face(p, q, top=16.95):
        w = m.wall(p, q)
        m.quad(w.pt(0, BASE, 0), w.pt(w.length, BASE, 0), w.pt(w.length, top, 0), w.pt(0, top, 0), STONE)
        bands(w, (2.0, 7.0, top-.35))
        return w
    w = face((x1, n1), (x0, n1))
    piers = [-6.4, -11.1, -15.8, -20.5]
    for x in piers:
        buttress(w, x1-x, [(1.35, 6.4), (.95, 11.3), (.4, 14.6)])
    ends = piers+[-25.3]
    for i, (a, b) in enumerate(zip(ends, ends[1:])):
        s = x1-(a+b)/2
        tall(w, s, 8.4, 2.05, 6.6, pane(2, i+3))
        low(w, s, 3, 2.7, 3.2, pane(1, i+1))
        cellar(w, s)
    for i, x in enumerate((-3.6, 2.2)):
        low(w, x1-x, 3, 2.1 if i == 0 else 1.9, 3.0, pane(1, i+7), 2)
        cellar(w, x1-x, width=1.2)
        tall(w, x1-(-4.6 if i == 0 else 2.75), 8.4, 1.15, 6.4, DARK)
    # Oriel on its limestone corbel and central pier.
    bay = [(1.35, n1), (.55, 28.95), (-2.15, 28.95), (-2.95, n1)]
    root = [(-.3, n1), (-.45, 27.8), (-1.15, 27.8), (-1.3, n1)]
    m.prism(root, 5.5, 7.3, LIME, cap=False, roof=bay)
    m.prism(bay, 7.3, 16.05, LIME, cap=MEMBRANE)
    m.box(-.8, 27.75, BASE, 1.3, .7, 6.9, STONE, bottom=False)
    for k in range(3):
        u = m.wall(bay[k], bay[k+1])
        tall(u, u.length/2, 8.7, u.length*.72, 6.1, pane(2, 8), 2)
    # West end, with its shallow square bay and corner pinnacle.
    w = face((x0, n1), (x0, s0))
    gable(w, 16.95, 23.8)
    m.box(-27.1, 21.2, BASE, 2.5, 4.9, 16.2, STONE, top=MEMBRANE, bottom=False)
    for k, u in enumerate(m.walls(rectangle(-27.1, 21.2, 2.5, 4.9))):
        if k == 1:
            continue
        bands(u, (2, 7, 14.75))
        wide = 3.4 if k == 3 else 1.35
        tall(u, u.length/2, 8.4, wide, 5.8, pane(2, 11+k), 3 if k == 3 else 2)
        low(u, u.length/2, 3, 2.6 if k == 3 else 1.3, 2.9, pane(1, 9+k), 2)
    for s in (.6, w.length-.6):
        buttress(w, s, [(1.2, 6.4), (.7, 14.2)])
    m.box(-25.25, 25.95, 15, 1.4, 1.4, 8.7, LIME, bottom=True)
    pinnacle(m, -25.25, 25.95, 23.7, 24.6, 27.4, .5)
    w = face((x0, s0), (-17, s0))
    buttress(w, 5.9, [(.9, 6.8), (.5, 13.6)])
    for i, s in enumerate((3.1, 7.6)):
        tall(w, s, 8.4, 1.7, 6.4, pane(2, i+6))
        low(w, s, 3, 1.9, 2.9, pane(1, i+2), 2)
    # Flat stair turret in the west corner.
    ring = [(-17, s0), (-17, 12.7), (-14.6, 10.1), (-10.8, 10.1), (-10.8, s0)]
    m.cap(ring, 15.6, MEMBRANE)
    for k in range(3):
        u = m.wall(ring[k], ring[k+1])
        a, b = ring[k:k+2]
        m.quad((*a, BASE), (*b, BASE), (*b, 16.0), (*a, 16.0), STONE)
        u.box(u.length/2, 15.95, u.length+.1, .4, .55, LIME, -.14)
        bands(u, (2, 7, 15.1))
        for f, z in enumerate((3.2, 8.2, 12)):
            tall(u, u.length/2, z, 1.05, 2.2, pane(f, k+4))


def tower(m):
    x, y, w0, d0 = 9.65, 21.75, 10.9, 11.1
    ring = rectangle(x, y, w0, d0)
    m.prism(ring, BASE, 28.35, STONE, cap=MEMBRANE)
    for k, w in enumerate(m.walls(ring)):
        s = w.length/2
        north, east, inner = k == 2, k == 1, k in (0, 3)
        for z in (2.0, 7.0, 13.2, 18.1, 25.35, 28.05) if not inner else (25.35, 28.05):
            w.box(s, z, w.length+.12, .36, .3, LIME, .04)
        if inner:
            # Hall roofs cover the lower wall on these sides.
            if k == 0:
                for t in (-1.75, 1.75):
                    tall(w, s+t, 22.5, 1.7, 2.6, DARK)
        else:
            for i, t in enumerate((-1.75, 1.75)):
                tall(w, s+t, 19, 2.15, 5.7, warm("67553f") if k == 1 and i == 0 else DARK)
                if east:
                    tall(w, s+t, 8.3, 1.25, 4.1, DARK)
                    cellar(w, s+t)
                    if m.detail:
                        w.box(s+t, 14.8, .75, .55, 1.3, LIME, .2)
            if north:
                tall(w, s, 9.2, 2.6, 3.6, warm("6a5a45"), 3)
        # Quatrefoil frieze, simplified to rings.
        w.panel(s, 25.65, w.length-1.6, 2.4, LIME, .05)
        if m.detail:
            for i in range(6):
                t = s+(i-2.5)*1.42
                disc = [(t+.5*cos(tau*j/8), 26.85+.5*sin(tau*j/8)) for j in range(8)]
                hole = w.pt(t, 26.85, .09)
                for (a, b), (c, e) in zip(disc, disc[1:]+disc[:1]):
                    m.tri(hole, w.pt(a, b, .09), w.pt(c, e, .09), "887a62")
                w.panel(t, 26.77, .34, .16, LIME, .13)
        # Stepped battlements and the slim shaft on the centre line.
        w.box(s, 28.35, w.length, .5, 1.2, LIME, -.2)
        for i in range(6):
            t = s+(i-2.5)*1.55
            w.box(t, 29.55, .98, .42, 1.55, LIME, -.18)
            if m.detail:
                for slot in (-.2, .2):
                    w.panel(t+slot, 28.75, .16, 1.95, "8b7e67", .06)
        bottom = 14.2 if not inner else 24
        w.box(s, bottom, .42, .4, 30.6-bottom, LIME, .18)
        if m.detail:
            m.column(*w.xy(s, .18), bottom-.6, .05, .6, LIME, 4, .3, phase=pi/4)
        pinnacle(m, *w.xy(s, .1), 30.5, 31.1, 33.8, .29)
        # A pair of deep buttresses clasps each outside corner.
        for end in (0, 1):
            t = .75 if end == 0 else w.length-.75
            if k == 3 or (k == 0 and end == 0):
                w.box(t, 16.5, 1.3, .7, 11.3, STONE, .2, top=LIME)
            else:
                buttress(w, t, [(1.75, 5.7), (1.3, 17.6), (.8, 23.2), (.4, 27.8)], 1.3)
    for a, b in ((4.75, 26.8), (14.6, 26.85), (4.75, 17.0), (14.6, 17.0)):
        m.box(a, b, 28.3, 1.15, 1.15, 3.2, LIME, bottom=False)
        pinnacle(m, a, b, 31.4, 32.1, 36.4, .55)
        if m.detail:
            for dx in (-.68, .68):
                for dy in (-.68, .68):
                    m.column(a+dx, b+dy, 28.3, .19, 2.9, LIME, 4, phase=pi/4, cap=False)
                    m.column(a+dx, b+dy, 31.2, .22, 1.2, LIME, 4, .03, phase=pi/4)


def north_porch(m):
    """Limestone entrance below the tower, open toward the avenue."""
    x0, x1, y0, y1 = 6.0, 12.8, 27.3, 34.1
    m.cap([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], 8.2, MEMBRANE)
    ring = [(x1, y0), (x1, y1), (x0, y1), (x0, y0)]
    for k in range(3):
        w = m.wall(ring[k], ring[k+1])
        m.quad(w.pt(0, BASE, 0), w.pt(w.length, BASE, 0), w.pt(w.length, 8.1, 0),
               w.pt(0, 8.1, 0), LIME if k == 1 else STONE)
        w.box(w.length/2, 7.55, w.length+.1, .5, 1.1, LIME, -.12)
        bands(w, (2.0, 7.2))
        if k == 1:
            portal(m, w, w.length/2, 1.25, 2.5, 4.7)
            for t in (.35, 1.35, w.length-1.35, w.length-.35):
                w.box(t, BASE, .5, .7, 9.2, LIME, .15)
                m.column(*w.xy(t, .15), 7.9, .36, 1.05, LIME, 4, .05, phase=pi/4)
            if m.detail:
                for i in range(5):
                    w.box(w.length/2+(i-2)*.62, 6.6, .16, .22, 1.9, LIME, .12)
        else:
            for t in (-.95, .95):
                low(w, w.length/2+t, 3.3, .85, 2.3, pane(1, 4), 1)
            if m.detail:
                for i in range(9):
                    w.panel(.6+i*(w.length-1.2)/8, 7.75, .3, .55, SHADOW, .16)
    m.box(9.4, 35.05, BASE, 7.4, 1.9, 1.25-BASE, STEP, bottom=False)
    stairs(m, 9.4, 36, 6.2, 1.25, 6, 1)


def fleche(m):
    """Louvred ventilator riding on the crossing."""
    x, y, n = .05, -21.4, 8
    phase = pi/8
    m.column(x, y, 21.2, 1.28, 1.2, COPPER, n, phase=phase, cap=False)
    m.column(x, y, 22.4, 1.12, 3.15, COPPER, n, phase=phase, cap=False)
    m.column(x, y, 25.55, 1.45, .3, COPPER, n, phase=phase)
    m.column(x, y, 25.85, 1.38, .75, COPPER, n, .78, phase=phase, cap=False)
    m.column(x, y, 26.6, .78, .8, COPPER, n, .55, phase=phase, cap=False)
    m.column(x, y, 27.4, .55, .35, COPPER, n, .08, phase=phase, cap=False)
    m.column(x, y, 27.7, .06, 1.1, COPPER, 4)
    if m.detail:
        for w in m.walls(circle(x, y, 1.12, n, phase)):
            w.panel(w.length/2, 22.75, w.length*.66, 2.5, "36413f", .03)
            for i in range(4):
                w.panel(w.length/2, 23.1+i*.55, w.length*.66, .13, COPPER, .06)


def build(m):
    hall(m)
    front(m)
    north_range(m)
    tower(m)
    north_porch(m)
    fleche(m)
    if m.detail:
        for x, y in ((-2.2, -37.4), (2.9, -37.4), (7.2, 34.9), (11.6, 34.9)):
            m.light(x, y, 4.3, 7, "ffbf84")
        m.light(9.65, 21.75, 32, 9, "ffbf84")
