"""One Biscayne Tower, 2 South Biscayne Boulevard, Miami.

Local +X faces Biscayne Boulevard and the bay, +Y faces Flagler Street.
Levels, column lines and the garage ramps follow the federal laser survey.
"""
from zlib import crc32

from art import glass, lit, metal, rectangle, warm

# Podium outline, counterclockwise. The west yard stops short of the next tower.
EAST = [(18.5, -32.4), (18.5, -27.2), (19.5, -26), (24.5, -26),
        (24.5, 26), (19.5, 26), (18.5, 27.2), (18.5, 32.4)]
WEST = [(-18.5, 32.4), (-18.5, 27.2), (-19.5, 26), (-24.3, 26), (-24.3, 11.2),
        (-27.9, 11.2), (-30.2, -1.8), (-32.2, -26), (-19.5, -26), (-18.5, -27.2), (-18.5, -32.4)]
LOT = [(-33.4, -27.2), (-19.8, -27.2), (-19.6, -33.5), (25.6, -33.5), (25.6, 33.5),
       (-19.6, 33.5), (-25.4, 27.1), (-25.4, 12.3), (-28.8, 12.3), (-31.3, -1.8)]

PLACE = dict(name="One Biscayne Tower", at=[-80.18798298, 25.77391563], angle=12.2,
             group="attraction", view=[0, 0, 92, 17.45, 58, -50], detail=40,
             replace=[EAST+WEST], lot=dict(ground=LOT, surface="plaza"))

CONCRETE = "eeebe2"
SHADE = "d6d2c8"
ROOF = "dedcd5"
VOID = "2b2c2f"
SPANDREL = metal("51473f")
PANE = glass("222a35")
LOBBY = glass("33404a")
FRAME = metal("26262a")
STEEL = metal("a9adad")
RED = "cf3f2d"

EAST_PIERS = (-22.9, -13.75, -4.6, 4.6, 13.75, 22.9)
NORTH_PIERS = (-13.9, -4.6, 4.6, 13.9)
GX, GY = 17.9, 30.6             # main curtain wall
BASE, FLOOR, FLOORS = 41.3, 3.55, 24
GLASS_TOP, BEAM, DECK, CROWN = 127.5, 129.4, 132.56, 133.75
RAMP, SPAN = 2.66, 1.35         # garage storey, spandrel height


def crown_ring(inset=0):
    """Broad cross. Concave corners step around the four glass bays."""
    x, y, a, b = 21.45-inset, 33-inset, 14.1-inset, 23.3-inset
    q = [(x, b), (17.1-inset, b), (15.2-inset, b+.8), (a, b+2.8), (a, y)]
    return ([(u, -v) for u, v in q[::-1]] + q +
            [(-u, v) for u, v in q[::-1]] + [(-u, -v) for u, v in q])


def pier(m, face, s, profile, width=.72):
    """Extrude an (out, z) profile across the width of a concrete pier."""
    left, right = s-width/2, s+width/2
    p = face.pt
    for (o1, z1), (o2, z2) in zip(profile, profile[1:]):
        m.quad(p(left, z1, o1), p(right, z1, o1), p(right, z2, o2), p(left, z2, o2), CONCRETE)
        m.quad(p(right, z1, o1), p(right, z1, -.1), p(right, z2, -.1), p(right, z2, o2), CONCRETE)
        m.quad(p(left, z1, -.1), p(left, z1, o1), p(left, z2, o2), p(left, z2, -.1), CONCRETE)


def ribbon(m, face, a, b, za, zb, h, out, back):
    """One sloping garage spandrel. The parking floors are the ramps."""
    p = face.pt
    m.quad(p(a, za, out), p(b, zb, out), p(b, zb+h, out), p(a, za+h, out), CONCRETE)
    m.quad(p(a, za+h, out), p(b, zb+h, out), p(b, zb+h, back), p(a, za+h, back), SHADE)
    m.quad(p(a, za, back), p(b, zb, back), p(b, zb, out), p(a, za, out), SHADE)


def occupied(*key):
    """A repeatable value from 0 to 1 for each group of rooms."""
    return crc32(repr(key).encode()) % 997/997


def offices(m):
    """Continuous dark glass, bronze spandrels and sparse occupied rooms."""
    m.prism(rectangle(0, 0, 2*GX, 2*GY-15), 31, BEAM, PANE, cap=False)
    m.prism(rectangle(0, 0, 28.2, 2*GY), 31, BEAM, PANE, cap=False)
    faces = [(w, 0, w.length, n) for w, n in (
        (m.wall((GX, -23.2), (GX, 23.2)), 25), (m.wall((14, GY), (-14, GY)), 15),
        (m.wall((-GX, 23.2), (-GX, -23.2)), 25), (m.wall((-14, -GY), (14, -GY)), 15))]
    for sx in (-1, 1):
        for sy in (-1, 1):
            ring = rectangle(sx*16.5, sy*27.4, 5, 8.4)
            m.prism(ring, BASE, GLASS_TOP, PANE, cap=ROOF, bottom=False)
            m.cap(ring[::-1], BASE, SHADE)
            for i, w in enumerate(m.walls(ring)):
                # Ring sides run south, east, north, west. Keep the two outward ones.
                if i == 1+sy or i == 2-sx:
                    faces.append((w, 0, w.length, 5 if i % 2 else 3))
    for j, (w, a, b, n) in enumerate(faces):
        step = (b-a)/n
        for f in range(FLOORS+1):
            z = BASE+f*FLOOR
            h = 1.62 if f < FLOORS else GLASS_TOP-z
            w.panel((a+b)/2, z, b-a, h, SPANDREL, .05)
            if f == FLOORS:
                break
            for i in range(n):
                # Small clusters of rooms, different on each floor and facade.
                if occupied(j, f, (i+f % 3)//2) < .12 and occupied(j, f, i+40) < .8:
                    w.panel(a+(i+.5)*step, z+1.7, step-.16, 1.75,
                            warm(("a78a63", "9c8a70", "b0915f")[(i+f+j) % 3]), .06)
        if m.detail:
            for i in range(n+1):
                s = min(max(a+i*step, a+.06), b-.06)
                w.panel(s, BASE, .11, GLASS_TOP-BASE, FRAME, .11)
        if j < 4:
            w.panel((a+b)/2, GLASS_TOP, b-a, BEAM-GLASS_TOP, VOID, .05)


def piers(m):
    top = [(1.85, 115.5), (2.6, 120), (3.45, 124.3), (3.45, BEAM)]
    east = m.wall((GX, -23.3), (GX, 23.3))
    west = m.wall((-GX, 23.3), (-GX, -23.3))
    for s in EAST_PIERS:
        # The bay side lands on the broad ledge with a long sloping foot.
        pier(m, east, 23.3+s, [(6.4, 42), (3.4, 48), (1.85, 51.7)]+top)
        pier(m, west, 23.3+s, [(1.85, 38.6)]+top)
    end = [(1.65, 37.7), (1.65, 117), (2.35, 125), (2.35, BEAM)]
    for a, b in (((-14, -GY), (14, -GY)), ((14, GY), (-14, GY))):
        face = m.wall(a, b)
        for s in NORTH_PIERS:
            pier(m, face, 14+s, end)


def crown(m):
    ring = crown_ring()
    inner = crown_ring(.4)
    well = rectangle(11.4, -4.75, 12.6, 18.5)
    m.sides(ring, BEAM, ring, CROWN, CONCRETE)
    m.cap(ring[::-1], BEAM, SHADE)
    m.cap(ring, CROWN, CONCRETE, [inner[::-1]])
    m.sides(inner[::-1], DECK, inner[::-1], CROWN, SHADE)
    m.cap(inner, DECK, ROOF, [well[::-1]])
    # Recessed cooling plant.
    m.sides(well[::-1], 127.6, well[::-1], DECK+.02, SHADE)
    m.cap(well, 127.6, "8c8d8a")
    m.box(11.9, -4.2, 127.6, 8.6, 11.4, 6.1, STEEL, bottom=False)
    for y in (-8, -4.2, -.4):
        m.column(11.9, y, 133.7, 1.6, 1.2, STEEL, 12 if m.detail else 8, cap=VOID)
    # Low roof platform, lift house and stair.
    m.box(0, 19.9, DECK, 17.6, 17.4, .95, "cfcdc7", bottom=False)
    m.box(0, -5.85, DECK, 10.3, 12.7, 6.86, CONCRETE, top=ROOF, bottom=False)
    m.box(0, 2.75, DECK, 10.3, 4.5, 4.4, CONCRETE, top=ROOF, bottom=False)
    m.box(-13.1, 13.1, DECK, 2.9, 2.3, 1.5, STEEL, bottom=False)
    if m.detail:
        # Pipe racks on the west half, dishes at the edge.
        for y in range(-24, 5, 4):
            m.box(-13.8, y, DECK+.45, 10.6, .16, .16, STEEL, bottom=False)
        for x in (-19, -15.6, -12.2, -8.6):
            m.box(x, -10, DECK+.62, .16, 28.4, .16, STEEL, bottom=False)
        for x, y in ((-20.4, -4), (-20.4, -9.5), (-20.4, 9)):
            m.beam((x, y, CROWN), (x, y, CROWN+1.1), .07, STEEL, 4)
            m.beam((x-.15, y, CROWN+1.1), (x-.45, y, CROWN+1.2), .62, "f2f1ec", 10)
        for w in m.walls(rectangle(0, -5.85, 10.3, 12.7)):
            w.panel(w.length/2, DECK+1.3, w.length*.52, 1.9, metal("8e9290"), .06)
    for x, y, h in ((-19.7, 17, 11), (-18.8, 19.4, 8.5)):
        m.beam((x, y, DECK), (x, y, CROWN+h), .13, STEEL, 4)
    mast(m)


def mast(m):
    x, y, base, top = 1.0, -10.35, 139.4, 195
    step = (top-base)/6
    for i in range(6):
        m.box(x, y, base+i*step, .95, .95, step, RED if i % 2 else "f3f1ea", top=None if i == 5 else False, bottom=False)
    m.column(x, y, top-.15, .32, .55, lit("ff5a45"), 8)
    m.light(x, y, top+.4, 5, "ff4838", True)
    for t, r in ((.47, .055), (.73, .055)):
        z = base+t*(top-base)
        for ax, ay in ((-13.4, -32.3), (13.4, -32.3), (20.8, 12), (-20.8, 12)):
            m.wire((x, y, z), (ax, ay, CROWN), r, STEEL)
    if m.detail:
        for i in range(9):
            z = base+7+i*5.6
            m.box(x+.95, y, z, 1.1, .1, .1, STEEL)
            m.box(x+1.45, y, z-.7, .1, .1, 1.5, STEEL)
        for dx, dy in ((-3, -4), (3, -4), (-3, 4), (3, 4)):
            m.beam((x+dx*.8, y+dy*.35, base), (x, y, base+3.2), .13, STEEL, 4)


def garage(m):
    # Dark parking floors sit more than a metre behind the spandrels.
    core = [(17.4, -31.2), (17.4, -26.8), (19, -24.9), (23.3, -24.9),
            (23.3, 24.9), (19, 24.9), (17.4, 26.8), (17.4, 31.2),
            (-17.4, 31.2), (-17.4, 26.8), (-19, 24.9), (-19, -24.9), (-17.4, -26.8), (-17.4, -31.2)]
    m.prism(core, 8.4, 31, VOID, cap=ROOF)
    m.cap([(18.5, -32.4), (18.5, -27.2), (19.5, -26), (24.5, -26), (24.5, 26), (19.5, 26),
           (18.5, 27.2), (18.5, 32.4), (-18.5, 32.4), (-18.5, -32.4)][::-1], 8.4, SHADE)
    m.prism(rectangle(11.65, 0, 23.3, 45.8), 31, 35.5, VOID, cap=False)
    m.prism(rectangle(0, 0, 27.8, 62.4), 31, 33.1, VOID, cap=False)

    east = m.wall((24.5, -26), (24.5, 26))
    south = m.wall((-18.5, -32.4), (18.5, -32.4))
    north = m.wall((18.5, 32.4), (-18.5, 32.4))
    for k in range(4, 13):
        z = .47+RAMP*k-SPAN/2
        a = 12.25 if k == 12 else 0          # the southern bay is a double-height opening
        ribbon(m, east, a, 52, z-.0371*(a-26), z-.0371*26, SPAN, 0, -.3)
        z = -1.02+RAMP*k-SPAN/2
        ribbon(m, south, 0, 37, z+.72, z-.72, SPAN, 0, -.3)
        z = -.5+RAMP*k-SPAN/2
        ribbon(m, north, 0, 37, z, z, SPAN, 0, -.3)
    for face, low in ((east, 8.4), (south, 7.6), (north, 8.4)):
        face.box(face.length/2, low, face.length, .5, 11.2-low if face is east else 9.6-low+.35, CONCRETE, -.27)
    for face, half, rows, tops in ((east, 26, EAST_PIERS, 35.5), (south, 18.5, NORTH_PIERS, 33.1),
                                   (north, 18.5, NORTH_PIERS, 33.1)):
        for s in rows:
            face.box(half+s, 8.4, .78, 1.2, tops-8.4, CONCRETE, -.59)
        for j, z in enumerate((13.3, 18.6, 23.9, 29.1)):
            # A few dim fittings, deep within the parking bays.
            i = (j*3+int(half)) % (len(rows)-1)
            face.panel(half+(rows[i]+rows[i+1])/2+.8, z, 2.4, .18, warm("a28b62"), -1.02)

    # Blank corner stairs with one dark slot between their concrete panels.
    for sx in (-1, 1):
        for sy in (-1, 1):
            # Roof slabs close the end bays behind the top spandrels.
            m.box(sx*16.2, sy*29.3, 30.6, 4.2, 6, .5, ROOF)
            if sx > 0:
                m.box(21.2, sy*24.4, 30.6, 6.2, 2.4, .5, ROOF)
                m.box(22, sy*25.74, 7.4, 5, .52, 25.8, CONCRETE)
            m.box(sx*18.24, sy*29.8, 7.4, .52, 5.2, 25.8, CONCRETE)
            m.prism(rectangle(sx*18.3, sy*25.9, 1.9, 1.9), 0, 32.4, LOBBY, cap=ROOF)
            # Concrete shoulder and recessed window below each glass corner bay.
            shoulder = [(12, 21), (18.4, 21), (18.4, 26), (16.4, 29.2), (12, 29.2)]
            ring = [(sx*u, sy*v) for u, v in shoulder]
            if sx*sy < 0:
                ring = ring[::-1]
            m.prism(ring, 31, 38.6, CONCRETE, cap=False)
            m.prism(ring, 38.6, BASE, LOBBY, cap=False)


def ledges(m):
    # Bay side: white panel, long window, then the terrace at the foot of the piers.
    m.box(21, 0, 35.4, 7, 46.6, 3.6, CONCRETE)
    m.box(20.8, 0, 39, 6.2, 46, 2.5, LOBBY, top=False, bottom=False)
    m.box(21.1, 0, 41.5, 6.8, 46.6, .5, CONCRETE)
    m.box(24.35, 0, 42, .3, 46.6, .62, CONCRETE, bottom=False)
    face = m.wall((24.5, -23.3), (24.5, 23.3))
    for s in EAST_PIERS:
        face.box(23.3+s, 39, .78, .9, 2.5, CONCRETE, -.45)
    for i in (0, 3):
        face.panel(23.3+(EAST_PIERS[i]+EAST_PIERS[i+1])/2-1.6, 39.5, 2.2, 1.5, warm("a98d66"), -.52)
    for sy in (-1, 1):
        m.box(21.2, sy*23.1, 31, 6.6, .4, 11.6, CONCRETE)
        m.box(0, sy*31.2, 33, 28.6, 2.4, 4.7, CONCRETE)
        m.box(0, sy*32.3, 37.7, 28.6, .2, .35, CONCRETE, bottom=False)
        for sx in (-1, 1):
            m.box(sx*14.1, sy*30.7, 31, .4, 3.4, 6.7, CONCRETE)
        if m.detail:
            w = m.wall((-14.3*-sy, sy*32.35), (14.3*-sy, sy*32.35))
            for i in range(29):
                w.box(.3+i, 38, .06, .06, .85, STEEL, -.1)
            w.box(14.3, 38.85, 28.6, .09, .09, STEEL, -.1)
    if m.detail:
        for i in range(1, 25):
            if i % 5:
                face.panel(.4+i*1.83, 39, .1, 2.5, FRAME, -.5)
    m.box(-18.7, 0, 31, 3, 46.6, 7.6, CONCRETE, bottom=False)


def yard(m):
    """Service wing on the west, below the adjoining bank tower's roof."""
    outline = [(-19, 26), (-24.3, 26), (-24.3, 11.2), (-19, 11.2)]
    m.prism(outline, 0, 30, CONCRETE, cap=ROOF)
    m.prism([(-19, 11.2), (-27.9, 11.2), (-30.2, -1.8), (-32.2, -26), (-19, -26)], 0, 31.2, CONCRETE, cap=ROOF)
    m.box(-25.8, -25.76, 31.2, 12.6, .46, 2, CONCRETE, bottom=False)
    m.prism([(-19.6, 11.1), (-27.9, 11.1), (-30.1, -1.8), (-19.6, -1.8)], 31.2, 41.6, CONCRETE, cap=ROOF)
    m.box(-26.1, -16.5, 31.2, 2.8, 16, 3.8, STEEL, bottom=False)
    if m.detail:
        for y in (-21.5, -16.5, -11.5):
            m.column(-26.1, y, 35, 1.05, .35, SHADE, 12, cap=VOID)
        m.wall((-27.9, 11.1), (-30.1, -1.8)).panel(6.5, 37.2, 2, 1.7, VOID, .05)
        m.wall((-32.2, -26), (-19, -26)).panel(12.75, 1, .16, 30, SHADE, .04)


def street(m):
    """Glazed lobby behind an open colonnade."""
    lobby = rectangle(-.2, 0, 37.4, 54)
    m.prism(lobby, 0, 8.4, LOBBY, cap=False)
    walls = m.walls(lobby)
    for j, w in enumerate(walls):
        if j == 3:
            continue
        n = 14 if j == 1 else 10
        w.panel(w.length/2, 7.5, w.length, .9, SPANDREL, .05)
        for i in range(n):
            s = (i+.5)*w.length/n
            if (i*5+j*3) % 7 in (0, 3):
                w.panel(s, .5, w.length/n-.5, 3.6, warm("c9a673"), .05)
            if m.detail:
                w.panel(s-w.length/n/2+.08, 0, .15, 7.5, FRAME, .09)
        m.light(*w.xy(w.length/2, 2.4), 4.5, 9, "ffd9a0")
    for y in EAST_PIERS:
        m.box(23.7, y, 0, 1.3, .85, 8.45, CONCRETE, top=False, bottom=False)
    # The end piers lean out as they reach the pavement.
    for sy in (-1, 1):
        w = m.wall((-18.5*-sy, sy*31), (18.5*-sy, sy*31))
        for x in NORTH_PIERS:
            pier(m, w, 18.5+x, [(1.4, 0), (.55, 7), (.55, 8.45)], .9)


def build(m):
    street(m)
    garage(m)
    yard(m)
    ledges(m)
    offices(m)
    piers(m)
    crown(m)
