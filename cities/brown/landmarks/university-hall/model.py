"""University Hall. Seventeen brick bays, twin pediments, eight chimneys and an open belfry."""
from math import pi, sin, cos, tau
from art import brick, ashlar, shingle, metal, glass, warm, brass, circle, rectangle

PLACE = dict(name="University Hall", group="civic", at=[-71.40384801781128, 41.8261440534216],
             angle=.77, view=[0, 0, 8, 18.75, 57, 62], detail=58, replace=[])

BRICK = brick("8a5b4c")
BELT = "6c463d"
ARCH = "7d463b"
STONE = ashlar("8b867c")
TRIM = "ece5d3"
SLATE = shingle("767b82")
DECK = "565b61"
STACK = brick("a0503f")
COPPER = metal("8fbcaa")
GOLD = brass("f6c65b")
DOOR = "3a4c53"
STEP = "8d6257"
IRON = "2f3437"
PANE = glass("4a5a68")
ROOM = warm("5c666c")

# Survey fit: eave rectangle, cross gables, roof deck and their elevations.
EX, EY, PX, PY = 7.7, 23.5, 10.7, 5.68
EAVE, RIDGE, DX, DY = 12.6, 15.02, 1.62, 17.42
LIP = .55                    # estimated cornice projection beyond the brick
BASE, FOOT = .8, -1.9
BELTS = (3.85, 6.6, 9.3)
# sill, height, arched head
FLOORS = ((1.65, 2.0, True), (4.42, 2.0, True), (7.17, 1.95, True), (9.82, 1.42, False))


def cross(off=0.):
    """Building outline with both pavilions, moved outward from the brick face."""
    a, b, c, d = EX-LIP+off, EY-LIP+off, PX-LIP+off, PY-LIP+off
    return [(a, -b), (a, -d), (c, -d), (c, d), (a, d), (a, b),
            (-a, b), (-a, d), (-c, d), (-c, -d), (-a, -d), (-a, -b)]


def head(w, s, z, width, h, tint, out, rise):
    """Panel with a shallow segmental head. The crown is at z+h."""
    if not rise:
        w.panel(s, z, width, h, tint, out)
        return
    w.panel(s, z, width, h-rise, tint, out)
    n = 4
    pts = [w.pt(s+width*(.5-i/n), z+h-rise+rise*(1-(2*i/n-1)**2), out) for i in range(n+1)]
    for i in range(1, n):
        w.model.tri(pts[0], pts[i], pts[i+1], tint)


def window(w, s, floor, occupied):
    z, h, arched = FLOORS[floor]
    fill = ROOM if occupied else PANE
    rise = .16 if arched else 0
    w_ = 1.2
    if not w.model.detail:
        w.panel(s, z, w_, h, TRIM, .06)
        w.panel(s, z+.16, w_-.3, h-.34, fill, .13)
        return
    if arched:
        head(w, s, z+h-.42, w_+.16, .66, ARCH, .035, .17)
    head(w, s, z, w_, h, TRIM, .075, rise)
    head(w, s, z+.15, w_-.3, h-.29, fill, .11, rise*.75)
    w.box(s, z-.06, w_+.1, .2, .11, TRIM, .06)
    for i in (-1, 0, 1):
        w.panel(s+i*.225, z+.15, .032, h-.36, TRIM, .135)
    w.panel(s, z+h*.5-.035, w_-.3, .075, TRIM, .155)
    for t in (.25, .75):
        w.panel(s, z+.1+(h-.2)*t, w_-.3, .032, TRIM, .145)


def entrance(w, s, rails, steps):
    """Panelled double door above the stone base, with a flight down to the lawn."""
    m = w.model
    head(w, s, BASE+.1, 1.72, 2.85, TRIM, .075, .2)
    w.panel(s, BASE+.12, 1.32, 2.42, DOOR, .12)
    for i in range(steps if m.detail else 3):
        k = i if m.detail else i*(steps-1)/2
        w.box(s, FOOT, 2.05, .6+.32*k, BASE+.1-.17*k-FOOT, STEP, .3+.16*k)
    if not m.detail:
        return
    head(w, s, BASE+2.65, 1.95, .52, ARCH, .035, .2)
    w.panel(s, BASE+.12, .035, 2.42, "22302f", .145)
    for side in (-1, 1):
        for z, h in ((.3, .62), (1.06, .3), (1.5, .82)):
            w.panel(s+side*.33, BASE+z, .42, h, "4b6068", .14)
        if rails:
            u = s+side*1.0
            end = .5+.32*(steps-1)
            def top(d):
                return BASE+1.05-max(0, d-.5)*.53
            m.rail([w.pt(u, top(0), .2), w.pt(u, top(0), .5), w.pt(u, top(end), end)], .03, IRON, 4)
            for t in range(steps):
                d = end-t*.32
                m.beam(w.pt(u, top(d)-1.0, d), w.pt(u, top(d), d), .018, IRON, 3)


def facade(m):
    for k, w in enumerate(m.walls(cross())):
        if k in (0, 4, 6, 10):               # seven-bay wings
            stops = [.5+(w.length-1.0)*(i+.5)/7 for i in range(7)]
            door = 4 if k in (0, 6) else 2
        elif k in (2, 8):                    # projecting centre
            stops, door = [w.length/2+i*2.85 for i in (-1, 0, 1)], 1
        elif k in (5, 11):                   # north and south ends
            stops, door = [w.length/2+i*4.1 for i in (-1, 0, 1)], None
        else:
            continue                         # blind returns of the pavilions
        for i, s in enumerate(stops):
            for f in range(4):
                if f == 0 and i == door:
                    continue
                lit = (i*5+f*7+k*3+i*f) % 13 in (2, 7)
                window(w, s, f, lit)
            # South of the middle the lawn falls away and shows basement lights.
            low = k in (0, 2, 8, 10, 11)
            if m.detail and low and i != door:
                head(w, s, .02, 1.25, .66, TRIM, .11, .16)
                head(w, s, .1, .95, .44, PANE, .15, .1)
                for j in (-1, 0, 1):
                    w.panel(s+j*.24, .1, .03, .38, TRIM, .175)
        if door is not None:
            # The lawn is higher at the north doors, so their flights are short.
            entrance(w, stops[door], k not in (2, 8), 3 if k in (4, 6) else 7)
            if k not in (2, 8) or m.detail:
                m.light(*w.pt(stops[door], 2.7, 1.1), 5.5, "ffbf84")
        if m.detail and k in (5, 11):        # downspouts by the end corners
            for s in (.45, w.length-.45):
                m.beam(w.pt(s, .5, .12), w.pt(s, 11.7, .12), .07, "4d4742", 5)


def roof(m):
    def both(points, tint):
        """One face, repeated by half-turn on the opposite side."""
        for t in (1, -1):
            m_ = [(t*x, t*y, z) for x, y, z in points]
            if len(m_) == 4:
                m.quad(*m_, tint)
            else:
                m.tri(*m_, tint)
    # Main slopes and hipped ends, all pitched alike.
    both([(EX, -EY, EAVE), (EX, EY, EAVE), (DX, DY, RIDGE), (DX, -DY, RIDGE)], SLATE)
    both([(EX, EY, EAVE), (-EX, EY, EAVE), (-DX, DY, RIDGE), (DX, DY, RIDGE)], SLATE)
    m.quad((-DX, -DY, RIDGE), (DX, -DY, RIDGE), (DX, DY, RIDGE), (-DX, DY, RIDGE), DECK)
    # Cross gables die into the slopes along diagonal valleys.
    both([(PX, 0, RIDGE), (DX, 0, RIDGE), (EX, -PY, EAVE), (PX, -PY, EAVE)], SLATE)
    both([(PX, PY, EAVE), (EX, PY, EAVE), (DX, 0, RIDGE), (PX, 0, RIDGE)], SLATE)
    for t in (-1, 1):
        # Raised spine on each hip, picked up by the centre returns.
        m.prism([(-.4, t*DY-.05), (.4, t*DY-.05), (.4, t*DY+.05), (-.4, t*DY+.05)], RIDGE-.3, RIDGE+.03, SLATE)
        a, b, c = t*DY, t*(DY+4.4), RIDGE
        ring = [(-.38, a), (.38, a), (.38, b), (-.38, b)]
        if t < 0:
            ring = [ring[3], ring[2], ring[1], ring[0]]
        zs = [c+.02 if abs(y) < DY+.1 else EAVE+1.5 for x, y in ring]
        top = [(x, y, z) for (x, y), z in zip(ring, zs)]
        m.quad(*top, SLATE)
        for i in range(4):
            p, q = top[i], top[(i+1) % 4]
            m.quad((p[0], p[1], EAVE), (q[0], q[1], EAVE), q, p, SLATE)


def pediments(m):
    rise = RIDGE-EAVE
    for t in (-1, 1):
        w = m.wall((t*(PX-LIP), -t*PY), (t*(PX-LIP), t*PY))
        c = PY
        m.tri(w.pt(0, EAVE, .02), w.pt(2*c, EAVE, .02), w.pt(c, RIDGE, .02), BRICK)
        # Raking cornice in two steps, wide board behind and crown in front.
        for depth, drop, lift in ((.3, .62, -.02), (LIP+.04, .3, .05)):
            for a in (-1, 1):
                foot, peak = c+a*(c+.03), c
                lo, hi = (foot, peak) if a < 0 else (peak, foot)
                zl, zh = (EAVE, RIDGE) if a < 0 else (RIDGE, EAVE)
                m.quad(w.pt(lo, zl-drop, depth), w.pt(hi, zh-drop, depth),
                       w.pt(hi, zh+lift, depth), w.pt(lo, zl+lift, depth), TRIM)
                m.quad(w.pt(hi, zh-drop, 0), w.pt(hi, zh-drop, depth),
                       w.pt(lo, zl-drop, depth), w.pt(lo, zl-drop, 0), TRIM)
        # Round attic light.
        z, n = EAVE+.93, 16 if m.detail else 8
        def at(j, r, d):
            return w.pt(c+r*cos(tau*j/n), z+r*sin(tau*j/n), d)
        for j in range(n):
            m.tri(w.pt(c, z, .1), at(j, .44, .1), at(j+1, .44, .1), PANE)
            m.quad(at(j, .43, .13), at(j, .63, .13), at(j+1, .63, .13), at(j+1, .43, .13), TRIM)
        if m.detail:
            for j in range(3):
                a = pi*j/3+pi/2
                p, q = [w.pt(c+s*.45*cos(a), z+s*.45*sin(a), .13) for s in (-1, 1)]
                m.beam(p, q, .02, TRIM, 4)


def balustrade(m):
    x, y, z = DX+.08, DY+.08, RIDGE-.03
    ring = rectangle(0, 0, 2*x, 2*y)
    for w in m.walls(ring):
        w.box(w.length/2, z, w.length, .14, .12, TRIM)
        w.box(w.length/2, z+.78, w.length, .17, .1, TRIM)
        n = max(1, round(w.length/3.5))
        for i in range(n+1):
            w.box(w.length*i/n, z, .22, .22, .98, TRIM)
        if m.detail:
            k = round(w.length/.36)
            for i in range(k):
                w.box(w.length*(i+.5)/k, z+.12, .085, .085, .66, TRIM, top=False)
        else:
            # Pale screens keep the rail reading as a light band from afar.
            for i in range(n*3):
                w.box(w.length*(i+.5)/(n*3), z+.12, .3, .06, .66, TRIM, top=False)


def chimneys(m):
    for x in (-4.35, 4.35):
        for y in (-17.6, -4.55, 4.7, 17.5):
            m.box(x, y, 12.9, 1.5, 1.5, 3.8, STACK, top=False, bottom=False)
            m.box(x, y, 16.68, 1.72, 1.72, .18, BELT)
            m.box(x, y, 16.86, 1.6, 1.6, .14, "555250")
            if m.detail:
                m.box(x, y, 17.0, .6, .6, .07, "34383a", bottom=False)
                m.box(x, y, 13.75, 1.62, 1.62, .1, "a8aaa8", top=False, bottom=False)


def belfry(m):
    phase = pi/8
    m.column(0, 0, RIDGE-.05, 1.42, .75, TRIM, 8, phase=phase)
    m.column(0, 0, RIDGE+.7, 1.55, .13, TRIM, 8, phase=phase)
    foot, spring, top = RIDGE+.83, 18.0, 18.85
    ring = circle(0, 0, 1.24, 8, phase)
    for p in ring:
        m.column(*p, foot, .15, top-foot, TRIM, 6 if m.detail else 4, cap=False)
    for w in m.walls(ring):
        s, r, n = w.length/2, w.length/2-.12, 6 if m.detail else 2
        for side in (.09, -.09):
            for i in range(n):
                a, b = pi*(1-i/n), pi*(1-(i+1)/n)
                q = [w.pt(s+r*cos(a), spring+r*sin(a), side), w.pt(s+r*cos(b), spring+r*sin(b), side),
                     w.pt(s+r*cos(b), top, side), w.pt(s+r*cos(a), top, side)]
                m.quad(*(q if side > 0 else q[::-1]), TRIM)
    # Bell and its hanger.
    m.lathe(0, 0, [(.42, 16.95), (.36, 17.1), (.26, 17.5), (.08, 17.72)], metal("6d5a3c"), 10 if m.detail else 6)
    m.beam((0, 0, 17.65), (0, 0, 18.85), .05, IRON, 4)
    m.cap(ring[::-1], top-.02, "c9c6b8")
    for r, z, h in ((1.38, 18.8, .22), (1.52, 19.02, .16), (1.62, 19.18, .1)):
        m.column(0, 0, z, r, h, TRIM, 8, phase=phase)
        m.cap(circle(0, 0, r, 8, phase)[::-1], z, TRIM)
    # Concave copper cap, then the gilt mast and vane.
    prof = [(1.62, 19.28), (1.1, 19.55), (.68, 19.95), (.36, 20.45), (.12, 20.75)]
    for (r1, z1), (r2, z2) in zip(prof, prof[1:]):
        m.column(0, 0, z1, r1, z2-z1, COPPER, 8, upper=r2, cap=False, phase=phase)
    n = 10 if m.detail else 6
    m.ellipsoid(0, 0, 20.92, .25, .25, .25, GOLD, n, 5)
    m.beam((0, 0, 21.0), (0, 0, 22.4), .085, GOLD, 6, .05)
    m.ellipsoid(0, 0, 22.45, .13, .13, .13, GOLD, 8, 4)
    m.beam((0, 0, 22.5), (0, 0, 23.85), .032, IRON, 4)
    for a in (0, pi/2):
        m.beam((-.5*cos(a), -.5*sin(a), 23.0), (.5*cos(a), .5*sin(a), 23.0), .025, IRON, 4)
    # A plain arrow stands in for the ornate vane.
    m.box(0, -.08, 23.55, .05, 1.0, .16, GOLD)
    for a, b, c in (((0, .42, 23.42), (0, .82, 23.63), (0, .42, 23.84)),
                    ((0, -.75, 23.44), (0, -.45, 23.63), (0, -.75, 23.82))):
        m.tri(a, b, c, GOLD)
        m.tri(c, b, a, GOLD)


def build(m):
    m.prism(cross(.1), FOOT, BASE, STONE)
    m.prism(cross(), BASE, EAVE-.5, BRICK, cap=False)
    for z in BELTS:
        m.prism(cross(.07 if m.detail else .1), z, z+.2, BELT)
    # Stepped wooden cornice follows the wings and the pavilions.
    for off, z, top in ((.12, 11.45, 11.95), (.32, 11.95, 12.25), (LIP, 12.25, EAVE)):
        m.prism(cross(off), z, top, TRIM, bottom=True)
    facade(m)
    roof(m)
    pediments(m)
    balustrade(m)
    chimneys(m)
    belfry(m)
    if m.detail:
        # Pale roof hatch south of the belfry.
        m.box(.1, -4.6, RIDGE, .8, .8, .45, "d8d8d2")
