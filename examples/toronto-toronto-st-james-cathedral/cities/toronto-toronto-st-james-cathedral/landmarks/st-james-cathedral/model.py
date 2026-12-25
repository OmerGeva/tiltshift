"""Cathedral Church of St. James, 106 King Street East, Toronto.

The tower and King Street are on the negative Y side. Church Street is west.
"""
from math import cos, pi, sin, tau
from art import ashlar, brick, circle, glass, metal, rectangle, standing_seam, washed, window


PLACE = dict(name="Cathedral Church of St. James", at=[-79.37397594, 43.65046871],
             group="attraction", angle=16.6, view=[0, -6, 38, 18.1, 58, 38],
             detail=95,
             # Outer faces of the porches, turrets, tower buttresses, door porch and apse.
             replace=[[(-15.9, -24.1), (-5.9, -24.1), (-5.9, -27.2), (-3.2, -28.2), (3.2, -28.2),
                       (5.9, -27.2), (5.9, -24.1), (15.9, -24.1), (15.9, -13.9), (14.4, -13.9),
                       (14.4, 1.1), (15.8, 1.1), (15.8, 10.6), (14.4, 10.6), (14.4, 22.9),
                       (13.1, 28.3), (7.6, 28.6), (3.8, 32), (-3.8, 32), (-7.6, 28.6),
                       (-13.1, 28.3), (-14.4, 22.9), (-14.4, 10.6), (-15.8, 10.6), (-15.8, 1.1),
                       (-14.4, 1.1), (-14.4, -13.9), (-15.9, -13.9)]],
             lot=dict(ground=[-21, -37, 21, 35.5],
                      driveway=dict(path=[[0, -30.4], [0, -37]], width=3.4, color="ddd4c3")))

BRICK = brick("d3b98a")
SHADE = brick("c0a578")
STONE = ashlar("cdb995")
TRIM = ashlar("b8a27d")
COPPER = standing_seam("78a48e")
SPIRE = standing_seam("6aa08b")
SEAM = metal("4f8b78")
PANE = glass("38475a")
GLOW = window("4d5562")
LOUVRE = metal("3d3b38")
DOOR = ashlar("5b3a28")
PATH = ashlar("ddd4c3")
DIAL = washed("f0ead8")

SIDE = 12.75      # aisle wall
NAVE = 7.6        # clerestory wall
PORCH = 14.75     # face of the corner and middle porches
SOUTH, NORTH = -17.4, 22
TOWER = -21.35    # tower centre
CORE = 3.8        # half width between tower buttresses


# Small shapes

def face(m, points, tint, out):
    """A convex flat face, wound to look toward `out`."""
    (ax, ay, az), (bx, by, bz), (cx, cy, cz) = points[:3]
    ux, uy, uz, vx, vy, vz = bx-ax, by-ay, bz-az, cx-ax, cy-ay, cz-az
    normal = (uy*vz-uz*vy, uz*vx-ux*vz, ux*vy-uy*vx)
    if sum(p*q for p, q in zip(normal, out)) < 0:
        points = points[::-1]
    for b, c in zip(points[1:], points[2:]):
        m.tri(points[0], b, c, tint)


def point(m, ring, z, top, tint):
    """A plain pyramid over any ring."""
    x = sum(p[0] for p in ring)/len(ring)
    y = sum(p[1] for p in ring)/len(ring)
    for a, b in zip(ring, ring[1:]+ring[:1]):
        m.tri((*a, z), (*b, z), (x, y, top), tint)


def tube(m, ring, z, top, tint, roof=None):
    m.prism(ring, z, top, tint, cap=False, roof=roof)


def lancet(w, s, z, width, h, tint, out, n=1):
    """A pointed light. Two arcs meet at the top, or two straight lines far away."""
    rise = min(width*.95, h*.5)
    spring = z+h-rise
    half = width/2
    # Each side is an arc centred on the opposite springing point.
    arc = [(width*cos(pi/3*i/n)-half if i < n else 0, spring+rise*sin(pi/3*i/n)/sin(pi/3)) for i in range(n+1)]
    outline = [(-half, z), (half, z)]+arc+[(-x, t) for x, t in arc[-2::-1]]
    pts = [w.pt(s+x, t, out) for x, t in outline]
    for b, c in zip(pts[1:], pts[2:]):
        w.model.tri(pts[0], b, c, tint)


def occupied(*key):
    """The same few lit windows at both detail levels."""
    n = 17
    for k in key:
        n = (n*31+k*7+3) % 101
    return n % 10 < 3


def triplet(m, w, s, z, gap, width, tall, short, key, hood=True):
    """Three stepped lancets in one stone surround."""
    n = 3 if m.detail else 1
    for i in (-1, 0, 1):
        h = short if i else tall
        lit = occupied(*key, i+1)
        if m.detail:
            lancet(w, s+i*gap, z-.12, width+.42, h+.42, STONE, .09, n)
        lancet(w, s+i*gap, z, width, h, GLOW if lit else PANE, .2, n)
    if m.detail and hood:
        w.box(s, z-.42, gap*2+width+.9, .5, .26, TRIM, .1)


def finial(m, x, y, z, r=.2):
    m.column(x, y, z, r*.55, r*2.6, TRIM, 4, cap=False)
    if m.detail:
        point(m, circle(x, y, r*1.35, 4), z+r*1.4, z+r*3.6, TRIM)
        m.quad(*[(*p, z+r*1.4) for p in circle(x, y, r*1.35, 4)][::-1], TRIM)


def turret(m, x, y, r, waist, neck, top):
    """Round-looking corner turret with a stone spirelet."""
    n = 8
    phase = pi/8
    low, mid = circle(x, y, r, n, phase), circle(x, y, r*.78, n, phase)
    tube(m, low, 0, waist, BRICK)
    tube(m, low, waist, waist+.7, TRIM, mid)
    tube(m, mid, waist+.7, neck, BRICK)
    if m.detail:
        tube(m, circle(x, y, r*1.13, n, phase), 0, 1.0, STONE, circle(x, y, r*1.02, n, phase))
        tube(m, mid, neck, neck+.35, TRIM, circle(x, y, r*.98, n, phase))
        point(m, circle(x, y, r*.98, n, phase), neck+.35, top, STONE)
        half = neck-(neck-waist)*.36
        tube(m, circle(x, y, r*.88, n, phase), half, half+.3, TRIM, circle(x, y, r*.79, n, phase))
    else:
        point(m, circle(x, y, r*.95, n, phase), neck, top, STONE)
    finial(m, x, y, top-.35, .23)


def buttress(m, w, s, eave):
    """Stepped aisle buttress with a gabled pinnacle rising past the eave."""
    def block(z, top, width, depth, tint, upper=None):
        a, b = w.xy(s-width/2, depth), w.xy(s+width/2, depth)
        c, d = w.xy(s+width/2, 0), w.xy(s-width/2, 0)
        if upper is None:
            return tube(m, [a, b, c, d], z, top, tint)
        a2, b2 = w.xy(s-width/2, upper), w.xy(s+width/2, upper)
        tube(m, [a, b, c, d], z, top, tint, [a2, b2, c, d])

    if m.detail:
        block(0, .95, 1.42, 1.85, STONE)
    block(0, 4.9, 1.2, 1.65, BRICK)
    block(4.9, 5.7, 1.2, 1.65, TRIM, 1.2)
    block(5.7, 8.7, 1.2, 1.2, BRICK)
    x, y = w.xy(s, .55)
    ring = rectangle(x, y, 1.42, 1.42, w.angle)
    upper = rectangle(x, y, .84, .84, w.angle)
    tube(m, ring, 8.7, 9.4, TRIM, upper)
    tube(m, upper, 9.4, eave+1.4, BRICK)
    cap = rectangle(x, y, 1.02, 1.02, w.angle)
    if m.detail:
        m.quad(*[(*p, 8.7) for p in ring][::-1], TRIM)
        # Little gables around the foot of each spirelet.
        for a, b in zip(cap, cap[1:]+cap[:1]):
            mid = ((a[0]+b[0])/2, (a[1]+b[1])/2)
            m.tri((*a, eave+1.2), (*b, eave+1.2), (*mid, eave+2.25), STONE)
    point(m, cap, eave+1.3, eave+4.5, STONE)
    finial(m, x, y, eave+4.2, .2)


def corbels(m, w, start, end, z, step=.72, end_z=None):
    """A run of small pointed corbels, which may climb a gable."""
    if not m.detail:
        return
    end_z = z if end_z is None else end_z
    n = max(1, round(abs(end-start)/step))
    lo, hi, z0, z1 = (start, end, z, end_z) if start < end else (end, start, end_z, z)
    for i in range(n):
        s = lo+(hi-lo)*(i+.5)/n
        t = z0+(z1-z0)*(i+.5)/n
        d = (hi-lo)/n*.36
        m.tri(w.pt(s-d, t, .12), w.pt(s, t-.75, .12), w.pt(s+d, t, .12), TRIM)


def run(m, x, sign):
    """A long wall facing east or west, with a function from Y to its distance."""
    if sign > 0:
        return m.wall((x, -40), (x, 40)), lambda y: y+40
    return m.wall((-x, 40), (-x, -40)), lambda y: 40-y


def entrance(m, w, s, width, h, depth):
    """Gabled stone doorway standing in front of a wall."""
    half = width/2
    eave = h*.6
    front = [(-half, 0), (half, 0), (half, eave), (0, h), (-half, eave)]
    pts = [w.pt(s+x, z, depth) for x, z in front]
    for b, c in zip(pts[1:], pts[2:]):
        m.tri(pts[0], b, c, STONE)
    back = [w.pt(s+x, z, 0) for x, z in front]
    m.quad(pts[1], back[1], back[2], pts[2], STONE)
    m.quad(back[0], pts[0], pts[4], back[4], STONE)
    m.quad(pts[2], back[2], back[3], pts[3], COPPER)
    m.quad(pts[3], back[3], back[4], pts[4], COPPER)
    n = 4 if m.detail else 1
    inner = width*.58
    if m.detail:
        lancet(w, s, .3, inner+1.0, eave+.75, TRIM, depth+.07, n)
        lancet(w, s, .3, inner+.5, eave+.4, STONE, depth+.14, n)
        for a, b in ((pts[2], pts[3]), (pts[3], pts[4])):
            m.beam(a, b, .17, TRIM, 4)
    lancet(w, s, .3, inner, eave, DOOR, depth+.21, n)
    finial(m, *w.xy(s, depth-.15), h-.1, .2)


# The church

def nave(m):
    eave, ridge = 18.5, 24.5
    m.quad((NAVE, SOUTH, 9), (NAVE, NORTH, 9), (NAVE, NORTH, eave), (NAVE, SOUTH, eave), BRICK)
    m.quad((-NAVE, NORTH, 9), (-NAVE, SOUTH, 9), (-NAVE, SOUTH, eave), (-NAVE, NORTH, eave), BRICK)
    over, low = NAVE+.4, eave-.15
    for sign in (1, -1):
        face(m, [(sign*over, SOUTH, low), (sign*over, NORTH, low), (0, NORTH, ridge), (0, SOUTH, ridge)],
             COPPER, (sign, 0, 1))
        w, at = run(m, NAVE, sign)
        w.box(at(2.3), eave-.5, NORTH-SOUTH, .5, .42, TRIM, .12)
        for i in range(6):
            y = -11.9+5.68*i
            if i < 1:
                y = -12.3
            triplet(m, w, at(y), 14.7, 1.05, .62, 2.35, 1.75, (3, i, sign+1), False)
            if m.detail:
                corbels(m, w, at(y)-2, at(y)+2, 17.95, .5)
                for edge in (-2.75, 2.75):
                    w.panel(at(y)+edge, 14, .5, 4, SHADE, .1)
    m.beam((0, SOUTH, ridge), (0, NORTH, ridge), .13, SEAM, 4)
    # Gable walls rise a little over the roof.
    for y, out in ((NORTH, 1), (SOUTH, -1)):
        t = .45
        for d in (0, t):
            yy = y+out*d
            face(m, [(-NAVE-.25, yy, 9), (NAVE+.25, yy, 9), (NAVE+.25, yy, eave+.5),
                     (0, yy, ridge+.75), (-NAVE-.25, yy, eave+.5)], BRICK, (0, out if d else -out, 0))
        for sign in (1, -1):
            x = sign*(NAVE+.25)
            face(m, [(x, y, eave+.5), (x, y+out*t, eave+.5), (0, y+out*t, ridge+.75), (0, y, ridge+.75)],
                 STONE, (0, 0, 1))
            face(m, [(x, y, 9), (x, y+out*t, 9), (x, y+out*t, eave+.5), (x, y, eave+.5)],
                 BRICK, (sign, 0, 0))
        if m.detail:
            for sign in (1, -1):
                m.beam((sign*(NAVE+.25), y+out*t/2, eave+.55), (0, y+out*t/2, ridge+.8), .24, TRIM, 4)
    finial(m, 0, NORTH+.2, ridge+.7, .36)
    m.box(0, NORTH+.2, ridge+1.35, .9, .2, .24, STONE)
    for sign in (1, -1):
        m.box(sign*(NAVE+.1), NORTH+.1, 14, 1.35, 1.35, 6.2, BRICK, top=STONE, bottom=False)


def aisles(m):
    eave, top = 10.6, 14.1
    for sign in (1, -1):
        w, at = run(m, SIDE, sign)
        x, inner = sign*SIDE, sign*NAVE
        face(m, [(x, -15, 0), (x, NORTH, 0), (x, NORTH, eave), (x, -15, eave)], BRICK, (sign, 0, 0))
        face(m, [(inner, NORTH, 0), (x, NORTH, 0), (x, NORTH, eave), (inner, NORTH, top)], BRICK, (0, 1, 0))
        face(m, [(sign*(SIDE+.4), -15, eave-.2), (sign*(SIDE+.4), NORTH, eave-.2),
                 (inner, NORTH, top), (inner, -15, top)], COPPER, (sign, 0, 2))
        w.box(at(3.5), eave-.62, 37, .5, .4, TRIM, .12)
        w.box(at(3.5), 0, 37, .5, .95, STONE, .1)
        bays = [-12.3, -6.75, -1.2, 13.0, 18.85]
        for i, y in enumerate(bays):
            triplet(m, w, at(y), 2.55, 1.18, .82, 6.4, 4.9, (1, i, sign+1))
            corbels(m, w, at(y)-2.0, at(y)+2.0, eave-.62)
        for y in (-9.5, -3.95, 15.95):
            buttress(m, w, at(y), eave)
        turret(m, sign*(SIDE+.15), NORTH, .95, 9.2, 14.6, 18.4)


def cross_porch(m, sign, y0, y1, apex, eave, radius, neck, top, key, door):
    """A gabled bay facing the side lawns between two turrets."""
    w, at = run(m, PORCH, sign)
    y = (y0+y1)/2
    x = sign*PORCH
    face(m, [(x, y0, 0), (x, y1, 0), (x, y1, eave), (x, y, apex), (x, y0, eave)], BRICK, (sign, 0, 0))
    for yy, out in ((y0, -1), (y1, 1)):
        face(m, [(x, yy, 0), (sign*(SIDE-.1), yy, 0), (sign*(SIDE-.1), yy, eave), (x, yy, eave)],
             BRICK, (0, out, 0))
        # Each roof slope runs in until it meets the lean-to roof behind.
        rx = sign*(SIDE+.4)
        inside = sign*(NAVE+.1)
        face(m, [(x, yy, eave-.05), (x, y, apex-.25), (inside, y, apex-.25), (rx-sign*.7, yy, eave-.05)],
             COPPER, (0, out, 1))
        m.beam((x, yy, eave+.05), (x, y, apex+.05), .26, STONE, 4)
        turret(m, x, yy, radius, eave-1.6, neck, top)
    finial(m, x, y, apex+.1, .3)
    s = at(y)
    if m.detail:
        lancet(w, s, door+.2, 4.5, apex-door-1.2, SHADE, .06, 4)
    triplet(m, w, s, door+.7, 1.15, .84, apex-door-2.6, apex-door-4.2, key, False)
    entrance(m, w, s, 4.1, door+.35, 1.15)
    m.light(*w.xy(s, 2.2), 2.4, 6, "ffd09a")


def corner_porches(m):
    """The blocks beside the tower, with raked parapets to King Street."""
    y0, y1 = -22.9, -15
    for sign in (1, -1):
        # South wall climbs from the turret to the tower.
        low, high = 11.2, 18.0
        x0, x1 = sign*3.6, sign*(PORCH-.1)
        face(m, [(x0, y0, 0), (x1, y0, 0), (x1, y0, low), (x0, y0, high)], BRICK, (0, -1, 0))
        face(m, [(x0, y0+.4, high-1.5), (x1, y0+.4, low-1.5), (x1, y0+.4, low), (x0, y0+.4, high)],
             BRICK, (0, 1, 0))
        face(m, [(x0, y0, high), (x1, y0, low), (x1, y0+.4, low), (x0, y0+.4, high)], STONE, (0, 0, 1))
        face(m, [(x0, y0+.4, high-.55), (sign*(PORCH-.1), y0+.4, low-.55),
                 (sign*(PORCH-.1), y1, low-.55), (x0, y1, high-.55)], COPPER, (sign, 0, 2))
        face(m, [(sign*NAVE, y1, 9), (sign*(PORCH-.1), y1, 9), (sign*(PORCH-.1), y1, low-.55),
                 (sign*NAVE, y1, 15.0)], BRICK, (0, 1, 0))
        # The front triplet sits in a tall brick arch.
        w = m.wall((-20, y0), (20, y0))
        s = 20+sign*9.4
        if m.detail:
            lancet(w, s, 2, 5.3, 9.6, SHADE, .06, 5)
        triplet(m, w, s, 2.6, 1.3, .92, 7.4, 5.4, (5, sign+1))
        w.box(20+sign*9.2, 0, 8.6, .5, .95, STONE, .1)
        corbels(m, w, 20+sign*5.7, 20+sign*13.4, 16.05, .75, 11.15)
        cross_porch(m, sign, y0, y1, 16.6, 11.0, 1.15, 18.6, 23.4, (7, sign+1), 6.3)
        cross_porch(m, sign, 2.0, 9.7, 14.4, 9.6, .95, 14.4, 18.2, (9, sign+1), 5.6)


def chancel(m):
    ring = [(NAVE, NORTH), (NAVE, 28.5), (3.8, 31.9), (-3.8, 31.9), (-NAVE, 28.5), (-NAVE, NORTH)]
    eave, ridge = 16.0, 21.0
    for a, b in zip(ring, ring[1:]):
        m.quad((*a, 0), (*b, 0), (*b, eave), (*a, eave), BRICK)
    edge = [(x*1.04, y+(.35 if y > 23 else 0)) for x, y in ring]
    peak = (0, 26.6, ridge)
    for i, (a, b) in enumerate(zip(edge, edge[1:])):
        out = ((a[0]+b[0])/2, (a[1]+b[1])/2-25, 8)
        if i in (0, 4):
            north, south = (b, a) if i == 0 else (a, b)
            face(m, [(*south, eave), (*north, eave), peak, (0, NORTH, ridge)], COPPER, out)
        else:
            face(m, [(*a, eave), (*b, eave), peak], COPPER, out)
        if m.detail and i:
            m.beam((*a, eave+.05), peak, .1, SEAM, 4)
    m.beam((0, NORTH, ridge), peak, .11, SEAM, 4)
    for i, (a, b) in enumerate(zip(ring, ring[1:])):
        w = m.wall(a, b)
        w.box(w.length/2, eave-.5, w.length+.2, .5, .4, TRIM, .1)
        w.box(w.length/2, 0, w.length+.1, .4, .95, STONE, .06)
        if i in (0, 4):
            triplet(m, w, w.length/2+(1.1 if i == 0 else -1.1)*0, 9.0, 1.05, .72, 5.6, 4.4, (11, i))
        else:
            triplet(m, w, w.length/2, 5.4 if i == 2 else 6.2, 1.15, .8, 8.8 if i == 2 else 7.6, 6.4, (11, i))
        corbels(m, w, .5, w.length-.5, eave-.55)
    # Low vestries fill the corners beside the chancel.
    for sign in (1, -1):
        x, inner, end = sign*12.5, sign*NAVE, 27.7
        low, high = 6.0, 11.2
        face(m, [(x, NORTH, 0), (x, end, 0), (x, end, low), (x, NORTH, low)], BRICK, (sign, 0, 0))
        face(m, [(x, end, 0), (inner, end, 0), (inner, end, high), (x, end, low)], BRICK, (0, 1, 0))
        face(m, [(sign*12.8, NORTH, low-.15), (sign*12.8, end, low-.15), (inner, end, high), (inner, NORTH, high)],
             COPPER, (sign, 0, 1))
        m.beam((x, end, low+.15), (inner, end, high+.15), .24, STONE, 4)
        w, at = run(m, 12.5, sign)
        entrance(m, w, at(25), 2.4, 4.6, .35)
        m.box(sign*12.4, end, 0, 1.2, 1.2, 7.0, BRICK, top=STONE, bottom=False)
        point(m, rectangle(sign*12.4, end, 1.35, 1.35), 7.0, 9.6, STONE)


# The tower and spire

def pier(sx, sy, p, w=1.25):
    """A pair of buttresses at right angles with the open corner between them."""
    shape = [(-w, -w), (p, -w), (p, 0), (0, 0), (0, p), (-w, p)]
    ring = [(sx*(CORE+u), TOWER+sy*(CORE+v)) for u, v in shape]
    return ring if sx*sy > 0 else ring[::-1]


def corner(m, sx, sy):
    steps = [(0, 12.4, 2.0), (13.4, 26.6, 1.6), (28.2, 41.0, 1.15), (42.0, 53.0, .8)]
    for i, (z, top, p) in enumerate(steps):
        tube(m, pier(sx, sy, p), z, top, BRICK)
        if i+1 < len(steps):
            after = steps[i+1]
            tube(m, pier(sx, sy, p), top, after[0], TRIM, pier(sx, sy, after[2]))
    # Gabled heads, then an octagonal pinnacle.
    x, y = sx*(CORE-.2), TOWER+sy*(CORE-.2)
    head = rectangle(x, y, 1.66, 1.66)
    tube(m, rectangle(sx*(CORE-.72), TOWER+sy*(CORE-.72), 1.3, 1.3), 51.6, 53.4, TRIM, head)
    tube(m, pier(sx, sy, .8), 53, 53.9, TRIM, pier(sx, sy, .25, 1.05))
    tube(m, head, 53.4, 56.1, BRICK)
    if m.detail:
        for a, b in zip(head, head[1:]+head[:1]):
            mid = ((a[0]+b[0])/2, (a[1]+b[1])/2)
            m.tri((*a, 55.7), (*b, 55.7), (*mid, 57.3), STONE)
        tube(m, pier(sx, sy, 2.2), 0, 1.3, STONE, pier(sx, sy, 2.02))
        for z, p in ((7.6, 2.08), (47.5, .9)):
            tube(m, pier(sx, sy, p), z, z+.35, TRIM)
        for u, v in ((1.62, -.62), (-.62, 1.62)):
            # Small stone gables mark the second stage.
            cx, cy = sx*(CORE+u), TOWER+sy*(CORE+v)
            along = (0, .75) if u > 0 else (.75, 0)
            out = (sx*.09, 0) if u > 0 else (0, sy*.09)
            a, b = [(cx+k*along[0]+out[0], cy+k*along[1]+out[1]) for k in (-1, 1)]
            face(m, [(*a, 26.2), (*b, 26.2), (cx+out[0], cy+out[1], 28.3)], STONE, (*out, 0))
    point(m, rectangle(x, y, 1.74, 1.74), 56.1, 57.5, TRIM)
    neck = circle(x, y, .52, 6)
    tube(m, neck, 56.4, 58.9, STONE)
    if m.detail:
        tube(m, neck, 58.9, 59.1, TRIM, circle(x, y, .66, 6))
    point(m, circle(x, y, .66, 6), 59.1 if m.detail else 58.9, 61.9, STONE)
    finial(m, x, y, 61.5, .24)
    # Copper struts tie each pinnacle back to the spire.
    m.beam((x, y, 56.4), (sx*2.0, TOWER+sy*2.0, 57.9), .17, SEAM, 4)


def clock(m, w, s, z, r):
    """A plain dial with strokes, without numerals."""
    n = 24 if m.detail else 12
    hub = w.pt(s, z, .26)

    def at(a, d, out=.26):
        return w.pt(s+d*sin(a), z+d*cos(a), out)
    for i in range(n):
        a, b = i*tau/n, (i+1)*tau/n
        m.tri(hub, at(b, r), at(a, r), DIAL)
        m.quad(at(a, r, .3), at(b, r, .3), at(b, r*1.17, .3), at(a, r*1.17, .3), TRIM)
    for a, length, half in ((10.15*tau/12, .55, .1), (1.8*tau/12, .82, .075)):
        c, d = cos(a)*half, sin(a)*half
        tip = at(a, r*length, .36)
        m.tri(w.pt(s-c, z+d, .36), w.pt(s+c, z-d, .36), tip, LOUVRE)
        m.tri(w.pt(s+c, z-d, .36), w.pt(s-c, z+d, .36), tip, LOUVRE)
    if m.detail:
        for i in range(12):
            a = i*tau/12
            c, d = cos(a)*.055, sin(a)*.055
            p, q = at(a, r*.72, .33), at(a, r*.93, .33)
            x, y = w.cs, w.sn
            m.quad((p[0]+x*c, p[1]+y*c, p[2]-d), (p[0]-x*c, p[1]-y*c, p[2]+d),
                   (q[0]-x*c, q[1]-y*c, q[2]+d), (q[0]+x*c, q[1]+y*c, q[2]-d), LOUVRE)


def tower(m):
    body = rectangle(0, TOWER, CORE*2, CORE*2)
    tube(m, body, 0, 51.2, BRICK)
    m.cap(body, 51.2, SEAM)
    n = 4 if m.detail else 1
    for side, w in enumerate(m.walls(body)):
        s = w.length/2
        north = side == 2
        if not north:
            # Great traceried window.
            base = 11.4 if side == 0 else 18.6
            tall = 26.3-base
            if m.detail:
                lancet(w, s, base-.2, 4.5, tall+.7, TRIM, .1, n)
                lancet(w, s, base-.1, 3.9, tall+.3, STONE, .2, n)
            for i in (-1, 1):
                lancet(w, s+i*.82, base, 1.35, tall-2.6, GLOW if occupied(13, side, i+1) else PANE, .32, n)
            ring = [w.pt(s+.72*sin(tau*i/8), base+tall-1.75+.72*cos(tau*i/8), .32) for i in range(8)][::-1]
            for b, c in zip(ring[1:], ring[2:]):
                m.tri(ring[0], b, c, PANE)
        # Blind arcade under the belfry sill.
        w.box(s, 28.3, 5.0, .5, .35, TRIM, .1)
        for i in range(5):
            if m.detail:
                lancet(w, s-1.96+i*.98, 29.3, .8, 2.7, STONE, .08, 2)
            lancet(w, s-1.96+i*.98, 29.4, .48, 2.3, SHADE if m.detail else TRIM, .16, 2 if m.detail else 1)
        a, b = w.pt(s-2.5, 32.9, .55), w.pt(s+2.5, 32.9, .55)
        m.quad(a, b, w.pt(s+2.5, 34.1, .02), w.pt(s-2.5, 34.1, .02), COPPER)
        # Three tall louvred openings.
        for i in (-1, 0, 1):
            t = s+i*1.55
            if m.detail:
                lancet(w, t, 34.5, 1.5, 10.6, STONE, .1, n)
            lancet(w, t, 34.6, 1.0, 10.0, LOUVRE, .2, n)
            if m.detail:
                for k in range(7):
                    w.panel(t, 35.4+k*1.12, .98, .24, SHADE, .27)
        if m.detail:
            for i in (-1.5, -.5, .5, 1.5):
                w.box(s+i*1.55, 34.4, .2, .3, 8.2, STONE, .22)
        w.box(s, 46.5, 5.1, .55, .4, TRIM, .12)
        corbels(m, w, s-2.4, s+2.4, 46.5, .6)
        # Clock gable.
        gable = [(-2.55, 46.9), (2.55, 46.9), (2.55, 49.6), (0, 53.5), (-2.55, 49.6)]
        pts = [w.pt(s+x, z, .14) for x, z in gable]
        rear = [w.pt(s+x, z, -.5) for x, z in gable]
        for ring, tint in ((pts, BRICK), (rear[::-1], SHADE)):
            for b, c in zip(ring[1:], ring[2:]):
                m.tri(ring[0], b, c, tint)
        for a, b in ((2, 3), (3, 4)):
            m.quad(pts[a], rear[a], rear[b], pts[b], STONE)
            if m.detail:
                m.beam(pts[a], pts[b], .15, TRIM, 4)
        clock(m, w, s, 49.4, 1.32)
        x, y = w.xy(s, 2.6)
        if not north:
            m.light(x, y, 30, 9, "ffd9a4")
        m.light(x, y, 45, 8, "ffd9a4")
    for sx in (1, -1):
        for sy in (1, -1):
            corner(m, sx, sy)


def spire(m):
    foot, tip, r0 = 50.8, 90.6, 3.75
    phase = pi/8

    def r(z):
        return .1+(r0-.1)*(tip-z)/(tip-foot)

    def ring(z, k=0):
        return circle(0, TOWER, r(z)+k, 8, phase)

    tube(m, ring(foot), foot, tip, SPIRE, ring(tip))
    for z in (64.2, 75.2):
        tube(m, ring(z, .02), z-.35, z, SEAM, ring(z, .3))
        tube(m, ring(z, .3), z, z+.4, SEAM)
        m.cap(ring(z, .3), z+.4, SEAM)
    # Gabled lucarnes on the four main faces, smaller toward the top.
    for z, width, h in ((54.2, 1.35, 4.6), (65.6, .85, 2.7), (76.4, .5, 1.6)):
        for i in range(4):
            a = i*pi/2
            c, s = cos(a), sin(a)
            d = r(z)*cos(pi/8)

            def at(u, out, t):
                return (c*(d+out)-s*u, TOWER+s*(d+out)+c*u, t)
            eave = z+h*.55
            half = width/2
            out = .26
            front = [at(-half, out, z), at(half, out, z), at(half, out, eave), at(0, out, z+h), at(-half, out, eave)]
            deep = -(r0-.1)*h/(tip-foot)-.25
            back = [at(-half, deep, z), at(half, deep, z), at(half, deep, eave), at(0, deep, z+h), at(-half, deep, eave)]
            for b, e in zip(front[1:], front[2:]):
                m.tri(front[0], b, e, SPIRE)
            for j, k in ((1, 2), (2, 3), (3, 4), (4, 0)):
                m.quad(front[j], back[j], back[k], front[k], SEAM if j in (2, 3) else SPIRE)
            if m.detail or h > 4:
                g = half*.55
                face(m, [at(-g, out+.08, z+.25), at(g, out+.08, z+.25), at(g, out+.08, eave-.1),
                         at(0, out+.08, eave+g*1.5), at(-g, out+.08, eave-.1)], LOUVRE, (c, s, 0))
    if m.detail:
        # Crocketed ribs along the eight edges.
        for i in range(8):
            a = phase+i*tau/8
            def rib(z, k=.03):
                return ((r(z)+k)*cos(a), TOWER+(r(z)+k)*sin(a), z)
            m.beam(rib(foot+.4), rib(tip-.4), .1, SEAM, 3, .05)
            for j in range(13):
                z = 56+j*2.55
                x, y, _ = rib(z, .16)
                point(m, circle(x, y, .17, 3, a), z, z+.42, SEAM)
    m.column(0, TOWER, tip-.5, .3, .5, SEAM, 6)
    m.beam((0, TOWER, tip-.2), (0, TOWER, 92.9), .09, SEAM, 4)
    m.beam((-.72, TOWER, 92.0), (.72, TOWER, 92.0), .08, SEAM, 4)


def front(m):
    """The main door projects from the foot of the tower."""
    w = m.wall((-10, TOWER-CORE), (10, TOWER-CORE))
    entrance(m, w, 10, 5.0, 11.0, 3.05)
    x, y = 2.55, TOWER-CORE-2.75
    for sign in (1, -1):
        ring = circle(sign*x, y, .62, 8, pi/8)
        tube(m, ring, 0, 6.8, STONE)
        point(m, circle(sign*x, y, .74, 8, pi/8), 6.8, 10.2, STONE)
        finial(m, sign*x, y, 9.9, .2)
    y0 = TOWER-CORE-3.05
    for i in range(3 if m.detail else 1):
        m.box(0, y0-.75+i*.25, 0, 5.4-i*.3, 1.5-i*.5, .14*(i+1), PATH, bottom=False)
    m.box(0, (-30.4-37)/2+.55, 0, 3.4, 7.7, .05, PATH, bottom=False)
    m.light(0, y0-1.6, 3, 8, "ffd09a")


def build(m):
    nave(m)
    aisles(m)
    corner_porches(m)
    chancel(m)
    tower(m)
    spire(m)
    front(m)
    for x, y, h in ((18.6, 13.5, 10.5), (19, -6.5, 10), (-19, 27, 9), (10.5, -33, 8.5)):
        m.tree(x, y, 0, h, "maple")
