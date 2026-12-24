"""Samford Hall · Auburn University, Alabama.

Local origin: USGS survey frame east 675.3, north 188.7. The entrance front
faces east. Outline, eaves, ridges, dormers and towers follow lidar returns.
Window sizes, storey bands, stairs and the west door are visual estimates.
"""
from math import cos, pi, sin
from art import brick, glass, lit, metal, rectangle, shingle, washed, window

PLACE = dict(name="Samford Hall", at=[-85.48280597, 32.60470157], angle=0,
             group="attraction", view=[4, 0, 17, 18.95, 62, -62], detail=58,
             anchor=[11.7, 8.3, 46], replace=[])

RED = brick("a94835")
DARK = brick("8f3b2d")
CARVED = "b4563f"
STONE = "ece5d6"
SLATE = shingle("697176")
SLATE2 = shingle("7c8587")
LEAD = metal("59666a")
PANE = glass("39474f")
ROOM = window("8b7a5d")
VOID = "2d2526"

EAVE = 18.3
FLOORS = ((2.4, 3.7), (7.8, 3.5), (12.9, 3.7))
BANDS = (1.45, 7.45, 12.35)


def up(m, pts, paint):
    """A roof plane, wound so that it faces the sky."""
    (ax, ay, _), (bx, by, _), (cx, cy, _) = pts[:3]
    if (bx-ax)*(cy-ay)-(by-ay)*(cx-ax) < 0:
        pts = pts[::-1]
    (m.quad if len(pts) == 4 else m.tri)(*pts, paint)


def occupied(*key):
    """A fixed scatter of occupied rooms, shared by both detail levels."""
    n = 17
    for k in key:
        n = (n*37+int(k)*101+13) % 1009
    return n % 9 < 2


def sash(m, w, s, z, wide, h, key, arch=False, leaves=1, out=0):
    """Painted surround and light upper panel, over dark sashes."""
    if arch:
        w.arch(s, z-.12, wide+.5, h+.32, STONE, out+.06, 8 if m.detail else 4)
    else:
        w.panel(s, z-.12, wide+.26, h+.12, STONE, out+.06)
    pane = ROOM if occupied(*key) else PANE
    height = h*.72
    if not m.detail:
        w.panel(s, z+.08, wide-.1, height, pane, out+.14)
        return
    each = wide/leaves
    for i in range(leaves):
        x = s-wide/2+each*(i+.5)
        w.panel(x, z+.08, each-.17, height, pane, out+.12)
        w.panel(x, z+.08+height*.49, each-.17, .1, STONE, out+.17)
    w.box(s, z-.26, wide+.5, .32, .18, STONE, out+.06)


def group(m, w, s, z, n, pitch, h, key, out=0):
    """Two to four narrow windows with a common sill."""
    if m.detail:
        for i in range(n):
            sash(m, w, s+(i-(n-1)/2)*pitch, z, pitch*.7, h, (*key, i), out=out)
    else:
        w.panel(s, z-.12, n*pitch-.1, h+.12, STONE, out+.06)
        for i in range(n):
            w.panel(s+(i-(n-1)/2)*pitch, z+.08, pitch*.6, h*.72,
                    ROOM if occupied(*key, i) else PANE, out+.14)


def band(m, w, z, h=.24, out=.09):
    if m.detail:
        w.box(w.length/2, z, w.length+out*2, out*2, h, STONE)
    else:
        w.panel(w.length/2, z, w.length, h, STONE, .08)


def cornice(m, w, z=17.62, reach=.6):
    """White eaves with brackets, and a corbelled brick course below."""
    w.box(w.length/2, z+.36, w.length+2*reach, 2*reach, .32, STONE)
    w.box(w.length/2, z, w.length+.4, .4, .36, STONE)
    if m.detail:
        n = round(w.length/.75)
        for i in range(n):
            w.box(w.length*(i+.5)/n, z+.1, .22, .44, .26, STONE, .4)
        w.box(w.length/2, z-.62, w.length, .22, .34, DARK)


def gable(m, w, s, half, base, peak, depth, n, bay, key, foot=EAVE, proud=.12):
    """Cross gable with a window strip, moulding and carved red field."""
    lip = .5
    def edge(side, out):
        return w.pt(s+side*half, base, out)
    for side in (-1, 1):
        up(m, [edge(side, lip), w.pt(s, peak, lip), w.pt(s, peak, -depth), edge(side, -depth)], SLATE)
        # The white rake is a sloping board on the outer face.
        a, b = w.pt(s+side*half, base-.36, lip), w.pt(s, peak-.44, lip)
        c, d = w.pt(s, peak+.02, lip), edge(side, lip)
        m.quad(*((a, b, c, d) if side < 0 else (b, a, d, c)), STONE)
        a, b = w.pt(s+side*half, base-.36, proud), w.pt(s, peak-.44, proud)
        c, d = w.pt(s, peak-.44, lip), w.pt(s+side*half, base-.36, lip)
        m.quad(*((a, b, c, d) if side > 0 else (b, a, d, c)), STONE)
    wide = half-.28
    if base-foot > .1:
        w.box(s, foot, 2*wide, proud+1.5, base-foot, RED, (proud-1.5)/2, top=None)
    m.tri(w.pt(s-wide, base-.02, proud), w.pt(s+wide, base-.02, proud),
          w.pt(s, peak-.25, proud), RED)
    # A slightly projecting window bay carries the upper pediment.
    # Its corners meet the sloping rakes.
    split = peak-(peak-base)/half*(bay/2+.1)
    w.box(s, foot, bay, proud+.34, split-foot, RED, (proud+.34)/2)
    w.box(s, split, bay+.1, .3, .27, STONE, .42)
    pitch = (peak-base)/half
    field = min((peak-.45-split-.27)/pitch, bay/2)
    m.tri(w.pt(s-field, split+.27, .43), w.pt(s+field, split+.27, .43),
          w.pt(s, peak-.42, .43), CARVED)
    group(m, w, s, foot+.42, n, min(1.12, (bay-.3)/n), split-foot-.65, key, proud+.34)
    if m.detail:
        w.box(s, foot+.05, bay+.2, .4, .2, STONE, .4)
        m.lathe(*w.xy(s, .2), [(.1, peak), (.07, peak+.5), (.17, peak+.62), (0, peak+.95)], LEAD, 5)


def dormer(m, w, s, key):
    """Small hipped dormers measured at 21.1 m eaves and 22.4 m ridges."""
    w.box(s, 18.75, 2.3, 3, 2.35, STONE, -2)
    w.panel(s, 19.35, 1.75, 1.45, STONE, -.44)
    for i in (-1, 1):
        w.panel(s+i*.43, 19.42, .7, 1.32, ROOM if occupied(*key) else PANE, -.38)
    a, b = w.pt(s-1.85, 21.1, .05), w.pt(s+1.85, 21.1, .05)
    c, d = w.pt(s+1.85, 21.1, -3.3), w.pt(s-1.85, 21.1, -3.3)
    p, q = w.pt(s, 22.4, -1.5), w.pt(s, 22.4, -5)
    up(m, [a, b, p], SLATE)
    up(m, [b, c, q, p], SLATE)
    up(m, [d, a, p, q], SLATE)
    if m.detail:
        w.box(s, 20.95, 3.7, 3.3, .15, STONE, -1.6)


def crest(m, a, b, z):
    """Small metal cresting along a straight ridge."""
    if not m.detail:
        return
    length = ((b[0]-a[0])**2+(b[1]-a[1])**2)**.5
    m.beam((*a, z+.06), (*b, z+.06), .09, LEAD, 4)
    n = round(length/.8)
    for i in range(n+1):
        x, y = (p+(q-p)*i/n for p, q in zip(a, b))
        m.column(x, y, z+.08, .1, .3, LEAD, 3, 0)


def pyramid(m, x, y, rings, paint):
    """Square flared spire from (half-width, height) pairs."""
    for (a, z), (b, top) in zip(rings, rings[1:]):
        lower, upper = rectangle(x, y, 2*a, 2*a), rectangle(x, y, 2*b, 2*b)
        if b:
            m.sides(lower, z, upper, top, paint)
        else:
            for i in range(4):
                m.tri((*lower[i], z), (*lower[(i+1) % 4], z), (x, y, top), paint)


def body(m):
    ring = [(-11.1, -24.6), (11.5, -24.6), (11.5, -15.3), (10.3, -15.3),
            (10.3, 15.1), (11.5, 15.1), (11.5, 24.6), (-11.1, 24.6)]
    m.prism(ring, -1, EAVE, RED, cap=False)
    walls = m.walls(ring)
    for i, w in enumerate(walls):
        if i == 3:                       # Towers and pavilion hide the middle.
            for y0, y1 in ((-15.3, -11.6), (11.55, 15.1)):
                r = m.wall((10.3, y0), (10.3, y1))
                for z in BANDS:
                    band(m, r, z)
                r.box(r.length/2, 17.62, r.length, 1.2, .68, STONE)
                for f, (z, h) in enumerate(FLOORS):
                    sash(m, r, r.length/2, z, 1.55, h, (i, y0, f), f > 0, 2)
                if m.detail:
                    r.panel(r.length/2, .35, 1.4, .7, PANE, .08)
        else:
            for z in BANDS:
                band(m, w, z)
            cornice(m, w)

    # Three tall windows in each projecting end wing.
    for i in (1, 5):
        w = walls[i]
        for f, (z, h) in enumerate(FLOORS):
            group(m, w, w.length/2, z, 3, 1.38, h, (i, f))
    # North and south: a central triple window between paired single bays.
    for i in (0, 6):
        w = walls[i]
        c = 11.2 if i == 0 else 11.4
        for f, (z, h) in enumerate(FLOORS):
            group(m, w, c, z, 3, 1.3, h, (i, f))
            for j, s in enumerate((-8.2, -5, 5, 8.2)):
                sash(m, w, c+s, z, 1.3, h, (i, f, j), f == 2)
        gable(m, w, c, 2.75, 20.4, 23.6, 5, 3, 3.6, (i, 9))
        for j, s in enumerate((-6.6, 6.6)):
            dormer(m, w, c+s, (i, 11, j))
    # West: five dormers set the rhythm. Openings below are estimated.
    w = walls[7]
    centres = [24.6-y for y in (12.8, 6.4, .1, -6.1, -12.4)]
    for j, s in enumerate(centres):
        dormer(m, w, s, (7, 11, j))
    bays = [2, 5.1]+[c+d for c in centres for d in (-1.55, 1.55)]+[44.1, 47.2]
    for f, (z, h) in enumerate(FLOORS):
        for j, s in enumerate(bays):
            if f or j not in (6, 7):
                sash(m, w, s, z, 1.3, h, (7, f, j), f == 2)
    entry(m, w, centres[2], 2.8, 2)


def entry(m, w, s, width, rise):
    """Round-headed doorway, timber doors, stone steps and cheek walls."""
    base = 1.55
    w.arch(s, base, width+1.15, 5, STONE, .1, 12 if m.detail else 6)
    w.arch(s, base, width+.5, 4.65, DARK, .16, 12 if m.detail else 6)
    w.arch(s, base, width, 4.35, VOID, .22, 12 if m.detail else 6)
    if m.detail:
        w.panel(s, base, 1.75, 2.75, "6b4938", .28)
        for i in (-1, 1):
            w.panel(s+i*.42, base+.95, .55, 1.5, ROOM, .33)
        w.panel(s, base+2.9, 1.75, .5, ROOM, .33)
        w.box(s, base+4.72, .5, .5, .75, STONE, .12)
        m.light(*w.pt(s, 3.6, 1.6), 6, "ffbf80")
    n = 8 if m.detail else 3
    run = .42*8/n
    for i in range(n):
        w.box(s, -.4, width+1.2, run+.01, .4+base*(n-i)/n, STONE, run*(i+.5))
    for i in (-1, 1):
        x = s+i*(width/2+.9)
        w.box(x, -.4, .55, 1.9, 2.15, STONE, .95)
        w.box(x, -.4, .55, 1.7, 1.25, STONE, 2.75)


def roofs(m):
    # Lower mansard-like slopes and shallow upper main roof.
    profile = [(-11.75, 18.3), (-7.15, 22), (0, 23.75), (7.6, 22), (10.95, 18.3)]
    for (a, z), (b, top) in zip(profile, profile[1:]):
        up(m, [(a, -20, z), (b, -20, top), (b, 20, top), (a, 20, z)], SLATE)
    crest(m, (0, -18.8), (0, 18.8), 23.75)
    # Hipped end wings rise above the main ridge.
    for y in (-20.05, 20.0):
        a, b, c, d = [(x, y+v, 18.3) for x, v in ((-11.75, -5.2), (12.15, -5.2), (12.15, 5.2), (-11.75, 5.2))]
        p, q = (-7.7, y, 24.5), (8.1, y, 24.5)
        up(m, [a, b, q, p], SLATE)
        up(m, [c, d, p, q], SLATE)
        up(m, [b, c, q], SLATE)
        up(m, [d, a, p], SLATE)
        crest(m, p[:2], q[:2], 24.5)
        w = m.wall((11.5, y-5), (11.5, y+5))
        gable(m, w, 5, 3.8, 19.35, 23.6, 6, 3, 4.6, (21, y+30))


def pavilion(m):
    y0, y1, x = -6.5, 6.2, 15.5
    m.box((x+8)/2, (y0+y1)/2, -1, x-8, y1-y0, EAVE+1, RED, top=False, bottom=False)
    w = m.wall((x, y0), (x, y1))
    for a, b in (((13, y0), (x, y0)), ((x, y1), (13, y1))):
        r = m.wall(a, b)
        for z in BANDS:
            band(m, r, z)
    for z in BANDS:
        band(m, w, z)
    cornice(m, w)
    c = w.length/2
    for j in range(4):
        s = c+(j-1.5)*2.95
        for f, (z, h) in enumerate(FLOORS):
            sash(m, w, s, z, 1.75, h, (31, f, j), f == 1 or f == 2 and j in (1, 2), 2)
        if m.detail:
            w.arch(s, .1, 1.75, 1.05, STONE, .05, 6)
            w.arch(s, .2, 1.4, .8, PANE, .1, 6)
    if m.detail:
        for s in (c-5.95, c-2.95, c, c+2.95, c+5.95):
            w.box(s, 1.7, .5, .24, 15.6, RED, .02)
        w.box(c, 11.92, 8.6, .26, .5, STONE, .05)   # Blank name course.
    gable(m, w, c+.05, 6.75, 18.35, 24.1, 12.5, 4, 6.2, (31, 9), foot=18.3)
    crest(m, (3, -.1), (15.5, -.1), 24.1)


def tower(m, x, y, half, top):
    m.box(x, y, -1, half*2, half*2, top+1, RED, top=False, bottom=False)
    walls = m.walls(rectangle(x, y, half*2, half*2))
    front = walls[1]
    for z in BANDS[1:]:
        band(m, front, z)
    for f in (1, 2):
        z, h = FLOORS[f]
        group(m, front, half, z, 2, 1.45, h, (x*10, y+20, f))
    entry(m, front, half, 2.65, 2)
    # Only the free outer flank is visible below the main eaves.
    side = walls[0] if y < 0 else walls[2]
    for z in BANDS:
        band(m, side, z)
    if m.detail:
        for w in walls:
            for s in (.5, 2*half-.5):
                w.box(s, 18.6, 1, .24, top-18.9, RED, .02)
            w.box(half, 17.2, half*2+.2, .3, .4, DARK)
    return walls


def clock_tower(m):
    x, y, h = 11.7, 8.3, 3.25
    walls = tower(m, x, y, h, 31.7)
    # The main eaves return around the exposed corner of the clock tower.
    cornice(m, m.wall((x+h, 6.8), (x+h, y+h)), reach=.45)
    cornice(m, m.wall((x+h, y+h), (10.95, y+h)), reach=.45)
    for i, w in enumerate(walls):
        for z in (19.2, 24.9, 27.5, 31.2):
            band(m, w, z, .26, .16)
        for j in (-1, 1):
            sash(m, w, h+j*.95, 19.75, 1.3, 3.5, (41, i, j+1), True)
        for j in (-1, 0, 1):
            w.panel(h+j*1.2, 25.2, .78, 2.1, VOID, .09)
        if m.detail:
            w.box(h, 28, 4.3, .3, .3, DARK, .05)
            for j in range(9):
                w.box(h+(j-4)*.47, 28.5, .24, .3, .35, DARK, .05)
    # Projecting clock bays form a cross, with slate in the corner angles.
    pyramid(m, x, y, [(3.55, 31.65), (3.55, 31.8), (2.85, 34.35)], SLATE)
    m.box(x, y, 29.7, 7.05, 4.3, 4.65, RED, bottom=True, top=False)
    m.box(x, y, 29.7, 4.3, 7.05, 4.65, RED, bottom=True, top=False)
    pyramid(m, x, y, [(3.45, 34.3), (2.92, 34.75), (.28, 42.05)], SLATE)
    if m.detail:
        for z, d in ((36.9, 2.14), (39.4, 1.24)):
            pyramid(m, x, y, [(d+.045, z), (d-.055, z+.28)], SLATE2)
        for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
            m.beam((x+u*2.92, y+v*2.92, 34.77), (x+u*.28, y+v*.28, 42.05), .09, LEAD, 4)
    for w in m.walls(rectangle(x, y, 7.05, 7.05)):
        c = w.length/2
        w.box(c, 29.65, 4.6, .5, .32, STONE, .02)
        w.box(c, 34.3, 5.1, 1.0, .3, STONE, -.05)
        if m.detail:
            for i in range(24):
                a, b = 2*pi*i/24, 2*pi*(i+1)/24
                m.tri(w.pt(c, 32.18, .07), w.pt(c+1.75*cos(a), 32.18+1.75*sin(a), .07),
                      w.pt(c+1.75*cos(b), 32.18+1.75*sin(b), .07), STONE)
            w.box(c, 33.72, .46, .3, .55, STONE, .05)
            w.clock(c, 32.18, 1.25, .16, washed("fff6df"), "2f3434", 10, 24)
        else:
            for i in range(12):
                a, b = 2*pi*i/12, 2*pi*(i+1)/12
                for r1, out, paint in ((1.75, .08, STONE), (1.25, .16, washed("fff6df"))):
                    m.tri(w.pt(c, 32.18, out), w.pt(c+r1*cos(a), 32.18+r1*sin(a), out),
                          w.pt(c+r1*cos(b), 32.18+r1*sin(b), out), paint)
            w.panel(c-.2, 32.18, .13, .8, "2f3434", .22)
        # Small pediment above each dial.
        for side in (-1, 1):
            up(m, [w.pt(c+side*2.55, 34.6, .45), w.pt(c, 36.35, .45), w.pt(c, 36.35, -3), w.pt(c+side*2.55, 34.6, -3)], SLATE)
        m.tri(w.pt(c-2.5, 34.6, .4), w.pt(c+2.5, 34.6, .4), w.pt(c, 36.32, .4), STONE)
        m.tri(w.pt(c-1.45, 34.72, .46), w.pt(c+1.45, 34.72, .46), w.pt(c, 35.72, .46), CARVED)
    # Weathervane, estimated above the last roof return. No letters drawn.
    m.lathe(x, y, [(.38, 42), (.14, 42.5), (.07, 43), (.05, 45.7), (0, 45.9)], LEAD, 6)
    if m.detail:
        for u, v in ((1, 0), (0, 1)):
            m.beam((x-.75*u, y-.75*v, 43.7), (x+.75*u, y+.75*v, 43.7), .045, LEAD, 4)
        m.beam((x-.6, y-.6, 44.8), (x+.65, y+.65, 44.8), .06, LEAD, 4)
        m.column(x, y, 44.35, .15, .28, LEAD, 6)


def belvedere(m):
    x, y, h = 11.9, -8.5, 3.1
    walls = tower(m, x, y, h, 22.3)
    m.cap(rectangle(x, y, 2*h, 2*h), 22.3, "766a61")
    n = 10 if m.detail else 5
    r, spring, head = 1.5, 24.3, 26.75
    for i, w in enumerate(walls):
        for z in (18.75, 21.95):
            band(m, w, z, .26, .14)
        group(m, w, h, 19.4, 3, 1.15, 1.9, (51, i))
        # Real arched openings, with inner faces and curved soffits.
        for out, turn in ((0, False), (-.7, True)):
            def face(a, b, c, d):
                q = [w.pt(s, z, out) for s, z in (a, b, c, d)]
                m.quad(*(q[::-1] if turn else q), RED if not turn else DARK)
            lo, hi = (0, 2*h) if not turn else (.7, 2*h-.7)
            face((lo, 22.3), (h-r, 22.3), (h-r, head), (lo, head))
            face((h+r, 22.3), (hi, 22.3), (hi, head), (h+r, head))
            for k in range(n):
                a, b = pi-pi*k/n, pi-pi*(k+1)/n
                p, q = (h+r*cos(a), spring+r*sin(a)), (h+r*cos(b), spring+r*sin(b))
                face(p, q, (q[0], head), (p[0], head))
                if turn:
                    m.quad(w.pt(*p, 0), w.pt(*p, -.7), w.pt(*q, -.7), w.pt(*q, 0), DARK)
                elif m.detail:
                    p2, q2 = ((h+1.92*cos(t), spring+1.92*sin(t)) for t in (a, b))
                    m.quad(w.pt(*p, .06), w.pt(*q, .06), w.pt(*q2, .06), w.pt(*p2, .06), STONE)
        m.quad(w.pt(h-r, 22.3, 0), w.pt(h-r, 22.3, -.7), w.pt(h-r, spring, -.7), w.pt(h-r, spring, 0), DARK)
        m.quad(w.pt(h+r, 22.3, -.7), w.pt(h+r, 22.3, 0), w.pt(h+r, spring, 0), w.pt(h+r, spring, -.7), DARK)
        w.box(h, 23.05, 2*r, .2, .16, STONE, -.2)
        if m.detail:
            w.box(h, 22.3, 2*r, .2, .15, STONE, -.2)
            for k in range(9):
                w.box(h+(k-4)*.33, 22.45, .13, .13, .6, STONE, -.2)
        for s in (.8, 2*h-.8):
            w.panel(s, spring-.14, 1.55, .26, STONE, .06)
        cornice(m, w, 26.75, .4)
    m.cap(rectangle(x, y, 2*h, 2*h)[::-1], 26.74, "a5937d")
    pyramid(m, x, y, [(3.5, 27.43), (2.75, 28.1), (2.2, 29.35), (.16, 34.45)], SLATE)
    if m.detail:
        for z, d in ((30.6, 1.7), (32.2, 1.06)):
            pyramid(m, x, y, [(d+.045, z), (d-.065, z+.27)], SLATE2)
        for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
            m.beam((x+u*2.2, y+v*2.2, 29.37), (x+u*.16, y+v*.16, 34.45), .08, LEAD, 4)
        m.light(x, y, 25.7, 5, "ffbd7c")
    m.lathe(x, y, [(.42, 34.0), (.2, 34.6), (.07, 34.9), (.16, 35.3), (0, 36)], metal("87a398"), 6)


def build(m):
    body(m)
    roofs(m)
    pavilion(m)
    clock_tower(m)
    belvedere(m)
