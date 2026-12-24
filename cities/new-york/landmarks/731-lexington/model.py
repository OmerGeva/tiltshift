"""Bloomberg Tower, the oval Beacon Court and the lower Third Avenue wing.

Outlines and roof levels follow the city footprint and roof survey. Local +X
runs along 59th Street towards Third Avenue and +Y faces 59th Street.
"""
from math import hypot
from art import (along, circle, curtain, edges, glass, glow, metal, pavers,
                 rectangle, standing_seam, warm, washed)

PLACE = dict(name="731 Lexington Avenue", at=[-73.96763161, 40.7615927], angle=-29.060,
             group="tower", order=155, detail=84, view=[-24, 0, 112, 16.72, 54.0, -160],
             anchor=[-38, 0, 252], replace=[[-0.81, 0.73, 9, 9]])

CREAM, LOUVRE, SLOT = "d6cebc", "bdb5a3", "8d897f"
SKIN, HOME = curtain("5f8ea3"), curtain("6b97a6")
STEEL, TEAL = metal("8f918d"), glass("4b7a7d")
ROOF, TERRACE = "a3a9a9", "aaa89f"

# Inner lip of the court, walked from 58th Street around the north and back.
LIP = [(1.4,-16.9),(-.9,-13.5),(-2.4,-9.5),(-2.9,-5.4),(-2.5,-1.2),(-1.1,2.7),(1.0,6.0),
       (3.7,8.3),(7.1,9.2),(10.6,8.5),(13.7,6.2),(16.1,2.6),(17.6,-1.4),(18.0,-5.6),
       (17.4,-9.9),(16.2,-13.7),(13.8,-16.7)]
PORTAL = (.8, 14.1)       # The driveway through to 59th Street.
SOFFIT = 14.4


def offset(ring, out, closed=True):
    """Mitred parallel outline, so that ledges meet at inside and outside corners."""
    path = []
    n = len(ring)
    for i, (x, y) in enumerate(ring):
        before = ring[i-1] if closed or i else None
        after = ring[(i+1) % n] if closed or i < n-1 else None
        normals = []
        for a, b in ((before, (x, y)), ((x, y), after)):
            if a and b:
                d = hypot(b[0]-a[0], b[1]-a[1])
                normals.append(((b[1]-a[1])/d, (a[0]-b[0])/d))
        (p, q), (r, s) = normals[0], normals[-1]
        k = (out(x, y) if callable(out) else out)/(1+p*r+q*s)
        path.append((x+(p+r)*k, y+(q+s)*k))
    return path


def ledge(m, ring, z, height, tint, out=.34):
    """A projecting band around every corner. Close up it has a top and a soffit."""
    outer = offset(ring, out)
    for a, b in edges(outer):
        # Skip the short returns at the notched corners from afar.
        if m.detail or hypot(b[0]-a[0], b[1]-a[1]) > 4.4:
            m.quad((*a, z), (*b, z), (*b, z+height), (*a, z+height), tint)
    if m.detail:
        for (a, b), (c, d) in zip(edges(ring), edges(outer)):
            m.quad((*c, z+height), (*d, z+height), (*b, z+height), (*a, z+height), tint)
            m.quad((*a, z), (*b, z), (*d, z), (*c, z), tint)


def storeys(m, ring, z, top, floors, skin, band=1.0, tint=CREAM, cap=TERRACE, louvres=()):
    """Glass between continuous bands. Louvred plant floors face the side streets."""
    m.prism(ring, z, top, skin, cap)
    h = (top-z)/floors
    for j in range(1, floors+1):
        ledge(m, ring, z+j*h-band*(.8 if j == floors else .5), band, tint)
    for j, reach in louvres:
        for w in m.walls(ring):
            if abs(w.sn) > .1 or w.length < 4 or min(abs(w.a[1]), abs(w.b[1])) < reach:
                continue
            w.panel(w.length/2, z+j*h, w.length, h, LOUVRE, .07)
            if m.detail:
                n = round(w.length/1.55)
                for k in range(n):
                    w.panel((k+.5)*w.length/n, z+j*h+band*.62, .5, h-band*1.24, SLOT, .11)


def podium(m, ring, fronts):
    """Two tall shop storeys behind steel columns, then three office floors."""
    m.prism(ring, -3.4, 26.3, TEAL, TERRACE)
    ledge(m, ring, 8.9, 1.15, STEEL, .42)
    for z in (14.95, 20.4, 25.55):
        ledge(m, ring, z, .8, STEEL, .42)
    for i, w in enumerate(m.walls(ring)):
        if w.length < 5:
            continue
        # Offices sit behind the same steel, with rooms lit by the shared shader.
        for z in (10.1, 15.8, 21.25):
            w.panel(w.length/2, z, w.length-.3, 4.3 if z > 21 else 4.8, SKIN, .07)
        if i not in fronts:
            continue
        n = max(1, round(w.length/8.7))
        step = w.length/n
        for k in range(n):
            s = (k+.5)*step
            if (k*5+i*3) % 7 not in (1, 4):
                w.panel(s, .45, step-2.3, 3.75, warm("7b7f78"), .09)
            if (k*3+i) % 5 == 2:
                w.panel(s, 5.3, step-2.3, 2.7, warm("6f8585"), .09)
            if m.detail:
                w.panel(s, 4.4, step-1.5, .7, STEEL, .15)
                for q in range(-1, 2):
                    w.panel(s+q*step/4, .3, .12, 8.6, STEEL, .17)
        for k in range(n+1):
            s = min(max(k*step, .75), w.length-.75)
            m.column(*w.xy(s, .1), -3.4, .72, 12.4, STEEL, 10 if m.detail else 5, cap=False)


def well(m, ring, floor, top, wall, deck):
    """The inside faces of an open rooftop enclosure."""
    back = ring[::-1]
    m.sides(back, floor, back, top, wall)
    m.cap(ring, floor, deck)


def court(m):
    """The curved glass leans over the court. Its street edge is set back most
    at the north, where the driveway passes under the linking floors."""
    lean = lambda x, y: -3.6*max(0, min(1, (y+16.7)/24))
    base = offset(LIP, lean, closed=False)
    pairs = []
    for (a, b), (c, d) in zip(zip(LIP, base), list(zip(LIP, base))[1:]):
        pairs.append((a, b))
        cuts = [(x-b[0])/(d[0]-b[0]) for x in PORTAL
                if b[1] > 0 and d[1] > 0 and (x-b[0])*(x-d[0]) < 0]
        pairs += [(along(a, c, t), along(b, d, t)) for t in cuts]
    pairs.append((LIP[-1], base[-1]))
    foot = [b for _, b in pairs]
    first, last = [min(range(len(foot)), key=lambda i: (abs(foot[i][0]-x)+(foot[i][1] < 0)*99))
                   for x in PORTAL]

    west = [(-63.4,-30.1),(-5.4,-30.1),(-5.4,-28.1),(-.5,-28.1)] + foot[:first+1] + \
           [(.8,30.1),(-63.4,30.1)]
    east = [(63.4,30.1),(14.1,30.1)] + foot[last:] + \
           [(15.4,-28.1),(20.1,-28.1),(20.1,-30.1),(63.4,-30.1)]
    podium(m, west, {0, len(west)-2, len(west)-1})
    podium(m, east, {0, len(east)-2, len(east)-1})

    top = 34.8
    def at(i, z):
        return (*along(pairs[i][1], pairs[i][0], z/top), z)
    glazing = curtain("5b8c8b")
    for i in range(len(pairs)-1):
        z = SOFFIT if first <= i < last else 0
        m.quad(at(i, z-3*(z == 0)), at(i+1, z-3*(z == 0)), at(i+1, top), at(i, top), glazing)
        for j in range(1, 14 if m.detail else 7):
            u = j*(2.5 if m.detail else 5)
            if u < z+.3 or u > top-.6:
                continue
            thick = .5 if j % 2 == 0 or not m.detail else .16
            a, b, c, d = at(i, u), at(i+1, u), at(i+1, u+thick), at(i, u+thick)
            # Step off the glass, towards the middle of the court.
            def off(p):
                dx, dy = 7.5-p[0], -5-p[1]
                k = .16/hypot(dx, dy)
                return p[0]+dx*k, p[1]+dy*k, p[2]
            m.quad(off(a), off(b), off(c), off(d), STEEL)

    # A skylight follows the lip. Standing seam metal continues to 59th Street.
    lip = [a for a, _ in pairs]
    rim = offset(lip, -3.6, closed=False)
    rim[0], rim[-1] = (.8,-20.6), (14.4,-20.7)
    for i in range(len(lip)-1):
        m.quad((*lip[i], top), (*lip[i+1], top), (*rim[i+1], top), (*rim[i], top), glass("809c96"))
        if m.detail:
            m.beam((*lip[i], top+.08), (*rim[i], top+.08), .1, "c3ccc8", 4)
    north = [(23.1,21.3),(20,22.5),(16.2,23.4),(11.4,24.1),(7,24.4),(4,24.2),(.8,23.7),
             (-3.5,22.6),(-7,21.2),(-9.1,20.3)]
    m.cap([(-9.1,-16.8)] + rim[2:-2] + [(23.1,-16.8)] + north, top, standing_seam("a9b0b1"))
    for a, b in zip(north, north[1:]):
        over = min(a[0], b[0]) > .5 and max(a[0], b[0]) < 17
        w = m.wall(a, b)
        z = SOFFIT if over else 26.3
        w.panel(w.length/2, z, w.length, top-z, SKIN, 0)
        for u in (SOFFIT, 20.4, 25.6, 30.1, 34):
            if u >= z:
                w.panel(w.length/2, u, w.length, .8, STEEL, .2)
    for path in ([(-9.1,-16.8)]+rim[2:0:-1]+[rim[0], lip[0]],
                 [lip[-1], rim[-1]]+rim[-2:-4:-1]+[(23.1,-16.8)]):
        for a, b in zip(path, path[1:]):
            m.quad((*a, 26.3), (*b, 26.3), (*b, top), (*a, top), TEAL)
    ceiling = foot[first:last+1] + [(14.1,23.8),(7,24.4),(.8,23.7)]
    m.cap(ceiling[::-1], SOFFIT, "9a9c98")
    faces = m.faces[-(len(ceiling)-2):]
    m.faces[-(len(ceiling)-2):] = [(c, b, a, tint) for a, b, c, tint in faces]

    with m.drape():
        m.cap([(-.5,-28.1),(15.4,-28.1)] + foot[:last-1:-1] + [(14.1,30.1),(.8,30.1)] +
              foot[first::-1], .1, pavers("b7ab99"))
    if m.detail:
        m.box(-1.3,-6,4.6,5.6,6.4,.4,STEEL,.12)
        m.column(.6,-6,0,.42,4.6,STEEL,8,cap=False)
    m.light(7.5,-5,3.2,11,"ffd9a0")
    m.light(7.5,19,4.5,7,"ffd9a0")


def tower(m):
    storeys(m, [(-59.8,-25),(-9.1,-25),(-9.1,24.3),(-58.8,24.3),(-58.8,16.8),(-59.8,16.8)],
            26.3, 35.3, 2, SKIN, 1.05)
    storeys(m, [(-57.8,-22.4),(-13.2,-22.4),(-13.2,-14.3),(-11.8,-14.3),(-11.8,13.7),(-13,13.7),
                (-13,22.3),(-57.6,22.3),(-57.6,16.8),(-59.8,16.8),(-59.8,-17.2),(-57.8,-17.2)],
            35.3, 49.8, 3, SKIN, 1.05)
    lex = [(-55.6,16.1),(-55.6,12.3),(-57.7,12.3),(-57.7,-12.5),(-55.6,-12.5),(-55.6,-16.4)]
    storeys(m, [(-53.1,-20.8),(-17.2,-20.8),(-17.2,-14.3),(-11.8,-14.3),(-11.8,13.7),(-17.3,13.7),
                (-17.3,20.2),(-53.1,20.2),(-53.1,16.1)] + lex + [(-53.1,-16.4)],
            49.8, 144.6, 21, SKIN, 1.15,
            louvres=[(0,13),(1,13),(2,13),(19,20),(20,20)])
    storeys(m, lex + [(-22.7,-16.4),(-22.7,-14.3),(-11.8,-14.3),(-11.8,13.7),(-22.8,13.7),
                      (-22.8,16.1)], 144.6, 151.9, 2, HOME, .95)
    storeys(m, lex + [(-22.7,-16.4),(-22.7,-12.5),(-20.2,-12.5),(-20.2,12.3),(-22.8,12.3),
                      (-22.8,16.1)], 151.9, 208, 16, HOME, .95, louvres=[(15,16)])
    core = [(-57.7,-12.5),(-20.2,-12.5),(-20.2,12.3),(-57.7,12.3)]
    storeys(m, core, 208, 225.7, 5, HOME, .95, cap=False)
    crown(m, core)


def crown(m, core):
    """Five storeys of white glass around an open plant well, lit like a lantern."""
    top = 247.7
    m.prism(core, 225.7, top, glow("dcebe6"), cap=False)
    for j in range(1, 6):
        ledge(m, core, 225.7+j*4.4-(.7 if j == 5 else .35), .7, "d9d8cd", .3)
    pit = [(-53.9,-6.8),(-51.7,-8.8),(-29.6,-8.8),(-27.5,-7.1),(-23.9,-2.2),(-23.9,6.7),
           (-26.1,8.9),(-51.7,8.6),(-53.9,7.1)]
    m.cap(core, top, "a7b1b7", holes=[pit])
    well(m, pit, 239.8, top, "8e989c", "7f8180")
    m.box(-36.5,.45,239.8,14.4,13.9,8.1,"9d9c95",top="b9b3a7",bottom=False)
    if m.detail:
        m.box(-46.1,-.8,239.8,4.8,9.4,2.5,"8b8f90",bottom=False)
        for x in (-39.6,-33.4):
            for y in (-2.4,3.2):
                m.box(x,y,247.9,1.1,1.6,.25,"e0ded5",bottom=False)
        for y in (-4.6,.6,5):
            m.beam((-29.3,y,246.9),(-24,y,246.9),.3,"8e989c",4)
        # The facade maintenance crane rests across the northwest corner.
        m.column(-50,-2.5,239.8,.75,9.6,"7e5a4c",8)
        for x in (-.5,.5):
            m.beam((-50+x,-2.5,249.6),(-56.2+x,10.8,250.8),.17,"7e5a4c",4)
    # Low aerials on the north rim. The roof has no tall mast.
    m.column(-34.2,10.8,top,.22,4.3,"d5d8d6",6)
    m.beam((-36.6,10.8,top+3.4),(-31.8,10.8,top+3.4),.17,"d5d8d6",4)
    m.light(-34.2,10.8,252.2,3,"ff7a66",True)


def third_avenue(m):
    storeys(m, rectangle(41.4,-.5,36.6,50), 26.3, 36.3, 2, SKIN, 1.05)
    storeys(m, rectangle(45.35,-.5,28.7,50), 36.3, 43.2, 1, SKIN, 1.05)
    # Backlit screens under a thin roof frame, open above the cooling plant.
    screen, lines = washed("b7b1a1"), "958f82"
    shell, frame = rectangle(40.25,-.2,27,38.3), rectangle(40.25,-.2,28.3,39.6)
    m.prism(shell, 36.3, 52.4, screen, cap=False)
    if m.detail:
        for w in m.walls(shell):
            for j in range(1, 7):
                w.panel(w.length/2, 43.2+j*1.35, w.length, .22, lines, .08)
            n = round(w.length/1.6)
            for k in range(1, n):
                w.panel(k*w.length/n, 43.2, .2, 9.2, lines, .1)
    grey = standing_seam("707a81")
    holes = [rectangle(x,-.2,width,34.4) for x,width in ((31.6,5.8),(40.1,6.4),(49,5.6))]
    m.sides(frame, 52.4, frame, 53.1, "5f686e")
    m.cap(frame, 53.1, grey, holes=holes)
    for x, hole in zip((31.6,40.1,49), holes):
        well(m, hole, 46.5, 53.1, "4c565c", "777b7a")
    fans = [(31.6,y,2.35) for y in (13,1.5,-14)] + [(40.1,y,2.35) for y in (13,-14)]
    for x, y, r in fans:
        m.box(x,y,46.5,5.2,5.6,4.3,"a4aaa9",bottom=False)
        if m.detail:
            m.column(x,y,50.8,r,.5,"cbd0ce",12,cap="4a5459")
            for turn in range(3):
                (a, b), (c, d) = [circle(x,y,r*.9,6)[k] for k in (turn, turn+3)]
                m.beam((a,b,51.4),(c,d,51.4),.2,"d4d8d6",4)
    if m.detail:
        for y in (14.5,10,5,.5,-4):
            m.box(48.3,y,46.5,3.4,2.6,3.2,"b0b4b2",bottom=False)


def build(m):
    court(m)
    tower(m)
    third_avenue(m)
