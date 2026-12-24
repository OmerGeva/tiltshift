"""191 Second Street at Howard. Local metres, +X up Howard, +Y up Second. See source.json."""
from art import brick, glass, lit, metal, window

# Footprint, squared up from the survey outline: a street block plus a rear wing.
X0, X1, XW = -16.5, 13.6, 6.2
Y0, Y1, Y2 = -9.6, 6.5, 16.0
ROOF, TOP = 17.7, 18.8

PLACE = dict(name="191 Second Street", at=[-122.3981976, 37.7871083], angle=45,
             group="building", view=[-1, 0, 9, 19.4, 53, -62], detail=54,
             replace=[[[X0, Y0], [X1, Y0], [X1, Y2], [6.7, Y2], [6.7, Y1], [X0, Y1]]])

TAN = brick("dfc8a0")
TRIM = "d0b78c"
SHADE = "a08a68"
COMMON = brick("a58c76")
BASE = "7d4c3d"
FRAME = "6d675c"
DARK = glass("2f3d47")
SHOP = glass("38474a")
IRON = "77756f"
AWNING = "2c6a50"
STEEL = metal("b4b6b3")
FLOORS = (6.1, 9.95, 13.65)     # window sills
HIGH = 2.15
# (front, floor, bay) of rooms in use at night. Same in both detail levels.
ROOMS = {("2nd", 0, 1): "cc9862", ("2nd", 1, 3): "d6a470", ("2nd", 2, 0): "c39766",
         ("howard", 0, 3): "ce9d67", ("howard", 0, 6): "c79460", ("howard", 1, 1): "d6a675",
         ("howard", 1, 4): "c89662", ("howard", 2, 2): "d09f6b", ("howard", 2, 5): "d6a675",
         ("howard", 2, 6): "c29160"}


def openings(m, w, z, h, holes, deep):
    """One storey-high strip of wall with real recesses. holes: (centre, width, paint)."""
    s = 0
    for c, wide, paint in holes:
        a, b = c-wide/2, c+wide/2
        w.panel((s+a)/2, z, a-s, h, w.paint, 0)
        s = b
        p = lambda u, v, out: w.pt(u, v, out)
        t = z+h
        m.quad(p(a, z, -deep), p(a, t, -deep), p(a, t, 0), p(a, z, 0), TRIM)
        m.quad(p(b, z, 0), p(b, t, 0), p(b, t, -deep), p(b, z, -deep), TRIM)
        m.quad(p(a, z, -deep), p(a, z, 0), p(b, z, 0), p(b, z, -deep), TRIM)
        m.quad(p(b, t, -deep), p(b, t, 0), p(a, t, 0), p(a, t, -deep), SHADE)
        w.panel(c, z, wide, h, paint, -deep)
    w.panel((s+w.length)/2, z, w.length-s, h, w.paint, 0)


def upper(m, w, front, n, wide):
    """Three floors of paired sash windows on a street front, from the shops to the parapet."""
    pitch = w.length/n
    centres = [pitch*(i+.5) for i in range(n)]
    if not m.detail:
        w.panel(w.length/2, 3.9, w.length, TOP-3.9, w.paint, 0)
    z = 3.9
    for f, sill in enumerate(FLOORS):
        holes = [(c, wide, window(ROOMS[front, f, i]) if (front, f, i) in ROOMS else DARK)
                 for i, c in enumerate(centres)]
        if not m.detail:
            for c, _, paint in holes:
                w.panel(c, sill, wide, HIGH, paint, .06)
            continue
        w.panel(w.length/2, z, w.length, sill-z, w.paint, 0)
        openings(m, w, sill, HIGH, holes, .34)
        z = sill+HIGH
        for c in centres:
            w.panel(c, sill, .17, HIGH, FRAME, -.26)
            w.panel(c, sill+HIGH*.5, wide, .09, FRAME, -.28)
            for e in (-1, 1):
                w.panel(c+e*(wide/2-.05), sill, .1, HIGH, FRAME, -.27)
            if f:
                w.box(c, sill-.16, wide+.3, .2, .16, TRIM, .08)
    if m.detail:
        w.panel(w.length/2, z, w.length, TOP-z, w.paint, 0)
        # Banded brickwork of the second floor: joints stop at the windows.
        for j in range(8):
            y = 6.0+j*.44
            if y < FLOORS[0]+HIGH:
                s = 0
                for c in centres+[None]:
                    e = w.length if c is None else c-wide/2
                    w.panel((s+e)/2, y, e-s, .08, SHADE, .035)
                    s = None if c is None else c+wide/2
            else:
                w.panel(w.length/2, y, w.length, .08, SHADE, .035)


def course(m, z, h, out, paint, start=0.):
    """A mitred projecting band around both street fronts."""
    a = [(X0-out, Y1), (X0-out, Y0-out), (X1, Y0-out)]
    b = [(X0-start, Y1), (X0-start, Y0-start), (X1, Y0-start)]
    for i in (0, 1):
        m.quad((*a[i], z), (*a[i+1], z), (*a[i+1], z+h), (*a[i], z+h), paint)
        m.quad((*a[i], z+h), (*a[i+1], z+h), (*b[i+1], z+h), (*b[i], z+h), paint)
        m.quad((*b[i], z), (*b[i+1], z), (*a[i+1], z), (*a[i], z), SHADE)
    for i, k in ((0, 1), (2, 0)):       # the two ends at the party walls
        p, q = (a[i], b[i]) if k == 0 else (b[i], a[i])
        m.quad((*p, z), (*q, z), (*q, z+h), (*p, z+h), paint)


def corbels(w, z, h, wide, out, step):
    n = round(w.length/step)
    for i in range(n):
        s = w.length*(i+.5)/n
        a, b = s-wide/2, s+wide/2
        p, q = w.pt, w.model.quad
        w.panel(s, z, wide, h, TRIM, out)
        q(p(a, z, 0), p(a, z, out), p(a, z+h, out), p(a, z+h, 0), TRIM)
        q(p(b, z, out), p(b, z, 0), p(b, z+h, 0), p(b, z+h, out), TRIM)


def awning(m, path, z, drop, out, ends):
    """Sloping canvas with a short valance along a street front or around the corner."""
    for (a, b), (c, d) in zip(path, path[1:]):
        m.quad((*b, z), (*d, z), (*c, z+drop), (*a, z+drop), AWNING)
        m.quad((*b, z-.28), (*d, z-.28), (*d, z), (*b, z), AWNING)
        m.quad((*a, z+drop-.05), (*c, z+drop-.05), (*d, z-.05), (*b, z-.05), "24513f")
    for i, flip in ends:
        a, b = path[i]
        t = [(*a, z), (*b, z), (*a, z+drop)]
        m.tri(*(t[::-1] if flip else t), AWNING)


def escape(m, x0, x1, ladder):
    """Fire escape: three iron balconies, inclined stairs, and a gooseneck to the roof."""
    y = Y0-1.0
    for f, z in enumerate((5.7, 9.3, 13.0)):
        m.box((x0+x1)/2, Y0-.52, z, x1-x0, .96, .09, IRON)
        if not m.detail:
            continue
        for h in (.5, 1.0):
            for a, b in (((x0, Y0), (x0, y)), ((x0, y), (x1, y)), ((x1, y), (x1, Y0))):
                m.wire((*a, z+h), (*b, z+h), .025, IRON)
        n = 9
        for i in range(n+1):
            x = x0+(x1-x0)*i/n
            m.wire((x, y, z), (x, y, z+1), .016, IRON)
        for x in (x0+.15, x1-.15):      # brackets
            m.wire((x, y+.1, z), (x, Y0, z-.8), .03, IRON)
        if f < 2:
            up = (9.3, 13.0)[f]
            for o in (.3, .75):
                m.beam((x1-.7, Y0-o, z+.1), (x0+1.5, Y0-o, up), .035, IRON, 4)
            for i in range(1, 11):
                t = i/11
                x, h = x1-.7+(x0+2.2-x1)*t, z+.1+(up-z-.1)*t
                m.wire((x, Y0-.3, h), (x, Y0-.75, h), .025, IRON)
    if not m.detail:
        return
    for x in (x1-.75, x1-.3):
        m.wire((x, Y0-.62, 13), (x, Y0-.62, 19.6), .028, IRON)
        m.wire((x, Y0-.62, 19.6), (x, Y0+.5, 19.6), .028, IRON)
        m.wire((x, Y0+.5, 19.6), (x, Y0+.5, ROOF), .028, IRON)
        if ladder:
            m.wire((x, Y0-1.02, 5.7), (x, Y0-1.02, 2.7), .03, IRON)
    for i in range(12):
        z = 13.4+i*.5
        m.wire((x1-.75, Y0-.62, z), (x1-.3, Y0-.62, z), .018, IRON)


def deck(m, x0, y0, x1, y1):
    """Timber equipment platform with a rail, as seen on both ends of the roof."""
    m.box((x0+x1)/2, (y0+y1)/2, ROOF, x1-x0, y1-y0, .2, "b9a582", bottom=False)
    if m.detail:
        ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
        for a, b in zip(ring, ring[1:]+ring[:1]):
            for h in (.65, 1.15):
                m.wire((*a, ROOF+h), (*b, ROOF+h), .03, "c9bb9d")
            n = 4
            for i in range(n):
                x, y = (a[k]+(b[k]-a[k])*i/n for k in (0, 1))
                m.wire((x, y, ROOF), (x, y, ROOF+1.15), .03, "c9bb9d")


def build(m):
    second = m.wall((X0, Y1), (X0, Y0))
    howard = m.wall((X0, Y0), (X1, Y0))
    second.paint = howard.paint = TAN

    # Shops. Brick piers, low brick bulkheads, one open passage on Howard.
    lamp = window("d8a870")
    fronts = ((second, [(4.025*(i+.5), 3.25, (SHOP, lamp, SHOP, STEEL)[i]) for i in range(4)]),
              (howard, [(4.05*(i+.5), 3.3, (STEEL, SHOP, lamp, SHOP)[i]) for i in range(4)]
               + [(17.75, 2.6, "332d29")]
               + [(19.35+3.6*(i+.5), 2.95, (lamp, SHOP, SHOP)[i]) for i in range(3)]))
    for w, holes in fronts:
        w.panel(w.length/2, -1, w.length, 1.05, BASE, 0)
        if m.detail:
            openings(m, w, .05, 3.85, holes, .4)
            for c, wide, paint in holes:
                if paint in (SHOP, lamp):
                    w.box(c, .05, wide, .2, .55, BASE, -.3)
                    for t in (-1/6, 1/6):
                        w.panel(c+t*wide, .6, .09, 3.3, FRAME, -.35)
                    w.panel(c, 2.75, wide, .1, FRAME, -.34)
                elif paint == STEEL:
                    for i in range(1, 9):       # folding gate
                        w.panel(c-wide/2+wide*i/9, .05, .05, 3.2, IRON, -.36)
        else:
            w.panel(w.length/2, .05, w.length, 3.85, TAN, 0)
            for c, wide, paint in holes:
                w.panel(c, .5, wide, 3.2, paint, .06)

    upper(m, second, "2nd", 4, 2.2)
    upper(m, howard, "howard", 8, 2.1)

    # Two corbelled string courses and the stepped cornice.
    course(m, 4.95, .2, .16, TRIM)
    course(m, 9.55, .2, .16, TRIM)
    course(m, 17.1, .22, .2, TRIM)
    course(m, 17.62, .28, .34, TRIM)
    course(m, 17.9, .3, .5, TRIM)
    if m.detail:
        for w in (second, howard):
            corbels(w, 4.75, .2, .2, .11, .46)
            corbels(w, 9.35, .2, .2, .11, .46)
            corbels(w, 17.32, .3, .24, .27, .46)

    # Party walls, rear wing, parapets and roof.
    ring = [(X0, Y0), (X1, Y0), (X1, Y2), (XW, Y2), (XW, Y1), (X0, Y1)]
    t = .4
    inner = [(X0+t, Y0+t), (X1-t, Y0+t), (X1-t, Y2-t), (XW+t, Y2-t), (XW+t, Y1-t), (X0+t, Y1-t)]
    for a, b in zip(ring[1:], ring[2:]):
        m.quad((*a, -1), (*b, -1), (*b, TOP), (*a, TOP), COMMON)
    for a, b in zip(inner, inner[1:]+inner[:1]):
        m.quad((*b, ROOF), (*a, ROOF), (*a, TOP), (*b, TOP), COMMON)
    m.cap(ring, TOP, "b8b2a6", [inner])
    m.cap(inner, ROOF, "85878a")
    for w, bays in ((m.wall((X1, Y2), (XW, Y2)), 2), (m.wall((XW, Y2), (XW, Y1)), 2)):
        for f, sill in enumerate(FLOORS):
            if w.sn < -.5 and not f:
                continue
            w.row(bays, sill, 1.9, 1.15, DARK, 1.1, .05)
            if m.detail:
                w.row(bays, sill+.92, .08, 1.15, FRAME, 1.1, .08)
                w.row(bays, sill-.14, .14, 1.35, TRIM, 1.1, .07)

    # Canvas awnings. The first turns the corner, the second starts past the passage.
    o = .95
    awning(m, [((X0, Y1), (X0-o, Y1)), ((X0, Y0), (X0-o, Y0-o)), ((-.3, Y0), (-.3, Y0-o))],
           3.4, 1.25, o, [(0, False), (2, True)])
    awning(m, [((2.8, Y0), (2.8, Y0-o)), ((X1, Y0), (X1, Y0-o))],
           3.4, 1.25, o, [(0, False), (1, True)])

    escape(m, -12.7, -9.1, False)
    escape(m, 8.8, 12.7, True)
    # Single balcony beside the neighbour on Second.
    m.box(X0-.52, 5.15, 5.7, .96, 2.6, .09, IRON)
    if m.detail:
        for h in (.5, 1.0):
            m.wire((X0-1, 3.85, 5.7+h), (X0-1, 6.45, 5.7+h), .025, "d8d5cc")
            for y in (3.85, 6.45):
                m.wire((X0-1, y, 5.7+h), (X0, y, 5.7+h), .025, "d8d5cc")
        for i in range(8):
            y = 3.85+2.6*i/7
            m.wire((X0-1, y, 5.7), (X0-1, y, 6.7), .016, "d8d5cc")
        # Blank sign box on the corner.
        m.box(X0-.28, Y0-.28, 9.8, .5, .5, 1.35, "8b9097")

    # Roof equipment at surveyed positions.
    deck(m, -14.9, -6.7, -8.9, 2.7)
    deck(m, 8.1, 8.5, 12.9, 14.4)
    for x, y in ((-13.4, -4.3), (-10.4, -4.3), (11.1, 12.4)):
        m.column(x, y, ROOF+.2, 1.12, 3.95, "ddd9ce", 14 if m.detail else 8)
    # Stair and lift house against the parapet, with a lean-to roof.
    m.prism([(-3.1, 3.7), (3.4, 3.7), (3.4, 6.1), (-3.1, 6.1)], ROOF, 20.4, "a5a19a", "96989a")
    m.box(2.7, -4.4, ROOF, 2.9, 2.7, 1.95, metal("a9adae"), bottom=False)
    m.box(-6.9, -4.1, ROOF, 2.2, 1.7, 1.65, metal("b7bab9"), bottom=False)
    m.box(8.6, 7.1, ROOF, 1.6, 1.8, 1.6, metal("a9adae"), bottom=False)
    if m.detail:
        for i in (0, 1):                # six small roof lights
            for j in (0, 1, 2):
                m.box(-1.2+i*1.6, -6.4+j*1.2, ROOF, 1.1, .9, .65, "a7a9a8",
                      top=glass("71858e"), bottom=False)
        m.column(2.7, -4.4, 19.65, .85, .25, "4f5558", 12)
        for x, y, s, h in ((-2.9, -6.1, 1.1, 1.0), (4.7, -7.4, 1.1, .8), (12.2, 4.7, .9, 1.1),
                           (-2.6, .1, 1.5, .6), (5.4, 4, .7, .7)):
            m.box(x, y, ROOF, s, s, h, metal("9a9fa0"), bottom=False)
    for x in (-.7, .5):             # masts at the stair house
        m.wire((x, 3.9, 20.4), (x, 3.9, 24.4), .06, "b9bcbc")
    # Pale cable tray linking the two platforms.
    tray = [(-14, -1.8), (-13.4, 1), (-3, 1), (6.5, 4.3), (8.9, 4.9), (10.3, 8.5)]
    for (a, b), (c, d) in zip(tray, tray[1:]):
        m.beam((a, b, ROOF+.42), (c, d, ROOF+.42), .17, "d9dad7", 4)
