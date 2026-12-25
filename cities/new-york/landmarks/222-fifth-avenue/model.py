"""A narrow 1912 loft front: a limestone frame around three storeys of bowed iron bays."""
from math import cos, sin, pi, tau
from art import ashlar, brick, glass, metal, warm, window

# +Y faces Fifth Avenue. +X runs south, so it is on the left seen from the street.
PLACE = dict(name="222 Fifth Avenue", at=[-73.98838041, 40.74383554], angle=-118.99,
             group="building", detail=60, view=[0, 17, 11.5, 20.65, 42, 316],
             anchor=[0, 12, 23.5], replace=[[0, 0, 5, 8]])

# Surveyed plan and roof levels.
HALF, FRONT, NOTCH, SIDE, REAR = 4.34, 19.07, 1.33, 6.43, -8.1
ROOF, WING = 21.94, 5.1
BACK = 18.35                     # Wall plane behind the glazing.

STONE, TRIM = ashlar("d3bfa8"), "dbc9b2"
SHADE = "a8927d"
IRON, IRON_LIT = metal("343b3c"), metal("596260")
SASH = metal("86a48a")
COPPER, PATINA = metal("4c5c54"), metal("8a9c82")
WOOD = "8a4227"
PANE = "35454c"
OPEN = 2.95                      # Half width of the iron opening.
BAY = 1.72                       # Iron columns either side of the double bay.


def build(m):
    front = m.wall((HALF, FRONT), (-HALF, FRONT))

    def block(a, b, y, y2, z, z2, paint, top=None):
        """a and b run left to right across the front, from its centre."""
        m.box(-(a+b)/2, (y+y2)/2, z, b-a, y2-y, z2-z, paint, top=top)

    def disc(wall, s, z, r, out, paint, n=8):
        c = wall.pt(s, z, out)
        p = [wall.pt(s+r*cos(tau*i/n), z+r*sin(tau*i/n), out) for i in range(n)]
        for i in range(n):
            m.tri(c, p[i], p[(i+1) % n], paint)

    shell(m)

    # Limestone frame. The opening runs unbroken from the second to fourth floor.
    for e in (-1, 1):
        a, b = sorted((e*OPEN, e*HALF))
        block(a, b, BACK, FRONT, 5.4, 16.9, STONE)
        # Shouldered architrave: stepped bands that widen into ears at the head.
        a, b = sorted((e*OPEN, e*(OPEN+.46)))
        block(a, b, FRONT, FRONT+.08, 6.35, 17.4, TRIM)
        a, b = sorted((e*(OPEN+.32), e*(OPEN+.46)))
        block(a, b, FRONT+.08, FRONT+.17, 6.35, 17.4, TRIM)
        a, b = sorted((e*(OPEN+.46), e*(OPEN+.68)))
        block(a, b, FRONT, FRONT+.16, 16.3, 17.4, TRIM)
        if m.detail:
            a, b = sorted((e*OPEN, e*(OPEN+.52)))
            block(a, b, FRONT, FRONT+.22, 6.22, 6.35, TRIM)
            a, b = sorted((e*(OPEN+.1), e*(OPEN+.14)))
            block(a, b, FRONT+.08, FRONT+.1, 6.45, 16.95, SHADE)
            disc(front, HALF+e*(OPEN+.57), 17.18, .13, .19, SHADE)
    block(-HALF, HALF, BACK, FRONT, 16.9, 18.15, STONE)
    block(-OPEN, OPEN, FRONT, FRONT+.08, 16.9, 17.4, TRIM)
    block(-OPEN-.46, OPEN+.46, FRONT+.08, FRONT+.17, 17.26, 17.4, TRIM)
    block(-HALF, HALF, FRONT, FRONT+.2, 17.86, 18.02, TRIM)
    block(-HALF, HALF, FRONT, FRONT+.3, 18.02, 18.15, TRIM)

    # Projecting bays. Each has four windows, two of them in the wide centre.
    for floor, (z, top, y, flat) in enumerate((
            (5.62, 9.25, 18.96, False), (10.1, 12.95, 18.96, False),
            (13.8, 16.9, 18.62, True))):
        side = 18.55
        plan = [(OPEN, side), (BAY, y), (-BAY, y), (-OPEN, side)]
        faces = [m.wall(a, b) for a, b in zip(plan, plan[1:])]
        m.box(0, BACK+.05, z-.2, 2*OPEN, .1, top-z+.2, IRON, top=False)
        bay = 0
        for wall, n in zip(faces, (1, 2, 1)):
            w = wall.length/n
            for i in range(n):
                s = w*(i+.5)
                on = (floor, bay) in ((0, 1), (1, 3), (2, 0), (2, 1))
                wall.panel(s, z, w, top-z, window("4c5554") if on else glass(PANE), 0)
                split = z+(top-z)*(.72 if floor == 0 else .5)
                for t in (s-w/2+.07, s+w/2-.07):
                    wall.box(t, z, .13, .09, top-z, SASH, .03)
                wall.box(s, split, w, .1, .1, SASH, .04)
                if m.detail:
                    wall.box(s, z, w, .12, .13, SASH, .05)
                    wall.box(s, top-.1, w, .1, .1, SASH, .04)
                bay += 1
        # Slender iron columns stand clear at the angles.
        cy = 19.03
        for x in (-BAY, BAY):
            m.column(x, cy, z, .085, top-z, IRON, 8 if m.detail else 5, cap=False)
            if m.detail:
                m.column(x, cy, z, .15, .16, IRON, 8, upper=.11)
                m.column(x, cy, z+.16, .11, .3, IRON, 8, upper=.085, cap=False)
                m.column(x, cy, top-.34, .115, .06, IRON_LIT, 8)
                m.box(x, cy, top-.14, .27, .25, .14, IRON)
                if flat:
                    m.box(x, cy+.05, top-.62, .18, .3, .42, IRON)
        if flat:
            block(-OPEN, OPEN, 18.5, 19.12, top-.12, top-.005, IRON)
        else:
            entablature(m, top, 10.1 if floor == 0 else 13.8, disc)
        if floor and m.detail:
            railing(m, z)

    # Fifth storey: four windows between five fluted Ionic piers.
    posts = (-3.52, -1.76, 0, 1.76, 3.52)
    m.box(0, 18.52, 18.15, 2*HALF, .1, 1.95, IRON, top=False)
    for i, u in enumerate(posts):
        a, b = u-.36, u+.36
        if i == 0: a = -HALF
        if i == 4: b = HALF
        block(a, b, BACK, FRONT, 18.15, 20.1, STONE)
        block(u-.25, u+.25, FRONT, FRONT+.13, 18.15, 19.86, TRIM)
        block(u-.32, u+.32, FRONT, FRONT+.2, 19.86, 20.1, TRIM)
        if m.detail:
            block(u-.31, u+.31, FRONT, FRONT+.2, 18.15, 18.3, TRIM)
            for k in range(4):
                front.panel(HALF+u-.165+.11*k, 18.38, .045, 1.42, SHADE, .145)
            for e in (-.23, .23):
                disc(front, HALF+u+e, 19.86, .115, .225, TRIM)
                disc(front, HALF+u+e, 19.86, .05, .24, SHADE, 6)
    for i in range(4):
        u = (posts[i]+posts[i+1])/2
        s = HALF+u
        front.panel(s, 18.2, 1.04, 1.9, window("4c5554") if i == 2 else glass(PANE), -.42)
        front.box(s, 19.1, 1.04, .1, .09, SASH, -.38)
        if m.detail:
            for e in (-.48, .48):
                front.box(s+e, 18.2, .08, .1, 1.9, SASH, -.38)
            front.box(s, 18.15, 1.04, .16, .1, SASH, -.36)

    # Limestone entablature, bracketed copper cornice and pierced parapet.
    block(-HALF, HALF, BACK, FRONT+.04, 20.1, 20.72, STONE)
    block(-HALF, HALF, BACK, FRONT-.12, 20.72, ROOF, TRIM, top="a9aaa5")
    block(-HALF, HALF, FRONT-.12, FRONT+.2, 20.72, 20.95, COPPER)
    block(-HALF, HALF, FRONT-.12, FRONT+.82, 21.16, 21.28, PATINA)
    block(-HALF, HALF, FRONT-.12, FRONT+.94, 21.28, 21.42, COPPER)
    block(-HALF, HALF, FRONT-.12, FRONT+.16, 20.95, 21.16, COPPER)
    for i in range(9):
        u = -4.0+i
        block(u-.17, u+.17, FRONT+.16, FRONT+.74, 20.93, 21.16, PATINA)
    if m.detail:
        block(-HALF, HALF, FRONT+.94, FRONT+.99, 21.36, 21.42, PATINA)
        for i in range(34):
            u = -4.2+i*8.4/33
            block(u-.055, u+.055, FRONT+.2, FRONT+.27, 20.76, 20.88, COPPER)
    parapet(m, front, posts, block)
    storefront(m, front, block, disc)


def shell(m):
    """Surveyed plan: long roof, rear widening and a low wing at the back."""
    ring = [(-HALF, REAR), (SIDE, REAR), (SIDE, NOTCH), (HALF, NOTCH),
            (HALF, BACK), (-HALF, BACK)]
    m.prism(ring, -.4, ROOF, brick("8b6656"), cap="a9aaa5")
    low = [(-HALF, -13.74), (3.55, -13.74), (3.55, -19.62), (SIDE, -19.62),
           (SIDE, REAR), (-HALF, REAR)]
    m.prism(low, -.4, WING, brick("80695c"), cap="83827c")
    # Rear lofts, visible above the low wing.
    rear = m.wall((-HALF, REAR), (SIDE, REAR))
    for floor in range(4):
        z = 6.55+floor*3.75
        for bay in range(4):
            s = 1.45+bay*2.62
            on = (floor, bay) in ((0, 2), (2, 1), (3, 3))
            rear.panel(s, z, 1.35, 2.15, window("4c5554") if on else glass(PANE), .04)
            if m.detail:
                rear.box(s, z-.14, 1.6, .2, .14, "a39a8c", .08)
                rear.panel(s, z+1.04, 1.35, .08, metal("6c7775"), .06)
    # Low party-wall copings leave the roof legible from above.
    for x, y, w, d in ((-HALF+.14, 5.1, .28, 26.4), (1.045, REAR+.14, 2*5.105, .28),
                       (SIDE-.14, -3.38, .28, 9.0), (5.385, NOTCH-.14, 1.81, .28)):
        m.box(x, y, ROOF, w, d, .38, "9b938a", top="b8b3aa", bottom=False)
    # The front two thirds is pale membrane. A darker deck lies behind it.
    m.box(1.045, -4.95, ROOF, 10.2-.36, 5.7, .06, "777b79", bottom=False)
    # Long dark skylight beside the south party wall.
    m.box(3.2, 9.0, ROOF, 1.7, 8.8, .3, metal("6d7472"), top=False, bottom=False)
    a = [(2.35, 4.6), (4.05, 4.6), (4.05, 13.4), (2.35, 13.4)]
    b = [(3.15, 5.3), (3.25, 5.3), (3.25, 12.7), (3.15, 12.7)]
    m.prism(a, ROOF+.3, ROOF+.75, glass("3a4c55"), cap=metal("6d7472"), roof=b)
    # Small mechanical units and vents. Sizes are estimates.
    for x, y, w, d, h in ((-2.8, 15.7, 1.1, .8, .8), (-1.3, 16.1, .9, .8, .7)):
        m.box(x, y, ROOF, w, d, h, metal("a9b0ae"), top=metal("7f8886"), bottom=False)
    if m.detail:
        for x, y, h in ((-3.1, 6.2, .7), (-1.2, .6, .5), (1.2, -5.2, .8)):
            m.column(x, y, ROOF, .13, h, metal("858c89"), 8)
            m.column(x, y, ROOF+h, .2, .08, metal("6a716f"), 8)
        for i in range(1, 8):
            y = 4.6+1.1*i
            m.beam((2.35, y, ROOF+.33), (3.15, min(12.7, max(5.3, y)), ROOF+.76), .025, metal("87918d"), 3)
            m.beam((4.05, y, ROOF+.33), (3.25, min(12.7, max(5.3, y)), ROOF+.76), .025, metal("87918d"), 3)
        for y in (0, 4, 14.3):
            m.box(-.9, y, ROOF, 6.2, .05, .015, "92948f", bottom=False)


def entablature(m, z, top, disc):
    """Iron frieze and sill that follow the canted bay."""
    def plan(d):
        return [(-OPEN, BACK), (OPEN, BACK), (OPEN, 18.6+d), (BAY, 19.02+d),
                (-BAY, 19.02+d), (-OPEN, 18.6+d)]
    m.prism(plan(.06), z, z+.13, IRON, bottom=True)
    m.prism(plan(0), z+.13, top-.22, IRON, cap=False)
    m.prism(plan(.12), top-.22, top-.1, IRON, bottom=True)
    m.prism(plan(.2), top-.1, top, IRON_LIT, cap=IRON, bottom=True)
    if m.detail:
        p = plan(0)[2:]
        for a, b, n in zip(p, p[1:], (4, 10, 4)):
            wall = m.wall(a, b)
            for i in range(n):
                s = wall.length*(i+.5)/n
                disc(wall, s, (z+top-.09)/2, .125, .03, IRON_LIT)
                disc(wall, s, (z+top-.09)/2, .06, .045, IRON, 6)


def railing(m, z):
    """Wrought-iron guards with simple paired curls."""
    tint = metal("30383a")
    path = [(OPEN-.03, 18.72), (BAY, 19.15), (-BAY, 19.15), (-OPEN+.03, 18.72)]
    for a, b, curls in zip(path, path[1:], ((.5,), (.5,), (.5,))):
        w = m.wall(a, b)
        for h, r in ((.08, .014), (.7, .014), (.82, .022)):
            m.wire(w.pt(0, z+h), w.pt(w.length, z+h), r, tint)
        half = min(.58, w.length/2-.05)
        n = round(w.length/.14)
        for i in range(n+1):
            s = w.length*i/n
            if abs(s-w.length/2) > half:
                m.wire(w.pt(s, z+.08), w.pt(s, z+.7), .011, tint)
        for e in (-1, 1):
            for c, h, r in ((.17, .27, .14), (.41, .47, .17)):
                pts = [w.pt(w.length/2+e*(c+r*cos(tau*i/9)), z+h+r*sin(tau*i/9)) for i in range(9)]
                for p, q in zip(pts, pts[1:]):
                    m.wire(p, q, .012, tint)


def parapet(m, front, posts, block):
    base, top = 21.42, 22.5
    y, y2 = FRONT+.12, FRONT+.36
    block(-HALF, HALF, y-.04, y2+.04, base, base+.16, COPPER)
    block(-HALF, HALF, y-.04, y2+.04, top-.14, top, COPPER)
    for i, u in enumerate(posts):
        a, b = u-.23, u+.23
        if i == 0: a = -HALF
        if i == 4: b = HALF
        block(a, b, y, y2+.02, base+.16, top-.14, COPPER)
        block(a, b, y-.06, y2+.08, top, top+.1, COPPER)
        if m.detail:
            front.panel(HALF+u, base+.28, .26, .52, IRON, .4)
    # Four oval openings, each with a plate and raised ring.
    for u, v in zip(posts, posts[1:]):
        c, w, h = HALF+(u+v)/2, (v-u)/2-.23, (top-base-.3)/2
        z = base+.16+h
        n = 12
        def hole(i, out, r=1):
            t = tau*i/n
            return front.pt(c+.3*r*cos(t), z+.25*r*sin(t), out)
        def rim(i, out):
            t = tau*i/n
            k = 1/max(abs(cos(t))/w, abs(sin(t))/h)
            return front.pt(c+k*cos(t), z+k*sin(t), out)
        for i in range(n):
            m.quad(hole(i, .3), rim(i, .3), rim(i+1, .3), hole(i+1, .3), COPPER)
            m.quad(hole(i+1, .18), rim(i+1, .18), rim(i, .18), hole(i, .18), COPPER)
            m.quad(hole(i, .18), hole(i, .3), hole(i+1, .3), hole(i+1, .18), COPPER)
            if m.detail:
                m.quad(hole(i, .34), hole(i, .34, 1.27), hole(i+1, .34, 1.27), hole(i+1, .34), IRON_LIT)
        # Fill the four corners missed by the radial plate.
        corner = [(w, h), (-w, h), (-w, -h), (w, -h)]
        for a, b in corner:
            t = [k for k in range(n) if cos(tau*k/n+pi/n)*a > 0 and sin(tau*k/n+pi/n)*b > 0]
            def cut(i):
                q = tau*i/n
                k = 1/max(abs(cos(q))/w, abs(sin(q))/h)
                return k*cos(q), k*sin(q)
            for i in t:
                p, q = cut(i), cut(i+1)
                if abs(p[0]-q[0]) > .001 and abs(p[1]-q[1]) > .001:
                    for out, order in ((.3, (p, (a, b), q)), (.18, (q, (a, b), p))):
                        m.tri(*[front.pt(c+s, z+v2, out) for s, v2 in order], COPPER)


def storefront(m, front, block, disc):
    """Granite and limestone piers around a recessed timber shopfront."""
    granite = "59655d"
    door = 3.4
    for e in (-1, 1):
        a, b = sorted((e*door, e*HALF))
        block(a, b, BACK, FRONT, .72, 4.1, STONE)
        block(a, b, BACK, FRONT+.06, -.35, .72, granite)
        block(a, b, FRONT, FRONT+.09, 3.9, 4.1, TRIM)
        if m.detail:
            for k in range(1, 6):
                front.panel(HALF+(a+b)/2, .72+.53*k, b-a, .025, SHADE, .02)
    block(-HALF, HALF, BACK, FRONT, 4.1, 5.4, STONE)
    block(-HALF, HALF, FRONT, FRONT+.1, 4.42, 4.6, TRIM)
    block(-HALF, HALF, FRONT, FRONT+.18, 4.72, 5.38, metal("73937e"))
    block(-HALF, HALF, FRONT-.5, FRONT+.3, 5.38, 5.5, IRON)
    if m.detail:
        for i in range(40):
            u = -4.23+i*8.46/39
            block(u-.06, u+.06, FRONT+.1, FRONT+.16, 4.47, 4.57, SHADE)
        for z in (4.86, 5.0, 5.14):
            front.panel(HALF, z, 2*HALF, .025, metal("516d5c"), .195)
    m.box(0, BACK+.05, -.35, 2*door, .1, 4.45, "332d2a", top=False)
    block(-door, door, BACK+.1, BACK+.36, 3.68, 4.1, IRON)
    block(-1.72, door, BACK+.1, BACK+.3, -.35, .32, granite)

    # Door at the left, a wide double window and a narrow display to the right.
    def pane(a, b, z, z2, paint, out=.16):
        front.panel(HALF+(a+b)/2, z, b-a, z2-z, paint, BACK+out-FRONT)
    pane(-1.6, 1.6, .5, 2.72, glass("46575a"))
    pane(-1.6, 1.6, 2.92, 3.6, warm("79664c"))
    pane(1.9, 3.28, .5, 2.72, warm("79664c"))
    pane(1.9, 3.28, 2.92, 3.6, glass("46575a"))
    pane(-3.1, -2.02, .3, 2.62, glass("303c3d"))
    pane(-3.28, -1.9, 2.92, 3.6, glass("303c3d"))
    y, y2 = BACK+.1, BACK+.26
    for a, b in ((-3.4, -3.24), (-1.92, -1.6), (1.6, 1.92), (3.24, 3.4)):
        block(a, b, y, y2, 0, 3.68, WOOD)
    for a, b in ((-3.24, -1.92), (-1.6, 1.6), (1.92, 3.24)):
        block(a, b, y, y2+.04, 2.72, 2.92, WOOD)
        block(a, b, y, y2, 3.58, 3.68, WOOD)
    for a, b in ((-1.6, 1.6), (1.92, 3.24)):
        block(a, b, y, y2+.05, .32, .5, WOOD)
    block(-.05, .05, y, y2, 2.92, 3.58, WOOD)
    if m.detail:
        block(-.015, .015, y, y2-.05, .5, 2.72, IRON)
        for a, b in ((-3.24, -3.08), (-2.04, -1.92)):
            block(a, b, y, y2-.02, 0, 2.72, WOOD)
        block(-3.08, -2.04, y, y2-.02, 0, .32, WOOD)
        block(-2.17, -2.12, y2, y2+.08, 1.0, 1.65, metal("b9995c"))
    for x in (-1.76, 1.76):
        m.box(x, 18.82, -.35, .34, .34, .69, granite)
        m.column(x, 18.82, .34, .12, 3.2, "aeb2a2", 10 if m.detail else 6, upper=.1, cap=False)
        m.box(x, 18.82, 3.54, .32, .32, .14, "aeb2a2")
        if m.detail:
            m.column(x, 18.82, .34, .165, .12, "aeb2a2", 10)
            m.column(x, 18.82, 3.4, .15, .06, "aeb2a2", 10)
    m.light(2.58, 19.0, 3.0, 1.6, "ffc78c")
