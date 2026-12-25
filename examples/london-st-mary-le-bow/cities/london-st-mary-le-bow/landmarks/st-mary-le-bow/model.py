"""St Mary-le-Bow on Cheapside. +Y runs along the church toward Cheapside.

The plan is three blocks: the nave, the low vestry and vestibule range, and
the tower at the north-west corner. The office in the north-east corner of the
survey outline is another building and stays with the live map.
"""
from math import cos, sin, pi, tau
from art import (ashlar, brass, brick, circle, glass, metal, pavers,
                 rectangle, standing_seam, warm)

W, E = -11.8, 11.8                 # west and east faces
S, N = -18.5, 2.7                  # nave
LINK = 10.1                        # north side of the vestry range
TX, TY, TW = -7.2, 14.7, 9.14      # tower centre and width
MID, HALF = -8.0, 7.7              # nave centre line and half its pedimented bay
WING, EAVE, RIDGE = 10.9, 12.8, 16.6

PLACE = dict(name="St Mary-le-Bow", at=[-0.0935343, 51.5137382], angle=-15.8,
             group="attraction", view=[-3, 3, 26, 18.2, 50, 146], detail=68,
             replace=[[[W, -19.3], [E, -19.3], [E, LINK], [-2.63, LINK], [-2.63, 19.27], [W, 19.27]]],
             lot=dict(ground=[[-12.7, -20.2], [12.5, -20.2], [12.5, 10.3], [-2.3, 10.3],
                              [-2.3, 20], [-12.7, 20]], surface="plaza"))

STONE = ashlar("d8cfbb")
PALE = ashlar("e6decb")
SHADE = ashlar("b5ab97")
GREY = ashlar("8f8b84")            # the darker granite stage
BRICK = brick("8b4f3e")
ROOF = standing_seam("85857f")
LEAD = standing_seam("9a9c99")
COPPER = standing_seam("7fa088")
PANE = glass("35424d")
LEADING = metal("7d8486")
DARK = metal("29282a")
LOUVRE = metal("4a4743")
GOLD = brass("d3a13c")
PAVE = pavers("a59b8f")


def disc(wall, s, z, r, tint, out, n, squash=1):
    """A flat round or oval panel on a wall."""
    c = wall.pt(s, z, out)
    for i in range(n):
        p, q = (wall.pt(s+r*cos(tau*k/n), z+r*squash*sin(tau*k/n), out) for k in (i, i+1))
        wall.model.tri(c, p, q, tint)


def oculus(m, wall, s, z, r, squash=1, tint=PANE):
    n = 16 if m.detail else 8
    disc(wall, s, z, r+.27, PALE, .07, n, squash)
    disc(wall, s, z, r, tint, .13, n, squash)
    if m.detail:
        wall.panel(s, z-r*squash, .07, 2*r*squash, LEADING, .17)
        wall.panel(s, z-.035, 2*r, .07, LEADING, .17)


def arched(m, wall, s, z, w, h, tint=PANE):
    """A round-headed window with a stone surround, sill and glazing bars."""
    n = 10 if m.detail else 5
    wall.arch(s, z-.05, w+.62, h+.36, PALE, .07, n)
    wall.arch(s, z, w, h, tint, .13, n)
    if m.detail:
        wall.box(s, z-.3, w+1, .4, .27, PALE, .1)
        k = 3 if w > 2.5 else 2
        for i in range(1, k+1):
            wall.panel(s-w/2+w*i/(k+1), z, .06, h-w*.42, LEADING, .17)
        for i in range(1, int((h-w/2)/1.1)+1):
            wall.panel(s, z+i*1.1, w, .05, LEADING, .17)


def quoins(m, wall, s, z, top, w=.75):
    if not m.detail:
        wall.panel(s, z, w*.8, top-z, STONE, .06)
        return
    n = round((top-z)/.62)
    step = (top-z)/n
    for i in range(n):
        wall.panel(s, z+i*step+.03, w if i % 2 else w*.66, step-.06, STONE, .07)


def doorway(m, wall, s, w, h, curved):
    wall.box(s, 0, w+1.7, .5, h+.35, PALE, .2)
    wall.arch(s, .15, w, h-.25, DARK, .5, 8 if m.detail else 4)
    if curved:
        n = 8 if m.detail else 4
        pts = [(s+(w/2+1.2)*cos(pi*i/n), h+.3+1.05*sin(pi*i/n)) for i in range(n+1)]
        for (a, b), (c, d) in zip(pts, pts[1:]):
            m.quad(wall.pt(a, b, .05), wall.pt(a, b, .85), wall.pt(c, d, .85), wall.pt(c, d, .05), LEAD)
            m.tri(wall.pt(s, h+.3, .8), wall.pt(a, b, .8), wall.pt(c, d, .8), PALE)


def end_wall(m, east):
    """The matching pedimented west and east fronts."""
    x = E if east else W
    a, b = ((x, S), (x, N)) if east else ((x, N), (x, S))
    wall = m.wall(a, b)
    mid = MID-S if east else N-MID
    L = wall.length
    # Brick field with a gable, then the shoulders that sweep up to it.
    lo, hi = mid-HALF, mid+HALF
    f = m.wall(wall.xy(lo, .3), wall.xy(hi, .3))
    f.panel(HALF, 0, 2*HALF, EAVE, BRICK, 0)
    for s in (lo, hi):
        m.quad(wall.pt(s, 0, 0), wall.pt(s, 0, .3), wall.pt(s, EAVE, .3), wall.pt(s, EAVE, 0), BRICK)
    g0, g1, g2 = f.pt(0, EAVE, 0), f.pt(2*HALF, EAVE, 0), f.pt(HALF, RIDGE, 0)
    m.tri(g0, g1, g2, BRICK)
    f.box(HALF, EAVE-.3, 2*HALF+.7, .75, .6, STONE, .12)
    r = .34
    for p in (0, 2*HALF):
        t = -.45 if p == 0 else 2*HALF+.45
        q = [(t, EAVE+.3), (HALF, RIDGE+.32), (HALF, RIDGE-.28), (t, EAVE-.3)]
        for o in (.5,):
            face = [f.pt(u, z, o) for u, z in q]
            m.quad(*face, STONE)
        m.quad(f.pt(t, EAVE+.3, .5), f.pt(HALF, RIDGE+.32, .5),
               f.pt(HALF, RIDGE+.32, -.6), f.pt(t, EAVE+.3, -.6), LEAD if east else COPPER)
    oculus(m, f, HALF, 14.35, .92, .72)
    # Tall middle light, a pair of lower lights and round windows over them.
    arched(m, f, HALF, 5.35 if not east else 4.7, 4.1, 6.55 if not east else 7.1)
    for i, o in enumerate((-5.1, 5.1)):
        on = east and i == 0
        arched(m, f, HALF+o, 3.3, 2.15, 4.9, warm("a98455") if on else PANE)
        oculus(m, f, HALF+o, 10.35, .98)
    for p in (.42, 2*HALF-.42):
        quoins(m, f, p, 1.2, EAVE-.3)
    f.box(HALF, 0, 2*HALF+.1, .22, 1.15, STONE, .06)
    if not east:
        doorway(m, f, HALF, 1.9, 4.1, True)
        x0, y0 = f.xy(HALF, 1.6)
        m.light(x0, y0, 3.7, 5, "ffcb85")
        if m.detail:
            m.box(*f.xy(HALF, 1.0), 3.55, .34, .34, .6, warm("ffdf9f"))
    else:
        for o in (-4.4, 0, 4.4):
            f.arch(HALF+o, .1, 1.3, .95, SHADE, .2, 6)
    steps = 6 if m.detail else 3
    for near, far in ((lo, 0), (hi, L)):
        wall.panel((near+far)/2, 0, abs(near-far), WING, BRICK, 0)
        wall.panel((near+far)/2, 0, abs(near-far), 1.15, STONE, .1)
        wall.panel((near+far)/2, WING-.95, abs(near-far), .3, PALE, .12)
        # Concave stone sweep from the outer parapet to the gable shoulder.
        prev = None
        for i in range(steps+1):
            t = i/steps
            u = far+(near-far)*t
            z = WING+(EAVE-WING-.1)*(1-cos(t*pi/2))
            if prev:
                v, w = prev
                for o in (.05, -.45):
                    m.quad(wall.pt(v, WING-.65, o), wall.pt(u, WING-.65, o), wall.pt(u, z, o), wall.pt(v, w, o), PALE)
                m.quad(wall.pt(v, w, .05), wall.pt(u, z, .05), wall.pt(u, z, -.45), wall.pt(v, w, -.45), LEAD)
            prev = u, z
        quoins(m, wall, far+(.4 if far == 0 else -.4), 1.2, WING-.95)


def nave(m):
    end_wall(m, False)
    end_wall(m, True)
    # South side. The middle bay steps forward and carries the old doorway.
    s = m.wall((W, S), (E, S))
    s.panel(s.length/2, 0, s.length, WING, BRICK, 0)
    s.box(s.length/2, 0, s.length, .2, 1.15, STONE, .05)
    s.box(s.length/2, WING-1.5, s.length+.1, .4, .32, PALE, .1)
    s.panel(s.length/2, WING-1.18, s.length, 1.18, STONE, .06)
    m.box(0, S-.38, 0, 8.4, .78, WING, BRICK, top=LEAD, bottom=False)
    p = m.wall((-4.2, S-.77), (4.2, S-.77))
    p.panel(4.2, 0, 8.4, 1.15, STONE, .04)
    p.panel(4.2, WING-1.18, 8.4, 1.18, STONE, .04)
    p.box(4.2, WING-1.5, 8.5, .3, .32, PALE, .1)
    oculus(m, p, 4.2, 7.6, 1.05)
    p.panel(4.2, 0, 3.5, 4.5, PALE, .09)
    p.arch(4.2, .1, 1.8, 3.7, SHADE, .14, 8 if m.detail else 4)
    m.tri(p.pt(2.1, 4.5, .2), p.pt(6.3, 4.5, .2), p.pt(4.2, 5.45, .2), PALE)
    for t in (.42, 7.98):
        quoins(m, p, t, 1.2, WING-1.5)
    for i, t in enumerate((3.8, s.length-3.8)):
        arched(m, s, t, 3.1, 2.4, 5.2, warm("b28d5e") if i else PANE)
    for t in (.4, s.length-.4):
        quoins(m, s, t, 1.2, WING-1.5)
    # North wall above the vestry range, with its one round light.
    n = m.wall((E, N), (W, N))
    n.panel(n.length/2, 0, n.length, WING, BRICK, 0)
    n.panel(n.length/2, WING-.5, n.length, .5, STONE, .06)
    # Lead aisle roofs behind the parapets, then the main roof and its dormers.
    lo, hi = MID-HALF, MID+HALF
    m.quad((W, S, WING-.35), (E, S, WING-.35), (E, lo, WING+.25), (W, lo, WING+.25), LEAD)
    m.quad((W, hi, WING+.25), (E, hi, WING+.25), (E, N, WING-.35), (W, N, WING-.35), LEAD)
    for y, y2 in ((lo, -1), (hi, 1)):
        m.quad((W, y, WING), (E, y, WING), (E, y, EAVE), (W, y, EAVE), BRICK)
        a, b = (W+.2, y+.3*y2, EAVE), (E-.2, y+.3*y2, EAVE)
        c, d = (E-.2, MID, RIDGE), (W+.2, MID, RIDGE)
        m.quad(a, b, c, d, ROOF)
        slope = (RIDGE-EAVE)/HALF
        for x in (-7, 0, 7):
            # A segmental clerestory light set into the slope.
            f = y-1.0*y2
            k = 6 if m.detail else 3
            z0 = EAVE+slope*1.0
            arc = [(x+1.55*cos(pi*i/k), z0+1.4*sin(pi*i/k)) for i in range(k+1)]
            for (u, z), (v, w) in zip(arc, arc[1:]):
                bu, bv = (f-y2*(q-z0)/slope for q in (z, w))
                m.quad((u, f, z), (v, f, w), (v, bv, w), (u, bu, z), LEAD)
                m.tri((x, f, z0), (u, f, z), (v, f, w), PANE)
    m.box(0, MID, RIDGE-.08, E-W-.6, .4, .2, LEAD, bottom=False)


def vestry(m):
    """The low range between the nave and the tower."""
    top = 10.2
    y = (N+LINK)/2
    m.box(0, y, 0, E-W-.3, LINK-N, top, BRICK, top=False, bottom=False)
    m.cap(rectangle(0, y, E-W-.9, LINK-N), top-.45, LEAD)
    for x in (W+.3, E-.3):
        m.box(x, y, top, .5, LINK-N, .22, PALE, bottom=False)
    m.box((E-2.63)/2, LINK-.2, top, E+2.63, .4, .22, PALE, bottom=False)
    w = m.wall((W+.15, LINK), (W+.15, N))
    arched(m, w, w.length/2+.2, 2.9, 1.95, 4.5)
    w.panel(w.length/2, 0, w.length, 1.05, STONE, .07)
    e = m.wall((E-.15, N), (E-.15, LINK))
    e.panel(e.length/2, 0, e.length, 1.05, STONE, .07)
    e.panel(3.7, 2.9, 4.5, 2.75, PALE, .06)
    arched(m, e, 3.7, 3.05, 1.5, 3.7)
    for o in (-1.6, 1.6):
        e.panel(3.7+o, 3.05, .9, 2.3, PANE, .13)
    # Terrace: a light rail and planting seen from the churchyard.
    m.box(4.2, 6.4, top-.45, 3.2, 2.2, 1.35, STONE, top=LEAD, bottom=False)
    if m.detail:
        for a, b in (((W+.4, 3.2), (W+.4, 9.7)),):
            for h in (.55, 1.1):
                m.wire((*a, top+h), (*b, top+h), .03, DARK)
            for i in range(7):
                q = a[1]+(b[1]-a[1])*i/6
                m.wire((a[0], q, top), (a[0], q, top+1.1), .03, DARK)
        for i in range(5):
            m.ellipsoid(W+1.3, 3.8+i*1.2, top+.05, .55, .7, .55, "5f7447", 6, 4)


def band(m, z, w, h, tint, top=False):
    m.box(TX, TY, z, w, w, h, tint, top=top, bottom=True)


def clock(m, y):
    """The black bracket clock, facing both ways along Cheapside."""
    x, z = TX, 22.45
    m.box(x, y+.4, z+.9, .28, 1.9, .25, DARK)
    m.box(x, y+.4, z-1, .28, 1.9, .25, DARK)
    m.box(x, y+1.75, z-1.42, .95, 2.5, 2.84, DARK)
    m.box(x, y+1.75, z+1.42, 1.35, 2.9, .22, DARK)
    m.prism(rectangle(x, y+1.75, 1.2, 2.6), z+1.64, z+2.15, DARK, roof=rectangle(x, y+1.75, .9, .9))
    m.prism(rectangle(x, y+1.75, .3, .7), z-1.95, z-1.42, DARK, roof=rectangle(x, y+1.75, .8, 2.1))
    for a, b in (((x-.48, y+3), (x-.48, y+.5)), ((x+.48, y+.5), (x+.48, y+3))):
        w = m.wall(a, b)
        if m.detail:
            w.clock(1.25, z, 1.12, .06, DARK, GOLD, 10, 9)
        else:
            disc(w, 1.25, z, 1.1, GOLD, .05, 8)
            disc(w, 1.25, z, .92, DARK, .09, 8)


def portal(m, wall):
    """Rusticated round recess with the Doric doorway inside."""
    c, spring, r = TW/2, 5.6, 2.55
    n = 12 if m.detail else 6
    if m.detail:
        for i in range(13):          # radiating voussoirs
            a, b = pi*(i+.07)/13, pi*(i+.93)/13
            R = 4.15 if i % 2 == 0 else 3.75
            m.quad(*[wall.pt(c+q*cos(t), spring+q*sin(t), .09)
                     for q, t in ((r, a), (R, a), (R, b), (r, b))], PALE)
        for i in range(8):
            for o in (-1, 1):
                w = 1.45 if i % 2 else 1.1
                wall.panel(c+o*(r+w/2), .75+i*.6, w, .52, PALE, .09)
    else:
        wall.arch(c, .7, 2*r+2.2, spring+r+.4, PALE, .05, 8)
    wall.arch(c, 0, 2*r, spring+r, SHADE, .12, n)
    wall.arch(c, .3, 1.9, 4.05, DARK, .3, n//2)
    for o in (-1.55, 1.55):
        x, y = wall.xy(c+o, .42)
        m.column(x, y, .3, .3, 4.3, PALE, 10 if m.detail else 5, .25)
    wall.box(c, 4.6, 4.3, .75, .85, PALE, .35)
    disc(wall, c, 6.45, .95, PALE, .2, 12 if m.detail else 6, .78)
    disc(wall, c, 6.45, .68, PANE, .26, 12 if m.detail else 6, .75)
    if m.detail:
        wall.box(c, 0, 4.6, 1.1, .16, SHADE, .5)
        wall.box(c, .16, 3.9, .8, .14, SHADE, .4)
        m.box(*wall.xy(c, .75), 3.2, .36, .36, .62, warm("ffdf9f"))
    m.light(*wall.xy(c, 1.7), 3.2, 5.5, "ffcb85")


def tower(m):
    band(m, 0, TW+.36, .75, SHADE, SHADE)
    band(m, .75, TW, 19.4, STONE)
    faces = m.walls(rectangle(TX, TY, TW, TW))    # south, east, north, west
    c = TW/2
    for j in (2, 3):
        portal(m, faces[j])
    for j in (0, 2, 3):
        # Square-headed second stage window. Only the north one is glazed.
        f = faces[j]
        f.panel(c, 11.3, 2.75, 5.0, PALE, .07)
        f.panel(c, 11.6, 1.85, 4.05, PANE if j == 2 else SHADE, .13)
        f.box(c, 16.3, 3.2, .55, .38, PALE, .2)
    f = faces[2]
    for o in (-3.05, 3.05):
        f.arch(c+o, 11.6, 1.15, 3.2, SHADE, .06, 8 if m.detail else 4)
    f.box(c, 10.75, 3.7, 1.15, .32, PALE, .6)
    if m.detail:
        pts = [f.pt(c-1.75, 11.95, .1), f.pt(c-1.75, 11.95, 1.1), f.pt(c+1.75, 11.95, 1.1), f.pt(c+1.75, 11.95, .1)]
        m.rail(pts, .05, DARK, 4)
        for i in range(11):
            q = c-1.75+.35*i
            m.wire(f.pt(q, 11.07, 1.1), f.pt(q, 11.95, 1.1), .028, DARK)
    # A plain staff on the balcony with a blank flag hanging down from it.
    m.beam(f.pt(c, 11.5, .6), f.pt(c, 15.6, 3.1), .06, "e9e6dc", 4)
    m.quad(f.pt(c, 14.3, 2.31), f.pt(c, 15.5, 3.04), f.pt(c+.25, 13.6, 2.95), f.pt(c-.2, 12.7, 2.3), "eee8dc")
    # Modillion cornice, plain third stage, and the string under the belfry.
    band(m, 20.15, TW+.5, .3, PALE)
    if m.detail:
        for f in faces:
            for i in range(15):
                f.box(c-4.55+.65*i, 20.45, .28, .5, .26, SHADE, .36)
    band(m, 20.71, TW+1.25, .4, PALE, PALE)
    band(m, 21.1, TW-.1, 3.4, STONE)
    band(m, 24.5, TW+.5, .42, PALE, PALE)
    clock(m, TY+TW/2)
    belfry(m)


def belfry(m):
    w = TW-.65
    band(m, 24.9, w, 9.3, STONE)
    for f in m.walls(rectangle(TX, TY, w, w)):
        c = w/2
        f.arch(c, 25.7, 3.6, 7.9, PALE, .09, 12 if m.detail else 6)
        f.arch(c, 26.9, 2.55, 6.15, DARK, .14, 12 if m.detail else 6)
        if m.detail:
            for i in range(13):
                f.box(c, 27.05+.4*i, 2.5, .22, .1, LOUVRE, .2)
            f.box(c, 33.3, .55, .4, .75, PALE, .2)
        for o in (-3.72, -2.45, 2.45, 3.72):
            f.box(c+o, 24.9, .86, .42, 9.2, PALE, .13)
            if m.detail:
                f.box(c+o, 24.9, 1.02, .56, .45, STONE, .17)
                f.box(c+o, 33.35, 1.12, .62, .48, STONE, .2)
    band(m, 34.1, TW-.1, .85, STONE)
    band(m, 34.95, TW+.55, .4, PALE)
    band(m, 35.35, TW+1.3, .5, PALE, LEAD)
    # Open balustrade between solid corner blocks.
    h, z = TW/2-.45, 35.85
    band(m, z, TW-.3, .75, STONE, LEAD)
    for sx in (-1, 1):
        for sy in (-1, 1):
            pinnacle(m, TX+sx*(h-.45), TY+sy*(h-.45), z)
    for f in m.walls(rectangle(TX, TY, 2*h, 2*h)):
        c = f.length/2
        f.box(c, z+2.0, f.length-3, .5, .28, PALE, -.1)
        if m.detail:
            for i in range(11):
                x, y = f.xy(c-2.45+.49*i, -.1)
                m.column(x, y, z+.75, .1, 1.25, PALE, 5, .16, cap=False)
        else:
            f.panel(c, z+.75, f.length-3, 1.25, SHADE, -.3)


def pinnacle(m, x, y, z):
    """Four scrolls leaning together under an urn."""
    m.box(x, y, z, 1.95, 1.95, 2.45, STONE, top=PALE, bottom=False)
    z += 2.45
    if m.detail:
        for i in range(4):
            a = pi/4+i*pi/2
            path = [(.98, 0), (1.02, .55), (.62, 1.05), (.36, 1.75), (.3, 2.45)]
            m.rail([(x+r*cos(a), y+r*sin(a), z+.1+h) for r, h in path], .17, PALE, 4)
    else:
        m.prism(rectangle(x, y, 1.5, 1.5), z, z+1.2, PALE, roof=rectangle(x, y, .7, .7), cap=False)
        m.prism(rectangle(x, y, .7, .7), z+1.2, z+2.5, PALE, roof=rectangle(x, y, .5, .5))
    m.box(x, y, z+2.5, .72, .72, .2, PALE)
    m.lathe(x, y, [(.14, z+2.7), (.36, z+3.2), (.16, z+3.65), (.24, z+3.95), (0, z+4.5)], PALE, 8 if m.detail else 5)


def spire(m):
    n = 36 if m.detail else 12
    ring = lambda z, r, h, tint=PALE, top=None: m.column(TX, TY, z, r, h, tint, n, cap=top)
    # Colonnaded drum: twelve columns standing free of a round core.
    ring(36.6, 3.45, 3.6, STONE)
    ring(40.2, 3.6, .4, PALE)
    ring(40.6, 2.1, 5.3, STONE)
    for i in range(12):
        x, y = TX+2.88*cos(tau*i/12), TY+2.88*sin(tau*i/12)
        m.column(x, y, 40.6, .29, 4.55, PALE, 8 if m.detail else 4, .24, cap=False)
        if m.detail:
            m.box(x, y, 40.6, .74, .74, .2, PALE, tau*i/12)
            m.column(x, y, 44.75, .25, .5, PALE, 8, .42)
    m.lathe(TX, TY, [(2.1, 45.2), (3.2, 45.2), (3.25, 45.85), (3.7, 46.0), (3.75, 46.4), (2.6, 46.45)], PALE, n)
    if m.detail:
        for i in range(36):
            a = tau*(i+.5)/36
            m.box(TX+3.42*cos(a), TY+3.42*sin(a), 45.68, .34, .16, .22, SHADE, a, top=False)
    # Second balustrade.
    ring(46.4, 3.25, .25, STONE)
    ring(47.6, 3.25, .2, PALE)
    for i in range(12):
        a = tau*(i+.5)/12
        m.box(TX+3.1*cos(a), TY+3.1*sin(a), 46.6, .28, .5, 1.05, PALE, a, bottom=False)
        if m.detail:
            for k in (-.17, 0, .17):
                b = tau*i/12+k
                m.column(TX+3.1*cos(b), TY+3.1*sin(b), 46.6, .08, 1.05, STONE, 4, .11, cap=False)
    # The bows: twelve inverted consoles against a round core.
    m.lathe(TX, TY, [(1.72, 46.5), (1.6, 49), (1.45, 51.4)], SHADE, n)
    k = 6 if m.detail else 3
    for i in range(12):
        a = tau*i/12
        t = [j/k for j in range(k+1)]
        path = [(1.72+1.12*cos(u*pi/2)**.8 if u < 1 else 1.72, 47.7+3.3*sin(u*pi/2)) for u in t]
        for (r0, z0), (r1, z1) in zip(path, path[1:]):
            q = []
            for o in (-.17, .17):
                ox, oy = -sin(a)*o, cos(a)*o
                q.append([(TX+r*cos(a)+ox, TY+r*sin(a)+oy, z) for r, z in
                          ((r0, z0), (r1, z1), (max(1.4, r1-.5), z1-.1), (max(1.4, r0-.5), z0-.1))])
            m.quad(q[0][0], q[1][0], q[1][1], q[0][1], PALE)
            if m.detail:
                m.quad(*q[0], STONE)
                m.quad(*q[1], STONE)
    m.lathe(TX, TY, [(1.5, 50.95), (1.85, 51.0), (2.0, 51.45), (1.55, 51.5)], PALE, n)
    # Square upper stage with granite corner columns.
    b = lambda z, w, h, tint, top=None: m.box(TX, TY, z, w, w, h, tint, top=top)
    b(51.45, 2.75, 1.75, STONE, PALE)
    b(53.2, 1.3, 3.05, SHADE)
    for sx in (-1, 1):
        for sy in (-1, 1):
            for dx, dy in ((1.05, 1.05), (1.05, .5), (.5, 1.05)):
                m.column(TX+sx*dx, TY+sy*dy, 53.2, .185, 3.05, GREY, 7 if m.detail else 4, .16, cap=False)
    b(56.2, 2.6, .35, GREY)
    b(56.55, 3.1, .4, GREY, LEAD)
    m.prism(rectangle(TX, TY, 1.95, 1.95), 56.95, 59, STONE, roof=rectangle(TX, TY, 1.3, 1.3))
    if m.detail:
        for i in range(4):
            a = pi/4+i*pi/2
            m.rail([(TX+r*cos(a), TY+r*sin(a), z) for r, z in ((1.7, 57.1), (1.6, 57.9), (1.1, 58.5), (.95, 59.1))], .16, PALE, 4)
    b(59, 1.55, .25, PALE)
    m.prism(rectangle(TX, TY, 1.25, 1.25), 59.25, 65.1, PALE, roof=rectangle(TX, TY, .32, .32))
    b(65.1, .5, .22, GREY)
    # Gilded ball and winged dragon vane.
    m.ellipsoid(TX, TY, 65.78, .4, .4, .4, GOLD, 10 if m.detail else 6, 6 if m.detail else 4)
    m.beam((TX, TY, 66), (TX, TY, 66.85), .07, GOLD, 5)
    p = lambda s, z, o=0: (TX+s, TY+o, z)
    m.rail([p(-1.25, 66.95), p(-.8, 66.75), p(-.3, 66.95), p(.35, 66.95), p(.8, 67.2), p(1.2, 67.15)], .13, GOLD, 4)
    for o in (-.38, .38):
        m.tri(p(-.35, 67), p(.4, 67), p(-.35, 67.6, o), GOLD)


def build(m):
    if m.detail:
        m.cap([tuple(q) for q in PLACE["lot"]["ground"]], .04, PAVE)
    nave(m)
    vestry(m)
    tower(m)
    spire(m)
