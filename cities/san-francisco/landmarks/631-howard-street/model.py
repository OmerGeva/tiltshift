"""631 Howard Street, the Volker Building. A 1929 brick loft with a spiky parapet.

Metres in a frame turned to the street grid. +X runs northeast along Howard,
+Y faces Howard, -Y faces Tehama. See source.json for measurements.
"""
from art import brick, glass, lit, metal, warm, window

X0, X1, Y0, Y1 = -20.55, 16.24, -23.35, 26.82      # outer walls
AX, AY = 22.4, 1.4                                 # loading annex, east and north walls
PLACE = dict(name="631 Howard Street", at=[-122.3985508, 37.7860441],
             angle=44.64, group="building", order=62,
             view=[-2, 20, 8, 19.75, 57, 122], detail=54,
             replace=[[[-19.5, -23.0], [22.2, -23.0], [22.2, 1.2], [16.0, 1.2],
                       [16.0, 26.4], [-19.5, 26.4]]])

DEEP = .5                      # glass sits behind the face of the brick piers
FACE = Y1-DEEP
ROOF, COPE, REAR = 16.8, 17.95, 17.58
BRICK, SPANDREL, SHADE = brick("ae6d50"), brick("a5644a"), brick("8d533f")
PATTERN = "7d4736"
CAST, CAST_DARK, SILL, DIAMOND = "bdb09c", "9d9282", "ddd5c6", "e0b596"
STUCCO, LINE = "cbb9a5", "b8a693"
STEEL, SASH, ALUM = "6b5148", "a9aaa4", metal("b9bdbd")
DECK, PLANT, DUCT = "d2d1cb", "c3bdb2", metal("c9cccb")
DARK, SHOP = glass("4a5963"), glass("394850")

# Nine piers stand at the lidar peaks. Wall positions run from the +X corner.
PIERS = [X1-x for x in (15.25, 10.75, 6.1, 1.4, -2.75, -7.0, -11.25, -15.6, -19.6)]
SILLS, HEAD = (7.1, 10.6, 14.1), 2.05
# Occupied rooms, as (bay, floor, sash).
FRONT = {(0, 0, 1), (2, 0, 1), (3, 0, 0), (3, 0, 1), (6, 0, 0), (1, 1, 0), (4, 1, 1),
         (5, 1, 0), (7, 1, 1), (0, 2, 0), (2, 2, 1), (5, 2, 1), (6, 2, 0)}


def slab(w, a, b, lo, hi, out, tint, faces="lrtb", back=0.):
    """A block standing off a wall. The hidden rear is never drawn."""
    m, p = w.model, w.pt
    m.quad(p(a, lo, out), p(b, lo, out), p(b, hi, out), p(a, hi, out), tint)
    if "l" in faces:
        m.quad(p(a, lo, back), p(a, lo, out), p(a, hi, out), p(a, hi, back), tint)
    if "r" in faces:
        m.quad(p(b, lo, out), p(b, lo, back), p(b, hi, back), p(b, hi, out), tint)
    if "t" in faces:
        m.quad(p(a, hi, out), p(b, hi, out), p(b, hi, back), p(a, hi, back), tint)
    if "b" in faces:
        m.quad(p(a, lo, back), p(b, lo, back), p(b, lo, out), p(a, lo, out), tint)


def diamond(w, s, z, wide, high, out, tint):
    w.model.quad(w.pt(s, z-high, out), w.pt(s+wide, z, out),
                 w.pt(s, z+high, out), w.pt(s-wide, z, out), tint)


def pier_span(i, length):
    """Left and right edges of a brick pier. End piers reach the corners."""
    s = PIERS[i]
    return (0. if i == 0 else s-.6), (length if i == 8 else s+.6)


def howard(m, w):
    L = w.length
    spans = [pier_span(i, L) for i in range(9)]
    for i, (a, b) in enumerate(spans):
        ends = ("" if i == 0 else "l")+("" if i == 8 else "r")
        slab(w, a, b, -.5, 17.25, DEEP, BRICK, ends)
        # Shallow shoulders step back from each pier into the bay.
        if m.detail:
            if i:
                slab(w, a-.24, a, 5.75, 17.25, .34, BRICK, "l")
            if i < 8:
                slab(w, b, b+.24, 5.75, 17.25, .34, BRICK, "r")
            slab(w, a, b, -.5, .45, DEEP+.05, SHADE, ends+"t", DEEP)
        crown(m, w, PIERS[i], True)
        # Plain wall tubes light the piers.
        s = PIERS[i]
        slab(w, s-.1, s+.1, 4.45, 5.25, DEEP+.2, lit("ffe6be"), "lrtb", DEEP)
        if i % 2 == 0:
            m.light(*w.pt(s, 4.6, DEEP+.7), 3.0, "ffcf96")
    for k in range(8):
        a, b = spans[k][1], spans[k+1][0]
        upper_bay(m, w, k, a+.24, b-.24)
        shopfront(m, w, k, a, b)

    # Cast parapet with raised ribs over the bays.
    slab(w, 0, L, 17.25, COPE, .52, CAST, "b")
    m.box((X0+X1)/2, Y1-.18, COPE-.02, X1-X0, .44, .05, CAST, bottom=False)
    m.box((X0+X1)/2, FACE-.05, ROOF, X1-X0-.6, .3, COPE-ROOF, CAST_DARK, bottom=False)


def crown(m, w, s, major):
    """Tapered fins, tall over a pier and small over the middle of a bay."""
    if major:
        fins = ((0, .2, 18.8, .66), (-.42, .17, 18.45, .62), (.42, .17, 18.45, .62))
    else:
        fins = ((0, .17, 18.32, .62),)
    for off, half, top, out in fins:
        c, inner = s+off, .12
        q = [w.xy(c-half*.45, out-.06), w.xy(c+half*.45, out-.06),
             w.xy(c+half*.45, inner+.08), w.xy(c-half*.45, inner+.08)]
        base = [w.xy(c-half, out), w.xy(c+half, out), w.xy(c+half, inner), w.xy(c-half, inner)]
        m.prism(base, 17.3, top-.42, CAST, cap=False)
        m.prism(base, top-.42, top, CAST, roof=q)
    if major and m.detail:
        diamond(w, s, 17.62, .17, .24, .69, CAST_DARK)


def upper_bay(m, w, k, a, b):
    mid, half = (a+b)/2, .3
    crown(m, w, mid, False)
    slab(w, mid-half, mid+half, 5.75, 17.25, .3, BRICK, "lr")
    # Patterned brick bands below, between and above the three window rows.
    bands = [(5.75, SILLS[0])]+[(z+HEAD, SILLS[i+1] if i < 2 else 17.25)
                                for i, z in enumerate(SILLS)]
    for lo, hi in bands:
        slab(w, a, b, lo, hi, .2, SPANDREL, "tb")
        for p, q in ((a, mid-half), (mid+half, b)):
            c, z = (p+q)/2, (lo+hi)/2
            if m.detail:
                for off in (-.36, .36):
                    w.panel(c, z+off-.05, q-p-.16, .1, PATTERN, .225)
                diamond(w, c, z, .5, .27, .23, PATTERN)
                diamond(w, c, z, .24, .16, .25, DIAMOND)
    for f, z in enumerate(SILLS):
        for j, (p, q) in enumerate(((a, mid-half), (mid+half, b))):
            c, wide = (p+q)/2, q-p
            on = (k, f, j) in FRONT
            paint = (warm if (k+f) % 2 else window)("a08c68") if on else DARK
            if m.detail:
                w.panel(c, z, wide, HEAD, paint, .03)
                for t in (1/3, 2/3):
                    w.panel(p+wide*t, z, .05, HEAD, STEEL, .06)
                for t in (.35, .68):
                    w.panel(c, z+HEAD*t, wide, .05, STEEL, .06)
                slab(w, p, q, z-.16, z+.03, .32, SILL, "tb", .03)
            else:
                w.panel(c, z, wide, HEAD, paint, .05)
                w.panel(c, z-.14, wide, .16, SILL, .23)


def shopfront(m, w, k, a, b):
    """Double-height glazing. Two bays have doors, one is the main entry."""
    c, wide, top = (a+b)/2, b-a, 5.75
    if m.detail:
        # Thin brick returns narrow the opening, as on the upper floors.
        slab(w, a, a+.22, -.5, top, .3, BRICK, "r")
        slab(w, b-.22, b, -.5, top, .3, BRICK, "l")
        a, b, wide = a+.22, b-.22, wide-.44
    w.panel(c, 0, wide, top, SHOP, .02)
    w.panel(c, -.5, wide, .75 if k not in (1, 4, 6) else .52, "77736d", .05)
    if k in (0, 2, 3, 4, 7):
        # Hanging lamps seen behind the upper panes, kept small.
        for t in ((.3, .7) if k in (2, 3) else (.5,)):
            w.panel(a+wide*t, 3.55, .34, 1.15, warm("c79b62"), .05)
    if k == 6:
        w.panel(c, 2.75, wide*.62, .85, warm("c79b62"), .05)
        # Entrance canopy at the surveyed place, left blank.
        slab(w, a-.25, b+.25, 4.22, 4.46, DEEP+1.7, "e6e5e0", "lrtb", .05)
        w.panel(c, 4.27, wide+.3, .13, lit("ffe3b4"), DEEP+1.73)
    if k == 5:
        for s in (a+.18, b-.18):
            slab(w, s-.18, s+.18, .2, top, .16, ALUM, "lr")
        slab(w, a, b, 5.35, top, .16, ALUM, "b")
    if m.detail:
        for s in (a+.05, c-wide*.22, c+wide*.22, b-.05):
            w.panel(s, .2, .08, top-.2, ALUM, .09)
        for z in (3.0, 4.6, top-.08):
            w.panel(c, z, wide, .08, ALUM, .1)
        if k in (1, 4, 6):
            for s in (c-.86, c, c+.86):
                w.panel(s, 0, .13, 2.55, ALUM, .13)
            for z in (0, 2.45):
                w.panel(c, z, 1.85, .14, ALUM, .14)
        if k == 7:
            slab(w, a+.3, b-.5, -.1, .85, DEEP+.35, "a6aaa8", "lrt", .1)
            slab(w, a+.4, b-.6, .85, 1.25, DEEP+.2, "64784f", "lrt", .15)


def steel_sash(m, w, s, z, wide, cols, on=None, high=HEAD):
    """Large industrial sash. on picks a lit half or a lit third."""
    w.panel(s, z, wide, high, DARK, .03)
    if on is not None:
        span = wide*.46
        w.panel(s+(-.25 if on == 0 else .25)*wide, z+.08, span, high-.16,
                window("9a8d70"), .05)
    if m.detail:
        for i in range(1, cols):
            w.panel(s-wide/2+wide*i/cols, z, .055 if i*2 != cols else .11, high, SASH, .08)
        for i in range(1, 4):
            w.panel(s, z+high*i/4, wide, .055, SASH, .08)
        slab(w, s-wide/2-.06, s+wide/2+.06, z-.13, z, .13, LINE, "tb")


def rear(m, w):
    """Tehama Street. The lower west part is hidden by the next building."""
    def at(x): return x-X0
    for f, z in enumerate(SILLS):
        low = f == 0
        steel_sash(m, w, at(13.55), z-.1, 3.0, 8, 1 if f == 1 else None)
        steel_sash(m, w, at(8.8), z-.1, 3.65, 10, 0 if f == 2 else None)
        if not low:
            steel_sash(m, w, at(4.4), z-.1, 1.75, 6)
            for x in (2.35, .45):
                w.panel(at(x), z+.95, 1.05, 1.0, DARK, .03)
            steel_sash(m, w, at(-3.2), z-.1, 3.65, 10, 1 if f == 1 else None)
            steel_sash(m, w, at(-17.9), z-.1, 3.0, 8)
    slab(w, at(-13.6), at(-12.7), 9.5, ROOF, .4, STUCCO, "lr")
    # Loading dock and its deep fascia.
    w.panel(at(10.9), 1.5, 9.5, 4.45, "3a3a3b", .03)
    if m.detail:
        for z in (2.5, 3.2, 3.9, 4.6):
            w.panel(at(12.5), z, 5.8, .07, "5a5955", .05)
    slab(w, at(6.0), at(15.95), 5.95, 6.55, .5, STUCCO, "lrtb")
    for x in (2.8, 6.2, 11.4, 15.6):
        w.box(at(x), REAR-.02, 1.26, .34, 18.7-REAR, STUCCO, -.17)
    # Fire escape: three landings, stairs and a roof ladder.
    iron, near, far = "a08e7e", .05, 1.0
    a, b, levels = at(6.65), at(10.7), (6.62, 9.9, 13.3)
    for i, z in enumerate(levels):
        slab(w, a, b, z, z+.09, far, iron, "lrtb", near)
        for h in ((.5, .95) if m.detail else (.95,)):
            path = [w.pt(a, z+h, near), w.pt(a, z+h, far), w.pt(b, z+h, far), w.pt(b, z+h, near)]
            for p, q in zip(path, path[1:]):
                m.wire(p, q, .028, iron)
        if m.detail:
            for j in range(10):
                s = a+(b-a)*j/9
                m.wire(w.pt(s, z, far), w.pt(s, z+.95, far), .016, iron)
        if i < 2:
            for off in (.3, .85):
                m.wire(w.pt(a+.4, z+.09, off), w.pt(b-1.1, levels[i+1], off), .04, iron)
            if m.detail:
                for j in range(1, 9):
                    s, t = a+.4+(b-a-1.5)*j/9, z+.09+(levels[i+1]-z-.09)*j/9
                    m.wire(w.pt(s, t, .3), w.pt(s, t, .85), .025, iron)
    for s in (a+.2, a+.62):
        m.wire(w.pt(s, 13.4, .6), w.pt(s, 18.6, .6), .03, iron)


def side(m, w):
    """Northeast wall. Its street half is hidden by 222 Second Street."""
    def at(y): return y-Y0
    lit_rooms = {(1, 1): 0, (3, 2): 1, (4, 0): 0}
    for j, (y, wide, cols) in enumerate(((-20.45, 3.65, 10), (-15.0, 3.65, 10), (-9.4, 3.65, 10),
                                         (-3.85, 3.65, 10), (1.05, 2.7, 8))):
        for f, z in enumerate(SILLS):
            steel_sash(m, w, at(y), z-.1, wide, cols, lit_rooms.get((j, f)))
    if m.detail:
        for y in (-17.6, -12.2, -6.7, -1.2):
            w.box(at(y), REAR-.02, .7, .3, .35, STUCCO, -.15)
        for z in (9.55, 13.05, 16.75):
            w.panel(at(-9.9), z, 26.6, .06, LINE, .03)


def annex(m):
    """One-storey loading annex, closed off with a plain wall after 2012."""
    ring = [(X1, Y0), (AX, Y0), (AX, AY), (X1, AY)]
    south, east, north, _ = m.walls(ring)
    for w in (south, east, north):
        w.panel(w.length/2, -.5, w.length, 7.6, STUCCO if w is not east else "bfb4a6", 0)
    m.cap(ring, 6.83, "c5c2ba")
    m.box((X1+AX)/2, Y0+.13, 6.83, AX-X1, .26, .27, STUCCO, bottom=False)
    m.box((X1+AX)/2, AY-.13, 6.83, AX-X1, .26, .27, STUCCO, bottom=False)
    m.box(AX-.13, (Y0+AY)/2, 6.83, .26, AY-Y0-.52, .27, STUCCO, bottom=False)
    south.panel(1.7, 1.9, 1.9, 2.3, "6f6a64", .04)
    if m.detail:
        south.panel(1.7, 1.9, .06, 2.3, "4f4b47", .06)
        south.panel(4.3, 1.9, 1.0, 2.3, "6f6a64", .04)
    for y in (-16.2, -7.6):
        m.box(19.4, y, 6.83, 2.2, 3.0, .35, glass("aebfc4"), bottom=False)


def rooftop(m):
    # The plant rooms: southwest room, stair and elevator rooms, all surveyed.
    def block(a, b, c, d, top, tint=PLANT, lid=None, z=ROOF):
        m.box((a+b)/2, (c+d)/2, z, b-a, d-c, top-z, tint, top=lid or DECK, bottom=False)
    block(X0+.35, -14.5, 4.2, 16.05, 21.03)
    block(X0, X0+.35, 4.2, 16.05, 21.95, z=ROOF)
    block(-18.0, -15.4, 9.0, 12.5, 21.7, DUCT, z=21.03)
    block(-18.1, -14.55, 1.75, 4.2, 19.55, DUCT)
    block(2.15, 6.4, -18.2, -11.9, 20.44)
    for a, b, c, d in ((2.15, 6.4, -18.2, -17.95), (2.15, 6.4, -12.15, -11.9),
                       (2.15, 2.4, -17.95, -12.15), (6.15, 6.4, -17.95, -12.15)):
        block(a, b, c, d, 21.4, z=20.44)
    block(-15.7, -8.65, -19.35, -17.35, 20.35)
    block(-15.7, -8.65, Y0-.02, -19.35, 21.95, STUCCO)
    m.column(-8.35, -20.6, ROOF, .28, 5.95, metal("9b9d9b"), 8)
    # Two long air handlers with their looping ducts.
    block(-9.4, -1.3, 11.4, 14.3, 19.2, DUCT)
    block(-9.4, -1.3, -5.6, -2.7, 19.25, DUCT)
    def duct(a, b, c, d, top):
        m.box((a+b)/2, (c+d)/2, top-.85, b-a, d-c, .85, DUCT, bottom=False)
    duct(-19.5, -13.6, 17.4, 19.0, 19.6)
    duct(-19.5, -18.0, 16.05, 17.4, 19.6)
    duct(-13.6, -9.2, 17.4, 19.0, 19.15)
    duct(-10.7, -9.4, 11.8, 17.4, 19.1)
    duct(-9.2, -3.6, 17.4, 18.9, 18.23)
    duct(-5.0, -3.6, 14.3, 17.4, 18.65)
    duct(-7.2, -5.0, -9.8, -5.6, 18.75)
    duct(-1.3, .8, -8.7, -2.9, 18.55)
    duct(-12.6, -11.1, -17.35, -12.8, 19.15)
    for x, y in ((-4.2, -18.6), (-2.5, -18.6), (-2.7, -21.8)):
        block(x-.65, x+.65, y-.55, y+.55, 18.6, DUCT)
    if m.detail:
        for y in (12.85, -4.15):
            for x in (-8.1, -5.35, -2.6):
                m.column(x, y, 19.2, .85, .16, "6a7072", 10)
            for x in (-6.7, -4.0):
                m.box(x, y, 16.9, .07, 2.96, 2.25, "9fa5a5", top=False, bottom=False)
        w = m.wall((-14.5, 4.2), (-14.5, 16.05))
        for s in (2.4, 6.0, 9.4):
            w.panel(s, 17.6, 1.9, 1.9, "8b8a84", .04)
        door = m.wall((-8.65, -19.35), (-15.7, -19.35))
        door.panel(3.5, 20.6, 2.0, 1.0, "8b8a84", .04)
        # Roof seams follow the pale membrane seen from above.
        for y in (21.5, 9.0, 1.0, -8.0, -15.0):
            m.box(10.8 if y < 0 else 8, y, ROOF, 9 if y < 0 else 15, .07, .02, "bfbeb8", bottom=False)
        for x, y in ((9, 13), (12.5, 7), (5, 6), (12, -4), (8.5, -9.5), (13, -15)):
            m.column(x, y, ROOF, .16, .55, DUCT, 6)
    # Flagpole behind the parapet, with a plain furled-out cloth at its head.
    x, y = -9.2, 25.75
    m.column(x, y, ROOF, .07, 6.55, "e4e4df", 6, upper=.045)
    m.column(x, y, 23.33, .11, .18, metal("d9c27f"), 6)
    flag(m, x+.06, y)


def flag(m, x, y):
    """A small U.S. flag, simplified to stripes and a plain canton."""
    red, white, blue = "b34a49", "eee9df", "3d4d76"
    long, high, top = 2.5, 1.45, 23.2
    def cloth(a, b, lo, hi, tint, off=0.):
        # Two folds give it a little movement.
        def p(t, z, side): return (x+long*t, y+.14*(1-abs(4*t-1) if t < .5 else abs(4*t-3)-1)+side,
                                   z-.12*t)
        for side in (-.01-off, .01+off):
            for u, v in zip((a, .25, .75), (.25, .75, b)) if a < .25 and b > .75 else ((a, b),):
                r = [p(u, lo, side), p(v, lo, side), p(v, hi, side), p(u, hi, side)]
                m.quad(*(r if side < 0 else r[::-1]), tint)
    n = 7 if m.detail else 3
    for i in range(n):
        cloth(0, 1, top-high*(i+1)/n, top-high*i/n, white if i % 2 else red)
    cloth(0, .25, top-high*.54, top, blue, .02)
    cloth(.25, .42, top-high*.54, top, blue, .02)


def build(m):
    front = m.wall((X1, FACE), (X0, FACE))
    back = m.wall((X0, Y0), (X1, Y0))
    ne = m.wall((X1, Y0), (X1, FACE))
    sw = m.wall((X0, FACE), (X0, Y0))
    front.panel(front.length/2, -.5, front.length, ROOF+.5, SHADE, 0)
    for w in (back, ne, sw):
        w.panel(w.length/2, -.5, w.length, REAR+.5, STUCCO, 0)
    # Brick turns both front corners up to the cast parapet.
    for x, turn in ((X1, 1), (X0, -1)):
        r = [(x, FACE, -.5), (x, Y1, -.5), (x, Y1, 17.25), (x, FACE, 17.25)]
        c = [(x, FACE, 17.25), (x, Y1+.02, 17.25), (x, Y1+.02, COPE), (x, FACE-.2, COPE)]
        m.quad(*(r if turn > 0 else r[::-1]), BRICK)
        m.quad(*(c if turn > 0 else c[::-1]), CAST)
    m.cap([(X0, Y0), (X1, Y0), (X1, FACE), (X0, FACE)], ROOF, DECK)
    # Low parapets on the other three sides.
    t = .3
    for a, b, c, d in ((X0, X1, Y0, Y0+t), (X0, X0+t, Y0+t, FACE-.2), (X1-t, X1, Y0+t, FACE-.2)):
        inner = [(a, c), (b, c), (b, d), (a, d)]
        m.cap(inner, REAR, STUCCO)
    m.quad((X1-t, Y0+t, ROOF), (X0+t, Y0+t, ROOF), (X0+t, Y0+t, REAR), (X1-t, Y0+t, REAR), LINE)
    m.quad((X0+t, Y0+t, ROOF), (X0+t, FACE, ROOF), (X0+t, FACE, REAR), (X0+t, Y0+t, REAR), LINE)
    m.quad((X1-t, FACE, ROOF), (X1-t, Y0+t, ROOF), (X1-t, Y0+t, REAR), (X1-t, FACE, REAR), LINE)
    howard(m, front)
    rear(m, back)
    side(m, ne)
    annex(m)
    rooftop(m)
