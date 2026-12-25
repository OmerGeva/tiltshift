"""Arrowhead Stadium · Kansas City, Missouri.

Local +X follows the field to the north-west and +Y points to the press box
on the south-west. Zero is the plaza. The pitch lies about 13 m below it.
"""
from math import atan2, cos, exp, hypot, pi, sin, tau
from art import (
    along, circle, display, edges, glass, lit, metal, pavers, rectangle, seats,
    turf, washed, window,
)

FRONT = (81.72, 12.85, -2.11, -1.30, -.16)  # even harmonics of the upper deck's front rail


def front(a, out=0):
    """Point on the upper deck front, moved outward along the curve's normal."""
    r = sum(k*cos(2*j*a) for j, k in enumerate(FRONT))
    s = sum(-2*j*k*sin(2*j*a) for j, k in enumerate(FRONT))
    x, y = r*cos(a), r*sin(a)
    nx, ny = r*cos(a)+s*sin(a), r*sin(a)-s*cos(a)
    n = hypot(nx, ny)
    return x+out*nx/n, y+out*ny/n, nx/n, ny/n


PLACE = dict(
    name="Arrowhead Stadium", at=[-94.48399037, 39.04893154], angle=133,
    group="attraction", order=1, view=[0, 0, 6, 17.2, 47, -78], detail=150,
    replace=[], anchor=[0, 0, 42],
    clear=[circle(0, 0, 123, 28)],
    # Open the plaza over the sunken bowl. The edge stays beneath the loge.
    cut=[[front(tau*i/40, -2)[:2] for i in range(40)]],
)

CONCRETE = "c9c2b5"
PALE = washed("ddd8cc")
SHADE = "8d877e"
DARK = "3b3d40"
ROOF = "b9b6ae"
STEEL = metal("d6d8d6")
RED = seats("c5333b")
GOLD = seats("dfaa3b")
SUITE = glass("46545e")
FIELD = -13.35
DECK = 5.75  # seat level at the upper front rail
FOOT = -13.05  # first lower row, behind a low field wall
REAR = [(103.6, 0), (103.6, 8), (102.6, 18), (100.6, 36), (97, 56), (92.9, 72), (88, 88),
        (80, 90.1), (72, 92.3), (64, 94.3), (48, 97.4), (32, 99.6), (16, 101), (0, 101.4)]
RIM = REAR + [(-x, y) for x, y in REAR[-2::-1]]
RIM += [(-x, -y) for x, y in RIM[1:-1]]
END = [(122.4, 0), (122, 15), (120.4, 30), (117.7, 45), (110.3, 60), (101, 71), (93, 78)]
PRESS = [(65, 113.2), (55, 115), (45, 116.8), (35, 118.2), (25, 119.1), (15, 119.9), (0, 120.3)]
EAVE = [(75, 88.5), (65, 90.8), (55, 93.5), (45, 95.5), (35, 97.2), (25, 98.5), (15, 99.4), (0, 99.8)]


def reach(x, y, nx, ny):
    """Distance from the front rail to the rear rim."""
    best = 99
    for (a, b), (c, d) in edges(RIM):
        ex, ey = c-a, d-b
        k = nx*ey-ny*ex
        if abs(k) < 1e-9:
            continue
        t = ((a-x)*ey-(b-y)*ex)/k
        u = ((a-x)*ny-(b-y)*nx)/k
        if t > 0 and -.001 <= u <= 1.001:
            best = min(best, t)
    return best


def stations(n):
    """Aisle positions at nearly equal spacing along the front rail."""
    fine = [tau*i/1440 for i in range(1441)]
    run = [0]
    for a, b in zip(fine, fine[1:]):
        p, q = front(a), front(b)
        run.append(run[-1]+hypot(p[0]-q[0], p[1]-q[1]))
    out, j = [], 0
    for i in range(n):
        goal = run[-1]*(i+.5)/n
        while run[j+1] < goal:
            j += 1
        out.append(fine[j]+(goal-run[j])/(run[j+1]-run[j])*(fine[1]-fine[0]))
    return out


def apron(a):
    """The rounded-rectangular wall around the pitch."""
    c, s = abs(cos(a))/61.3, abs(sin(a))/37.6
    r = (c**5.2+s**5.2)**(-1/5.2)
    return r*cos(a), r*sin(a)


def mirror(path):
    """Extend a half arc through its x=0 end."""
    return path+[(-x, y) for x, y in path[-2::-1]]


def football(m):
    z = FIELD
    white = "f4f2e6"
    n = 48 if m.detail else 32
    lawn = [apron(tau*i/n) for i in range(n)]
    # Run slightly under the field wall so the corners stay closed.
    m.cap([(x*1.02, y*1.02) for x, y in lawn], z, turf("4c7a3f"))
    for j in range(10):
        m.cap(rectangle((j-4.5)*9.144, 0, 9.144, 48.77), z+.05, turf("5f9849" if j % 2 else "548c42"))
    for s in (-1, 1):
        m.cap(rectangle(s*50.292, 0, 9.144, 48.77), z+.05, turf("44793b"))
        m.cap(rectangle(0, s*25, 113, 1.3), z+.1, white)
        m.cap(rectangle(s*55.6, 0, 1.6, 49), z+.1, white)
        post = "f0c23c"
        m.wire((s*57.2, 0, z), (s*57.2, 0, z+3), .17, post)
        m.wire((s*57.2, 0, z+3), (s*55, 0, z+3.05), .15, post)
        m.wire((s*55, -2.82, z+3.05), (s*55, 2.82, z+3.05), .14, post)
        for y in (-2.82, 2.82):
            m.wire((s*55, y, z+3.05), (s*55, y, z+13.7), .12, post)
    for j in range(-10, 11, 1 if m.detail else 2):
        m.cap(rectangle(j*4.572, 0, .4 if j % 10 == 0 else .24, 48.77), z+.1, white)
    if m.detail:
        for j in range(-49, 50):
            if j % 5:
                for y in (-23.4, -2.82, 2.82, 23.4):
                    m.cap(rectangle(j*.9144, y, .14, .7), z+.1, white)


def band(m, a, b, z0, z1, tint, out=0):
    """One vertical face. The visible side lies right of a to b."""
    m.quad((*a, z0), (*b, z0), (*b, z1), (*a, z1), tint)


def tread(m, p, q, r, s, tint):
    """Sloping quad. p to q is the front edge, counterclockwise around the bowl."""
    m.quad(q, p, r, s, tint)


def bowl(m):
    n = 48 if m.detail else 28
    turn = stations(n)
    F = [front(a) for a in turn]
    # The last rows under the press box stop at its front wall.
    D = [reach(*f)-(1.9 if f[1] > 0 and abs(f[0]) < 50 else 0) for f in F]
    K = [min(.66, 23.7/d) for d in D]

    def deck(i, d, drop=0):
        x, y, nx, ny = F[i]
        return x+d*nx, y+d*ny, DECK+K[i]*d-drop

    def seat(i, j, d):
        """A row end on bay line i, or where the row meets the rim toward j."""
        if d <= D[i] or D[j] <= D[i]:
            return deck(i, min(d, D[i]))
        return along(deck(i, D[i]), deck(j, D[j]), min(1, (d-D[i])/(D[j]-D[i])))

    def club(i):
        return F[i][1] > 0 and abs(F[i][0]) < 29

    def back(i, d):
        x, y, nx, ny = F[i]
        return x+d*nx, y+d*ny

    def crest(i):
        """Inset and height of the last lower row. The corners dip slightly."""
        a = atan2(abs(F[i][1]), abs(F[i][0]))
        return -6.35-1.1*exp(-((a-.5)/.27)**2)

    foot = [apron(atan2(back(i, -5)[1], back(i, -5)[0])) for i in range(n)]
    for i in range(n):
        j = (i+1) % n
        suites = club(i) and club(j)
        # Lower bowl, set wholly below the plaza.
        reachin = -3.1 if suites else -5
        hi0, hi1 = (-5.6, -5.6) if suites else (crest(i), crest(j))
        a, b, c, d = foot[i], foot[j], back(i, reachin), back(j, reachin)
        band(m, b, a, FIELD, -12.35, "8e2930")
        rows = 15 if m.detail else 1
        for k in range(rows):
            s, t = k/rows, (k+1)/rows
            lo, hi = FOOT+s*(hi0-FOOT), FOOT+t*(hi0-FOOT)
            lp, hp = FOOT+s*(hi1-FOOT), FOOT+t*(hi1-FOOT)
            p, q, r, u = along(a, c, s), along(b, d, s), along(a, c, t), along(b, d, t)
            if m.detail:
                m.quad((*q, lp), (*p, lo), (*p, hi), (*q, hp), RED)
                lo, lp = hi, hp
            tread(m, (*p, lo), (*q, lp), (*r, hi), (*u, hp), RED)
        if suites:
            band(m, d, c, -5.7, 5, SUITE)
            w = m.wall(d, c)
            for k in range(3):
                for z in (-3.9, .9):
                    if (i*2+k*3+int(z)) % 5 == 0:
                        w.panel(w.length*(k+.5)/3, z, w.length/3-.6, 2.7, window("dfa968"), .07)
            tread(m, (*c, 5), (*d, 5), (*F[i][:2], 5), (*F[j][:2], 5), CONCRETE)
            w.panel(w.length/2, -.55, w.length, .9, PALE, .08)
            for k, end in ((i, not club(i-1)), (j, not club((j+1) % n))):
                if end:
                    a, b = back(k, -5.05), back(k, 4.2)
                    band(m, a, b, -7.4, 5, PALE)
                    x, y = -.12*F[k][3], .12*F[k][2]
                    band(m, (b[0]+x, b[1]+y), (a[0]+x, a[1]+y), -7.4, 5, PALE)
        else:
            # Club concourse wall and gold loge under the upper deck.
            band(m, d, c, -7.6, -1, "5a4b42")
            e, f = back(i, 4.2), back(j, 4.2)
            steps = 5 if m.detail else 1
            for k in range(steps):
                s, t = k/steps, (k+1)/steps
                lo, hi = -.9+3.4*s, -.9+3.4*t
                p, q, r, u = along(c, e, s), along(d, f, s), along(c, e, t), along(d, f, t)
                if m.detail:
                    band(m, q, p, lo, hi, GOLD)
                    lo = hi
                tread(m, (*p, lo), (*q, lo), (*r, hi), (*u, hi), GOLD)
            band(m, f, e, 2.5, 7.8, DARK)
        # Upper deck front, seating rows clipped by the rear rim, then soffit.
        p, q = F[i][:2], F[j][:2]
        band(m, q, p, 4, 6.95, PALE)
        if m.detail:
            band(m, back(j, -.06), back(i, -.06), 5.35, 6.05, display("7c2027"))
        tall = max(D[i], D[j])
        rows = int(tall/1.52)+1 if m.detail else 1
        for k in range(rows):
            # Keep the first riser clear of the rail in front.
            u0, u1 = max(.3, tall*k/rows), tall*(k+1)/rows
            p, q = seat(i, j, u0), seat(j, i, u0)
            r, s = seat(i, j, u1), seat(j, i, u1)
            if m.detail:
                if r[2]-p[2] > .01 or s[2]-q[2] > .01:
                    P, Q = (p[0], p[1], r[2]), (q[0], q[1], s[2])
                    m.quad(q, p, P, Q, RED)
                    tread(m, P, Q, r, s, RED)
            else:
                tread(m, p, q, deck(i, D[i]), deck(j, D[j]), RED)
        r, s = deck(i, D[i]), deck(j, D[j])
        rim = 1.3
        # The rear parapet hides the last seats from the street.
        m.quad((r[0], r[1], r[2]-2.1), (s[0], s[1], s[2]-2.1), (s[0], s[1], s[2]+rim), (r[0], r[1], r[2]+rim), PALE)
        if m.detail:
            g, h = deck(i, D[i]-.3), deck(j, D[j]-.3)
            m.quad(h, g, (g[0], g[1], r[2]+rim), (h[0], h[1], s[2]+rim), CONCRETE)
            m.quad((h[0], h[1], s[2]+rim), (g[0], g[1], r[2]+rim), (r[0], r[1], r[2]+rim), (s[0], s[1], s[2]+rim), PALE)
        u, v = deck(i, 0, 1.75), deck(j, 0, 1.75)
        m.quad(u, v, (s[0], s[1], s[2]-2.1), (r[0], r[1], r[2]-2.1), SHADE)
        # Recessed concourse wall and a column on each bay line.
        g, h = min(D[i]-3, 11), min(D[j]-3, 11)
        a, b = back(i, g), back(j, h)
        if i % 3:
            band(m, a, b, -.6, 4+K[i]*g, "6d5f57")
        else:
            band(m, a, b, -.6, 4+K[i]*g, "a83a37")
        if m.detail and i % 4 == 1 and D[i] > 20:
            q = along(a, b, .5)
            t = atan2(b[1]-a[1], b[0]-a[0])
            m.box(*q, 3.2, 2.6, .5, 1.1, window("d9a565"), t)
        if D[i] > 14:
            x, y = back(i, D[i]-1.8)
            m.beam((x, y, -.5), (*deck(i, D[i]-1.8, 2)[:2], deck(i, D[i]-1.8, 2)[2]), .62, CONCRETE, 4)
        if m.detail and D[i] > 20:
            m.beam((*back(i, 10.5), 9), deck(i, D[i]-1.8, 2.3), .5, CONCRETE, 4)
    # Stair aisles and the two staggered rings of entry portals.
    if not m.detail:
        return
    for i in range(n):
        x, y, nx, ny = F[i]
        tx, ty = -ny, nx
        w = .5

        def mark(p, q, z0, z1, tint):
            m.quad((p[0]+tx*w, p[1]+ty*w, z0), (p[0]-tx*w, p[1]-ty*w, z0),
                   (q[0]-tx*w, q[1]-ty*w, z1), (q[0]+tx*w, q[1]+ty*w, z1), tint)
        rise = 1.52*K[i]
        mark(back(i, .1), back(i, D[i]-.3), DECK+rise, DECK+K[i]*D[i]+.15, "d9cdc0")
        inner = (-3.1, -5.6) if club(i) else (-5, crest(i))
        mark(foot[i], back(i, inner[0]), FOOT+.5, inner[1]+.12, "d9cdc0")
        if not club(i):
            mark(back(i, -4.9), back(i, 0), -.15, 2.1, "d9cdc0")
        d = 8.2 if i % 2 else 17.5
        if D[i] > d+7:
            q = back(i, d+1.4)
            m.box(*q, DECK-.15+K[i]*d, 3, 3, 2.35, "e4dfd4", atan2(ty, tx), bottom=False)
            q = back(i, d-.13)
            band(m, (q[0]+tx, q[1]+ty), (q[0]-tx, q[1]-ty), DECK+.4+K[i]*d, DECK+1.85+K[i]*d, "34302f")
    # The service tunnel cuts through the south corner of the lower bowl.
    a, b, w = (-57.8, 29.8), (-72.5, 43), 2.3
    t = atan2(b[1]-a[1], b[0]-a[0])
    sx, sy = -sin(t)*w, cos(t)*w
    m.quad((a[0]-sx, a[1]-sy, -12), (b[0]-sx, b[1]-sy, -6.3), (b[0]+sx, b[1]+sy, -6.3), (a[0]+sx, a[1]+sy, -12), "77736c")
    c, e = along(a, b, .62), along(a, b, .985)
    m.quad((c[0]-sx*.8, c[1]-sy*.8, -8.3), (e[0]-sx*.8, e[1]-sy*.8, -6.25), (e[0]+sx*.8, e[1]+sy*.8, -6.25), (c[0]+sx*.8, c[1]+sy*.8, -8.3), "34302f")


def ribbon(m, path, z, tall, tint, out=.05):
    """Thin horizontal panels just clear of a counterclockwise wall path."""
    for a, b in zip(path, path[1:]):
        w = m.wall(a, b)
        w.panel(w.length/2, z, w.length, tall, tint, out)


def base(m, path, z, top, rooms, phase):
    """Street wall below a pale concourse skirt with sparse occupied panes."""
    ribbon(m, path, 0, 3.2, glass("4a5358"), .06)
    ribbon(m, path, z, top, glass("5b6a72"), .06)
    ribbon(m, path, z+top+.35, .3, STEEL, .09)
    for i, (a, b) in enumerate(zip(path, path[1:])):
        w = m.wall(a, b)
        # A thin canopy shelters the gates.
        w.box(w.length/2, 3.25, w.length, 2.6, .3, PALE, 1.3)
        count = max(1, round(w.length/3.4))
        for j in range(count):
            s = (j+.5)*w.length/count
            if (i*5+j*3+phase) % rooms == 0:
                w.panel(s, z+.15, w.length/count-.5, top-.3, window("dfa765"), .1)
            if (i*3+j+phase) % 5 == 0:
                w.panel(s, .2, w.length/count-.6, 2.5, window("e0a868"), .1)
            if m.detail:
                w.panel(w.length*j/count, 0, .32, z+top, PALE, .12)


def annexes(m):
    for s in (-1, 1):
        outer = [(s*x, -s*y) for x, y in END[:0:-1]]+[(s*x, s*y) for x, y in END]
        # Open terrace behind the seats, then the lower curved club building.
        m.prism([(s*94, -s*75), (s*105.8, -s*60), (s*105.8, s*60), (s*94, s*75)], -.6, 7.7, CONCRETE, cap="b7a89a")
        inner = [(s*105.8, s*61), (s*105.8, -s*61)]
        m.prism(outer[1:-1]+inner, -.8, 12.2, PALE, cap=ROOF)
        m.prism([outer[0], outer[1], inner[1], (s*94, -s*77)], -.8, 9.2, PALE, cap=ROOF)
        m.prism([outer[-2], outer[-1], (s*94, s*77), inner[0]], -.8, 9.2, PALE, cap=ROOF)
        base(m, outer[1:-1], 6.6, 2.1, 7, 2+s)
        # A long plant screen occupies opposite shoulders of the two roofs.
        a, b = (s*114, s*31), (s*108, s*58)
        t = atan2(b[1]-a[1], b[0]-a[0])
        c = along(a, b, .5)
        m.box(*c, 12.2, 27, 5.4, 3.1, metal("999c9b"), t, top="6b6f70", bottom=False)
        if m.detail:
            for y in range(-52, 53, 13):
                if s*y < 24:
                    m.box(s*(112-abs(y)*.055), y, 12.2, 3.2, 4.6, 1.25, metal("a9adab"), bottom=False)
            for y in range(-60, 61, 12):
                m.column(s*106, y, 7.7, .07, 1.1, STEEL, 4)
            m.wire((s*106, -60, 8.8), (s*106, 60, 8.8), .07, "d6d8d6")
    # Three taller pavilions separated by lower links on the north-east.
    def arc(x):
        return -115.3+.00186*x*x
    for a, b, top in [(-64, -25, 15.5), (-25, -10, 11.6), (-10, 10, 15.4), (10, 25, 11.6), (25, 64, 15.5)]:
        k = max(1, round((b-a)/13))
        path = [(a+(b-a)*i/k, arc(a+(b-a)*i/k)) for i in range(k+1)]
        m.prism(path+[(b, -96), (a, -96)], -.6, top, PALE, cap=ROOF)
        base(m, path, 7.3, 2.6, 6, int(a) % 5)
        if m.detail:
            m.box((a+b)/2, -104, top, (b-a)*.42, 3.4, 1.3, metal("a4a8a7"), bottom=False)


def pressbox(m):
    back = mirror(PRESS)
    eave = mirror(EAVE[1:])
    low = [(x*1.03, y+2.8) for x, y in back]
    # Lower club level, columns and stair cores, then the raised glazed box.
    m.prism(low+[(-67, 90), (67, 90)], -.8, 12.4, PALE, cap="aaa69d")
    base(m, low, 7, 2.3, 7, 3)
    plan = back+eave[::-1]
    m.prism(plan, 28, 41.5, PALE, cap=ROOF)
    m.cap(plan[::-1], 27.95, SHADE)
    front_face = eave[::-1]
    for z, h in ((31.6, 3.2), (36.6, 3.1)):
        ribbon(m, back, z, h, glass("4e5e69"), .07)
        ribbon(m, front_face, z, h, glass("44525c"), .07)
        for path, phase in ((back, 1), (front_face, 0)):
            for i, (a, b) in enumerate(zip(path, path[1:])):
                w = m.wall(a, b)
                for j in range(3):
                    if (i*4+j*3+int(z)*2+phase) % 7 < (2 if phase == 0 else 1):
                        w.panel(w.length*(j+.5)/3, z+.2, w.length/3-.5, h-.4, window("e2ad6c"), .12)
                    if m.detail:
                        w.panel(w.length*j/3, z, .22, h, PALE, .16)
    for x in (-65, 65):
        w = m.wall((x, 90.8), (x, 113.2)) if x > 0 else m.wall((x, 113.2), (x, 90.8))
        w.panel(w.length/2, 34, w.length-4, 3.2, glass("4e5e69"), .08)
    for i in range(12):
        x = (i-5.5)*10.9
        y = 119.9-.00158*x*x
        m.box(x, y-2.2, 12.4, 1.3, 1.7, 15.7, CONCRETE, bottom=False)
        if m.detail:
            m.box(x, y-12, 12.4, 1.3, 1.7, 15.7, CONCRETE, bottom=False)
    for x in (-17, 0, 17):
        m.box(x, 113, 12.4, 6.4, 7, 15.7, "b9b2a6", bottom=False)
    if m.detail:
        for x, y, w, d, h in [(-37, 110, 11, 4, 1.7), (37, 110, 11, 4, 1.7), (-14, 113, 5, 5, 1.6),
                               (-5, 113, 3, 6, 1.5), (6, 113, 3, 6, 1.5), (14, 113, 5, 5, 1.6), (0, 105, 16, 2, .9)]:
            m.box(x, y, 41.5, w, d, h, metal("a2a7a8"), bottom=False)
    # A light truss runs along the front eave and past both ends.
    rim = mirror(EAVE)
    for i, (a, b) in enumerate(zip(rim, rim[1:])):
        w = m.wall(b, a)
        w.box(w.length/2, 42.4, w.length, .8, .8, STEEL)
        if i in (0, len(rim)-2):
            for k in (0, 1):
                m.beam((*along(a, b, k), 30), (*along(a, b, k), 42.5), .24, STEEL, 4)
        if i % 2:
            w.panel(w.length/2, 42.5, w.length*.72, .62, lit("fff3d6"), .46)
            m.light(*w.xy(w.length/2, 1.5), 42.5, 17, "fff1d0")


def towers(m):
    n = 28 if m.detail else 9
    for sx in (-1, 1):
        for sy in (-1, 1):
            x, y = sx*85.3, sy*103.1
            outer, inner = circle(x, y, 16.5, n), circle(x, y, 5.5, n)
            m.sides(circle(x, y, 15.2, n), -1, circle(x, y, 15.2, n), 8.2, "55534f")
            for z in (-.8, 2.35, 5.2, 8.05):
                m.sides(outer, z, outer, z+1.5, PALE)
                if m.detail and z < 8:
                    m.cap(outer, z+1.5, CONCRETE, [circle(x, y, 15.1, n)])
            m.sides(inner[::-1], 0, inner[::-1], 9.4, "77736b")
            m.cap(outer, 9.4, "c4c0b6", [inner])
            m.cap(inner, .12, "4b4a47")
            if m.detail:
                m.sides(circle(x, y, 16.1, n)[::-1], 9.4, circle(x, y, 16.1, n)[::-1], 9.95, CONCRETE)
                m.cap(outer, 9.95, PALE, [circle(x, y, 16.1, n)])
                m.sides(outer, 9.5, outer, 9.95, PALE)
                for k in range(0, n, 2):
                    a = tau*k/n
                    for z in (.7, 3.85, 6.7):
                        m.box(x+15.7*cos(a), y+15.7*sin(a), z, .7, .55, 1.5, CONCRETE, a, top=False, bottom=False)
            m.box(sx*89, sy*85, 6.5, 8, 11, 1.4, CONCRETE, top="aaa59b")
            for z in (4.6, 7.4):
                m.light(x+sx*15, y+sy*10, z, 7, "ffd19a")


def oval(m, x0, x1, y0, half, z0, z1, border, face, n, sides=(1, -1)):
    """An unlettered elliptical board in a Y/Z plane."""
    def ring(k):
        c, r = (z0+z1)/2, (z1-z0)/2
        return [(y0+k[0]*cos(tau*i/n), c+k[1]*sin(tau*i/n)) for i in range(n)]
    r = (z1-z0)/2
    big, small = ring((half, r)), ring((half-1.1, r-1.1))
    for (a, b), (c, d) in edges(big):
        m.quad((x1, a, b), (x0, a, b), (x0, c, d), (x1, c, d), border)
    c = (z0+z1)/2
    for s in (1, -1):
        x = x1 if s > 0 else x0
        for path, tint, out in ((big, border, 0), (small, face if s in sides else SHADE, .12)):
            for (a, b), (e, d) in edges(path):
                p, q, o = (x+s*out, a, b), (x+s*out, e, d), (x+s*out, y0, c)
                m.tri(o, *((p, q) if s > 0 else (q, p)), tint)


def boards(m):
    n = 32 if m.detail else 14
    # Broad oval on raking frames at the north-west end.
    oval(m, 95.3, 97.4, 0, 23, 18.4, 27.1, metal("e4e2dc"), display("9d2b30"), n)
    for y in (-18, -11, -4, 4, 11, 18):
        m.beam((104.6, y, 7.7), (97.2, y, 23.4), .42, "e5e2da", 4)
        m.beam((104.6, y, 7.7), (104.6, y, 17.5), .36, "e5e2da", 4)
        if m.detail:
            m.beam((104.6, y, 17.5), (97.2, y, 19.8), .27, "e5e2da", 4)
    for s in (-1, 1):
        a, b = (98.6, s*50), (102.8, s*33)
        c = along(a, b, .5)
        t = atan2(b[1]-a[1], b[0]-a[0])
        m.box(*c, 20.6, hypot(b[0]-a[0], b[1]-a[1]), 1.5, 5.8, metal("e4e2dc"), t)
        w = m.wall(a, b) if s < 0 else m.wall(b, a)
        for k in ((w, .8), (m.wall(w.b, w.a), .8)):
            k[0].panel(w.length/2, 21.3, w.length-1.5, 4.4, display("7f3035"), k[1])
        for k in (.12, .5, .88):
            q = along(a, b, k)
            m.beam((*q, 7.7), (*q, 20.7), .4, "e5e2da", 4)
    # Round-ended screen, with a square panel above it, faces the other way.
    oval(m, -106.4, -102, 0, 15.6, 17.4, 30.8, metal("3b4145"), display("35424a"), n, (1,))
    m.box(-99, 0, 30.5, 5.3, 9.6, 9.4, metal("4c5256"))
    m.quad((-96.28, -4.2, 31.2), (-96.28, 4.2, 31.2), (-96.28, 4.2, 39.2), (-96.28, -4.2, 39.2), display("46545c"))
    for y in (-10, -4, 4, 10):
        m.beam((-105, y, 7.7), (-104.6, y, 20), .5, "d9d5cc", 4)


def floodlights(m):
    """Long racks lean over the north-east deck from its rear rim."""
    for s in (-1, 1):
        a, b = (s*35, -90.9), (s*76.6, -82.8)
        if s < 0:
            a, b = b, a
        w = m.wall(b, a)
        w.box(w.length/2, 38, w.length, .9, .45, STEEL)
        w.box(w.length/2, 40.7, w.length, .9, .45, STEEL)
        w.panel(w.length/2, 38.6, w.length-.8, 1.9, metal("5e666a"), -.1)
        m.wall(a, b).panel(w.length/2, 38.6, w.length-.8, 1.9, metal("8a9092"), .1)
        k = 12 if m.detail else 6
        for i in range(k):
            w.panel(w.length*(i+.5)/k, 38.8, w.length/k*.66, 1.45, lit("fff4d9"), .12)
        for i in range(6):
            x, y = w.xy(w.length*(i+.3)/5.6)
            rear = -101.4+.0021*x*x-.00000006*x**4
            m.beam((x, rear, 28.4), (x, y, 38.2), .3, STEEL, 4)
            if m.detail:
                m.beam((x, rear, 28.4), (x, y-.3, 41), .22, STEEL, 4)
                m.beam((x, rear+4.3, 26.4), (x, y, 38), .2, STEEL, 4)
        for i in range(4):
            m.light(*w.xy(w.length*(i+.5)/4, 2), 39.4, 19, "fff1d0")


def gates(m):
    """Four freestanding white entry roofs on the plaza corners."""
    for x, y, w, a in [(115.5, 77.7, 34, 117.1), (-116, -77.7, 34, 116.7),
                       (113.8, -81, 27, 61.7), (-114.3, 80.9, 28, 63.5)]:
        a *= pi/180
        m.box(x, y, 3.85, w, 9.3, .4, "e8e6df", a)
        for i in range(4) if m.detail else (0, 3):
            u = (i-1.5)*w/4.4
            for v in (-3.4, 3.4):
                m.beam((x+u*cos(a)-v*sin(a), y+u*sin(a)+v*cos(a), -1),
                       (x+u*cos(a)-v*sin(a), y+u*sin(a)+v*cos(a), 3.9), .2, STEEL, 4)
            if m.detail:
                m.box(x+u*cos(a), y+u*sin(a), -.6, 2.6, 1.1, 2.3, "8f3a37", a, bottom=False)
        m.light(x, y, 3.4, 13, "ffd9a6")


def plaza(m):
    """Paved approach joining the ramps, gates and club buildings."""
    ring = [(131, -68), (131, 68), (106, 113), (66, 131), (-66, 131), (-106, 113),
            (-131, 68), (-131, -68), (-106, -113), (-66, -131), (66, -131), (106, -113)]
    with m.drape():
        m.cap(ring, .1, pavers("cbc3b4"), [[front(tau*i/24, 2)[:2] for i in range(24)]])


def build(m):
    plaza(m)
    football(m)
    bowl(m)
    annexes(m)
    pressbox(m)
    towers(m)
    boards(m)
    floodlights(m)
    gates(m)
    # Even pools suggest the stadium floodlighting on the grass.
    for x in (-42, 0, 42):
        for y in (-15, 15):
            m.light(x, y, FIELD+5, 27, "fff0d2")
