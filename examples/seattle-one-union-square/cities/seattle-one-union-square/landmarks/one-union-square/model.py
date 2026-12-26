"""One Union Square, the white aluminum office tower on University Street, Seattle."""
from zlib import crc32

from art import glass, metal, rectangle, warm, window


W, C = 21.95, 20.0          # half width of the plan, start of each clipped corner
CORE, SHOULDER = 20.9, 19.3   # high central block between the four outer planes
OCTAGON = [(-C, -W), (C, -W), (W, -C), (W, C), (C, W), (-C, W), (-W, C), (-W, -C)]
FLOOR, SILL, PANE = 3.66, 8.1, 1.55
SLOT, BAND, SIDE = 127.05, 129.5, 134.3       # north and south planes
DECK, ROOF, COPING, TOP = 132.55, 138.7, 139.5, 140.1

PLACE = dict(name="One Union Square", at=[-122.332143410, 47.609726322],
             group="attraction", angle=31.64, view=[0, 0, 66, 17.6, 58, 36],
             detail=62, replace=[OCTAGON],
             lot=dict(ground=[-23, -23, 23, 23], surface="plaza"))

SKIN = metal("e3e6e6")
PALE = metal("eef0ee")
JOINT = metal("aeb7bb")
SEAM = "343d45"
GLASS = glass("34495b")
LOBBY = glass("3d4f5a")
COPPER = metal("c08a4d")
MEMBRANE = "d5d5cf"
STEEL = metal("a8aeaf")
DARK = "30363a"

# Three ribbons on every broad plane, split into square panes with slim ends.
RIBBONS = [(-13.0, 10.4, 6), (0, 13.0, 8), (13.0, 10.4, 6)]


def panes(centre, width, count):
    """Edges of the panes in one ribbon, the first and last at half width."""
    unit = width/(count+1)
    marks = [0, .5] + [i+1.5 for i in range(count)] + [count+1]
    return [centre-width/2+unit*t for t in marks]


def occupied(face, floor, bay):
    """A few occupied suites, two or three rooms long, with odd single rooms."""
    suite = crc32(f"suite {face}/{floor}/{(bay+floor) // 3}".encode()) % 100
    room = crc32(f"room {face}/{floor}/{bay}".encode()) % 100
    return (suite < 13 and room < 80) or room < 4


def ribbons(m, wall, face, floors):
    mid = wall.length/2
    for k in range(floors):
        z, bay = SILL+k*FLOOR, 0
        for centre, width, count in RIBBONS:
            wall.panel(mid+centre, z, width, PANE, GLASS, .07)
            marks = panes(centre, width, count)
            for a, b in zip(marks, marks[1:]):
                if occupied(face, k, bay):
                    tint = window("9ba19b") if (k+bay) % 5 == 0 else warm("a2967f")
                    wall.panel(mid+(a+b)/2, z+.06, b-a-.12, PANE-.12, tint, .13)
                bay += 1
            if m.detail:
                for s in marks[1:-1]:
                    wall.panel(mid+s, z, .17, PANE, SKIN, .18)


def lobby(m, wall, face):
    mid = wall.length/2
    for centre, width, count in RIBBONS:
        wall.panel(mid+centre, .5, width, 5.7, LOBBY, .07)
        # Separate lobby bays glow, leaving dark glass between them.
        for i in range(0, count, 3):
            s = mid+centre-width/2+width*(i+1)/(count+1)
            wall.panel(s, .7, .95, 3.1, warm("a89a80"), .13)
        if m.detail:
            fins = count*2 if face in (0, 2) else count
            for i in range(fins+1):
                wall.panel(mid+centre-width/2+width*i/fins, .5, .2, 5.7, SKIN, .2)


def clipped_corner(m, wall, low_end, face):
    """Windows step up the narrow diagonal, beside a dark shadow joint."""
    s = wall.length/2
    wall.panel(.17 if low_end else wall.length-.17, .2, .34, DECK-.3, SEAM, .05)
    for k in range(34):
        lit = (face*11+k*7+k*k) % 23 < 2
        wall.panel(s+(.15 if low_end else -.15), SILL+k*FLOOR, 1.75, PANE,
                   warm("a2967f") if lit else GLASS, .09)


def slotted_plane(m, wall):
    """The lower north and south planes, with a long copper-lined slot."""
    n = wall.length
    a, b = 1.8, n-1.8

    def face(s, z, e, top, tint, out=0):
        m.quad(wall.pt(s, z, out), wall.pt(e, z, out), wall.pt(e, top, out), wall.pt(s, top, out), tint)

    face(0, BAND, n, SIDE, SKIN)
    face(0, SLOT, a, BAND, SKIN)
    face(b, SLOT, n, BAND, SKIN)
    face(a, SLOT, b, BAND, COPPER, -.85)
    m.quad(wall.pt(a, SLOT), wall.pt(b, SLOT), wall.pt(b, SLOT, -.85), wall.pt(a, SLOT, -.85), JOINT)
    m.quad(wall.pt(a, BAND, -.85), wall.pt(b, BAND, -.85), wall.pt(b, BAND), wall.pt(a, BAND), COPPER)
    for s, flip in ((a, False), (b, True)):
        q = [wall.pt(s, SLOT), wall.pt(s, SLOT, -.85), wall.pt(s, BAND, -.85), wall.pt(s, BAND)]
        m.quad(*(q[::-1] if flip else q), COPPER)
    # Its free top stands in front of an open roof channel.
    m.box(*wall.xy(n/2, -.52), SIDE-1.75, n, 1.02, 1.75, SKIN, wall.angle, PALE, bottom=False)


def crown_plane(m, wall):
    """The taller east and west planes and their angular corner openings."""
    n, mid, depth = wall.length, wall.length/2, W-CORE
    sill, head = DECK+.03, 137.7

    def poly(points, tint, out=0):
        for i in range(1, len(points)-1):
            m.tri(*(wall.pt(mid+s, z, out) for s, z in (points[0], points[i], points[i+1])), tint)

    poly([(-mid, head), (mid, head), (mid, TOP), (-mid, TOP)], SKIN)
    poly([(-8.4, DECK), (8.4, DECK), (8.4, head), (-8.4, head)], SKIN)
    for side in (-1, 1):
        def part(points, tint, out=0):
            poly([(side*s, z) for s, z in points[::side]], tint, out)
        part([(18.4, DECK), (mid, DECK), (mid, head), (18.4, head)], SKIN)
        part([(8.4, DECK), (13.4, DECK), (13.4, 134.5), (8.4, head)], SKIN)
        opening = [(18.4, sill), (18.4, head), (8.4, head), (13.4, 134.5), (13.4, sill)]
        for (s, z), (t, y) in zip(opening, opening[1:]+opening[:1]):
            q = [wall.pt(mid+side*s, z), wall.pt(mid+side*t, y),
                 wall.pt(mid+side*t, y, -depth), wall.pt(mid+side*s, z, -depth)]
            m.quad(*(q[::-1] if side < 0 else q), JOINT if y == z == sill else COPPER)
        # The tip of the plane runs past the core as a thin fin.
        s = mid+side*mid
        t = mid+side*SHOULDER
        end = [wall.pt(s, DECK), wall.pt(s, DECK, -depth), wall.pt(s, TOP, -depth), wall.pt(s, TOP)]
        back = [wall.pt(s, DECK, -depth), wall.pt(t, DECK, -depth), wall.pt(t, TOP, -depth), wall.pt(s, TOP, -depth)]
        m.quad(*(end if side > 0 else end[::-1]), SKIN)
        m.quad(*(back if side > 0 else back[::-1]), SKIN)
    m.quad(wall.pt(n, ROOF, -depth), wall.pt(0, ROOF, -depth), wall.pt(0, TOP, -depth), wall.pt(n, TOP, -depth), SKIN)
    m.quad(wall.pt(0, TOP), wall.pt(n, TOP), wall.pt(n, TOP, -depth), wall.pt(0, TOP, -depth), PALE)


def roof(m):
    m.cap(OCTAGON, DECK, "a7a8a4")
    core = rectangle(0, 0, 2*CORE, 2*SHOULDER)
    well = rectangle(14.95, 0, 4.9, 12.8)
    m.sides(core, DECK, core, ROOF, SKIN)
    m.cap(core, ROOF, MEMBRANE, holes=[well[::-1]])
    for y in (-1, 1):
        m.box(0, y*18.8, ROOF, 2*CORE, 1, COPING-ROOF, SKIN, top=PALE, bottom=False)
    # Three cooling fans sit in a framed well.
    m.sides(well[::-1], 136.4, well[::-1], ROOF, DARK)
    m.cap(well, 136.4, DARK)
    for x in (12.3, 17.6):
        m.box(x, 0, ROOF, .4, 13.6, .7, STEEL, bottom=False)
    for y in (-6.6, 6.6):
        m.box(14.95, y, ROOF, 4.9, .4, .7, STEEL, bottom=False)
    for y in (-4.2, 0, 4.2):
        m.column(14.95, y, 136.4, 1.8, 2.2, STEEL, 16 if m.detail else 8, cap=DARK)
        if m.detail:
            for a in (0, 1.047, 2.094):
                m.box(14.95, y, 138.62, 3.2, .3, .08, STEEL, a, bottom=False)
            m.column(14.95, y, 138.62, .4, .2, STEEL, 8)
    # Stair and lift penthouse.
    m.box(6, 5.9, ROOF, 7.1, 7.1, 2.75, SKIN, top=PALE, bottom=False)
    # Window washing arm.
    arm = [(-4.4, 7.2, 142.45), (.2, 6.1, 142.45), (.2, 2.8, 142.45), (-1.4, 1, 142.45)]
    m.rail(arm, .23, STEEL, 4)
    for x, y, _ in (arm[0], arm[1], arm[3]):
        m.box(x, y, ROOF, .4, .4, 3.7, STEEL, bottom=False)
    if m.detail:
        for x, y, w, d, h in ((-6.8, 6.9, 2.8, 2.2, .4), (-6.6, -4, 1, 1.7, 1.6), (.4, -9.9, 2, 2, 1.1),
                              (-5.4, -9.7, 4, 1.2, .4), (7, -6.9, 2.3, 2.5, .4), (13.2, -9.4, 1, 1.5, 1.2)):
            m.box(x, y, ROOF, w, d, h, STEEL, bottom=False)
        for x, y, w, d in ((-19, 0, .5, 34), (-9, 11.5, 17, .25), (-12, -13, 14, .25)):
            m.box(x, y, ROOF, w, d, .15, JOINT, bottom=False)


def build(m):
    walls = m.walls(OCTAGON)
    for i, wall in enumerate(walls):
        broad, side = i % 2 == 0, i//2 % 2 == 1      # side: the taller east and west planes
        top = SLOT if broad and not side else DECK
        m.quad(wall.pt(0, -.4), wall.pt(wall.length, -.4), wall.pt(wall.length, top), wall.pt(0, top), SKIN)
        if broad:
            ribbons(m, wall, i//2, 34 if side else 32)
            lobby(m, wall, i//2)
            (crown_plane if side else slotted_plane)(m, wall)
            if m.detail:
                for s in (-7.15, 7.15):
                    wall.panel(wall.length/2+s, 7, .18, 119.4, JOINT, .09)
        else:
            clipped_corner(m, wall, i in (3, 7), i)
    roof(m)
    for i in (0, 2, 4, 6):
        x, y = walls[i].xy(walls[i].length/2, 1.1)
        m.light(x, y, 3.2, 9, "ffd9a0")
