"""Pacific Electric Building, 1905, at Sixth and Main in downtown Los Angeles.

The front is Main Street, on the negative Y side. Sixth Street runs along
negative X and Los Angeles Street along positive Y. Zero is the pavement on
Main Street. The envelope and roof levels follow the 2023 federal lidar.
"""
from math import cos, pi, sin, tau

from art import brick, glass, warm, water

FRONT, BACK = -43.15, 43.1          # Main and Los Angeles Street walls
NOSE, SIDE, END = -31.7, -29.7, 33.1  # Sixth Street walls, then the party wall
STEP = -17.8                        # the four bays by Main stand two metres out

PLACE = dict(
    name="Pacific Electric Building",
    at=[-118.24975227, 34.0446463],
    angle=-131.5,
    group="attraction",
    view=[-12, -22, 18, 17.7, 58, 148],
    detail=75,
    replace=[[(NOSE, FRONT), (END, FRONT), (END, BACK), (SIDE, BACK), (SIDE, STEP), (NOSE, STEP)]],
    lot=dict(ground=[(NOSE-1, FRONT-1), (END+.15, FRONT-1), (END+.15, BACK+1),
                     (SIDE-1, BACK+1), (SIDE-1, STEP+1), (NOSE-1, STEP+1)], surface="plaza"),
)

BRICK = brick("cf9f7a")
BAND = brick("c39270")
TERRA = "d9b18a"
SHADE = "a9795a"
CORNICE = "d8b98e"
BASE = "d6ab7f"
STUCCO = "cbb08e"
PANE = glass("39444b")
CURTAIN = glass("a7a79f")
FRAME = "292b2b"
LAMP = warm("39444b")
PLASTER = "d5ccb8"
PARTY = "d9d3c5"
COURT = glass("55595a")
SOFT = glass("8d8d84")              # a row of court windows seen from afar
ROOF = "adbbae"
DECK = "a48675"
STEEL = "9aa2a3"
WHITE = "dadcda"
AWNING = "30343a"

DEEP = -.5                          # the glass line behind the brick
RISE, FIRST = 3.66, 9.0             # storey height and the first sill
WINDOW = 2.35
SPRING, CROWN = 34.9, 38.3
ROOFTOP, TERRACE = 41.45, 31.45
AWAY = ((-12, 24.9, -17.5, -6.8), (-12, 24.9, 12.9, 24.2))  # the light courts


def room(key):
    """The same rooms are occupied near and far."""
    return (key*7919+key*key*31) % 97 / 97


def block(w, s0, s1, z0, z1, out, back, paint, faces="ftblr"):
    m, p = w.model, w.pt
    if "f" in faces:
        m.quad(p(s0, z0, out), p(s1, z0, out), p(s1, z1, out), p(s0, z1, out), paint)
    if "t" in faces:
        m.quad(p(s0, z1, back), p(s0, z1, out), p(s1, z1, out), p(s1, z1, back), paint)
    if "b" in faces:
        m.quad(p(s0, z0, back), p(s1, z0, back), p(s1, z0, out), p(s0, z0, out), paint)
    if "l" in faces:
        m.quad(p(s0, z0, back), p(s0, z0, out), p(s0, z1, out), p(s0, z1, back), paint)
    if "r" in faces:
        m.quad(p(s1, z0, out), p(s1, z0, back), p(s1, z1, back), p(s1, z1, out), paint)


def arch(w, s, r, spring, top, out, back, paint, n, trim=None):
    """Masonry above a round opening, with its soffit."""
    m, p = w.model, w.pt
    pts = [(s-r*cos(pi*i/n), spring+r*sin(pi*i/n)) for i in range(n+1)]
    for (a, b), (c, d) in zip(pts, pts[1:]):
        m.quad(p(a, b, out), p(c, d, out), p(c, top, out), p(a, top, out), paint)
        if m.detail:
            m.quad(p(a, b, back), p(c, d, back), p(c, d, out), p(a, b, out), paint)
    if trim:
        far = [(s-(r+.42)*cos(pi*i/n), spring+(r+.42)*sin(pi*i/n)) for i in range(n+1)]
        for (a, b), (c, d), (e, f), (g, h) in zip(pts, pts[1:], far, far[1:]):
            m.quad(p(a, b, out+.09), p(c, d, out+.09), p(g, h, out+.09), p(e, f, out+.09), trim)


def fan(w, s, r, z, out, paint, n=8, low=0):
    m, p = w.model, w.pt
    for i in range(n):
        a, b = pi*(low+(1-low)*i/n), pi*(low+(1-low)*(i+1)/n)
        m.tri(p(s, z, out), p(s+r*cos(a), z+r*sin(a), out), p(s+r*cos(b), z+r*sin(b), out), paint)


def disc(w, s, z, r, back, out, paint, n=8):
    m, p = w.model, w.pt
    ring = [(s+r*cos(tau*i/n), z+r*sin(tau*i/n)) for i in range(n)]
    for (a, b), (c, d) in zip(ring, ring[1:]+ring[:1]):
        m.quad(p(a, b, back), p(a, b, out), p(c, d, out), p(c, d, back), paint)
        m.tri(p(s, z, out), p(a, b, out), p(c, d, out), paint)


def capital(w, s, width, out):
    """A plain stylised bell with two scrolls and a few broad leaves."""
    m, p = w.model, w.pt
    a, b, z0, z1 = width/2-.08, width/2+.16, SPRING+.1, 37.75
    lo = [p(s-a, z0, out-.1), p(s-a, z0, out+.14), p(s+a, z0, out+.14), p(s+a, z0, out-.1)]
    hi = [p(s-b, z1, out-.1), p(s-b, z1, out+.5), p(s+b, z1, out+.5), p(s+b, z1, out-.1)]
    for i in range(3):
        m.quad(lo[i], lo[i+1], hi[i+1], hi[i], TERRA)
    block(w, s-b-.1, s+b+.1, z1, 38.12, out+.62, out-.1, TERRA)
    if not m.detail:
        return
    block(w, s-a-.1, s+a+.1, z0-.34, z0, out+.24, out-.1, TERRA)
    r = min(.52, width*.24)
    for side in (-1, 1):
        disc(w, s+side*(b-r*.72), 37.14, r, out+.2, out+.68, TERRA)
        disc(w, s+side*(b-r*.72), 37.14, r*.42, out+.68, out+.76, SHADE, 6)
    n = max(2, round(width/.62))
    for row, (z, k) in enumerate(((35.05, .22), (35.75, .34))):
        for i in range(n-row):
            c = s+(i-(n-row-1)/2)*width/n
            h = width/n*.38
            m.quad(p(c-h, z, out+k-.02), p(c+h, z, out+k-.02), p(c+h*.8, z+.7, out+k+.2),
                   p(c-h*.8, z+.7, out+k+.2), SHADE if row else TERRA)


def chicago(w, s, width, z, h, key):
    """A fixed centre light between two narrow sashes."""
    m, half = w.model, width/2
    q = room(key)
    if q < .2:
        a, b = (-.48, .48) if q < .1 else (-.24, .48)
        w.panel(s+(a+b)/2*width, z, (b-a)*width, h, LAMP, DEEP+.06)
    if not m.detail:
        return
    if q > .55:
        w.panel(s, z, width*.5, h, CURTAIN, DEEP+.06)
    if .4 < q < .8:
        w.panel(s-width*.37, z, width*.2, h*(1 if q < .6 else .5), CURTAIN, DEEP+.06)
    for t in (-.25, .25):
        w.panel(s+t*width, z, .2, h, FRAME, DEEP+.12)
    for t in (-1, 1):
        w.panel(s+t*(half-.06), z, .12, h, FRAME, DEEP+.12)
        w.panel(s+t*width*.375, z+h*.5, width*.25, .1, FRAME, DEEP+.12)
    w.panel(s, z+h-.12, width, .12, FRAME, DEEP+.13)


def broad(w, s, width, key):
    """One wide bay: seven sash windows under a round head."""
    m, r = w.model, width/2
    for i in range(7):
        chicago(w, s, width, FIRST+RISE*i, WINDOW, key*11+i)
    arch(w, s, r, SPRING, CROWN, 0, DEEP, BRICK, 10 if m.detail else 5, TERRA if m.detail else None)
    if room(key*11+7) < .24:
        fan(w, s, r*.98, SPRING, DEEP+.06, LAMP, 8 if m.detail else 5)
    if m.detail:
        if room(key*11+7) > .5:
            fan(w, s, r*.8, SPRING, DEEP+.06, CURTAIN, 8)
        for t in (-.42, .42):
            w.panel(s+t*r, SPRING, .14, r*.88, FRAME, DEEP+.12)
        w.panel(s, SPRING+r*.5, r*1.7, .12, FRAME, DEEP+.12)
        # Relief in the spandrels between neighbouring round heads.
        for t in (-1, 1):
            disc(w, s+t*(r+.55), 37.55, .36, 0, .2, TERRA, 6)


def narrow(w, s, width, key):
    """A solid pier with small sashes, a porthole and paired capitals."""
    m = w.model
    out = .3
    block(w, s-width/2, s+width/2, 8.6, CROWN, out, DEEP, BRICK, "flr")
    for i in range(7):
        z, q = FIRST+RISE*i, room(key*13+i)
        paint = LAMP if q < .2 else CURTAIN if q > .75 and m.detail else PANE
        if i < 6:
            w.panel(s, z+.12, 1.3, 2.1, paint, out+.03)
            if m.detail:
                w.panel(s, z+1.12, 1.3, .1, FRAME, out+.05)
                block(w, s-.8, s+.8, z-.1, z+.08, out+.14, out, TERRA, "ft")
        else:
            w.arch(s, z+.2, 1.3, 1.9, paint, out+.03, 6 if m.detail else 4)
    capital(w, s-width*.29, width*.36, out)
    capital(w, s+width*.29, width*.36, out)
    if m.detail:
        disc(w, s, 36.3, .5, out, out+.06, TERRA, 10)
        disc(w, s, 36.3, .36, out+.06, out+.08, FRAME, 10)


def upper(w, left, bays, key):
    """`bays` lists (kind, pitch) from the left. Solid ends carry capitals."""
    s, spots = left, []
    for i, (kind, pitch) in enumerate(bays):
        c = s+pitch/2
        if kind == "A":
            half = pitch/2-.68
            broad(w, c, half*2, key+i)
            spots.append((c, half*2))
        elif kind == "B":
            narrow(w, c, pitch, key+i)
        s += pitch
    # Brick piers fill what the openings leave. Bands cross behind them.
    openings = [(c-o/2, c+o/2) for c, o in spots]
    cuts = [0]+[x for o in openings for x in o]+[w.length]
    for a, b in zip(cuts[::2], cuts[1::2]):
        if b-a > .02:
            block(w, a, b, 8.6, CROWN, 0, DEEP, BRICK, "flr")
    for a, b in openings:
        for i in range(8):
            z0 = 8.6 if i == 0 else FIRST+RISE*(i-1)+WINDOW
            z1 = FIRST+RISE*i if i < 7 else SPRING-.05
            block(w, a, b, z0, z1, -.16 if i < 7 else -.02, DEEP, BAND if i < 7 else TERRA,
                  "ftb" if w.model.detail else "f")
    return openings


def belt(m, spec, paint):
    """Mouldings along the three streets as (z, projection) steps."""
    for (z0, d0), (z1, d1) in zip(spec, spec[1:]):
        lo, hi = street(d0), street(d1)
        for i in range(len(lo)-1):
            m.quad((*lo[i], z0), (*lo[i+1], z0), (*hi[i+1], z1), (*hi[i], z1), paint)


def street(d):
    """From the party wall on Los Angeles Street round to the one on Main."""
    return [(END, BACK+d), (SIDE-d, BACK+d), (SIDE-d, STEP+d), (NOSE-d, STEP+d),
            (NOSE-d, FRONT-d), (END, FRONT-d)]


def shell(m):
    path = street(DEEP)
    for a, b in zip(path, path[1:]):
        m.quad((*a, 0), (*b, 0), (*b, 41.2), (*a, 41.2), PANE)
    x0, x1 = 2.8, 24.9
    ring = [(NOSE-DEEP, FRONT-DEEP), (END, FRONT-DEEP), (END, -24.8), (x0, -24.8), (x0, -17.5), (-12, -17.5),
            (-12, 24.2), (END, 24.2), (END, BACK+DEEP), (SIDE-DEEP, BACK+DEEP), (SIDE-DEEP, STEP+DEEP),
            (NOSE-DEEP, STEP+DEEP)]
    m.cap(ring, ROOFTOP, ROOF)
    # Walls round the courts and the raised storeys above the terrace.
    for a, b, z in (((END, -24.8), (x0, -24.8), TERRACE), ((x0, -24.8), (x0, -17.5), TERRACE),
                    ((x0, -17.5), (-12, -17.5), 9), ((-12, -17.5), (-12, 24.2), 9),
                    ((-12, 24.2), (24.9, 24.2), 9), ((24.9, 24.2), (END, 24.2), TERRACE)):
        m.quad((*a, z), (*b, z), (*b, ROOFTOP), (*a, ROOFTOP), PLASTER)
    for a, b in (((24.9, 24.2), (24.9, 12.9)), ((24.9, 12.9), (-12, 12.9)), ((-12, -6.8), (24.9, -6.8)),
                 ((24.9, -6.8), (24.9, -17.5)), ((24.9, -17.5), (x0, -17.5))):
        m.quad((*a, 9), (*b, 9), (*b, TERRACE), (*a, TERRACE), PLASTER)
    m.cap([(x0, -24.8), (END, -24.8), (END, 24.2), (24.9, 24.2), (24.9, 12.9), (-12, 12.9), (-12, -6.8),
           (24.9, -6.8), (24.9, -17.5), (x0, -17.5)], TERRACE, DECK)
    for a, b, z in ((FRONT-DEEP, -24.8, ROOFTOP), (-24.8, 24.2, TERRACE), (24.2, BACK+DEEP, ROOFTOP)):
        m.quad((END, a, 0), (END, b, 0), (END, b, z), (END, a, z), PARTY)
    for a, b in ((FRONT, FRONT-DEEP), (BACK+DEEP, BACK)):
        m.quad((END, a, 0), (END, b, 0), (END, b, 39.5), (END, a, 39.5), BRICK)
    # Gabled skylights over the old concourse close the bottom of the courts.
    for u, v, y0, y1 in AWAY:
        mid, tint = (y0+y1)/2, "6f7573"
        m.quad((u, y0, 9.1), (v, y0, 9.1), (v, mid, 10.6), (u, mid, 10.6), tint)
        m.quad((u, mid, 10.6), (v, mid, 10.6), (v, y1, 9.1), (u, y1, 9.1), tint)


def plain(m):
    """Court and party walls have small unadorned sashes."""
    walls = [((-12, -17.5), (-12, -6.8), 7, 3), ((-12, 12.9), (-12, 24.2), 7, 4),
             ((-12, 24.2), (24.9, 24.2), 7, 14), ((24.9, 12.9), (-12, 12.9), 5, 14),
             ((-12, -6.8), (24.9, -6.8), 5, 14), ((24.9, -17.5), (-12, -17.5), 5, 14),
             ((24.9, -6.8), (24.9, -17.5), 5, 4), ((24.9, 24.2), (24.9, 12.9), 5, 4)]
    for k, (a, b, rows, n) in enumerate(walls):
        w = m.wall(a, b)
        for row in range(1, rows+1):
            z = FIRST+.1+RISE*row
            pitch = w.length/n
            if not m.detail:
                w.panel(w.length/2, z+.2, w.length-1.4, 1.5, SOFT, .04)
            for i in range(n):
                q = room(k*53+row*17+i)
                if q < .16:
                    w.panel(pitch*(i+.5), z, 1.45, 1.9, LAMP, .07)
                elif m.detail:
                    w.panel(pitch*(i+.5), z, 1.45, 1.9, CURTAIN if q > .8 else COURT, .05)
    # The ninth floor of the wings keeps its round heads above the terrace.
    for k, (a, b, n) in enumerate((((-12, -6.8), (-12, 12.9), 4), ((-12, 24.2), (24.9, 24.2), 7),
                                   ((32.8, -24.8), (2.8, -24.8), 6))):
        w = m.wall(a, b)
        for i in range(n):
            s = w.length*(i+.5)/n
            paint = LAMP if room(k*29+i+3) < .3 else PANE
            fan(w, s, 1.7, 35.6, .06, paint, 10 if m.detail else 5)
            if m.detail:
                w.panel(s, 35.6, .12, 1.65, WHITE, .09)
                if k != 1:
                    w.panel(s, 32, 2.2, 2.4, PANE, .06)
    w = m.wall((END, FRONT), (END, BACK))
    for i, s in enumerate((4, 8, 12, 16, 70, 74, 78, 82)):
        for row in range(5, 8):
            if s < 20 and row == 5:
                continue
            w.panel(s, FIRST+RISE*row, 1.3, 1.9, LAMP if room(i*5+row) < .2 else COURT, .04)


def ground(m, main, near, long, rear, spans):
    """Shops on Main, the arcade on Sixth and the stuccoed garage side."""
    # Main Street: broad shop windows with a high transom.
    a = main.length
    cuts = [0]+[x for o in spans[0] for x in o]+[a]
    for s0, s1 in zip(cuts[::2], cuts[1::2]):
        block(main, s0, s1, 0, 7.5, .06, DEEP, BASE, "flr")
        if m.detail:
            block(main, s0, s1, 0, 1.8, .24, .06, BASE, "ftlr")
            block(main, s0, s1, 6.5, 6.95, .22, .06, TERRA)
    for i, (s0, s1) in enumerate(spans[0]):
        c, wide = (s0+s1)/2, s1-s0
        gate = i == 5
        if gate:
            main.panel(c, 0, wide, 5.4, "35383a", DEEP+.05)
        else:
            if i in (0, 1, 3, 4):
                main.panel(c, .7, wide*.94, 3.5, warm("4b4a45"), DEEP+.05)
            block(main, s0, s1, 0, .62, DEEP+.22, DEEP, FRAME, "ft")
        block(main, s0, s1, 4.4, 4.75, DEEP+.25, DEEP, FRAME, "ftb")
        block(main, s0, s1, 7.1, 7.5, 0, DEEP, BASE, "fb")
        if m.detail:
            for t in (-.25, 0, .25):
                main.panel(c+t*wide, .1 if gate else .62, .1, 6.5, "4c5052" if gate else FRAME, DEEP+.1)
        if i < 3:
            # Dark awnings, left without their lettering.
            p = main.pt
            m.quad(p(s0, 3.5, 2.3), p(s1, 3.5, 2.3), p(s1, 5.5, 0), p(s0, 5.5, 0), AWNING)
            m.quad(p(s0, 5.45, 0), p(s1, 5.45, 0), p(s1, 3.45, 2.3), p(s0, 3.45, 2.3), AWNING)
            block(main, s0, s1, 3.1, 3.5, 2.31, 2.26, AWNING, "f")
            m.tri(p(s0, 3.5, 2.3), p(s0, 5.5, 0), p(s0, 3.5, 0), AWNING)
            m.tri(p(s1, 3.5, 2.3), p(s1, 3.5, 0), p(s1, 5.5, 0), AWNING)
    # Doorways below the narrow bays.
    for w, spots, out in ((main, (23.45, 33.9, 56.85, 61.05), .06), (rear, (2.95, 7.05, 27.28, 31.38), .05)):
        for s in spots:
            w.panel(s, 0, 1.9, 3.7, PANE, out+.05 if w is rear else .29)
    # Sixth Street: one round arch to each bay.
    for k, (w, openings) in enumerate(((near, spans[1]), (long, spans[2]))):
        cuts = [0]+[x for o in openings for x in o]+[w.length]
        for s0, s1 in zip(cuts[::2], cuts[1::2]):
            block(w, s0, s1, 0, 7.5, 0, DEEP, BASE, "flr")
            if m.detail:
                block(w, s0, s1, 0, 1.3, .16, 0, BASE, "ftlr")
                block(w, s0, s1, 3.95, 4.3, .14, 0, TERRA)
        for i, (s0, s1) in enumerate(openings):
            c, r = (s0+s1)/2, (s1-s0)/2
            arch(w, c, r, 4.3, 7.5, 0, DEEP, BASE, 10 if m.detail else 5, TERRA if m.detail else None)
            block(w, s0, s1, 0, .8, -.1, DEEP, BASE, "ft")
            if (i+k*3) % 3 == 1:
                w.panel(c, .8, r*1.92, 3.5, warm("4b4a45"), DEEP+.05)
            if m.detail:
                for t in (-.5, 0, .5):
                    w.panel(c+t*r, .8, .13, 3.5+r*(.84 if t else .98), FRAME, DEEP+.1)
                w.panel(c, 4.2, r*2, .16, FRAME, DEEP+.1)
    # The restaurant's projecting sign, left blank.
    s = long.length*.52
    block(long, s-.16, s+.16, 4.7, 7.0, 2.3, .25, "82332d")
    if m.detail:
        block(long, s-.2, s+.2, 7.0, 7.1, 2.35, .2, FRAME)
        block(long, s-.2, s+.2, 4.6, 4.7, 2.35, .2, FRAME)
    # Los Angeles Street: plain stucco piers, vents above and a gated garage.
    cuts = [0]+[x for o in spans[3] for x in o]+[rear.length]
    for s0, s1 in zip(cuts[::2], cuts[1::2]):
        block(rear, s0, s1, 0, 7.5, .05, DEEP, STUCCO, "flr")
    for i, (s0, s1) in enumerate(spans[3]):
        c, wide = (s0+s1)/2, s1-s0
        block(rear, s0, s1, 4.1, 7.5, -.12, DEEP, STUCCO, "fb")
        if i in (2, 5):
            rear.panel(c, 0, wide, 4.1, "4a4e50", DEEP+.05)
        elif i in (0, 4, 7):
            rear.panel(c, .5, wide*.94, 3.0, warm("4b4a45"), DEEP+.05)
        if m.detail:
            rear.panel(c, 5.0, wide*.8, 1.7, "7c7f7e", -.08)
            for j in range(4):
                rear.panel(c, 5.2+j*.4, wide*.8, .1, "53585a", -.05)
            for t in (-.3, 0, .3):
                rear.panel(c+t*wide, 0, .1, 4.1, FRAME, DEEP+.1)


def arcade(m, a, b, height, n):
    """A roof garden parapet pierced by a row of round openings."""
    for w in (m.wall(a, b), m.wall(b, a)):
        pitch = w.length/n
        r = pitch*.36
        z = TERRACE
        spring = z+height-.45-r
        if not m.detail:
            # Far away the openings are square, between the same piers.
            for i in range(n+1):
                w.panel(min(max(pitch*i, pitch*.07), w.length-pitch*.07), z, pitch*(.28 if 0 < i < n else .14),
                        height, PLASTER, .16)
            w.panel(w.length/2, z, w.length, .55, PLASTER, .165)
            w.panel(w.length/2, z+height-.7, w.length, .7, PLASTER, .165)
            block(w, 0, w.length, z+height, z+height+.02, .16, 0, PLASTER, "t")
            continue
        for i in range(n):
            c = pitch*(i+.5)
            arch(w, c, r, spring, z+height, .16, -.16, PLASTER, 6)
            block(w, c-r, c+r, z, z+.55, .16, -.16, PLASTER, "ft")
            for s0, s1 in ((c-pitch/2, c-r), (c+r, c+pitch/2)):
                block(w, s0, s1, z, z+height, .16, -.16, PLASTER, "flr")
        block(w, 0, w.length, z+height, z+height+.02, .16, 0, PLASTER, "t")


def mast(m, x, y):
    """A slim three-legged radio lattice with a wide head."""
    z0, z1 = ROOFTOP, 62.6
    legs = [(x+.55*cos(tau*i/3), y+.55*sin(tau*i/3)) for i in range(3)]
    for p in legs:
        m.beam((*p, z0), (*p, z1), .075 if m.detail else .1, WHITE, 3)
    steps = 14 if m.detail else 5
    for j in range(steps):
        a, b = z0+(z1-z0)*j/steps, z0+(z1-z0)*(j+1)/steps
        for i in range(3):
            m.beam((*legs[i], a), (*legs[(i+1) % 3], b), .045 if m.detail else .07, WHITE, 3)
    for i in range(3):
        t = tau*i/3+.6
        end = (x+3.6*cos(t), y+3.6*sin(t))
        m.beam((x, y, z1), (*end, z1+.4), .09, WHITE, 3)
        m.beam((x, y, 51.9), (x+1.5*cos(t), y+1.5*sin(t), 52), .08, WHITE, 3)
        m.wire((x, y, 60.5), (x+6.2*cos(t), y+6.2*sin(t), z0+.1), .03, "777d80")
    m.beam((x, y, z1), (x, y, 64.7), .07, WHITE, 3)


def rooftop(m):
    # The curb behind the cornice.
    outer, inner = street(-.45), street(-.95)
    for a, b, c, d in zip(outer, outer[1:], inner, inner[1:]):
        m.quad((*a, 41.2), (*b, 41.2), (*b, 42.2), (*a, 42.2), CORNICE)
        m.quad((*d, ROOFTOP), (*c, ROOFTOP), (*c, 42.2), (*d, 42.2), CORNICE)
        m.quad((*a, 42.2), (*b, 42.2), (*d, 42.2), (*c, 42.2), CORNICE)
    for x, y, w, d in ((END-.25, -33.7, .5, 17), (END-.25, 36.8, .5, 10.4), (-12.2, 3.35, .4, 41.7),
                       (7, 24.4, 38, .4), (-4.7, -17.7, 14.6, .4)):
        m.box(x, y, ROOFTOP, w, d, 1.15, PLASTER, bottom=False)
    # Penthouse of the former club, a long flat-topped metal vault.
    a, b = 2.8, 32.5
    sect = [(-42.0, ROOFTOP), (-37.6, 45.3), (-33.8, 45.6), (-29.7, 45.3), (-25.3, ROOFTOP)]
    skin = "bcc3c6"
    for (y0, z0), (y1, z1) in zip(sect, sect[1:]):
        m.quad((a, y0, z0), (b, y0, z0), (b, y1, z1), (a, y1, z1), skin)
    for i in range(1, 4):
        p, q, r = sect[0], sect[i], sect[i+1]
        m.tri((b, *p), (b, *q), (b, *r), PLASTER)
        m.tri((a, *p), (a, *r), (a, *q), PLASTER)
    for i in range(5):
        x = 5.8+i*5.9
        for side in (0, 1):
            (y0, z0), (y1, z1) = (sect[0], sect[1]) if side == 0 else (sect[4], sect[3])
            pair = (-.95, .95) if m.detail else (0,)
            for t in pair:
                h = .72 if m.detail else 1.7
                lo, hi = .36, .68
                pts = [(x+t-h, y0+(y1-y0)*lo, z0+(z1-z0)*lo+.12), (x+t+h, y0+(y1-y0)*lo, z0+(z1-z0)*lo+.12),
                       (x+t+h, y0+(y1-y0)*hi, z0+(z1-z0)*hi+.12), (x+t-h, y0+(y1-y0)*hi, z0+(z1-z0)*hi+.12)]
                m.quad(*(pts if side == 0 else pts[::-1]), LAMP if (i*3+side) % 5 == 0 else PANE)
        if m.detail and i in (1, 2, 3):
            m.column(x+2.9, -33.8, 45.5, .5, .4, WHITE, 8, upper=.3)
    # The rotunda's eight-sided skylight.
    x, y = -6.4, -28.1
    m.column(x, y, ROOFTOP, 4.75, 2.05, "7f8886", 8, cap=False, phase=pi/8)
    m.column(x, y, 43.5, 4.85, 1.75, glass("6c797c"), 8, upper=.35, cap="9ba4a2", phase=pi/8)
    if m.detail:
        for i in range(8):
            t = tau*(i+.5)/8
            m.beam((x+4.8*cos(t), y+4.8*sin(t), 43.56), (x+.35*cos(t), y+.35*sin(t), 45.3), .07, "c9cfcb", 3)
    # Its stair projects into the west court.
    m.column(-8.2, -18.2, 9, 3.6, 31.4, PLASTER, 20 if m.detail else 10, cap=ROOF)
    for j in range(1, 8):
        for i in range(3):
            t = pi/2+(i-1)*.72
            if j == 7 or m.detail:
                c, s = cos(t), sin(t)
                px, py, z = -8.2+3.66*c, -18.2+3.66*s, FIRST+RISE*j
                m.quad((px+.5*s, py-.5*c, z), (px-.5*s, py+.5*c, z), (px-.5*s, py+.5*c, z+1.9),
                       (px+.5*s, py-.5*c, z+1.9), LAMP if j == 7 and i == 1 else COURT)
    # Plant along the Sixth Street wing, with its pair of cooling towers.
    green = "5ba592"
    m.box(-23.3, .6, ROOFTOP, 2.0, 9.6, 3.0, STEEL, bottom=False)
    m.box(-18.8, -11.8, ROOFTOP, 3.0, 3.6, 2.5, STEEL, bottom=False)
    m.box(-20.2, -7.2, ROOFTOP, 2.6, 2.6, 3.1, "b2b6b5", bottom=False)
    for px in (-25.8, -20.6):
        m.box(px, 9.4, ROOFTOP, 4.4, 4.6, 5.0, "8d9493", bottom=False)
        m.column(px, 9.4, 46.45, 1.75, .95, "6d7473", 14 if m.detail else 8, cap="33383a")
    m.box(-11.2, -39.1, ROOFTOP, 5.0, 1.5, 1.6, "7e8685", bottom=False)
    m.box(-22.2, 29.8, ROOFTOP, 2.4, 2.4, 1.6, STEEL, bottom=False)
    for px, py, d in ((-9.6, 34.2, 5.4), (-5.5, 33.4, 4.2)):
        m.box(px, py, ROOFTOP+.12, 3.4, d, .28, "2f3942", bottom=False)
    if m.detail:
        for px in (-21.4, -20.8):
            m.rail([(px, -6, 42.7), (px, 5.6, 42.7), (px, 5.6, 44.8), (px, 7, 44.8)], .17, green, 5)
        m.rail([(-28, 6.4, 43.4), (-18.4, 6.4, 43.4)], .19, green, 5)
        for px, py in ((-23, -30), (-19, -34), (-15, 33), (2, 36), (12, 31), (21, 37), (-24, 37), (15, 39)):
            m.box(px, py, ROOFTOP, .9, .9, .8, STEEL, bottom=False)
        # Service walks on the pale membrane.
        for px, py, w, d in ((-15.2, 3, .35, 36), (8, 27.6, 40, .35), (-15, -33, .35, 14)):
            m.box(px, py, ROOFTOP, w, d, .1, "8f7f74", bottom=False)
    # Stair and lift house by Los Angeles Street.
    m.box(29.6, 27.9, TERRACE, 6.9, 7.3, 14.4, PARTY, top=ROOF, bottom=False)
    m.box(28.4, 21.6, TERRACE, 4.2, 5.2, 7.5, PARTY, top=ROOF, bottom=False)
    mast(m, -16.6, -22.3)
    m.column(-29.0, -40.8, ROOFTOP, .16, 14.35, WHITE, 6, upper=.07)
    m.column(-29.0, -40.8, 55.7, .2, .3, "c7a14e", 6)


def garden(m):
    """Pool terrace between the courts, eight floors up."""
    top = 33.1
    m.box(22.7, 4.3, TERRACE, 15.2, 16.2, top-TERRACE, "b69a80", bottom=False)
    m.box(23.4, 3.0, top, 5.0, 8.8, .12, "d8cbb2", bottom=False)
    m.quad((21.4, -.9, top+.16), (25.4, -.9, top+.16), (25.4, 6.9, top+.16), (21.4, 6.9, top+.16), water("55bfc4"))
    m.box(17.7, 3.4, top, 2.2, 2.2, .3, "d8cbb2", top=water("63c0c4"), bottom=False)
    arcade(m, (-11.7, -6.6), (24.9, -6.6), 3.15, 12)
    arcade(m, (-11.7, 12.7), (24.9, 12.7), 3.15, 12)
    arcade(m, (32.9, -24.4), (32.9, 18.6), 2.35, 14)
    m.box(26.6, -12.2, TERRACE, 1.5, 9.6, 1.0, "5f7a4c", bottom=False)
    for px, py, w, d, h in ((9, -21, 5, 3, 2.0), (19, -20.6, 3.6, 3, 1.8)):
        m.box(px, py, TERRACE, w, d, h, WHITE, bottom=False)
    if not m.detail:
        return
    for i in range(6):
        for py in (-1.6, 7.6):
            px = -8.4+i*4.1
            m.column(px, py, TERRACE, .24, 2.7, PLASTER, 6)
            if i % 2:
                m.box(px+2, py, TERRACE, 1.3, 1.3, .6, "7a5b48", top="596f46", bottom=False)
                m.tree(px+2, py, TERRACE+.5, 2.3)
    for px, py in ((-6, 3), (1.5, 1.4), (6, 5), (10.5, 2.4)):
        m.column(px, py, TERRACE, .05, 2.2, FRAME, 4)
        m.column(px, py, TERRACE+2.1, 1.3, .45, "d9ceb9", 8, upper=.05)
        m.box(px, py, TERRACE, 1.0, 1.0, .72, "5d5148", bottom=False)
    for i in range(5):
        m.box(28.6, -1+i*2.1, top, 1.9, .7, .38, "e4ded0", bottom=False)
    for px, py in ((-9.5, 3), (13.4, 3), (29.4, -20), (29, 15)):
        m.light(px, py, TERRACE+2.4, 4.5, "ffc07a", True)


def build(m):
    path = street(0)
    rear, long, _, near, main = m.walls(path)[:5]
    shell(m)
    plain(m)
    spans = [
        upper(main, 2.6, [("A", 6.25)]*3+[("B", 4.2), ("A", 6.25), ("B", 4.2)]+[("A", 6.25)]*3+[("B", 4.2)]*2, 5),
        upper(near, 1.5, [("A", 5.35)]*4, 31),
        upper(long, 2.45, [("A", 5.35)]*4+[("", 2.0)]+[("A", 5.5)]*6, 47),
        upper(rear, .9, [("B", 4.1)]*2+[("A", 5.375)]*3+[("B", 4.1)]*2+[("A", 5.375)]*5, 71),
    ]
    # Returns at the two metre setback on Sixth Street.
    m.quad((SIDE-DEEP, STEP, 0), (NOSE, STEP, 0), (NOSE, STEP, 39.5), (SIDE-DEEP, STEP, 39.5), BRICK)
    # Giant capitals close each group of bays.
    for w, spots in ((main, ((1.5, 2.6), (64.1, 1.3))), (near, ((.95, 1.6), (24.0, 2.3))),
                     (long, ((1.5, 2.3), (25.2, 2.4), (59.5, 2.2))), (rear, ((61.4, 2.4),))):
        for s, width in spots:
            block(w, s-width/2, s+width/2, 8.6, SPRING, .14, 0, BRICK, "flr")
            capital(w, s, width, .1)
    ground(m, main, near, long, rear, spans)
    # Belt course over the shops, frieze and deep cornice.
    belt(m, [(7.5, 0), (7.5, .16), (8.05, .16), (8.2, .42), (8.5, .42), (8.6, 0)], TERRA)
    belt(m, [(CROWN, 0), (CROWN, .08), (39.3, .08)], BRICK)
    if m.detail:
        belt(m, [(39.3, .08), (39.3, .3), (39.65, .36), (39.9, .75), (40.05, .8), (40.35, 1.75),
                 (40.8, 1.82), (41.0, 2.0), (41.3, 2.05), (41.3, -.6)], CORNICE)
    else:
        belt(m, [(39.3, .08), (39.3, .36), (39.95, .8), (40.35, 1.75), (41.3, 2.05), (41.3, -.6)], CORNICE)
    for y, k in ((FRONT, -1), (BACK, 1)):
        pts = [(y-k*.6, 39.3), (y+k*.36, 39.3), (y+k*.8, 39.95), (y+k*1.75, 40.35), (y+k*2.05, 41.3), (y-k*.6, 41.3)]
        for p, q in zip(pts[1:], pts[2:]):
            tri = ((END, *pts[0]), (END, *p), (END, *q))
            m.tri(*(tri if k > 0 else tri[::-1]), CORNICE)
    rooftop(m)
    garden(m)
    if m.detail:
        for x in (NOSE+6, NOSE+18, NOSE+35):
            m.light(x, FRONT-1.0, 3.0, 5, "ffbf84")
