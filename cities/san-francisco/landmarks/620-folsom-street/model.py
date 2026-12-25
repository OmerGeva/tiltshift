"""620 Folsom Street, a three-storey 1922 loft building. Local metres.

-Y faces Folsom Street, +Y faces the rear passage. Zero is the sidewalk at the
middle of the front. See source.json for measurements and estimates.
"""
from art import glass, metal, rectangle, warm, window

PLACE = dict(name="620 Folsom Street", at=[-122.3975807, 37.7852707], angle=45,
             group="building", order=95, view=[0, -5, 6, 19.2, 52, -25], detail=62,
             replace=[[[-19.2, -18.8], [18.4, -18.8], [18.4, 18], [-19.2, 18]]])

X0, X1, FRONT, REAR = -20.4, 19.3, -19.65, 18.8
ROOF, TOP, FOOT = 13.45, 14.5, -3
RECESS = .38
PIERS = (-19.95, -14.6, -9.2, -3.9, 1.7, 7.2, 12.75, 18.5)     # bay lines
FLOORS = ((1.25, 4.55), (5.35, 8.55), (9.3, 12.65))            # sill, head
ENTRY = 3

WALL, TRIM, SHADE = "d9d3c5", "e6e1d5", "b9b3a5"
MEMBRANE, COPING = "dedbd2", "ece9e1"
PANE, DEEP = glass("596b71"), glass("48595f")
FRAME, IRON = metal("3d4344"), metal("4a4d4c")
UNIT, DUCT = metal("b4b9b8"), metal("c8cbc8")

# Occupied sashes as (floor, bay, column), shared by both levels of detail.
LIT = {"front": {(0, 1, 2), (0, 5, 0), (0, 5, 1), (1, 0, 1), (1, 4, 2), (1, 4, 3),
                 (2, 2, 0), (2, 5, 3), (2, 6, 1)},
       "rear": {(0, 4, 1), (1, 1, 2), (1, 5, 0), (2, 2, 3), (2, 3, 0)}}


def build(m):
    fine = m.detail

    def facade(name, a, b, lines):
        """A concrete frame with real reveals around broad steel sashes."""
        wall = m.wall(a, b)
        size = wall.length

        def skin(s, e, lo, hi, out=0., paint=WALL):
            wall.panel((s+e)/2, lo, e-s, hi-lo, paint, out)

        gaps = [(p+.62, q-.62) for p, q in zip(lines, lines[1:])]
        ends = [0] + [v for g in gaps for v in g] + [size]
        for s, e in zip(ends[::2], ends[1::2]):
            skin(s, e, FOOT, TOP)
        for bay, (s, e) in enumerate(gaps):
            entry = name == "front" and bay == ENTRY
            levels = [FOOT] + [z for f in FLOORS for z in f] + [TOP]
            if entry:
                levels[1] = 0
            for lo, hi in zip(levels[::2], levels[1::2]):
                skin(s, e, lo, hi)
            for floor, (lo, hi) in enumerate(FLOORS):
                back = -RECESS
                if entry and floor == 0:
                    lo, back = 0, -1.9
                # Sill, head and jambs carry the depth of the wall.
                for z, up in ((lo, True), (hi, False)):
                    ring = [wall.pt(s, z), wall.pt(e, z), wall.pt(e, z, back), wall.pt(s, z, back)]
                    m.quad(*(ring if up else ring[::-1]), TRIM if up else SHADE)
                m.quad(wall.pt(s, lo), wall.pt(s, lo, back), wall.pt(s, hi, back), wall.pt(s, hi), SHADE)
                m.quad(wall.pt(e, lo, back), wall.pt(e, lo), wall.pt(e, hi), wall.pt(e, hi, back), SHADE)
                skin(s, e, lo, hi, back, DEEP if floor == 0 else PANE)
                wide = (e-s)/4
                if entry and floor == 0:
                    wall.panel((s+e)/2, .05, wide*2-.1, 2.5, warm("b8a47d"), back+.05)
                    for k in range(5):
                        if fine or k in (1, 3):
                            wall.panel(s+wide*k, lo, .1, hi-lo, FRAME, back+.09)
                    wall.panel((s+e)/2, 2.6, e-s, .12, FRAME, back+.09)
                    continue
                for col in range(4):
                    if (floor, bay, col) in LIT[name]:
                        tint = warm("a99a78") if (bay+col) % 3 else window("84928f")
                        wall.panel(s+wide*(col+.5), lo+.06, wide-.08, hi-lo-.12, tint, back+.045)
                # The laser survey shows a transom about 1.95 m over the sill.
                wall.panel((s+e)/2, lo+1.9, e-s, .1, FRAME, back+.09)
                if fine:
                    for k in range(1, 4):
                        wall.panel(s+wide*k, lo, .08 if k != 2 else .13, hi-lo, FRAME, back+.09)
                    wall.panel((s+e)/2, lo, e-s, .08, FRAME, back+.09)
                    wall.panel((s+e)/2, hi-.08, e-s, .08, FRAME, back+.09)
        return wall, gaps

    front, bays = facade("front", (X0, FRONT), (X1, FRONT), [p-X0 for p in PIERS])
    facade("rear", (X1, REAR), (X0, REAR), [X1-p for p in PIERS[::-1]])

    # Plain party walls and the low parapet around the roof.
    outer = [(X0, FRONT), (X1, FRONT), (X1, REAR), (X0, REAR)]
    inner = [(X0+.4, FRONT+.65), (X1-.7, FRONT+.65), (X1-.7, REAR-.7), (X0+.4, REAR-.7)]
    for a, b in ((outer[1], outer[2]), (outer[3], outer[0])):
        wall = m.wall(a, b)
        wall.panel(wall.length/2, FOOT, wall.length, TOP-FOOT, WALL, 0)
    m.cap(outer, TOP, COPING, [inner[::-1]])
    m.prism(inner[::-1], ROOF, TOP, WALL, cap=False)
    m.cap(inner, ROOF, MEMBRANE)

    # The street cornice reaches out 0.45 m. A thin moulding runs below it.
    mid = front.length/2
    front.box(mid, 14.08, front.length, .5, .46, TRIM, .22, COPING)
    if fine:
        front.box(mid, 13.8, front.length-.1, .28, .28, SHADE, .13)
        front.box(mid, 12.92, front.length-.1, .12, .16, TRIM, .05)
        front.box(mid, 4.83, front.length-.1, .12, .18, TRIM, .05)
        for s, e in bays:
            for lo, _ in FLOORS[1:]:
                front.box((s+e)/2, lo-.16, e-s+.2, .16, .16, TRIM, .07)

    # Two iron fire escapes, placed from the survey returns.
    def landing(x0, x1, z, gap=None):
        y, d = FRONT-.62, 1.2
        spans = [(x0, x1)] if gap is None else [(x0, gap[0]), (gap[1], x1)]
        for a, b in spans:
            m.box((a+b)/2, y, z-.1, b-a, d, .1, IRON)
        if gap:
            m.box(sum(gap)/2, FRONT-.24, z-.1, gap[1]-gap[0], .44, .1, IRON)
        edge = FRONT-1.2
        for h in ((.5, 1.02) if fine else (1.0,)):
            m.box((x0+x1)/2, edge, z+h, x1-x0, .06, .06, IRON)
            for x in (x0+.03, x1-.03):
                m.box(x, y, z+h, .06, d, .06, IRON)
        if fine:
            n = round((x1-x0)/.5)
            for i in range(n+1):
                x = x0+.03+(x1-x0-.06)*i/n
                m.box(x, edge, z, .045, .045, 1.02, IRON, top=False, bottom=False)

    def stair(xa, za, xb, zb):
        for y in (FRONT-.62, FRONT-1.14):
            m.beam((xa, y, za), (xb, y, zb), .055, IRON, 4)
        if fine:
            for i in range(1, 13):
                t = i/13
                m.box(xa+(xb-xa)*t, FRONT-.88, za+(zb-za)*t, .24, .5, .04, IRON, bottom=False)
            m.beam((xa, FRONT-1.16, za+.95), (xb, FRONT-1.16, zb+.95), .03, IRON, 4)

    landing(-19.7, -9.8, 9.2, (-13.3, -10.8))
    landing(-19.7, -9.8, 5.05, (-13.0, -10.8))
    stair(-10.9, 9.15, -13.3, 5.05)
    landing(7.9, 12.4, 9.2, (9.1, 11.2))
    landing(11.3, 17.9, 5.05)
    stair(9.1, 9.15, 11.6, 5.05)

    # Roof. A low fire wall divides it, with skylights and plant either side.
    m.box(2.1, 8.6, ROOF-.02, .42, 18.9, .72, COPING, bottom=False)
    m.box(1.95, -16.3, ROOF-.02, .42, 5.3, .72, COPING, bottom=False)

    for x, y, w, d, top in ((-7.7, 6.45, 2.1, 3.1, 15.35), (-7.7, -1.75, 2.1, 3.1, 15.5),
                            (5.6, 9.2, 2.2, 3.1, 15.2), (5.5, -7.35, 2.2, 3.1, 15.35),
                            (-1.35, 9.35, 1.5, 2.3, 14.15), (10.35, 3.6, 1.5, 2.5, 14.3),
                            (10.35, -4.7, 1.7, 2.5, 14.4)):
        curb = max(ROOF+.35, top-.55)
        m.box(x, y, ROOF-.02, w, d, curb-ROOF+.02, SHADE, top=False, bottom=False)
        ridge = rectangle(x, y, .16, d-w*.7)
        m.prism(rectangle(x, y, w, d), curb, top, glass("8ba2a6"), roof=ridge)

    for x, y, w, d, top, paint in (
            (-1.55, 5.25, 5.5, 2.7, 15.48, UNIT), (-2.65, -4.45, 5.6, 2.8, 15.7, UNIT),
            (6.35, 1.35, 5.6, 2.6, 15.6, UNIT), (-2.35, .4, 2.5, 6.1, 16.1, DUCT),
            (5.65, 5.65, 3.6, 1.45, 15.55, DUCT), (6.8, 3.7, 1.35, 2.2, 15.55, DUCT),
            (.2, -9.95, 3.8, 3.7, 15.85, WALL), (-2.55, -10.85, 1.7, 2.1, 15.85, WALL),
            (4.85, -11.5, 5.9, 3.0, 16.33, WALL)):
        m.box(x, y, ROOF-.02, w, d, top-ROOF+.02, paint, top=COPING, bottom=False)
    for x, y, r, top in ((-1.95, -9.9, .28, 17.0), (-1.95, -11.1, .28, 16.9), (1.05, -4.8, .5, 16.25),
                         (11.1, -.55, .5, 15.05), (1.2, -7.3, .45, 14.75)):
        m.column(x, y, ROOF, r, top-ROOF, DUCT, 8 if fine else 5)
    if fine:
        for x, y in ((.6, 3.6), (.6, 1.4), (.6, -.9), (-.45, 2.4), (-.45, -1.5)):
            m.box(x, y, ROOF, 1.1, .9, .75, UNIT, bottom=False)
        for z in (.45, .8):
            m.box(1.95, -13.95, ROOF+z, 3.6, .22, .14, DUCT)
        for z in (15.55, 15.72):                       # fans on the big units
            m.column(-2.65-1.3 if z > 15.6 else 5.0, -4.45 if z > 15.6 else 1.35, z, .75, .12, FRAME, 10)
        for y in (11.6, 13.2):                         # conduit runs
            for x0, x1 in ((-3.8, 1.2), (4.2, 8.4)):
                m.box((x0+x1)/2, y, ROOF, x1-x0, .12, .14, DUCT, bottom=False)
