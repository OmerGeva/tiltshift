"""KeyBank Center · Buffalo, New York.

An oval event hall under a white dome, with a barrel-roofed glass lobby on
Perry Street, a brick wing on Main Street and a crow's nest at their corner.
Local +X runs along the lobby roof. The origin is the centre of the oval.
"""
from math import cos, sin, tau, atan2
from art import ashlar, brick, glass, metal, mirror, standing_seam, warm

PLACE = dict(
    name="KeyBank Center",
    at=[-78.87654586, 42.87499730],
    angle=-13,
    group="stadium",
    order=1,
    view=[-14, 14, 13, 17.05, 57, 143],
    detail=78,
    anchor=[0, 0, 47],
    replace=[],
)

TAN = "b79f86"
STONE = "cdbfa8"
BUFF = ashlar("bfae98")
RED = brick("93513f")
WHITE = metal("e4e8e8")
NAVY = metal("333b69")
LOUVER = "272d4c"
RIM = metal("9fbfce")
TEAL = metal("6d9698")
DECK = "a39c92"
ROOF = "d9dee0"
SEAM = "cdd4d7"
BLUE = standing_seam("8fb3cd")
PANE = mirror("557f95")
DARK = glass("3a5564")
ROOM = warm("6f9aae")
STEEL = metal("8e999e")
CONCRETE = "b9ad9b"

# Rim radius by bearing. A short Fourier series through 72 survey sections.
WAVE = [(2, 5.38, -7.02), (4, .53, 1.99), (6, -.11, -.06), (8, .15, -.06)]
# Dome height over (x/60, y/60), a least-squares surface through the returns.
DOME = [(0,0,45.878), (2,0,-1.853), (1,1,-10.179), (0,2,-11.9), (4,0,-11.043),
        (3,1,6.907), (2,2,-16.572), (1,3,.974), (0,4,-1.312), (6,0,3.999),
        (4,2,14.633), (2,4,2.839), (0,6,-.033)]
STEP = 8.1    # from the outer rim to the foot of the dome


def survey(a):
    return 69.62+sum(c*cos(k*a)+s*sin(k*a) for k, c, s in WAVE)


# Distance to the tangent line in each direction. This keeps the long sides
# straight and lets every inset follow the parapet at a constant width.
FACING = [tau*i/180 for i in range(180)]
TANGENT = [max(survey(a)*cos(a-f) for a in FACING) for f in FACING]


def rim(a, inset=0):
    r = min((t-inset)/cos(f-a) for f, t in zip(FACING, TANGENT) if cos(f-a) > .2)
    return r*cos(a), r*sin(a)


def height(x, y):
    return sum(c*(x/60)**i*(y/60)**j for i, j, c in DOME)


def lit_bay(i, j=0):
    """The same scattered rooms at both levels of detail."""
    return (i*7+j*5) % 11 in (2, 5)


def bowl(m):
    n = 96 if m.detail else 48
    def ring(inset):
        return [rim(tau*i/n, inset) for i in range(n)]
    wall, lip, inner, foot = ring(2.1), ring(0), ring(.9), ring(STEP)
    m.sides(wall, -1.6, wall, 26.8, TAN)
    m.sides(wall, 26.8, lip, 30.9, NAVY)
    m.sides(lip, 30.9, lip, 32, RIM)
    for (a, b), (c, d) in zip(edges_of(lip), edges_of(inner)):
        m.quad((*a, 32), (*b, 32), (*d, 32), (*c, 32), RIM)
        m.quad((*d, 30.9), (*c, 30.9), (*c, 32), (*d, 32), STEEL)
    for (a, b), (c, d) in zip(edges_of(inner), edges_of(foot)):
        m.quad((*a, 30.9), (*b, 30.9), (*d, 30.9), (*c, 30.9), DECK)
        m.quad((*c, 30.9), (*d, 30.9), (*d, height(*d)), (*c, height(*c)), WHITE)
    steps = [1, .9, .79, .66, .5, .32, .15] if m.detail else [1, .82, .6, .3]
    def at(p, k):
        x, y = p[0]*k, p[1]*k
        return x, y, height(x, y)
    for (a, b) in edges_of(foot):
        for k, j in zip(steps, steps[1:]):
            m.quad(at(a, k), at(b, k), at(b, j), at(a, j), ROOF)
        m.tri(at(a, steps[-1]), at(b, steps[-1]), (0, 0, height(0, 0)), ROOF)

    # Mechanical louvres are the broad breaks in the navy band and tan wall.
    for a, wide in ((-.62,4), (.12,3), (.72,3), (2.72,5), (3.5,4), (4.25,4), (5.15,3)):
        for j in range(wide if m.detail else 1):
            s = .043 if m.detail else .043*wide
            b = a+.047*j
            p, q = rim(b, 1.72), rim(b+s, 1.72)
            u, v = rim(b, .38), rim(b+s, .38)
            m.quad((*p, 27.35), (*q, 27.35), (*v, 30), (*u, 30), LOUVER)
    for a in (-1.05, -.35, .3, 3.32, 3.85, 4.5):
        p, q = rim(a, 2.03), rim(a+.07, 2.03)
        m.quad((*p, 21.3), (*q, 21.3), (*q, 25), (*p, 25), "927a68")
    if not m.detail:
        return
    for z in (5.6, 11, 16.4, 21.8):
        for a, b in edges_of(ring(2.04)):
            m.quad((*a, z), (*b, z), (*b, z+.14), (*a, z+.14), "a58d76")
    low, high = ring(1.98), ring(1.86)
    for (a, b), (c, d) in zip(edges_of(low), edges_of(high)):
        m.quad((*a, 26.65), (*b, 26.65), (*d, 26.98), (*c, 26.98), TEAL)
    for i in range(0, n, 2):
        a = tau*i/n
        m.wire((*rim(a, 2.05), 26.9), (*rim(a, .02), 30.86), .05, LOUVER)
        m.wire((*rim(a, -.04), 30.95), (*rim(a, -.04), 32), .05, TEAL)
    # Service boxes sit in the gutter between the parapet and dome.
    for i in range(44):
        a = tau*(i+.5)/44
        m.box(*rim(a, 5.4), 30.92, 1.2, 2.2, .42, "d9d8d2", a, bottom=False)
    # Roof membrane laps, following the short axis.
    for i in range(-5, 6):
        c = i*10.6
        path = []
        for j in range(-6, 7):
            x, y = c*.8-j*7.3*.6, c*.6+j*7.3*.8
            e = rim(atan2(y, x), STEP+1.3)
            if x*x+y*y < e[0]**2+e[1]**2:
                path.append((x, y, height(x, y)+.05))
        for a, b in zip(path, path[1:]):
            m.wire(a, b, .06, SEAM)


def edges_of(ring):
    return list(zip(ring, ring[1:]+ring[:1]))


def antennas(m):
    # Both tips come from individual survey returns.
    for x, y, top in ((-15.85, 7.74, 53.2), (16.08, -8.29, 48.6)):
        z = height(x, y)
        m.column(x, y, z-.1, .5, .5, STEEL, 6)
        m.column(x, y, z, .15, top-z, STEEL, 5, .07)


def west_wing(m):
    plan = [(-86.6,-1.5), (-62,-1.5), (-62,38), (-67.9,38), (-67.9,62.4), (-86.6,62.4)]
    m.prism(plan, -1.6, 5.4, STONE, cap=False)
    m.prism(plan, 5.4, 14.5, RED, cap=False)
    m.prism(plan, 14.5, 17.1, DARK, cap=False)
    m.prism(plan, 17.1, 19.3, WHITE, cap="d9ddda")
    walls = m.walls(plan)
    west, south, north = walls[5], walls[0], walls[4]
    # The upper setback reads as a white fascia carried on short posts.
    for w, span in ((west, west.length), (south, 11.6), (north, north.length)):
        w.panel(span/2, 5.3, span, .42, STONE, .16)
        w.panel(span/2, 14.2, span, .42, STONE, .16)
        w.box(span/2, 17.1, span, .5, 2.2, WHITE, .25)
    n = 7
    bay = west.length/n
    for i in range(n):
        s = (i+.5)*bay
        west.panel(s, .75, bay-1.3, 3.6, PANE, .06)
        west.arch(s, 5.85, 6.25, 7.45, STONE, .07, 12 if m.detail else 6)
        west.arch(s, 5.85, 5.5, 7.05, PANE, .11, 12 if m.detail else 6)
        if lit_bay(i, 1):
            west.panel(s-.95, 6.1, 1.7, 2.1, ROOM, .15)
        if lit_bay(i, 3):
            west.panel(s+2.1, 14.95, 1.9, 2, ROOM, .06)
        if m.detail:
            for u in (-.92, .92):
                west.panel(s+u, 5.85, .13, 6.6, TEAL, .19)
            for z in (8.15, 10.35):
                west.panel(s, z, 5.5, .13, TEAL, .19)
            for u in (-2.1, 0, 2.1):
                west.panel(s+u, .75, .13, 3.6, TEAL, .12)
            west.panel(s, 3, bay-1.3, .13, TEAL, .12)
            for u in (-2.9, -1, 1, 2.9):
                west.panel(s+u, 14.6, .1, 2.5, TEAL, .1)
            west.box(i*bay+.3, 9.6, .7, .22, .7, STONE, .1)
    for i in range(n+1):
        s = min(max(i*bay, .35), west.length-.35)
        west.box(s, -.8, .95, .5, 6.1, CONCRETE, .2)
        west.box(s, 14.6, .55, .4, 2.5, WHITE, .2)
    for s in (4.7, 13.9):
        north.panel(s, 6.6, 5.6, 6, PANE, .1)
        north.panel(s, 12.6, 6.1, .45, STONE, .13)
        if m.detail:
            for u in (-1.4, 1.4):
                north.panel(s+u, 6.6, .13, 6, TEAL, .15)
            north.panel(s, 9.4, 5.6, .13, TEAL, .15)
    south.panel(6, 6.6, 6, 5.6, PANE, .1)
    # Glazed shelter beside the southern street door.
    x, y, _ = west.pt(5.8*bay, 0, 1.4)
    m.box(x, y, -.5, 2.8, bay*1.5, 3.4, PANE, top=RIM)
    west.box(2.45*bay, 3.4, 5, 2.4, .35, WHITE, 1.2)
    m.light(*west.xy(2.45*bay, 2.5), 3.2, 8, "ffd49a")
    m.light(*west.xy(5.8*bay, 3.4), 3, 7, "ffd49a")


def attic(m):
    """White upper block that closes the gap between lobby, wing and oval."""
    m.prism([(-67.9,30), (33.7,30), (33.7,62.4), (-67.9,62.4)], -1.6, 22.4,
            WHITE, "dcdedb")
    east = m.wall((33.7,44), (33.7,62.4))
    east.panel(10, .4, 14, 4.8, PANE, .08)
    east.panel(10, 6.1, 14, 6.9, PANE, .08)
    if m.detail:
        for i in range(6):
            east.panel(3+i*2.8, .4, .14, 12.6, TEAL, .13)
        west = m.wall((-67.9,62.4), (-67.9,34))
        for z in (20.1, 21.2):
            west.panel(west.length/2, z, west.length, .07, "bfc7c8", .06)
        for i in range(1, 7):
            west.panel(i*4, 19.4, .07, 3, "bfc7c8", .06)


LEFT, RIGHT, SOUTH, NORTH = -68.4, 33.9, 62.4, 90.4
CREST, SPAN = 78, 10.85


def lobby(m):
    x, y = (LEFT+RIGHT)/2, (SOUTH+NORTH)/2
    w, d = RIGHT-LEFT, NORTH-SOUTH
    m.box(x, y, -1.6, w, d, 7.2, BUFF, top=STONE, bottom=False)
    m.box(x, y, 5.6, w-1.6, d-1.6, 7.6, PANE, top=False, bottom=False)
    # A canted white eave continues around the glass hall.
    a = [(LEFT+.3,SOUTH), (RIGHT-.3,SOUTH), (RIGHT-.3,NORTH-.3), (LEFT+.3,NORTH-.3)]
    b = [(LEFT-.1,SOUTH), (RIGHT+.1,SOUTH), (RIGHT+.1,NORTH+.4), (LEFT-.1,NORTH+.4)]
    m.cap(a[::-1], 13, WHITE)
    m.prism(a, 13, 15, WHITE, cap=False, roof=b)
    m.cap(b, 14.75, "c9ced0")

    count = 14 if m.detail else 8
    def curve(t):
        v = SPAN*t
        return CREST+v, 19.75-.0404*v*v
    arc = [curve(2*i/count-1) for i in range(count+1)]
    for (p, z), (q, t) in zip(arc, arc[1:]):
        m.quad((LEFT,q,t), (LEFT,p,z), (RIGHT,p,z), (RIGHT,q,t), BLUE)
        for e in (LEFT, RIGHT):
            face = [(e,p,14.7), (e,q,14.7), (e,q,t), (e,p,z)]
            m.quad(*(face if e == RIGHT else face[::-1]), WHITE)
    for e, side in ((LEFT, -1), (RIGHT, 1)):
        ends = [(e+side*.12, p, z) for p, z in arc]
        m.rail(ends, .2, STEEL, 4)
        if m.detail:
            for i in range(-2, 2):
                p, z = curve(i*.38)
                q, t = curve((i+1)*.38)
                m.beam((e+side*.1,p,15.2), (e+side*.1,q,t-.35), .11, STEEL, 4)
                m.beam((e+side*.1,p,15.2), (e+side*.1,p,z-.2), .11, STEEL, 4)
    if m.detail:
        for i in range(1, 34):
            u = LEFT+w*i/34
            for (p, z), (q, t) in zip(arc[::2], arc[2::2]):
                m.wire((u,p,z+.06), (u,q,t+.06), .05, "7899b2")

    # Five gabled roof lanterns straddle the crest.
    for u in (-64, -46, -18, 9.5, 28.4):
        half = 4.4
        for side in (-1, 1):
            p = CREST+side*2.4
            q = (u-half, p, 19.5)
            r = (u+half, p, 19.5)
            top = [(u-half,CREST,21.1), (u+half,CREST,21.1)]
            face = (q, r, top[1], top[0]) if side < 0 else (r, q, top[0], top[1])
            m.quad(*face, PANE)
            low = [(*q[:2],19.3), (*r[:2],19.3)]
            m.quad(*(low+[r, q] if side < 0 else low[::-1]+[q, r]), WHITE)
            e = u+side*half
            tri = [(e,CREST-side*2.4,19.5), (e,CREST+side*2.4,19.5), (e,CREST,21.1)]
            m.tri(*tri, PANE)
            m.quad((e,CREST-side*2.4,19.1), (e,CREST+side*2.4,19.1), tri[1], tri[0], WHITE)
            if m.detail:
                for k in range(5):
                    s = u-half+2*half*k/4
                    m.wire((s,p,19.52), (s,CREST,21.14), .07, TEAL)
        m.rail([(u-half,CREST,21.1), (u+half,CREST,21.1)], .1, TEAL, 4)

    ring = [(LEFT,SOUTH), (RIGHT,SOUTH), (RIGHT,NORTH), (LEFT,NORTH)]
    _, east, north, west = m.walls(ring)
    for w, n, doors in ((north, 11, (1, 5, 9)), (east, 3, (1,)), (west, 3, ())):
        bay = w.length/n
        w.panel(w.length/2, 4.35, w.length, .55, RED, .05)
        w.box(w.length/2, 5.25, w.length, .4, .35, STONE, .1)
        for i in range(n):
            s = (i+.5)*bay
            if w is not west:
                w.panel(s, .7, bay-2.2, 3.2, DARK, .06)
            # Three glazed panels per bay, a transom above the lower tier.
            for j in range(3):
                for k, (z, h) in enumerate(((6.1, 2), (8.9, 3.5))):
                    if lit_bay(i*3+j, k*2+(w is east)):
                        w.panel(s+(j-1)*bay*.27, z, bay*.25, h, ROOM, -.72)
            w.panel(s, 8.2, bay-1, .55, TEAL, -.7)
            if m.detail:
                for j in range(4):
                    w.panel(s+(j-1.5)*bay*.27, 5.6, .13, 7.4, TEAL, -.66)
                for z in (6.9, 9.7, 11.3):
                    w.panel(s, z, bay-1, .1, TEAL, -.66)
                if w is not west:
                    for u in (-.17, .17):
                        w.panel(s+u*bay, .7, .13, 3.2, TEAL, .11)
                    w.panel(s, 2.3, bay-2.2, .13, TEAL, .11)
            if i in doors:
                canopy(m, w, s)
        for i in range(n+1):
            s = min(max(i*bay, .75), w.length-.75)
            m.column(*w.xy(s, -.68), 5.6, .62, 7.45, CONCRETE, 10 if m.detail else 6, cap=False)


def canopy(m, w, s):
    """A blank shallow-arched entrance canopy on two hangers."""
    w.box(s, 3.75, 7.4, 3, .75, NAVY, 1.5, top=STEEL)
    n = 8 if m.detail else 4
    pts = [(s+3.7*(2*i/n-1), 4.5+1.35*(1-(2*i/n-1)**2)) for i in range(n+1)]
    for (a, z), (b, t) in zip(pts, pts[1:]):
        m.quad(w.pt(a,4.5,2.98), w.pt(b,4.5,2.98), w.pt(b,t,2.98), w.pt(a,z,2.98), NAVY)
        m.quad(w.pt(b,4.5,2.78), w.pt(a,4.5,2.78), w.pt(a,z,2.78), w.pt(b,t,2.78), NAVY)
        m.quad(w.pt(a,z,2.98), w.pt(b,t,2.98), w.pt(b,t,2.78), w.pt(a,z,2.78), STEEL)
    w.panel(s, .1, 5.6, 2.7, ROOM, .13)
    if m.detail:
        for i in range(5):
            w.panel(s-2.8+1.4*i, .1, .14, 2.9, TEAL, .18)
        for side in (-1, 1):
            m.wire(w.pt(s+side*3.4,4.5,2.8), w.pt(s+side*3.4,8.6,-.05), .06, WHITE)
    m.light(*w.xy(s, 3.4), 3.5, 10, "ffd49a")


def terrace(m):
    """Raised corner terrace between the lobby and Main Street."""
    plan = [(-86,62.4), (LEFT,62.4), (LEFT,87.8), (-71,87.8), (-86,83.6)]
    m.prism(plan, -1.6, 5.6, WHITE, "bdb5a8")
    walls = m.walls(plan)
    north, west = walls[3], walls[4]
    for w in (north, west):
        n = 2 if w is north else 3
        for i in range(n):
            s = w.length*(i+.5)/n
            w.panel(s, .9, w.length/n-1.5, 2.8, DARK, .06)
            if m.detail:
                for u in (-.17, .17):
                    w.panel(s+u*w.length/n, .9, .12, 2.8, TEAL, .1)
        rail = [w.pt(0,6.65,-.2), w.pt(w.length,6.65,-.2)]
        m.rail(rail, .07, TEAL, 4)
        if m.detail:
            m.wire(w.pt(0,6.1,-.2), w.pt(w.length,6.1,-.2), .035, TEAL)
            for i in range(9):
                p = .15+(w.length-.3)*i/8
                m.wire(w.pt(p,5.6,-.2), w.pt(p,6.65,-.2), .045, TEAL)
    # Three blank flags.
    for i, tint in enumerate(("355a91", "e6e6df", "a9443d")):
        x, y = -81.5+i*3.2, 81.7+i*.9
        m.column(x, y, 5.6, .09, 9.4, WHITE, 5, .05)
        for side in (1, -1):
            f = [(x+.08,y,13.1), (x+2.3,y+.35,12.9), (x+2.3,y+.35,14.4), (x+.08,y,14.7)]
            m.quad(*f[::side], tint)


def crows_nest(m):
    x, y = -91.55, 62
    n = 16 if m.detail else 8
    m.column(x, y, -1, 1.25, 1.6, STONE, n)
    m.column(x, y, .6, .72, 20.3, CONCRETE, 10 if m.detail else 6, .48)
    m.box(-88.9, y-1, 12.6, 4.7, 2, 2, WHITE)
    m.column(x, y, 12.1, 1.45, .55, WHITE, n, 1.95, cap=False)
    m.cap([(x+1.45*cos(-tau*i/n), y+1.45*sin(-tau*i/n)) for i in range(n)], 12.1, WHITE)
    m.column(x, y, 12.65, 1.95, 2.45, WHITE, n, 2.3, cap="b9bfbf")
    m.column(x, y, 20.7, .16, 11.3, WHITE, 6, .07)
    for z in (17.9, 19.6):
        m.column(x, y, z, .78, .34, STEEL, n)
    if m.detail:
        top = [(x+2.2*cos(tau*i/n), y+2.2*sin(tau*i/n), 15.6) for i in range(n)]
        m.rail(top, .06, STEEL, 4, True)
        for i in range(n):
            a = tau*i/n
            m.wire((x+1.98*cos(a),y+1.98*sin(a),12.7),
                   (x+2.33*cos(a),y+2.33*sin(a),15.05), .035, "a9b3b5")
            m.wire((*top[i][:2],15.1), top[i], .035, STEEL)


def service_yards(m):
    # Loading deck on the southeast side, with a low parapet.
    m.prism([(58,-34.6), (86.4,-34.6), (86.4,-19.6), (68,-19.6)], -1.8, 5.6, TAN, "a9a59d")
    south = m.wall((66,-34.6), (86.4,-34.6))
    south.box(10.2, 5.6, 20.4, .35, .65, STONE, -.18)
    for i in range(4):
        south.panel(3.2+i*4.7, -.9, 3.5, 4.4, STEEL, .06)
        if m.detail:
            for j in range(1, 5):
                south.panel(3.2+i*4.7, -.9+j*.88, 3.5, .06, "68757c", .09)
    m.light(*south.xy(10, 2), 4.5, 9, "f7dfb4")
    # Two cooling tower cells in the south yard.
    for x, w in ((28.8, 5.8), (37.4, 8)):
        m.box(x, -73.9, -1, w, 8.4, 9.6, STEEL, top="b4babb", bottom=False)
        for side in (-1, 1):
            m.column(x+side*w*.24, -73.9, 8.6, w*.19, .35, "566167", 12 if m.detail else 6)
        if m.detail:
            for wall in m.walls([(x-w/2,-78.1), (x+w/2,-78.1), (x+w/2,-69.7), (x-w/2,-69.7)]):
                for j in range(5):
                    wall.panel(wall.length/2, 1+j*.8, wall.length-.7, .38, "5c676c", .06)


def build(m):
    bowl(m)
    antennas(m)
    attic(m)
    west_wing(m)
    lobby(m)
    terrace(m)
    crows_nest(m)
    service_yards(m)
