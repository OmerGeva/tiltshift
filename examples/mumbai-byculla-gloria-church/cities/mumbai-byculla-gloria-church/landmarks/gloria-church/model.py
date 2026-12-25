"""Gloria Church (Our Lady of Glory), Byculla, Mumbai. The west front faces -Y."""
from math import asin, atan2, cos, pi, sin, tau
from art import ashlar, clay, glass, metal, rectangle, warm, washed


PLACE = dict(name="Gloria Church", at=[72.8343585, 18.9750578],
             group="attraction", angle=-84.6, view=[0, -9, 19, 18.75, 60, 113],
             detail=62,
             replace=[[(-10.2, -31.25), (10.2, -31.25), (10.2, 6.4), (14.47, 6.4),
                       (14.47, 16.9), (9.9, 16.9), (9.9, 26.4), (5.2, 31.25),
                       (-5.2, 31.25), (-9.9, 26.4), (-9.9, 16.9), (-14.47, 16.9),
                       (-14.47, 6.4), (-10.2, 6.4)]],
             lot=dict(ground=[-15.5, -32.25, 15.5, 32.25], surface="plaza"))

BASALT = ashlar("77716a")
BUTTRESS = ashlar("8d8272")
CREAM = ashlar("ead7a8")
TRIM = washed("f0dfb5")
SHADE = washed("cdb98b")
TILE = clay("82503f")
SPIRE = clay("a5452f")
PANE = glass("35424c")
DARK = washed("37322f")
SHUTTER = washed("b9683f")
CROSS = washed("a94b32")
IRON = metal("554b45")
GLOW = warm("a87c4f")

TOWER = -25.75      # centre of the west tower
CORNER = 3.72       # its four turrets, from that centre


def outline(w, h, n):
    """Counterclockwise pointed arch, base at zero. Each side is one arc."""
    r = w*.92
    rise = (r*r-(r-w/2)**2)**.5
    spring = max(0., h-rise)
    end = asin(rise/r)
    right = [(w/2-r+r*cos(end*i/n), spring+r*sin(end*i/n)) for i in range(n+1)]
    return [(-w/2, 0)]+[(w/2, 0)]+right+[(-x, z) for x, z in right[-2::-1]]


def lancet(face, s, z, w, h, tint, out, n=None):
    m = face.model
    n = n or (5 if m.detail else 2)
    pts = [p for i, p in enumerate(outline(w, h, n)) if i not in (1, )] \
        if h <= w*.8 else outline(w, h, n)
    c = face.pt(s, z+h*.42, out)
    for a, b in zip(pts, pts[1:]+pts[:1]):
        if abs(a[0]-b[0])+abs(a[1]-b[1]) > 1e-6:
            m.tri(c, face.pt(s+a[0], z+a[1], out), face.pt(s+b[0], z+b[1], out), tint)


def tracery(face, s, z, w, h, pane, out=.1, rail=True):
    """Stone surround, dark lights, one mullion and a small pierced head."""
    m = face.model
    lancet(face, s, z-.22, w+.72, h+.62, TRIM, out)
    if m.detail:
        lancet(face, s, z, w, h, SHADE, out+.07)
        for t in (-.25, .25):
            lancet(face, s+t*w, z+.12, w*.4, h*.74, pane, out+.14)
        lancet(face, s, z+h*.7, w*.26, h*.19, pane, out+.14, 3)
        if rail:
            face.panel(s, z+h*.33, w*.94, .16, TRIM, out+.2)
    else:
        lancet(face, s, z+.1, w*.86, h*.86, pane, out+.12)


def battlement(m, a, b, z, h=1.25, step=1.75, tint=CREAM):
    """Pierced parapet with merlons. The far view keeps every other rhythm."""
    face = m.wall(a, b)
    L = face.length
    face.box(L/2, z, L, .34, h*.6, tint, -.17)
    n = max(2, round(L/(step if m.detail else step*2)))
    for i in range(n):
        s = (i+.5)*L/n
        face.box(s, z+h*.6, L/n*.55, .34, h*.4, tint, -.17)
        if m.detail:
            face.panel(s, z+h*.17, .42, .36, SHADE, .05)
    if m.detail:
        face.box(L/2, z-.24, L, .5, .24, TRIM, -.05)
        k = max(3, round(L/.95))
        for i in range(k):
            face.box((i+.5)*L/k, z-.55, .3, .3, .31, TRIM, .1)


def buttress(face, s, h, low, w=.82, depth=1.15):
    face.box(s, 0, w, depth, low, BUTTRESS, depth/2)
    face.box(s, low, w*.86, depth*.62, h-low, BUTTRESS, depth*.31)
    if face.model.detail:
        face.box(s, low, w+.14, depth*.66, .2, TRIM, depth*.64)
        face.box(s, h, w+.12, depth*.74, .28, TRIM, depth*.34)
        x, y = face.xy(s, depth*.3)
        face.model.column(x, y, h+.28, .5, 1.25, CREAM, 4, 0, phase=pi/4+face.angle)


def gable(m, x, y, w, d, z, top, across=False):
    """Tiled pitched roof, ridge along Y, or along X when across."""
    if across:
        a, b = x-w/2, x+w/2
        m.quad((a, y-d/2, z), (b, y-d/2, z), (b, y, top), (a, y, top), TILE)
        m.quad((b, y+d/2, z), (a, y+d/2, z), (a, y, top), (b, y, top), TILE)
    else:
        a, b = y-d/2, y+d/2
        m.quad((x+w/2, a, z), (x+w/2, b, z), (x, b, top), (x, a, top), TILE)
        m.quad((x-w/2, b, z), (x-w/2, a, z), (x, a, top), (x, b, top), TILE)


def tall_cross(m, x, y, z, h, r, tint):
    """Plain cross, broadside to the west front."""
    m.box(x, y, z, r*2, r*2, h, tint)
    m.box(x, y, z+h*.61, h*.56, r*1.9, r*2, tint)


def corner_plan(s, w):
    """A square turret with paired projecting buttresses on every side."""
    a, b, c = s/2, s/2-w, s/2-.34
    ring = []
    for q in range(4):
        cs, sn = [(1, 0), (0, 1), (-1, 0), (0, -1)][q]
        for u, v in [(a, -a), (a, -b), (c, -b), (c, b), (a, b)]:
            ring.append((u*cs-v*sn, u*sn+v*cs))
    return ring


def pinnacle(m, x, y):
    z = 35.75
    m.box(x, y, z, 3.5, 3.5, .36, TRIM)
    m.column(x, y, z+.36, 1.52, 4.0, CREAM, 8, 1.42, phase=pi/8)
    for i in range(4):
        a = pi/4+i*pi/2
        u, v = x+1.36*cos(a), y+1.36*sin(a)
        m.box(u, v, z+.36, .74, .74, 2.75, CREAM, top=False, bottom=False)
        m.column(u, v, z+3.11, .55, 1.95, CREAM, 4, 0, phase=pi/4)
        if m.detail:
            m.ellipsoid(u, v, z+4.95, .19, .19, .25, TRIM, 5, 3)
    if m.detail:
        for face in m.walls([(x+1.46*cos(pi/8+tau*i/8), y+1.46*sin(pi/8+tau*i/8)) for i in range(8)]):
            lancet(face, face.length/2, z+.8, .54, 2.9, SHADE, .06, 3)
            s = face.length/2
            m.tri(face.pt(s-.56, z+4.25, .1), face.pt(s+.56, z+4.25, .1), face.pt(s, z+5.75, -.18), TRIM)
    m.column(x, y, z+4.36, 1.42, 6.7, CREAM, 8, .15, phase=pi/8)
    # Leaf finial, simplified to two knobs. The top sets the reported height.
    m.column(x, y, z+11.06, .14, 1.98, TRIM, 5, .1)
    m.ellipsoid(x, y, z+11.72, .43, .43, .28, TRIM, 6 if m.detail else 4, 4 if m.detail else 2)
    m.ellipsoid(x, y, z+12.52, .3, .3, .3, TRIM, 6 if m.detail else 4, 4 if m.detail else 2)


def tower(m):
    y0 = TOWER
    m.box(0, y0, 0, 8.7, 8.7, 35.6, BASALT, bottom=False)
    for sx in (-1, 1):
        for sy in (-1, 1):
            x, y = sx*CORNER, y0+sy*CORNER
            for z, top, size in ((0, 15.6, 3.56), (15.6, 27.1, 3.28), (27.1, 35.75, 3.02)):
                ring = [(x+u, y+v) for u, v in corner_plan(size, .98)] if m.detail \
                    else rectangle(x, y, size, size)
                m.prism(ring, z, top, BUTTRESS if z < 15 else BASALT)
                if z:
                    m.prism(rectangle(x, y, size+.42, size+.42), z-.12, z+.3, TRIM,
                            roof=rectangle(x, y, size, size))
            pinnacle(m, x, y)
    for j, face in enumerate(m.walls(rectangle(0, y0, 8.7, 8.7))):
        s = face.length/2
        # Deep belfry openings, two to a side, behind louvred shutters.
        for t in (-1.13, 1.13):
            face.panel(s+t, 22.35, 1.86, 12.1, CREAM, .08)
            tracery(face, s+t, 22.95, 1.12, 9.1, SHUTTER, .15)
            if m.detail:
                for u in (-.43, .43):
                    lancet(face, s+t+u, 32.95, .58, .8, SHADE, .16, 3)
        for z in (21.55, 34.4):
            face.box(s, z, 4.4, .56, .36, TRIM, .2)
            if m.detail:
                for i in range(9):
                    face.box(s-1.98+i*.495, z-.32, .24, .3, .32, TRIM, .15)
        battlement(m, face.xy(2.3, .15), face.xy(6.4, .15), 34.9, 1.7, 1.05)
        if j == 0:
            tracery(face, s, 11.7, 2.7, 7.7, PANE, .1)
            # A few interior lights show in the great west window.
            for t in (-.68, .68):
                face.panel(s+t, 12.9, .72, 1.2, GLOW, .34)
            face.box(s, 10.55, 4.4, .5, .34, TRIM, .2)
            if m.detail:
                for t in (-.7, .7):
                    lancet(face, s+t, 11.65, .72, .82, SHADE, .32, 3)
            # Porch: pale voussoirs around a dark, receding arch.
            lancet(face, s, 0, 4.9, 8.4, TRIM, .12, 8 if m.detail else 4)
            lancet(face, s, 0, 4.0, 7.65, DARK, .2, 8 if m.detail else 4)
            if m.detail:
                lancet(face, s, 0, 2.9, 5.9, washed("6a4a38"), .26, 6)
                face.panel(s, 0, .12, 3.6, DARK, .33)
            lancet(face, s, 3.6, 2.2, 1.95, GLOW, .3)
            m.light(*face.xy(s, 1.4), 3.6, 6.5, "ffd092")
        elif j in (1, 3):
            tracery(face, s, 11.9, 1.5, 6.6, PANE, .1)
    m.column(0, y0-3.95, 36.3, .62, 1.6, CREAM, 4, .3, phase=pi/4)
    tall_cross(m, 0, y0-3.95, 37.9, 4.0, .17, CROSS)


def stair_turret(m, x, y):
    """Octagonal front turret: basalt, cream lantern, red spire, cross."""
    turn = pi/8
    m.column(x, y, 0, 1.95, 15.8, BASALT, 8, phase=turn)
    m.column(x, y, 15.8, 2.2, .42, TRIM, 8, phase=turn)
    m.column(x, y, 16.22, 1.62, 6.1, CREAM, 8, phase=turn)
    m.column(x, y, 22.32, 2.02, .45, TRIM, 8, phase=turn)
    m.column(x, y, 22.77, 1.76, .95, CREAM, 8, phase=turn)
    m.column(x, y, 23.72, 1.42, 5.7, SPIRE, 8, .1, phase=turn)
    m.box(x, y, 29.3, .11, .11, 1.75, IRON)
    m.box(x, y, 30.35, .85, .1, .11, IRON)
    def sides(r):
        return m.walls([(x+r*cos(turn+tau*i/8), y+r*sin(turn+tau*i/8)) for i in range(8)])
    for i, face in enumerate(sides(1.95)):
        s = face.length/2
        lancet(face, s, 10.7, 1.02, 4.5, TRIM, .06, 3 if m.detail else 1)
        lancet(face, s, 11.05, .52, 3.6, PANE, .12, 3 if m.detail else 1)
        if m.detail:
            face.box(s, 10.2, 1.5, .24, .26, TRIM, .08)
            face.box(s, 4.6, 1.5, .24, .3, TRIM, .08)
            # Cross-shaped slits below the lancets.
            face.panel(s, 5.6, .42, 3.7, TRIM, .06)
            face.panel(s, 7.75, .95, .42, TRIM, .07)
            face.panel(s, 5.85, .13, 3.2, DARK, .12)
            face.panel(s, 7.9, .62, .12, DARK, .13)
    for face in sides(1.62):
        s = face.length/2
        lancet(face, s, 16.8, .5, 4.7, PANE, .06, 3 if m.detail else 1)
        if m.detail:
            face.panel(s, 18.8, .52, .22, TRIM, .11)
    if m.detail:
        for face in sides(1.76):
            face.box(face.length/2, 23.72, .72, .28, .4, CREAM, -.14)


def nave(m):
    # Aisles, clerestory and the taller crossing arms. One surface per wall.
    west, cross0, cross1, east = -23.6, 6.4, 16.9, 26.4
    for side in (-1, 1):
        for a, b in ((west, cross0), (cross1, east)):
            x = side*7.45
            m.box(x, (a+b)/2, 0, 4.7, b-a, 8.7, BASALT, top=False, bottom=False)
            xo, xi = side*9.45, side*5.2
            q = [(xo, a, 8.75), (xo, b, 8.75), (xi, b, 11.2), (xi, a, 11.2)]
            m.quad(*(q if side > 0 else q[::-1]), TILE)
            p, r = (x+side*2.35, a), (x+side*2.35, b)
            face = m.wall(p, r) if side > 0 else m.wall(r, p)
            battlement(m, face.a, face.b, 8.7)
            bays = 6 if a == west else 2
            step = face.length/bays
            for i in range(bays):
                k = i if side > 0 else bays-1-i
                s = (i+.5)*step
                on = (k*3+(side > 0)+bays) % 7 == 1
                tracery(face, s, 2.5, 1.85, 5.1, GLOW if on else PANE)
                if i:
                    buttress(face, i*step, 8.9, 5.2)
            top = m.wall((side*5.2, a), (side*5.2, b)) if side > 0 else m.wall((side*5.2, b), (side*5.2, a))
            for i in range(bays):
                k = i if side > 0 else bays-1-i
                tracery(top, (i+.5)*step, 11.75, 1.7, 3.0, GLOW if (k+bays+(side > 0)) % 6 == 2 else PANE, .1, False)
                if i and m.detail:
                    top.box(i*step, 11.2, .55, .45, 4.8, BUTTRESS, .2)
            battlement(m, top.a, top.b, 15.4)
        # The tall end wall beside the tower, with its own west window.
        front = m.wall((-9.8, west-.02), (-4.4, west-.02)) if side < 0 else m.wall((4.4, west-.02), (9.8, west-.02))
        m.box(side*7.1, west+.4, 0, 5.4, .84, 15.4, BASALT, bottom=False)
        battlement(m, front.a, front.b, 15.4)
        tracery(front, 2.05 if side < 0 else front.length-2.05, 4.0, 1.25, 8.2, PANE)
        stair_turret(m, side*8.15, -24.6)
    m.box(0, (west+east)/2, 0, 10.4, east-west, 15.5, BASALT, top=False, bottom=False)
    gable(m, 0, (west+east)/2+.2, 9.9, east-west-.2, 15.6, 21.4)

    y, d = (cross0+cross1)/2, cross1-cross0
    m.box(0, y, 0, 28.94, d, 15.4, BASALT, top=False, bottom=False)
    gable(m, 0, y, 28.3, d-.55, 15.55, 21.35, True)
    for j, face in enumerate(m.walls(rectangle(0, y, 28.94, d))):
        L = face.length
        if j in (1, 3):
            m.tri(face.pt(0, 15.4), face.pt(L, 15.4), face.pt(L/2, 21.85), BASALT)
            # The coping covers the thin gap to the roof.
            for a, b in (((0, 15.4), (L/2, 21.85)), ((L/2, 21.85), (L, 15.4))):
                m.beam(face.pt(*a, -.12), face.pt(*b, -.12), .33, TRIM, 4)
            tracery(face, L/2, 5.0, 3.5, 10.2, PANE)
            face.panel(L/2-.87, 7.2, .75, 1.35, GLOW, .3)
            for s in (.5, L-.5):
                buttress(face, s, 14.2, 8.0, .95, .9)
                x, yy = face.xy(s, -.45)
                m.box(x, yy, 15.4, 1.15, 1.15, 1.7, CREAM)
                m.column(x, yy, 17.1, .78, 1.7, CREAM, 4, 0, phase=pi/4)
            if m.detail:
                for t in (-3.25, 3.25):
                    tracery(face, L/2+t, 2.5, 1.0, 4.6, PANE)
                lancet(face, L/2, 17.3, 1.0, 2.2, TRIM, .1)
                lancet(face, L/2, 17.5, .55, 1.6, PANE, .16)
        else:
            for a, b in ((0, 9.27), (19.67, L)):
                battlement(m, face.xy(a), face.xy(b), 15.4)
            for s in (2.4, L-2.4):
                tracery(face, s, 5.4, 1.8, 7.6, PANE)

    # The closed end is not visible in the permitted views, so keep it plain.
    ring = [(-5.2, east), (5.2, east), (5.2, 28.1), (2.55, 31.25), (-2.55, 31.25), (-5.2, 28.1)]
    m.prism(ring, 0, 15.5, BASALT, cap=False)
    m.prism(ring, 15.5, 16.05, TRIM, cap=TILE)
    apex = (0, east, 21.4)
    for a, b in list(zip(ring, ring[1:]+ring[:1]))[1:]:
        m.tri((*[c*.97 if i == 0 else c-.1 for i, c in enumerate(a)], 16.07),
              (*[c*.97 if i == 0 else c-.1 for i, c in enumerate(b)], 16.07), apex, TILE)
    for i, face in enumerate(m.walls(ring)):
        if i in (2, 3, 4):
            tracery(face, face.length/2, 6.0, 1.7, 7.2, GLOW if i == 4 else PANE)


def build(m):
    nave(m)
    tower(m)
