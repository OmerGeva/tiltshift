"""1818 N Street NW. Preserved town houses below a stepped brick office block.

Local x runs east and y north. N Street is the north side. The outline follows
the District roof survey. Storey heights and terrace depths are estimates.
"""
from math import cos, sin, tau
from art import rectangle, brick, ashlar, glass, warm, shingle, metal, standing_seam
from architecture import steps
from details import planter

PLACE = dict(
    name="1818 N Street",
    at=[-77.0429315, 38.9069878],
    angle=0,
    group="building",
    order=90,
    detail=62,
    replace=[[0, 0, 4, 4]],
    view=[-0.5, 3, 11, 19.25, 47, 143],
)

RED = brick("a9563f")
DEEP = brick("71382c")
STONE = ashlar("c39480")
DARK = glass("34444f")
SLATE = shingle("5d646c")
WHITE = "eceae2"
PAVER = "b7b1a8"
SEDUM = "7d7757"
FLOOR = 3.3
ROOF = FLOOR*8+.1

# Room colours for the few occupied bays. Everything else is dark glass.
ROOMS = (warm("6b6250"), warm("5f5a50"), warm("71654e"))


def pane(*key):
    """The same rooms are lit at both levels of detail."""
    n = 17
    for k in key:
        n = (n*31+int(k*7)+11) % 997
    return ROOMS[n % 3] if n % 6 == 0 else DARK


def group(w, s, z, widths, h, key, out=.06, gap=.24, bands=True):
    """Neighbouring office windows, joined by stone sill and lintel bands."""
    total = sum(widths)+gap*(len(widths)-1)
    x = s-total/2
    for i, width in enumerate(widths):
        w.panel(x+width/2, z, width, h, pane(key, z, i), out)
        x += width+gap
    if bands and w.model.detail:
        w.panel(s, z-.26, total+.3, .26, STONE, out)
        w.panel(s, z+h, total+.3, .26, STONE, out)


def parapet(m, a, b, z, h=.95, wide=.36):
    """Low brick wall with a stone coping, just inside the line a to b."""
    w = m.wall(a, b)
    w.box(w.length/2, z, w.length, wide, h, RED, -wide/2, top=STONE)
    if m.detail:
        w.panel(w.length/2, z+h-.27, w.length, .27, STONE, .03)


def gabled(m, x, front, back, z, eave, peak, width, wall, roof, lip=None):
    """A gable facing N Street. Its ridge runs back into the main roof."""
    l, r = x-width/2, x+width/2
    m.quad((r, front, z), (l, front, z), (l, front, eave), (r, front, eave), wall)
    m.tri((r, front, eave), (l, front, eave), (x, front, peak), wall)
    if eave > z:
        m.quad((l, front, z), (l, back, z), (l, back, eave), (l, front, eave), wall)
        m.quad((r, back, z), (r, front, z), (r, front, eave), (r, back, eave), wall)
    m.quad((l, front, eave), (l, back, eave), (x, back, peak), (x, front, peak), roof)
    m.quad((r, back, eave), (r, front, eave), (x, front, peak), (x, back, peak), roof)
    if lip and m.detail:
        m.rail([(l-.1, front+.05, eave), (x, front+.05, peak+.08), (r+.1, front+.05, eave)],
               .13, lip, 4)


def terrace_gable(m, x, y, z, width=3.7, windows=True):
    """Dormer-like block that interrupts a terrace parapet."""
    m.box(x, y+.05, z-FLOOR+.02, width, 1.1, FLOOR+1.23, RED, bottom=False)
    gabled(m, x, y+.6, y-.5, z+1.25, z+1.25, z+2.3, width+.2, STONE, STONE)
    m.quad((x+width/2-.1, y-.5, z+1.25), (x+.0, y-.5, z+2.3), (x-width/2+.1, y-.5, z+1.25),
           (x, y-.5, z+1.25), STONE)
    w = m.wall((x+width/2, y+.6), (x-width/2, y+.6))
    w.panel(width/2, z+.62, width*.66, .3, "3b3431", .04)
    if windows:
        group(w, width/2, z-FLOOR+1.02, (1.2, 1.2), 1.75, x+90, gap=.18)
    if m.detail:
        w.panel(width/2, z+.95, width, .24, STONE, .04)


def pediment(m, a, b, z, rise, deep=.5):
    """Freestanding triangular parapet, brick within a stone frame."""
    w = m.wall(a, b)
    n = w.length
    for d, flip in ((0, False), (-deep, True)):
        p = [w.pt(0, z, d), w.pt(n, z, d), w.pt(n/2, z+rise, d)]
        m.tri(*(p[::-1] if flip else p), STONE)
    for s, t in ((n, n/2), (n/2, 0)):
        h, k = (z, z+rise) if s == n else (z+rise, z)
        m.quad(w.pt(s, h), w.pt(s, h, -deep), w.pt(t, k, -deep), w.pt(t, k), STONE)
    m.tri(w.pt(n*.13, z+.12, .04), w.pt(n*.87, z+.12, .04), w.pt(n/2, z+rise*.8, .04), RED)
    if m.detail:
        # The smaller chevron nested over the centre windows.
        for i in (-1, 1):
            m.beam(w.pt(n/2+i*n*.24, z+.06, .06), w.pt(n/2, z+rise*.45, .06), .11, STONE, 4)


def end_bay(m, a, b, low, start, pier, centre, side, middle, first):
    """Street-facing end with two deep slots beside a central window bay.

    The core wall sits .8 m behind the line a to b. Piers stand on that line.
    """
    w = m.wall(a, b)
    n = w.length
    top = ROOF+.6
    if start > low:
        w.box(n/2, low, n, .8, start-low, RED, -.4)
    for s, width in ((pier/2, pier), (n/2, centre), (n-pier/2, pier)):
        w.box(s, start, width, .8, top-1.6-start, RED, -.4)
    w.box(n/2, top-1.6, n, .8, 1.6, RED, -.4, top=STONE)
    for s in (pier+(n/2-centre/2-pier)/2, n-pier-(n/2-centre/2-pier)/2):
        w.panel(s, start, n/2-centre/2-pier, top-1.6-start, DEEP, -.77)
    for k in range(first, 8):
        z = k*FLOOR+.95
        group(w, pier/2, z, side, 1.9, 1+k)
        group(w, n/2, z, middle, 1.9, 2+k)
        group(w, n-pier/2, z, side, 1.9, 3+k)
    if m.detail:
        for s in (pier-.16, n-pier+.16):
            w.panel(s, start, .32, top-start-.3, STONE, .05)
        w.panel(n/2, start-.42, n, .42, STONE, .05)
        w.panel(n/2, top-.3, n, .3, STONE, .06)
    width = n*.62
    pediment(m, w.xy(n/2-width/2), w.xy(n/2+width/2), top, width*.23)


# ---------------------------------------------------------------- office block

def office(m):
    # Stepped decks. Each upper block overlaps only the roof below it.
    m.prism(rectangle(-3.8, 4.6, 33.8, 13.8), -2, FLOOR*5+.1, RED, PAVER)
    m.prism(rectangle(-1.15, 3.5, 28.5, 11.6), FLOOR*5+.1, FLOOR*6+.1, RED, PAVER)
    m.prism(rectangle(1.2, 1, 23.8, 6.6), FLOOR*6+.1, FLOOR*7+.1, RED, PAVER)
    m.prism([(-19.9, -15.3), (19.7, -15.3), (19.7, 10.8), (13.1, 10.8), (13.1, -.3),
             (2.4, -.3), (2.4, -2.3), (-19.9, -2.3)], -2, ROOF, RED, SEDUM)
    # Survey step on the alley: a low service range below the south wall.
    m.prism(rectangle(6.6, -17.4, 26.2, 4.2), -2, 6.9, RED, PAVER)

    # Terrace fronts. Window bands sit behind slotted parapets.
    a, b, c = FLOOR*5+.1, FLOOR*6+.1, FLOOR*7+.1
    parapet(m, (13.1, 11.5), (-20.7, 11.5), a)
    parapet(m, (-20.7, 11.1), (-20.7, -2.3), a)
    parapet(m, (13.1, 9.3), (-15.4, 9.3), b)
    parapet(m, (-15.4, 8.9), (-15.4, -2.3), b)
    parapet(m, (13.1, 4.3), (-10.7, 4.3), c)
    parapet(m, (-10.7, 3.9), (-10.7, -2.3), c)
    for y, west, z, count, gables in ((9.3, -15.4, a, 7, (-13.2, -1.6, 10.6)),
                                     (4.3, -10.7, b, 6, (-8.4, 5.4))):
        w = m.wall((13.1, y), (west, y))
        for i in range(count):
            s = w.length*(i+.5)/count
            group(w, s, z+1.02, (1.05, 1.05, 1.05), 1.75, 20+i, gap=.18)
            if m.detail:
                w.panel(s+w.length/count*.5-.9, z+FLOOR+.27, 1.7, .28, "3b3431", .05)
        for x in gables:
            terrace_gable(m, x, y, z+FLOOR)
    w = m.wall((13.1, 11.5), (-20.7, 11.5))
    if m.detail:
        for i in range(10):
            w.panel(w.length*(i+.5)/10, a+.2, 2.2, .28, "3b3431", .05)
    for x in (-17.5, 6.4):
        terrace_gable(m, x, 11.5, a, 3.3, False)
    for x, y, wall_z, n in ((-15.4, 9.3, a, 3), (-10.7, 4.3, b, 2)):
        w = m.wall((x, y), (x, -2.3))
        for i in range(n):
            group(w, w.length*(i+.5)/n, wall_z+1.02, (1.05, 1.05), 1.75, 40+i)
    # Upper fronts beside the lift house, with shallow projecting bays.
    for right, left, y, z, bays in ((-5.6, -20.7, -2.3, c, (-17.8, -12.6, -7.7)),
                                   (13.1, 2.4, -.3, c, (4.9, 10.2))):
        for x in bays:
            drop = 2 if x < -15.4 else 1 if x < -10.7 else 0
            m.box(x, y+.3, z-FLOOR*drop+.02, 3.1, .6, ROOF+.98-z+FLOOR*drop, RED,
                  top=STONE, bottom=False)
            w = m.wall((x+1.55, y+.6), (x-1.55, y+.6))
            for k in range(drop+1):
                group(w, 1.55, z+1-FLOOR*k, (.95, .95), 1.85, x+60+k)
            if m.detail:
                w.panel(1.55, ROOF+.72, 3.1, .28, STONE, .04)
        parapet(m, (right, y), (left, y), ROOF, .6)
    parapet(m, (13.1, 11.5), (13.1, -.3), ROOF, .6)
    # The inner side of the east wing overlooks one more terrace on each floor.
    w = m.wall((13.1, 11.5), (13.1, -.3))
    for k, places in ((5, (1.25,)), (6, (1.25, 4.8)), (7, (1.25, 4.8, 9.3))):
        for s in places:
            group(w, s, k*FLOOR+1.1, (.85, .85), 1.8, 170+k*2+s, gap=.18)
    parapet(m, (19.7, -15.3), (19.7, 11.1), ROOF, .6)
    parapet(m, (-20.7, -15.3), (19.35, -15.3), ROOF, .6)

    # Recessed bays at both ends give the block its street presence.
    end_bay(m, (-20.7, -2.3), (-20.7, -15.3), -2, FLOOR*3+.35, 3.6, 3.5,
            (.95, .95), (.85, 1.2, .85), 1)
    end_bay(m, (19.7, 11.6), (13.1, 11.6), 11.6, FLOOR*4+1, 1.75, 2.1,
            (1.05,), (.95, .95), 5)

    # East alley: triples, singles and pairs repeat over eight storeys.
    w = m.wall((19.7, -15.3), (19.7, 10.8))
    rhythm = (3, 1, 2, 1, 3, 1, 2, 1, 3)
    for k in range(8):
        for i, n in enumerate(rhythm):
            s = w.length*(i+.55)/len(rhythm)
            group(w, s, k*FLOOR+.95, (.72,)*n, 1.85, 80+i*3+k, gap=.17, bands=k > 5)
    # The survey offers no view of the alley wall. Its bays are an estimate.
    w = m.wall((-20.7, -15.3), (19.7, -15.3))
    for k in range(8):
        for i in range(10):
            s = w.length*(i+.5)/10
            if k > 1 or s < 13.5:
                group(w, s, k*FLOOR+.95, (.95, .95), 1.85, 130+i*5+k, bands=k > 5)
    for face in (w, m.wall((19.7, -15.3), (19.7, 10.8))):
        face.panel(face.length/2, FLOOR*6+.02, face.length, .3, STONE, .07)
    # Low service range: vehicle openings, tables and a parapet on its roof.
    low = m.wall((-6.5, -19.5), (19.7, -19.5))
    for s in (3.7, 9.2):
        low.panel(s, 0, 4.2, 3.5, "474748", .06)
    for i in range(6):
        group(low, 2.5+i*4.25, 4.35, (.95, .95), 1.6, 190+i)
    parapet(m, (-6.5, -19.5), (19.7, -19.5), 6.9)
    parapet(m, (-6.5, -15.3), (-6.5, -19.1), 6.9)
    parapet(m, (19.7, -19.1), (19.7, -15.3), 6.9)


def rooftop(m):
    """Gabled lift house, plant room and an open well with two cooling fans."""
    roof = "e9e9e4"
    x, front = -1.6, .2
    m.box(x, -3.4, FLOOR*7+.1, 7.8, 7.2, 5.4, RED, top=roof, bottom=False)
    w = m.wall((x+3.9, front), (x-3.9, front))
    pediment(m, w.xy(1.3), w.xy(6.5), 28.6, 1.4)
    gabled(m, x, front-.5, -7, 28.6, 28.6, 29.9, 5.2, RED, metal("cbd2d5"))
    for s, z, width, h in ((3.9, 28.1, 5.4, .45), (3.9, 26.9, 4.2, .35), (1.3, 23.3, .42, 5.2),
                          (6.5, 23.3, .42, 5.2), (2.4, 23.3, .3, 3.6), (5.4, 23.3, .3, 3.6)):
        w.panel(s, z, width, h, STONE, .06)
    w.panel(3.9, 24.1, 1.7, 1.7, pane(5, 9), .06)
    m.box(1.1, -10.5, ROOF, 13.2, 7, 2.4, brick("b7664c"), top=roof, bottom=False)
    # Screen walls leave the equipment visible from above.
    for px, py, sx, sy in ((10.8, -7.1, 6.2, .3), (10.8, -13.9, 6.2, .3), (13.8, -10.5, .3, 6.5)):
        m.box(px, py, ROOF, sx, sy, 2.4, RED, top=STONE, bottom=False)
    m.box(10.9, -10.5, ROOF, 4.1, 5, 1.7, metal("9fb0b9"), bottom=False)
    for py in (-11.8, -9.2):
        m.column(10.9, py, ROOF+1.7, 1.02, .4, metal("7c8a92"), 14 if m.detail else 8, cap="39444b")
        if m.detail:
            for i in range(4):
                a = tau*i/4+.4
                m.beam((10.9, py, ROOF+2.13), (10.9+.92*cos(a), py+.92*sin(a), ROOF+2.13),
                       .08, "b9c4c8", 4)
    for px, py, r in ((-11.2, -6.2, .6), (-13.4, -10.6, .45), (-7.6, -13.4, .65), (14.5, 4, .5)):
        m.column(px, py, ROOF, r, .7, WHITE, 9 if m.detail else 6)
    if m.detail:
        for px, py in ((-16.8, -7), (-13.6, -12.8), (-9.2, -7), (16.8, 3.4), (16.8, -9.6), (8.3, -3.4)):
            m.box(px, py, ROOF, .8, .8, .3, "cbb98e", bottom=False)
        # Pots and tables soften the occupied decks.
        for i, px in enumerate((-13, -9.4, -6.6, 2.1, 4.8, 8.2)):
            planter(m, px, 8.2, FLOOR*6+.1, .32, "6b625b", "5f8b4d")
        for px, py, z in ((-12, 6.3, FLOOR*6+.1), (10.3, 6.3, FLOOR*6+.1), (-7.8, 1.5, FLOOR*7+.1),
                          (7.2, 1.8, FLOOR*7+.1), (-1.2, -17.3, 6.9), (6, -17.3, 6.9), (11.2, -17.3, 6.9)):
            m.box(px, py, z+.7, 1.5, .9, .08, "4f86ae" if z > 19 and py > 5 else "55504a")
            m.column(px, py, z, .1, .7, "55504a", 5, cap=False)
            for s in (-1, 1):
                m.box(px+s*1.15, py, z, .5, .5, .5, "5e5b58", bottom=False)


# ----------------------------------------------------------- town house fronts

FRONT, RIDGE, BACK = 17.5, 14.7, 11.5
EAVE, PEAK, REAR = 11.9, 15.2, 13.6


def slope(z):
    """Distance north at which the front roof reaches a height."""
    return FRONT-(z-EAVE)*(FRONT-RIDGE)/(PEAK-EAVE)


def opening(w, s, z, width, h, key, frame, arch=False, mullions=1, out=.05):
    """Sash window: pale surround, dark room, slim bars."""
    draw = w.arch if arch and w.model.detail else w.panel
    extra = dict(n=6) if draw == w.arch else {}
    if w.model.detail:
        draw(s, z-.09, width+.22, h+.2, frame, out, **extra)
    draw(s, z, width, h, pane(key, s, z), out+.04, **extra)
    if w.model.detail:
        w.panel(s, z+h*.5, width, .07, frame, out+.06)
        for i in range(mullions):
            w.panel(s+width*((i+1)/(mullions+1)-.5), z, .07, h*(.86 if arch else 1), frame, out+.06)
        w.box(s, z-.2, width+.34, .2, .13, frame, out+.04)


def dormer(m, x, z, width, h, wall, frame, key, arch=True, rise=.75):
    front = 17.3
    gabled(m, x, front, slope(z+h+rise), z, z+h, z+h+rise, width, wall, SLATE, frame)
    w = m.wall((x+width/2, front), (x-width/2, front))
    opening(w, width/2, z+.3, width*.52, h-.35, key, frame, arch, 0)


def roof(m, west, east, y, cornice, trim, body, base=None):
    """Shared shell: party walls, slate front slope and seamed rear slope."""
    m.prism([(west, BACK), (east, BACK), (east, y), (west, y)], -2, cornice, body, cap=False)
    m.quad((east, y, cornice), (west, y, cornice), (west, RIDGE, PEAK), (east, RIDGE, PEAK), SLATE)
    m.quad((west, BACK, REAR), (east, BACK, REAR), (east, RIDGE, PEAK), (west, RIDGE, PEAK),
           standing_seam("a3a7a8"))
    w = m.wall((east, y), (west, y))
    w.box(w.length/2, cornice-.35, w.length, .42, .42, trim, .2)
    if m.detail:
        w.box(w.length/2, cornice-.72, w.length, .16, .2, trim, .08)
    if base:
        w.panel(w.length/2, 0, w.length, 1.45, base, .02)
    return w


def party(m, x, y, paint, cap, wide=.3):
    """Gable-shaped wall that rises above the roofs on a lot line."""
    line = [(y, -2), (y, EAVE+.25), (RIDGE, PEAK+.4), (BACK, REAR+.35), (BACK, -2)]
    l, r = x-wide/2, x+wide/2
    for side, order in ((l, 1), (r, -1)):
        for i in (1, 2, 3):
            tri = [line[0], line[i], line[i+1]]
            m.tri(*[(side, *p) for p in tri[::-1][::order]][::-1], paint)
    for (y1, z1), (y2, z2) in zip(line, line[1:]):
        m.quad((r, y1, z1), (l, y1, z1), (l, y2, z2), (r, y2, z2), cap if z1 > 0 and z2 > 0 else paint)


def canted(m, x, y, width, flat, deep, top, wall, trim, frame, floors, key):
    """Three-sided projecting bay with one sash on every face."""
    ring = [(x+width/2, y-.05), (x+flat/2, y+deep), (x-flat/2, y+deep), (x-width/2, y-.05)]
    m.prism(ring, -2, top, wall)
    for j, (a, b) in enumerate(zip(ring, ring[1:])):
        w = m.wall(a, b)
        w.box(w.length/2, top-.35, w.length+.12, .24, .4, trim, .05)
        for z, h in floors:
            opening(w, w.length/2, z, w.length*.62 if j == 1 else w.length*.48, h, key+j, frame, True, 0)
            if m.detail:
                w.panel(w.length/2, z-.42, w.length, .12, trim, .04)
        if m.detail:
            opening(w, w.length/2, .1, w.length*.45, .95, key+j, frame, False, 0)


def door(m, w, s, z, width, h, stone, leaf="2c2f33", rise=.8):
    """Dark entrance beneath a small triangular hood."""
    w.box(s, z, width+.7, .35, h+.3, stone, .1)
    w.panel(s, z, width, h, leaf, .3)
    w.panel(s, z+h-.75, width, .6, warm("b89a68"), .33)
    a, b, c = w.pt(s-width/2-.55, z+h+.3, .4), w.pt(s+width/2+.55, z+h+.3, .4), w.pt(s, z+h+.3+rise, .4)
    d, e, f = w.pt(s-width/2-.55, z+h+.3, 0), w.pt(s+width/2+.55, z+h+.3, 0), w.pt(s, z+h+.3+rise, 0)
    m.tri(a, b, c, stone)
    m.quad(d, a, c, f, stone)
    m.quad(b, e, f, c, stone)


def pale_pair(m):
    """1820 and 1822: two mirrored gables with bays of different heights."""
    wall, trim, frame = "c9cec7", "dde0d9", "f1f1ea"
    y = 17.7
    w = roof(m, -20.35, -5.95, y, EAVE, trim, wall)
    s = lambda x: -5.95-x
    tall = [(1.95, 2.55), (5.45, 2.4), (8.75, 2.25)]
    canted(m, -18.25, y, 4.1, 1.95, 1.35, 8.75, wall, trim, frame, tall[:2], 210)
    canted(m, -8.05, y, 4.1, 1.95, 1.35, EAVE+.15, wall, trim, frame, tall, 220)
    for x in (-19.45, -18.25, -17.05):
        opening(w, s(x), 9.05, .82, 2, 230, frame, True, 0)
    for x in (-14.75, -11.75):
        for z, h in tall[1:]:
            opening(w, s(x), z, 1.45, h, 240, frame, True)
        dormer(m, x+(.2 if x < -13 else -.2), EAVE, 1.6, 1.75, wall, trim, 250, True, 1)
    for x in (-14.2, -12.3):
        door(m, w, s(x), 1.5, 1.15, 2.95, trim, "28333a")
    steps(w, s(-13.25), 1.5, 3.3, 2.3, 1.5, "4b4a4a", count=7, base=-.6)
    if m.detail:
        for x in (-14.9, -11.6):
            m.rail([(x, y+.3, 2.45), (x, y+2.4, 1)], .04, "2d3032", 4)
            m.beam((x, y+2.4, -.2), (x, y+2.4, 1), .04, "2d3032", 4)
    for x in (-18.25, -8.05):
        gabled(m, x, y+.05, RIDGE, EAVE, EAVE+.65, 15.35, 4.3, wall, SLATE, trim)
        face = m.wall((x+2.15, y+.05), (x-2.15, y+.05))
        for d in (-.62, .62):
            opening(face, 2.15+d, 12.15, .78, 1.5, 260+x, frame, True, 0)
        m.beam((x, y, 15.3), (x, y, 16.2), .07, trim, 5, .02)


def terracotta(m):
    """1818: the office entrance, a round gable window and a square bay."""
    wall, trim, frame = "94503c", "a9634a", "efe6d3"
    y = 17.6
    w = roof(m, -5.95, 1.95, y, EAVE-.1, trim, wall)
    s = lambda x: 1.95-x
    m.prism([(-2.65, y-.05), (1.05, y-.05), (1.05, 18.45), (-2.65, 18.45)], -2, 8.35, wall, trim)
    bay = m.wall((1.05, 18.45), (-2.65, 18.45))
    bay.box(1.85, 7.65, 3.95, .32, .3, trim, .1)
    bay.box(1.85, 8.35, 3.7, .22, .7, trim, -.12)
    for z, h in ((1.45, 2.75), (5.05, 2.3)):
        opening(bay, 1.85, z, 2.25, h, 300, frame, True if z < 2 else False, 2)
    for x in (-1.6, 0):
        opening(w, s(x), 8.75, .95, 2.2, 310, frame, True)
    opening(w, s(-4.3), 5.2, 1.75, 2.3, 320, frame)
    opening(w, s(-4.3), 8.7, 1.75, 2.15, 330, frame)
    door(m, w, s(-4.3), 0, 2, 4.1, trim, "33302e", 1)
    if m.detail:
        w.panel(s(-4.3), 2.75, 1.9, 1.2, frame, .35)
        for i in range(5):
            for k in range(3):
                w.panel(s(-4.3)-.72+.36*i, 2.83+.36*k, .29, .29, warm("8c7750"), .37)
    m.light(-4.3, y+1.2, 3.1, 5, "ffc484")
    gabled(m, -.8, y+.1, RIDGE, EAVE-.1, EAVE+.55, 15, 4.1, wall, SLATE, "c18a5c")
    face = m.wall((1.25, y+.1), (-2.85, y+.1))
    ring = [face.pt(2.05+.5*cos(tau*i/12), 13+.5*sin(tau*i/12), .06) for i in range(12)]
    for i in range(12):
        m.tri(face.pt(2.05, 13, .06), ring[i], ring[(i+1) % 12], DARK)
    if m.detail:
        m.rail(ring, .07, trim, 4, True)
        for x in (-2.85, 1.25):
            m.box(x, y+.1, EAVE-.4, .42, .42, 1.5, trim)
    dormer(m, -4.4, EAVE, 1.35, 1.25, trim, "c08d63", 340, False, .55)


def cream(m):
    """1814: a broad stucco front with a bracketed cornice and low bow."""
    wall, trim, frame = "e4d3a8", "eee0bb", "4a4138"
    y = 18.2
    w = roof(m, 1.95, 13, y, EAVE-.2, trim, wall)
    s = lambda x: 13-x
    if m.detail:
        for i in range(19):
            w.box(.45+i*.565, 11, .22, .42, .3, trim, .2)
    bow = [(5.4, y-.05), (5.2, 18.75), (4.4, 19.1), (3.4, 19.1), (2.4, 18.7), (2.15, y-.05)]
    m.prism(bow, -2, 4.9, wall, trim)
    if m.detail:
        m.edge(bow, 4.85, .13, trim, 4)
    front = m.wall((4.4, 19.1), (3.4, 19.1))
    opening(front, .5, 1.6, .85, 2.4, 400, "f1e7cb", True, 0)
    for x in (3.95, 7.5, 11.05):
        for z, h in ((5.45, 2.15), (8.6, 1.95)):
            opening(w, s(x), z, 2.35, h, 410, frame, False, 3)
    opening(w, s(7.5), 1.5, 1.7, 2.8, 420, "f1e7cb", True, 1)
    door(m, w, s(11.05), .3, 1.4, 3.2, trim, "38302b", .6)
    w.box(w.length/2, 8.05, w.length, .14, .17, trim, .05)
    for x in (3.95, 7.5, 11.05):
        dormer(m, x, EAVE+.5, 1.6, 1.3, trim, trim, 430, True, .5)


def ochre(m):
    """1812: carved two-storey bay and a tall shaped dormer."""
    wall, base, frame = "a8875a", "6f5541", "e9ddc0"
    y = 17.6
    w = roof(m, 13, 19.65, y, EAVE, wall, wall)
    s = lambda x: 19.65-x
    w.panel(s(16.3), 0, 6.6, 4.9, base, .02)
    m.prism([(15.4, y-.05), (18.75, y-.05), (18.75, 18.7), (15.4, 18.7)], -2, 4.9, base, base)
    m.box(17.075, 18.12, 4.9, 3.35, 1.15, 3.7, wall, bottom=False)
    bay = m.wall((18.75, 18.7), (15.4, 18.7))
    bay.box(1.675, 8.1, 3.6, .34, .5, wall, .08)
    for d in (.86, 2.49):
        opening(bay, d, 1.5, 1.15, 2.4, 500, frame, True, 0)
        opening(bay, d, 5.75, 1.15, 2.15, 510, frame)
        if m.detail:
            bay.panel(d, 4.75, 1.3, .72, "7d6243", .06)
    for x in (17.95, 16.2, 14.2):
        opening(w, s(x), 8.85, .9, 2.15, 520, frame, True, 0)
    opening(w, s(14.2), 5.6, 1.35, 2.2, 530, frame)
    door(m, w, s(14.2), .5, 1.25, 3.3, base, "2c2826", .7)
    gabled(m, 17.05, y+.05, RIDGE, EAVE, 14.55, 15.45, 2.3, wall, SLATE, "c7a56f")
    face = m.wall((18.2, y+.05), (15.9, y+.05))
    for d in (.68, 1.62):
        opening(face, d, 12.2, .55, 1.15, 540, frame, False, 0)
    # Curved shoulders reduced to one sloping stone on each side.
    for k in (-1, 1):
        p = [(17.05+k*1.15, y+.05, EAVE), (17.05+k*2.05, y+.05, EAVE), (17.05+k*1.15, y+.05, 13.4)]
        m.tri(*(p if k < 0 else p[::-1]), "9a5136")
    if m.detail:
        face.panel(1.15, 13.65, 2.1, .16, "c7a56f", .05)
        face.panel(1.15, 14.45, 2.3, .14, "c7a56f", .05)
    dormer(m, 14.2, EAVE, 1.3, 1.15, wall, "c7a56f", 550, False, .6)


def build(m):
    office(m)
    rooftop(m)
    pale_pair(m)
    terracotta(m)
    cream(m)
    ochre(m)
    party(m, -20.5, 17.6, RED, "b8b3a9")
    party(m, -5.95, 17.6, WHITE, WHITE, .24)
    party(m, 1.95, 17.6, WHITE, WHITE, .24)
    party(m, 13, 17.6, WHITE, WHITE, .24)
    party(m, 19.55, 17.5, RED, STONE)
    # Skylights on the rear slopes above the terraces.
    if m.detail:
        def z(y):
            return REAR+(y-BACK)*(PEAK-REAR)/(RIDGE-BACK)+.07
        for x in (-4.4, -2, .4, 3.4, 5.4, 7.4, 9.4, 11.4, 14.6, 17.6):
            m.quad((x-.42, 12.4, z(12.4)), (x+.42, 12.4, z(12.4)),
                   (x+.42, 14, z(14)), (x-.42, 14, z(14)), glass("6d94a3"))
