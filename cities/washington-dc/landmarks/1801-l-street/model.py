"""1801 L Street NW. Pink granite office block with a red drum at the corner."""
from math import cos, sin, pi, radians, sqrt, hypot
from art import glass, lit, metal, warm
from details import flag

PLACE = dict(
    name="1801 L Street NW",
    at=[-77.0420656, 38.9041115],
    angle=0,
    group="building",
    detail=60,
    replace=[[0, 0, 3, 3]],
    view=[5, -8, 16, 18.75, 52, -42],
)

GROUND, BASE, ROOF, TOP, PENT = -1.5, 8.06, 33.9, 34.6, 39.3
FLOOR = 3.2

pink = "dfbfae"
red = "99594e"
drum = "a96759"
coping = "e0c4b2"
gravel, paver = "a59796", "cfc3a8"
bronze = metal("3b3230")
frame = metal("33383c")
pane = [glass("4f7f86"), glass("446f7a"), glass("5b8a8d"), glass("3c626e")]
deep = [glass("304a5b"), glass("2a4252"), glass("37546a")]
room = [warm("56604f"), warm("5b5a4a")]
shop = warm("6b5a43")

# Survey plan, counterclockwise from the southwest corner.
PLAN = [(-26.97, -25.5), (-23.7, -25.5), (-23.7, -26.05), (7.2, -26.05),
        (19.05, -14.25), (19.05, 25.8), (18.6, 25.8), (18.6, 33.5),
        (-6.95, 33.5), (-6.95, 7.2), (-16.4, -2.1), (-26.97, -2.1)]


def inset(ring, d):
    """Move every side of a counterclockwise ring inward."""
    out = []
    for i, p in enumerate(ring):
        a, b = ring[i-1], ring[(i+1) % len(ring)]
        u = ((p[0]-a[0])/hypot(p[0]-a[0], p[1]-a[1]), (p[1]-a[1])/hypot(p[0]-a[0], p[1]-a[1]))
        v = ((b[0]-p[0])/hypot(b[0]-p[0], b[1]-p[1]), (b[1]-p[1])/hypot(b[0]-p[0], b[1]-p[1]))
        k = d/(1+u[0]*v[0]+u[1]*v[1])
        out.append((p[0]-k*(u[1]+v[1]), p[1]+k*(u[0]+v[0])))
    return out


def skin(w, z, top, holes, paint):
    """One flat wall surface with rectangular openings left out."""
    holes = [h for h in holes if h[2] < top and h[3] > z]
    levels = sorted({z, top, *[min(top, max(z, v)) for h in holes for v in h[2:4]]})
    for a, b in zip(levels, levels[1:]):
        s = 0
        for h in sorted(h for h in holes if h[2] < b and h[3] > a):
            if h[0] > s:
                w.panel((s+h[0])/2, a, h[0]-s, b-a, paint, 0)
            s = h[1]
        if s < w.length:
            w.panel((s+w.length)/2, a, w.length-s, b-a, paint, 0)


def recess(w, hole, d, side, back):
    s, t, z, top = hole
    q, p = w.model.quad, w.pt
    q(p(s, z, -d), p(s, top, -d), p(s, top, 0), p(s, z, 0), side)
    q(p(t, z, -d), p(t, z, 0), p(t, top, 0), p(t, top, -d), side)
    q(p(s, top, -d), p(t, top, -d), p(t, top, 0), p(s, top, 0), side)
    q(p(s, z, -d), p(s, z, 0), p(t, z, 0), p(t, z, -d), side)
    w.panel((s+t)/2, z, t-s, top-z, back, -d)


def lights_on(*key):
    """A repeatable scatter of occupied rooms, about one in six."""
    n = 17
    for k in key:
        n = (n*31+k*k*7+k*13+5) % 1009
    return n % 6 == 0


def curtain_bay(w, hole, seed):
    """Six stories of recessed gridded glass."""
    s, t, z, top = hole
    recess(w, hole, .7, red, deep[seed % 3])
    cols = max(1, round((t-s)/1.3))
    cw, rh = (t-s)/cols, (top-z)/12
    for j in range(12):
        for i in range(cols):
            if lights_on(seed, j//2, i, 3) and j % 2 == 0:
                w.panel(s+cw*(i+.5), z+rh*j+.14, cw-.2, rh-.26, room[i % 2], -.66)
    if w.model.detail:
        for i in range(1, cols):
            w.panel(s+cw*i, z, .11, top-z, frame, -.6)
        for j in range(1, 12):
            w.panel((s+t)/2, z+rh*j-.05, t-s, .11 if j % 2 else .2, frame, -.58)


def storefront(w, hole, seed):
    s, t, z, top = hole
    recess(w, hole, .8, red, bronze)
    c, width = (s+t)/2, t-s
    if width < 3:
        w.panel(c, 5.3, width-.4, 1.8, pane[seed % 4], -.74)
        return
    for i in (-1, 0, 1):
        w.panel(c+i*width*.31, 5.3, width*.28, 1.8, pane[(seed+i) % 4], -.74)
        w.panel(c+i*width*.31, .35, width*.28, 3.4,
                shop if (seed+i) % 3 == 0 else deep[1], -.74)
    if w.model.detail:
        w.panel(c, 4.15, width-.3, .75, metal("5b4a3d"), -.7)
        for i in (-1, 1):
            w.box(c+i*width*.155, 0, .16, .2, 7.3, bronze, -.68)


def window_column(w, s, seed, width=1.5):
    """Six small punched windows above two larger ones in the red base."""
    for j in range(6):
        on = lights_on(seed, j, 1)
        w.panel(s, 8.95+FLOOR*j, width, 1.55, room[j % 2] if on else pane[(seed*3+j) % 4], .04)
    w.panel(s, 5.2, width+.4, 1.9, pane[seed % 4], .04)
    w.panel(s, .75, width+.4, 3.2, shop if seed % 3 == 1 else deep[seed % 3], .04)


def tall_window(w, s, seed, width=1.75):
    """The top two floors share one opening with a middle spandrel."""
    w.panel(s, 28.05, width, 5.0, pane[seed % 4], .04)
    if lights_on(seed, 7, 2):
        w.panel(s, 30.75, width-.14, 2.2, room[seed % 2], .08)
    if w.model.detail:
        w.panel(s, 30.2, width, .42, deep[1], .1)


def frontage(m, w, layout, seed, slot=0):
    """Repeat a rhythm of window columns (C) and two-module glass bays (G)."""
    step = w.length/sum(2 if x == "G" and not slot else 1 for x in layout)
    holes, columns, s = [], [], 0
    for x in layout:
        span = step*(2 if x == "G" and not slot else 1)
        if x == "G":
            gap = .85 if slot else .45
            holes += [(s+gap, s+span-gap, 8.4, 26.75), (s+gap, s+span-gap, 0, 7.3)]
        else:
            columns.append(s+span/2)
        s += span
    skin(w, GROUND, BASE, holes, red)
    skin(w, BASE, TOP, holes, pink)
    for i, h in enumerate(holes):
        (storefront if i % 2 else curtain_bay)(w, h, seed+i)
    for i, c in enumerate(columns):
        window_column(w, c, seed+i*2)
    for i in range(round(w.length/step)):
        tall_window(w, step*(i+.5), seed+i)
    if m.detail:
        w.panel(w.length/2, BASE-.1, w.length, .16, "7c443c", .07)
        w.panel(w.length/2, 27.35, w.length, .12, "c4a091", .06)


def corner(m, w):
    """Chamfer with a tall portal, holding the projecting red granite drum."""
    mid, half = w.length/2, 4.85
    portal = (mid-half, mid+half, GROUND, 32.7)
    skin(w, GROUND, BASE, [portal], red)
    skin(w, BASE, TOP, [portal], pink)
    recess(w, portal, 2.3, pink, deep[1])
    for i, s in enumerate(((mid-half)/2, w.length-(mid-half)/2)):
        window_column(w, s, 11+i*5, 1.7)
        tall_window(w, s, 4+i*3, 1.95)
    # Room behind the terrace on top of the drum.
    n = 6
    for i in range(n):
        s = mid+(i-(n-1)/2)*1.6
        for z, h in ((29.0, 2.0), (31.15, 1.45)):
            w.panel(s, z, 1.46, h, room[0] if (i, z) in ((1, 29.0), (4, 31.15)) else pane[i % 4], -2.24)

    r, back = 4.64, -1.12
    def at(deg, z, radius=r):
        a = radians(deg)
        return w.pt(mid+radius*sin(a), z, back+radius*cos(a))
    def band(a, b, z0, z1, paint, radius=r, z2=None):
        """Curved face between angles. The top may slope to form an arch."""
        m.quad(at(a, z0, radius), at(b, z0, radius),
               at(b, z1 if z2 is None else z2, radius), at(a, z1, radius), paint)
    count = 4 if m.detail else 2
    def span(a, b, z0, z1, paint, radius=r):
        n = max(1, round((b-a)/25*count))
        for i in range(n):
            band(a+(b-a)*i/n, a+(b-a)*(i+1)/n, z0, z1, paint, radius)
    def reveal(a, z0, z1, inner, face):
        p = [at(a, z0, inner), at(a, z1, inner), at(a, z1), at(a, z0)]
        m.quad(*(p if face > 0 else p[::-1]), drum)

    # Ground openings, a central arch, then a plain ring with two round windows.
    span(-102, 102, -1.5, 0, drum)
    for a, b in ((-102, -64), (-40, -26), (26, 40), (64, 102)):
        span(a, b, 0, 11.3, drum)
    for a, b in ((-64, -40), (40, 64)):
        span(a, b, 7.2, 11.3, drum)
        reveal(a, 0, 7.2, 3.6, 1)
        reveal(b, 0, 7.2, 3.6, -1)
    reveal(-26, 0, 8.9, 3.6, 1)
    reveal(26, 0, 8.9, 3.6, -1)
    n = 12 if m.detail else 6
    for i in range(n):
        a, b = -26+52*i/n, -26+52*(i+1)/n
        za, zb = [8.9+2.05*sqrt(max(0, 1-(v/26)**2)) for v in (a, b)]
        m.quad(at(a, za), at(b, zb), at(b, 11.3), at(a, 11.3), drum)
    span(-70, 70, 0, 11.3, bronze, 3.6)
    span(-22, 22, 7.0, 10.6, deep[0], 3.66)
    span(-22, 22, .3, 4.6, glass("5b5240"), 3.66)
    for side in (-1, 1):
        c = 52*side
        ring = []
        for i in range(12):
            t = 2*pi*i/12
            ring.append(at(c+.78*cos(t)/r*180/pi, 9.6+.78*sin(t), r+.05))
        centre = at(c, 9.6, r+.07)
        for i in range(12):
            m.tri(centre, ring[i], ring[(i+1) % 12], deep[1])
    span(-102, 102, 11.3, 13.2, drum)

    # Tall curved glazing between four piers.
    for a, b in ((-102, -76), (-39, -25), (25, 39), (76, 102)):
        span(a, b, 13.2, 27.4, drum)
    for a, b in ((-76, -39), (-25, 25), (39, 76)):
        span(a, b, 13.2, 27.4, deep[2], 4.24)
        reveal(a, 13.2, 27.4, 4.24, 1)
        reveal(b, 13.2, 27.4, 4.24, -1)
        if m.detail:
            for j in range(1, 9):
                span(a, b, 13.2+14.2*j/9-.07, 13.2+14.2*j/9+.07, frame, 4.3)
            k = round((b-a)/12.5)
            for i in range(1, k):
                t = a+(b-a)*i/k
                band(t-.7, t+.7, 13.2, 27.4, frame, 4.32)
    for a, j in ((-18.7, 1), (6.3, 4), (-6.3, 7), (57, 2), (-57, 5), (18.7, 8)):
        band(a-5, a+5, 13.35+14.2*j/9, 14.6+14.2*j/9, room[j % 2], 4.29)
    span(-102, 102, 27.4, 29.0, drum)
    # Granite rim around a slightly sunken terrace.
    step = 8.5 if m.detail else 17
    turns = [-102+step*i for i in range(int(204/step)+1)]
    m.cap([at(a, 0)[:2] for a in turns[::-1]], 28.55, "6b5b57")
    for a, b in zip(turns, turns[1:]):
        m.quad(at(a, 29), at(b, 29), at(b, 29, 4.2), at(a, 29, 4.2), drum)
        m.quad(at(b, 28.55, 4.2), at(a, 28.55, 4.2), at(a, 29, 4.2), at(b, 29, 4.2), drum)

    # Revolving door with a blank bronze canopy, and wall lanterns.
    x, y = w.xy(mid, back+3.75)
    m.column(x, y, 0, 1.15, 2.6, warm("7b6645"), 14 if m.detail else 8)
    m.column(x, y, 2.6, 1.3, .55, "94713d", 14 if m.detail else 8)
    if m.detail:
        for a in (-33, 33):
            p = at(a, 0, r+.16)
            m.column(p[0], p[1], 4.6, .17, 1.15, lit("ffd995"), 7)
            m.column(p[0], p[1], 5.75, .22, .15, bronze, 7)
            m.column(p[0], p[1], 4.45, .22, .15, bronze, 7)
    m.light(*w.pt(mid, 3.5, 4.1), 7, "ffc987")


def plain(w, seed):
    """Estimated courtyard elevation, not visible in the street photographs."""
    w.panel(w.length/2, GROUND, w.length, TOP-GROUND, pink, 0)
    n = max(1, round(w.length/3.4))
    for i in range(n):
        for j in range(9):
            on = lights_on(seed, i, j)
            w.panel(w.length*(i+.5)/n, 5.4+FLOOR*j, 1.6, 1.55,
                    room[i % 2] if on else pane[(i+j+seed) % 4], .04)


def roof(m):
    inner, walk = inset(PLAN, .5), inset(PLAN, 1.5)
    m.cap(PLAN, TOP, coping, [inner])
    m.sides(inner[::-1], ROOF, inner[::-1], TOP, coping)
    m.cap(inner, ROOF, paver, [walk])
    m.cap(walk, ROOF, gravel)

    # Mechanical story. A round bite faces the corner drum below it.
    c, r = (8.88, -15.88), 5.1
    n = 14 if m.detail else 7
    bite = [(c[0]+r*cos(radians(225-180*i/n)), c[1]+r*sin(radians(225-180*i/n)))
            for i in range(n+1)]
    house = [(-16, -20), (4.75, -20), *bite, (13, -11.75), (13, 13.5),
             (-1, 13.5), (-1, 5.3), (-12.8, -6.5), (-16, -6.5)]
    south = [(-15.4, -19.4), (-.5, -19.4), (-.5, -13.6), (-15.4, -13.6)]
    north = [(-.4, 6.2), (5.6, 6.2), (5.6, 12.9), (-.4, 12.9)]
    m.sides(house, ROOF, house, PENT, "c9a598")
    rim = inset(house, .32)
    m.cap(house, PENT, "8a635b", [rim])
    m.cap(rim, PENT, gravel, [south, north])
    for well in (south, north):
        m.sides(well[::-1], 36, well[::-1], PENT, "6f6662")
        m.cap(well, 36, "4a4a4b")
    for x, width in ((-12.2, 4), (-5, 7.2)):
        m.box(x, -16.5, 36, width, 3.4, 2.2, metal("8d9999"), top="aab6b3", bottom=False)
        if m.detail:
            for i in range(int(width/.8)):
                m.box(x-width/2+.5+i*.8, -16.5, 38.22, .1, 3.3, .1, "68777a", bottom=False)
    m.box(1.2, 10.4, 36, 1.7, 3.6, 2, metal("c8c6b4"), top="dad7c4", bottom=False)
    # Rust-colored hatches.
    for x, y, a in ((-3.3, -1.8, -1.05), (4.2, -1.8, -1.05), (-6.4, -10.8, -1.05),
                    (-12.6, -9.2, -.75), (10.8, -10.9, -.6)):
        big = x > -12 and x < 10
        m.box(x, y, PENT, 2.7 if big else 1.4, 1.3 if big else 1, .55, "d8cbb0" if x == -3.3 else "b4664a", a, bottom=False)

    if m.detail:
        # Walk beside the mechanical wall and the paved north terrace.
        for x, y, w, d in ((13.75, 1.5, 1.3, 26), (-5.9, -20.75, 22, 1.3), (5.4, 18.2, 13.6, 8.6)):
            m.box(x, y, ROOF, w, d, .07, paver, bottom=False)
        path = [(-1.9, 13.9), (-1.9, 23), (12.7, 23), (12.7, 13.9)]
        for d in (0, 1):
            line = [(x+(d if x < 0 else -d), y-(d if y > 20 else 0)) for x, y in path]
            m.rail([(*p, ROOF+1.05) for p in line], .05, frame, 4)
            for a, b in zip(line, line[1:]):
                for i in range(5):
                    p = (a[0]+(b[0]-a[0])*i/4, a[1]+(b[1]-a[1])*i/4)
                    m.beam((*p, ROOF), (*p, ROOF+1.05), .04, frame, 4)
        for x, y in ((.8, 17.6), (11.3, 17.6), (-21.3, -19.8)):
            m.column(x, y, ROOF, .28, .5, "d8d5cb", 8)
            m.dome(x, y, ROOF+.5, .42, .35, "e8e4da", 8, 3)
    flag(m, 14.2, -12.2, ROOF, 8.6, .95)


def build(m):
    walls = m.walls(PLAN)
    frontage(m, walls[0], "C", 1)
    skin(walls[1], GROUND, TOP, [], pink)
    frontage(m, walls[2], "CGCGCGC", 20)
    corner(m, walls[3])
    frontage(m, walls[4], "CGCGCGCGC", 41)
    skin(walls[5], GROUND, TOP, [], pink)
    frontage(m, walls[6], "CGC", 73, slot=1)
    skin(walls[7], GROUND, TOP, [], pink)
    for i in (8, 9, 10):
        plain(walls[i], 90+i)
    skin(walls[11], GROUND, TOP, [], pink)
    roof(m)
