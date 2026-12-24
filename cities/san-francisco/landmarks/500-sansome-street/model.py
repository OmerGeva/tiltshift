"""500 Sansome Street. Building axes in metres: +x along Clay, +y along Sansome. See source.json."""
from math import cos, pi, sin
from art import Paint, edges, glass, lit, metal, window

PLAN = [(-20.7, -18.2), (20.7, -18.2), (20.8, -2.38), (19.65, -2.37), (19.6, 2.3),
        (20.8, 2.3), (20.7, 18.2), (-20.7, 18.2)]
PLACE = dict(name="500 Sansome Street", at=[-122.4012056, 37.7951579], angle=9.326,
             group="building", view=[0, 0, 17, 19.4, 36, 37], detail=60,
             replace=[[list(p) for p in PLAN]])

ROOF, TOP = 33.1, 34.7          # deck and parapet, laser survey
BELT, STOREY, FLOORS = 8.05, 3.57, 7
WALL, PIER, SPANDREL = "d9d1bf", "cdc3ae", "e0d9c8"
TAUPE, PLINTH, BELTS = "a99b82", "7d7567", "8f836e"
DARK = [glass(c) for c in ("34434f", "3b4d5b", "2f3c47", "435766")]
ROOM = [window(c) for c in ("4b5a62", "52606a")]
SHOP, BRONZE = glass("26313a"), "3b3a39"
CLAY, IRON = "a3825a", "ded8ca"
WHITE, GREY, UNIT = "d6d4cd", "a9abab", metal("b3b7b8")


def pane(side, floor, k):
    """Occupied rooms stay the same at both detail levels."""
    n = (side*37 + floor*floor*11 + floor*5 + k*k*7 + k*13) % 23
    return ROOM[n % 2] if n in (3, 8, 15, 19) else DARK[(side+floor*3+k*5) % 4]


def segment_head(m, w, s, z, width, h, tint, out, n):
    """An opening with a shallow curved head."""
    rise = .42
    top = [(s+width*(.5-i/n), z+h-rise*(2*i/n-1)**2) for i in range(n+1)]
    pts = [(s-width/2, z), (s+width/2, z)]+top
    for a, b in zip(pts[1:], pts[2:]):
        m.tri(w.pt(*pts[0], out), w.pt(*a, out), w.pt(*b, out), tint)


def street(m, w, side, bays=7):
    pitch = (w.length-.6)/bays
    at = lambda j: .3+pitch*j
    # Plinth, taupe shopfront wall and the belt below the second floor.
    if side == 0:  # leave the doorway open to the pavement
        run = w.length/2-1.55
        for c in (run/2, w.length-run/2):
            w.box(c, -3, run, .5, 4, PLINTH, .05)
    else:
        w.box(w.length/2, -3, w.length+.1, .5, 4, PLINTH, .05)
    w.panel(w.length/2, 1, w.length, 6.65, TAUPE, .06)
    w.box(w.length/2, 7.6, w.length+.1, .55, .45, BELTS, .06)
    for j in range(bays+1):
        end = j in (0, bays)
        s = min(max(at(j), .5), w.length-.5) if end else at(j)
        width = 1.35 if end else 1.05
        w.box(s, 1, width, .8, TOP-.75, PIER, .02)
        w.box(s, TOP+.2, width*.72, .62, .28, SPANDREL, .02)
        if side == 0 and j not in (3, 4):
            w.box(s, 4.1, .3, .28, .95, lit("ffe2ad"), .57)
            if m.detail:
                w.box(s, 5.05, .38, .36, .16, "8c6e40", .57)
                w.box(s, 3.96, .38, .36, .14, "8c6e40", .57)
                m.light(*w.xy(s, .8), 4.5, 5, "ffd9a0")
    w.box(w.length/2, TOP-.36, w.length, .5, .36, SPANDREL, .1)
    for j in range(bays):
        c = at(j+.5)
        clear = pitch-1.05
        entry = side == 0 and j == 3
        if not entry:
            wide = clear-.55
            w.panel(c, 1.85, wide, 5.05, SHOP, .12)
            # Mezzanine spandrel across the tall shop windows.
            w.panel(c, 4.95, wide, .62, "3f4c5a", .17)
            if (side*3+j) % 4 == 1:
                w.panel(c-wide*.25, 5.7, wide*.4, 1.05, ROOM[0], .19)
            if m.detail:
                for k in range(-2, 3):
                    w.panel(c+k*wide/4, 1.85, .09, 5.05, BRONZE, .22)
                w.panel(c, 6.86, wide+.2, .12, BELTS, .23)
                w.panel(c, 1.7, wide+.3, .16, BELTS, .23)
                for k in (-1, 1):
                    w.panel(c+k*clear*.24, .28, clear*.38, .5, "39423f", .36)
        # Slim pier between each pair of sashes.
        w.box(c, BELT, .42, .34, TOP-.36-BELT, WALL, .02)
        size = (clear-.42)/2-.1
        for f in range(FLOORS):
            base = BELT+f*STOREY
            last = f == FLOORS-1
            sill = base+(.2 if not f else .72)
            h = 2.85 if not f else 2.33
            for q in (-1, 1):
                s = c+q*(clear/4+.105)
                tint = pane(side, f, 2*j+(q > 0))
                if last:
                    segment_head(m, w, s, sill, size, h+.12, tint, .07, 6 if m.detail else 3)
                else:
                    w.panel(s, sill, size, h, tint, .07)
                if m.detail:
                    for k in (-1, 1):
                        w.panel(s+k*size/6, sill, .055, h-(.02 if last else 0), BRONZE, .12)
                    w.panel(s, sill+h*.71, size, .07, BRONZE, .135)
            if m.detail and f:
                w.box(c, sill-.16, clear, .26, .16, SPANDREL, .09)
        # Fluted frieze below the coping.
        if m.detail:
            for k in range(14):
                s = c-clear/2+clear*(k+.5)/14
                if abs(s-c) > .24:
                    w.panel(s, 33.27, .1, .88, "b0a48e", .08)
        else:
            w.panel(c, 33.27, clear, .88, "cfc6b2", .06)


def entrance(m, w):
    c, r, spring, out, back = w.length/2, 1.55, 4.35, .52, .1
    n = 12 if m.detail else 6
    top, half = 7.7, 2.12
    arc = [(c+r*cos(pi*i/n), spring+r*sin(pi*i/n)) for i in range(n+1)]
    # Real depth in the arch: portal face, reveal, then the doors behind.
    for s in (-1, 1):
        w.panel(c+s*(r+half)/2, -.5, half-r, top+.5, SPANDREL, out)
        w.panel(c+s*(r+half)/2, -.5, half-r, 1.5, PLINTH, out+.05)
    for (a, b), (d, e) in zip(arc, arc[1:]):
        m.quad(w.pt(d, e, out), w.pt(a, b, out), w.pt(a, top, out), w.pt(d, top, out), SPANDREL)
        m.quad(w.pt(a, b, out), w.pt(d, e, out), w.pt(d, e, back), w.pt(a, b, back), "d5b98a")
    m.quad(w.pt(c-r, -.5, out), w.pt(c-r, -.5, back), w.pt(c-r, spring, back), w.pt(c-r, spring, out), "cdb084")
    m.quad(w.pt(c+r, -.5, back), w.pt(c+r, -.5, out), w.pt(c+r, spring, out), w.pt(c+r, spring, back), "cdb084")
    w.arch(c, -1, 2*r, spring+r+1, "c9a873", .13, n)
    w.panel(c, -.5, 2.1, 3.3, glass("2b2a28"), .19)
    w.arch(c, 3.05, 2.1, 2.45, window("8a6a3e"), .19, n)
    for (a, b), (d, e) in zip(arc, arc[1:]):
        k = lambda s, z, q: (c+(s-c)*q, spring+(z-spring)*q)
        m.quad(w.pt(*k(a, b, 1.03), out+.09), w.pt(*k(a, b, 1.25), out+.09),
               w.pt(*k(d, e, 1.25), out+.09), w.pt(*k(d, e, 1.03), out+.09), CLAY)
    for s in (-1, 1):
        w.box(c+s*r*1.15, spring-.42, .46, .3, .42, CLAY, out+.05)
    # Balcony, brackets and pierced metal guard.
    w.box(c, 7.7, 4.35, 1.15, .3, BELTS, .62)
    for s in (-1, 1):
        w.box(c+s*1.95, 8, .5, .4, 1.15, CLAY, 1.0)
    if m.detail:
        for k in range(5):
            w.box(c+(k-2)*.86, 7.38, .24, .6, .32, CLAY, .82)
        for z in (8.12, 8.95):
            m.beam(w.pt(c-1.7, z, 1.05), w.pt(c+1.7, z, 1.05), .035, IRON, 4)
        for k in range(13):
            m.wire(w.pt(c-1.7+k*3.4/12, 8.05, 1.05), w.pt(c-1.7+k*3.4/12, 8.95, 1.05), .022, IRON)
        for k in range(6):
            a = c-1.7+k*3.4/6
            m.wire(w.pt(a, 8.12, 1.05), w.pt(a+3.4/6, 8.95, 1.05), .02, IRON)
        m.light(*w.xy(c, 1.8), 3.2, 7, "ffcf8c")
    else:
        w.panel(c, 8.1, 3.4, .1, IRON, 1.05)
        w.panel(c, 8.9, 3.4, .1, IRON, 1.05)


def escape(m, w):
    """Middle-bay fire escape, decks at each upper floor."""
    c = w.length/2
    for f in range(FLOORS):
        z = BELT+.12+f*STOREY
        w.box(c, z, 4.7, .95, .1, IRON, .95)
        if f < FLOORS-1:
            s = 1 if f % 2 else -1
            m.beam(w.pt(c-s*1.7, z+.1, .85), w.pt(c+s*1.3, z+STOREY, .85), .07, IRON, 4 if m.detail else 3)
            if m.detail:
                m.beam(w.pt(c-s*1.7, z+.1, 1.3), w.pt(c+s*1.3, z+STOREY, 1.3), .05, IRON, 4)
        for h in (.55, 1.05) if m.detail else (1.05,):
            m.wire(w.pt(c-2.35, z+h, 1.42), w.pt(c+2.35, z+h, 1.42), .03, IRON)
            for s in (-1, 1):
                m.wire(w.pt(c+s*2.35, z+h, .45), w.pt(c+s*2.35, z+h, 1.42), .03, IRON)
        if m.detail:
            for k in range(9):
                a = c-2.35+4.7*k/8
                m.wire(w.pt(a, z+.1, 1.42), w.pt(a, z+1.05, 1.42), .02, IRON)
    for s in (0, .5):
        m.wire(w.pt(c+1.6+s, 29.6, .6), w.pt(c+1.6+s, TOP+.9, .6), .03, IRON)


def louvres(m, x, y, z, w, d, h, tint, dark, step=.6):
    m.box(x, y, z, w, d, h, tint, bottom=False)
    if m.detail:
        n = int(h/step)
        for k in range(1, n):
            m.box(x, y, z+k*h/n, w+.14, d+.14, .1, dark, top=False, bottom=False)


def rooftop(m):
    D = ROOF
    # Raised kerbs around the two light wells. Both sink to the seventh floor.
    for y in (2.35, -2.45):
        m.box(-1, y, D, 14.4, .95, 1.2, WHITE, bottom=False)
    # Western penthouse, its southern annex and the lower link.
    m.box(-10.85, -1.35, D, 5.3, 9.3, 3.65, WHITE, bottom=False)
    m.box(-5.95, -11.45, D, 4.5, 7.7, 3.5, "c4c6bf", bottom=False)
    m.box(-5.95, -5.33, D, 3.1, 4.5, 2.1, GREY, bottom=False)
    # Lift penthouse and the lower pale block that wraps it.
    m.box(11.75, -.05, D, 7.1, 6.3, 8.5, "a69c8d", top="968d81", bottom=False)
    m.box(10, 5.12, D, 7, 4, 5.2, "cfccc2", bottom=False)
    m.box(7.32, 1.06, D, 1.7, 4.1, 5.2, "cfccc2", bottom=False)
    m.box(10.8, 7.65, D, 5.4, 1, 3.45, GREY, bottom=False)
    # Cooling plant on a raised frame, then the pale air handler.
    m.box(-5.85, 10.55, D+.95, 7.6, 7.6, .2, GREY)
    for x in (-9, -2.7):
        for y in (7.4, 13.7):
            m.box(x, y, D, .25, .25, .95, "777d80", top=False, bottom=False)
    louvres(m, -5.85, 10.55, D+1.15, 6.4, 6.4, 4.5, metal("8d9599"), "5d666b")
    for x in (-7.4, -4.3):
        for y in (9, 12.1):
            m.column(x, y, D+5.65, 1.2, .22, "49545a", 12 if m.detail else 6)
            if m.detail:
                m.column(x, y, D+5.87, .3, .1, "a7adae", 6)
    louvres(m, 4.6, 11.7, D, 3.8, 7.4, 4, "dcdbd5", "bfc0bb", 1.3)
    # Smaller condensers and duct runs.
    for x, y, w, d, h in ((10.2, 12.9, 3, 3.2, 3.3), (13.8, 13.1, 3, 2.6, 3.3), (14.6, 10.2, 3.6, 1.7, 3.1)):
        m.box(x, y, D+.4, w, d, h-.4, UNIT, bottom=False)
        if m.detail:
            m.column(x, y, D+h, min(w, d)*.36, .16, "4d585e", 10)
    m.box(18.8, -6.35, D+.5, 1.3, 5.7, 1.4, UNIT)
    m.box(18.35, -1.35, D+.5, .9, 4.3, 1.4, UNIT)  # clears the parapet at the notch
    m.box(15.8, -8.45, D+.5, 4.7, 1.5, 1.4, UNIT)
    m.box(-1.7, 5.4, D+.75, 16.4, 1.3, .16, GREY)
    if m.detail:
        for y in (4.8, 6):
            m.wire((-9.9, y, D+1.9), (6.4, y, D+1.9), .03, "8f9697")
            for k in range(9):
                x = -9.9+k*16.3/8
                m.wire((x, y, D+.9), (x, y, D+1.9), .022, "8f9697")
        for x, y in ((-17.8, -11), (2.5, -12), (9, -14), (14, -13), (-16.5, 8), (1, -7)):
            m.box(x, y, D, .8, .8, .55, GREY, bottom=False)
        for x, y in ((-10.9, -4), (-5.9, -13)):
            m.box(x, y, D+3.55, 1.5, 1.5, .5, UNIT, bottom=False)
    # Flagpole over the Sansome and Clay corner.
    x, y = -20.35, -17.85
    m.beam((x, y, TOP), (x, y, 45.25), .11, "e3e3df", 6 if m.detail else 4, .06)
    m.column(x, y, 45.2, .16, .16, metal("c9a75a"), 6)
    for s in (1, -1):
        def flap(a, b, lo, hi, tint, o=0):
            p = lambda t, z: (x+.12+t*.94, y+t*.34+.2*sin(t*2.2)-s*o, z-t*.16)
            q = (p(a, lo), p(b, lo), p(b, hi), p(a, hi))
            m.quad(*(q if s > 0 else q[::-1]), tint)
        for a, b in ((0, 1.2), (1.2, 2.7)):
            for k in range(5 if m.detail else 1):
                step = 1.7/(5 if m.detail else 1)
                flap(a, b, 43.2+k*step, 43.2+(k+1)*step, "b9464a" if k % 2 == 0 else "efece4")
        flap(0, 1.2, 44, 44.9, "33466f", .05)


def build(m):
    wells = [[(-8.1, -1.95), (-3.8, -1.95), (-3.8, 1.85), (-8.1, 1.85)],
             [(-2.4, -1.95), (1.8, -1.95), (1.8, 1.85), (-2.4, 1.85)]]
    # Shell: outside faces, a parapet with thickness, and the pale roof.
    inner = [(-20, -17.5), (20, -17.5), (20.05, -3.1), (18.95, -3.1), (18.9, 3),
             (20.05, 3), (20, 17.5), (-20, 17.5)]
    m.sides(PLAN, -3, PLAN, TOP, WALL)
    m.cap(PLAN, TOP, SPANDREL, [inner])
    m.sides(inner[::-1], ROOF, inner[::-1], TOP, WHITE)
    m.cap(inner, ROOF, "dddcd6", wells)
    for ring in wells:
        m.sides(ring[::-1], 26.3, ring[::-1], ROOF, WHITE)
        m.cap(ring, 26.3, glass("5c7f80"))
        if m.detail:
            x0, x1 = ring[0][0], ring[1][0]
            for k in range(1, 4):
                m.box(x0+(x1-x0)*k/4, -.05, 26.3, .1, 3.8, .12, GREY, bottom=False)
    walls = m.walls(PLAN)
    street(m, walls[7], 0)
    street(m, walls[0], 1)
    street(m, walls[6], 2)
    entrance(m, walls[7])
    escape(m, walls[0])
    escape(m, walls[6])
    # Plain rear elevation above the low neighbour. Openings are estimated.
    w = walls[1]
    for f in range(1, FLOORS):
        for k in range(6):
            s = 2.4+k*2.2
            z = BELT+f*STOREY+.8
            w.panel(s, z, 1.3, 2, pane(3, f, k), .06)
            if m.detail:
                w.panel(s, z-.12, 1.5, .12, PIER, .1)
                w.panel(s, z, .06, 2, BRONZE, .1)
    rooftop(m)
