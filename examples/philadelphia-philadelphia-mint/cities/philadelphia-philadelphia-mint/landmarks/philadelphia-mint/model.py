"""Philadelphia Mint, 1969, on the full block between 4th and 5th Streets.

Local X runs south along 5th Street and Y runs east, away from the entrance.
Zero height is the typical 5th Street sidewalk. The real block falls about
3 m from Race Street to Arch Street, and this base is flat.
"""
from art import glass, metal, pavers, rectangle, standing_seam, warm

# West front of the raised office volume, north and south ends of the block.
N, S, W, E = -94.4, 94.6, -48.4, 54.6
FN, FS, FW = -1.2, 77.9, -60.0
EAST, JOG = 59.4, 16.8
OUTLINE = [(N, W), (FN, W), (FN, FW), (FS, FW), (FS, W), (S, W),
           (S, EAST), (JOG, EAST), (JOG, E), (N, E)]
BODY = [(N, W), (S, W), (S, EAST), (JOG, EAST), (JOG, E), (N, E)]

PLACE = dict(
    name="Philadelphia Mint",
    at=[-75.14738678, 39.95339693],
    angle=-99.1,
    group="attraction",
    view=[30, -28, 7, 17.85, 60, 48],
    detail=110,
    replace=[OUTLINE],
    lot=dict(ground=[(N-1, W-1), (FN-1.2, W-1), (FN-1.2, -65.3), (S+1, -65.3),
                     (S+1, EAST+1), (JOG-1, EAST+1), (JOG-1, E+1), (N-1, E+1)],
             surface="plaza"),
)

GRANITE = "d2bda9"
PALE = "dccab7"
PANEL = "c3ad99"
JOINT = "927f70"
COPING = "b9a593"
PAVING = pavers("c5b5a2")
SOFFIT = "6d4c3d"
SCREEN = standing_seam("ded0c1")
ROOF = "aa9f8f"
SPINE_ROOF = "c9c1b1"
BOX_ROOF = "8f8577"
GLASS = glass("2c3a42")
DEEP = glass("1c262c")
LAMP = warm("a08f70")
FRAME = metal("3a3835")
DUCT = "c4bfb3"
WHITE = "d6d3ca"
POLE = metal("aaa79f")

TERRACE = .75
SOFFIT_Z, SILL, HEAD, TOP = 9.1, 10.15, 12.7, 15.2
ROOF_Z = 14.6
BAY = (FS-FN)/9


def inset(ring, d):
    """Offset a right-angled counterclockwise outline inward."""
    out, n = [], len(ring)
    for i, (x, y) in enumerate(ring):
        for (a, b), (c, e) in ((ring[i-1], (x, y)), ((x, y), ring[(i+1) % n])):
            if abs(c-a) > abs(e-b):
                dy = d if c > a else -d
            else:
                dx = -d if e > b else d
        out.append((x+dx, y+dy))
    return out


def parapet(m, ring, base, top, thick, face, rim):
    """Coping and inner face only. The outer face belongs to the wall."""
    inner = inset(ring, thick)
    m.cap(ring, top, rim, [inner[::-1]])
    m.sides(inner[::-1], base, inner[::-1], top, face)


def slab(m, profile, x0, x1, tint):
    """Extrude a Y,Z profile between two positions along the front."""
    for x in (x0, x1):
        m.faces.extend(faces_at(profile, x, tint))
    for (a, b), (c, d) in zip(profile, profile[1:]+profile[:1]):
        m.quad((x0, a, b), (x1, a, b), (x1, c, d), (x0, c, d), tint)


def faces_at(profile, x, tint):
    from art import Model
    flat = Model()
    flat.cap(profile, 0, tint)
    return [tuple((x, p[0], p[1]) for p in f[:3])+(f[3],) for f in flat.faces]


def fin(m, wall, s, z, head, depth):
    """A blade with an open back and top, both hidden in the wall."""
    out, back = .18, -depth
    a, b = s-.2, s+.2
    wall.panel(s, z, .4, head-z, PALE, out)
    m.quad(wall.pt(a, z, back), wall.pt(a, z, out), wall.pt(a, head, out), wall.pt(a, head, back), PALE)
    m.quad(wall.pt(b, z, out), wall.pt(b, z, back), wall.pt(b, head, back), wall.pt(b, head, out), PALE)
    if m.detail:
        m.quad(wall.pt(a, z, back), wall.pt(b, z, back), wall.pt(b, z, out), wall.pt(a, z, out), PALE)


def fin_row(m, wall, s0, s1, floor, head, lit, seed, depth, drop=.38, count=5):
    """Narrow windows held between deep stone fins."""
    step = (s1-s0)/count
    if not m.detail:
        wall.panel((s0+s1)/2, floor, s1-s0-.2, head-floor, GLASS, -depth+.05)
    for i in range(count):
        s = s0+step*(i+.5)
        on = (seed*7+i*5) % 23 in lit
        if m.detail or on:
            wall.panel(s, floor, step-.5, head-floor, LAMP if on else GLASS, -depth+.09)
        if m.detail:
            wall.panel(s, floor, step-.5, .09, FRAME, -depth+.12)
    for i in range(1, count) if not m.detail else range(count):
        fin(m, wall, s0+step*i, floor-drop, head, depth)


def front(m):
    """Nine bays of offices carried over the terrace on flared piers."""
    back = rectangle((FN+FS)/2, (FW+.85+W)/2, FS-FN-1.7, W-FW-.85)
    m.prism(back, SOFFIT_Z, HEAD, PANEL, cap=False)
    ring = [(FN, FW), (FS, FW), (FS, W), (FN, W)]
    m.cap(ring, SOFFIT_Z, SOFFIT)
    walls = [m.wall(ring[0], ring[1]), m.wall(ring[1], ring[2]), m.wall(ring[3], ring[0])]
    for w in walls:
        w.box(w.length/2, SOFFIT_Z, w.length, .85, SILL-SOFFIT_Z, GRANITE, -.425)
    face = walls[0]
    for i in range(10):
        a, b = max(0, i*BAY-.72), min(face.length, i*BAY+.72)
        face.box((a+b)/2, SILL, b-a, .85, HEAD-SILL, GRANITE, -.425)
    for i in range(9):
        fin_row(m, face, i*BAY+.72, (i+1)*BAY-.72, SILL, HEAD, (2, 6, 11, 17), i+1, .85)
    for j, w in enumerate(walls[1:]):
        # Four windows stand near the building, with a solid outer corner.
        a, b = (3.4, 9.7) if j == 0 else (w.length-9.7, w.length-3.4)
        for s, t in ((0, a), (b, w.length)):
            w.box((s+t)/2, SILL, t-s, .85, HEAD-SILL, GRANITE, -.425)
        fin_row(m, w, a, b, SILL, HEAD, (4,), 13+j, .85, count=4)

    # Pier with its curve reaching out to the edge of the office floor.
    pier = [(-54.2, TERRACE), (-57.7, TERRACE), (-57.7, 7.35), (-58.05, 8.12),
            (-58.75, 8.66), (-59.95, SOFFIT_Z), (-54.2, SOFFIT_Z)]
    if not m.detail:
        pier = [pier[0], pier[1], pier[2], pier[5], pier[6]]
    for i in range(10):
        x = FN+i*BAY
        end = i in (0, 9)
        shape = [(W, z) if y == -54.2 else (y, z) for y, z in pier] if end else pier
        a, b = (x, x+1.05) if i == 0 else (x-1.05, x) if i == 9 else (x-.62, x+.62)
        slab(m, shape, a, b, GRANITE)

    wall = m.wall((FN, -54.4), (FS, -54.4))
    for i in range(9):
        s = (i+.5)*BAY
        if i in (6, 7):
            continue
        wall.panel(s, TERRACE, BAY, SOFFIT_Z-TERRACE, PANEL, 0)
        for k in (-1, 1):
            on = (i*5+k) % 13 == 4
            wall.panel(s+k*1.9, 5.95, 3.25, 2.4, LAMP if on else GLASS, .08)
            if m.detail:
                wall.panel(s+k*1.9, 5.95, .1, 2.4, FRAME, .13)
        wall.box(s, 4.65, BAY-1.24, .75, 1.3, GRANITE, .375)
        wall.box(s, 5.95, .42, .55, SOFFIT_Z-5.95, GRANITE, .3)
        if m.detail:
            wall.box(s, 8.35, BAY-1.24, .35, .75, GRANITE, .175)
            for t in (-1.75, 0, 1.75):
                wall.panel(s+t, TERRACE, .06, 3.9, JOINT, .04)
            wall.panel(s-BAY/2+.8, TERRACE, .3, 3.9, DEEP, .05)

    # Two open bays above the steps lead to tall dark entrance glazing.
    a, b = FN+6*BAY, FN+8*BAY
    lobby = m.wall((a, -49.6), (b, -49.6))
    lobby.panel(BAY, TERRACE, 2*BAY, SOFFIT_Z-TERRACE, DEEP, 0)
    m.wall((a, -54.4), (a, -49.6)).panel(2.4, TERRACE, 4.8, SOFFIT_Z-TERRACE, PANEL, 0)
    m.wall((b, -49.6), (b, -54.4)).panel(2.4, TERRACE, 4.8, SOFFIT_Z-TERRACE, PANEL, 0)
    lobby.panel(BAY*.42, TERRACE, BAY*.72, SOFFIT_Z-TERRACE, PANEL, .08)
    for s in (BAY*1.12, BAY*1.46, BAY*1.8):
        lobby.panel(s, TERRACE+.15, 2.1, 2.35, LAMP, .07)
    if m.detail:
        for k in range(7):
            lobby.box(BAY*.84+k*BAY*.185, TERRACE, .12, .2, SOFFIT_Z-TERRACE, FRAME, .1)
        lobby.box(BAY*1.42, TERRACE+2.6, BAY*1.14, .2, .16, FRAME, .1)
    for i in range(0, 9, 2):
        m.light(FN+(i+.5)*BAY, -56.4, 3.2, 5.2, "ffd7a0")


def bay_wall(m, a, b, bays, finned=(), seed=0):
    """Recessed panels under a deep band, separated by plain stone piers."""
    w = m.wall(a, b)
    step = w.length/bays
    for i in range(bays+1):
        end = i in (0, bays)
        s = min(max(i*step, .7), w.length-.7)
        w.box(s, -.6, 1.4 if end else 1.05, .45, HEAD+.6, GRANITE, -.225)
    for i in range(bays):
        s0, s1 = i*step+.55, (i+1)*step-.55
        mid = (s0+s1)/2
        if i in finned:
            fin_row(m, w, s0, s1, 9.7, HEAD, (6,), seed+i, .45, drop=1.3)
        if m.detail:
            low = 8.2 if i in finned else HEAD
            for k in range(1, 5):
                w.panel(s0+(s1-s0)*k/5, .75, .07, low-.75, JOINT, -.41)
            for z in (4.7, 8.65):
                if z < low:
                    w.panel(mid, z, s1-s0, .09, JOINT, -.4)


def shell(m):
    # One continuous stone band and roof cover the main block and offices.
    core = inset(BODY, .45)
    m.sides(core, -.6, core, HEAD, PANEL)
    m.sides(OUTLINE, HEAD, OUTLINE, TOP, GRANITE)
    m.cap(OUTLINE, HEAD, GRANITE, [inset(OUTLINE, .9)[::-1]])
    parapet(m, OUTLINE, ROOF_Z, TOP, .55, GRANITE, COPING)
    m.cap(inset(OUTLINE, .55), ROOF_Z, ROOF)
    base = inset(BODY, .15)
    m.sides(base, -.6, base, .7, GRANITE)
    bay_wall(m, (N, W), (FN, W), 11, range(11), 20)
    bay_wall(m, (FS, W), (S, W), 2)
    bay_wall(m, (S, W), (S, EAST), 12, range(2, 8), 40)
    bay_wall(m, (S, EAST), (JOG, EAST), 9)
    bay_wall(m, (JOG, E), (N, E), 13)
    bay_wall(m, (N, E), (N, W), 12)
    if m.detail:
        # Panel joints in the band sit on the same module as the fins.
        for a, b in list(zip(OUTLINE, OUTLINE[1:]+OUTLINE[:1])):
            w = m.wall(a, b)
            n = max(1, round(w.length/4.4))
            for i in range(1, n):
                w.panel(w.length*i/n, HEAD+.05, .05, TOP-HEAD-.1, JOINT, .025)


def terrace(m):
    west, x0, x1 = -64.3, 52.0, 68.0
    for a, b, y in ((FN-.2, x0, west), (x0, x1, -62.2), (x1, S, west)):
        m.prism([(a, y), (b, y), (b, W+.4), (a, W+.4)], -.6, TERRACE, GRANITE, PAVING)
    for a, b in ((FN-.2, x0), (x1, S)):
        # The wall leans back below a flat stone rail.
        lower = [(a, west-.35), (b, west-.35), (b, west+.45), (a, west+.45)]
        upper = [(a, west-.05), (b, west-.05), (b, west+.45), (a, west+.45)]
        m.prism(lower, -.6, .8, GRANITE, cap=False)
        m.prism(lower, .8, 1.4, PALE, COPING, roof=upper)
    m.box(S-.25, (west+W)/2, -.6, .5, W-west, 2.0, GRANITE, top=COPING)
    for i in range(4 if m.detail else 2):
        h = TERRACE*(1-(i+1)/(5 if m.detail else 3))
        d = 2.1/(4 if m.detail else 2)
        m.box((x0+x1)/2, -62.2-d*(i+.5), -.3, x1-x0, d, h+.3, PALE)
    if m.detail:
        for x in (55.4, 64.6):
            m.beam((x, -64.2, 1.0), (x, -62.1, 1.7), .04, FRAME, 4)
            for y, z in ((-64.2, .1), (-62.1, .75)):
                m.beam((x, y, z), (x, y, z+.95), .04, FRAME, 4)
    for x, flag in ((x0-.4, True), (x1+.6, False)):
        m.column(x, -62.0, TERRACE, 1.0, .8, GRANITE, 8)
        m.beam((x, -62.0, 1.5), (x, -62.0, 19.7), .15, POLE, 6, .08)
        m.column(x, -62.0, 19.65, .16, .22, POLE, 6)
        if flag:
            for k in range(7 if m.detail else 3):
                h = 1.75/(7 if m.detail else 3)
                m.box(x+1.55, -62.0, 17.5+k*h, 2.9, .06, h, "ad3440" if k % 2 == 0 else "eeeae2")
            m.box(x+.72, -62.0, 18.28, 1.24, .1, .99, "2f416c")
        else:
            m.box(x+1.4, -62.0, 17.6, 2.6, .06, 1.6, "2c6a5c")


def upper_block(m, ring, base, roof, top, tint, cap, holes=()):
    m.sides(ring, base, ring, top, tint)
    parapet(m, ring, roof, top, .35, tint, COPING)
    m.cap(inset(ring, .35), roof, cap, [h[::-1] for h in holes])


def rooftop(m):
    y0, y1 = -33.9, 4.6
    spine = [(-85.9, y0), (85.0, y0), (85.0, y1), (-85.9, y1)]
    upper_block(m, spine, ROOF_Z, 17.5, 18.75, SCREEN, SPINE_ROOF)

    # The tall ribbed screen encloses a sunken cooling yard at its north end.
    pent = [(24.7, y0), (77.8, y0), (77.8, y1), (24.7, y1)]
    yard = [(26.0, -21.3), (34.0, -21.3), (34.0, 1.6), (26.0, 1.6)]
    upper_block(m, pent, 17.5, 24.3, 24.65, SCREEN, SPINE_ROOF, [yard])
    m.sides(yard[::-1], 17.55, yard[::-1], 24.3, SCREEN)
    m.cap(yard, 17.6, BOX_ROOF)
    for y, w, h, fans in ((-14.2, 8.0, 24.3, 3), (-2.6, 7.4, 23.6, 3)):
        m.box(30.0, y, 17.6, 4.2, w, h-17.6, DUCT, bottom=False)
        for k in range(fans):
            f = y+(k-(fans-1)/2)*w/fans
            m.column(30.0, f, h, 1.05, .22, FRAME, 14 if m.detail else 6)
    # Lift and flue shaft, the highest point of the building.
    m.box(38.8, 11.0, ROOF_Z, 9.8, 7.2, 27.1-ROOF_Z, SCREEN, top=BOX_ROOF, bottom=False)
    m.box(39.6, 6.0, ROOF_Z, 8.2, 2.8, 21.7-ROOF_Z, SCREEN, top=BOX_ROOF, bottom=False)
    # North mechanical room with four short flues.
    m.box(-76.8, 19.9, ROOF_Z, 18.0, 23.8, 5.1, GRANITE, top=BOX_ROOF, bottom=False)
    for i in range(4):
        m.column(-72.6, 12.2+i*4.4, 19.7, .4, 1.0, DUCT, 8 if m.detail else 5)
    m.box(-86.3, 5.2, ROOF_Z, 4.6, 5.0, 3.2, GRANITE, top=BOX_ROOF, bottom=False)
    m.box(26.4, 19.4, ROOF_Z, 37.0, 23.4, .7, COPING, top="b5aa99", bottom=False)
    m.box(81.2, -21.4, 17.5, 4.2, 10.4, 3.0, DUCT, bottom=False)
    m.box(12.8, 0, 17.5, 8.4, 3.2, 4.7, DUCT, bottom=False)
    m.box(14.2, -30.6, 17.5, 8.0, 5.0, 1.5, DUCT, bottom=False)

    # Three long air handlers feed the ducts above the eastern production bays.
    for x0, x1, branch in ((-73.8, -59.0, -60.4), (-51.4, -34.4, -36.4), (-25.4, -8.4, -11.4)):
        m.box((x0+x1)/2, 47.4, ROOF_Z+.35, x1-x0, 5.2, 4.25, WHITE, bottom=False)
        m.box(branch, 34.6, 15.5, 1.5, 19.4, 1.35, DUCT, bottom=False)
        m.box(branch+3.4, 25.6, 15.5, 6.8, 1.4, 1.2, DUCT, bottom=False)
        if m.detail:
            for k in range(1, 5):
                m.box(x0+(x1-x0)*k/5, 47.4, 19.2, .12, 5.2, .12, FRAME, bottom=False)
    m.box(-39.0, 40.0, 15.7, 68.0, 1.5, 1.35, DUCT, bottom=False)

    # Two lines of exhaust hoods along the production hall.
    for y, places in ((-24.8, (-80.5, -72, -64.5, -54.5, -46.5, -37.5, -29.5, -17.5, -5.5)),
                      (-6.6, (-72, -64, -54.5, -46, -38, -29.5))):
        for i, x in enumerate(places):
            h = 1.9 if i % 3 else 1.35
            m.box(x, y, 17.5, 1.8, 2.0, h, DUCT, bottom=False)
    if m.detail:
        for x, y, w, d, h in ((-62, -41, 1.4, 1.7, .9), (-35, -44, 2.0, 1.4, 1.1),
                              (22, -53, 1.6, 1.6, .8), (52, -46, 1.3, 2.0, .9),
                              (52.5, -18, 2.6, 3.4, .35), (52.5, -7.5, 2.6, 3.4, .35)):
            m.box(x, y, 24.3 if y > y0 else ROOF_Z, w, d, h, DUCT, bottom=False)


def build(m):
    shell(m)
    front(m)
    terrace(m)
    rooftop(m)
