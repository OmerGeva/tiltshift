"""No. 1 Warehouse, West India Quay. Quay on the negative Y side, z = 0 at quay level."""
from math import cos, sin, tau
from art import ashlar, brick, glass, metal, shingle, warm, washed

# No. 1 is set at the published 223 ft of its near twin, in three equal divisions of
# 116, 125 and 116 ft depth. Three hipped spans follow the published 38, 32 and 38 ft.
# Heights add up the published storeys. The lower west link is estimated.
LINK = dict(x=(-56.95, -34), y=16.2, top=11.45, ridge=13.35, spans=(-15.7, -4.7, 4.7, 15.7))
WEST = dict(x=(-34, -11.35), y=17.7, top=14.9, ridge=16.65, spans=(-17.2, -4.9, 4.9, 17.2))
CORE = dict(x=(-11.35, 11.35), y=19.05, top=14.9, ridge=16.65, spans=(-18.55, -4.9, 4.9, 18.55))
EAST = dict(x=(11.35, 34), y=17.7, top=14.9, ridge=16.65, spans=(-17.2, -4.9, 4.9, 17.2))


def outline(edge, end):
    """Stepped plan of the four blocks, grown at the open sides and the two ends."""
    south, north = [], []
    for block in (LINK, WEST, CORE, EAST):
        a, b = block["x"]
        a = a-end if block is LINK else a-edge if block is not EAST else a+edge
        b = b+end if block is EAST else b+edge if block is CORE else b-edge
        y = block["y"]+edge
        south += [[a, -y], [b, -y]]
        north += [[a, y], [b, y]]
    return south+north[::-1]


PLACE = dict(name="London Museum Docklands", at=[-0.023526, 51.5075924],
             group="attraction", angle=-9.95, view=[-11, -4, 6, 18.4, 57, 14], detail=60,
             replace=[outline(0, 0)],
             lot=dict(ground=outline(1, .2), surface="plaza"))

STOCK = brick("b8935f")
PLUM = brick("94705a")
GAUGED = brick("cfae72")
STONE = ashlar("ebe3d1")
SLATE = shingle("6f7983")
HIP = metal("a3abb0")
LEAD = metal("8b9296")
PANE = glass("2c3842")
GRILLE = washed("e9e8e0")
DOOR = washed("40505f")
FRAME = washed("2b3640")
TIMBER = washed("5b4a3d")
IRON = metal("2a2f33")
ROOM = warm("a0906f")
BLANK = washed("e4e5e2")


def lit(side, bay, floor):
    return (side*7+bay*5+floor*11+bay*floor) % 13 < 2


def disc(face, s, z, r, tint, out, n):
    for i in range(n):
        a, b = tau*i/n, tau*(i+1)/n
        face.model.tri(face.pt(s, z, out), face.pt(s+r*cos(a), z+r*sin(a), out),
                       face.pt(s+r*cos(b), z+r*sin(b), out), tint)


def half(face, s, z, r, tint, out, n):
    for i in range(n):
        a, b = tau*i/n/2, tau*(i+1)/n/2
        face.model.tri(face.pt(s, z, out), face.pt(s+r*cos(a), z+r*sin(a), out),
                       face.pt(s+r*cos(b), z+r*sin(b), out), tint)


def sash(m, face, s, z, w, h, room, quay):
    """Segment-headed opening with the white spiked grille."""
    if m.detail:
        face.panel(s, z-.05, w+.55, h+.42, GAUGED, .05)
        face.box(s, z-.24, w+.42, .36, .2, STONE, .06)
    face.panel(s, z, w, h, room, .1)
    if m.detail:
        for i in range(1, 5 if quay else 3):
            face.panel(s-w/2+w*i/(5 if quay else 3), z, .055, h, GRILLE, .14)
        for i in range(1, 4 if quay else 3):
            face.panel(s, z+h*i/(4 if quay else 3), w, .055, GRILLE, .15)


def round_head(m, face, s, z, w, h, room, door):
    if m.detail:
        face.arch(s, z, w+.75, h+.38, GAUGED, .05, 10)
    face.arch(s, z, w, h, room, .1, 8 if m.detail else 4)
    if door:
        face.panel(s, z, w-.1, h-w/2, DOOR, .15)
    elif m.detail:
        face.box(s, z-.22, w+.42, .36, .2, STONE, .06)
    if m.detail:
        for t in (-.25, 0, .25):
            face.panel(s+t*w, z+(h-w/2 if door else 0), .055, w*.4 if door else h-w*.13, GRILLE, .14)
        for k in ((.5,) if door else (.24, .5, .72)):
            face.panel(s, z+k*(h-w/2) if not door else z+h-w/2, w, .06, GRILLE, .16)


def lunette(m, face, s, z, r, room):
    if m.detail:
        half(face, s, z, r+.3, GAUGED, .05, 8)
        face.box(s, z-.2, 2*r+.42, .36, .2, STONE, .06)
    half(face, s, z, r, room, .1, 6 if m.detail else 4)
    if m.detail:
        for a in (.25, .5, .75):
            c, d = cos(a*tau/2), sin(a*tau/2)
            p, q = face.pt(s, z, .14), face.pt(s+r*c, z+r*d, .14)
            m.wire(p, q, .035, GRILLE)


def oculus(m, face, s, z, room):
    if m.detail:
        disc(face, s, z, 1.02, GAUGED, .05, 14)
    disc(face, s, z, .7, room, .1, 12 if m.detail else 6)
    if m.detail:
        for i in range(4):
            a = tau*i/8
            m.wire(face.pt(s-.7*cos(a), z-.7*sin(a), .15), face.pt(s+.7*cos(a), z+.7*sin(a), .15), .033, GRILLE)


def crane(m, face, s, z):
    """Swinging wall crane beside the hoist doors."""
    foot, knee, tip = face.pt(s, z, .3), face.pt(s, z+2.7, .35), face.pt(s+.5, z+3.45, 2.75)
    m.beam(foot, tip, .09, IRON, 4 if m.detail else 3)
    if m.detail:
        m.beam(foot, knee, .08, IRON, 4)
        m.beam(knee, tip, .07, IRON, 4)
        face.box(s, z-.45, .5, .6, .45, STONE, .3)
        ring = [face.pt(s+.5+.34*cos(tau*i/8), z+3.45+.34*sin(tau*i/8), 2.75) for i in range(8)]
        m.rail(ring, .05, IRON, 3, True)


def hoist(m, face, s, floors, top, wall, entrance, quay):
    """Loophole bay: a stack of loading doors under a bracketed hood."""
    face.box(s, 0, 4.1, .5, top-.75, wall, .05, top=False)
    face.box(s, top-.75, 4.7, 1.25, .38, STONE, .4)
    if m.detail:
        for t in (-1.85, -.62, .62, 1.85):
            face.box(s+t, top-1.12, .26, .7, .37, STONE, .6)
    face.panel(s, .1, 2.3, floors[-1]+2.55, FRAME, .34)
    for i, z in enumerate(floors):
        face.panel(s, z, 1.86, 2.45, DOOR, .4)
        if m.detail:
            face.panel(s, z, .07, 2.45, FRAME, .43)
            face.box(s, z-.24, 2.35, .85, .2, TIMBER, .72)
            for t in (-1.05, 1.05):
                m.wire(face.pt(s+t, z-.05, 1.05), face.pt(s+t, z+1.35, .38), .025, IRON)
    face.panel(s, .1, 1.86, 2.6, ROOM if entrance else DOOR, .4)
    if entrance:
        face.panel(s, 2.78, 2.1, .85, BLANK, .42)
        m.light(*face.xy(s, 1.6), 2.2, 4.8, "ffd194")
        if m.detail:
            face.panel(s-1.67, 3.9, .62, 8.3, washed("49657d"), .45)
    if quay:
        crane(m, face, s+1.65, floors[-1]-.2)


def front(m, block, side, n, quay):
    """One division's elevation. Bays are equal, with the hoist in the middle."""
    x0, x1 = block["x"]
    y = block["y"]*(-1 if quay else 1)
    face = m.wall((x0, y), (x1, y)) if quay else m.wall((x1, y), (x0, y))
    top, core, low = block["top"], n == 7, block is LINK
    wall = STOCK if quay else PLUM
    floors = (4.5, 7.95) if low else (4.5, 7.95, 11.15)
    pitch = face.length/n
    # Stone lines and the cornice carry the long horizontal in both levels.
    face.box(face.length/2, top-.75, face.length+.02, .62, .34, STONE, .14)
    if not low:
        face.panel(face.length/2, 10.62, face.length, .24, STONE, .07)
    if core:
        face.panel(face.length/2, 4.0, face.length, .28, STONE, .07)
    elif m.detail and quay:
        for i in range(n+1):
            face.panel(min(max(i*pitch, .7), face.length-.7), 2.1, pitch-2.7 if 0 < i < n else 1.4,
                       .22, STONE, .06)
    for i in range(n):
        s = (i+.5)*pitch
        if i == n//2:
            hoist(m, face, s, floors, top, wall, quay and block is WEST, quay)
            continue
        stair = core and quay and i in (0, n-1)
        if stair:
            for f, z in enumerate((5.75, 9.05, 12.35)):
                oculus(m, face, s, z, ROOM if lit(side, i, f) else PANE)
            face.panel(s, .1, 1.25, 2.5, DOOR, .1)
            continue
        for f, z in enumerate(floors):
            room = ROOM if lit(side, i, f) else PANE
            if z > 11:
                lunette(m, face, s, 11.75, .92, room)
            else:
                sash(m, face, s, z+.45, 1.6, 1.85, room, quay)
        room = ROOM if lit(side, i, 4) else PANE
        if core or not quay:
            sash(m, face, s, .85, 1.55, 2.0, room, quay)
        else:
            round_head(m, face, s, .1 if i in (0, n-1) else .75, 1.75, 3.25 if i in (0, n-1) else 2.6,
                       room, i in (0, n-1))


def shell(m, block):
    (x0, x1), y1, top = block["x"], block["y"], block["top"]
    y0, mid = -y1, 0
    # Two tones meet out of sight of the quay: yellow stock south, plum brick behind.
    corners = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    for i, tint in ((0, STOCK), (1, STOCK), (2, PLUM), (3, STOCK)):
        a, b = corners[i], corners[(i+1) % 4]
        m.quad((*a, 0), (*b, 0), (*b, top), (*a, top), tint)
    # Lead gutters inside a stone-coped parapet.
    m.cap(corners, top-.45, LEAD)
    w = .42
    for y in (y0+w/2, y1-w/2):
        m.box((x0+x1)/2, y, top-.4, x1-x0, w, .4, STONE, bottom=False)
    for x in (x0+w/2, x1-w/2):
        m.box(x, mid, top-.4, w, y1-y0-2*w, .4, STONE, bottom=False)
    # Three parallel spans, hipped at both ends of every division.
    spans, base = block["spans"], top-.42
    for a, b in zip(spans, spans[1:]):
        c, hip = (a+b)/2, 3.9
        lo, hi = x0+.5, x1-.5
        eaves = [(lo, a+.06), (hi, a+.06), (hi, b-.06), (lo, b-.06)]
        ridge = [(lo+hip, c-.06), (hi-hip, c-.06), (hi-hip, c+.06), (lo+hip, c+.06)]
        m.prism(eaves, base, block["ridge"], SLATE, cap=HIP, roof=ridge)
        if m.detail:
            for i in range(4):
                m.wire((*eaves[i], base+.03), (*ridge[i], block["ridge"]+.03), .075, HIP)


def build(m):
    for side, (block, n) in enumerate(((LINK, 5), (WEST, 5), (CORE, 7), (EAST, 5))):
        shell(m, block)
        front(m, block, side, n, True)
        front(m, block, side+5, n, False)
    # Skylights on the outer slopes. The Survey of London notes re-used iron ones.
    for block in (LINK, WEST, CORE, EAST):
        (x0, x1), top, ridge, spans = (block[k] for k in ("x", "top", "ridge", "spans"))
        for a, b in zip(spans, spans[1:]):
            c = (a+b)/2
            for t in (.36, .64):
                x, near, far = x0+t*(x1-x0), c-(c-a)*.62, c-(c-a)*.3
                za, zb = (top-.42+(ridge-top+.42)*(y-a)/(c-a)+.09 for y in (near, far))
                m.quad((x-.85, near, za), (x+.85, near, za), (x+.85, far, zb), (x-.85, far, zb), PANE)
