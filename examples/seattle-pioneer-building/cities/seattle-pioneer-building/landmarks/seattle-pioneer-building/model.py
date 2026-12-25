"""Pioneer Building, 600 First Avenue. +X runs south along First Avenue, -Y faces it."""
from math import cos, sin, pi
from art import ashlar, brick, glass, metal, pavers, warm, washed

PLACE = dict(name="Pioneer Building", at=[-122.33348344, 47.60219515], angle=-58.3,
             group="attraction", view=[1, -1, 14, 19.0, 60, 22], detail=60,
             replace=[[(-17.6, -16.5), (13.4, -16.5), (17.2, -12.7), (17.2, 16.8), (-17.6, 16.8)]],
             lot=dict(ground=[-17.8, -18.1, 19.4, 16.95], surface="plaza"))

BRICK = brick("a65a43")
PIER = brick("b3654b")
TERRA = washed("8f4636")
STONE = ashlar("a09a8a")
ROUGH = ashlar("8b8678")
CAST = washed("8299a8")
CAST_LIGHT = washed("9db1bc")
CAST_DARK = washed("667f90")
FRAME = metal("3f4c55")
GLASS = glass("414f5a")
SHOP = glass("36434c")
LAMP = warm("d9a868")
GRANITE = washed("b98d7e")
ROOF = washed("d3cfc6")
UNIT = metal("a9aeac")

N, F, E, B = -17.6, -16.5, 17.2, 16.8     # wall planes: north, First, James, alley
CUT = 3.8                                  # chamfer of the corner entrance
TOP = 26.9                                 # brick stops, cornice begins
# Sill and height for floors two to six.
FLOORS = [(5.9, 2.75), (10.2, 2.75), (14.4, 2.55), (18.35, 2.95), (22.85, 2.05)]
BANDS = [(4.95, .5, TERRA), (9.15, .42, PIER), (13.35, .55, TERRA), (17.45, .4, PIER), (21.85, .5, TERRA)]


def occupied(wall, bay, floor):
    return (wall*29+bay*37+floor*59+bay*floor*11+bay*bay*floor*7) % 23 < 4


def ring(m, w, s, z, r0, r1, out, tint, n):
    """A flat half ring over an arched window."""
    for i in range(n):
        a, b = pi*i/n, pi*(i+1)/n
        m.quad(*[w.pt(s+r*cos(t), z+r*sin(t), out) for r, t in ((r0, a), (r1, a), (r1, b), (r0, b))], tint)


def opening(m, w, key, bay, s, width, floor, parts=1, arched=False, trim=BRICK, z=None, h=None, out=.05):
    if z is None:
        z, h = FLOORS[floor]
    tint = LAMP if occupied(key, bay, floor) else GLASS
    if arched:
        w.arch(s, z, width, h, tint, out, (8 if width > 2 else 5) if m.detail else 4)
        ring(m, w, s, z+h-width/2, width/2, width/2+(.3 if width > 2 else .24), out+.05, trim,
             (10 if width > 2 else 6) if m.detail else 4)
    else:
        w.panel(s, z, width, h, tint, out)
    if not m.detail:
        return
    flat = h-width/2 if arched else h
    for i in range(1, parts):
        w.panel(s+width*(i/parts-.5), z, .15, h-.12 if parts == 2 else flat+(.35*width if arched else 0), FRAME, out+.06)
    w.panel(s, z+flat*(.52 if not arched or width < 2 else .97), width, .1, FRAME, out+.045)
    w.panel(s, z-.17, width+.3, .17, TERRA if trim is not CAST_LIGHT else trim, out+.08)


def pilaster(m, w, s, wide=.95):
    w.box(s, 4.95, wide, .5, TOP-4.95-.05, PIER, .1)
    if m.detail:
        # The upper storey turns into a clustered terracotta shaft.
        w.box(s, 21.5, wide+.12, .66, 1, TERRA, .16)
        for d in (-.22, .22):
            m.column(*w.xy(s+d, .42), 22.4, .24, 3.9, TERRA, 6, cap=False)
        w.box(s, 26.1, wide+.12, .66, .8, TERRA, .16)


def bands(m, w, spans):
    for a, b in spans:
        for z, h, tint in BANDS:
            w.box((a+b)/2, z, b-a, .28, h, tint, .1)
        if m.detail:
            for z in (8.85, 17.05):
                n = round((b-a)/1.25)
                for i in range(n):
                    w.panel(a+(b-a)*(i+.5)/n, z, .8, .24, TERRA, .06)
            w.panel((a+b)/2, 25.55, b-a, .75, TERRA, .07)


def shopfront(m, w, key, a, b, n):
    """Rough stone piers, glass between them and an unlettered fascia."""
    span = (b-a)/n
    w.panel((a+b)/2, 4.1, b-a, .8, TERRA, .09)
    for i in range(n):
        s = a+span*(i+.5)
        w.panel(s, .75, span-.9, 3.2, LAMP if (key+i) % 4 == 1 else SHOP, .06)
        if m.detail:
            w.panel(s, .1, span-.9, .65, CAST_DARK, .1)
            w.panel(s, 2.95, span-.9, .13, CAST_DARK, .12)
            for t in (-1, 0, 1):
                w.panel(s+t*(span-1)/2, .75, .13, 3.2, CAST_DARK, .12)
    for i in range(n+1):
        s = a+span*i
        w.box(s, 0, .85, .55, 4.9, STONE, .12)
        if m.detail:
            for j in range(6):
                w.box(s, .1+j*.8, 1, .75, .58, ROUGH, .13)


def cornice(m, w, a, b, base=TOP):
    s, n = (a+b)/2, round((b-a)/1.6)
    w.box(s, base, b-a, .9, 1.75, CAST, -.25)
    w.box(s, base+1.75, b-a, 1.35, .95, CAST_LIGHT, -.22)
    if m.detail:
        w.box(s, base+.1, b-a, .16, .16, CAST_LIGHT, .24)
        for i in range(n+1):
            w.box(a+(b-a)*i/n, base+.35, .24, .4, 1.4, CAST_LIGHT, .3)
        for i in range(n):
            w.panel(a+(b-a)*(i+.5)/n, base+.55, (b-a)/n-.55, .85, CAST_DARK, .22)


def oriel(m, x, y, facing, r, start, flats, key, floors):
    """A cast iron round bay. Only its outward flats are glazed."""
    n = 12
    phase = facing+pi/n
    m.column(x, y, start-.95, r*.55, .95, CAST_DARK, n, r+.12, False, phase)
    m.column(x, y, start, r, TOP-start+.3, CAST, n, cap=False, phase=phase)
    m.column(x, y, TOP+.3, r+.06, 1.35, CAST, n, cap=False, phase=phase)
    m.column(x, y, TOP+1.65, r+.38, .75, CAST_LIGHT, n, cap=False, phase=phase)
    m.column(x, y, TOP+2.4, r+.38, .4, CAST_LIGHT, n, r-.35, phase=phase)
    for z in (start, 13.3, 17.4, 21.75):
        if z >= start:
            m.column(x, y, z, r+.13, .4 if m.detail else .5, CAST_LIGHT, n, cap=CAST_LIGHT, phase=phase)
    length = 2*r*sin(pi/n)
    for i in flats:
        a = facing+2*pi*i/n
        p, q = [(x+r*cos(a+d), y+r*sin(a+d)) for d in (-pi/n, pi/n)]
        w = m.wall(p, q)
        for floor in floors:
            opening(m, w, key, i+4, length/2, length*.7, floor, arched=floor == 3, trim=CAST_LIGHT, out=.03)
        if m.detail:
            w.panel(length/2, 27.4, length*.7, .85, CAST_DARK, .08)
            for z, _ in (FLOORS[1:] if start > 8 else FLOORS):
                w.box(0, z, .15, .2, 2.7 if z < 22 else 2.2, CAST_LIGHT, .02)


def end_bays(m, w, key, first, centres, kinds):
    """kinds: 1 narrow sash, 3 wide triple sash with a great arch above."""
    for i, (s, kind) in enumerate(zip(centres, kinds)):
        for floor in range(5):
            if floor == 4 and kind > 1:
                for j in range(kind):
                    opening(m, w, key, first+i+j, s+(j-(kind-1)/2)*1.13, .8, 4)
                continue
            if kind == 1:
                opening(m, w, key, first+i, s, .85, floor, arched=floor == 3, trim=PIER)
            else:
                opening(m, w, key, first+i, s, 3 if kind == 3 else 2.15, floor, kind, floor == 3, PIER)


def first_avenue(m):
    w = m.wall((N, F), (E-CUT, F))
    mid = -N-.2                          # entrance axis along this wall
    # Paired sashes at the ends, a great arch between narrow sashes inside.
    left = [1.7, 3.05, 4.95, 6.3]
    end_bays(m, w, 0, 0, left, [1]*4)
    end_bays(m, w, 0, 6, [8.3, 10.8, 13.3], [1, 3, 1])
    end_bays(m, w, 0, 11, [2*mid-13.3, 2*mid-10.8, 2*mid-8.3], [1, 3, 1])
    end_bays(m, w, 0, 17, [28.75, 30.1], [1]*2)
    for s in (.5, 7.35, 2*mid-7.35):
        pilaster(m, w, s)
    bands(m, w, [(0, mid-3), (mid+3, w.length)])
    shopfront(m, w, 0, .5, mid-3.5, 4)
    shopfront(m, w, 2, mid+3.5, w.length-.4, 4)
    cornice(m, w, -.05, mid-3)
    cornice(m, w, mid+3, w.length+1.7)

    # Entrance pavilion between two stacks of rough sandstone drums.
    w.box(mid, 0, 6.2, .5, 9.5, STONE, .1)
    w.box(mid, TOP, 6.2, 1, 1.75, TERRA, -.2)
    w.box(mid, TOP+1.75, 6.2, 1.45, .95, CAST_LIGHT, -.17)
    ring(m, w, mid, 2.75, 1.55, 2.6, .5, ROUGH, 10 if m.detail else 6)
    w.arch(mid, 0, 3.1, 4.3, SHOP, .38, 8 if m.detail else 5)
    w.panel(mid, .1, 1.7, 2.4, LAMP, .43)
    for i in range(5):
        s = mid+(i-2)*.95
        w.arch(s, 6.5, .65, 2.1, GLASS, .4, 5 if m.detail else 3)
        if m.detail:
            ring(m, w, s, 8.27, .33, .47, .44, ROUGH, 5)
            m.column(*w.xy(s-.475, .5), 6.5, .1, 1.65, GRANITE, 6, cap=False)
    if m.detail:
        for side in (-1, 1):
            for j in range(3):
                m.column(*w.xy(mid+side*(1.68+j*.32), .52), .7, .15, 1.9, GRANITE, 7, cap=False)
            w.box(mid+side*2, 2.55, 1.15, .5, .3, STONE, .55)
            w.box(mid+side*2, 0, 1.15, .5, .7, STONE, .55)
        w.box(mid, 0, 3, .8, .14, STONE, .7)
        # Terracotta tympanum. Its inscription band stays blank.
        ring(m, w, mid, TOP-.55, 1.9, 2.45, .36, PIER, 10)
        w.panel(mid, 25.55, 5, .7, PIER, .1)
    for side in (-1, 1):
        x, y = w.xy(mid+side*3, .32)
        if m.detail:
            for j in range(30):
                z = .3+j*.88
                m.column(x, y, z, .43, .44, ROUGH, 7, .6, False)
                m.column(x, y, z+.44, .6, .44, ROUGH, 7, .43, False)
            m.column(x, y, 0, .7, .4, STONE, 7)
        else:
            m.column(x, y, 0, .56, TOP, ROUGH, 6, cap=False)
        m.column(x, y, TOP-.2, .5, 1.9, CAST, 10, .62, False)
        m.column(x, y, TOP+1.7, .82, 1.05, CAST_LIGHT, 10, .78)

    # Angled cast iron bay, floors three to five.
    foot = [w.xy(mid+s, out) for s, out in ((-2.4, 0), (2.4, 0), (2.4, .35), (1.45, 1.25), (-1.45, 1.25), (-2.4, .35))]
    foot = [foot[i] for i in (5, 4, 3, 2, 1, 0)]
    m.prism(foot, 9.7, 21.9, CAST, CAST_LIGHT, bottom=True)
    for z in (9.7, 13.45, 17.5, 21.4):
        big = [w.xy(mid+s*1.03, out+(.12 if out else 0)) for s, out in ((-2.4, .35), (-1.45, 1.25), (1.45, 1.25), (2.4, .35), (2.4, 0), (-2.4, 0))]
        m.prism(big, z, z+(.7 if z == 21.4 else .4), CAST_LIGHT, bottom=True)
    faces = [m.wall(w.xy(mid-2.4, .35), w.xy(mid-1.45, 1.25)), m.wall(w.xy(mid-1.45, 1.25), w.xy(mid+1.45, 1.25)),
             m.wall(w.xy(mid+1.45, 1.25), w.xy(mid+2.4, .35))]
    for i, face in enumerate(faces):
        for floor in (1, 2, 3):
            opening(m, face, 0, 21+i, face.length/2, 2.2 if i == 1 else .85, floor,
                    2 if i == 1 else 1, floor == 3, CAST_LIGHT)
    for j in (-1, 0, 1):
        opening(m, w, 0, 25+j, mid+j*1.6, 1.05, 4)
        if m.detail and j < 1:
            for d in (.67, .93):
                m.column(*w.xy(mid+j*1.6+d, .15), 22.85, .12, 2.05, TERRA, 6, cap=False)


def corner(m):
    w = m.wall((E-CUT, F), (E, F+CUT))
    mid = w.length/2
    w.box(mid, 0, w.length, .5, 9.15, STONE, 0)
    ring(m, w, mid, 3, 1.15, 1.85, .33, ROUGH, 8 if m.detail else 5)
    w.arch(mid, 0, 2.3, 4.15, SHOP, .29, 7 if m.detail else 4)
    w.panel(mid, .3, 1.4, 2.2, washed("7b4733"), .33)
    for i in (-1, 0, 1):
        w.arch(mid+i*1.45, 5.9, .9, 2.5, LAMP if i == 1 else GLASS, .3, 5 if m.detail else 3)
        if m.detail:
            ring(m, w, mid+i*1.45, 7.95, .46, .68, .34, ROUGH, 6)
    if m.detail:
        for side in (-1, 1):
            for j in range(3):
                m.column(*w.xy(mid+side*(1.3+j*.3), .42), .8, .14, 2, GRANITE, 7, cap=False)
            w.box(mid+side*1.6, 2.8, 1.05, .45, .3, STONE, .45)
            w.box(mid+side*1.6, 0, 1.05, .45, .8, STONE, .45)
        for j in range(3):
            w.box(mid, 0, 2.3, 1.2-j*.3, .14*(j+1), STONE, .4)
    oriel(m, 15.55, -14.95, -pi/4, 2.1, 10.05, range(-3, 4), 1, range(1, 5))


def james_street(m):
    y0 = F+CUT
    w = m.wall((E, y0), (E, B))
    at = lambda y: y-y0
    end_bays(m, w, 2, 0, [at(-9.75), at(-5.75)], [3, 3])
    end_bays(m, w, 2, 5, [at(-2.55), at(-1.2), at(5.2), at(6.55)], [1]*4)
    end_bays(m, w, 2, 11, [at(9.95), at(13.65)], [2, 2])
    for y in (-12.2, -3.65, 7.7, 16.2):
        pilaster(m, w, at(y))
    if m.detail:
        w.box(at(-7.75), 5.45, .5, .35, 15.4, PIER, .06)
        w.box(at(11.8), 5.45, .5, .35, 15.4, PIER, .06)
    bands(m, w, [(0, at(-.05)), (at(4.05), w.length)])
    shopfront(m, w, 1, .5, at(-.4), 4)
    shopfront(m, w, 4, at(-.4), w.length-.45, 5)
    cornice(m, w, -1.7, at(-.05))
    cornice(m, w, at(4.05), w.length)
    oriel(m, 17.2, 2, 0, 2.02, 5.95, range(-2, 3), 3, range(5))


def quiet_sides(m):
    # Alley front, estimated: segmental sashes in plain brick.
    w = m.wall((E, B), (N, B))
    for i in range(10):
        for floor in range(5):
            opening(m, w, 4, i, 2.1+i*3.4, 1.15, floor)
    # North party wall. The neighbor hides its lower half.
    w = m.wall((N, B), (N, F))
    for i in range(3):
        opening(m, w, 5, i, 11.5+i*5, 1.1, 4)


def skylight(m, x0, x1, y0, y1, base, eave, ridge):
    y, rise = (x0+x1)/2, .55
    m.box(y, (y0+y1)/2, base, x1-x0, y1-y0, eave-base, UNIT, top=False, bottom=False)
    a, b = (y, y0+rise), (y, y1-rise)
    pane = glass("7d9da3")
    m.quad((x1, y0, eave), (x1, y1, eave), (*b, ridge), (*a, ridge), pane)
    m.quad((x0, y1, eave), (x0, y0, eave), (*a, ridge), (*b, ridge), pane)
    m.tri((x0, y0, eave), (x1, y0, eave), (*a, ridge), UNIT)
    m.tri((x1, y1, eave), (x0, y1, eave), (*b, ridge), UNIT)
    if m.detail:
        n = round((y1-y0)/1.4)
        for i in range(n+1):
            t = i/n
            v, r = y0+(y1-y0)*t, a[1]+(b[1]-a[1])*t
            for x in (x0, x1):
                m.wire((x, v, eave+.05), (y, r, ridge+.05), .05, CAST_LIGHT)


def roof(m):
    def deck(y):
        return 29.45-(y+16.2)*2.4/31.6
    m.quad((N, F, deck(F)), (E, F, deck(F)), (E, B, deck(B)), (N, B, deck(B)), ROOF)
    # Low coping follows the north edge down. The alley parapet is level.
    x, a, b = N+.45, deck(F)+.2, deck(B)+.2
    m.quad((N, B, TOP), (N, F, TOP), (N, F, a), (N, B, b), BRICK)
    m.quad((N, B, b), (N, F, a), (x, F, a), (x, B, b), STONE)
    m.quad((x, F, a-.2), (x, B, b-.2), (x, B, b), (x, F, a), BRICK)
    m.box((N+E)/2, B-.45, TOP-.05, E-N, .9, 1.65, BRICK, top=STONE, bottom=False)
    skylight(m, 2.2, 7.7, -5.9, 8.3, 27.6, 30.35, 31.4)
    skylight(m, -12.05, -7.25, -4.9, 5.4, 27.6, 29.2, 30.35)
    # Stepped house beside the light wells, remnant of the rear of the tower.
    for (x0, x1), (y0, y1), a, b in [((-2.1, 1.7), (-12.1, -5.9), 31.95, 31.4), ((-5.6, 1.7), (-5.9, .1), 31.3, 30.65)]:
        p = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
        z = [a, a, b, b]
        for i in range(4):
            j = (i+1) % 4
            m.quad((*p[i], 27.8), (*p[j], 27.8), (*p[j], z[j]), (*p[i], z[i]), washed("b9afa2"))
        m.quad(*[(*q, h) for q, h in zip(p, z)], ROOF)
    boxes = [(-4.4, 5.4, 5.4, 3.3, 29.5), (-4.8, 2.1, 3.2, 1.9, 29.8), (12.1, 5.5, 4.8, 1.8, 30.35),
             (11.5, -9.2, 2.1, 1.9, 30.35), (5.1, -11, 1.6, 2.2, 30.5), (5.1, -14.4, 1.5, 1.5, 30.4),
             (-5.2, -14.2, 2, 1.6, 30.4)]
    for i, (x, y, dx, dy, z) in enumerate(boxes):
        m.box(x, y, 27.2, dx, dy, z-27.2, UNIT if i % 3 else washed("a19a8f"), top=ROOF, bottom=False)
        if m.detail and i in (0, 2):
            m.box(x, y, z, dx*.55, dy*.5, .22, metal("70787a"), bottom=False)


def build(m):
    m.box(.8, -.6, 0, 37.2, 35, .05, pavers("b5aa9b"), bottom=False)
    body = [(N, F), (E-CUT, F), (E, F+CUT), (E, B), (N, B)]
    m.prism(body, 0, TOP, BRICK, cap=False)
    first_avenue(m)
    corner(m)
    james_street(m)
    quiet_sides(m)
    roof(m)
    m.light(-.2, -18, 2.6, 6, "ffcf90")
    m.light(16.4, -15.8, 2.8, 5, "ffcf90")
