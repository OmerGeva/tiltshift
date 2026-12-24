"""182-198 Second Street, a five-storey 1909 loft building at Howard Street.

Metres in a frame turned to the street grid. +X runs northeast along Howard,
+Y runs northwest along Second. See source.json for measurements.
"""
from art import brick, glass, metal, warm, window

PLACE = dict(name="182–198 Second Street", at=[-122.3986517, 37.7867805],
             angle=44.54, group="building", order=60,
             view=[0, 0, 11, 19.2, 50, -102], detail=54,
             replace=[[[-11.6, -11.7], [11.9, -11.7], [11.9, 12.3], [-11.6, 12.3]]])

X0, X1, Y0, Y1 = -11.97, 12.1, -12.12, 12.12   # outer walls
REVEAL = .3                                    # windows sit behind the piers
STUCCO, SPANDREL, INSET = "cdb698", "c6ae8f", "b9a182"
SLATE, SLATE_LIT, SHADOW = "4b4d53", "63666d", "36383e"
BASE, AWNING, VALANCE, GOLD = "7d7266", "8b8872", "7c7965", "c79a3f"
IRON, ROOF, WHITE = "6d5a49", "a7a49d", metal("d4d6d3")
DARK, BLIND = glass("4d5a66"), glass("8d7858")

SILLS = (6.55, 10.5, 14.5, 18.5)
HEAD = 2.6
# Occupied rooms as (street, floor, window counted along the wall).
ROOMS = {(0, 0, 1), (0, 0, 8), (0, 1, 4), (0, 1, 5), (0, 2, 0), (0, 2, 7), (0, 3, 3),
         (1, 0, 5), (1, 1, 1), (1, 1, 8), (1, 2, 3), (1, 2, 4), (1, 3, 0), (1, 3, 9)}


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


def street_ring(e, inner=.6):
    """An L in plan that turns the corner. e projects past both street walls."""
    return [(X0, Y0-e), (X1+e, Y0-e), (X1+e, Y1), (X1-inner, Y1),
            (X1-inner, Y0+inner), (X0, Y0+inner)]


def course(m, lo, hi, e, tint, e2=None, cap=False, bottom=True):
    m.prism(street_ring(e), lo, hi, tint, cap=cap,
            roof=None if e2 is None else street_ring(e2), bottom=bottom)


def layout(start, end, first, last, mid=1.25):
    """Three, four and three sash windows between four piers."""
    unit = (end-start-first-last-2*mid)/10
    bays, s = [], start+first
    for n in (3, 4, 3):
        bays.append((s, s+n*unit, n))
        s += n*unit+mid
    return bays, unit


def upper(m, w, street, bays, unit, start, end):
    # Continuous piers. The corner is shared, so neither pier draws an end there.
    stops = [start]+[v for a, b, _ in bays for v in (a, b)]+[end]
    for i in range(0, len(stops), 2):
        faces = ("" if i == 0 else "l")+("" if i == len(stops)-2 else "r")
        slab(w, stops[i], stops[i+1], 6.3, 21.75, REVEAL, STUCCO, faces)
    seen = 0
    for k, (a, b, n) in enumerate(bays):
        for f, z in enumerate(SILLS):
            top = z+HEAD
            nxt = SILLS[f+1] if f < 3 else 21.75
            slab(w, a, b, top, nxt, REVEAL-.1, SPANDREL, "tb")
            if m.detail:
                slab(w, a, b, nxt-.13 if f < 3 else top, nxt if f < 3 else top+.1,
                     REVEAL+.03, STUCCO, "tb", REVEAL-.1)
                if f < 3:
                    # Shallow sunk panels, two across the wide centre bay.
                    parts = 2 if n == 4 else 1
                    size = (b-a)/parts
                    for q in range(parts):
                        w.panel(a+size*(q+.5), top+.33, size-.5, nxt-top-.75, INSET, REVEAL-.07)
            if not m.detail:
                w.panel((a+b)/2, z, b-a, HEAD, DARK, .04)
            for q in range(n):
                s = a+unit*(q+.5)
                room = (street, f, seen+q)
                if room in ROOMS:
                    paint = (warm if (q+f) % 2 else window)("a99a7d")
                    w.panel(s, z+.1, unit-.3, HEAD-.2, paint, .07)
                elif m.detail:
                    blind = street == 0 and (q*3+f*5+k*2) % 7 < 4
                    w.panel(s, z, unit, HEAD, DARK, .04)
                    if blind:
                        w.panel(s, z+1.35, unit-.26, HEAD-1.4, BLIND, .06)
                if m.detail:
                    w.panel(s, z+1.24, unit-.2, .1, SLATE, .1)
            for q in range(n+1):
                s = a+unit*q
                half = .09 if q in (0, n) else .15
                s = min(max(s, a+half), b-half)
                if m.detail:
                    slab(w, s-half, s+half, z, top, .19, SLATE, "lr")
                else:
                    w.panel(s, z, 2*half, HEAD, SLATE, .1)
        seen += n


def eaves(m, w, bays, start, end):
    """Scrolled consoles over the piers, with small brackets between them."""
    r = REVEAL
    piers = [(start+.42), (bays[0][1]+bays[1][0])/2, (bays[1][1]+bays[2][0])/2, end-.42]
    for s in piers:
        slab(w, s-.27, s+.27, 21.95, 22.72, r+.82, SLATE, "lrb", r)
        slab(w, s-.23, s+.23, 21.3, 21.95, r+.42, SLATE, "lrb", r)
        if m.detail:
            slab(w, s-.3, s+.3, 21.18, 21.32, r+.5, SLATE_LIT, "lrtb", r)
            slab(w, s-.1, s+.1, 21.42, 22.5, r+.86, SLATE_LIT, "lr", r+.42)
    for a, b, n in bays:
        for q in range(1, n):
            s = a+(b-a)*q/n
            slab(w, s-.17, s+.17, 22.24, 22.72, r+.66, SLATE, "lrb", r+.12)
    if m.detail:
        count = round((end-start)/.56)
        for i in range(count):
            s = start+(end-start)*(i+.5)/count
            w.panel(s, 22.42, .27, .24, SLATE_LIT, r+.16)
            w.panel(s, 22.97, .3, .17, SLATE_LIT, r+.99)


def awning(m, w, a, b):
    p, wall, drop = w.pt, REVEAL+.02, REVEAL+1.4
    m.quad(p(a, 3.3, drop), p(b, 3.3, drop), p(b, 4.95, wall), p(a, 4.95, wall), AWNING)
    m.quad(p(a, 3.0, drop), p(b, 3.0, drop), p(b, 3.3, drop), p(a, 3.3, drop), VALANCE)
    for s, back in ((a, True), (b, False)):
        low, eave, high = p(s, 3.0, wall), p(s, 3.0, drop), p(s, 3.3, drop)
        top = p(s, 4.95, wall)
        if back:
            m.quad(low, eave, high, top, VALANCE)
        else:
            m.quad(eave, low, top, high, VALANCE)
    # Underside, visible from the pavement.
    m.quad(p(a, 3.02, wall), p(b, 3.02, wall), p(b, 3.02, drop), p(a, 3.02, drop), "5f5d50")


def shopfront(m, w, a, b, n, lit=(), frame=GOLD, sill=.7, top=5.1):
    w.panel((a+b)/2, sill, b-a, top-sill, glass("3c464c"), .04)
    step = (b-a)/n
    for q in range(n):
        if q in lit:
            w.panel(a+step*(q+.5), sill+.15, step-.34, 2.15, warm("b99b68"), .07)
    if m.detail:
        for q in range(n+1):
            s = min(max(a+step*q, a+.06), b-.06)
            slab(w, s-.06, s+.06, sill, top, .15, frame, "lr")
        w.panel((a+b)/2, 3.02, b-a, .14, frame, .16)
        w.panel((a+b)/2, sill, b-a, .12, frame, .16)


def ground_floor(m, howard, second, hb, sb, hs, he, ss, se):
    for w, bays, lo, hi in ((howard, hb, hs, he), (second, sb, ss, se)):
        stops = [lo]+[v for a, b, _ in bays for v in (a, b)]+[hi]
        for i in range(0, len(stops), 2):
            faces = ("" if i == 0 else "l")+("" if i == len(stops)-2 else "r")
            slab(w, stops[i], stops[i+1], -.8, 5.3, REVEAL, BASE, faces)
            if m.detail:
                a = stops[i]+(0 if i == 0 else -.05)
                b = stops[i+1]+(0 if i == len(stops)-2 else .05)
                slab(w, a, b, -.8, .55, REVEAL+.06, "5b554e", "lrt", REVEAL)
    # Howard: service doors at the southwest end, then dining room windows.
    a, b, _ = hb[0]
    slab(howard, a, b, -.8, 5.3, .12, "6d645a", "")
    for s, wide in ((a+.8, 1.15), (a+2.3, 1.15)):
        howard.panel(s, .05, wide, 2.65, "35343a", .15)
    howard.panel(b-1.05, .8, 1.7, 2.2, glass("3c464c"), .15)
    for k in (1, 2):
        a, b, n = hb[k]
        slab(howard, a, b, -.8, .7, .2, BASE, "t")
        shopfront(m, howard, a, b, n, (1, 3) if k == 1 else (0,))
    mid = (hb[1][0]+hb[1][1])/2
    for a, b in ((hb[0][0]-.75, hb[0][1]+.3), (hb[1][0]-.3, mid-.18),
                 (mid+.18, hb[1][1]+.3), (hb[2][0]-.3, hb[2][1]+.45)):
        awning(m, howard, a, b)
    # Second: restaurant corner, a deep vehicle entry, and the office door.
    a, b, n = sb[0]
    slab(second, a+1.8, b, -.8, .7, .2, BASE, "lt")
    shopfront(m, second, a, b, n, (1,), sill=.1)
    a, b, _ = sb[1]
    cut = b-3.55
    shopfront(m, second, a, cut, 2, (), SLATE, .35)
    second.panel((cut+b)/2, -.4, b-cut, 5.5, "24262c", .04)
    slab(second, cut-.13, cut+.13, -.4, 5.3, .24, SLATE, "lr")
    if m.detail:
        second.panel((cut+b)/2, 3.6, b-cut-.2, .16, SLATE_LIT, .09)
    a, b, _ = sb[2]
    shopfront(m, second, a, b, 3, (0,), SLATE, .1)
    awning(m, second, sb[0][0]-.55, sb[1][0]+1.75)


def fire_escape(m, w, a, b, pier):
    """Four balconies at the measured landings, stairs and a roof ladder."""
    near, far = REVEAL+.05, REVEAL+1.05
    levels = (5.95, 9.85, 13.85, 17.95)
    for i, z in enumerate(levels):
        slab(w, a, b, z, z+.12, far, IRON, "lrtb", near)
        p = w.pt
        for h in ((.5, .98) if m.detail else (.98,)):
            path = [p(a, z+h, near), p(a, z+h, far), p(b, z+h, far), p(b, z+h, near)]
            for u, v in zip(path, path[1:]):
                m.wire(u, v, .032, IRON)
        if m.detail:
            count = 11
            for j in range(count+1):
                s = a+(b-a)*j/count
                m.wire(p(s, z+.1, far), p(s, z+.98, far), .017, IRON)
            for s in (a+.5, pier, b-.4):
                m.beam(p(s, z, far-.1), p(s, z-.6, near), .035, IRON, 4)
        if i < 3:
            up = levels[i+1]
            for off in ((.42, .95) if m.detail else (.7,)):
                m.wire(p(a+.7, z+.12, REVEAL+off), p(b-1.1, up, REVEAL+off), .045, IRON)
            if m.detail:
                for j in range(1, 10):
                    s, t = a+.7+(b-a-1.8)*j/10, z+.12+(up-z-.12)*j/10
                    m.wire(p(s, t, REVEAL+.42), p(s, t, REVEAL+.95), .03, IRON)
    # The ladder bends out past the cornice and hooks over the roof.
    for s in (b-.75, b-.3):
        path = [w.pt(s, 18.05, REVEAL+.95), w.pt(s, 22.3, REVEAL+1.24),
                w.pt(s, 24.75, REVEAL+1.24), w.pt(s, 24.75, -.6), w.pt(s, 23.7, -.6)]
        for u, v in zip(path, path[1:]):
            m.wire(u, v, .035, "9a9489")
    if m.detail:
        for j in range(1, 17):
            z = 18.05+j*.38
            out = REVEAL+min(1.24, .95+.29*(z-18.05)/4.25)
            m.wire(w.pt(b-.75, z, out), w.pt(b-.3, z, out), .022, "9a9489")


def flags(m, w, s):
    """Two hanging flags on angled staffs. Plain fields without emblems."""
    for i, at in enumerate((s, s+1.55)):
        root, tip = w.pt(at, 5.5, REVEAL), w.pt(at, 6.9, REVEAL+2.35)
        m.beam(root, tip, .035, "c9c5b8", 4)

        def cloth(t0, t1, d0, d1, tint):
            # Hangs from the staff, seen from both directions along the street.
            def q(t, d, side):
                return w.pt(at+side, 5.5+1.4*t-d, REVEAL+2.35*t)
            for side in (-.012, .012):
                r = [q(t0, d1, side), q(t1, d1, side), q(t1, d0, side), q(t0, d0, side)]
                m.quad(*(r if side < 0 else r[::-1]), tint)
        if i:
            cloth(.35, .97, .05, 1.55, "e9e6dc")
            cloth(.35, .97, 1.55, 1.85, "a83c3c")
        elif m.detail:
            for j in range(7):
                a, b = .35+.62*j/7, .35+.62*(j+1)/7
                cloth(a, b, .05, 1.85, "eee9e0" if j % 2 else "b04443")
            for side in (-.03, .03):
                r = [w.pt(at+side, 5.5+1.4*t-d, REVEAL+2.35*t)
                     for t, d in ((.62, .85), (.97, .85), (.97, .05), (.62, .05))]
                m.quad(*(r if side < 0 else r[::-1]), "3e4d78")
        else:
            cloth(.35, .62, .05, 1.85, "cf9694")
            cloth(.62, .97, .85, 1.85, "cf9694")
            cloth(.62, .97, .05, .85, "3e4d78")


def rooftop(m):
    # The deck drains toward the south corner.
    xi, yi = X1-.6, Y0+.6
    m.quad((X0+.3, yi, 22.36), (xi, yi, 22.84), (xi, Y1-.45, 22.98), (X0+.3, Y1-.45, 22.88), ROOF)
    m.box((X0+X1-.6)/2, Y1-.225, 22.2, X1-X0-.6, .45, 1.22, brick("7d5d4f"), top="b9b2a7", bottom=False)
    m.box(X0+.15, (Y0+Y1+.15)/2, 22.2, .3, Y1-Y0-1.05, .85, "b5aa98", bottom=False)
    # x, y, width, depth, top elevation, paint. Positions follow roof returns.
    units = [(-7.85, -4.2, 2.1, 2.6, 24.8, metal("a9adac")),
             (-10.25, -6.9, 1.0, 4.3, 24.42, WHITE), (-9.4, -4.0, .95, 1.55, 24.3, WHITE),
             (-11.2, -8.05, .85, 1.9, 24.1, metal("9da2a2")),
             (-10.55, .52, 1.5, .9, 23.75, WHITE), (-8.2, .52, 1.6, .9, 23.85, WHITE),
             (-10.2, -1.7, .95, 1.0, 23.7, WHITE),
             (-6.7, 10.75, 3.0, 1.75, 24.6, WHITE), (5.35, 10.75, 3.0, 1.75, 24.75, WHITE),
             (.7, 10.95, 5.0, 1.2, 23.4, metal("b8bbb8")), (-10.15, 10.1, 2.0, 1.4, 24.0, WHITE)]
    for i, (x, y, w, d, top, paint) in enumerate(units):
        m.box(x, y, 22.3, w, d, top-22.3, paint, bottom=False)
        if m.detail and w > 1.3 and top > 23.9:
            m.column(x-w*.2, y, top, min(w, d)*.3, .1, "566066", 10)
            for z in (top-.35, top-.65, top-.95):
                m.box(x, y, z, w+.05, d+.05, .09, "8d9393", top=False, bottom=False)
    m.box(-7.6, 11.1, 24.6, 1.1, .8, .75, WHITE, bottom=False)
    m.box(5.4, 10.9, 24.75, 1.0, .9, .47, WHITE, bottom=False)
    # Three raised skylights.
    for x, y, w, d, top in ((-3.85, 2.45, 1.8, 2.0, 23.95), (7.15, -2.45, 2.4, 1.6, 24.0),
                            (.15, -9.05, 1.5, 2.4, 23.72)):
        m.box(x, y, 22.4, w, d, top-22.85, "c9c8c1", top=False, bottom=False)
        r = [(x+a*w/2, y+b*d/2) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        q = [(x+a*w*.3, y+b*d*.3) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        m.prism(r, top-.45, top, glass("b9c8cb"), roof=q)


def build(m):
    cx, cy = X1-REVEAL, Y0+REVEAL
    howard, second = m.wall((X0, cy), (cx, cy)), m.wall((cx, cy), (cx, Y1))
    # Street sides are the recessed window plane. The lot side is bare brick.
    for w in (howard, second):
        w.panel(w.length/2, -.8, w.length, 22.8, SHADOW, 0)
    lot = m.wall((X1, Y1), (X0, Y1))
    lot.panel(lot.length/2+.3, -.8, lot.length-.6, 24.22, brick("7d5d4f"), 0)
    lot.panel(.3, -.8, .6, 23.0, STUCCO, 0)
    party = m.wall((X0, Y1), (X0, Y0))
    party.panel(party.length/2, -.8, party.length, 23.85, "b5aa98", 0)

    hs, he, ss, se = 0, howard.length+REVEAL, -REVEAL, second.length
    hb, unit = layout(hs, he, 1.65, 1.9)
    sb, unit2 = layout(ss, se, 1.9, 1.65)
    upper(m, howard, 0, hb, unit, hs, he)
    upper(m, second, 1, sb, unit2, ss, se)
    ground_floor(m, howard, second, hb, sb, hs, he, ss, se)

    # Shop cornice, then the frieze and the deep crowning cornice.
    course(m, 5.25, 6.18, .08, SLATE)
    course(m, 6.18, 6.38, .16, SLATE_LIT, .32, cap=SLATE_LIT)
    course(m, 21.72, 22.72, .12, SLATE)
    course(m, 22.72, 23.0, .92, SLATE)
    course(m, 23.0, 23.55, .92, SLATE, 1.06, bottom=False)
    course(m, 23.55, 23.75, 1.08, SLATE_LIT, cap="6b707a")
    eaves(m, howard, hb, hs, he)
    eaves(m, second, sb, ss, se)

    fire_escape(m, second, 12.4, 17.35, (sb[1][1]+sb[2][0])/2)
    flags(m, second, 13.2)
    rooftop(m)
    if m.detail:
        # Downpipe beside the corner on Second.
        m.beam(second.pt(.42, .4, REVEAL+.09), second.pt(.42, 21.2, REVEAL+.09), .06, "a98c66", 5)
    for w, s in ((howard, (hb[1][0]+hb[1][1])/2), (howard, hb[2][0]+2.4), (second, sb[0][0]+2.6)):
        x, y, z = w.pt(s, 2.7, REVEAL+.8)
        m.light(x, y, z, 3.4, "ffbf84")
