"""Claudia Taylor Johnson Hall · Austin's 1914 post office on Sixth Street."""
from math import pi, sin
from art import ashlar, circle, edges, glass, lit, metal, rectangle, warm, washed
from details import hip, pediment

PLACE = dict(
    name="Claudia Taylor Johnson Hall",
    at=[-97.7447381, 30.2689163],
    angle=-17.6,
    group="building",
    order=93,
    view=[0, -3, 4.5, 19.55, 43, 64],
    detail=62,
    replace=[[0, 0, 4, 4]],
    anchor=[0, -10.2, 15.2],
)

STONE = ashlar("e6d8b8")
TRIM = "efe2c6"
SHAFT = washed("d6c39d")
PALE = "eee3cb"
GRANITE = "b39a8b"
ROOF = "e2dfd5"
IRON = metal("37383a")
BRONZE = "6b5040"
DARK = glass("39444b")
ROOM = warm("5a5348")


def ring(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def rim(m, outer, inner, foot, floor, top, paint):
    """A parapet with one owner for each outside, top and inside face."""
    m.sides(outer, foot, outer, top, paint)
    m.cap(outer, top, PALE, [inner[::-1]])
    m.sides(inner[::-1], floor, inner[::-1], top, PALE)


def sash(m, w, s, z, wide, high, on=False, arched=False, frame=PALE):
    """Stone surround, bronze sash and a sill. The pane survives far away."""
    shape = w.arch if arched else w.panel
    n = dict(n=8 if m.detail else 4) if arched else {}
    shape(s, z, wide, high, ROOM if on else DARK, .10, **n)
    if not m.detail:
        return
    shape(s, z-.05, wide+.46, high+.28, frame, .04, **n)
    shape(s, z, wide+.02, high+.02, BRONZE, .07, **n)
    for k in ((-1, 1) if wide > 2.4 else (0,)):
        w.panel(s+k*wide/6, z, .10, high*(.98 if k == 0 else 1), BRONZE, .135)
    w.panel(s, z+high*(.62 if not arched else .66), wide, .09, BRONZE, .14)
    w.box(s, z-.2, wide+.62, .34, .17, frame, .1)


def column(m, x, y, z, top):
    """Ionic by silhouette: spreading base, tapered shaft and paired scrolls."""
    n = 12 if m.detail else 6
    m.column(x, y, z+.34, .53, top-z-.94, SHAFT, n, .45, cap=False)
    m.box(x, y, top-.2, 1.24, 1.12, .2, TRIM)
    if not m.detail:
        return
    m.box(x, y, z, 1.34, 1.34, .16, PALE)
    m.column(x, y, z+.16, .66, .18, PALE, 12, .56)
    m.column(x, y, top-.62, .45, .42, PALE, 12, .56, cap=False)
    for sign in (-1, 1):
        a, b = (x+sign*.52, y-.55, top-.4), (x+sign*.52, y+.55, top-.4)
        m.beam(a, b, .215, PALE, 8)
        for p in (a, b):
            d = -.012 if p is a else .012
            pts = [(u, h) for u, h in circle(p[0], p[2], .215, 8)]
            for (u, h), (t, k) in edges(pts):
                q = [(p[0], p[1]+d, p[2]), (u, p[1]+d, h), (t, p[1]+d, k)]
                m.tri(*(q if p is a else q[::-1]), PALE)


def lamp(m, x, y, z):
    m.column(x, y, z, .34, .3, IRON, 8, .2)
    m.column(x, y, z+.3, .12, 2.35, IRON, 8, .085)
    m.column(x, y, z+2.65, .2, .12, IRON, 8)
    m.ellipsoid(x, y, z+3.06, .31, .31, .31, lit("fff0c8"), 8, 5)
    m.light(x, y, z+3.06, 6.2, "ffce8c")


def front(m):
    base, soffit, ledge = .8, 9.6, 12.2
    # Pavilions stand forward of a five-bay porch. One notched shell owns both.
    plan = [(-16.1, -17.2), (-9.9, -17.2), (-9.9, -14), (9.9, -14),
            (9.9, -17.2), (16.1, -17.2), (16.1, -4.4), (-16.1, -4.4)]
    m.prism(plan, base, soffit, STONE, cap=False)
    m.box(0, -11.1, -2.4, 32.7, 14.2, 2.4+base, GRANITE, top="cfbfae", bottom=False)
    m.box(0, -10.8, soffit, 32.2, 12.8, ledge-.62-soffit, STONE, top=False)
    # Architrave line, modillions, then the widest course.
    top = ring(-16.1, -17.2, 16.1, -4.4)
    walls = m.walls(top)
    for i in (0, 1, 3):
        w = walls[i]
        c = w.length/2
        w.box(c, 10.18, w.length+.3, .3, .2, PALE, .02)
        if m.detail:
            w.box(c, 11.12, w.length+.36, .36, .24, PALE, .02)
            n = round(w.length/1.09)
            for j in range(n):
                w.box((j+.5)*w.length/n, 11.34, .38, .84, .26, PALE, .42)
    m.box(0, -11.25, ledge-.62, 34.1, 13.9, .62, TRIM)
    rim(m, ring(-15.75, -17.5, 15.75, -3.85), ring(-15.3, -17.05, 15.3, -5.85),
        ledge, 12.7, 13.65, STONE)
    hip(m, 0, -11.45, 12.75, 30.6, 11.2, 1.63, ROOF)
    # Paired attic vents mark the join with the old mail hall.
    for x in (-12.35, 12.35):
        plan = rectangle(x, -4.62, 2.05, 1.7)
        m.prism(plan, 10.3, 15.86, STONE, cap=False)
        m.box(x, -4.62, 15.86, 2.5, 2.12, .22, PALE)
        m.box(x, -4.62, 16.08, 1.7, 1.35, .22, PALE, bottom=False)
        for w in m.walls(plan):
            w.panel(w.length/2, 14.28, .72, 1.22, "514b45", .04)
    m.box(4, -7.25, 13, 1.7, 2.1, 1.6, "d8d7d0", bottom=False)
    for x in (-6.4, -3.2):
        m.box(x, -13.6, 12.9, .75, .75, .72, "8b7a6b", bottom=False)
    m.column(.35, -16.15, 12.7, .085, 9.1, metal("c4c0b5"), 6, .05)

    # Sixth Street: three rooms remain occupied at both detail levels.
    south = m.wall((-16.1, -17.2), (16.1, -17.2))
    for k, x in enumerate((-13.05, 13.05)):
        s = x+16.1
        sash(m, south, s, 2.35, 1.55, 2.55, k == 1)
        sash(m, south, s, 6.75, 2.75, 1.85, k == 0)
        edge = 16.1+(-10.38 if k == 0 else 10.38)
        south.box(edge, base, .86, .3, soffit-base, PALE, .02)
        if m.detail:
            south.box(s, 5.27, .34, .24, .55, PALE, .1)
            south.box(s, 6.3, 3.62, .66, .24, PALE, .28)
            for j in range(4):
                south.box(s+(j-1.5)*.86, 5.76, .24, .4, .54, PALE, .16)
    porch = m.wall((-9.9, -14), (9.9, -14))
    for j in range(5):
        s = 9.9+(j-2)*3.6
        sash(m, porch, s, base, 1.76, 4.35, j in (1, 2), arched=True)
        sash(m, porch, s, 6.72, 1.5, 2.1, j == 3)
        porch.box(s, 6.38, 2.1, .74, .2, PALE, .37)
        if m.detail:
            porch.box(s, 5.38, .42, .26, .72, PALE, .1)
            rail = [porch.xy(s-.98, .02), porch.xy(s-.98, .68),
                    porch.xy(s+.98, .68), porch.xy(s+.98, .02)]
            for a, b in zip(rail, rail[1:]):
                for z in (6.66, 7.36):
                    m.wire((*a, z), (*b, z), .035, IRON)
            for t in range(9):
                p = porch.xy(s-.98+t*.245, .68)
                m.wire((*p, 6.58), (*p, 7.36), .02, IRON)
    for j in range(6):
        column(m, (j-2.5)*3.6, -16.62, base, soffit)
    for x in (-7.2, 0, 7.2):
        m.light(x, -15.4, 1.4, 5.4, "ffc783")

    # Wide public stair, granite cheek blocks and the two globe lamps.
    n = 9 if m.detail else 3
    for j in range(n):
        y1, y0 = -18.2, -18.2-2.9*(j+1)/n
        a = y1-2.9*j/n
        z = base-1.42*(j+1)/(n+1)
        m.box(0, (a+y0)/2, -2.4, 20, a-y0, z+2.4, "c6b2a3", bottom=False)
    for x in (-10.85, 10.85):
        m.box(x, -19.35, -2.4, 1.7, 2.3, 2.95, GRANITE, top="c4afa0", bottom=False)
        lamp(m, x, -19.4, .55)
    if m.detail:
        for x in (-7.2, -3.6, 0, 3.6, 7.2):
            m.wire((x, -18.3, 1.68), (x, -21, .3), .035, IRON)
            for y, z in ((-18.3, .7), (-19.65, .02), (-21, -.62)):
                m.wire((x, y, z), (x, y, z+(.98 if y > -20 else .92)), .03, IRON)


def hall(m):
    """Low-gabled mail room with the broad segmental opening to the plaza."""
    x, n = 15.7, 16.3
    outer = ring(-x, -4.5, x, n)
    for i, w in enumerate(m.walls(outer)):
        if i in (0, 2):
            continue
        m.quad(w.pt(0, -2.4), w.pt(w.length, -2.4), w.pt(w.length, 11.05), w.pt(0, 11.05), STONE)
        w.box(w.length/2, 10.12, w.length, .4, .36, PALE, .2)
        inside = -.45
        m.quad(w.pt(0, 11.05), w.pt(w.length, 11.05), w.pt(w.length, 11.05, inside),
               w.pt(0, 11.05, inside), PALE)
        m.quad(w.pt(w.length, 10.4, inside), w.pt(0, 10.4, inside),
               w.pt(0, 11.05, inside), w.pt(w.length, 11.05, inside), PALE)
        # Clerestory over the side wing, two of its rooms occupied.
        for j in range(5):
            sash(m, w, w.length*(j+.5)/5, 8.95, 1.35, 1.0, (i, j) in ((3, 1), (3, 3)))
    for sign in (-1, 1):
        q = [(0, -4.4, 11.72), (0, n-.4, 11.72), (sign*15.3, n-.4, 10.55), (sign*15.3, -4.4, 10.55)]
        m.quad(*(q if sign < 0 else q[::-1]), ROOF)
    north = m.wall((x, n), (-x, n))
    # Shoulders stay level before the shallow gable rises.
    crest = [(-x, 11.05), (-11.6, 11.05), (0, 12.32), (11.6, 11.05), (x, 11.05)]
    for (a, za), (b, zb) in zip(crest, crest[1:]):
        sa, sb = x+a, x+b
        m.quad(north.pt(sa, -2.4), north.pt(sb, -2.4), north.pt(sb, zb), north.pt(sa, za), STONE)
        m.quad(north.pt(sb, 10.3, -.45), north.pt(sa, 10.3, -.45),
               north.pt(sa, za, -.45), north.pt(sb, zb, -.45), PALE)
        for low, high, out in ((-.88, -.62, .28), (-.2, .06, .16)):
            u = [north.pt(sa, za+low, out), north.pt(sb, zb+low, out),
                 north.pt(sb, zb+high, out), north.pt(sa, za+high, out)]
            m.quad(*u, PALE)
            back = -.45 if high > 0 else 0
            m.quad(u[3], u[2], north.pt(sb, zb+high, back), north.pt(sa, za+high, back), PALE)
            m.quad(north.pt(sa, za+low, 0), north.pt(sb, zb+low, 0), u[1], u[0], PALE)
    plaza_window(m, north, x)
    for sign in (-1, 1):
        tall(m, north, x+sign*12.65, 1.3, 2.3, 5.0, sign < 0)
    for a, b in ((-9.6, 7.8), (-4.2, 7.4), (1.8, 7), (8.2, 6.6)):
        z = 11.72-abs(a)*.0765
        m.prism(rectangle(a, b, 1.1, 1.1), z-.1, z+.34, "8b7a6b",
                roof=rectangle(a, b, .22, .22))


def tall(m, w, s, z, wide, high, on):
    """Later plaza windows: slim dark grids, with only one small lit pane."""
    w.panel(s, z, wide, high, DARK, .07)
    if on:
        w.panel(s-wide/4, z+.1, wide/2-.1, high*.42, ROOM, .09)
    if m.detail:
        for k in range(1, max(2, round(wide/.8))):
            u = s-wide/2+wide*k/max(2, round(wide/.8))
            m.wire(w.pt(u, z, .12), w.pt(u, z+high, .12), .035, IRON)
        for k in range(1, 5):
            m.wire(w.pt(s-wide/2, z+high*k/5, .12), w.pt(s+wide/2, z+high*k/5, .12), .035, IRON)
        for sign in (-1, 1):
            w.panel(s+sign*wide/2, z, .13, high, IRON, .11)
        w.panel(s, z+high-.13, wide, .13, IRON, .115)


def plaza_window(m, w, mid):
    half, sill, spring, rise = 9.6, .4, 6.55, 1.75

    def crown(u):
        return spring+rise*sin(pi/2*(1-abs(u)/half))**.8 if abs(u) < half else spring

    n = 20 if m.detail else 10
    us = [half*(2*i/n-1) for i in range(n+1)]
    for a, b in zip(us, us[1:]):
        m.quad(w.pt(mid+a, sill, .06), w.pt(mid+b, sill, .06),
               w.pt(mid+b, crown(b), .06), w.pt(mid+a, crown(a), .06), DARK)
        m.quad(w.pt(mid+a, crown(a)-.22, .15), w.pt(mid+b, crown(b)-.22, .15),
               w.pt(mid+b, crown(b)+.02, .15), w.pt(mid+a, crown(a)+.02, .15), IRON)
        if m.detail:
            m.quad(w.pt(mid+a, crown(a)+.02, .12), w.pt(mid+b, crown(b)+.02, .12),
                   w.pt(mid+b, crown(b)+.62, .12), w.pt(mid+a, crown(a)+.62, .12), PALE)
    bay = 2*half/5
    for u, z, dw, dh in ((-7.2, 1.6, 1.0, 1.35), (.65, .55, 1.05, 1.5), (4.9, 3.1, 1.0, 1.4)):
        w.panel(mid+u, z, dw, dh, ROOM, .09)
    for j in range(6):
        u = -half+j*bay
        inner = max(-half+.17, min(half-.17, u))
        w.panel(mid+inner, sill, .34, crown(inner)-sill, IRON, .17)
    w.panel(mid, 6.0, 2*half, .4, IRON, .18)
    for sign in (-1, 1):
        w.panel(mid+sign*2*bay, sill, bay, .95, IRON, .14)
    if m.detail:
        for j in range(5):
            for k in range(1, 4):
                u = -half+bay*(j+k/4)
                m.wire(w.pt(mid+u, sill, .13), w.pt(mid+u, crown(u)-.2, .13), .03, IRON)
        for z in (1.4, 2.35, 3.3, 4.25, 5.2):
            m.wire(w.pt(mid-half, z, .13), w.pt(mid+half, z, .13), .03, IRON)


def wing(m, side):
    """Single-storey flank with its own cornice and shallow roof tray."""
    outside, inside = side*(21.5 if side > 0 else 21.25), side*15
    x0, x1 = sorted((inside, outside))
    plan = ring(x0, -15.7, x1, 16.3)
    walls = m.walls(plan)
    faces = [walls[0], walls[1 if side > 0 else 3], walls[2]]
    m.cap(plan, 7.55, ROOF)
    for w in faces:
        c = w.length/2
        m.quad(w.pt(0, -2.4), w.pt(w.length, -2.4), w.pt(w.length, 8.8), w.pt(0, 8.8), STONE)
        m.quad(w.pt(0, 8.8), w.pt(w.length, 8.8), w.pt(w.length, 8.8, -.45), w.pt(0, 8.8, -.45), PALE)
        m.quad(w.pt(w.length, 7.55, -.45), w.pt(0, 7.55, -.45),
               w.pt(0, 8.8, -.45), w.pt(w.length, 8.8, -.45), PALE)
        w.box(c, 7.12, w.length+.8, .4, .36, TRIM, .2)
        if m.detail:
            w.panel(c, 6.2, w.length, .16, PALE, .05)
    # Pink granite plinth fades into the higher ground beside the plaza.
    m.box((x0+x1)/2, -.05, -2.4, x1-x0+.24, 31.7, 3.2, GRANITE, bottom=False)

    s = faces[0]
    at = s.length/2+side*.55
    sash(m, s, at, 2.65, 1.25, 2.1, side > 0)
    if m.detail:
        pediment(s, at, 5.32, 2.15, .66, STONE, PALE, .16)
        s.panel(at, -.15, 1.35, .7, IRON, .16)
    f = faces[1]
    if side < 0:
        # West runs north to south. Seven arched bays face Lavaca Street.
        for j in range(7):
            u = f.length*(j+.5)/7
            sash(m, f, u, 1.75 if j != 3 else 1.1, 1.6, 3.55 if j != 3 else 4.2,
                 j in (1, 4), arched=True)
        f.box(f.length/2, -2, 2.7, 1.3, 3.0, "cfc3b2", .65)
        if m.detail:
            for u in (f.length/2-1.7, f.length/2+1.7):
                f.box(u, 3.35, .2, .34, .5, IRON, .2)
                m.light(*f.pt(u, 3.6, .45), 2.6, "ffc27a")
    else:
        # The tower lobby now encloses this side, south to north.
        sash(m, f, 3.2, 2.65, 1.25, 2.1)
        sash(m, f, 8.5, 3.6, .8, 1.5)
        sash(m, f, 11.4, 2.9, 1.5, 2.3)
        for j in range(3):
            tall(m, f, 16.1+j*3.75, 1.0, 2.75, 5.0, j == 1)
        sash(m, f, 28.6, 1.75, 1.6, 3.55, arched=True)
    p = faces[2]
    tall(m, p, p.length/2-side*.45, 1.3, 3.5, 4.75, False)


def build(m):
    front(m)
    hall(m)
    for side in (-1, 1):
        wing(m, side)
