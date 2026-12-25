"""40 Water Street, Congress Square. A granite bank block of 1906 to 1921 and
the tan Monks Building, under a folded glass addition with a copper soffit.

Heights below are survey elevations (NAVD88 metres). GROUND converts them to
the map's local zero at the middle of the block.
"""
from math import cos, sin, pi
from art import ashlar, metal, glass, warm, washed, along, edges
from details import doric

PLACE = dict(name="40 Water Street", at=[-71.0569152, 42.3578639], angle=0,
             group="building", view=[12, -10, 41, 18.65, 66, -45], detail=64,
             anchor=[2, 0, 74.5], replace=[[0, -2.5, 57, 41]])

GROUND = 4.56
BELT, INFILL, ROOF, CREST = 15.2, 25.8, 44.45, 45.2
TIP, APEX = 48.3, 52.5          # soffit at the folds and at the southeast corner
DECK, PEAK = 70.1, 72.0         # terrace, and the raised southeast parapet
SCREEN, UPPER, PLANT = 75.7, 74.1, 77.75
STOREY = 3.5

GRANITE = ashlar("c3c1b8")
TRIM = "d0cdc3"
TAN = ashlar("c4ab88")
TAN_TRIM = "d6c3a3"
PARTY = "a99c8c"
COPPER = "6cab93"
COPPER_LIGHT = "85bfa7"
BRONZE = "54423a"
SASH = "4c413b"
PANE = glass("4d6470")
ROOM = warm("65717a")
SHOP = glass("405560")
SKIN = glass("7ba5bd")
SKIN_LIT = warm("6b93aa")
LINE = "47606f"
FIN = "9db6c2"
SOFFIT = washed("c9793a")
SOFFIT_DARK = washed("b2652c")
PAVING = "aeb0ac"
MEMBRANE = "d9dad4"
SCREEN_PAINT = "a3b3bc"
PLANT_PAINT = "d3d7d6"
LEAF = "6f8a55"

# Wall plane of the stone block, counterclockwise from the southwest chamfer.
SW0, SW1 = (-26.7, -20.6), (-24.3, -23.3)
C0, C1, C2, C3 = (-11.8, -23.15), (-11.7, -16.0), (15.7, -16.0), (15.8, -22.9)
SE0, SE1 = (28.1, -22.9), (30.0, -20.2)
JOIN = (24.55, 4.7)             # 40 Water meets the Monks Building
NE, MID = (20.5, 23.5), (1.2, 22.15)
NW0, NW1, NW = (-8.0, 21.5), (-10.7, 18.1), (-24.7, 19.3)
STONE = [SW0, SW1, C0, C1, C2, C3, SE0, SE1, JOIN, NE, MID, NW0, NW1, NW]

# Glass addition.
FOLD_S, TOP_SE, FOLD_E = (-12.6, -15.6), (30.1, -20.0), (22.8, 4.6)
SET_BACK = (17.6, -12.2)
SKIN_NE, SKIN_N, SKIN_NW = (20.6, 22.8), (0.7, 22.0), (-10.6, 18.9)
WEST_N, WEST_S, STEP, SKIN_SW = (-24.75, 19.2), (-22.95, -3.5), (-25.0, -3.6), (-25.9, -20.2)


def up(z):
    return z-GROUND


def occupied(row, bay, face, rate=4):
    """The same rooms are lit in both levels of detail."""
    return (row*7+bay*5+face*11+(row*bay+face) % 5) % 11 < rate


def sash(m, w, s, z, width, height, on):
    w.panel(s, up(z), width, height, ROOM if on else PANE, .07)
    if m.detail:
        w.panel(s, up(z)-.13, width+.36, height+.26, SASH, .04)
        w.box(s, up(z)-.31, width+.55, .22, .2, TRIM, .08)
        w.panel(s, up(z)+height*.5-.04, width, .09, SASH, .1)


def rows(m, w, spots, face, first=0, last=8, width=1.55, start=0, end=None):
    for row in range(first, last):
        z = BELT+row*STOREY+.95
        for j, s in enumerate(spots):
            sash(m, w, s, z, width, 2.12, occupied(row, j, face))


def spread(a, b, n):
    return [a+(b-a)*(j+.5)/n for j in range(n)]


def pairs(a, b, n, gap):
    return [s+d for s in spread(a, b, n) for d in (-gap/2, gap/2)]


def band(w, z, h, out, paint, a=0, b=None):
    b = w.length if b is None else b
    a, b = a-.4*out, b+.4*out     # close the angle at a chamfer
    if w.model.detail:
        w.box((a+b)/2, up(z), b-a, out+.25, h, paint, out/2-.125)
        return
    lo, hi = up(z), up(z)+h
    p, q, r, s = w.pt(a, lo, out), w.pt(b, lo, out), w.pt(b, hi, out), w.pt(a, hi, out)
    w.model.quad(p, q, r, s, paint)
    w.model.quad(s, r, w.pt(b, hi), w.pt(a, hi), paint)
    w.model.quad(q, p, w.pt(a, lo), w.pt(b, lo), paint)


def crown(m, w, a=0, b=None, copper=True):
    """Bracketed cornice. The bank block carries a green copper crest."""
    b = w.length if b is None else b
    stone = TRIM if copper else TAN_TRIM
    if m.detail:
        band(w, 43.35, .35, .3, stone, a, b)
    band(w, 43.95, .42, .82, stone, a, b)
    if m.detail:
        n = max(2, round((b-a)/1.15))
        for s in spread(a, b, n):
            w.box(s, up(43.64), .42, .6, .33, stone, .33)
    if not copper:
        band(w, 44.37, .3, .7, stone, a, b)
        return
    band(w, 44.37, .62, .72, COPPER, a, b)
    if m.detail:
        n = max(2, round((b-a)/1.75))
        for s in spread(a, b, n):
            w.arch(s, up(44.45), .78, 1.18, COPPER_LIGHT, .75, 6)
            # A back to each lobe, seen from the terrace.
            c = w.pt(s, up(45.24), .7)
            for k in range(6):
                p, q = (w.pt(s+.39*cos(pi*i/6), up(45.24)+.39*sin(pi*i/6), .7) for i in (k, k+1))
                m.tri(c, q, p, COPPER)


def bank_window(m, w, s, sill, width, face, j):
    """Tall ground floor bay with a bronze spandrel between two lights."""
    top, split = 13.55, sill+(13.55-sill)*.47
    on = occupied(3, j, face, 5)
    w.panel(s, up(sill), width, split-sill, warm("7a7b76") if on else SHOP, .07)
    w.panel(s, up(split+.75), width, top-split-.75, warm("7a7b76") if on and j % 2 else SHOP, .07)
    w.panel(s, up(split), width, .75, BRONZE, .12)
    if m.detail:
        w.panel(s, up(sill)-.14, width+.36, top-sill+.28, BRONZE, .04)
        for d in (-width/2, 0, width/2):
            w.panel(s+d, up(sill), .13, top-sill, BRONZE, .15)
        w.box(s, up(split+.72), width+.2, .24, .14, metal("725a4c"), .1)
        w.box(s, up(sill)-.38, width+.6, .3, .26, TRIM, .1)


def portal(m, w, s, base, trim=TRIM):
    """Stone door surround with a low pediment."""
    w.box(s, up(base)-1, 3.7, .7, 6.3, trim, .2)
    w.box(s, up(base)+5.3, 4.5, 1.0, .42, trim, .3)
    w.panel(s, up(base), 2.05, 3.9, metal("9a703a"), .6)
    w.panel(s, up(base)+3.98, 2.05, .85, warm("a08b68"), .6)
    if m.detail:
        a, b, c = (w.pt(s+d, up(base)+5.72+h, .75) for d, h in ((-2.2, 0), (2.2, 0), (0, .95)))
        m.tri(a, b, c, trim)
        a2, b2, c2 = (w.pt(s+d, up(base)+5.72+h, 0) for d, h in ((-2.2, 0), (2.2, 0), (0, .95)))
        m.quad(b, b2, c2, c, trim)
        m.quad(c, c2, a2, a, trim)
        w.panel(s, up(base), .09, 3.9, BRONZE, .63)
        m.light(*w.xy(s, 1.8), up(base)+3.4, 5, "ffc887")


def stone_block(m):
    """Granite walls start below grade, since Devonshire Street is 2.5 m higher."""
    for k, (a, b) in enumerate(edges(STONE)):
        paint, low, high = GRANITE, 1.2, ROOF
        if k == 3:
            low = INFILL
        elif k in (8, 9):
            paint = TAN
        elif k in (11, 12):
            paint = PARTY
        m.quad((*a, up(low)), (*b, up(low)), (*b, up(high)), (*a, up(high)), paint)
    m.cap(STONE, up(ROOF), PAVING)

    walls = m.walls(STONE)
    # South wings, chamfers and Devonshire Street.
    faces = [(0, [walls[0].length/2], [walls[0].length/2], 7.9),
             (1, spread(.5, walls[1].length-.3, 3), spread(.5, walls[1].length-.3, 3), 7.4),
             (5, spread(.3, walls[5].length-.5, 3), spread(.3, walls[5].length-.5, 3), 6.6),
             (6, [walls[6].length/2], [walls[6].length/2], 6.3),
             (7, spread(.8, walls[7].length-.4, 7), spread(.8, walls[7].length-.4, 7), 6.3),
             (13, spread(.6, walls[13].length-.8, 12), spread(.6, walls[13].length-.8, 12), 8.0)]
    for k, bays, ground, sill in faces:
        w = walls[k]
        rows(m, w, bays, k, width=1.9 if k in (0, 6) else 1.62)
        band(w, BELT-1.05, .3, .22, TRIM)
        band(w, BELT-.42, .5, .5, TRIM)
        band(w, BELT+6*STOREY-.02, .28, .26, TRIM)
        doors = {7: 5, 13: 5}
        for j, s in enumerate(ground):
            if j == doors.get(k):
                portal(m, w, s, 3.9 if k == 7 else 6.15)
            else:
                bank_window(m, w, s, sill, 2.15 if k in (0, 6) else 1.95, k, j)
        if m.detail:
            for z in (8.6, 10.1, 11.6, 13.0):
                # Rusticated courses in the piers beside the tall bays.
                marks = [0]+[q for s in ground for q in (s-1.3, s+1.3)]+[w.length]
                for a, b in zip(marks[::2], marks[1::2]):
                    if b-a > .3:
                        w.panel((a+b)/2, up(z), b-a, .09, "a3a198", .025)
        crown(m, w)
    # Court above the entrance.
    for k in (2, 4):
        w = walls[k]
        rows(m, w, spread(.7, w.length-.7, 2), k, 3, 8, 1.5)
        crown(m, w)
    rows(m, walls[3], pairs(.8, walls[3].length-.8, 5, 2.25), 3, 3, 8, 1.4)
    band(walls[3], BELT+6*STOREY, .22, .16, TRIM)
    crown(m, walls[3])
    monks(m, walls[8], walls[9])
    # Plain rear wall beside the new lane entrance.
    w = walls[10]
    rows(m, w, spread(.8, w.length-.6, 3), 10, 0, 8, 1.5)
    band(w, 44.1, .4, .25, TRIM)
    w.panel(w.length/2, up(4.4), w.length*.86, 6.4, glass("526e7a"), .1)
    if m.detail:
        for s in spread(.3, w.length-.3, 5):
            w.panel(s, up(4.4), .12, 6.4, LINE, .14)
        w.box(w.length/2, up(10.8), w.length*.9, 1.5, .25, LINE, .6)
        m.light(*w.xy(w.length/2, 1.8), up(7.6), 5, "ffd19a")
    band(walls[12], 44.1, .4, .3, TRIM)


def monks(m, congress, lane):
    """Tan Monks Building. Two top floors sit beneath a pilastered arcade."""
    for k, (w, bays) in enumerate(((congress, 5), (lane, 5))):
        centers = spread(.7, w.length-.7, bays)
        pitch = (w.length-1.4)/bays
        for row in range(6):
            for j, s in enumerate(centers):
                for i, d in enumerate((-.72, .72)):
                    sash(m, w, s+d, BELT+row*STOREY+.95, 1.12, 2.1,
                         occupied(row, j*2+i, 8+k))
        for j, s in enumerate(centers):
            on = occupied(6, j, 8+k)
            w.arch(s, up(36.9), 2.3, 5.75, ROOM if on else PANE, .07, 8 if m.detail else 4)
            w.panel(s, up(39.35), 2.3, .6, TAN_TRIM, .12)
            if m.detail:
                w.panel(s, up(36.9), .16, 5.6, TAN_TRIM, .13)
            w.panel(s, up(5.4), pitch*.72, 3.9, SHOP if j % 2 else warm("8a8272"), .07)
            w.panel(s, up(10.1), pitch*.72, 3.2, warm("7a7b76") if j == 3 else SHOP, .07)
            w.panel(s, up(9.3), pitch*.72, .8, BRONZE, .12)
            if m.detail:
                for d in (-.24, 0, .24):
                    w.panel(s+d*pitch*1.48, up(5.4), .1, 7.9, BRONZE, .14)
        for j in range(bays+1):
            s = min(w.length-.35, max(.35, .7+j*pitch))
            w.box(s, up(36.5), .66, .4, 6.8, TAN_TRIM, .12)
        band(w, BELT-1.05, .3, .22, TAN_TRIM)
        band(w, BELT-.42, .5, .5, TAN_TRIM)
        band(w, 36.05, .4, .4, TAN_TRIM)
        crown(m, w, copper=False)


def entrance(m):
    """Doric screen on Water Street and the lower floors infilled in the court."""
    ring = [(-11.8, -22.9), (15.8, -22.9), (15.7, -16), (-11.7, -16)]
    m.prism(ring, up(BELT), up(INFILL), GRANITE, cap=PAVING)
    wall = m.wall(ring[0], ring[1])
    n = wall.length
    for row in range(3):
        for j, s in enumerate(pairs(.7, n-.7, 6, 2.1)):
            h = 1.75 if row == 0 else 2.1
            sash(m, wall, s, BELT+row*STOREY+.95, 1.32, h, occupied(row, j, 14))
    band(wall, BELT+STOREY-.1, .2, .18, TRIM)
    band(wall, INFILL-.1, .5, .3, TRIM)
    # Entablature, dark recess and back wall.
    m.box(2, -23.0, up(13.35), 27.5, 2.0, 1.85, TRIM)
    m.box(2, -23.25, up(BELT)-.35, 27.5, 2.1, .38, TRIM)
    back = m.wall((-11.8, -20.9), (15.8, -20.9))
    back.panel(n/2, up(2), n, 11.4, "8f8c84", 0)
    m.box(2, -22.5, up(3), 27.5, 3.3, 2.7, "b7b4aa")
    bay = 25/5
    for j in range(5):
        s = n/2+(j-2)*bay
        if j == 2:
            continue
        back.panel(s, up(5.75), 3.7, 7.5, warm("857f72") if j in (0, 3) else SHOP, .08)
        back.panel(s, up(9.1), 3.7, .85, BRONZE, .14)
        if m.detail:
            for d in (-1.85, -.62, .62, 1.85):
                back.panel(s+d, up(5.75), .13, 7.5, BRONZE, .16)
    portal(m, m.wall((-11.8, -21.2), (15.8, -21.2)), n/2, 5.7)
    for j in range(6):
        x = 2+(j-2.5)*bay
        if not m.detail:
            m.column(x, -23.15, up(5.7), .82, 7.65, TRIM, 6, .68, cap=False)
        else:
            doric(m, x, -23.15, up(5.7), 7.65, .82, TRIM, TRIM)
            m.box(x, -23.15, up(3.4), 1.95, 1.75, 2.35, TRIM)
            if j < 5:
                m.light(x+bay/2, -22.1, up(12.2), 4.6, "ffc27e")
    if m.detail:
        for j in range(3):
            m.box(2, -24.25-.26*j, up(3), 4.0, .5, 2.4-.5*j, "c4c1b7")


def skin(m, a, b, low, high, face, lines=True):
    """One glass plane. Its foot and its parapet can both be raked."""
    m.quad((*a, up(low[0])), (*b, up(low[1])), (*b, up(high[1])), (*a, up(high[0])), SKIN)
    w = m.wall(a, b)
    n = w.length

    def rake(ends, s):
        return ends[0]+(ends[1]-ends[0])*s/n

    for z in (48.3, 52.5, 56.8, 61.0, 65.3, 69.7):
        # Clip each floor edge to the raked foot of the glass.
        t0, t1 = 0, n
        if z < max(low)-.01:
            if z <= min(low)+.01:
                continue
            cut = n*(z-low[0])/(low[1]-low[0])
            t0, t1 = (0, cut) if low[1] > low[0] else (cut, n)
        w.panel((t0+t1)/2, up(z), t1-t0, .32, LINE, .06)
    if m.detail and lines:
        count = max(1, round(n/1.6))
        for i in range(1, count):
            s = n*i/count
            z0, z1 = rake(low, s), rake(high, s)
            w.panel(s, up(z0), .12, z1-z0, FIN, .04)
    # Rooms two panes wide, on the same floors and mullions near and far.
    rooms = max(1, round(n/1.6)//2)
    for row, z in enumerate((44.7, 48.62, 52.82, 57.12, 61.32, 65.62)):
        for i in range(rooms):
            s, wide = n*(i+.5)/rooms, n/rooms
            if z < max(rake(low, s-wide/2), rake(low, s+wide/2)) or not occupied(row+2, i, face, 3):
                continue
            w.panel(s, up(z), wide-.1, 3.4, SKIN_LIT, .02)
    m.beam(w.pt(0, up(high[0])), w.pt(n, up(high[1])), .11, LINE, 4 if m.detail else 3)


def soffit(m):
    """Folded copper-colored underside, highest at Congress and Water."""
    inner = (*SET_BACK, up(TIP))
    a, b, c = (*FOLD_S, up(TIP)), (*TOP_SE, up(APEX)), (*FOLD_E, up(TIP))
    for start, end, flip in ((a, b, False), (c, b, True)):
        steps = 12 if m.detail else 1
        for i in range(steps):
            p, q = (along(start, end, t/steps) for t in (i, i+1))
            r, s = (along(start, inner, t/steps) for t in (i, i+1))
            paint = SOFFIT if i % 2 == 0 else SOFFIT_DARK
            if flip:
                m.quad(p, q, s, r, paint)
            else:
                m.quad(p, r, s, q, paint)
    for p, q in ((a, b), (b, c)):
        m.beam(p, q, .14, metal("a8662f"), 4)
    if m.detail:
        for x, y in ((20, -17.4), (8, -15.6), (22.5, -8)):
            m.light(x, y, up(46.4), 6.5, "ffb45f")


def addition(m):
    # Recessed first floor behind the southeast terrace.
    skin(m, FOLD_S, SET_BACK, (ROOF, ROOF), (TIP, TIP), 0)
    skin(m, SET_BACK, FOLD_E, (ROOF, ROOF), (TIP, TIP), 1)
    skin(m, FOLD_S, TOP_SE, (TIP, APEX), (DECK, PEAK), 2)
    skin(m, TOP_SE, FOLD_E, (APEX, TIP), (PEAK, DECK), 3)
    foot, top = (ROOF, ROOF), (DECK, DECK)
    for k, (a, b) in enumerate(((FOLD_E, SKIN_NE), (SKIN_NE, SKIN_N), (SKIN_N, SKIN_NW))):
        skin(m, a, b, foot, top, 4+k)
    skin(m, SKIN_NW, WEST_N, foot, (SCREEN, SCREEN), 7)
    skin(m, WEST_N, WEST_S, foot, (SCREEN, SCREEN), 8)
    skin(m, WEST_S, STEP, foot, top, 9)
    skin(m, STEP, SKIN_SW, foot, top, 10)
    skin(m, SKIN_SW, FOLD_S, foot, top, 11)
    soffit(m)


def rooftop(m):
    # White coping that climbs from both folds to the southeast corner.
    inner_s, inner_c, inner_e = (-12.0, -13.6), (26.9, -17.3), (20.9, 4.6)
    z = up(DECK)-.05
    m.quad((*FOLD_S, up(DECK)), (*TOP_SE, up(PEAK)), (*inner_c, z), (*inner_s, z), MEMBRANE)
    m.quad((*TOP_SE, up(PEAK)), (*FOLD_E, up(DECK)), (*inner_e, z), (*inner_c, z), MEMBRANE)
    m.cap([inner_s, inner_c, inner_e, FOLD_E, SKIN_NE, SKIN_N, SKIN_NW, (-11.2, -3.8), WEST_S,
           STEP, SKIN_SW, FOLD_S], z, PAVING)
    # Mechanical well, open at the top.
    well = [WEST_S, (-11.2, -3.8), SKIN_NW, WEST_N]
    m.cap(well, up(69.95), "8f9698")
    for a, b in edges(well):
        m.quad((*b, up(69.95)), (*a, up(69.95)), (*a, up(SCREEN)), (*b, up(SCREEN)), SCREEN_PAINT)
    m.wall(*well[:2]).panel(5.85, z, 11.7, SCREEN-DECK, SCREEN_PAINT, .03)
    # Upper pavilion.
    top = [(-11.2, -9.2), (20.9, -12.3), (16.1, 10.4), (16.8, 18.8), (-10.5, 18.8), (-11.2, -3.8)]
    for i, (a, b) in enumerate(edges(top)):
        if i in (0, 1, 2, 3, 5):
            m.quad((*a, z), (*b, z), (*b, up(SCREEN)), (*a, up(SCREEN)), SKIN if i < 3 else SCREEN_PAINT)
            w = m.wall(a, b)
            w.panel(w.length/2, up(74.0), w.length, SCREEN-74.0, SCREEN_PAINT, .05)
            if m.detail:
                for s in spread(0, w.length, max(1, round(w.length/1.6))):
                    w.panel(s, z, .09, SCREEN-DECK, FIN, .08)
        # Inside face of the parapet.
        m.quad((*b, up(UPPER)), (*a, up(UPPER)), (*a, up(SCREEN)), (*b, up(SCREEN)), "c9ced0")
    m.cap(top, up(UPPER), MEMBRANE)
    m.box(5.05, 3.0, up(UPPER), 19.1, 12.1, PLANT-UPPER, PLANT_PAINT, top=MEMBRANE)
    for x, y, wide, deep, high in ((-10.2, 2.75, 11.4, 5.4, 77.2), (-9.4, 11.5, 1.9, 12, 77.1),
                                   (-3.4, 12.4, 5, 5, 76.6), (10.6, -5.6, 7.0, 3.4, 77.0),
                                   (-2.6, 16.8, 11.6, 1.5, 77.1)):
        m.box(x, y, up(UPPER), wide, deep, high-UPPER, "c3c9ca")
    m.box(-18.8, 1.8, up(70), 5, 6.4, 5.0, "cdd1d0")
    for x in (-19.3, -14.8):
        for y in (14.4, 10.2):
            m.box(x, y, up(70), 4.0, 3.8, 4.3, "bfc5c5")
            m.column(x, y, up(74.3), 1.5, .75, metal("98a2a5"), 12 if m.detail else 8, cap="4d575b")
    if not m.detail:
        return
    for x, y in ((3, 1), (10.5, 1.2), (6.5, -.8), (9, 7), (-1.8, 6.5)):
        m.box(x, y, up(PLANT), 1.2, 1.2, .7, "aab1b2")
    # Terrace planters, tables and a glass guard inside the coping.
    for x, y, wide, deep in ((-22, -16, 4, 1), (-23.8, -8, .9, 5), (-14.8, -11, 1, 4.5),
                             (0, -11.9, 6, .9), (12, -13.2, 6, .9), (20.2, 16, .8, 6)):
        m.box(x, y, z, wide, deep, .55, "7d7f7b")
        m.box(x, y, z+.55, wide-.2, deep-.2, .4, LEAF)
    for x, y in ((-20.5, -11), (-18.4, -7.5), (-20.2, -6.6)):
        m.column(x, y, z, .6, .75, "d7d2c6", 8)
    for a, b in ((inner_s, inner_c), (inner_c, inner_e)):
        m.beam((*a, z+1.05), (*b, z+1.05), .035, metal("8fa3ad"), 3)
    # Lower terrace behind the copper crest.
    for x, y, wide, deep in ((18.5, -21.3, 3.6, .9), (24.6, -21.4, 3.6, .9), (-20, -21.6, 4.5, .9)):
        m.box(x, y, up(ROOF), wide, deep, .5, "7d7f7b")
        m.box(x, y, up(ROOF)+.5, wide-.2, deep-.2, .35, LEAF)
    for x in (-8, -2, 5, 11):
        m.box(x, -19.6, up(INFILL), 1.5, 1.3, .8, "a4aaaa")


def build(m):
    stone_block(m)
    entrance(m)
    addition(m)
    rooftop(m)
