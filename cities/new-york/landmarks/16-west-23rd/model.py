"""Narrow Ladies' Mile row building: teal sash bands over a cream shopfront."""
from art import ashlar, glass, metal, standing_seam, warm, window

# +x runs east-southeast along the frontage, +y faces West 23rd Street.
PLACE = dict(name="16 West 23rd Street", at=[-73.990452, 40.7416133], angle=-29,
             group="building", detail=64, view=[0, 7, 13, 20.55, 52, 238],
             anchor=[0, 9, 23], replace=[[0, 0, 3, 8]])

W, FRONT, REAR = 2.87, 14.21, -14.15
FACE = FRONT-.36              # glass line behind the facade piers
DECK, BACK_DECK, PARAPET = 20.8, 20.3, 21.35
STUCCO, JOINT, SILL = ashlar("d3cdc1"), "b3aca0", "dcd6ca"
CREAM, CREAM_SHADE = "e6dcc0", "cfc4a6"
TEAL, LEDGE = metal("3f6a6c"), "4d4540"
WALL, ROOF, COPING = "a58f7e", "8a8781", "c9c5bb"
SLATE = standing_seam("66676a")
# (sill, height) of the three stucco stories.
UPPER = ((10.2, 2.6), (13.85, 2.45), (17.4, 2.25))
OPEN = 4.1                    # width of the triple sash opening
LIT = {(0, 2), (2, 0)}


def pane(floor, bay):
    if (floor, bay) in LIT:
        return window("71858a")
    return glass(("596b70", "66787b", "4f6166")[(floor+bay*2) % 3])


def solid(m, x0, x1, y0, y1, z0, z1, paint, top=None):
    m.box((x0+x1)/2, (y0+y1)/2, z0, x1-x0, y1-y0, z1-z0, paint, top=top, bottom=False)


def slab(m, z0, z1, paint, half=W, out=0):
    """A course across the frontage, open to the glass line below."""
    m.box(0, (FACE+FRONT+out)/2, z0, half*2, FRONT+out-FACE, z1-z0, paint)


def hood(m, x0, x1, south, north, low, high):
    """A lean-to roof monitor, tall toward the street and falling south."""
    a, b, c, d = (x0, south), (x1, south), (x1, north), (x0, north)
    base = 20.2
    m.quad((*a, base), (*b, base), (*b, low), (*a, low), SLATE)
    m.quad((*c, base), (*d, base), (*d, high), (*c, high), SLATE)
    m.quad((*b, base), (*c, base), (*c, high), (*b, low), SLATE)
    m.quad((*d, base), (*a, base), (*a, low), (*d, high), SLATE)
    m.quad((*a, low), (*b, low), (*c, high), (*d, high), "85858a")
    if m.detail:
        m.box((x0+x1)/2, north, high-.02, x1-x0+.16, .2, .1, metal("8b8f91"))


def facade(m, w):
    mid = w.length/2
    bay = OPEN/3
    side = (w.length-OPEN)/2
    # Stucco piers run full height above the second-floor cornice.
    for s in (side/2, w.length-side/2):
        x = W-s
        solid(m, x-side/2, x+side/2, FACE, FRONT, 9.95, PARAPET, STUCCO)
    tops = [9.95]+[z+h for z, h in UPPER]
    sills = [z for z, _ in UPPER]+[PARAPET]
    for z0, z1 in zip(tops, sills):
        slab(m, z0, z1, STUCCO, OPEN/2)
    for floor, (z, h) in enumerate(UPPER):
        for i in range(3):
            s = side+bay*(i+.5)
            w.panel(s, z, bay, h, pane(floor, i), -.32)
            if m.detail:
                w.box(s, z+h*.5, bay-.1, .08, .08, TEAL, -.25)
        for i in range(4):
            s = side+bay*i+(.05 if i == 0 else -.05 if i == 3 else 0)
            w.box(s, z, .1 if i in (0, 3) else .15, .13, h, TEAL, -.24)
        if m.detail:
            w.box(mid, z+h-.09, OPEN, .11, .09, TEAL, -.24)
            w.box(mid, z, OPEN, .11, .09, TEAL, -.24)
            w.box(mid, z-.15, OPEN+.16, .16, .15, SILL, .04)
            # Scored joints between the blocks of the plain wall.
            for s in (side/2, w.length-side/2):
                for k in range(1, 4):
                    w.panel(s, z+h*k/4, side-.04, .025, JOINT, .012)
    if m.detail:
        for z in (20.05, 20.6):
            w.panel(mid, z, w.length-.04, .025, JOINT, .012)
    w.box(mid, PARAPET, w.length, .42, .09, COPING, -.18)

    # Projecting dark ledge and the plain cream entablature beneath it.
    w.box(mid, 9.8, w.length, .56, .15, LEDGE, -.06)
    slab(m, 8.95, 9.8, CREAM)
    if m.detail:
        w.box(mid, 9.62, w.length, .12, .14, CREAM_SHADE, .06)
        w.box(mid, 8.98, w.length-.2, .07, .09, CREAM_SHADE, .035)

    # Second floor: pilasters, transoms and the curved central head.
    edge, post = .44, .22
    bay2 = (w.length-2*edge-2*post)/3
    z, h = 5.75, 3.2
    for s, width in ((edge/2, edge), (edge+bay2+post/2, post),
                     (w.length-edge-bay2-post/2, post), (w.length-edge/2, edge)):
        x = W-s
        solid(m, x-width/2, x+width/2, FACE, FRONT, z, z+h, CREAM)
        if m.detail:
            w.box(s, z+h-.16, width+.06, .08, .14, CREAM_SHADE, .03)
    for i in range(3):
        s = edge+bay2/2+i*(bay2+post)
        w.panel(s, z, bay2, h, warm("7d7a68") if i == 1 else glass("566a6d"), -.32)
        for k in (-1, 1):
            w.box(s+k*(bay2/2-.06), z, .12, .12, h, TEAL, -.24)
        if i != 1:
            w.box(s, z+2.12, bay2-.24, .12, .13, TEAL, -.24)
        if m.detail:
            w.box(s, z, bay2-.24, .12, .12, TEAL, -.24)
            w.box(s, z+h-.1, bay2-.24, .12, .1, TEAL, -.24)
            for k in (-1, 0, 1):
                w.box(s+k*bay2*.22, z+2.42, .045, .06, h-2.52, TEAL, -.25)
            w.box(s, z+2.72, bay2-.24, .06, .045, TEAL, -.25)
            if i == 1:
                half = bay2/2-.12
                arc = [(s+half*(k/4-1), z+2.05+.3*(1-(k/4-1)**2)) for k in range(9)]
                for (a, p), (b, q) in zip(arc, arc[1:]):
                    m.quad(w.pt(a, p, -.2), w.pt(b, q, -.2), w.pt(b, q+.14, -.2),
                           w.pt(a, p+.14, -.2), TEAL)

    # Cream panelled band, then the recessed shop and the building's own door.
    slab(m, 4.25, 5.75, CREAM)
    if m.detail:
        w.box(mid, 5.66, w.length, .14, .09, CREAM_SHADE, .06)
        w.box(mid, 4.25, w.length, .1, .1, CREAM_SHADE, .05)
        for i in range(3):
            s = edge+bay2/2+i*(bay2+post)
            w.panel(s, 4.55, bay2, .92, CREAM_SHADE, .015)
            w.panel(s, 4.6, bay2-.1, .82, "ece3ca", .03)
    door = 1.32
    shop0, shop1 = edge+door+post, w.length-edge
    for s, width in ((edge/2, edge), (edge+door+post/2, post), (w.length-edge/2, edge)):
        x = W-s
        solid(m, x-width/2, x+width/2, FACE, FRONT, -.2, 4.25, CREAM)
        if m.detail:
            w.box(s, -.1, width+.06, .1, .45, CREAM_SHADE, .03)
    w.panel(edge+door/2, .05, door, 4.2, glass("41585a"), -.32)
    w.panel((shop0+shop1)/2, .05, shop1-shop0, 2.85, warm("84775f"), -.32)
    w.panel((shop0+shop1)/2, 2.9, shop1-shop0, 1.35, glass("41585a"), -.32)
    for a, b in ((edge, edge+door), (shop0, shop1)):
        w.box((a+b)/2, 2.8, b-a, .14, .16, TEAL, -.24)
        w.box((a+b)/2, 0, b-a, .14, .42, TEAL, -.24)
        if m.detail:
            w.box((a+b)/2, 4.13, b-a, .14, .12, TEAL, -.24)
            for s in (a+.07, b-.07):
                w.box(s, .1, .14, .14, 4.1, TEAL, -.24)
    if m.detail:
        for t in (.36, .68):
            w.box(shop0+(shop1-shop0)*t, .1, .09, .13, 4.05, TEAL, -.24)
        w.box(edge+door*.8, 1.05, .04, .06, .5, metal("c9b27a"), -.15)


def roof(m):
    # Party-wall parapets stop short of the street coping.
    for x in (-W+.14, W-.14):
        solid(m, x-.14, x+.14, REAR, FACE-.03, 20.2, 21.6 if x < 0 else 21.3, WALL, COPING)
    solid(m, -W+.28, W-.28, REAR, REAR+.24, 20.2, 20.75, WALL, COPING)
    hood(m, -1.75, 2.1, 8.2, 11.8, 21.3, 23.1)
    hood(m, -2.4, 2.0, 2.2, 5.0, 21.35, 22.85)
    hood(m, -2.0, 1.1, -5.9, -3.8, 21.6, 22.6)
    solid(m, -2.0, 1.05, -1.9, .85, 20.2, 21.62, "9a968e", "77797a")
    # Paired surveyed cooling towers and a third unit on a raised steel frame.
    m.box(.3, -10.75, 21.45, 4.5, 2.1, .16, metal("6f7476"))
    for x, width in ((-1.48, 1.52), (.33, 1.55), (1.88, 1.05)):
        m.box(x, -10.49, 21.61, width, 1.36, 2.45, "959b9d", bottom=False)
        if m.detail:
            m.column(x, -10.49, 24.06, .43, .16, metal("72797b"), 14, cap="33393c")
            for k in range(4):
                m.box(x, -10.49, 21.95+k*.36, width+.05, 1.41, .07, "7c8385")
    if m.detail:
        for x in (-1.8, .3, 2.4):
            for y in (-11.65, -9.85):
                m.box(x, y, BACK_DECK, .12, .12, 1.15, metal("6f7476"), bottom=False, top=False)
        for x in (-1.3, .1, 1.5):
            m.box(x, -12.7, BACK_DECK, .95, .55, .85, "a2a7a8", bottom=False)
        m.box(2.1, -7.9, BACK_DECK, .7, .9, 1.5, WALL, top="6e6962", bottom=False)
        for x, y in ((-2.1, 7.0), (2.25, 6.6), (-1.5, -7.6)):
            m.column(x, y, 20.2, .11, 1.3, metal("8f9495"), 8)
        # Rooflight bars on the low flat box.
        for k in range(3):
            m.box(-1.45+k*.97, -.5, 21.62, .72, 1.9, .1, glass("6c8086"), bottom=False)


def build(m):
    solid(m, -W, W, -1.95, FACE, -.2, DECK, WALL, ROOF)
    solid(m, -W, W, REAR, -1.95, -.2, BACK_DECK, WALL, ROOF)
    # The solid behind the front courses closes the parapet above the deck.
    facade(m, m.wall((W, FRONT), (-W, FRONT)))
    roof(m)
    # Plain rear openings face a narrow yard and are an estimate.
    back = m.wall((-W, REAR), (W, REAR))
    for floor in range(5):
        for i in range(3):
            night = (floor, i) in {(1, 1), (3, 2)}
            back.panel(1.05+i*1.82, 1.2+floor*3.85, 1.05, 2.0,
                       window("6f7f82") if night else glass("55666a"), .04)
            if m.detail:
                back.box(1.05+i*1.82, 1.05+floor*3.85, 1.25, .14, .14, SILL, .07)
