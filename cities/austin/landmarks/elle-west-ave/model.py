"""Elle West Ave · Austin, Texas. Two courtyard wings and a parking deck."""
from art import glass, metal, pavers, rectangle, shingle, warm, water, window

PLACE = {'name': 'Elle West Ave',
 'at': [-97.7525451, 30.2683943],
 'angle': -24,
 'group': 'building',
 'view': [0, -3, 6, 18.02, 50, 31],
 'detail': 67,
 'replace': [[0, 0, 3, 3]],
 'anchor': [93, 0, 19]}

STUCCO = "e9e0d3"
SHADE = "d3c8ba"
RUST = "b9512f"
TEAL = "6f9795"
GREEN = metal("2f6a5c")
TILE = "c47a50"
CONCRETE = "b9b4a9"
DARK = "3b4042"
PANE = glass("3f5358")
SHOP = glass("4b6266")
LAMPS = (warm("a98a63"), window("8d8672"))
FOOT = -4.5


def occupied(k, j, seed):
    return (k*7+j*5+seed*3) % 17 in (0, 6, 11)


def pane(k, j, seed):
    return LAMPS[(k+j) % 2] if occupied(k, j, seed) else PANE


def balcony(m, w, s, z, width, paint, depth=1.15):
    if not m.detail:
        w.panel(s, z-.2, width, .42, paint, depth*.55)
        return
    w.box(s, z-.2, width, depth, .2, paint, depth/2)
    w.box(s, z+.98, width, .07, .07, paint, depth-.04)
    for h in (.3, .64):
        w.panel(s, z+h, width, .045, paint, depth)
    for t in (-.5, -.17, .17, .5):
        w.panel(s+t*(width-.07), z, .07, 1, paint, depth)
    for t in (-1, 1):
        a = s+t*(width/2-.03)
        m.wire(w.pt(a, z+1.01, .05), w.pt(a, z+1.01, depth), .035, paint)
        m.wire(w.pt(a, z+.5, .05), w.pt(a, z+.5, depth), .025, paint)


def awning(m, w, s, z, width, drop=.95, depth=1.05, n=6):
    """Striped canvas on a sloping frame. The top edge meets the wall."""
    n = n if m.detail else 1
    for i in range(n):
        a, b = s-width/2+width*i/n, s-width/2+width*(i+1)/n
        tint = "8fa39a" if n == 1 else ("33584d" if i % 2 else "f0eee3")
        m.quad(w.pt(a, z-drop, depth), w.pt(b, z-drop, depth),
               w.pt(b, z, .05), w.pt(a, z, .05), tint)
    if m.detail:
        a, b = s-width/2, s+width/2
        m.tri(w.pt(a, z-drop, .05), w.pt(a, z-drop, depth), w.pt(a, z, .05), "33584d")
        m.tri(w.pt(b, z-drop, depth), w.pt(b, z-drop, .05), w.pt(b, z, .05), "33584d")


def homes(m, a, b, levels, pattern, seed, bay=3.75, court=False):
    """One apartment front. Each letter fixes the use of a whole window stack.

    r/t rust or teal balcony, a awning, w window pair, l recessed loggia.
    Courtyard corners keep plain windows so that balconies do not meet.
    """
    w = m.wall(a, b)
    n = max(1, round(w.length/bay))
    for k in range(n):
        s = w.length*(k+.5)/n
        kind = pattern[k % len(pattern)]
        if court and k in (0, n-1):
            kind = 'w'
        for j, z in enumerate(levels):
            light = pane(k, j, seed)
            if kind in 'rt':
                paint = RUST if kind == 'r' else TEAL
                if m.detail:
                    w.panel(s, z, 1.85, 2.5, TEAL, .04)
                w.panel(s, z+.08, 1.52, 2.26, light, .08)
                if m.detail:
                    w.panel(s, z+.08, .1, 2.26, TEAL, .11)
                balcony(m, w, s, z, 2.75, paint)
            elif kind == 'l':
                w.panel(s, z, 2.5, 2.55, light if occupied(k, j, seed) else "746e67", .05)
                if m.detail:
                    for h in (.35, .68, 1.02):
                        w.panel(s, z+h, 2.5, .06, TEAL, .1)
                    for t in (-1.2, -.4, .4, 1.2):
                        w.panel(s+t, z, .06, 1.05, TEAL, .1)
            else:
                w.panel(s, z+.78, 1.72, 1.62, light, .06)
                if m.detail:
                    w.panel(s, z+.78, .1, 1.62, "e9e4d8", .09)
                    w.panel(s, z+.63, 1.95, .15, RUST, .1)
                if kind == 'a':
                    awning(m, w, s, z+2.62, 2.1)
    return w, n


def drains(m, w, z, top, spots):
    for s in spots:
        w.panel(s, z, .2, top-z, RUST, .14)
        if m.detail:
            w.box(s, top-.6, .5, .36, .5, RUST, .19)


def shops(m, a, b, seed, bay=3.75, base=0., high=3.2, canvas=False, canopy=False):
    """Street level with a terracotta plinth, tall panes and a canopy."""
    w = m.wall(a, b)
    n = max(1, round(w.length/bay))
    step = w.length/n
    w.panel(w.length/2, base, w.length, 1.45, TILE, .05)
    for k in range(n):
        s = step*(k+.5)
        light = LAMPS[0] if (k*5+seed) % 4 == 0 else SHOP
        w.panel(s, base+.62, step*.7, high-.62, light, .09)
        if m.detail:
            for t in (-1, 1):
                w.panel(s+t*step*.12, base+.62, .1, high-.62, TEAL, .12)
            w.panel(s, base+high-.85, step*.7, .1, TEAL, .12)
        if canvas and k % 3 != 2:
            awning(m, w, s, base+high+.75, step*.82, 1.05, 1.35, 8)
    if canopy:
        z = base+high+.75
        c = w.length/2
        m.quad(w.pt(.1, z-.8, 1.7), w.pt(w.length-.1, z-.8, 2.1),
               w.pt(w.length-.1, z, .08), w.pt(.1, z, .08), "a8a598")
        w.panel(c, z-1, w.length-.2, .22, RUST, 1.72)
        if m.detail:
            for k in range(n+1):
                s = .2+(w.length-.4)*k/n
                m.beam(w.pt(s, z-1.75, .1), w.pt(s, z-.88, 1.6), .07, DARK, 4)
                m.wire(w.pt(s, z-.95, .1), w.pt(s, z-.95, 1.6), .05, DARK)
    return w


def slopes(m, lines, paints, closed):
    """Roof planes between successive outlines, from the outer eave inward."""
    for (p, z), (q, h), paint in zip(lines, lines[1:], paints):
        n = len(p)
        for i in range(n if closed else n-1):
            k = (i+1) % n
            m.quad((*p[i], z), (*p[k], z), (*q[k], h), (*q[i], h), paint)


def box_ring(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def eave(m, w, z, paint=RUST, out=.45):
    w.panel(w.length/2, z-.3, w.length+2*out, .34, paint, out)


def condensers(m, x0, x1, y0, y1, z, n, along_x=True):
    """Rows of small air conditioners in the recessed roof well."""
    if not m.detail:
        m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, .55, "a5a7a2", bottom=False)
        return
    for i in range(n):
        for side in (.27, .73):
            t = (i+.5)/n
            u, v = (t, side) if along_x else (side, t)
            m.box(x0+(x1-x0)*u, y0+(y1-y0)*v, z, .85, .85, .8, "a9aca8",
                  top="6b7173", bottom=False)


def west_wing(m):
    roof = shingle("77716a")
    outer = box_ring(-103.5, -25.4, -33.3, 29.5)
    inner = box_ring(-81.6, -6.2, -54.6, 7.2)
    m.sides(outer, FOOT, outer, 15.1, STUCCO)
    court = inner[::-1]
    m.sides(court, .5, court, 14.8, STUCCO)
    slopes(m, [(box_ring(-103.95, -25.85, -32.85, 29.95), 15.05),
               (box_ring(-93.2, -16, -43, 19), 18.45),
               (box_ring(-89, -12.6, -47.2, 15.6), 16.95),
               (box_ring(-85.8, -10.2, -51, 11.4), 16.9),
               (box_ring(-82, -6.6, -54.2, 7.6), 14.8)],
           [roof, roof, "d5d3cb", roof], True)
    for w in m.walls(outer)+m.walls(court):
        eave(m, w, 15.05)
    # Shed dormers continue the ridge towards each eave.
    for y, sign, spots in ((-18.9, -1, (-88.7, -81.5, -74, -64.4, -53, -46)),
                           (21.9, 1, (-90, -83, -71.5, -61, -53.5, -49.4))):
        for x in spots:
            m.box(x, y, 16.2, 1.5, 5.4, 2.05, SHADE, top="b9b7af", bottom=False)
    for x, spots in ((-96.4, (15.5, 4.4, -6.2)), (-39.8, (-8.5, -15.5))):
        for y in spots:
            m.box(x, y, 16.2, 5.4, 1.5, 2.05, SHADE, top="b9b7af", bottom=False)
    condensers(m, -84, -54, -11.8, -10.5, 16.95, 18)
    condensers(m, -84, -54, 12.2, 14.4, 16.95, 18)
    condensers(m, -88.4, -86.4, -7, 9, 16.95, 9, False)
    condensers(m, -50.4, -48, -8, 8, 16.95, 9, False)
    up = (4.55, 8.1, 11.65)
    south, west = ((-103.5, -25.4), (-33.3, -25.4)), ((-103.5, 29.5), (-103.5, -25.4))
    w, _ = homes(m, *south, up, 'rawtlwra', 1)
    drains(m, w, 4.4, 15, (11.1, 29.6, 48.1, 63))
    shops(m, *south, 1, canopy=True, base=.6)
    w, _ = homes(m, *west, up, 'wrat', 4)
    drains(m, w, 4.4, 15, (14.6, 40.2))
    shops(m, *west, 2, canvas=True, base=.8)
    # Entry court on the east, then the short return beside the creek.
    homes(m, (-33.3, -25.4), (-33.3, -1.8), up, 'twatlw', 2)
    shops(m, (-33.3, -25.4), (-33.3, -1.8), 3, canopy=True, base=.6)
    homes(m, (-33.3, 12.8), (-33.3, 29.5), (.9,)+up, 'rwat', 7, court=True)
    w, _ = homes(m, (-33.3, 29.5), (-103.5, 29.5), (.9,)+up, 'wtrwaw', 5)
    drains(m, w, 1, 15, (14.8, 33.2, 51.7))
    for i, w in enumerate(m.walls(court)):
        homes(m, w.a, w.b, (1.15,)+up, ('rawt', 'wrtr')[i % 2], 8+i, court=True)
        drains(m, w, 1, 14.7, (w.length*(3/7 if w.length > 20 else .5),))
    m.cap(inner, 1, pavers("c9ab8c"))
    m.box(-67.2, -2.1, 1, 16.5, 5, .12, "ddd5c5", top=False, bottom=False)
    m.cap(rectangle(-67.2, -2.1, 16.5, 5), 1.12, "ddd5c5")
    m.cap(rectangle(-67.2, -2.1, 15.6, 4.1), 1.16, water("4fa9ac"))
    if m.detail:
        for x in (-75, -69, -63):
            m.column(x, 3.1, 1, .05, 2.5, DARK, 4, cap=False)
            m.column(x, 3.1, 3.1, 1.7, .55, "e39a72", 8, .1)
    m.light(-67, 2, 3.5, 9, "ffcf9a")


def entry(m):
    """The through passage, creek pavilion and garage entrance."""
    roof = shingle("77716a")
    body = box_ring(-33.3, -1.6, -10.5, 12.7)
    m.sides(body, FOOT, body, 15.5, STUCCO)
    m.quad((-43, 4.6, 18.1), (-33.3, -2.1, 15.4), (-10.2, -2.1, 15.4), (-10.2, 4.6, 18.1), roof)
    m.quad((-10.2, 4.6, 18.1), (-10.2, 13.2, 15.4), (-33.3, 13.2, 15.4), (-43, 4.6, 18.1), roof)
    m.tri((-10.5, -1.6, 15.4), (-10.5, 12.7, 15.4), (-10.5, 4.6, 18.05), STUCCO)
    m.box(-15.4, 1.1, 16.4, 6.8, 2.1, 1, "a5a7a2", bottom=False)
    front = m.wall((-33.3, -1.6), (-20.6, -1.6))
    c = front.length/2
    eave(m, front, 15.45, out=.5)
    # Plain corrugated cladding. The mural painted here is not reproduced.
    front.panel(c, 4.3, front.length, 10.7, "ddd5c9", .05)
    front.panel(c, .3, front.length-.7, 3.9, "4b5350", .05)
    for t in (-4.7, -1.9, 1.9, 4.7):
        m.column(*front.xy(c+t, .35), .2, .36, 4.1, "ded7ca", 8, cap=False)
    for j, z in enumerate((4.75, 8.2, 11.65)):
        front.panel(c, z, 4, 2.75, LAMPS[0] if j == 1 else "857d74", .09)
        balcony(m, front, c, z, 4.2, TEAL, .6)
        for t in (-4.2, 4.2):
            front.panel(c+t, z+.1, 1.5, 2.6, "58686a", .09)
            if m.detail:
                for u in (-.75, 0, .75):
                    front.panel(c+t+u, z+.1, .09, 2.6, TEAL, .13)
    north = m.wall((-21, 12.7), (-33.3, 12.7))
    eave(m, north, 15.45, out=.5)
    homes(m, (-21, 12.7), (-33.3, 12.7), (.9, 4.55, 8.1, 11.65), 'wtr', 3, court=True)
    # Garage entrance below three homes and a roof terrace.
    annex = box_ring(-20.6, -17.6, -10.5, -1.6)
    m.prism(annex, FOOT, 12.4, STUCCO, "d9d6ce")
    m.cap(box_ring(-20.2, -9.6, -10.9, -2), 12.48, "8b6a50")
    m.box(-15.5, -13.9, 12.4, 7, 5, .9, "b7b8b3", bottom=False)
    low = box_ring(-20.4, -26.8, -10.8, -17.6)
    m.prism(low, FOOT, 8.7, STUCCO, "dcd9d1")
    homes(m, (-20.6, -1.6), (-20.6, -17.6), (5.1, 8.7), 'wtaw', 6)
    homes(m, (-20.4, -17.6), (-20.4, -26.8), (5,), 'wt', 9)
    drive = m.wall((-20.6, -5), (-20.4, -26.6))
    drive.panel(9.5, .2, 10.5, 3.3, DARK, .12)
    drive.panel(9.5, 3.5, 11, .3, RUST, .14)
    homes(m, (-20.4, -26.8), (-10.8, -26.8), (5,), 'ar', 2)
    shops(m, (-20.4, -26.8), (-10.8, -26.8), 0, canvas=True)
    if m.detail:
        for w in m.walls(box_ring(-20.4, -9.8, -10.7, -1.8))[:4:3]:
            for h in (12.9, 13.45):
                w.panel(w.length/2, h, w.length, .07, TEAL, .02)
            for k in range(6):
                w.panel(w.length*(k+.5)/6, 12.4, .07, 1.1, TEAL, .02)
    # Pavilion turned towards Shoal Creek, with a stone foot and metal hat.
    a = .7854
    x, y = -15, 16.4
    plan = rectangle(x, y, 7.6, 7.6, a)
    m.sides(plan, FOOT, plan, 3.9, "cbb793")
    m.sides(plan, 3.9, plan, 15.3, STUCCO)
    hat = rectangle(x, y, 9.6, 9.6, a)
    for i in range(4):
        m.tri((*hat[i], 15.15), (*hat[(i+1) % 4], 15.15), (x, y, 17.95), "649d8e")
    m.cap(hat[::-1], 15.1, GREEN)
    for i, w in enumerate(m.walls(plan)):
        if i in (0, 3):
            continue
        for j, z in enumerate((4.7, 8.2, 11.7)):
            w.panel(3.8, z+.2, 3.3, 2.5, TEAL, .05)
            w.panel(3.8, z+.35, 2.9, 2.2, pane(i, j, 4), .09)
            if m.detail:
                for t in (-.5, .5):
                    w.panel(3.8+t, z+.35, .1, 2.2, TEAL, .12)
        balcony(m, w, 3.8, 11.65, 7.6, TEAL, 1.5)
        if m.detail:
            for s in (.6, 7):
                m.beam(w.pt(s, 7.6, .1), w.pt(s, 15.1, 1.7), .12, GREEN, 4)
    with m.drape():
        m.cap(box_ring(-33.1, -25.2, -20.7, -1.8), .07, pavers("b9785c"))
    m.light(-27, -4, 3.6, 9, "ffcf9a")


def parapet(m, a, b, z, h, base=FOOT, tint=CONCRETE):
    """A garage edge that can follow the ramp, with the street face on the right."""
    w = m.wall(a, b)
    n = w.length
    m.quad(w.pt(0, base), w.pt(n, base), w.pt(n, h+.95), w.pt(0, z+.95), tint)
    m.quad(w.pt(n, h, -.22), w.pt(0, z, -.22), w.pt(0, z+.95, -.22), w.pt(n, h+.95, -.22), tint)
    m.quad(w.pt(0, z+.95), w.pt(n, h+.95), w.pt(n, h+.95, -.22), w.pt(0, z+.95, -.22), "cbc6ba")
    return w


def garage(m):
    deck, e, d, s, n, x1 = "b6b1a6", 18.8, -6, -24.8, 13.6, 49.3
    x0 = -10.5
    m.quad((x0, s, 8.75), (e, s, 8.2), (e, d, 8.2), (x0, d, 8.75), deck)
    m.quad((e, s, 11.05), (x1, s, 11.05), (x1, d, 11.05), (e, d, 11.05), deck)
    m.quad((x0, d, 8.75), (x1, d, 10.95), (x1, n, 10.95), (x0, n, 8.75), deck)
    m.quad((x0, d, 8.7), (e, d, 8.2), (e, d, 9.85), (x0, d, 8.8), CONCRETE)
    m.quad((x1, d, 10.9), (e, d, 9.8), (e, d, 11.05), (x1, d, 11.05), CONCRETE)
    m.quad((e, d, 8.2), (e, s, 8.2), (e, s, 12), (e, d, 11.05), CONCRETE)
    left = parapet(m, (x0, s), (e, s), 8.75, 8.2, tint=STUCCO)
    right = parapet(m, (e, s), (x1, s), 11.05, 11.05, tint=STUCCO)
    creek = parapet(m, (x1, n), (x0, n), 10.95, 8.75)
    # Open decks behind mesh, above shopfronts on Third Street.
    for w, zs in ((left, (4.7,)), (right, (4.7, 7.8))):
        bays = round(w.length/4.9)
        step = w.length/bays
        for z in zs:
            for k in range(bays):
                u = step*(k+.5)
                w.panel(u, z+.5, step*.78, 1.95, DARK, .06)
                if m.detail:
                    for h in (.75, 1.1, 1.45):
                        w.panel(u, z+h, step*.78, .06, TEAL, .1)
                    for t in (-.26, 0, .26):
                        w.panel(u+t*step, z+.5, .08, 1.95, TEAL, .11)
        drains(m, w, 4.3, 8.9 if w is left else 11.7, [step*k for k in range(1, bays, 2)])
    shops(m, (x0+.3, s), (e, s), 5, bay=4.9, canvas=True)
    shops(m, (e, s), (x1, s), 2, bay=5.1, canvas=True)
    for i in range(3):
        z = -.4+3*i
        for k in range(8):
            creek.panel(4+7.4*k, z+1.1, 6.5, 1.55, DARK, .06)
    m.prism(box_ring(45.6, -24.9, 49.6, -19.8), 10.9, 13.4, STUCCO, "c9c6bd")
    # A few parked cars keep the scale of the open roof legible.
    paints = ("e8e8e4", "2c3034", "8e969b", "b3b6b5", "394a63", "a33a30", "d8d6cd")
    rows = [(-22.2, 'low', 0), (-12.4, 'low', 2), (-1.6, 'ramp', 1), (10.6, 'ramp', 4), (-21.8, 'high', 5), (-11, 'high', 3)]
    for y, part, seed in rows:
        left_x, count = {'low': (-7.5, 9), 'ramp': (-6, 18), 'high': (22, 8)}[part]
        for k in range(count):
            if (k*5+seed) % 7 in (1, 4):
                continue
            cx = left_x+2.8*k
            z = {'low': 8.75-.0188*(cx-x0), 'ramp': 8.75+.0368*(cx-x0), 'high': 11.05}[part]
            tint = paints[(k*3+seed) % 7]
            if m.detail:
                m.box(cx, y, z+.25, 1.8, 4.4, .6, tint, bottom=False)
                m.box(cx, y-.2, z+.85, 1.6, 2.3, .55, "333b40", top=tint, bottom=False)
            elif k % 2:
                m.box(cx, y, z+.1, 1.8, 4.4, 1, tint, bottom=False)
    for x in (4, 34):
        m.light(x, -3, 14, 12, "ffdfb0")


def east_wing(m):
    brown = shingle("6f5546")
    # The sloping roof wraps three sides of the smaller courtyard.
    outer = [(49.3, 21.4), (49.3, -24.9), (85.8, -24.9)]
    m.sides(outer[:2], FOOT, outer[:2], 11.3, STUCCO)
    far = (81.3, 30.4)
    for a, b in ((outer[1], outer[2]), (far, outer[0])):
        m.quad((*a, FOOT), (*b, FOOT), (*b, 11.3), (*a, 11.3), STUCCO)
    inner = [(84, -6), (61, -6), (61, 2.9), (82, 8.6)]
    slopes(m, [([(81.3, 30.8), (48.9, 21.7), (48.9, -25.3), (86.2, -25.3)], 11.25),
               ([(81.8, 21.9), (54.6, 14.3), (54.6, -16.2), (85, -16.2)], 13.45),
               ([(82, 18.8), (57, 11.8), (57, -13.6), (84.8, -13.6)], 12.35),
               ([(82, 14.2), (58.7, 7.7), (58.7, -9.6), (84.4, -9.6)], 12.25),
               ([(82, 9), (60.7, 3.1), (60.7, -6.3), (84, -6.3)], 11.05)],
           [brown, brown, "c8c4ba", brown], False)
    condensers(m, 64, 78, -13, -10.4, 12.3, 9)
    if m.detail:
        for i in range(9):
            m.box(64+1.55*i, 11.9+.42*i, 12.3, .85, .85, .8, "a9aca8", top="6b7173", bottom=False)
    condensers(m, 57.2, 58.6, -7, 5, 12.3, 6, False)
    for i, (a, b) in enumerate(zip(inner, inner[1:])):
        m.quad((*a, FOOT), (*b, FOOT), (*b, 11.1), (*a, 11.1), STUCCO)
        w, _ = homes(m, a, b, (.1, 4.4, 7.9), ('rwat', 'tw', 'wrta')[i], 3+i, court=True)
        eave(m, w, 11.15, out=.35)
    homes(m, (82.45, 8.6), (83.85, -6), (.1, 4.75, 8.2, 11.65), 'rtw', 7, court=True)
    m.cap([(61, -6), (84, -6), (82, 8.6), (61, 2.9)], -.4, pavers("c0ab90"))
    if m.detail:
        m.tree(76, 2, -.4, 7, "palm")
        m.tree(67, 0, -.4, 5, "oak")
    up = (4.45, 7.85)
    w, _ = homes(m, outer[1], outer[2], up, 'rlwara', 5)
    eave(m, w, 11.3, "d8cfc2", .3)
    drains(m, w, 4.2, 11, (7.3, 21.9, 29.2))
    shops(m, outer[1], outer[2], 1, canvas=True)
    w, _ = homes(m, far, outer[0], (.5,)+up, 'twrwa', 6)
    eave(m, w, 11.3, "d8cfc2", .3)
    # Four flat-roofed storeys fill the West Avenue frontage.
    slab = [(85.8, -27), (106.2, -27), (99.3, 36.2), (80.4, 31)]
    m.prism(slab, FOOT, 15.45, STUCCO, cap=False)
    x, y = 93, 3
    rim = [(px+(.32 if px < x else -.32), py+(.32 if py < y else -.32)) for px, py in slab]
    m.sides(rim[::-1], 15.05, rim[::-1], 15.45, SHADE)
    m.cap(rim, 15.05, "dcdad3")
    m.cap(slab, 15.45, STUCCO, holes=[rim])
    walls = m.walls(slab)
    up = (4.75, 8.2, 11.65)
    for i, pattern in enumerate(('raralr', 'aatlwratw', 'twrta')):
        w = walls[i]
        homes(m, w.a, w.b, up if i < 2 else (.8,)+up, pattern, 2+i, bay=3.5)
        drains(m, w, .2 if i < 2 else 0, 15.1,
               {0: (), 1: (7.1, 24.7, 49.4), 2: (9.8,)}[i])
    # The west face rises above the lower roof only as a blank party wall.
    shops(m, walls[0].a, walls[0].b, 0, canvas=True)
    shops(m, walls[1].a, walls[1].b, 3, canvas=True)
    # Projecting entrance bay, continued above the roof.
    turn = .1088
    m.box(101.1, 6, FOOT, 5.8, 7.2, 20.6, STUCCO, turn, top="d8d5cc", bottom=False)
    bay = rectangle(101.1, 6, 5.8, 7.2, turn)
    w = m.wall(bay[1], bay[2])
    w.panel(3.6, 0, 7.2, 4.3, metal("2f8d7b"), .05)
    w.panel(3.6, .3, 3.6, 3, LAMPS[0], .09)
    for j, z in enumerate(up):
        w.panel(3.6, z, 3.4, 2.5, TEAL, .05)
        w.panel(3.6, z+.1, 3, 2.3, pane(j, 1, 2), .09)
        balcony(m, w, 3.6, z, 3.8, TEAL)
    for x, y in ((93.5, 17), (95.5, -7)):
        condensers(m, x-1.4, x+1.4, y-5, y+5, 15.05, 7, False)
    for x, y in ((90, -28.6), (100, -28.6), (106.6, -14), (104.3, 14)):
        m.light(x, y, 3.4, 6, "ffcf9a")


def build(m):
    west_wing(m)
    entry(m)
    garage(m)
    east_wing(m)
