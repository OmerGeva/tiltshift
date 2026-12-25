"""Los Angeles Stock Exchange Building, 618 South Spring Street, 1931.

Spring Street is on the negative Y side. A low granite front hides the former
trading hall, with a terra cotta office tower at the back. Extents and heights
follow the 2016 federal lidar, checked against 2023. Z is zero at the Spring Street sidewalk.
The carved reliefs and all lettering are deliberately left as blank panels.
"""
from art import ashlar, brick, glass, metal, rectangle, warm, washed

PLACE = dict(
    name="Los Angeles Stock Exchange Building",
    at=[-118.25113828, 34.04527067],
    angle=-127.6,
    group="attraction",
    view=[0, -4, 21, 18.75, 48, 86],
    detail=60,
    replace=[[[-12.1, -21.75], [12.1, -21.75], [12.1, 19.95], [-12.1, 22.4]]],
    lot=dict(ground=[[-12.4, -22.7], [12.4, -22.7], [12.4, 20.02], [-12.4, 22.53]], surface="plaza"),
)

GRANITE = ashlar("b4b4ae")
PALE = ashlar("c4c3bb")
SHADE = ashlar("9c9d99")
BASE = ashlar("8b8c89")
FLUTE = "93958f"
RELIEF = "a3a49f"
SLATE = "62666a"
TERRA = ashlar("ddd6c7")
LIGHT = ashlar("e9e3d5")
SPANDREL = "c9c0ae"
SLOT = "5f5c57"
ROOF = "a9a8a2"
GRAVEL = "94938e"
RUST = brick("8f7c6e")
STEEL = metal("9da2a3")
BRONZE = metal("6f5a3e")
FRAME = metal("4a4d4e")
PANE = glass("3d4a54")
LAMP = warm("6e675b")

HALF = 12.1                      # wall to wall between the neighbors
FRONT, CORE = -21.7, -21.0       # granite face and the recessed bays
WING = 8.75                      # half width of the raised center
HALL, TOWER, STEP = -13.6, 4.85, 15.7
REAR = [(HALF, 19.95), (-HALF, 22.4)]    # the alley cuts across at an angle
ROOF_FRONT, CAP = 17.05, 18.08
ROOF_HALL, ROOF_TOWER, ROOF_TOP = 22.5, 47.6, 52.85
PILASTERS = (-7.65, -2.6, 2.6, 7.65)
PIERS = (-7.85, -2.62, 2.62, 7.85)
STOREY = 3.7
TOP_SILL = 43.3


def parapet(m, ring, z, h, tint, t=.32):
    """A thin upstand around a roof, with a capped rim and an inner face."""
    cx = sum(p[0] for p in ring)/len(ring)
    cy = sum(p[1] for p in ring)/len(ring)
    inner = [(x-t*(1 if x > cx else -1), y-t*(1 if y > cy else -1)) for x, y in ring]
    n = len(ring)
    for i in range(n):
        a, b, c, d = ring[i], ring[(i+1) % n], inner[(i+1) % n], inner[i]
        m.quad((*a, z), (*b, z), (*b, z+h), (*a, z+h), tint)
        m.quad((*a, z+h), (*b, z+h), (*c, z+h), (*d, z+h), tint)
        m.quad((*c, z), (*d, z), (*d, z+h), (*c, z+h), tint)


def pane(m, w, s, z, width, h, lit, out=.05):
    w.panel(s, z, width, h, LAMP if lit else PANE, out)
    if m.detail:
        w.panel(s, z, .07, h, FRAME, out+.03)
        w.panel(s, z+h*.62, width, .07, FRAME, out+.035)
        w.box(s, z-.16, width+.2, .2, .14, LIGHT, .06)


def street_front(m):
    # Recessed plane, plinth and frieze leave three real bays between pilasters.
    m.prism([(-WING, CORE), (WING, CORE), (WING, HALL), (-WING, HALL)], -.5, ROOF_FRONT, GRANITE, cap=GRAVEL)
    m.box(0, (FRONT+CORE)/2, -.5, 2*WING, CORE-FRONT, 4.8, BASE, top=PALE, bottom=False)
    m.box(0, (FRONT+CORE)/2, 12.7, 2*WING, CORE-FRONT, CAP-12.7, GRANITE, top=PALE)
    parapet(m, [(-WING, CORE), (WING, CORE), (WING, HALL), (-WING, HALL)], ROOF_FRONT, CAP-ROOF_FRONT, PALE)
    face = m.wall((-WING, FRONT), (WING, FRONT))
    back = m.wall((-WING, CORE), (WING, CORE))
    c = WING
    for s in (-8.62, 8.62):
        face.box(c+s, 4.3, .26, .7, 8.4, GRANITE, -.35, top=False)
    for p in PILASTERS:
        face.box(c+p, 4.3, 1.7, .86, 7.65, PALE, -.27)
        face.box(c+p, 11.95, 1.78, .98, 1.55, SHADE, -.21)
        if m.detail:
            face.box(c+p, 13.5, 1.2, .3, .16, SHADE, .1)
            for i in range(7):
                face.panel(c+p-.66+i*.22, 4.45, .1, 7.4, FLUTE, .19)
            for i in range(5):       # plain ribs stand in for the carved capital
                face.box(c+p-.66+i*.33, 12.2, .17, .16, 1.05, PALE, .34)
    # A blank panel for each relief, over a plain wall with one tall slit.
    for p in (-5.12, 0, 5.12):
        back.panel(c+p, 10.2, 3.2, 2.45, RELIEF, .05)
        if m.detail:
            back.box(c+p, 9.95, 3.3, .34, .22, PALE, .12)
    for p in (-5.12, 5.12):
        back.panel(c+p, 5.95, .52, 3.5, PANE, .06)
        back.box(c+p, 4.3, 3.3, .5, .62, SHADE, .2)
    back.box(c, 9.02, 3.2, .16, .86, SLATE, .06)          # blank sign slab
    back.panel(c, 6.5, 3, 2.35, PALE, .05)               # blank dedication
    # Bronze doors in a projecting granite surround.
    for s in (-1.78, 1.78):
        face.box(c+s, -.3, .75, .56, 4.55, SHADE, .1)
    face.box(c, 4.25, 4.31, .6, 1.25, SHADE, .1)
    face.box(c, 5.5, 4.05, .5, .72, PALE, .05)
    face.panel(c, -.1, 2.81, 4.35, "2c2925", .02)
    for s in (-.7, .7):
        face.panel(c+s, 0, 1.3, 3.66, BRONZE, .06)
    if m.detail:
        for s in (-.7, .7):
            for j in range(5):
                face.panel(c+s, .22+j*.68, .96, .5, metal("866d4b"), .09)
        for s in (-1.6, 1.6):
            face.box(c+s, 0, .22, .1, 4.1, PALE, .4)
        for i in range(4):
            face.box(c-1.5+i*1, 4.72, .34, .1, .34, PALE, .42)
        for i in range(7):
            face.box(c-1.77+i*.59, 5.62, .36, .12, .46, SHADE, .33)
        for s in (-5.7, 5.7):
            face.box(c+s, .95, 6.1, .2, .17, PALE, .06)
            face.panel(c+s, 4.05, 6.1, .12, FLUTE, .03)
    # Frieze: a projecting block and a fringe above each regular interval.
    for i in range(11):
        s = c-8.35+i*1.67
        face.box(s, 15.0, .5, .34, .46, PALE, .14)
        if m.detail:
            face.box(s, 17.0, .52, .16, .62, SHADE, .07)
            face.box(s, 16.72, .28, .14, .3, SHADE, .06)
            if i < 10:
                for t in (.42, .83, 1.25):
                    face.box(s+t, 16.12, .17, .12, .26, SHADE, .05)
    face.box(c, 17.8, 2*WING+.16, .5, .32, PALE, -.12)
    if m.detail:
        face.panel(c, 16.44, 2*WING, .07, SHADE, .03)
    m.light(*face.xy(c, 1.5), 3.2, 6.2, "ffd49a")
    for p in (-5.12, 5.12):
        m.light(*face.xy(c+p, .7), 5.4, 5, "ffdcae")


def wings(m):
    """Lower shoulders that step and turn back to meet each neighbor."""
    for k in (-1, 1):
        ring = [(k*WING, -21.25), (k*10.15, -21.25), (k*10.85, -20.55), (k*HALF, -20.55),
                (k*HALF, HALL), (k*WING, HALL)]
        if k < 0:
            ring = ring[::-1]
        m.prism(ring, 4.3, 14.82, GRANITE, cap=GRAVEL)
        m.prism([(x*1.0, y-(.2 if y < -20 else 0)) for x, y in ring], -.5, 4.3, BASE, cap=PALE)
        front = [(k*WING, -21.25), (k*10.15, -21.25), (k*10.85, -20.55), (k*HALF, -20.55)]
        if k < 0:
            front = front[::-1]
        for a, b in zip(front, front[1:]):
            w = m.wall(a, b)
            w.box(w.length/2, 14.82, w.length, .34, .46, PALE, -.12)
            if m.detail:
                w.panel(w.length/2, 13.75, w.length, .13, SHADE, .03)
        w = m.wall((min(k*10.85, k*HALF), -20.55), (max(k*10.85, k*HALF), -20.55))
        w.panel(w.length/2, 6.4, .42, 4.1, PANE, .05)


def hall(m):
    m.prism(rectangle(0, (HALL+TOWER)/2, 2*HALF, TOWER-HALL), -.5, ROOF_HALL, SHADE, cap=ROOF)
    ring = [(-HALF, HALL), (HALF, HALL), (HALF, TOWER), (-HALF, TOWER)]
    parapet(m, ring, ROOF_HALL, .75, PALE)
    m.box(10.4, .6, ROOF_HALL, 1.7, 2.4, 1.55, STEEL, bottom=False)
    m.box(10.4, -7.2, ROOF_HALL, 1.5, 1.5, 2.05, STEEL, bottom=False)
    if m.detail:
        w = m.wall(*ring[:2])
        w.box(w.length/2, 21.9, w.length, .18, .18, PALE, .05)


def lit_room(face, bay, floor):
    return (face*7+bay*11+floor*5+bay*floor*3) % 23 < 3


def tower(m):
    body = [(-HALF, TOWER), (HALF, TOWER), (HALF, STEP), (-HALF, STEP)]
    top = [(-HALF, STEP), (HALF, STEP), *REAR]
    m.prism(body, -.5, ROOF_TOWER, TERRA, cap=ROOF)
    m.prism(top, -.5, ROOF_TOP, TERRA, cap=ROOF)
    parapet(m, body, ROOF_TOWER, .58, LIGHT)
    parapet(m, top, ROOF_TOP, .8, LIGHT)

    # Spring Street: three double bays between piers and a plain bay each side.
    w, c = m.wall(*body[:2]), HALF
    w.box(c, ROOF_HALL, 17.1, .3, 48.82-ROOF_HALL, TERRA, .15, top=LIGHT)
    for i, p in enumerate(PIERS):
        w.box(c+p, ROOF_HALL, 1.4, .5, 49.02-ROOF_HALL, LIGHT, .42)
    columns = [(-10.45, .05), (10.45, .05)] + [(b+t, .35) for b in (-5.23, 0, 5.23) for t in (-1.08, 1.08)]
    for i, (s, out) in enumerate(columns):
        for f in range(6):
            pane(m, w, c+s, TOP_SILL-f*STOREY, 1.2, 2.15, lit_room(0, i, f), out)
    if m.detail:
        for b in (-5.23, 0, 5.23):
            for f in range(6):
                w.panel(c+b, TOP_SILL-.1-f*STOREY, .62, 2.3, SPANDREL, .325)
            for t in (-1.5, -.5, .5, 1.5):
                w.panel(c+b+t, 46.35, .2, .95, SLOT, .33)
            w.box(c+b, 48.2, 3.7, .16, .4, SPANDREL, .36)
        for s in (-10.95, -9.95, 9.95, 10.95):
            w.panel(c+s, 46.1, .2, .85, SLOT, .04)

    # Party walls carry windows only above the neighbors. Rear windows face the alley.
    for j, (a, b) in enumerate((((HALF, TOWER), (HALF, STEP)), ((-HALF, STEP), (-HALF, TOWER)))):
        w = m.wall(a, b)
        for i in range(3):
            for f in range(5):
                pane(m, w, w.length*(i+.5)/3, TOP_SILL-f*STOREY, 1.2, 2.1, lit_room(1+j, i, f))
    w = m.wall(*REAR)
    for i in range(6):
        for f in range(13):
            pane(m, w, w.length*(i+.5)/6, 48.6-f*STOREY, 1.35, 2.1, lit_room(3, i, f))
    if m.detail:
        for z in (46.95, 51.5):
            w.box(w.length/2, z, w.length, .16, .2, LIGHT, .05)
    w = m.wall((-HALF, STEP), (HALF, STEP))
    for i in range(4):
        w.panel(3.9+i*5.45, 49.1, 1.3, 1.9, PANE, .05)


def penthouse(m):
    """The mechanical screen, open to a deck about a metre below its rim."""
    ring = rectangle(.05, 18.05, 13.3, 3.7)
    m.prism(ring, ROOF_TOP, 57.7, RUST, cap=GRAVEL)
    parapet(m, ring, 57.7, 1.05, RUST, .3)
    m.box(10.55, 15.05, ROOF_TOWER, 1.1, 1.1, 1.7, STEEL, bottom=False)
    if m.detail:
        for x in (-4.2, 0, 4.2):
            m.box(x, 18.05, 57.7, 1.7, 1.5, .7, STEEL, bottom=False)
        w = m.wall(ring[0], ring[1])
        for i in range(5):
            w.panel(w.length*(i+.5)/5, 54.5, 1.7, 2.2, metal("77706a"), .04)


def build(m):
    street_front(m)
    wings(m)
    hall(m)
    tower(m)
    penthouse(m)
