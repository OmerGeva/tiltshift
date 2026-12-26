"""Twin tiled spires and flying buttresses on Wodehouse Road, Colaba."""
from math import cos, hypot, pi, sin
from art import ashlar, circle, glass, metal, pavers, rectangle, shingle, warm

# The street is on -Y. The nave runs back along +Y to a half-hexagon apse.
PLACE = dict(name="Cathedral of the Holy Name", at=[72.83065911, 18.92339835], angle=-140.08,
             group="landmark", detail=62, view=[0, -3, 14, 18.75, 57, 172],
             anchor=[0, -14.6, 39],
             replace=[[(-9.4, -15.5), (9.4, -15.5), (9.4, 16.6), (3.9, 16.6), (3.9, 19.5), (-9.4, 19.5)]],
             lot=dict(ground=[(-11.2, -23.1), (11.2, -23.1), (11.2, 18.4), (5.6, 22.6), (-5.6, 22.6), (-11.2, 18.4)],
                      surface="plaza"))

BASALT = ashlar("8a867d")      # dark rubble between pale joints
DRESSED = ashlar("9e998e")     # squared quoins and piers
TRIM = "e3dccd"                # white stone surrounds and copings
TILE = shingle("94493e")       # Mangalore tile
LEAD = "9a958b"
PANE = glass("49606b")
DARK = glass("2b3038")
LOUVRE = "57483f"
DOOR = "50372a"
CROSS = metal("c9bd9d")

FRONT, BACK = -17.45, 17.45
HALF = 9.15                    # 60 ft overall
NAVE = 5.1                     # half width outside
EAVE, RIDGE = 14.7, 21.34      # 70 ft ridge
AISLE = 7.7
TOWER_Y, TOWER_W = -14.75, 5.4
TOWER_X = 6.65
APSE = [(NAVE, BACK), (2.55, 21.87), (-2.55, 21.87), (-NAVE, BACK)]
BAYS = [-9.1, -3.3, 2.5, 8.3]  # centres of the four bays behind the towers
PIERS = [-6.2, -.4, 5.4, 11.2]


def slab(m, points, y0, y1, tint, side=1):
    """Extrude a convex X-Z outline along Y. Points run counterclockwise from the street."""
    if side < 0:
        points = [(-x, z) for x, z in reversed(points)]
    a = [(x, y0, z) for x, z in points]
    b = [(x, y1, z) for x, z in points]
    for i in range(1, len(a)-1):
        m.tri(a[0], a[i], a[i+1], tint)
        m.tri(b[0], b[i+1], b[i], tint)
    for i in range(len(a)):
        j = (i+1) % len(a)
        m.quad(a[i], b[i], b[j], a[j], tint)


def ogive(width, spring, apex, n):
    """Left springing to right springing of a pointed arch, relative to its centre."""
    left = []
    for i in range(n+1):
        t = i/n
        left.append((-width/2*cos(t*pi/2)**.8 if i < n else 0, spring+(apex-spring)*sin(t*pi/2)**.92 if i else spring))
    return left+[(-x, z) for x, z in reversed(left[:-1])]


def lancet(w, s, z, width, h, tint=PANE, frame=.2, out=.05, mullion=False):
    """A pointed opening with a pale surround."""
    m, n = w.model, 3 if w.model.detail else 1
    rise = min(width*.9, h*.5)
    path = [(-width/2, z)]+ogive(width, z+h-rise, z+h, n)+[(width/2, z)]
    centre = w.pt(s, z, out)
    for (a, b), (c, d) in zip(path, path[1:]):
        if hypot(a-c, b-d) > .01:
            m.tri(centre, w.pt(s+c, d, out), w.pt(s+a, b, out), tint)
    if frame and m.detail:
        k = (width+2*frame)/width
        for (a, b), (c, d) in zip(path, path[1:]):
            def outer(x, y):
                return w.pt(s+x*k, y if y == z else y+frame*(1.3 if x == 0 else .6), out+.05)
            m.quad(w.pt(s+a, b, out+.05), w.pt(s+c, d, out+.05), outer(c, d), outer(a, b), TRIM)
        w.box(s, z-.2, width+2*frame+.16, .3, .2, TRIM, .06)
        if mullion:
            w.panel(s, z, .13, h-rise*.45, TRIM, out+.04)


def open_arch(w, s, width, spring, apex, top, half, thick, tint):
    """Wall around a real pointed opening, from its springing up to `top`."""
    m = w.model
    path = ogive(width, spring, apex, 5 if m.detail else 2)
    for (a, b), (c, d) in zip(path, path[1:]):
        m.quad(w.pt(s+a, b), w.pt(s+c, d), w.pt(s+c, top), w.pt(s+a, top), tint)
        m.quad(w.pt(s+a, b, -thick), w.pt(s+c, d, -thick), w.pt(s+c, d), w.pt(s+a, b), TRIM)
        if m.detail:
            k = 1.09
            m.quad(w.pt(s+a, b, .05), w.pt(s+c, d, .05), w.pt(s+c*k, d+.3, .05), w.pt(s+a*k, b+.3, .05), TRIM)
    for sign in (-1, 1):
        lo, hi = sorted((s+sign*width/2, s+sign*half))
        if hi-lo > .02:
            m.quad(w.pt(lo, spring), w.pt(hi, spring), w.pt(hi, top), w.pt(lo, top), tint)


def pinnacle(m, x, y, z, r, h):
    """A small gabled shaft and stone needle."""
    m.box(x, y, z, r*2, r*2, h*.42, DRESSED, top=False, bottom=False)
    m.prism(rectangle(x, y, r*2.4, r*2.4), z+h*.42, z+h, TRIM, cap=False, roof=rectangle(x, y, .06, .06))


def cross(m, x, y, z, h):
    m.box(x, y, z, .16, .16, h, CROSS, bottom=False)
    m.box(x, y, z+h*.56, h*.52, .14, .16, CROSS)


def balustrade(m, w, z, h, inset=0):
    """Pierced parapet read as a coping over short dark openings."""
    w.box(w.length/2, z, w.length, .26, h, DRESSED, -.13, TRIM)
    if m.detail:
        n = max(2, round((w.length-inset)/.62))
        for i in range(n):
            w.panel(inset/2+(w.length-inset)*(i+.5)/n, z+.2, .28, h-.42, DARK, .02)
        w.box(w.length/2, z+h-.16, w.length+.1, .42, .18, TRIM, -.13)


def tower(m, side):
    x, y, half = side*TOWER_X, TOWER_Y, TOWER_W/2
    plan = rectangle(x, y, TOWER_W, TOWER_W)
    m.prism(plan, 0, 16.7, BASALT, LEAD)
    for j, w in enumerate(m.walls(plan)):
        s = w.length/2
        outside = j == 0 or (j == 1) == (side > 0) and j != 2
        if outside:
            lancet(w, s, 1.5, 1.15, 4.4, PANE, .22)
            lit = j == 0 and side > 0
            lancet(w, s, 8.1, 1.9, 6.1, warm("a98e62") if lit else PANE, .28, mullion=True)
            if m.detail:
                w.box(s, 7.05, w.length+.1, .24, .26, TRIM, .02)
        if m.detail:
            w.box(s, 15.05, w.length+.1, .22, .22, TRIM, .02)
            for i in range(7):                       # small arcade under the parapet
                lancet(w, (i+.5)*w.length/7, 15.35, .36, .86, DARK, 0)
        balustrade(m, w, 16.7, 1.0, 1.1)
    for u, v in plan:                               # stepped corner buttresses
        sx, sy = (1 if u > x else -1), (1 if v > y else -1)
        if sx == side or sy < 0:
            m.box(u-sx*.35, v-sy*.35, 0, 1.3, 1.3, 9.2, DRESSED, top=TRIM, bottom=False)
            m.box(u-sx*.4, v-sy*.4, 9.2, 1.06, 1.06, 7.5, DRESSED, top=False, bottom=False)
        pinnacle(m, u-sx*.4, v-sy*.4, 16.7, .48, 3.0)
    # Octagonal belfry over the square stage.
    ring = circle(x, y, 2.62, 8, pi/8)
    m.prism(ring, 16.7, 25.4, BASALT, cap=False)
    for j, w in enumerate(m.walls(ring)):
        s = w.length/2
        if j % 2:
            lancet(w, s, 18.0, 1.05, 4.6, LOUVRE, .24)
            if m.detail:
                for i in range(6):
                    w.box(s, 18.3+i*.56, .98, .1, .09, "80705f", .07)
        else:                                       # sloping broaches at the diagonals
            a, b = w.pt(.05, 17.6, .62), w.pt(w.length-.05, 17.6, .62)
            m.tri(a, b, w.pt(s, 21.2, .02), DRESSED)
            m.tri(w.pt(0, 17.6), a, w.pt(s, 21.2, .02), DRESSED)
            m.tri(b, w.pt(w.length, 17.6), w.pt(s, 21.2, .02), DRESSED)
        if m.detail:
            w.box(s, 23.55, w.length+.08, .16, .2, TRIM, .02)
            w.box(s, 24.45, w.length+.08, .16, .16, TRIM, .02)
    eave = circle(x, y, 2.98, 8, pi/8)
    m.prism(ring, 25.4, 25.75, TRIM, cap=False, roof=eave)
    m.prism(eave, 25.75, 26.1, DRESSED, TRIM)
    # The spire springs just inside the cornice.
    base = circle(x, y, 2.7, 8, pi/8)
    m.prism(base, 26.1, 36.35, TILE, cap=False, roof=circle(x, y, .1, 8, pi/8))
    for j, w in enumerate(m.walls(base)):
        if j % 2:
            s = w.length/2
            slab_front = [w.pt(s-.42, 26.5, .08), w.pt(s+.42, 26.5, .08), w.pt(s+.42, 27.6, .08),
                          w.pt(s, 28.6, .08), w.pt(s-.42, 27.6, .08)]
            back = [w.pt(s-.42, 27.6, -.75), w.pt(s, 28.6, -.95), w.pt(s+.42, 27.6, -.75)]
            for i in range(1, 4):
                m.tri(slab_front[0], slab_front[i], slab_front[i+1], TRIM)
            m.quad(slab_front[2], back[2], back[1], slab_front[3], TILE)
            m.quad(slab_front[3], back[1], back[0], slab_front[4], TILE)
            m.tri(slab_front[1], back[2], slab_front[2], TRIM)
            m.tri(slab_front[4], back[0], slab_front[0], TRIM)
            if m.detail:
                lancet(w, s, 26.65, .46, 1.2, LOUVRE, 0, .11)
    if m.detail:
        for i in range(8):
            a, b = base[i], circle(x, y, .1, 8, pi/8)[i]
            m.wire((*a, 26.15), (*b, 36.35), .055, "b0695a")
    m.column(x, y, 36.2, .2, .34, TRIM, 6)
    cross(m, x, y, 36.5, 1.3)


def nave(m):
    y0 = FRONT+.35
    body = [(-NAVE, y0), (NAVE, y0)]+APSE
    m.prism(body, 0, EAVE, BASALT, cap=False)
    if m.detail:
        m.prism([(x*1.035, y if y < BACK else y+.15) for x, y in body], EAVE-.3, EAVE, TRIM, TRIM)
    # Pierced parapet round the clerestory and the apse.
    for a, b in list(zip(body, body[1:]+body[:1]))[1:]:
        w = m.wall(a, b)
        if w.length < 10 or a[1] > y0+.1 or b[1] > y0+.1:
            balustrade(m, w, EAVE, .8)
    # Main roof, then three planes over the apse.
    e, z = NAVE-.2, EAVE+.06
    for s in (-1, 1):
        q = [(s*e, y0, z), (s*e, BACK, z), (0, BACK-.4, RIDGE), (0, y0, RIDGE)]
        m.quad(*(q if s > 0 else q[::-1]), TILE)
    hip = [(e, BACK), (2.42, 21.67), (-2.42, 21.67), (-e, BACK)]
    for a, b in zip(hip, hip[1:]):
        m.tri((*a, z), (*b, z), (0, BACK-.4, RIDGE), TILE)
    if m.detail:
        m.box(0, (y0+BACK-.4)/2, RIDGE-.06, .3, BACK-.4-y0, .16, "a65c4e", bottom=False)
    cross(m, 0, BACK-.4, RIDGE, 1.2)
    # Clerestory, one tall two-light window in each bay.
    for side in (-1, 1):
        w = m.wall((NAVE, y0), (NAVE, BACK)) if side > 0 else m.wall((-NAVE, BACK), (-NAVE, y0))
        for i, y in enumerate(BAYS+[14.2]):
            s = y-y0 if side > 0 else BACK-y
            lit = (i, side) in ((1, 1), (3, 1), (0, -1), (2, -1), (3, -1))
            lancet(w, s, 9.95, 1.75, 4.05, warm("a88d5f") if lit else PANE, .24, mullion=True)
    # Three stained windows above two small lights.
    for i, (a, b) in enumerate(zip(APSE, APSE[1:])):
        w = m.wall(a, b)
        lancet(w, w.length/2, 7.0, 1.3, 6.1, warm(("7b87a6", "b08c66", "8d7795")[i]), .28, mullion=True)
        if i != 1:
            lancet(w, w.length/2, 2.6, 1.4, 2.6, PANE, .2, mullion=True)
        if m.detail:
            w.box(w.length/2, 6.1, w.length, .2, .24, TRIM, .04)
    for x, y in APSE[1:3]:
        x, y = x*1.07, y+.12
        m.box(x, y, 0, .95, .95, 10.6, DRESSED, top=False, bottom=False)
        pinnacle(m, x, y, 10.6, .47, 2.6)


def aisles(m):
    y0 = TOWER_Y+TOWER_W/2-.05
    for side in (-1, 1):
        y1 = BACK if side < 0 else 14.55
        # Wall, and a tiled lean-to behind the parapet.
        slab(m, [(NAVE-.1, 0), (HALF, 0), (HALF, AISLE), (HALF-.3, AISLE), (NAVE-.1, 9.45)], y0, y1, BASALT, side)
        q = [(side*(HALF-.25), y0, AISLE+.06), (side*(HALF-.25), y1, AISLE+.06),
             (side*NAVE, y1, 9.56), (side*NAVE, y0, 9.56)]
        m.quad(*(q if side > 0 else q[::-1]), TILE)
        w = m.wall((HALF, y0), (HALF, y1)) if side > 0 else m.wall((-HALF, y1), (-HALF, y0))
        balustrade(m, w, AISLE, .85)
        if m.detail:
            w.box(w.length/2, AISLE-.3, w.length, .26, .24, TRIM, .04)
            w.box(w.length/2, .02, w.length, .3, .7, DRESSED, .06)
        for i, y in enumerate(BAYS+[13.0 if side > 0 else 14.4]):
            s = y-y0 if side > 0 else y1-y
            lit = (i+(side > 0)*2) % 4 == 1
            door = i in (0, 2)                      # doors opened in place of windows in 1950
            lancet(w, s, .15 if door else 2.0, 1.7, 5.3 if door else 3.7,
                   warm("a5845a") if lit else (DOOR if door else PANE), .24, mullion=not door)
        for y in PIERS:
            # Two-stage pier, pinnacle and raking flyer to the clerestory wall.
            m.box(side*(HALF+.35), y, 0, 1.3, .92, 5.2, DRESSED, top=TRIM, bottom=False)
            m.box(side*(HALF+.05), y, 5.2, .9, .82, 4.9, DRESSED, top=False, bottom=False)
            pinnacle(m, side*(HALF+.05), y, 10.1, .42, 2.9)
            slab(m, [(NAVE-.05, 11.7), (HALF-.3, 8.9), (HALF-.3, 10.0), (NAVE-.05, 13.2)], y-.26, y+.26, DRESSED, side)
            m.box(side*(NAVE+.06), y, 13.2, .36, .5, 2.7, DRESSED, top=TRIM, bottom=False)
            if m.detail:
                m.prism(rectangle(side*(NAVE+.06), y, .4, .4), 15.9, 16.5, TRIM, cap=False, roof=rectangle(side*(NAVE+.06), y, .05, .05))
                slab(m, [(NAVE-.05, 13.2), (HALF-.3, 10.0), (HALF-.3, 10.16), (NAVE-.05, 13.38)], y-.34, y+.34, TRIM, side)
        end = m.wall((HALF, y1), (NAVE, y1)) if side > 0 else m.wall((-NAVE, y1), (-HALF, y1))
        lancet(end, end.length/2, 2.4, 1.1, 3.3, PANE, .2)


def west_front(m):
    # A gable between the towers, with raised coping and a cross.
    g, top = 4.05, RIDGE+.55
    shoulder = 16.4
    slab(m, [(-g, 0), (g, 0), (g, shoulder), (0, top), (-g, shoulder)], FRONT, FRONT+.6, BASALT)
    for s in (-1, 1):
        slab(m, [(0, top-.08), (g+.05, shoulder-.08), (g+.05, shoulder+.28), (0, top+.28)],
             FRONT-.14, FRONT+.74, TRIM, s)
    cross(m, 0, FRONT+.3, top+.2, 1.5)
    w = m.wall((-g, FRONT), (g, FRONT))
    # Three grouped lights, taller in the middle, and a roundel in the gable.
    lancet(w, g, 8.5, 1.75, 5.7, warm("b39561"), .28, mullion=True)
    for s in (-1, 1):
        lancet(w, g+s*2.35, 8.5, 1.5, 4.3, PANE, .28, mullion=True)
    n = 16 if m.detail else 8
    for i in range(n):
        a, b = 2*pi*i/n, 2*pi*(i+1)/n
        def at(t, r, out):
            return w.pt(g+r*cos(t), 17.1+r*sin(t), out)
        m.tri(at(0, 0, .06), at(a, .82, .06), at(b, .82, .06), PANE)
        m.quad(at(a, .8, .1), at(a, 1.14, .1), at(b, 1.14, .1), at(b, .8, .1), TRIM)
    if m.detail:
        w.box(g, 14.9, 2*g, .2, .22, TRIM, .04)
        for t in (0, pi/2):
            w.model.beam(w.pt(g-.8*cos(t), 17.1-.8*sin(t), .1), w.pt(g+.8*cos(t), 17.1+.8*sin(t), .1), .06, TRIM, 4)
    # Main portal under the porch.
    lancet(w, g, .2, 3.0, 5.0, DOOR, .3)
    m.light(0, -19.8, 3.4, 6.5, "ffc98a")


def porch(m):
    x, y0, y1 = 5.45, -22.35, FRONT
    spring, apex, top = 2.9, 5.65, 6.6
    ring = [(-x, y1), (-x, y0), (x, y0), (x, y1)]
    front = m.wall(ring[1], ring[2])
    for s in (-1, 1):
        open_arch(front, x+s*2.6, 3.9, spring, apex, top, 2.85, .7, BASALT)
    for w in (m.wall(ring[0], ring[1]), m.wall(ring[2], ring[3])):
        open_arch(w, w.length/2, 3.2, spring, 5.4, top, w.length/2, .7, BASALT)
    m.cap(rectangle(0, (y0+y1)/2, 2*x, y1-y0), top, LEAD)
    m.quad((-x, y0, 6.0), (-x, y1, 6.0), (x, y1, 6.0), (x, y0, 6.0), "b9b1a0")
    for w in (front, m.wall(ring[0], ring[1]), m.wall(ring[2], ring[3])):
        balustrade(m, w, top, .95, .9)
        if m.detail:
            w.box(w.length/2, top-.2, w.length, .3, .22, TRIM, .04)
    for px, py in ((-x+.4, y0+.4), (0, y0+.4), (x-.4, y0+.4), (-x+.4, y1-.45), (x-.4, y1-.45)):
        m.box(px, py, 0, 1.12, 1.12, 7.5, DRESSED, top=False, bottom=False)
        m.box(px, py, spring-.24, 1.26, 1.26, .24, TRIM)
        # Gabled cap on every pier.
        slab(m, [(px-.66, 7.5), (px+.66, 7.5), (px, 8.65)], py-.62, py+.62, TRIM)
        if m.detail:
            lancet(m.wall((px-.5, py-.56), (px+.5, py-.56)), .5, 6.6, .42, .85, DARK, 0, .05)


def grounds(m):
    if m.detail:
        m.box(0, -19.9, .02, 9.0, 4.2, .1, pavers("c3bbaa"), bottom=False)
    for s in (-1, 1):
        for x in ((6.6, 10.6),):
            m.box(s*(x[0]+x[1])/2, -22.75, 0, x[1]-x[0], .3, .55, DRESSED, top=TRIM, bottom=False)
            if m.detail:
                for i in range(12):
                    m.box(s*(x[0]+.2+i*.33), -22.75, .55, .05, .05, .85, metal("34383a"), bottom=False)
                m.box(s*(x[0]+x[1])/2, -22.75, 1.36, x[1]-x[0], .06, .06, metal("34383a"))
    # Low frangipani either side of the porch, kept below the facade windows.
    m.tree(-8.2, -20.4, 0, 5.2, "plumeria")
    m.tree(8.4, -20.4, 0, 4.6, "plumeria")


def build(m):
    nave(m)
    aisles(m)
    west_front(m)
    for side in (-1, 1):
        tower(m, side)
    porch(m)
    grounds(m)
