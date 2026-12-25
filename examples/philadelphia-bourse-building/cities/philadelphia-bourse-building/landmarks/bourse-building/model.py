"""The Philadelphia Bourse, 1895. Red stone base, buff brick shafts, long glazed atrium.

The Fifth Street front faces -Y and the Fourth Street front faces +Y.
Both ends share one description, turned half a circle for the east.
"""
from art import ashlar, brick, circle, glass, metal, warm

STONE = ashlar("a65d47")
STONE_DARK = "874938"
BRICK = brick("b9774f")
SHAFT = brick("c08156")
TERRA = "c99468"
CORNICE = "74382f"
COPING = "a25a4a"
PANE = glass("35424c")
SASH = metal("2c3336")
ROOF = "4d4d4f"
GRAVEL = "8d8573"
PENT = "5b5b5c"
RIB = metal("8b7d6b")
VAULT = glass("3b3a3c")
STEEL = metal("8f9596")
SOLAR = glass("8b96a6")
PAVING = "a89b8c"
ROOMS = ("f0c98c", "e8b878", "f3d7a6")

BACK = .5           # window plane behind the face of the piers
YB = 34.5           # inner end of the taller end blocks


def end(xe, ye, xp, yp, yb, e, notch=None):
    """Counterclockwise plan of one end block. The middle may project or recede."""
    mid = [(-xp, -ye), (-xp, -yp)]
    if notch:
        w, d = notch
        mid += [(-w, -yp), (-w, -d), (w, -d), (w, -yp)]
    mid += [(xp, -yp), (xp, -ye)]
    ring = [(-xe, -ye), *mid, (xe, -ye), (xe, -yb), (-xe, -yb)]
    return [(x*e, y*e) for x, y in ring]


FOOT = [(-20.4, -54.6), (-9.1, -54.6), (-9.1, -55.5), (9.1, -55.5), (9.1, -54.6),
        (20.4, -54.6), (20.4, -YB), (19.8, -YB), (19.8, YB), (20.4, YB), (20.4, 54.6),
        (9.1, 54.6), (9.1, 55.5), (-9.1, 55.5), (-9.1, 54.6), (-20.4, 54.6),
        (-20.4, YB), (-19.8, YB), (-19.8, -YB), (-20.4, -YB)]

PLACE = dict(name="Bourse Building", at=[-75.148193, 39.9497487], group="attraction",
             angle=-98.95, view=[0, -16, 15, 18.25, 58, 118], detail=70, replace=[FOOT],
             lot=dict(ground=[-21.6, -56.8, 21.6, 56.8], surface="plaza"))


def slab(face, s, z, w, h, out, tint, back=0, top=True, under=False):
    """A pier, sill or spandrel on a wall, with no hidden back."""
    m = face.model
    a, b = s-w/2, s+w/2
    p = face.pt
    m.quad(p(a, z, out), p(b, z, out), p(b, z+h, out), p(a, z+h, out), tint)
    m.quad(p(a, z, back), p(a, z, out), p(a, z+h, out), p(a, z+h, back), tint)
    m.quad(p(b, z, out), p(b, z, back), p(b, z+h, back), p(b, z+h, out), tint)
    if top:
        m.quad(p(a, z+h, out), p(b, z+h, out), p(b, z+h, back), p(a, z+h, back), tint)
    if under:
        m.quad(p(a, z, back), p(b, z, back), p(b, z, out), p(a, z, out), tint)


def band(face, a, b, z, h, tint, out, back=0):
    slab(face, (a+b)/2, z, b-a, h, out, tint, back, True, face.model.detail)


def occupied(key, floor, col):
    return (key*37 + floor*53 + col*29 + key*floor*11 + col*floor*7) % 31 < 5


def group(face, s, width, cols, w, floors, key, tint=TERRA, wall=BRICK):
    """Windows in one recess. floors holds (sill, height, kind)."""
    m = face.model
    pitch = width/cols
    first, last = floors[0], floors[-1]
    if not m.detail:
        face.panel(s, first[0], width-.3, last[0]+last[1]-first[0], PANE, .05)
    for f, (z, h, kind) in enumerate(floors):
        for i in range(cols):
            t = s-width/2+pitch*(i+.5)
            on = occupied(key, f, i)
            pane = warm(ROOMS[(key+f+i) % 3]) if on else PANE
            if m.detail:
                if kind == "round":
                    x, y, r = t, z+h/2, h/2
                    ring = [face.pt(x+a, y+b, .06) for a, b in circle(0, 0, r, 10)]
                    for j in range(1, 9):
                        m.tri(ring[0], ring[j], ring[j+1], pane)
                    edge = circle(0, 0, r+.2, 10)
                    inner = circle(0, 0, r, 10)
                    for j in range(10):
                        k = (j+1) % 10
                        pts = [(inner[j], .06), (edge[j], .2), (edge[k], .2), (inner[k], .06)]
                        m.quad(*[face.pt(x+a, y+b, o) for (a, b), o in pts], tint)
                    continue
                if kind == "arch":
                    face.arch(t, z, w, h, pane, .05, 6)
                else:
                    face.panel(t, z, w, h, pane, .05)
                face.panel(t, z+h*.5, w, .1, SASH, .1)
                face.panel(t, z, .08, h*.97, SASH, .09)
            elif on:
                face.panel(t, z+.1, w*.85, h*.82, pane, .1)
        if f+1 < len(floors):
            z2 = floors[f+1][0]
            top = z+h
            face_h = z2-top
            if m.detail:
                slab(face, s, top+.12, width, face_h-.24, .2, tint)
                slab(face, s, z2-.17, width, .17, .32, tint)
            else:
                face.panel(s, top, width, face_h, tint, .12)
    # brick or terracotta strips between the panes
    z0, z1 = first[0]-.15, last[0]+last[1]+.1
    for i in range(cols+1):
        t = s-width/2+pitch*i
        half = pitch-w
        if i in (0, cols):
            t += (half/4 if i == 0 else -half/4)
            half /= 2
        elif m.detail:
            slab(face, t, z0, half, z1-z0, .3, wall, top=False)
            continue
        face.panel(t, z0, half, z1-z0, wall, .16)


def pier(face, s, w, z, top, key=0, caps=()):
    """A giant pilaster with a base moulding and carved cap."""
    slab(face, s, z, w, top-z, BACK, SHAFT, top=False)
    if face.model.detail:
        for c, h, o in caps:
            slab(face, s, c, w+.24, h, BACK+o, TERRA, under=True)
        if w > 2.4:
            # paired upright shafts on the broad corner piers
            for q in (-1, 1):
                slab(face, s+q*w*.24, 26.7, w*.36, 5.4, BACK+.14, SHAFT, BACK)


UPPER = [(15.4, 2.55, ""), (18.75, 2.55, ""), (22.3, 2.55, ""),
         (26.7, 2.45, ""), (29.95, 2.65, "arch")]
WEST_TOP = [(33.95, 1.95, "")]
EAST_TOP = [(33.75, 1.5, "round")]
MIDDLE = UPPER
CAPS = ((25.55, .6, .16), (32.2, .7, .18))


def stack(face, s, width, cols, w, key, floors=UPPER, attic=None):
    group(face, s, width, cols, w, floors, key)
    if attic:
        slab(face, s, 32.72, width, .9, .34, TERRA)
        group(face, s, width, cols, w, attic, key+7)


def rough(face, s, w, z, h):
    """Stone pier with a few deep horizontal joints."""
    slab(face, s, z, w, h, BACK, STONE, top=False)
    if face.model.detail:
        n = int(h/.92)
        for i in range(1, n):
            face.panel(s, z+h*i/n, w, .1, STONE_DARK, BACK+.03)


def front(m, e):
    """One narrow front. e is 1 on Fifth Street and -1 on Fourth Street."""
    def wall(x0, x1, y):
        return m.wall((x0*e, y*e), (x1*e, y*e))
    attic = WEST_TOP if e > 0 else EAST_TOP
    top = 36.4 if e > 0 else 35.4
    key = 3 if e > 0 else 19

    for q in (-1, 1):
        a, b = sorted((q*20.1, q*6.9))
        f = wall(a, b, -53.7)
        for s in (1.55, f.length-1.55):
            pier(f, s, 3.1, 14.9, top, caps=CAPS)
        stack(f, f.length/2, 7, 3, 1.45, key+q*2, attic=attic)
        # returns into the centre recess
        r = m.wall((q*6.9*e, -(54.2 if q < 0 else 52.4)*e), (q*6.9*e, -(52.4 if q < 0 else 54.2)*e))
        r.panel(r.length/2, 14.9, r.length, top-14.9, SHAFT, .0)

        # base below the brick wing
        a, b = sorted((q*20.4, q*9.1))
        f = wall(a, b, -54.1)
        for s, w in ((1.45, 2.9), (f.length-.7, 1.4)) if q < 0 else ((f.length-1.45, 2.9), (.7, 1.4)):
            rough(f, s, w, .9, 14)
        s = 6.4 if q < 0 else f.length-6.4
        group(f, s, 7, 3, 1.65, [(1.35, 3.5, ""), (5.75, 2.4, "arch"), (10.65, 3.2, "")],
              key+11+q, STONE, STONE)

    # flat outer bays of the centre with a shallow bow between them
    f = wall(-6.9, 6.9, -52.0)
    lower, higher = UPPER[:3], UPPER[3:]
    for q in (-1, 1):
        s = 6.9+q*5.55
        stack(f, s, 2.1, 1, 1.25, key+31+q, attic=[(33.95 if e > 0 else 33.75, 1.6, "")])
        slab(f, 6.9+q*3.85, 14.9, 1.2, top-14.9, BACK, SHAFT, top=False)
    group(f, 6.9, 6.4, 3, 1.4, higher, key+41)
    slab(f, 6.9, 32.72, 6.4, .9, .34, TERRA)
    group(f, 6.9, 6.4, 3, 1.4, [(33.95 if e > 0 else 33.75, 1.6, "")], key+43)
    bow = [(-3.2, -52.0), (-1.75, -53.25), (1.75, -53.25), (3.2, -52.0)]
    m.cap([(x*e, y*e) for x, y in bow], 25.6, TERRA)
    for i, ((x, y), (u, v)) in enumerate(zip(bow, bow[1:])):
        c = m.wall((x*e, y*e), (u*e, v*e))
        c.panel(c.length/2, 14.9, c.length, 10.7, TERRA, 0)
        if i == 1:
            group(c, c.length/2, c.length-.2, 2, 1.25, lower, key+47)
        else:
            group(c, c.length/2, c.length-.2, 1, 1.05, lower, key+49+i)
    # balustrade over the bow
    f = wall(-6.9, 6.9, -52.4)
    if m.detail:
        slab(f, 6.9, 25.5, 13.8, .3, .75, TERRA, under=True)
        slab(f, 6.9, 26.5, 13.8, .16, .7, TERRA, .5, under=True)
        for i in range(28):
            f.panel(.3+i*.49, 25.8, .2, .7, TERRA, .62)
    else:
        slab(f, 6.9, 25.5, 13.8, 1.1, .7, TERRA)

    # portico, open behind two round columns
    f = wall(-9.1, 9.1, -55.3)
    for s in (1.4, 16.8):
        rough(f, s, 2.5, 0, 8.7)
        slab(f, s, 9.9, 2.3, 4.4, .25, STONE, top=False)
    slab(f, 9.1, 8.75, 17.9, .85, .16, STONE)          # blank architrave
    for s, w in ((4.2, 1.2), (14, 1.2)):
        f.panel(s, 10.9, w, 2.6, PANE, .05)
    if m.detail:
        for s in (4.2, 14):
            slab(f, s, 13.55, 1.9, .3, .3, STONE)
            slab(f, s, 10.5, 1.9, .3, .3, STONE)
    for i in range(3):
        on = i == 1
        f.panel(9.1+(i-1)*2.05, 10.65, 1.35, 3.1, warm(ROOMS[0]) if on else PANE, .05)
    if m.detail:
        for i in range(4):
            x, y = f.xy(9.1+(i-1.5)*2.05, .22)
            m.column(x, y, 10.3, .27, 3.6, STONE, 8, .23)
    n = 14 if m.detail else 7
    for q in (-1, 1):
        x, y = q*3.35*e, -54.2*e
        m.column(x, y, .3, .82, 7.75, STONE, n, .7, cap=False)
        if m.detail:
            m.box(x, y, 0, 2.1, 2.1, .45, STONE_DARK, bottom=False)
            m.column(x, y, 7.95, .95, .3, STONE, n)
            m.box(x, y, 8.25, 2, 1.9, .45, STONE)
    b = wall(-6.3, 6.3, -50.5)
    b.arch(6.3, .4, 4.3, 7.2, glass("4c4a45"), .06, 10 if m.detail else 5)
    b.panel(6.3, .4, 2.6, 2.9, warm("eeb977"), .12)
    for s in (1.75, 10.85):
        b.panel(s, .4, 1.5, 3.1, PANE, .06)
        b.panel(s, 4.9, 1.5, 2, PANE, .06)
    if m.detail:
        for s in (-1.35, 0, 1.35):
            b.panel(6.3+s, .4, .13, 6.2, SASH, .16)
        b.panel(6.3, 3.35, 4.2, .2, SASH, .17)
    steps = 5 if e < 0 else 1
    for i in range(steps):
        m.box(0, (-54.9+i*.36+1.9)*e, 0, 12.6, 5-i*.72 if e < 0 else 4.8, .13*(i+1),
              PAVING, bottom=False)
    m.light(0, -53.6*e, 3.6, 9, "ffc684")
    for q in (-1, 1):
        m.light(q*13.8*e, -56*e, 2.4, 7, "ffbd78")


def flank(m, q):
    """One of the two long walls. q is 1 beside Ranstead and -1 beside Ludlow."""
    def wall(x, y0, y1):
        return m.wall((x*q, y0*q), (x*q, y1*q))
    for e in (-1, 1):                        # the two taller ends
        # in wall order, the outer corner comes first when e is -1
        outer = q*e                          # -1 west, 1 east
        y0, y1 = (-54.2, -YB) if e < 0 else (YB, 54.2)
        f = wall(19.6, y0, y1)
        n = f.length
        attic = WEST_TOP if outer < 0 else [(33.75, 1.6, "")]
        top = 36.4 if outer < 0 else 35.4
        at = (lambda s: s) if e < 0 else (lambda s: n-s)
        pier(f, at(1.5), 3, 14.9, top, caps=CAPS)
        for i, s in enumerate((8.0, 13.35)):
            pier(f, at(s), 1.3, 14.9, top, caps=CAPS)
        pier(f, at(n-.8), 1.6, 14.9, top, caps=CAPS)
        for i, s in enumerate((5.18, 10.68, 16.05)):
            stack(f, at(s), 4.05, 2, 1.45, 5+i*3+(e+2)*7+q, attic=attic)
        f = wall(19.9, y0+(-.4 if e < 0 else 0), y1+(.4 if e > 0 else 0))
        n = f.length
        for s, w in ((1.6, 3.2), (8.35, 1.5), (13.75, 1.5), (n-.8, 1.6)):
            rough(f, at(s), w, .9, 14)
        for i, s in enumerate((5.4, 11.05, 16.45)):
            group(f, at(s), 3.9, 2, 1.45, [(1.35, 3.5, ""), (5.75, 2.4, "arch"), (10.65, 3.2, "")],
                  8+i*5+(e+2)*3+q, STONE, STONE)

    f, g = wall(19, -YB, YB), wall(19.3, -YB, YB)
    n = 9
    pitch = f.length/n
    for i in range(n+1):
        w = 3 if 0 < i < n else 1.5
        s = i*pitch if 0 < i < n else (.75 if i == 0 else f.length-.75)
        pier(f, s, w, 14.9, 33.9, caps=CAPS)
        slab(g, s, .9, w+.1, 14, BACK, BRICK, top=False)
        if m.detail:
            slab(g, s, 7.7, w+.2, .25, BACK+.1, STONE, BACK, under=True)
    for i in range(n):
        s = (i+.5)*pitch
        stack(f, s, pitch-3, 2, 1.6, 23+i*4+q*5, floors=MIDDLE)
        group(g, s, pitch-3.1, 2, 1.6, [(10.65, 3.15, "")], 61+i*3+q, BRICK)
        lit = (i*5+q) % 7 == 2
        door = i == 4
        g.arch(s, .5 if door else 1.7, 4.0, 8.3 if door else 7.1,
               warm("d9a566") if lit or door else PANE, .06, 10 if m.detail else 5)
        if m.detail:
            for t in (-.95, .95):
                g.panel(s+t, 1.7, .16, 6.3, SASH, .12)
            g.panel(s, 3.6, 3.9, .18, SASH, .13)
            g.panel(s, 6.65, 3.9, .16, SASH, .13)
            slab(g, s, 1.4, 4.4, .3, .3, STONE)
            # raised brick arch around the great window
            arc = circle(0, 0, 1, 20)[:11]
            tint = STONE if door else TERRA
            for (a, b), (c, d) in zip(arc, arc[1:]):
                m.quad(*[g.pt(s+u*r, 6.8+v*r, .2) for u, v, r in
                         ((a, b, 2.02), (a, b, 2.34), (c, d, 2.34), (c, d, 2.02))], tint)
    m.light(*g.xy(g.length/2, 1.6), 2.6, 7, "ffbd78")


def belts(m):
    """Horizontal mouldings carried all round."""
    def plan(o, upper):
        if upper:
            return outline(20.1+o, 19.5+o, 54.2+o, 6.9-o, 52.5+o, YB-o)
        return outline(20.4+o, 19.8+o, 54.6+o, 9.1+o, 55.5+o, YB-o)
    for z, h, o, upper in ((9.45, .5, .4, False), (14.3, .6, .55, False)):
        ring = plan(o, upper)
        lip = plan(o-.3, upper)
        m.sides(lip, z-.35, ring, z, STONE_DARK)
        m.sides(ring, z, ring, z+h, STONE_DARK)
        inner = plan(-1.4, True)
        m.sides(ring, z+h, inner, z+h+.02, STONE_DARK)
    m.sides(plan(.2, False), -.1, plan(.2, False), .75, STONE_DARK)
    m.sides(plan(.2, False), .75, plan(-.5, False), .95, STONE_DARK)
    if m.detail:
        ring = plan(.55, False)
        for e in (1, -1):
            f = m.wall((-9.6*e, -55.5*e), (9.6*e, -55.5*e))
            for i in range(19):
                slab(f, .4+i*1.022, 13.65, .36, .6, .5, STONE, under=True)


def outline(xe, xm, ye, xp, yp, yb):
    a = [(-xe, -ye), (-xp, -ye), (-xp, -yp), (xp, -yp), (xp, -ye), (xe, -ye), (xe, -yb), (xm, -yb)]
    return a + [(xm, yb), (xe, yb), (xe, ye), (xp, ye), (xp, yp), (-xp, yp), (-xp, ye),
                (-xe, ye), (-xe, yb), (-xm, yb), (-xm, -yb), (-xe, -yb)]


def crown(m, plan, z, h, walls):
    """Frieze, sloping bed, deep shelf and scrolled brackets reduced to blocks."""
    m.sides(plan(.12), z, plan(.12), z+.3*h, CORNICE)
    m.sides(plan(.12), z+.3*h, plan(.5), z+.42*h, CORNICE)
    m.sides(plan(.5), z+.42*h, plan(.5), z+.62*h, CORNICE)
    m.sides(plan(.5), z+.62*h, plan(1.15), z+.68*h, CORNICE)
    m.sides(plan(1.15), z+.68*h, plan(1.4), z+h, CORNICE)
    if m.detail:
        for a, b in walls:
            f = m.wall(a, b)
            n = max(2, round(f.length/1.32))
            for i in range(n):
                slab(f, (i+.5)*f.length/n, z+.36*h, .42, .31*h, .98, CORNICE, .12, top=False, under=True)


def ledge(m, outer, line, inner, z, top, tint, deck):
    """Parapet with a red coping, a dark roofed shelf and a sunken deck."""
    m.sides(outer, z, outer, top, tint)
    m.cap(outer, top, COPING, holes=[line])
    m.cap(line, top, ROOF, holes=[inner])
    back = inner[::-1]
    m.sides(back, deck, back, top, tint)


def roofs(m):
    for e, cornice, height, parapet, deck, wide in ((1, 36.3, 2.7, 40.5, 39.05, 2.4),
                                                    (-1, 35.3, 2.3, 39.05, 37.75, 1.4)):
        def plan(o):
            return end(20.1+o, 54.2+o, 6.9-o, 52.5+o, YB-o, e)
        walls = [((-20.1*e, -54.2*e), (-6.9*e, -54.2*e)), ((-6.9*e, -52.5*e), (6.9*e, -52.5*e)),
                 ((6.9*e, -54.2*e), (20.1*e, -54.2*e)), ((20.1*e, -54.2*e), (20.1*e, -YB*e)),
                 ((-20.1*e, -YB*e), (-20.1*e, -54.2*e))]
        crown(m, plan, cornice, height, walls)
        outer = plan(.45)
        inner = end(20.55-wide, 54.65-wide, 6.45+wide, 52.95-wide, YB+2, e)
        line = end(19.75, 53.85, 7.25, 52.15, YB+.75, e)
        m.cap(plan(1.4), cornice+height, COPING, holes=[outer])
        ledge(m, outer, line, inner, cornice+height, parapet, BRICK, deck)
        m.cap(inner, deck, GRAVEL)

    # long middle: same shelf, lower on both side streets
    for q in (-1, 1):
        def strip(o, inner=17):
            ring = [(inner, -YB+.05), (19.5+o, -YB+.05), (19.5+o, YB-.05), (inner, YB-.05)]
            return [(x*q, y*q) for x, y in ring]
        crown(m, strip, 33.4, 2.1, [((19.5*q, (-YB+1.5)*q), (19.5*q, (YB-1.5)*q))])
        m.cap(strip(1.4, 19), 35.5, COPING)
        ring = strip(.5, 19)
        m.sides(ring, 35.5, ring, 37, BRICK)
        m.cap(ring, 37, COPING)
    m.box(0, 0, 33, 38.1, 68, 3.4, ROOF, bottom=False)
    m.box(0, -23, 36.4, 36.8, 22.2, 2.5, ROOF, bottom=False)

    # the atrium roof, a low curved ridge above the light court
    profile = [(-6.9, 38.7), (-5.9, 38.85), (-5.3, 40.25), (-3.9, 41.15), (-2.4, 41.7), (0, 42.05),
               (2.4, 41.7), (3.9, 41.15), (5.3, 40.25), (5.9, 38.85), (6.9, 38.7)]
    for i, ((x, z), (u, w)) in enumerate(zip(profile, profile[1:])):
        m.quad((x, 31.6, z), (x, -31.6, z), (u, -31.6, w), (u, 31.6, w), RIB if i in (0, 9) else VAULT)
    for q in (-1, 1):
        f = m.wall((6.9*q, -31.6*q), (6.9*q, 31.6*q))
        f.panel(f.length/2, 36.4, f.length, 2.3, PENT, 0)
    ribs = 40 if m.detail else 10
    for i in range(ribs+1):
        y = -31.4+62.8*i/ribs
        pts = profile[1:-1] if m.detail else profile[1:-1:2]
        for (x, z), (u, w) in zip(pts, pts[1:]):
            r = .1 if m.detail else .22
            m.quad((x, y+r, z+.09), (x, y-r, z+.09), (u, y-r, w+.09), (u, y+r, w+.09), RIB)
    if m.detail:
        for x, z in profile[2:-2]:
            m.quad((x-.1, 31.5, z+.12), (x-.1, -31.5, z+.12), (x+.1, -31.5, z+.12), (x+.1, 31.5, z+.12), RIB)

    # surveyed penthouses, long lift housings and their small mechanical caps
    m.box(.35, -40.35, 39, 21.7, 7.9, 5.5, PENT, bottom=False)
    m.box(0, -34, 38.8, 14, 4.8, 5.7, PENT, bottom=False)
    m.box(0, -34.8, 44.5, 6.4, 3.4, 1, STEEL, bottom=False)
    m.box(6.9, -36.2, 44.5, .8, .8, 2.85, metal("6d655d"), bottom=False)
    m.box(.15, 40.5, 37.7, 21.1, 8, 6.75, PENT, bottom=False)
    m.box(.2, 34, 36.4, 13.5, 5, 8.45, PENT, bottom=False)
    m.box(-.15, 34.8, 44.85, 6.7, 3.4, .8, STEEL, bottom=False)
    m.box(-.7, 43.9, 44.45, 4.6, .8, 2, STEEL, bottom=False)
    # one cooling tower at each penthouse
    for x, y, z, top in ((14.75, -37.6, 39, 44.2), (-13.75, 38.8, 37.7, 43.6)):
        m.box(x, y, z, 3.7, 3.7, top-z, STEEL, bottom=False)
        m.column(x, y, top, 1.55, .35, metal("d2d5d5"), 12 if m.detail else 6, cap=SASH)
        if m.detail:
            for a in (.4, 1.45, 2.5):
                m.box(x, y, top+.36, 2.8, .4, .06, metal("d2d5d5"), a, bottom=False)
    # glazed roof lights beside the penthouses and on the middle roof
    for x, y, z, w, d in ([(t, -47.2, 39.05, 1.7, 3.2) for t in (-13, -7, -2, 3, 11)] +
                          [(t, 48.4, 37.75, 1.8, 3.4) for t in (-4.5, .8, 6)] +
                          [(-13, -23, 38.9, 3.4, 7), (12.6, -23, 38.9, 3.4, 7)]):
        m.box(x, y, z, w, d, .5, RIB, top=PANE, bottom=False)
        if m.detail:
            for i in range(1, 5):
                m.box(x, y-d/2+d*i/5, z+.5, w, .12, .06, STEEL, bottom=False)
            m.box(x, y, z+.5, .12, d, .07, STEEL, bottom=False)
    # low solar rows seen on the eastern half of the roof
    for x, y, z, w, d in ([(-17.4, 5, 36.4, 1.2, 28)] + [(-15.7+1.8*i, 13, 36.4, 1.1, 13.5) for i in range(3)] +
                          [(-15.7+1.8*i, -7, 36.4, 1.1, 5) for i in range(3)] +
                          [(8.8+1.8*i, -3 if i < 2 else -7.6, 36.4, 1.1, 14 if i < 2 else 5) for i in range(4)] +
                          [(9.8+1.8*i, 14, 36.4, 1.1, 6.3) for i in range(4)] +
                          [(-6+2.3*i, 41.5, 44.45, 1.2, 3.8) for i in range(7)]):
        a, b = x-w/2, x+w/2
        m.quad((a, y-d/2, z+.3), (b, y-d/2, z+.55), (b, y+d/2, z+.55), (a, y+d/2, z+.3), SOLAR)
        if m.detail:
            m.quad((b, y-d/2, z), (b, y+d/2, z), (b, y+d/2, z+.55), (b, y-d/2, z+.55), STEEL)
            for i in range(1, int(d/1.7)):
                s = y-d/2+i*1.7
                m.quad((a, s-.05, z+.34), (b, s-.05, z+.59), (b, s+.05, z+.59), (a, s+.05, z+.34), STEEL)
    if m.detail:
        for x, y, d in ((-16.5, -30.5, 3.4), (15.3, 29.5, 3.6), (-13.5, 29, 3)):
            m.box(x, y, 36.4 if y > 0 else 38.9, 2.2, d, 1.3, STEEL, bottom=False)


def build(m):
    # Recessed brick and stone cores. Piers and windows stand in front of them.
    for e in (1, -1):
        low = end(19.9, 54.1, 9.1, 55.3, YB, e, (6.3, 50.5))
        m.prism(low, -.1, 8.7, STONE, cap=False)
        m.cap([(x*e, y*e) for x, y in ((-6.3, -55.3), (-6.3, -50.5), (6.3, -50.5), (6.3, -55.3))],
              8.7, STONE)
        m.prism(end(19.9, 54.1, 9.1, 55.3, YB, e), 8.7, 14.9, STONE, cap=False)
        m.prism(end(19.6, 53.7, 6.9, 52.0, YB, e), 14.9, 37, BRICK, cap=False)
    m.box(0, 0, -.1, 38.6, 69, 15, BRICK, top=False, bottom=False)
    m.box(0, 0, 14.9, 38, 69, 19, BRICK, top=False, bottom=False)
    belts(m)
    for e in (1, -1):
        front(m, e)
        flank(m, e)
    roofs(m)
