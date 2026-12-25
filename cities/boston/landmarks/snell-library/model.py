"""Snell Library, a stepped precast concrete block beside the rail corridor.

+x follows the long side toward Ruggles and +y faces the campus paths.
Roof outlines and tier heights come from the city survey. Windows, loggias,
site steps and rooftop equipment are estimates by eye.
"""
from art import glass, metal, window

PLACE = dict(name="Snell Library", at=[-71.0880, 42.3384], angle=28.14,
             group="civic", view=[-4, 0, 9, 18.75, 55, 116], detail=80,
             anchor=[0, 0, 31],
             replace=[[(-41, -43.2), (-15.6, -43.2), (47.6, -22), (47.6, .8),
                       (32, 32.5), (-16.4, 41), (-22.7, 41), (-25.1, 32.4),
                       (-41, -22.9)]])

STONE = "aca598"      # exposed aggregate panels
SMOOTH = "c0baae"     # cast bands, columns and copings
JOINT = "98928a"
BASE = "8f8b85"
ROOF = "c6c7c3"
PAVE = "c3b9a8"
ORANGE = metal("c8642f")
LOUVER = "79756d"
FRAME = metal("4d5559")
PANE = glass("526b78")
LIT = window("718791")
SOLAR = glass("26344b")
STEEL = metal("a9b0b1")

FOOT, SOFFIT = -2.5, 10.4       # the walls carry on below sloping ground
MAIN, WING, EAST = 21.4, 17.2, 16.9
PLINTH = 1.1
ROWS = [(2.7, 2.2), (7.4, 2.1), (12.2, 2.1), (17.5, 1.55)]

# The rail side steps back once in every eight metre bay.
SAW = [(-16.1, -39.9), (-8.1, -37.4), (-.3, -34.6), (7.8, -32), (15.66, -29.42),
       (23.6, -26.88), (31.56, -24.16), (39.4, None)]


def ring_main():
    ring = [(-32.6, -42.65), (-16.1, -42.65)]
    for (x, y), (x2, _) in zip(SAW, SAW[1:]):
        ring += [(x, y), (x2, y)]
    return ring + [(39.4, .27), (31.55, .27), (31.55, 24.1), (-.17, 24.1), (-.17, 32),
                   (-24.65, 32), (-24.65, 8.36), (-28.65, 8.36), (-28.65, -15.5),
                   (-32.6, -15.5)]


def inset(ring, d):
    """Offset a square-cornered, counterclockwise ring inward."""
    out = []
    for i, (x, y) in enumerate(ring):
        dx = dy = 0
        for (ax, ay), (bx, by) in ((ring[i-1], (x, y)), ((x, y), ring[(i+1) % len(ring)])):
            if abs(bx-ax) > abs(by-ay):
                dy = d if bx > ax else -d
            else:
                dx = -d if by > ay else d
        out.append((x+dx, y+dy))
    return out


def tier(m, ring, z, drop=.55, holes=()):
    """Roof membrane behind a real parapet."""
    inner = inset(ring, .42)
    m.cap(ring, z, SMOOTH, [inner[::-1]])
    m.sides(inner[::-1], z-drop, inner[::-1], z, STONE)
    m.cap(inner, z-drop, ROOF, holes)


def face(m, a, b, z, top, bands=True, tint=STONE):
    w = m.wall(a, b)
    m.quad(w.pt(0, z), w.pt(w.length, z), w.pt(w.length, top), w.pt(0, top), tint)
    if bands and m.detail:
        # Shallow joints and a cast band at each floor.
        for level in (5.9, 10.55, 15.4):
            if z+.3 < level < top-1:
                w.panel(w.length/2, level, w.length, .42, SMOOTH, .025)
        w.panel(w.length/2, top-1.25, w.length, .07, JOINT, .025)
    return w


def occupied(key, i, row):
    return (key*7+i*5+row*11+key*i) % 13 in (0, 4, 9)


def bay(m, w, s, row, n, key, wide=1.35, gap=.42):
    """A group of punched windows, with the same rooms lit at each scale."""
    z, h = ROWS[row]
    total = n*wide+(n-1)*gap
    if m.detail:
        w.panel(s, z-.24, total+.5, h+.42, SMOOTH, .035)
        w.box(s, z-.26, total+.6, .3, .2, SMOOTH, .1)
    for i in range(n):
        x = s-total/2+wide/2+i*(wide+gap)
        w.panel(x, z, wide, h, LIT if occupied(key, i//2, row) else PANE, .07)
        if m.detail and wide > 1.5:
            w.panel(x, z, .07, h, FRAME, .1)


def ribbon(m, w, s, row, width, key):
    z, h = ROWS[row]
    n = 5
    if m.detail:
        w.panel(s, z-.24, width+.4, h+.42, SMOOTH, .035)
        w.box(s, z-.26, width+.5, .3, .2, SMOOTH, .1)
    for i in range(n):
        w.panel(s+(i-(n-1)/2)*width/n, z, width/n-.1, h,
                LIT if occupied(key, i//2, row) else PANE, .07)


def soffit(m, x1, y1, x2, y2, z=SOFFIT):
    m.quad((x1, y2, z), (x2, y2, z), (x2, y1, z), (x1, y1, z), SMOOTH)


def rail_side(m):
    # The broad end toward Columbus Avenue. The low west wing meets it flush.
    w = face(m, (-40.5, -42.65), (-32.6, -42.65), FOOT, WING)
    for row in (1, 2):
        bay(m, w, 5.4, row, 1, 1, 2.3)
    w = face(m, (-32.6, -42.65), (-16.1, -42.65), FOOT, MAIN)
    for row in range(4):
        bay(m, w, 5.2, row, 4, 2+row, 1.7)
        bay(m, w, 12.7, row, 1, 3+row, 2.1)
    y0 = -42.65
    for i, ((x, y), (x2, _)) in enumerate(zip(SAW, SAW[1:])):
        back = SAW[i+1][1] if SAW[i+1][1] is not None else -21.47
        open_bay = i % 2 == 0
        # An open bay reveals more of the return beside it.
        previous_open = i % 2 == 1
        if not previous_open:
            face(m, (x, y0), (x, y), FOOT, MAIN, False)
        else:
            face(m, (x, y0), (x, y), SOFFIT, MAIN, False)
        w = face(m, (x, y), (x2, y), SOFFIT if open_bay else FOOT, MAIN)
        s = w.length/2
        for row in (2, 3):
            bay(m, w, s, row, 3, i*3+row, 1.75, .38)
        if open_bay:
            soffit(m, x, y, x2, back)
            face(m, (x, y), (x, back), FOOT, SOFFIT, False)
            inner = face(m, (x, back), (x2, back), FOOT, SOFFIT, False)
            ribbon(m, inner, s, 1, 6.2, i+4)
            ribbon(m, inner, s, 0, 6.2, i+7)
            m.box(x2-.45, y+.46, FOOT, .88, .88, SOFFIT-FOOT, SMOOTH, top=False, bottom=False)
        else:
            for row in (0, 1):
                bay(m, w, s, row, 2, i*3+row, 2.7, .38)
        y0 = y
    # Return above the final open bay, then the plain wall of the east wing.
    face(m, (39.4, -24.16), (39.4, -21.47), SOFFIT, MAIN, False)
    face(m, (39.4, -21.47), (39.4, .27), EAST-.55, MAIN, False)


def low_wings(m):
    face(m, (39.4, -21.47), (47.13, -21.47), FOOT, EAST)
    w = face(m, (47.13, -21.47), (47.13, .27), FOOT, EAST)
    for i in range(3):
        for row in (1, 2):
            bay(m, w, 3.7+i*7.2, row, 3, 40+i, 1.4)
    face(m, (47.13, .27), (39.4, .27), FOOT, EAST)
    w = face(m, (39.4, .27), (31.55, .27), FOOT, MAIN)
    bay(m, w, 3.9, 3, 3, 46)
    tier(m, [(39.4, -21.47), (47.13, -21.47), (47.13, .27), (39.4, .27)], EAST)

    tier(m, [(-40.5, -42.65), (-32.6, -42.65), (-32.6, -23.4), (-40.5, -23.4)], WING)
    face(m, (-32.6, -23.4), (-40.5, -23.4), FOOT, WING)
    w = face(m, (-40.5, -23.4), (-40.5, -42.65), FOOT, WING)
    for row in (1, 2):
        bay(m, w, 5, row, 4, 50+row)
    w = face(m, (-32.6, -23.4), (-32.6, -42.65), WING-.55, MAIN, False)
    for i in range(2):
        bay(m, w, 5+i*8, 3, 4, 53+i)

    # North wing. Its upper storey spans the arcade below.
    tier(m, [(-.17, 24.1), (31.55, 24.1), (31.55, 32), (-.17, 32)], WING)
    w = face(m, (31.55, 24.1), (-.17, 24.1), WING-.55, MAIN, False)
    for i in range(4):
        bay(m, w, 4+i*7.92, 3, 4, 60+i)
    face(m, (-.17, 24.1), (-.17, 32), WING-.55, MAIN, False)
    w = face(m, (31.55, .27), (31.55, 24.1), FOOT, MAIN)
    for i in range(3):
        for row in (1, 2, 3):
            bay(m, w, 4+i*7.9, row, 3, 65+i)
    face(m, (31.55, 24.1), (31.55, 32), FOOT, WING)


def campus_side(m):
    # North: six arcade bays, four under the low wing.
    w = face(m, (31.55, 32), (-.17, 32), SOFFIT, WING)
    for i in range(4):
        ribbon(m, w, 4+i*7.92, 2, 6.1, 72+i)
    w = face(m, (-.17, 32), (-24.65, 32), SOFFIT, MAIN)
    for i in range(2):
        ribbon(m, w, 4.3+i*8, 2, 6.1, 78+i)
        bay(m, w, 4.3+i*8, 3, 4, 78+i)
    # West: the entrance range has three bays, stepped back beside the tower.
    w = face(m, (-24.65, 32), (-24.65, 8.36), SOFFIT, MAIN)
    for i in range(2):
        for row in (2, 3):
            bay(m, w, 11.8+i*7.9, row, 3, 82+i)
    face(m, (-24.65, 8.36), (-28.65, 8.36), SOFFIT, MAIN, False)
    w = face(m, (-28.65, 8.36), (-28.65, -15.5), SOFFIT, MAIN)
    for i in range(3):
        s = 3.98+i*7.95
        ribbon(m, w, s, 2, 6.7, 86+i)
        bay(m, w, s, 3, 4, 86+i)
    face(m, (-28.65, -15.5), (-32.6, -15.5), FOOT, MAIN, False)
    w = face(m, (-32.6, -15.5), (-32.6, -23.4), FOOT, MAIN)
    for row in range(4):
        bay(m, w, 3.95, row, 3, 92+row, 1.6)

    # Deep porch: pale floor and ceiling, older wall above, new glazed ground floor.
    soffit(m, -.17, 28, 31.55, 32)
    soffit(m, -20.65, 28, -.17, 32)
    soffit(m, -24.65, 8.36, -20.65, 32)
    soffit(m, -28.65, -15.5, -24.65, 8.36)
    face(m, (-24.65, -15.5), (-28.65, -15.5), FOOT, SOFFIT, False)
    face(m, (31.55, 32), (31.55, 28), FOOT, SOFFIT, False)
    upper = [((31.55, 28), (-20.65, 28)), ((-20.65, 28), (-20.65, 8.36)),
             ((-20.65, 8.36), (-24.65, 8.36)), ((-24.65, 8.36), (-24.65, -15.5))]
    for k, (a, b) in enumerate(upper):
        w = face(m, a, b, PLINTH, SOFFIT, False)
        n = round(w.length/7.95)
        for i in range(n if n > 1 else 0):
            bay(m, w, (i+.5)*w.length/n, 1, 3, 97+k*4+i, 1.7)
    glazing = [(31.2, 30.3), (-14, 30.3), (-23.2, 23), (-23.2, 6.8), (-26.9, 6.8), (-26.9, -15.5)]
    for k, (a, b) in enumerate(zip(glazing, glazing[1:])):
        w = m.wall(a, b)
        mid = w.length/2
        w.panel(mid, PLINTH, w.length, .5, ORANGE, 0)
        w.panel(mid, 4.65, w.length, 1.05, ORANGE, 0)
        n = max(1, round(w.length/3.9))
        for i in range(n):
            w.panel((i+.5)*w.length/n, PLINTH+.5, w.length/n-.12, 3.05,
                    window("7c8d91") if (i*3+k) % 5 in (0, 3) else PANE, 0)
            if m.detail:
                w.panel(i*w.length/n, PLINTH+.5, .14, 3.05, FRAME, .02)
    m.cap(glazing+[(-24.65, -15.5), (-24.65, 8.36), (-20.65, 8.36), (-20.65, 28), (31.2, 28)],
          5.7, ORANGE)
    # Main doors in the middle bay, with no lettering above.
    w = m.wall((-26.9, 6.8), (-26.9, -15.5))
    w.box(10.4, PLINTH, 4.6, .5, 3.25, ORANGE, .2)
    w.panel(10.4, PLINTH+.05, 4.1, 2.75, window("8c9896"), .48)
    if m.detail:
        for i in range(5):
            w.panel(8.35+i*1.025, PLINTH+.05, .08, 2.75, FRAME, .51)

    posts = [(-28.2, y) for y in (7.9, .4, -7.55, -15.05)]
    posts += [(-24.2, y) for y in (15.8, 23.7)]
    posts += [(x, 31.55) for x in (-8.5, -.2, 7.8, 15.7, 23.6, 31.1)]
    for x, y in posts:
        m.box(x, y, FOOT, .9, .9, SOFFIT-FOOT, SMOOTH, top=False, bottom=False)
        if m.detail:
            m.box(x, y, PLINTH, 1.15, 1.15, 1.0, BASE, bottom=False)
            m.box(x, y, 9.75, 1.15, 1.15, .65, SMOOTH, top=False)
    for x, y in ((-26, -11.5), (-26, -3.6), (-26, 4.3), (-22, 14), (-21, 24),
                 (-11, 30.6), (3.8, 30.6), (19.5, 30.6)):
        m.light(x, y, 4.6, 7.5, "ffbd7c")


def tower(m):
    ring = [(-22.15, 29.83), (-16.93, 29.83), (-16.93, 38.52), (-18.84, 40.46),
            (-20.2, 40.46), (-22.15, 38.4)]
    m.prism(ring, FOOT, 24.4, STONE, ROOF)
    m.box(-19.54, 34.2, 24.4, 3.6, 6.2, .18, SMOOTH, bottom=False)
    if m.detail:
        for w in m.walls(ring)[1:]:
            for level in (5.9, 10.55, 15.4, 20.2):
                w.panel(w.length/2, level, w.length, .3, SMOOTH, .025)


def bay_window(m):
    # Copper-colored corner lookout added in the renovation.
    x, y = 32.25, 28.2
    m.box(x, y, 2.1, 1.55, 5.4, 1.05, ORANGE)
    m.box(x-.05, y, 3.15, 1.4, 5.2, 2.3, PANE, top=False, bottom=False)
    m.box(x, y, 5.45, 1.55, 5.4, .95, ORANGE)
    if m.detail:
        for side in (-2.62, 2.62):
            m.box(x+.7, y+side, 3.15, .12, .12, 2.3, ORANGE, top=False, bottom=False)


def site(m):
    # Loggia floor and the paved landing on the quadrangle.
    m.prism([(-24.65, 28), (-24.65, 32), (-16.9, 32), (31.55, 32), (31.55, 28)][::-1],
            FOOT, PLINTH, PAVE)
    m.box(-22.65, 18.18, FOOT, 4, 19.64, PLINTH-FOOT, PAVE, bottom=False)
    m.box(-26.65, -3.57, FOOT, 4, 23.86, PLINTH-FOOT, PAVE, bottom=False)
    m.box(-26.65, 18.4, FOOT, 4, 20, PLINTH-FOOT, PAVE, bottom=False)
    m.box(-31.1, -3.6, FOOT, 4.9, 7.2, PLINTH-FOOT, PAVE, bottom=False)
    for i in range(3):
        z = PLINTH-.29*(i+1)
        m.box(-28.86-.42*i, 18.4, FOOT, .42, 20, z-FOOT, SMOOTH, bottom=False)
        m.box(-33.76-.42*i, -3.6, FOOT, .42, 7.2, z-FOOT, SMOOTH, bottom=False)
    # Planted beds either side of the entrance bridge.
    for y in (-11.4, 4.2):
        m.box(-31, y, FOOT, 4.6, 7.4, .55-FOOT, SMOOTH, bottom=False)
        m.box(-31, y, .55, 3.7, 6.5, .65, "68784f", bottom=False)
    if m.detail:
        for y in (-7.1, -.1):
            m.beam((-33.4, y, PLINTH+.95), (-28.9, y, PLINTH+.95), .045, STEEL)
            for x in (-33.4, -31.2, -29):
                m.beam((x, y, PLINTH), (x, y, PLINTH+.95), .035, STEEL, 4)


def solar(m, x, y, w, d, z):
    m.box(x, y, z+.28, w, d, .1, SOLAR, bottom=False)
    if m.detail:
        for i in range(1, round(w/2)):
            m.box(x-w/2+i*w/round(w/2), y, z+.385, .1, d, .02, "aab3bb", bottom=False)
        for i in range(1, round(d/1.7)):
            m.box(x, y-d/2+i*d/round(d/1.7), z+.385, w, .07, .015, "aab3bb", bottom=False)


def roof(m):
    tier(m, ring_main(), MAIN)
    low = MAIN-.55
    ring = [(-20.75, -29.4), (-8.16, -29.4), (-8.16, -16.04), (23.5, -16.04),
            (23.5, 16.24), (-20.75, 16.24)]
    well = [(-.38, -15.3), (9.75, -15.3), (9.75, -8.15), (-.38, -8.15)]
    top = 26.4
    m.sides(ring, low, ring, top, STONE)
    m.cap(ring, top, ROOF, [well[::-1]])
    m.sides(well[::-1], low, well[::-1], top, "77756f")
    m.cap(well, low+.02, "77756f")
    m.edge(inset(ring, .16), top+.02, .16, SMOOTH, 4)
    walls = m.walls(ring)

    def louvers(w, spots):
        for s, width in spots:
            w.panel(s, 22.6, width, 2.6, LOUVER, .05)
            if m.detail:
                for j in range(1, 7):
                    w.panel(s, 22.6+j*.37, width, .06, "5d5a53", .08)
    louvers(walls[0], [(3, 3.6), (8.6, 6)])
    louvers(walls[1], [(6.6, 6.2)])
    louvers(walls[2], [(5, 6.6), (17.6, 5.2), (25.6, 6.8)])
    louvers(walls[3], [(4.4+i*7.8, 5.6) for i in range(4)])
    louvers(walls[4], [(6+i*8.1, 5.8) for i in range(5)])
    louvers(walls[5], [(5+i*8.6, 6) for i in range(5)])
    # Cooling fan in the roof well.
    m.box(4.4, -11.8, low, 5.9, 5.65, 25.3-low, "8d9494", bottom=False)
    m.column(4.4, -11.8, 25.3, 2.25, .45, "7e8585", 20, cap="3d4446")
    if m.detail:
        for a in ((2.0, 0), (0, 2.0)):
            m.beam((4.4-a[0], -11.8-a[1], 25.8), (4.4+a[0], -11.8+a[1], 25.8), .13, STEEL, 4)
    # Long ridge skylight across the penthouse.
    a, c, b, y1, y2 = -6.42, -4.5, -2.54, -16.0, 16.2
    m.box((a+b)/2, (y1+y2)/2, top, b-a, y2-y1, 1, FRAME, top=False, bottom=False)
    blue = glass("4f8197")
    m.quad((a, y2, 27.4), (a, y1, 27.4), (c, y1, 29), (c, y2, 29), blue)
    m.quad((b, y1, 27.4), (b, y2, 27.4), (c, y2, 29), (c, y1, 29), blue)
    m.tri((a, y1, 27.4), (b, y1, 27.4), (c, y1, 29), blue)
    m.tri((b, y2, 27.4), (a, y2, 27.4), (c, y2, 29), blue)
    if m.detail:
        for i in range(17):
            y = y1+(y2-y1)*i/16
            m.beam((a, y, 27.43), (c, y, 29.03), .055, STEEL, 4)
            m.beam((b, y, 27.43), (c, y, 29.03), .055, STEEL, 4)
        m.beam((c, y1, 29.04), (c, y2, 29.04), .08, STEEL, 4)
    # Lift housing and its lower eastern extension.
    m.box(19.24, 1.43, top, 8.5, 3.65, 3.1, STONE, top=ROOF, bottom=False)
    m.box(27.52, 1.43, low, 8, 3.5, 24.2-low, STONE, bottom=False, top=ROOF)
    # Regular fields centred between the surveyed roof edges, ridge and housings.
    west, pitch = (-20.75+a)/2, (16.24+29.4)/4
    fields = [(west, -29.4+(i+.5)*pitch, 8, pitch-1.8, top) for i in range(4)]
    fields += [(b+(23.5-b)*t, y, 10, d, top) for t in (.27, .73)
               for y, d in ((9.8, 7.4), (-4.2, 5.8))]
    fields += [(35.45, -11.95, 4.6, 18, low), (7.7, -22.7, 14, 7, low), (22.7, -21.4, 10, 5, low)]
    for x, y, w, d, z in fields:
        solar(m, x, y, w, d, z)
    for x, y, w, d, h in ((-26.7, -29.4, 2.4, 5, 2.2), (27.5, 19, 3.2, 5, 2.3),
                          (27.5, -8, 2, 6.4, 1.3)):
        m.box(x, y, low+.25, w, d, h, "8d9494", bottom=False)
        if m.detail:
            for k in (-.25, .25):
                m.column(x, y+k*d, low+.25+h, .72, .25, "646c6e", 10)
    if m.detail:
        for i in range(4):
            m.column(26.7+(i % 2)*1.6, 11.2+(i//2)*1.6, low, .55, 1, STEEL, 8, cap="555d60")


def build(m):
    rail_side(m)
    low_wings(m)
    campus_side(m)
    tower(m)
    bay_window(m)
    site(m)
    roof(m)
