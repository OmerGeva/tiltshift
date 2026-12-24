"""200 Sansome Street (American International Building). Metres. See source.json."""
from art import ashlar, brick, glass, metal, window

PLACE = dict(name="200 Sansome Street", at=[-122.4007213, 37.7922909], angle=9.13,
             group="building", order=81, detail=54,
             view=[0, 0, 31, 18.95, 56, 50],
             replace=[[[-12.0, -6.5], [12.0, -6.5], [11.8, 6.6], [8.0, 6.7],
                       [7.8, 5.0], [0.0, 5.0], [0.0, 7.0], [-12.1, 7.0]]])

W, E, S, N = -12.25, 12.1, -6.72, 7.2      # street faces and party walls
D = .4                                      # depth of the window reveals
BELT, FLOOR, SHAFT, UPPER = 13.5, 3.3, 11, 3
ARCADE = BELT + SHAFT*FLOOR                 # terra-cotta upper stage begins
FRIEZE = ARCADE + UPPER*FLOOR
ROOF, TOP = 60.9, 62.55

BRICK, STONE = brick("aaa194"), ashlar("cbc4b6")
TERRA, SHADE = "d5cebf", "9d9587"
PANE, SHOP = glass("37424f"), glass("2b343c")
IRON = metal("c5bda9")
# centre along the wall, opening width, number of sashes
PINE = [(2.3, 2.1, 2)] + [(12.175+x, 2.9, 3) for x in (-6.15, -2.05, 2.05, 6.15)] + [(22.05, 2.1, 2)]
SANSOME = [(2.4, 2.1, 2), (6.96, 2.9, 3), (11.52, 2.1, 2)]
CURVE = [(-1, 0), (-.93, .36), (-.72, .64), (-.4, .84), (0, 1), (.4, .84), (.72, .64), (.93, .36), (1, 0)]


def slab(w, a, b, lo, hi, back, front, paint, left=True, right=True, top=False, bottom=False):
    """Raised piece of facade with only its exposed faces."""
    p, q = w.pt, w.model.quad
    q(p(a, lo, front), p(b, lo, front), p(b, hi, front), p(a, hi, front), paint)
    if left:
        q(p(a, lo, back), p(a, lo, front), p(a, hi, front), p(a, hi, back), paint)
    if right:
        q(p(b, lo, front), p(b, lo, back), p(b, hi, back), p(b, hi, front), paint)
    if top:
        q(p(a, hi, front), p(b, hi, front), p(b, hi, back), p(a, hi, back), paint)
    if bottom:
        q(p(a, lo, back), p(b, lo, back), p(b, lo, front), p(a, lo, front), paint)


def occupied(side, floor, bay, sash):
    return (side*37 + floor*53 + bay*29 + sash*17 + floor*bay*7 + floor*floor*3) % 23 < 3


def sashes(m, w, side, floor, bay, s, width, count, z, height):
    """Dark opening plus the same few occupied rooms at both scales."""
    w.panel(s, z, width, height, PANE, -.3)
    step = width/count
    for i in range(count):
        x = s - width/2 + step*(i+.5)
        if occupied(side, floor, bay, i):
            tint = window(("8b7a5f", "857a69", "7a6d59")[(floor+bay+i) % 3])
            w.panel(x, z+.08, step-.36, height-.16, tint, -.25)
    if m.detail:
        w.panel(s, z+height*.5, width, .09, SHADE, -.21)


def arch(m, w, s, width, side, bay):
    spring, rise, top = 7.1, 1.6, 9.1
    half = width/2
    pts = [(s+half*u, spring+rise*v) for u, v in CURVE]
    w.panel(s, .5, width, 3.7, SHOP, -.3)
    w.panel(s, 4.2, width, 1.15, "343638", -.26)
    w.panel(s, 5.35, width, spring+rise-5.35, PANE, -.3)
    w.panel(s, 0, width, .5, SHADE, -.2)
    for i in range(2):                      # partial shop lighting, broken by dark glass
        if (bay+i+side) % 3 == 0:
            w.panel(s+(i-.5)*half, 1.1, half*.62, 2.4, window("8d7a5e"), -.24)
    for (x, z), (x2, z2) in zip(pts, pts[1:]):
        m.quad(w.pt(x, z), w.pt(x2, z2), w.pt(x2, top), w.pt(x, top), STONE)
        if m.detail:
            m.quad(w.pt(x, z, -D), w.pt(x2, z2, -D), w.pt(x2, z2), w.pt(x, z), TERRA)
            o = lambda a, b: (s+(a-s)*1.13, spring+(b-spring)*1.17)
            (a, c), (a2, c2) = o(x, z), o(x2, z2)
            m.quad(w.pt(x, z, .13), w.pt(x2, z2, .13), w.pt(a2, c2, .13), w.pt(a, c, .13), TERRA)
            m.quad(w.pt(a, c, .13), w.pt(a2, c2, .13), w.pt(a2, c2, 0), w.pt(a, c, 0), TERRA)
    if m.detail:
        for t in (-1/6, 1/6) if width > 2.5 else (0,):
            w.panel(s+t*width, 5.35, .13, 2.9, TERRA, -.2)
        w.panel(s, 6.85, width, .12, TERRA, -.19)


def facade(m, w, bays, side):
    """Grey-buff brick shaft between a stone arcade and a pale Gothic crown."""
    corner_l, corner_r = side != 0, side != 1
    stops = [0] + [v for s, width, _ in bays for v in (s-width/2, s+width/2)] + [w.length]
    piers = list(zip(stops[::2], stops[1::2]))
    for j, (a, b) in enumerate(piers):
        first, last = j == 0, j == len(piers)-1
        ends = dict(left=not first or corner_l, right=not last or corner_r)
        slab(w, a, b, -3, BELT, -D, 0, STONE, **ends)
        slab(w, a, b, BELT, ARCADE, -D, 0, BRICK, **ends)
        slab(w, a, b, ARCADE, FRIEZE, -D, 0, STONE, **ends)
        if not first and not last:          # pinnacled pilasters start on corbels
            x = (a+b)/2
            slab(w, x-.27, x+.27, ARCADE-1.5, TOP-.55, 0, .3, TERRA, top=True, bottom=True)
            if m.detail:
                slab(w, x-.43, x+.43, ARCADE-1.0, ARCADE-.5, 0, .44, TERRA, top=True, bottom=True)
                slab(w, x-.42, x+.42, FRIEZE-.35, FRIEZE+.1, 0, .42, TERRA, top=True, bottom=True)
                slab(w, x-.13, x+.13, TOP-.55, TOP-.02, 0, .24, TERRA, top=True)
        if m.detail:                        # square bosses in the belt
            x = (a+b)/2
            slab(w, x-.33, x+.33, BELT-1.02, BELT-.38, 0, .09, SHADE, top=True)
            w.panel(x, BELT-.86, .34, .34, TERRA, .13)

    for bay, (s, width, count) in enumerate(bays):
        a, b = s-width/2, s+width/2
        arch(m, w, s, width, side, bay)
        slab(w, a, b, 9.1, 9.95, -D, -.06, STONE, False, False, True)
        sashes(m, w, side, 2, bay, s, width, count, 9.95, 2.4)
        slab(w, a, b, 12.35, BELT, -D, 0, STONE, False, False, False, True)
        if m.detail:
            if count == 3:                  # pierced tracery below the third floor
                for i in range(6):
                    x = a+width*(i+.5)/6
                    w.panel(x, 9.27, .3, .5, "6d665a", -.02)
            for i in range(1, count):
                w.panel(a+width*i/count, 9.95, .14, 2.4, TERRA, -.18)
        for floor in range(SHAFT+UPPER):
            z = BELT+floor*FLOOR
            pale = count == 3 or floor >= SHAFT
            slab(w, a, b, z, z+1.03, -D, -.17, TERRA if pale else BRICK,
                 False, False, True, floor > 0)
            sashes(m, w, side, floor+3, bay, s, width, count, z+1.03, FLOOR-1.03)
            if m.detail and pale:           # blind arcade cut into each spandrel
                n = 7 if count == 3 else 4
                for i in range(n):
                    w.panel(a+width*(i+.5)/n, z+.22, width/n*.46, .58, SHADE, -.13)
            if m.detail and floor in (SHAFT-1, SHAFT+UPPER-1):
                step = width/count          # shallow arched window heads
                for i in range(count):
                    x, h = a+step*i, z+FLOOR
                    for u, v, q in ((x, x+step*.5, x), (x+step, x+step, x+step*.5)):
                        m.tri(w.pt(u, h-.62, -.12), w.pt(v, h, -.12), w.pt(q, h, -.12), TERRA)
        for i in range(1, count):           # continuous mullions
            x, half = a+width*i/count, .13 if count == 3 else .24
            if m.detail:
                slab(w, x-half, x+half, BELT, FRIEZE, -.3, -.05, TERRA if count == 3 else BRICK)
            else:
                w.panel(x, BELT, half*2, FRIEZE-BELT, TERRA if count == 3 else BRICK, -.05)

    ends = dict(left=corner_l, right=corner_r)
    slab(w, 0, w.length, FRIEZE, TOP, -D, 0, STONE, top=True, bottom=True, **ends)
    p = w.pt                                # inside face of the parapet
    m.quad(p(w.length-(D if side else 0), ROOF, -D), p(0 if side else D, ROOF, -D),
           p(0 if side else D, TOP, -D), p(w.length-(D if side else 0), TOP, -D), STONE)
    slab(w, 0, w.length, BELT-.28, BELT+.12, 0, .24, TERRA, True, True, True, True)
    slab(w, 0, w.length, TOP-.3, TOP, 0, .2, TERRA, True, True, True, True)
    if m.detail:
        slab(w, 0, w.length, FRIEZE+.12, FRIEZE+.36, 0, .16, TERRA, True, True, True, True)
        for s, width, count in bays:        # quatrefoil roundels simplified to rings
            for i in range(count if count == 3 else 1):
                x = s+(i-(1 if count == 3 else 0))*.87
                for r, tint, out in ((.39, TERRA, .07), (.27, "81796a", .11)):
                    centre = w.pt(x, 61.25, out)
                    ring = [w.pt(x+r*c, 61.25+r*q, out) for c, q in
                            ((1, 0), (.707, .707), (0, 1), (-.707, .707), (-1, 0), (-.707, -.707), (0, -1), (.707, -.707))]
                    for j in range(8):
                        m.tri(centre, ring[j], ring[(j+1) % 8], tint)


def escape(m, w):
    """Pale iron fire escape on Pine. Survey returns place it at x 4.7 to 9.4."""
    levels = [5.4, 9.5] + [BELT+.55+i*FLOOR for i in range(13)]
    for j, z in enumerate(levels):
        a, b = 4.75-W, 9.4-W
        if j >= len(levels)-2:
            a = 1.75-W
        slab(w, a, b, z, z+.12, .02, .85, IRON, True, True, True, True)
        if not m.detail:
            w.panel((a+b)/2, z+.82, b-a, .1, IRON, .85)
            continue
        for h in (.5, .95):
            m.beam(w.pt(a, z+h, .82), w.pt(b, z+h, .82), .025, IRON, 3)
            for s in (a, b):
                m.beam(w.pt(s, z+h, .05), w.pt(s, z+h, .82), .025, IRON, 3)
        n = round((b-a)/.78)
        for i in range(n+1):
            s = a+(b-a)*i/n
            m.beam(w.pt(s, z, .82), w.pt(s, z+.95, .82), .02, IRON, 3)
        if j+1 < len(levels):
            up = levels[j+1]
            for off in (.32, .7):
                m.beam(w.pt(6.0-W, z+.1, off), w.pt(8.4-W, up, off), .045, IRON, 3)


def flags(m, w):
    """Two plain cloth flags and the blank entrance canopy on Sansome."""
    s = 2.4
    slab(w, s-1.65, s+1.65, 3.55, 4.25, 0, 2.7, "264b3d", True, True, True, True)
    for x, state in ((s-1.75, True), (s+1.75, False)):
        m.beam(w.pt(x, 6.3, 0), w.pt(x, 8.0, 2.6), .055, metal("d8d6cb"), 4)
        rows = (("b7473f", 1), ("eeeae0", 8)) if state else tuple(
            (("b84740", "eeeae0")[i % 2], 1) for i in range(7))
        total, k = sum(r[1] for r in rows), 0
        def cloth(u, v, off=0):
            return (*w.xy(x+off, .8+1.6*u), 6.82+1.05*u - 2.0*(1-v))
        for tint, amount in rows:
            v, v2 = k/total, (k+amount)/total
            k += amount
            for off, turn in ((.02, 1), (-.02, -1)):
                m.quad(*[cloth(u, q, off) for u, q in ((0, v), (1, v), (1, v2), (0, v2))][::turn], tint)
        if not state:
            for off, turn in ((.05, 1), (-.05, -1)):
                m.quad(*[cloth(u, q, off) for u, q in ((0, .46), (.45, .46), (.45, 1), (0, 1))][::turn], "36486f")


def roof(m):
    deck = "d3cbb8"
    x0, y0 = W+D, S+D
    # Survey: lower northeast deck at 58.6 m, main deck at 60.9 m, open light well.
    lower = [(x0, y0), (E, y0), (E, N), (8.2, N), (8.2, 5.9), (4.5, 5.9), (4.5, N), (x0, N)]
    m.sides(lower, -3, lower, 58.6, BRICK)
    m.cap([(9.3, -1), (E, -1), (E, N), (9.3, N)], 58.6, deck)
    main = [(x0, y0), (E, y0), (E, -1), (9.3, -1), (9.3, N), (8.2, N), (8.2, 5.9), (4.5, 5.9), (4.5, N), (x0, N)]
    m.prism(main, 58.6, ROOF, BRICK, deck)
    t = .3
    for x, y, w, d, z in (((x0+4.5)/2, N-t/2, 4.5-x0, t, ROOF), (E-t/2, (y0-1)/2, t, -1-y0, ROOF),
                          (E-t/2, (N-1)/2, t, N+1, 58.6), ((9.3+E-t)/2, N-t/2, E-t-9.3, t, 58.6)):
        m.box(x, y, z, w, d, TOP-z, BRICK, top=TERRA, bottom=False)
    # Penthouse, stair bulkhead and small equipment stay in the overview.
    m.box(-3.55, 4.4, ROOF, 9.9, 5.0, 64.4-ROOF, "cbbfa8", top="ddd7c9", bottom=False)
    m.box(6.4, 5.1, ROOF, 4.2, 1.5, 62.75-ROOF, "c5b9a3", top="d8d1c1", bottom=False)
    m.box(-3.75, 6.2, 64.4, .9, .9, 1.3, metal("aeb1ad"), bottom=False)
    for y in (2.7, 3.6):
        m.box(1.65, y, ROOF, .3, .35, 65.7-ROOF, metal("bcbdb6"), bottom=False)
    m.box(-6.5, -2.8, ROOF, 2.2, 1.5, 1.05, metal("b2b5af"), bottom=False)
    m.box(4.2, -2.3, ROOF, 1.7, 1.7, .95, metal("a8aca8"), bottom=False)
    if m.detail:
        m.box(-3.55, 1.87, ROOF+.05, .95, .06, 2.05, "68675f", bottom=False)
        for x in (-9.5, -2.0, 1.0, 7.5):
            m.column(x, -4.2, ROOF, .16, .7, metal("9da19f"), 6)
        for x in (-7.2, -5.6):
            m.box(x, 4.2, 64.4, .9, .9, .5, metal("a9ada9"), bottom=False)


def party_walls(m):
    """Restrained secondary windows above the neighbours. Estimated layout."""
    for side, (w, places, first) in enumerate((
            (m.wall((E, S), (E, N)), (3.2, 5.2, 9.8), 8),
            (m.wall((4.5, N), (W, N)), (3.2, 7.4, 12.6), 3))):
        for floor in range(first, 14):
            for i, s in enumerate(places):
                z = BELT+floor*FLOOR+1.05
                w.panel(s, z, 1.15, 1.9, PANE, .05)
                if occupied(side+2, floor, i, 0):
                    w.panel(s, z+.1, .9, 1.7, window("857558"), .1)


def build(m):
    pine = m.wall((W, S), (E, S))
    sansome = m.wall((W, N), (W, S))
    roof(m)
    facade(m, pine, PINE, 0)
    facade(m, sansome, SANSOME, 1)
    party_walls(m)
    escape(m, pine)
    flags(m, sansome)
    slab(pine, .95, 3.65, 3.6, 4.7, 0, 1.0, "2c2e30", True, True, True, True)
