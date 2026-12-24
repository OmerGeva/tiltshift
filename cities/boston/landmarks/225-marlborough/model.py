"""225 Marlborough Street. A Back Bay row house of 1873-74 with a later attic.

Local axes follow the row: +x runs east along Marlborough, -y faces the street.
The survey joins this house to the rear wing of 11 Exeter, so only this strip
is clipped out of the map. The wing beside it stays in place.
"""
from art import brick, ashlar, shingle, metal, glass, warm, pavers, lit

W = 2.82          # half the frontage, from the survey outline
FRONT, REAR = -10.62, 10.61
EAVE, ROOF, BACK = 13.55, 19.5, 18.4
SETBACK = 1.15    # mansard run, estimated
BAY = [(-1.87, FRONT), (-1.19, -11.45), (.58, -11.42), (1.27, FRONT)]

PLACE = dict(name="225 Marlborough Street", group="building",
             at=[-71.0813989, 42.352382], angle=20.7,
             view=[0, -7, 9.5, 19.95, 58, -24], detail=70, anchor=[0, -4, 21.6],
             buildingCut=[[(-2.86, -10.8), (-1.19, -11.6), (.58, -11.57), (2.84, -10.72),
                           (2.72, 10.72), (-2.80, 10.72)]])

BRICK = brick("ad5b49")
SIDE = brick("965648")
STONE = ashlar("e6dcc6")
SLATE = shingle("7b7f86")
IRON = "2b3036"
TIMBER = "343a41"
COPPER = metal("7f7a74")
TAR = "62666b"
DECK = pavers("bcb3a4")
OAK = "a3602f"
PANE = glass("3f4d5a")
ROOM = warm("ffd08a")
SASH = "20262c"


def slope(z):
    """Street-side y on the mansard at height z."""
    return FRONT+.12+SETBACK*(z-EAVE)/(ROOF-EAVE)


def segment(w, s, z, width, h, rise, tint, out):
    """Flat opening with a shallow curved head."""
    n = 6 if w.model.detail else 2
    w.panel(s, z, width, h-rise, tint, out)
    base = z+h-rise
    top = [(s+width*(.5-i/n), base+rise*(1-(2*i/n-1)**2)) for i in range(n+1)]
    for (a, b), (c, d) in zip(top, top[1:]):
        if n == 2:
            w.model.tri(w.pt(s, base, out), w.pt(a, b, out), w.pt(c, d, out), tint)
        else:
            w.model.quad(w.pt(c, base, out), w.pt(a, base, out),
                         w.pt(a, b, out), w.pt(c, d, out), tint)


def opening(w, s, z, width, h, tint, frame, border=.24, rise=.28, out=.05):
    """Stone surround, sash and sill on a brick wall."""
    segment(w, s, z-.05, width+2*border, h+border+.05, rise, frame, out)
    w.panel(s, z, width, h-.06, tint, out+.04)
    if w.model.detail:
        w.box(s, z-.2, width+2*border+.12, .3, .17, frame, out)
        w.panel(s, z+h*.5, width, .075, SASH, out+.07)
        for q in (-1, 1):
            w.panel(s+q*(width/2-.03), z, .06, h-.06, SASH, out+.07)


def body(m):
    a, b = (-W, FRONT), (W, FRONT)
    c, d = (W, REAR), (-W, REAR)
    step = 7.0
    def face(p, q, z, top, tint):
        m.quad((*p, z), (*q, z), (*q, top), (*p, top), tint)
    face(a, b, 0, EAVE, BRICK)
    face(c, d, 0, BACK, SIDE)
    y = slope(ROOF)
    # Side walls stop at the slope. Party walls above are drawn separately.
    for x, s in ((W, 1), (-W, -1)):
        for y1, y2, z, top in ((FRONT, step, 0, EAVE), (y, step, EAVE, ROOF),
                               (step, REAR, 0, BACK)):
            p, q = ((x, y1), (x, y2))[::s]
            face(p, q, z, top, SIDE)
        p, q, r = ((x, slope(EAVE), EAVE), (x, y, EAVE), (x, y, ROOF))
        m.tri(*((p, q, r) if s > 0 else (p, r, q)), SIDE)
    m.quad((-W, slope(EAVE), EAVE), (W, slope(EAVE), EAVE), (W, y, ROOF), (-W, y, ROOF), SLATE)
    m.quad((-W, y, ROOF), (W, y, ROOF), (W, step, ROOF), (-W, step, ROOF), TAR)
    m.quad((-W, step, BACK), (W, step, BACK), (W, REAR, BACK), (-W, REAR, BACK), TAR)
    face((W, step), (-W, step), BACK, ROOF, SIDE)
    # Closed brick party wall to the east meets the taller rear wing next door.
    # It stops the clipped survey wing from showing an open side.
    m.box(W-.14, (FRONT-1.2)/2, EAVE, .30, -1.2-FRONT, 20.02-EAVE, SIDE, bottom=False)
    # Metal-clad fire wall follows the mansard on the west.
    x1, x2 = -W-.02, -W+.27
    e = .24
    low, high = slope(EAVE)-e, y-e
    p = [(low, EAVE), (high, ROOF+.3), (y+.8, ROOF+.3), (y+.8, EAVE)]
    for x, order in ((x2, 1), (x1, -1)):
        m.quad(*[(x, v, z) for v, z in p[::order]], COPPER)
    m.quad((x1, low, EAVE), (x2, low, EAVE), (x2, high, ROOF+.3), (x1, high, ROOF+.3), COPPER)
    m.quad((x1, high, ROOF+.3), (x2, high, ROOF+.3), (x2, y+.8, ROOF+.3), (x1, y+.8, ROOF+.3), COPPER)
    m.box(-W+.12, (y+.8+step)/2, ROOF, .26, step-y-.8, .32, SIDE, top=COPPER, bottom=False)
    m.box(W-.12, (step-1.2)/2, ROOF, .26, step+1.2, .32, SIDE, top=COPPER, bottom=False)


def street(m):
    w = m.wall((-W, FRONT), (W, FRONT))
    def at(x): return x+W
    # Entrance and the dining-room window beside it, both under curved stone heads.
    segment(w, at(-1.55), 1.15, 2.1, 3.25, .55, STONE, .07)
    segment(w, at(-1.55), 1.2, 1.5, 2.8, .36, OAK, .12)
    for q in (-1, 1):
        w.panel(at(-1.55+q*.36), 1.65, .36, 1.95, PANE, .16)
    if m.detail:
        w.panel(at(-1.55), 1.2, .05, 2.7, "6c3d20", .17)
        w.box(at(-1.55), 4.08, .27, .22, .4, STONE, .08)
        w.box(at(.0), 2.75, .16, .2, .36, IRON, .12)
        w.box(at(.0), 3.1, .24, .24, .3, lit("ffd597"), .16)
        m.light(0, FRONT-.4, 3.2, 2.6, "ffbf84")
    opening(w, at(1.72), 1.75, 1.08, 2.25, ROOM, STONE, .3, .4)
    # Stone course at the parlour floor.
    w.box(w.length/2, 4.55, w.length, .16, .72, STONE, .05)
    if m.detail:
        w.box(w.length/2, 5.27, w.length, .27, .11, STONE, .05)
        w.box(w.length/2, .62, w.length, .15, .2, STONE, .05)
    # Black timber oriel hangs from the brick on a tapering base.
    def grow(k): return [(-.3+(x+.3)*k, FRONT+(y-FRONT)*k) for x, y in BAY]
    small, wide = grow(.12), grow(1.09)
    for (p, q), (r, s) in zip(zip(small, small[1:]), zip(wide, wide[1:])):
        m.quad((*p, 4.15), (*q, 4.15), (*s, 5.02), (*r, 5.02), TIMBER)
    m.prism(wide, 5.02, 5.2, TIMBER)
    m.prism(BAY, 5.2, 8.72, TIMBER, cap=False)
    m.prism(grow(1.1), 8.72, 8.9, TIMBER, bottom=True)
    m.prism(grow(1.2), 8.9, 9.1, "4b4441", bottom=True)
    for i, (p, q) in enumerate(zip(BAY, BAY[1:])):
        v = m.wall(p, q)
        width = v.length*(.60 if i == 1 else .56)
        v.panel(v.length/2, 5.85, width, 2.35, PANE, .04)
        if m.detail:
            v.panel(v.length/2, 7.05, width, .08, IRON, .07)
            v.box(v.length/2, 5.68, v.length*.86, .12, .12, IRON, .03)
            for k in (.08, .92):
                v.panel(v.length*k, 5.4, .1, 3.1, "4a5159", .03)
    if m.detail:
        # Light iron cresting above the oriel.
        for (p, q) in zip(BAY, BAY[1:]):
            m.beam((*p, 9.42), (*q, 9.42), .025, IRON, 4)
            for t in (0, .33, .67):
                x, y = (u+(v-u)*t for u, v in zip(p, q))
                m.beam((x, y, 9.1), (x, y, 9.5), .022, IRON, 3)
    # Bedroom floor.
    for x, paint in ((-1.18, PANE), (.93, PANE)):
        opening(w, at(x), 9.72, 1.02, 2.1, paint, STONE, .27, .3)
    # Deep bracketed cornice.
    w.box(w.length/2, 12.42, w.length, .22, .72, TIMBER, .1)
    w.box(w.length/2, 13.14, w.length, .62, .24, TIMBER, .28)
    w.box(w.length/2, 13.38, w.length, .78, .17, COPPER, .36)
    if m.detail:
        for i in range(9):
            w.box(.32+i*.625, 12.72, .16, .34, .42, IRON, .3)
        m.beam((2.42, FRONT-.12, .3), (2.42, FRONT-.12, 12.6), .055, "5c4238", 5)


def mansard(m):
    for j, x in enumerate((-1.28, .86)):
        # Lower attic: projecting dormers with bracketed hoods.
        front = FRONT+.05
        back = slope(16.4)+.1
        depth = back-front
        m.box(x, (front+back)/2, 13.95, 1.36, depth, 2.3, TIMBER, bottom=False)
        m.box(x, (front+back)/2-.1, 16.25, 1.75, depth+.28, .2, IRON)
        v = m.wall((x-.6, front), (x+.6, front))
        v.panel(.6, 14.2, .86, 1.78, ROOM if j == 0 else PANE, .035)
        # Added attic storey: plain sash almost flush with the slate.
        front = slope(17.2)-.08
        back = slope(19.05)+.08
        m.box(x, (front+back)/2, 17.15, 1.08, back-front, 1.95, TIMBER, bottom=False)
        u = m.wall((x-.5, front), (x+.5, front))
        u.panel(.5, 17.3, .82, 1.64, PANE, .035)
        if m.detail:
            v.panel(.6, 15.05, .86, .07, IRON, .06)
            u.panel(.5, 18.08, .82, .07, IRON, .06)
            for q in (-1, 1):
                v.box(.6+q*.72, 15.55, .15, .3, .7, IRON, .04)
    m.box(0, slope(ROOF)+.02, ROOF-.1, 2*W-.35, .3, .22, COPPER, bottom=False)


def chimney(m, x, y, z, w, d, h, pots):
    m.box(x, y, z, w, d, h, SIDE, bottom=False)
    m.box(x, y, z+h, w+.16, d+.16, .16, "d8d2c7")
    if m.detail:
        for i in range(pots):
            t = (i+.5)/pots-.5
            px, py = (x, y+t*d) if d > w else (x+t*w, y)
            m.column(px, py, z+h+.16, .13, .4, "b5694f", 7, .1)


def roof(m):
    chimney(m, W-.46, -7.0, ROOF, .72, 2.1, 1.55, 3)
    chimney(m, -W+1.0, -5.2, ROOF, 1.75, .72, 1.2, 2)
    chimney(m, -W+.62, -3.85, ROOF, .72, 1.7, 1.2, 2)
    # Long private deck with a planted slot along the east side.
    m.box(.45, .95, ROOF, 4.3, 8.3, .16, DECK, bottom=False)
    if m.detail:
        m.box(1.35, .75, ROOF+.16, 1.05, 5.4, .38, "8d8375", top="4c5c41", bottom=False)
        for y in (-1.3, .1, 1.5, 2.7):
            m.ellipsoid(1.35, y, ROOF+.72, .42, .55, .4, "5b7a48", 7, 4)
        m.box(-.65, 1.8, ROOF+.16, .7, 1.8, .4, "ded6c8", bottom=False)
        rail = [(-1.55, -3.0), (2.5, -3.0), (2.5, 5.0), (-1.55, 5.0)]
        m.edge(rail, ROOF+1.12, .025, IRON, 4)
        for (x1, y1), (x2, y2) in zip(rail, rail[1:]+rail[:1]):
            n = 3 if abs(x2-x1) > 1 else 5
            for i in range(n):
                x, y = x1+(x2-x1)*i/n, y1+(y2-y1)*i/n
                m.beam((x, y, ROOF+.1), (x, y, ROOF+1.12), .025, IRON, 4)
    # Pale roof hatch, dark side well and equipment seen in the overhead views.
    m.box(.35, 5.85, ROOF, 2.5, 1.3, .85, "ddd9d0", bottom=False)
    m.box(-2.05, -1.0, ROOF, 1.0, 3.1, .10, "3f464c", bottom=False)
    m.box(-.35, 8.25, BACK, 1.9, 1.3, .55, "4a4f54", bottom=False)
    m.box(2.0, 8.0, BACK, .9, 1.5, .95, "d9dad6", bottom=False)
    for x, y, w, d in ((-W+.12, (7+REAR)/2, .24, REAR-7), (W-.12, (7+REAR)/2, .24, REAR-7),
                       (0, REAR-.12, 2*W-.48, .24)):
        m.box(x, y, BACK, w, d, .24, SIDE, top=COPPER, bottom=False)


def rear(m):
    w = m.wall((W, REAR), (-W, REAR))
    lights = {(1, 0), (3, 1)}
    for i, z in enumerate((1.0, 4.9, 8.4, 11.8, 15.1)):
        for j in range(2):
            s = w.length*(.29+.42*j)
            tint = ROOM if (i, j) in lights else PANE
            h = 2.0 if i < 4 else 1.7
            w.panel(s, z, 1.05, h, tint, .05)
            if m.detail:
                w.box(s, z-.17, 1.3, .2, .16, "cbbca7", .04)
                w.box(s, z+h, 1.3, .14, .22, "cbbca7", .03)
                w.panel(s, z+h*.5, 1.05, .07, SASH, .08)


def yard(m):
    # Stone stoop rises to the raised entrance.
    n = 6 if m.detail else 3
    for i in range(n):
        h = 1.15*(i+1)/n
        run = 1.95/n
        m.box(-1.55, FRONT-.55-1.95+run*(i+.5), 0, 1.75, run, h, "a7a194", bottom=False)
    m.box(-1.55, FRONT-.28, 0, 1.95, .56, 1.17, "b8b0a0", bottom=False)
    if not m.detail:
        return
    for x in (-2.5, -.6):
        m.beam((x, FRONT-2.5, 1.05), (x, FRONT-.5, 2.05), .03, IRON, 4)
        for t in (0, .33, .67, 1):
            y, z = FRONT-2.5+2*t, 1.15*t
            m.beam((x, y, 0), (x, y, 1.05+t), .025, IRON, 4)
    # Low planted yard and iron fence.
    for x, y, r in ((.3, -12.4, .42), (1.2, -12.1, .48), (2.1, -12.5, .44)):
        m.ellipsoid(x, y, .42, r*1.15, r, .45, "8d8b45", 8, 4)
    end = -13.9
    for a, b in (((-.45, end), (2.65, end)), ((2.65, end), (2.65, -11.7)), ((-.45, end), (-.45, -13.2))):
        for z in (.22, .92):
            m.beam((*a, z), (*b, z), .025, IRON, 4)
        length = abs(a[0]-b[0])+abs(a[1]-b[1])
        k = max(2, round(length/.32))
        for i in range(k+1):
            x, y = (p+(q-p)*i/k for p, q in zip(a, b))
            m.beam((x, y, .02), (x, y, 1.08), .017, IRON, 3)


def build(m):
    body(m)
    street(m)
    mansard(m)
    roof(m)
    rear(m)
    yard(m)
