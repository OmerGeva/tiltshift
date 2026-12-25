"""AKA White House, 1710 H Street NW. Banded limestone bays on a red brick front."""
from art import ashlar, brick, glass, metal, warm, washed
from details import shrub

PLACE = dict(
    name='AKA White House',
    at=[-77.040364, 38.8999357],
    angle=0,
    group='hotel',
    order=640,
    detail=62,
    replace=[[0, 0, 5, 5]],
    view=[0, 6, 16, 18.75, 42, 146],
)

# Survey party walls, drawn a few centimetres inside the neighbours.
W, E, N, S = -21.3, 20.8, 17.2, -17.5
FRONT = 16.3                    # brick plane behind the limestone bays
NOTCH_X, NOTCH_Y = -8.8, -13.0  # low service corner on the alley
BASE, STOREY, DECK, RIM = 7.3, 2.92, 33.6, 34.3
TOP = BASE + 8*STOREY           # underside of the eleventh floor
PENT, LIFT = 36.9, 40.1

LIME = ashlar("d9cfbb")
TRIM = "cfc5b2"
RED = brick("9c5948")
PALE = brick("d3cdbf")
GRAVEL = "b9aa90"
PAVER = "cdc3b0"
BRONZE = "4b4a46"
FRAME = "aeb5ab"
STEEL = metal("a9afae")
PANE = glass("5f8292")
PANE2 = glass("6b8d99")
ROOM = warm("61737a")
# West pair, middle pair, then the single pair east of the entrance recess.
BLOCKS = [(-19.55, -9.05), (-8.8, 1.7), (8.7, 20.1)]
ENTRY = (1.7, 8.7)


def occupied(floor, bay, face=0):
    """Scattered rooms, identical in both levels of detail."""
    return (floor*7 + bay*11 + face*5 + floor*bay*3) % 13 in (2, 7, 10)


def opening(m, w, s, z, width, height, on, out, cols=5, rows=3, tint=PANE):
    if on:
        w.panel(s, z, width, height, ROOM, out)
    elif m.detail:
        w.panel(s, z, width, height, tint, out)
    if not m.detail:
        return
    for i in range(cols+1):
        w.panel(s-width/2+width*i/cols, z, .09, height, FRAME, out+.05)
    for j in range(rows+1):
        w.panel(s, z+height*j/rows-.04, width, .08, FRAME, out+.07)


def ring_wall(m, plan, z, h, t, tint, cap):
    """Parapet strips centred just inside each edge."""
    for i, w in enumerate(m.walls(plan)):
        paint = tint[i] if isinstance(tint, list) else tint
        w.box(w.length/2, z, w.length, t, h, paint, -t/2, top=cap)


def front(m):
    """H Street, facing north. Positions run from west to east."""
    def wall(y):
        return m.wall((30, y), (-30, y))
    brickwork = wall(FRONT)
    # Red brick wraps the corners by one pier.
    m.box((W+E)/2, FRONT-.8, BASE, E-W, 1.6, DECK-BASE, RED, top=GRAVEL)
    k = 0
    for a, b in BLOCKS:
        mid, width = (a+b)/2, b-a
        # A dark core gives real shadow to the slots beside the windows.
        m.box(mid, (FRONT+16.85)/2, BASE, width-.3, 16.85-FRONT, TOP-BASE, BRONZE, top=False)
        face = wall(16.85)
        half = (width-.3)/2
        for j in range(9):
            z = BASE+j*STOREY
            h = 1.24 if j < 8 else .72
            m.box(mid, (FRONT+N)/2, z, width, N-FRONT, h, LIME, top=TRIM)
            if m.detail and j < 8:
                wall(N).panel(30-mid, z+.60, width, .08, "b9af9d", .03)
            if j == 8:
                continue
            lits = [occupied(j, k+n) for n in (0, 1)]
            if not m.detail:
                for n in (0, 1):
                    if not lits[n]:
                        c = mid+(n-.5)*(half+.25)
                        face.panel(30-c, z+1.24, half-.5, STOREY-1.24, PANE, .05)
            for n in (0, 1):
                c = mid+(n-.5)*(half+.25)
                opening(m, face, 30-c, z+1.24, half-.5, STOREY-1.24, lits[n], .05)
        # Eleventh floor, set back over the bays.
        for n in (0, 1):
            c = mid+(n-.5)*(half+.25)
            if not m.detail and not occupied(8, k+n):
                brickwork.panel(30-c, TOP+.75, half-1, 1.65, PANE, .05)
            opening(m, brickwork, 30-c, TOP+.75, half-1, 1.65, occupied(8, k+n), .05, 4)
        k += 2
    # Recessed entrance bay with railed balconies.
    mid = sum(ENTRY)/2
    for j in range(9):
        z = BASE+j*STOREY+(.9 if j < 8 else .75)
        on = occupied(j, 7, 2)
        if not m.detail and not on:
            brickwork.panel(30-mid, z, 4.6, 1.7, PANE2, .05)
        opening(m, brickwork, 30-mid, z, 4.6, 1.7, on, .05, 5, 3, PANE2)
        if j < 6:
            f = BASE+j*STOREY
            m.box(mid, FRONT+.4, f, 6.5, .8, .16, TRIM)
            if m.detail:
                for r in (.35, .6, .85, 1.1):
                    m.box(mid, FRONT+.76, f+r, 6.5, .05, .06, STEEL)
            else:
                m.box(mid, FRONT+.76, f+.45, 6.5, .05, .6, STEEL)
    # Pale stone courses crossing the brick piers and the crown.
    for z in (33.0, 33.45):
        brickwork.panel(30-(W+E)/2, z, E-W, .17, TRIM, .06)
    if m.detail:
        for j in range(1, 9):
            for z in (BASE+j*STOREY-.05, BASE+j*STOREY+.72):
                brickwork.panel(30-(W+BLOCKS[0][0])/2, z, BLOCKS[0][0]-W, .15, TRIM, .04)
                m.wall((W, FRONT), (W, FRONT-1.6)).panel(.8, z, 1.6, .15, TRIM, .03)
    # Stepped brick crown marks the entrance on the skyline.
    m.box(mid, FRONT-.3, DECK, 7.4, .7, 1.75, RED, top=TRIM)
    for side in (-1, 1):
        m.box(mid+side*3.9, FRONT-.3, DECK, .75, .85, 1.3, LIME, top=TRIM)


def street(m):
    """Two-storey stone base with deep openings, a glazed lobby and an awning."""
    cx = (W+E)/2
    m.box(cx, 15.0, -2.4, E-W, .8, BASE+2.4, BRONZE, top=False)
    glazing = m.wall((30, 15.4), (-30, 15.4))
    piers = [W+.55, -16.4, -11.9, -7.6, -2.9, 1.7, 8.7, 14.4, E-.55]
    for x in piers:
        m.box(x, 16.1, -2.4, 1.1, 1.4, BASE+2.4, LIME, top=False)
    m.box(cx, 16.1, 3.75, E-W, 1.36, .7, LIME, top=TRIM)
    m.box(cx, 16.15, 6.65, E-W, 1.44, BASE-6.65, LIME, top=TRIM)
    for i, (a, b) in enumerate(zip(piers, piers[1:])):
        c, width = (a+b)/2, b-a-1.1
        # The second bay leads to the drive and stays open and dark.
        if i not in (0, 1):
            glazing.panel(30-c, .3, width, 3.3,
                          warm("73695a") if i in (3, 5, 6) else PANE, .04)
            if m.detail:
                for f in (-.25, .25):
                    glazing.panel(30-c+f*width, .3, .1, 3.3, FRAME, .1)
                glazing.panel(30-c, 2.75, width, .1, FRAME, .12)
        glazing.panel(30-c, 4.6, width, 1.95, ROOM if i in (2, 6) else PANE2, .04)
        if m.detail:
            for f in (-.5, -.17, .17, .5):
                glazing.panel(30-c+f*width, 4.6, .09, 1.95, FRAME, .1)
            for r in (.3, .55, .8, 1.05):
                m.box(c, 16.72, 4.45+r, width, .05, .06, STEEL)
        else:
            m.box(c, 16.72, 4.85, width, .05, .5, STEEL)
    # Sloping entrance canopy, with plain dark blades in place of the banners.
    a, b = ENTRY[0]+.4, ENTRY[1]-.4
    m.quad((b, 16.8, 4.0), (a, 16.8, 4.0), (a, 19.5, 3.05), (b, 19.5, 3.05), "3b3d40")
    m.quad((a, 16.8, 3.92), (b, 16.8, 3.92), (b, 19.5, 2.97), (a, 19.5, 2.97), "55585a")
    m.box((a+b)/2, 19.5, 2.82, b-a, .08, .26, "303235")
    for x in piers[1:]:
        m.box(x, 17.35, 4.3, .09, .85, 2.5, "2f3236")
    if m.detail:
        for x in (a, b):
            m.beam((x, 19.4, 2.95), (x, 16.8, 4.0), .05, STEEL, 4)
        for x in (a-.1, b+.1):
            m.box(x, 18.3, 0, .8, .8, .7, "4a4a47")
            shrub(m, x, 18.3, .7, .5)


def sides(m, tower):
    """Pale brick and three-light windows on the party walls and the alley."""
    def rows(w, stations, floors, face, width=3.3):
        for j in floors:
            z = BASE+j*STOREY+.8
            for n, s in enumerate(stations):
                on = occupied(j, n, face)
                if not on and not m.detail:
                    w.panel(s, z, width, 1.75, PANE, .05)
                opening(m, w, s, z, width, 1.75, on, .05, 3, 2)
                if m.detail:
                    w.panel(s, z-.17, width+.2, .13, TRIM, .11)
    west, notch, inner, south, east = tower
    # The survey neighbours conceal lower openings on the two party walls.
    rows(m.wall(*west), [2.4], range(9), 3)
    rows(m.wall(*notch), [2.4, 6.3, 10.2], range(-1, 9), 4)
    rows(m.wall(*south), [2.8+4.85*i for i in range(6)], range(-1, 9), 5, 3.5)
    rows(m.wall(*east), [4+5.2*i for i in range(5)], range(7, 9), 6)


def roof(m, plan):
    ring_wall(m, plan, DECK, RIM-DECK, .35, [PALE]*4+[RED, PALE], TRIM)
    # Penthouse suites behind terraces on three sides.
    x0, x1, y0, y1 = -17.0, 16.1, -7.9, 12.2
    m.box((x0+x1)/2, (y0+y1)/2, DECK, x1-x0, y1-y0, PENT-DECK, "c9c0ae", top=GRAVEL)
    pent = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    ring_wall(m, pent, PENT, .22, .3, TRIM, TRIM)
    for i, w in enumerate(m.walls(pent)):
        n = round(w.length/4.6)
        for j in range(n):
            s = w.length*(j+.5)/n
            on = occupied(9, j, i+7)
            if not on and not m.detail:
                w.panel(s, DECK+.25, 3.1, 2.3, PANE, .05)
            opening(m, w, s, DECK+.25, 3.1, 2.3, on, .05, 3, 1)
    # Lift housing, pipework and the large chiller immediately south of it.
    m.box(-.4, 2.7, PENT, 9.2, 6.6, LIFT-PENT, "bdb3a0", top=GRAVEL)
    ring_wall(m, [(-5.0, -.6), (4.2, -.6), (4.2, 6.0), (-5.0, 6.0)], LIFT, .2, .3, TRIM, TRIM)
    m.box(.7, 2.6, LIFT, 1.2, 1.9, 1.2, "a5a4a4")
    m.box(-.4, -1.7, PENT, 2.1, 1.7, 1.9, "5c5d60")
    for x in (-5.2, 4.3):
        m.box(x, -2.3, PENT, 1.4, 1.4, 1.5, STEEL)
    m.box(-2.8, -1.7, PENT+.5, 2.9, .8, .4, "91604f")
    m.box(2.2, -1.7, PENT+.5, 2.9, .8, .4, "91604f")
    m.box(-.3, -4.5, PENT+.3, 6.0, 2.6, 2.1, "deded8")
    if m.detail:
        for i in range(3):
            for j in range(2):
                m.column(-2.2+1.15*i, -5.1+1.2*j, PENT+2.4, .46, .12, "77614c", 10)
        m.box(-6.9, -6.9, PENT, 1.7, .8, .5, "57585a")
    # Racks of small condensers. A strip keeps their mass in the far view.
    racks = [(-14.9, 10.3, 4, 5), (-3.8, 10.8, 4, 5), (7.9, 9.5, 4, 5),
             (-14.8, 3.9, 5, 4), (9.9, 2.4, 5, 4), (-14.6, -2.4, 5, 4), (8.4, -2.8, 4, 4)]
    for x, y, cols, lines in racks:
        for j in range(lines):
            v = y-1.08*j
            if m.detail:
                for i in range(cols):
                    m.box(x+1.18*i, v, PENT+.25, .62, .5, .85, "d9d8d1", bottom=False)
            else:
                m.box(x+.59*(cols-1), v, PENT+.25, 1.18*cols-.5, .5, .85, "c9c5b9", bottom=False)
    for x, y in ((-5.0, 8.0), (4.0, 7.8), (12.8, 4.9), (-5.0, -6.3), (4.6, -6.3)):
        m.column(x, y, PENT, .3, .8, "d7d6d0", 7, .4)
    # Paved terraces and the guest deck on the lower southern roof.
    top = DECK+.06
    m.box((W+E)/2, 13.35, DECK, E-W-3, 2.2, .06, PAVER, bottom=False)
    for x in (-18.7, 18.1):
        m.box(x, 3.0, DECK, 2.6, 18.4, .06, PAVER, bottom=False)
    m.box(0, -12.6, DECK, 13.5, 8.6, .06, PAVER, bottom=False)
    for x, y, w, d in ((-19.0, 4.6, 3.8, .12), (18.3, 3.4, 4.1, .12), (-19.0, -7.2, 3.8, .12)):
        m.box(x, y, DECK, w, d, 1.7, "dedbd2")
    # Open railing around the deck and along the parapets.
    rails = [[(-6.9, -8.1), (-6.9, -16.8), (6.9, -16.8), (6.9, -8.1)]]
    for path in rails:
        for h in (.55, 1.1):
            m.rail([(*p, DECK+h) for p in path], .05, STEEL, 4)
    if not m.detail:
        return
    for x in (-6.9, -3.45, 0, 3.45, 6.9):
        m.box(x, -16.8, DECK, .07, .07, 1.1, STEEL)
    for x in (-3.0, 2.8):
        for y in (-9.5, -12.0, -15.0):
            m.box(x, y, top, 1.0, 1.4, .45, "eeebe2", bottom=False)
            for side in (-1, 1):
                m.box(x+side*1.35, y, top, .8, 1.6, .65, "8a847b", bottom=False)
    for i in range(5):
        x = -5+2.5*i
        m.box(x, -16.2, top, .6, .6, .5, "5b5650", bottom=False)
        shrub(m, x, -16.2, top+.5, .4)
    for x, y in ((-10, 13.4), (-1, 13.4), (9.5, 13.4), (-18.8, 8.2), (-18.8, -2.5), (18.2, 7.5), (18.2, -1)):
        m.box(x, y, top, 1.5, .9, .7, "e9e6dd", bottom=False)
        for side in (-1, 1):
            m.box(x+side*1.25, y, top, .55, .7, .8, "77736c", bottom=False)


def build(m):
    y = FRONT-1.6
    plan = [(W, y), (W, NOTCH_Y), (NOTCH_X, NOTCH_Y), (NOTCH_X, S), (E, S), (E, y)]
    m.prism(plan, -2.6, DECK, PALE, GRAVEL)
    # The angled survey edge belongs to a single-storey service corner.
    m.prism([(W, -15.04), (-8.8, -17.5), (-8.8, NOTCH_Y), (W, NOTCH_Y)], -2.6, 4.6, PALE, GRAVEL)
    m.wall((W, -15.04), (-8.8, -17.5)).panel(6.4, -1.6, 7.0, 4.4, "5a5b59", .05)
    sides(m, list(zip(plan[:5], plan[1:5]+[plan[5]])))
    front(m)
    street(m)
    outline = [(W, NOTCH_Y), (NOTCH_X, NOTCH_Y), (NOTCH_X, S), (E, S), (E, FRONT), (W, FRONT)]
    roof(m, outline)
