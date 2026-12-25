"""77 Geary Street, on the south-east corner of Geary Street and Grant Avenue.

Metres in the street grid. +X runs east along Geary, -Y runs down Grant Avenue.
Heights sit on a level datum 15 m above sea level. Bays, sills, setbacks and
roof levels follow the public laser survey listed in source.json.
"""
from art import ashlar, glass, metal, standing_seam, warm, window

PLACE = dict(
    name="77 Geary Street", at=[-122.4047073, 37.7875245], angle=8.65,
    group="building", view=[-1, -1, 21, 18.9, 57, 127], detail=54,
    replace=[[(1.4, -25.4), (-13.4, -25.4), (-13.6, -7.8), (-13.8, 21.7), (16.4, 21.7),
              (16.4, 1.3), (14.8, -2.8), (10.4, -6.4), (10.5, -18.9)]])

WHITE, TRIM, PALE = ashlar("d9d8d0"), "e6e4db", "cfcdc4"
FRAME, PANE, SHOP = metal("52625f"), glass("46565d"), glass("333f44")
LIGHT_FRAME, IRON, BRONZE = "d5d6d0", metal("c4c5be"), metal("55483a")
ROOF, TERRACE, RUST, PLANT = "a99e8f", "8c6557", metal("875546"), "aaa9a2"
SLOPE, AWNING = glass("667e8b"), "62865a"

W, E, N, S, STEP = -13.55, 16.55, 21.1, -25.6, -7.7
# Openings between piers, measured from the corner of the two streets.
GRANT = [(20.75, 15.5), (14.6, 9.75), (8.9, 2.8), (2.05, -2.7), (-3.6, -8.6),
         (-9.4, -14.2), (-14.95, -19.7), (-20.4, -25.2)]
GEARY = [(16.0, 10.4), (9.4, 4.4), (3.5, -1.6), (-2.4, -7.5), (-8.3, -13.2)]
FLOORS = [(8.25, 11.7), (13.05, 16.6), (18.0, 21.5), (22.9, 26.6), (27.95, 31.95)]
UPPER = [(34.5, 37.3), (38.6, 42.6)]
BALCONIES = (7.85, 12.75, 17.5, 22.35, 27.35)


def occupied(front, floor, bay, part):
    """A fixed scatter of rooms, about one in five."""
    return (front*17+floor*floor*7+bay*11+part*5+floor*bay*3) % 19 in (2, 7, 12, 16)


def build(m):
    fine = m.detail

    def block(x0, y0, x1, y1, z, top, paint, roof=None):
        m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, paint, top=roof, bottom=False)

    # --- massing: the street block, the tall south block and the set-back top
    m.prism([(W, STEP), (10.6, STEP), (10.6, -6.45), (14.9, -2.86), (E, 1.25), (E, N), (W, N)],
            -3, 33.2, PALE, TERRACE)
    m.prism([(W, S), (1.5, S), (10.6, -19.0), (10.6, STEP), (W, STEP)], -3, 44, PALE, TRIM)
    m.prism([(-12.75, S), (1.5, S), (10.6, -19.0), (10.6, STEP), (-12.75, STEP)],
            44, 46.9, PALE, ROOF)
    m.prism([(-9.7, STEP), (10.6, STEP), (10.6, -6.45), (14.9, -2.86), (E, 1.25), (E, 17), (-9.7, 17)],
            33.2, 42.1, PALE, ROOF)
    block(-9.35, STEP, 10.2, -2.9, 42.1, 43, PALE, ROOF)

    # Low roof curbs, inside the wall planes.
    block(-12.75, S+.35, -12.4, STEP-.35, 46.9, 47.25, TRIM)
    block(-12.75, STEP-.35, 10.6, STEP, 46.9, 47.25, TRIM)
    block(-12.75, S, 1.5, S+.35, 46.9, 47.25, TRIM)
    block(-9.7, -7.7, -9.35, 16.65, 42.1, 43.25, TRIM)
    block(-9.7, 16.65, E, 17, 42.1, 43.25, TRIM)
    block(E-.35, 12.7, E, 16.65, 42.1, 43.25, TRIM)
    # Parapet of the original street block.
    block(W, STEP, -13.25, N, 33.2, 34.4, TRIM)
    block(-13.25, 20.75, E, N, 33.2, 34.4, TRIM)

    # Plant on the north roof, elevator room on the south roof.
    block(9.2, 5.2, E, 12.7, 42.1, 45.3, PALE, PLANT)
    m.prism([(9.6, -6.6), (10.6, -6.45), (14.9, -2.86), (E, 1.25), (E, 5.2), (9.6, 5.2)],
            42.1, 44, PALE, PLANT)
    block(9.2, -7, 9.6, 5.2, 42.1, 45.4, PALE)
    block(11.2, -.1, 14.2, 4.6, 44, 46, metal("9ba09e"))
    block(12.2, 13.2, 15.3, 15.6, 42.1, 44.6, metal("a4a6a1"))
    block(-10.8, S+.4, -5.9, -22.9, 46.9, 49.7, PALE, ROOF)
    block(-5.9, S+.4, .2, -22.2, 46.9, 47.5, PALE, PLANT)
    # Window-washing rail around the south roof.
    rail = [(-10.6, -21.3), (4.6, -21.3), (8.4, -18.2), (8.4, -9.8), (-10.6, -9.8)]
    for a, b in zip(rail, rail[1:]+rail[:1]):
        m.beam((*a, 47.95), (*b, 47.95), .07, IRON, 4)
    if fine:
        for x, y in rail+[(-3, -21.3), (-3, -9.8), (3, -9.8), (-10.6, -15.5), (8.4, -14)]:
            m.box(x, y, 46.9, .12, .12, 1.05, IRON, bottom=False)
        for x, y, z in ((4.6, -17.3, 46.9), (-4, 12, 42.1), (3.2, 9.2, 42.1), (4, -4.6, 43), (-7, -12, 46.9)):
            m.box(x, y, z, .9, .9, .55, TRIM, bottom=False)
        for y in (1.1, 3.3):
            m.column(12.7, y, 46, .75, .25, metal("6d7473"), 12)

    # --- glazed slope behind the parapets
    x0, x1 = -9.2, E-.1
    m.quad((x1, 19.9, 35.6), (x0, 19.9, 35.6), (x0, 17.15, 40.2), (x1, 17.15, 40.2), SLOPE)
    block(x0, 19.6, x1, 19.9, 33.2, 35.6, RUST)
    m.tri((x0, 19.9, 35.6), (x0, 17, 35.6), (x0, 17.15, 40.2), PALE)
    block(x0, 17, x0+.1, 19.6, 33.2, 35.6, PALE)
    m.quad((x1, 17, 33.2), (x1, 19.6, 33.2), (x1, 19.6, 35.6), (x1, 17, 35.6), PALE)
    m.tri((x1, 17, 35.6), (x1, 19.9, 35.6), (x1, 17.15, 40.2), PALE)
    m.box((x0+x1)/2, 17.1, 40.1, x1-x0, .4, .3, RUST)
    for x in (16.2, 9.9, 3.95, -2, -7.9):
        m.beam((x, 20.7, 35.2), (x, 17, 41), .3, TRIM, 4)
    y0, y1 = STEP, 10
    m.quad((-12.45, y1, 35.9), (-12.45, y0, 35.9), (-11, y0, 38.2), (-11, y1, 38.2), SLOPE)
    m.quad((-11, y1, 38.2), (-11, y0, 38.2), (-9.7, y0, 38.2), (-9.7, y1, 38.2), PLANT)
    m.quad((-12.45, y1, 33.2), (-12.45, y0, 33.2), (-12.45, y0, 35.9), (-12.45, y1, 35.9), RUST)
    end = [(-9.7, y1, 33.2), (-12.45, y1, 33.2), (-12.45, y1, 35.9), (-11, y1, 38.2), (-9.7, y1, 38.2)]
    for i in range(1, 4):
        m.tri(end[0], end[i], end[i+1], RUST)
    for y in (15.05, 9.3, 2.4, -3.15):
        m.beam((-13.3, y, 35.8), (-9.7, y, 40.2), .3, TRIM, 4)
        m.box(-13.3, y, 34.4, .6, .8, 2, TRIM, bottom=False)
    # The terrace wall at the corner is glass.
    m.quad((-9.75, 16.9, 33.4), (-9.75, 10.1, 33.4), (-9.75, 10.1, 40.2), (-9.75, 16.9, 40.2), PANE)
    if fine:
        for i in range(21):
            x = x0+(x1-x0)*i/20
            m.beam((x, 19.95, 35.65), (x, 17.2, 40.25), .05, RUST, 3)
        m.beam((x0, 18.5, 37.98), (x1, 18.5, 37.98), .05, RUST, 3)
        for i in range(13):
            y = y0+(y1-y0)*i/12
            m.beam((-12.5, y, 35.95), (-11.05, y, 38.25), .05, RUST, 3)
        for i in range(5):
            m.box(-9.8, 10.1+6.8*i/4, 33.4, .12, .1, 6.8, RUST)
        m.box(-9.8, 13.5, 36.7, .12, 6.8, .1, RUST)

    # --- street fronts. Walls run so that their depth faces the street.
    west, north = m.wall((W, N), (W, S)), m.wall((E, N), (W, N))

    def sash(w, s, width, z, top, front, floor, bay, frame=FRAME, rows=4):
        """Three sashes of paired panes. Whole rooms light by the sash."""
        w.panel(s, z, width, top-z, PANE, .05)
        for k in range(3):
            if occupied(front, floor, bay, k):
                w.panel(s+(k-1)*width/3, z+.1, width/3-.2, top-z-.2, window("64747a"), .07)
        if not fine:
            return
        for k in range(4):
            w.panel(s+(k-1.5)*(width-.16)/3, z, .16, top-z, frame, .13)
        for k in range(3):
            w.panel(s+(k-1)*width/3, z, .06, top-z, frame, .1)
        for k in range(rows+1):
            w.panel(s, z+(top-z-.09)*k/rows, width, .09 if k in (0, rows) else .06, frame, .115)

    def balcony(w, s, width, z):
        w.box(s, z, width, 1.05, .14, TRIM, .88)
        w.box(s, z+.95, width, .06, .06, IRON, 1.36)
        if fine:
            for e in (-1, 1):
                w.box(s+e*(width/2-.04), z+.95, .06, .95, .06, IRON, .88)
            n = 15
            for i in range(n+1):
                q = s-width/2+.04+(width-.08)*i/n
                m.wire(w.pt(q, z+.14, 1.36), w.pt(q, z+.97, 1.36), .018, IRON)

    for f, (w, spans, turn) in enumerate(((west, [(N-a, N-b) for a, b in GRANT], 1),
                                          (north, [(E-a, E-b) for a, b in GEARY], 0))):
        last = w.length
        # North's courses run past the corner; west's courses stop against them.

        def course(z, top, depth, paint=WHITE, a=0):
            b = last if turn else last+depth
            w.box((a+b)/2, z, b-a, depth, top-z, paint, depth/2)

        course(6.85, 8.0, .34)
        course(8.0, 8.25, .5, TRIM)
        course(11.7, 12.75, .56)
        course(12.75, 13.05, .8, TRIM)
        course(16.6, 17.75, .34)
        course(17.75, 18, .5, TRIM)
        course(21.5, 22.65, .34)
        course(22.65, 22.9, .5, TRIM)
        course(26.6, 27.6, .34)
        course(27.6, 27.95, .85, TRIM)
        course(31.95, 34.4, .42)
        course(31.9, 32.15, .62, TRIM)
        if fine:
            course(16.6, 16.8, .42, TRIM)
            course(21.5, 21.7, .42, TRIM)
            course(6.85, 7.05, .42, TRIM)
            course(11.65, 11.85, .68, TRIM)
            course(34.15, 34.42, .52, TRIM)
        if turn:
            t = N-STEP
            course(34.4, 34.5, .36, WHITE, t)
            course(37.3, 38.35, .3, WHITE, t)
            course(38.35, 38.6, .42, TRIM, t)
            course(42.6, 43.7, .32, WHITE, t)
            course(43.7, 44, .45, TRIM, t)

        # Piers fill the gaps between openings and bend to the street grade.
        gaps = [0]+[p for span in spans for p in span]+[last]
        for i in range(0, len(gaps), 2):
            p, q = gaps[i], gaps[i+1]
            if not turn and i == len(gaps)-2:
                q += .5
            for z, top in ((-2.5, 31.95),)+(((34.4, 45.8),) if turn and p > N-STEP-1 else ()):
                w.box((p+q)/2, z, q-p, .5, top-z, WHITE, .25)
            if fine:
                w.box((p+q)/2, 13.05, q-p+.16, .66, .55, TRIM, .33)
                w.box((p+q)/2, 11.0, q-p+.16, .66, .45, TRIM, .33)

        for i, (p, q) in enumerate(spans):
            s, width = (p+q)/2, q-p
            y = N-s if turn else N
            ground = .09+.03*y if turn else .53-.014*(E-s)
            for r, (z, top) in enumerate(FLOORS):
                sash(w, s, width, z, top, f, r, i)
            if turn and i > 4:
                for r, (z, top) in enumerate(UPPER):
                    sash(w, s, width, z, top, f, r+5, i, LIGHT_FRAME, 3)
            if i == 2:
                for z in BALCONIES:
                    balcony(w, s, width, z)
            if i == 2 and not turn:
                # The arched Geary Street entry.
                w.box(s, -2, width, .5, 8.85, WHITE, .25)
                w.arch(s, ground, 3.7, 6.0-ground, glass("574f45"), .54, 14 if fine else 8)
                w.panel(s, ground, 2.5, 2.9, BRONZE, .57)
                for e in (-1, 1):
                    w.panel(s+e*.58, ground+.12, 1.0, 2.6, warm("c79a5f"), .6)
                continue
            # Mezzanine casements, a fascia and the shopfront below.
            sash(w, s, width, 4.65, 6.85, f, 8, i, FRAME, 1)
            w.box(s, 3.3, width, .4, 1.05, metal("30383a"), .2)
            w.box(s, 4.35, width, .55, .3, TRIM, .275)
            w.box(s, -2, width, .3, 2+ground+.4, metal("4a4b48"), .15)
            z = ground+.4
            w.panel(s, z, width, 3.3-z, SHOP, .05)
            for k in range(3):
                if (i*2+k+f) % 4 != 1:
                    w.panel(s+(k-1)*width/3, z+.08, width/3-.2, 3.1-z, warm("bd945f"), .08)
            if fine:
                for k in range(4):
                    w.panel(s+(k-1.5)*(width-.1)/3, z, .1, 3.3-z, BRONZE, .12)
            if turn and i == 2:
                # Office doors on Grant Avenue in a plain stone surround.
                for e in (-1, 1):
                    w.box(s+e*1.75, -2, .6, .6, 5.3, TRIM, .3)
                w.box(s, 3.3, width, 1.3, .3, TRIM, .65)
            if turn and i in (3, 4, 7):
                c, d = width/2-.05, 1.55
                m.quad(w.pt(s-c, 3.3, d), w.pt(s+c, 3.3, d), w.pt(s+c, 4.4, .42), w.pt(s-c, 4.4, .42), AWNING)
                m.quad(w.pt(s-c, 4.38, .42), w.pt(s+c, 4.38, .42), w.pt(s+c, 3.28, d), w.pt(s-c, 3.28, d), AWNING)
                for e in (-1, 1):
                    tri = [w.pt(s+e*c, 3.3, .42), w.pt(s+e*c, 3.3, d), w.pt(s+e*c, 4.4, .42)]
                    m.tri(*(tri if e > 0 else tri[::-1]), AWNING)

    # Rear windows over the light well. Their count is estimated.
    rear = m.wall((10.6, -19), (10.6, STEP))
    for r, z in enumerate((9.2, 14, 18.9, 23.8, 28.9, 34.2, 39)):
        for i in range(3):
            s = 2+i*3.7
            rear.panel(s, z, 1.9, 2.3, window("64747a") if occupied(3, r, i, 1) else PANE, .05)
            if fine:
                rear.box(s, z-.2, 2.2, .2, .2, TRIM, .1)
                rear.panel(s, z, .09, 2.3, FRAME, .08)
                rear.panel(s, z+1.1, 1.9, .09, FRAME, .08)
