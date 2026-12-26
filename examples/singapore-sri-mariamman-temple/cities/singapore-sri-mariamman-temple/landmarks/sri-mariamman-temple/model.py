"""Sri Mariamman Temple, 244 South Bridge Road, Singapore.

Local -Y faces South Bridge Road, +X faces Pagoda Street. The painted stucco is
reduced to anonymous coloured shapes. No statue is copied.
"""
from math import cos, pi, sin, tau
from art import (ashlar, brass, ceramic, circle, glass, metal,
                 pavers, rectangle, warm, washed)

PLACE = dict(name="Sri Mariamman Temple", at=[103.845084, 1.282722], angle=61.4,
             group="attraction", view=[-4, -10, 4, 18.75, 55, -28], detail=60,
             # Every building inside the precinct wall belongs to the temple and is
             # supplied here, so one outline replaces the compound.
             replace=[[-30, -35.3, 16.9, 35.5]],
             lot=dict(ground=[-30.8, -35.9, 17.6, 36.1], surface="plaza"))

CREAM, WHITE, MAROON = "f0e3cb", "f3f0e6", "8e3a36"
STONE, STONE_TOP = ashlar("5b6373"), ashlar("737c8c")
GREEN, GREEN_EDGE = metal("86a98c"), metal("6d9176")
DECK = "a9b0a9"
SHADE = "3b322e"
TILE = "b0603f"
GOLD = brass("d9a441")
PANE = glass("41505a")
HUES = ["d9557a", "3f9fa8", "e5b64a", "4f79bd", "5aa36b", "d9743f", "9c62a8", "e9dcc6"]
FIGURES = [washed(c) for c in HUES]
TEAL, PINK, BLUE = washed("58a79b"), washed("d98a98"), washed("5f80b8")


def block(m, x, y, z, w, d, h, tint, top=None):
    m.box(x, y, z, w, d, h, tint, top=top, bottom=False)


def figure(m, x, y, z, h, i):
    """A tapering coloured peg with a head. Reads as stucco from the street."""
    m.column(x, y, z, .17*h, .7*h, FIGURES[i % len(HUES)], 4, .15*h, phase=pi/4)
    m.column(x, y, z+.7*h, .1*h, .26*h, FIGURES[(i*3+2) % len(HUES)], 4, .06*h, phase=pi/4)


def bull(m, x, y, z, along_y, size=1.):
    """Reclining animal, simplified to a body, hump and head."""
    white = ceramic("f4f1ea")
    if not m.detail:
        m.column(x, y, z, .7*size, .95*size, white, 4, .25*size, phase=pi/4)
        return
    dx, dy = (0, -size) if along_y else (size, 0)
    turn = pi/2 if along_y else 0
    m.ellipsoid(x, y, z+.32*size, .78*size, .36*size, .4*size, white, 6, 3, turn)
    m.ellipsoid(x+.62*dx, y+.62*dy, z+.78*size, .3*size, .19*size, .3*size, white, 5, 3, turn)
    m.column(x+.28*dx, y+.28*dy, z+.6*size, .2*size, .3*size, PINK, 4, 0)


def kalasam(m, x, y, z, h):
    r = .2*h
    if not m.detail:
        m.column(x, y, z, r, h, GOLD, 4, 0)
        return
    m.lathe(x, y, [(r*.55, z), (r, z+.25*h), (r*.35, z+.5*h), (r*.5, z+.62*h), (0, z+h)],
            GOLD, 6)


def dome(m, x, y, z, r, h):
    """Bulbous vimanam in chequered tile, on a drum, under a lotus cap."""
    n, steps = (28 if r > 2.5 else 20, 10) if m.detail else (8, 3)
    tiles = [washed("bb8290"), washed("8791b0"), washed("c9b9b4"), washed("82a39f")]
    rings = []
    for j in range(steps+1):
        t = j/steps
        rings.append((r*(.94+.22*sin(pi*min(1, t*1.7)))*cos(pi/2*t*.88), z+h*sin(pi/2*t)))
    for j, ((r1, a), (r2, b)) in enumerate(zip(rings, rings[1:])):
        lo, hi = circle(x, y, r1, n), circle(x, y, r2, n)
        for i in range(n):
            k = (i+1) % n
            m.quad((*lo[i], a), (*lo[k], a), (*hi[k], b), (*hi[i], b), tiles[(i+2*(j % 2)) % 4])
    top = rings[-1][0]
    m.lathe(x, y, [(top+.42*r, z+h*.86), (top+.12*r, z+h*1.02), (0, z+h*1.1)], TEAL, n)
    kalasam(m, x, y, z+h*1.06, .42*r)
    # Four horseshoe niches on the axes of the dome.
    for i in range(4 if m.detail or r > 1.5 else 0):
        a = i*pi/2
        block(m, x+cos(a)*r*1.02, y+sin(a)*r*1.02, z, .62*r if i % 2 else .3*r,
              .3*r if i % 2 else .62*r, .62*r, PINK, TEAL)
        if m.detail:
            c = (x+cos(a)*r*1.2, y+sin(a)*r*1.2, z+.35*r)
            m.ellipsoid(*c, .1*r, .24*r, .28*r, GOLD, 6, 4, a)


def shrine(m, x, y, w, d, wall, r, h, seed):
    """Cream sanctum wall, dark plinth, stepped painted cornice and dome."""
    block(m, x, y, 0, w+.5, d+.5, 1.1, STONE, STONE_TOP)
    block(m, x, y, 1.1, w, d, wall-1.1, CREAM, False)
    block(m, x, y, wall, w+.7, d+.7, .28, CREAM)
    block(m, x, y, wall+.28, w+.4, d+.4, .34, TEAL)
    block(m, x, y, wall+.62, w-.3, d-.3, .4, PINK)
    m.column(x, y, wall+1.02, r*1.12, .5, BLUE, 12 if m.detail else 8, r)
    dome(m, x, y, wall+1.5, r, h)
    for j, face in enumerate(m.walls(rectangle(x, y, w, d))):
        for s in ((.35, face.length/2-.75, face.length/2+.75, face.length-.35)
                  if m.detail else (.35, face.length-.35)):
            if not m.detail:
                face.panel(s, 1.1, .3, wall-1.5, MAROON, .06)
            else:
                face.box(s, 1.1, .26, .24, wall-1.5, MAROON, .08)
                face.box(s, wall-.75, .6, .4, .4, MAROON, .12)
        face.panel(face.length/2, 1.3, .9, wall-2.5, "6d2b29", .05)
        n = max(3, round(face.length/1.05))
        if m.detail:
            for i in range(n):
                s = face.length*(i+.5)/n
                figure(m, *face.xy(s, -.15), wall+.62, 1.15+.3*((i+j) % 2), i*3+j+seed)
        else:
            for i in range(2):
                s = face.length*(i+.5)/2
                m.column(*face.xy(s, -.1), wall+.62, .75, 1.25, FIGURES[(i*3+j+seed) % 8], 4, .3, phase=pi/4)


def gopuram(m):
    """Stone gate, five diminishing painted storeys and a barrel crown."""
    y0, w, d = -32.4, 7.4, 5.5
    for s in (-1, 1):
        block(m, s*2.6, y0, 0, 2.2, d, 4.2, STONE, False)
        block(m, s*2.6, y0, 0, 2.5, d+.3, .7, STONE_TOP)
        for e in (-1, 1):
            if m.detail:
                block(m, s*3.25, y0+e*d/2, .7, .7, .22, 3.5, STONE_TOP, False)
        # Open timber leaves with small brass studs.
        block(m, s*1.42, y0-.9, 0, .14, 1.5, 3.75, "6b3524")
        if m.detail:
            for k in range(5):
                block(m, s*1.33, y0-.9, .5+k*.68, .06, 1.2, .08, GOLD)
    m.box(0, y0, 4.0, w, d, .75, STONE, top=False)
    block(m, 0, y0, 4.75, w+.5, d+.5, .28, STONE_TOP)
    block(m, 0, y0, 5.03, w+.1, d+.1, .22, STONE)
    z, heights = 5.25, [1.62, 1.5, 1.36, 1.22, 1.1]
    for t, h in enumerate(heights):
        a, b = w-.65-.68*t, d-.55-.52*t
        ring = rectangle(0, y0, a, b)
        m.prism(ring, z, z+h, washed(["3f7f86", "5a6fa6", "3f7f86", "a8566d", "4a8c78"][t]),
                cap=False, roof=rectangle(0, y0, a-.3, b-.25))
        block(m, 0, y0, z, a+.42, b+.42, .16, [PINK, TEAL][t % 2])
        block(m, 0, y0, z+h-.3, a+.28, b+.28, .15, FIGURES[2] if t % 2 else FIGURES[7])
        block(m, 0, y0, z+h-.15, a+.05, b+.05, .15, [TEAL, PINK][t % 2])
        for j, face in enumerate(m.walls(ring)):
            mid = face.length/2
            broad = j in (0, 2)
            # The dark central opening repeats up each broad face.
            face.panel(mid, z+.18, .74 if broad else .5, h-.52, SHADE, .06)
            if m.detail:
                for e in (-1, 1):
                    face.box(mid+e*(.5 if broad else .36), z+.16, .14, .2, h-.45, FIGURES[2], .08)
                n = round((face.length/2-.6)/.5)
                for e in (-1, 1):
                    for i in range(n):
                        s = mid+e*(.8+(face.length/2-.72)*(i+.3)/max(n, 1))
                        figure(m, *face.xy(s, .14), z+.16, (1.04+.16*((i+t) % 2))*h*.78, i*5+t*3+j+(e > 0))
            else:
                n = 2 if broad else 1
                for e in (-1, 1):
                    for i in range(n):
                        width = (face.length/2-.5)/n
                        face.panel(mid+e*(.45+width*(i+.5)), z+.18, width*.62, h-.5,
                                   FIGURES[(i*5+t*3+j+(e > 0)) % 8], .1)
        z += h
    # Vaulted sala, ridge parallel to the road.
    a, b = 3.7, 2.35
    block(m, 0, y0, z, a+.3, b+.3, .18, PINK)
    block(m, 0, y0, z+.18, a-.35, b-.35, .4, BLUE)
    z += .5
    n = 10 if m.detail else 6
    arc = [(b/2*1.1*cos(pi*i/n), z+1.5*sin(pi*i/n)**.85 if 0 < i < n else z) for i in range(n+1)]
    for i, ((p, u), (q, v)) in enumerate(zip(arc, arc[1:])):
        cells = 6 if m.detail else 1
        for c in range(cells):
            x1, x2 = -a/2+a*c/cells, -a/2+a*(c+1)/cells
            m.quad((x1, y0+p, u), (x1, y0+q, v), (x2, y0+q, v), (x2, y0+p, u),
                   [TEAL, PINK][(i+c) % 2] if m.detail else TEAL)
        for s in (-1, 1):
            tri = [(s*a/2, y0+p, u), (s*a/2, y0+q, v), (s*a/2, y0, z)]
            m.tri(*(tri if s > 0 else tri[::-1]), PINK)
    for s in (-1, 1):
        block(m, s*(a/2+.03), y0, z, .26, b*.72, 1.62, FIGURES[2], TEAL)
        m.beam((s*a/2, y0, z+1.45), (s*(a/2+.42), y0, z+2.15), .17, TEAL, 4, .05)
        # Arched medallion on each broad side.
        m.ellipsoid(0, y0+s*b*.5, z+.62, .68, .22, .66, PINK, 10 if m.detail else 6, 4)
        if m.detail:
            m.ellipsoid(0, y0+s*(b*.5+.14), z+.6, .4, .18, .4, GOLD, 8, 4)
    for i in range(5):
        kalasam(m, -1.24+i*.62, y0, z+1.42, .82)


def hall(m):
    """Mandapam. Cusped arcades, maroon awnings, bulls and stepped green roofs."""
    x, y0, y1 = 7.2, -29.5, 1.6
    mid, long = (y0+y1)/2, y1-y0
    block(m, 0, mid, 0, 2*x+.5, long, .3, STONE_TOP)
    block(m, 0, mid, .3, 2*x, long, 4.9, CREAM, GREEN)
    for s, face in ((1, m.wall((x, y0), (x, y1))), (-1, m.wall((-x, y1), (-x, y0)))):
        bays = 10
        for i in range(bays):
            t = long*(i+.5)/bays
            face.arch(t, .3, 2.05, 3.2, SHADE, .05, 8 if m.detail else 2)
            if (i*3+s) % 4 == 0:
                face.panel(t, 2.2, .7, .5, warm("d9a25c"), .09)
            if m.detail:
                for e, h in ((-.88, 2.5), (-.5, 3.12), (.5, 3.12), (.88, 2.5)):    # cusps
                    face.panel(t+e, h, .26, .3, CREAM, .1)
                q = long*i/bays
                if i:
                    face.box(q, .3, .5, .24, 4., WHITE, .1)
                    face.box(q, 3.3, .42, .5, .62, MAROON, .2)
        # Sloping sunshade.
        p = [(face.xy(0, .02), face.xy(long, .02)), (face.xy(0, 1.05), face.xy(long, 1.05))]
        m.quad((*p[1][0], 4.25), (*p[1][1], 4.25), (*p[0][1], 4.85), (*p[0][0], 4.85), metal("a4443d"))
        m.quad((*p[1][1], 4.22), (*p[1][0], 4.22), (*p[0][0], 4.7), (*p[0][1], 4.7), MAROON)
        face.box(long/2, 4.9, long, .4, .9, WHITE, 0)
        if m.detail:
            face.box(long/2, 5.1, long, .1, .12, MAROON, .23)
        for i in range(9):
            bull(m, s*x, y0+5.2+i*2.85, 5.8, True)
    # The gate passage opens straight into the hall.
    m.wall((-x, y0), (x, y0)).arch(x, .3, 2.8, 3.7, SHADE, .05, 8 if m.detail else 4)
    # Raised roof behind the tower, then a long vault and a cross vault.
    block(m, 0, -25.2, 5.2, 9.4, 7.2, 1.25, CREAM, False)
    block(m, 0, -25.2, 6.45, 10.4, 8.2, .22, MAROON)
    m.prism(rectangle(0, -25.2, 10.4, 8.2), 6.67, 7.2, GREEN, roof=rectangle(0, -25.2, 9.2, 7))
    n = 10 if m.detail else 5
    for axis, half, a, b, top in ((1, 3.1, -18.5, -5.6, 2.1), (0, 2.6, -6, 6, 1.9)):
        def at(i, t):
            u, z = -half*cos(pi*i/n), 5.15+top*sin(pi*i/n)
            return (u, t, z) if axis else (t, -3-u, z)
        for i in range(n):
            m.quad(at(i, b), at(i, a), at(i+1, a), at(i+1, b), GREEN)
            for t, flip in ((a, False), (b, True)):
                c = (0, t, 5.15) if axis else (t, -3, 5.15)
                tri = (c, at(i+1, t), at(i, t)) if not flip else (c, at(i, t), at(i+1, t))
                m.tri(*tri, GREEN_EDGE)


def balustrade(m, face, z, a, b, tint=WHITE):
    face.box((a+b)/2, z+.62, b-a, .16, .14, tint, 0)
    face.box((a+b)/2, z, b-a, .16, .12, tint, 0)
    if m.detail:
        n = round((b-a)/1.0)
        for i in range(n):
            face.panel(a+(b-a)*(i+.5)/n, z+.12, .46, .5, tint, 0)
    else:
        face.panel((a+b)/2, z+.12, b-a, .5, tint, 0)


def gallery(m):
    """Two level viewing gallery, wrapping the Temple Street corner."""
    # Walls on the public side, open columns above and toward the court.
    runs = [((-30, 20), (-30, -35.2), (-26.7, -7.6), 6.6, 55.2),
            ((-30, -35.2), (-9, -35.2), (-16.2, -32.1), 14.4, 6.2)]
    for k, (a, b, c, w, d) in enumerate(runs):
        block(m, *c, 2.95, w, d, .3, CREAM, pavers("a7674f"))
        m.box(*c, 6.1, w+.3, d+.3, .5, CREAM, top=DECK)
        face = m.wall(a, b)
        face.box(face.length/2, 0, face.length, .3, 3.25, CREAM, -.15)
        face.box(face.length/2, 3.25, face.length, .42, .3, MAROON, -.1)
        n = round(face.length/3.4)
        inner = (m.wall((-23.4, -29), (-23.4, 20)) if k == 0 else m.wall((-9, -29), (-23.4, -29)))
        for f, bottom, count in ((face, 3.55, n), (inner, 0, round(inner.length/3.4))):
            for i in range(count+1):
                s = .3+(f.length-.6)*i/count
                xy = f.xy(s, -.3)
                m.column(*xy, bottom, .2, 6.1-bottom, CREAM, 6 if m.detail else 3, cap=False)
                if m.detail:
                    m.column(*xy, 5.45, .2, .62, MAROON, 6, .42, cap=False)
                if m.detail and bottom == 0:
                    m.column(*xy, 2.4, .2, .55, MAROON, 6, .38, cap=False)
                if m.detail and bottom:
                    f.box(s, .35, .55, .1, 2.5, MAROON, .04)
        balustrade(m, inner, 3.25, 0, inner.length, MAROON)
        balustrade(m, face, 6.6, 0, face.length)
        balustrade(m, inner, 6.6, 0, inner.length)
        # Soft lamps under the deck, spaced irregularly along the court.
        for i in range(2, round(inner.length/3.4), 5):
            m.light(*inner.xy(i*3.4, -1), 2.7, 4.2, "ffc787", False)
    m.wall((-9, -35.2), (-9, -29)).panel(3.1, 0, 6.2, 3, CREAM, 0)
    # Broad stair to the court.
    steps = 9 if m.detail else 3
    for i in range(steps):
        h = 3.2*(i+1)/steps
        block(m, -15.2-5.2*(i+.5)/steps, -28.1, 0, 5.2/steps, 1.7, h, "d8c8ae")


def street_walls(m):
    """Low precinct wall beside the gate and the length of Pagoda Street."""
    pieces = [((-9, -35.2), (-3.8, -35.2)), ((3.8, -35.2), (16.9, -35.2)), ((16.9, -35.2), (16.9, 20.6))]
    for k, (a, b) in enumerate(pieces):
        f = m.wall(a, b)
        f.box(f.length/2, 0, f.length, .4, 2.95, CREAM, -.2)
        f.box(f.length/2, 2.95, f.length, .75, .24, MAROON, -.2)
        f.box(f.length/2, 3.19, f.length, .5, .3, MAROON, -.2, WHITE)
        if k == 2:
            n = 18
            for i in range(n):
                f.panel(f.length*(i+.5)/n, .3, 1.05, 2.2, MAROON, .03)
            for i in range(9):
                bull(m, *f.xy(4+i*5.9, -.2), 3.49, True, 1.15)
        else:
            s = f.length-2 if k == 0 else 2
            c = f.pt(s, 1.7, .04)
            if m.detail:     # round grille beside the gate
                ring = [(c[0]+.48*cos(tau*i/12), c[1], c[2]+.48*sin(tau*i/12)) for i in range(12)]
                for i in range(12):
                    m.tri(c, ring[i], ring[(i+1) % 12], MAROON)
            # Painted horseshoe canopy over the wall.
            x, y = f.xy(s, -.2)
            m.ellipsoid(x, y, 4.35, 1.05, .22, 1.1, TEAL, 10 if m.detail else 6, 5 if m.detail else 3)
            m.ellipsoid(x, y, 4.2, .72, .34, .75, PINK, 8 if m.detail else 5, 4 if m.detail else 3)
            if m.detail:
                for e in (-.55, 0, .55):
                    figure(m, x+e, y-.36, 3.49, .95, round(5+e*4+k))
            if k:
                for i in range(3):
                    bull(m, 9+i*2.9, -35, 3.49, False, 1.15)
    # Lean-to roof inside the Pagoda Street wall.
    m.box(14.7, -13, 3.0, 3.6, 31, .2, MAROON, top=GREEN)
    for i in range(7):
        m.column(13.1, -27.8+i*4.9, 0, .15, 3, CREAM, 6 if m.detail else 3, cap=False)


def annexe(m):
    """Rear ranges with white gables, a flat balcony link and tiled roofs."""
    for x, y, w, d, wall in ((7.1, 27, 18.8, 12.4, 9.6), (-25.6, 28.2, 8.8, 14.4, 9.2)):
        ring = rectangle(x, y, w, d)
        m.sides(ring, 0, ring, wall, WHITE)
        rise, front, back = 2.3, y-d/2, y+d/2
        for s in (-1, 1):
            e, over = x+s*(w/2+.45), -.3
            q = [(e, front, wall+over), (e, back, wall+over), (x, back, wall+rise), (x, front, wall+rise)]
            m.quad(*(q if s > 0 else q[::-1]), TILE)
        for y2, flip in ((front, False), (back, True)):
            tri = [(x-w/2, y2, wall), (x+w/2, y2, wall), (x, y2, wall+rise)]
            m.tri(*(tri[::-1] if flip else tri), WHITE)
        f = m.wall((x-w/2, front), (x+w/2, front))
        c = f.length/2
        m.ellipsoid(x, front, wall+.7, .62, .12, .85, MAROON, 8 if m.detail else 6, 4 if m.detail else 2)
        for s in (.6, f.length-.6):
            f.box(s, 0, .75, .5, wall-.7, WHITE, .1)
            for z in (3, 6, 8.4) if m.detail else (8.4,):
                f.box(s, z, 1.15, .8, .4, MAROON, .15)
        # Long windows on the sides, three storeys.
        for j, wallface in enumerate(m.walls(ring)):
            if j == 0:
                continue
            n = 5
            for level in range(3):
                for i in range(n):
                    on = (i*5+level*3+j*7) % 11 < 2
                    if m.detail or on:
                        wallface.panel(wallface.length*(i+.5)/n, 1+level*3, 1.05, 1.7,
                                       warm("a98d68") if on else PANE, .05)
                    if m.detail:
                        wallface.panel(wallface.length*(i+.5)/n, .82+level*3, 1.3, .14, MAROON, .07)
    # Recessed link with balconies toward the shrines.
    x, w = -11.8, 18.6
    block(m, x, 29.6, 0, w, 11.6, 8.3, WHITE, DECK)
    f = m.wall((x-w/2, 21.8), (x+w/2, 21.8))
    back = m.wall((x-w/2, 23.8), (x+w/2, 23.8))
    for level in range(2):
        z = 3+level*2.9
        m.box(x, 22.8, z-.25, w, 2.1, .25, CREAM)
        balustrade(m, f, z, 0, f.length)
    for i in range(6):
        s = .4+(f.length-.8)*i/5
        m.column(*f.xy(s, -.25), 0, .2, 8.05, CREAM, 6 if m.detail else 3, cap=False)
        if m.detail:
            m.column(*f.xy(s, -.25), 7.4, .2, .62, MAROON, 6, .42, cap=False)
        if i < 5:
            for level in range(3):
                on = (i*3+level*5) % 7 == 1
                back.panel(s+1.75, .4+level*2.8, 1.5, 2, warm("c79a5e") if on else PANE, .05)
    m.box(x, 22.8, 8.05, w, 2.1, .3, CREAM, top=DECK)
    m.wall((x-w/2, 35.4), (x+w/2, 35.4))
    balustrade(m, f, 8.35, 0, f.length)
    block(m, -8, 30, 8.3, 3.4, 3, 1.5, "b9beba")
    block(m, -15.5, 31.5, 8.3, 2.4, 2, 1.1, "b9beba")


def pavilion(m):
    """Small open shrine under the courtyard tree."""
    x, y = -14.6, 13.6
    block(m, x, y, 0, 5.6, 4.8, .45, STONE_TOP)
    for u in (-1, 1):
        for v in (-1, 1):
            m.column(x+u*2.4, y+v*2, .45, .19, 2.65, MAROON, 6 if m.detail else 4, cap=False)
    block(m, x, y+.5, .45, 2.4, 2.4, 2.65, CREAM, False)
    m.box(x, y, 3.1, 6.4, 5.6, .3, WHITE)
    block(m, x, y, 3.4, 5.6, 4.8, .22, WHITE)
    m.column(x, y, 3.62, 1.15, .4, TEAL, 8, 1)
    dome(m, x, y, 4, .95, 1.2)
    m.tree(-13.2, 18.9, 0, 9.5)


def build(m):
    block(m, -6.6, .1, 0, 47.6, 71.4, .07, pavers("c5ab93"))
    gopuram(m)
    hall(m)
    # Rear row of three vimanam, the taller one over the principal sanctum.
    shrine(m, 0, 7, 7.4, 9, 5.2, 2.75, 2.9, 0)
    shrine(m, 6.7, 5, 5, 5.4, 4.7, 1.95, 2.1, 2)
    shrine(m, -6.7, 5, 5, 5.4, 4.7, 1.95, 2.1, 5)
    # Separate Drowpathai Amman shrine and the small one before the gable.
    shrine(m, 12.7, 6.6, 4.4, 4.6, 4.4, 1.7, 1.85, 3)
    shrine(m, 7, 16.2, 3.2, 3, 3.1, 1.15, 1.25, 6)
    gallery(m)
    street_walls(m)
    annexe(m)
    pavilion(m)
    for x, z, r in ((-4.6, 1, 8), (4.6, 1, 8), (0, 5, 5)):
        m.light(x, -36, z, r, "ffd08c", False)
    for x, y in ((-11, -18), (-11, -4), (-8, 12), (10.5, 11)):
        m.light(x, y, .4, 6, "ffc98a", False)
