"""Gibson Hall, Tulane University. Original geometry measured from USGS lidar.

Local +X runs along the St. Charles Avenue front, +Y points to the quad.
"""
from math import cos, sin, pi
from art import ashlar, glass, metal, shingle, warm
from details import hip

PLACE = dict(name='Gibson Hall', at=[-90.12275965, 29.93540683], angle=-28.557,
             group='attraction', view=[0, -2, 9, 18.75, 57, 4], detail=60,
             anchor=[0, 0, 25], replace=[])

STONE = ashlar('e6dac3')
SMOOTH = 'ece1cb'
CARVED = 'cfc0a4'
BASE = ashlar('d0c2a9')
SLATE = shingle('85827d')
TILE = 'a95842'
GUTTER = '56756a'
SASH = 'f1ecdf'
DARK = glass('33444c')
LIT = warm('9a8a68')
STEP = 'd9cfbd'

MAIN, WING = 31.4, 32.2
EAVE, WEAVE, RIDGE, WRIDGE = 12.5, 15.5, 22.35, 21.6


def slab(face, pts, out, depth, paint, side=None):
    """Extrude a convex elevation polygon, counterclockwise in (along, up)."""
    m = face.model
    a = [face.pt(s, z, out) for s, z in pts]
    b = [face.pt(s, z, out-depth) for s, z in pts]
    for i in range(1, len(pts)-1):
        m.tri(a[0], a[i], a[i+1], paint)
        m.tri(b[0], b[i+1], b[i], paint)
    for i in range(len(pts)):
        j = (i+1) % len(pts)
        m.quad(b[i], b[j], a[j], a[i], side or paint)


def ring(face, s, z, r, thick, paint, out):
    n = 10 if face.model.detail else 4
    def p(i, q):
        return face.pt(s+q*cos(pi*i/n), z+q*sin(pi*i/n), out)
    for i in range(n):
        face.model.quad(p(i, r), p(i, r+thick), p(i+1, r+thick), p(i+1, r), paint)


def opening(face, s, z, w, h, on=False, arched=True, hood=0, fine=True):
    """One sash. The same rooms stay lit at both levels of detail."""
    m = face.model
    n = 8 if m.detail else 3
    pane = LIT if on else DARK
    if m.detail:
        if arched:
            face.arch(s, z-.1, w+.26, h+.23, SASH, .05, n)
        else:
            face.panel(s, z-.1, w+.26, h+.23, SASH, .05)
    if arched:
        face.arch(s, z, w, h, pane, .09, n)
    else:
        face.panel(s, z, w, h, pane, .09)
    if m.detail:
        if fine:
            face.panel(s, z+h*.5, w, .09, SASH, .13)
        face.panel(s, z-.24, w+.5, .16, SMOOTH, .15)
        if hood:
            ring(face, s, z+h-w/2, w/2+.2, hood, SMOOTH, .11)


def pair(face, s, z, on, arched=True, h=2.75):
    for k, side in enumerate((-1, 1)):
        opening(face, s+side*.98, z, 1.2, h, on == k+1, arched, .3 if arched else 0)


def big_arch(face, s, on):
    """Broad ground-floor window with three lights below a fan."""
    m = face.model
    z, w, h = 2.95, 3.5, 3.8
    opening(face, s, z, w, h, False, True, 0, False)
    ring(face, s, z+h-w/2, w/2+.22, .55, SMOOTH, .12)
    if on:
        face.panel(s+(on-2)*1.17, z+.1, 1.0, h-w/2-.1, LIT, .115)
    if m.detail:
        for side in (-1, 1):
            face.panel(s+side*.58, z, .15, h-.22, SASH, .14)
        face.panel(s, z+h-w/2-.05, w, .17, SASH, .15)
    for side in (-1.2, 0, 1.2):
        if m.detail:
            face.panel(s+side, .55, .75, 1.15, DARK, .2)


def pinnacle(m, x, y, z, tip, r):
    """Corbelled, carved turret with a ringed stone cone."""
    n = 10 if m.detail else 5
    cone = (tip-z)*.6+z
    if m.detail:
        m.column(x, y, z-.6, r*.3, .6, CARVED, n, r, cap=False)
    m.column(x, y, z, r, cone-z, CARVED, n, cap=False)
    m.column(x, y, cone, r*1.12, tip-cone, SMOOTH, n, .07)
    if m.detail:
        for t in (0, .3, .58):
            m.column(x, y, cone+(tip-cone)*t, r*(1.2-t), .14, SMOOTH, n)
        m.column(x, y, tip-.22, .15, .3, SMOOTH, 6)


def finial(face, s, z, tip):
    m = face.model
    x, y = face.xy(s, -.2)
    m.column(x, y, z, .24, (tip-z)*.45, SMOOTH, 6, .12)
    m.box(x, y, z+(tip-z)*.42, .7, .26, .24, SMOOTH, face.angle)
    m.column(x, y, z+(tip-z)*.5, .13, (tip-z)*.5, SMOOTH, 6, .06)


def coping(face, s, half, low, peak):
    t = .42
    for a, b in (((s-half-.12, low), (s, peak)), ((s, peak), (s+half+.12, low))):
        slab(face, [a, b, (b[0], b[1]+t), (a[0], a[1]+t)], .16, .66, SMOOTH)


def gable(face, s, half, base, shoulder, peak, roof, tip, turret):
    """A stone gable with a slate roof running back until it meets roof(z)."""
    m = face.model
    slab(face, [(s-half, base), (s+half, base), (s+half, shoulder), (s, peak), (s-half, shoulder)],
         .06, .5, STONE)
    coping(face, s, half, shoulder, peak)
    # Roof planes and cheeks behind the parapet.
    for d in (-1, 1):
        q = [face.pt(s+d*half, shoulder, -.3), face.pt(s, peak, -.3),
             face.pt(s, peak, -roof(peak)), face.pt(s+d*half, shoulder, -roof(shoulder))]
        if d < 0:
            q = q[::-1]
        m.quad(*q[::-1], SLATE)
        c = [face.pt(s+d*half, base, -.3), face.pt(s+d*half, shoulder, -.3),
             face.pt(s+d*half, shoulder, -roof(shoulder))]
        m.tri(*(c if d < 0 else c[::-1]), STONE)
    m.beam(face.pt(s, peak+.02, -.4), face.pt(s, peak+.02, -roof(peak)), .11, TILE, 4)
    finial(face, s, peak+.35, tip)
    for d in (-1, 1):
        pinnacle(m, *face.xy(s+d*turret[0], .02), turret[1], turret[2], turret[3])


def lunette(face, s, z, r, on):
    m = face.model
    n = 10 if m.detail else 5
    for i in range(n):
        m.tri(face.pt(s, z, .1), face.pt(s+r*cos(pi*i/n), z+r*sin(pi*i/n), .1),
              face.pt(s+r*cos(pi*(i+1)/n), z+r*sin(pi*(i+1)/n), .1), LIT if on else DARK)
    ring(face, s, z, r, .42, SMOOTH, .12)
    if m.detail:
        ring(face, s, z, r+.5, .14, CARVED, .13)
        for a in (pi*.3, pi*.5, pi*.7):
            m.beam(face.pt(s, z, .14), face.pt(s+r*cos(a), z+r*sin(a), .14), .05, SASH, 4)


def dormer(face, s, floor, z, peak, roof, on):
    """Turreted gable. Two square sashes sit under a half-round window."""
    gable(face, s, 2.85, floor, peak-2.95, peak, roof, peak+1.05,
          (3.05, floor-.9, peak-1.05, .47))
    for k, d in enumerate((-1, 1)):
        opening(face, s+d*.95, z, 1.45, 1.5, on == k+1, False)
    face.box(s, z+1.58, 4.6, .24, .22, SMOOTH, .08)
    lunette(face, s, z+1.95, 1.62, on == 3)


def eyebrow(face, s):
    """Curved louvre vent, swept back into the one-to-one main slope."""
    m = face.model
    n = 10 if m.detail else 4
    y0, z0, w, h = -2.9, 15.45, 2.35, 1.8
    def arc(i, k=1):
        t = -1+2*i/n
        return s+w*k*t, z0+h*k*(1-t*t)**1.35
    def back(z):
        return y0-(z-z0)*1.02-.05
    for i in range(n):
        (a, p), (b, q) = arc(i), arc(i+1)
        m.quad(face.pt(a, p, y0), face.pt(b, q, y0), face.pt(b, q, back(q)), face.pt(a, p, back(p)), SLATE)
        m.quad(face.pt(a, z0-.1, y0), face.pt(b, z0-.1, y0), face.pt(b, q, y0), face.pt(a, p, y0), SASH)
        (a, p), (b, q) = arc(i, .8), arc(i+1, .8)
        m.quad(face.pt(a, z0, y0+.05), face.pt(b, z0, y0+.05), face.pt(b, q, y0+.05), face.pt(a, p, y0+.05), '59605f')
    if m.detail:
        for z in (.36, .72):
            face.panel(s, z0+z, 2.5-z*1.1, .09, SASH, y0+.1)
        face.panel(s, z0, .14, 1.4, SASH, y0+.12)


def entrance(face, s, w, h):
    m = face.model
    z = 1.95
    face.arch(s, z, w, h, '5b5247', .3, 10 if m.detail else 5)
    ring(face, s, z+h-w/2, w/2, .62, SMOOTH, .34)
    face.panel(s, z, w*.62, 2.55, SASH, .34)
    face.panel(s, z+2.72, w*.55, .62, LIT, .345)
    if m.detail:
        for d in (-1, 1):
            face.panel(s+d*w*.15, z+.95, w*.2, 1.25, DARK, .37)
        ring(face, s, z+h-w/2, w/2+.68, .2, CARVED, .35)
    m.light(*face.pt(s, 4.6, 1.1), 5, 'ffc98a')


def stairs(face, s, half, reach):
    """Landing at 1.9 m, a straight flight and sloping stone cheek walls."""
    m = face.model
    top = 3.55
    face.box(s, -.3, half*2, top, 2.2, STEP, top/2)
    n = 12 if m.detail else 1
    if m.detail:
        run = (reach-top)/n
        for i in range(n):
            face.box(s, -.3, half*2, run, 2.2-1.9*(i+1)/(n+1), STEP, top+run*(i+.5))
    else:
        a, b = s-half, s+half
        m.quad(face.pt(a, 0, reach), face.pt(b, 0, reach), face.pt(b, 1.9, top), face.pt(a, 1.9, top), STEP)
    for d in (-1, 1):
        c = s+d*(half+.24)
        lo, hi = c-.27, c+.27
        path = [(0, 2.65), (top, 2.65), (reach-.5, .95), (reach+.15, .7)]
        for (p, u), (q, v) in zip(path, path[1:]):
            m.quad(face.pt(lo, u, p), face.pt(lo, v, q), face.pt(hi, v, q), face.pt(hi, u, p), SMOOTH)
            m.quad(face.pt(lo, -.3, p), face.pt(lo, -.3, q), face.pt(lo, v, q), face.pt(lo, u, p), BASE)
            m.quad(face.pt(hi, u, p), face.pt(hi, v, q), face.pt(hi, -.3, q), face.pt(hi, -.3, p), BASE)
        m.quad(face.pt(lo, -.3, reach+.15), face.pt(hi, -.3, reach+.15),
               face.pt(hi, .7, reach+.15), face.pt(lo, .7, reach+.15), BASE)


def courses(face, top, attic=False):
    """Plinth, sill courses and the dark green gutter."""
    c, n = face.length/2, face.length
    face.box(c, -.6, n+.3, .3, 2.45, BASE, .02, SMOOTH)
    for z, h, d in ((7.35, .24, .2), (11.85, .28, .3)):
        if face.model.detail:
            face.box(c, z, n+d*.8, d, h, SMOOTH, .04)
        else:
            face.panel(c, z, n, h, SMOOTH, .14)
    if attic:
        face.box(c, 12.2, n+.4, .4, .22, GUTTER, .06)
    if attic:  # Stop at the central dormer so its lunette stays clear.
        w = c-3.1
        for s in (w/2-.2, n-w/2+.2):
            face.box(s, top-.26, w+.4, .62, .26, GUTTER, .12)
    else:
        face.box(c, top-.26, n+.8, .62, .26, GUTTER, .12)
    if face.model.detail:
        k = round(n/.75)
        for i in range(k):
            face.panel((i+.5)*n/k, 11.55, .3, .3, CARVED, .16)


def elevation(m, side):
    """Front and quad elevations share the bay system seen in the roof survey."""
    def wall(x, half, y):
        a, b = (x-half, -y), (x+half, -y)
        return m.wall(a, b) if side < 0 else m.wall((-a[0], y), (-b[0], y))
    seed = 0 if side < 0 else 4
    # Centre: broad gable, attic arcade and the principal entrance.
    f = wall(0, 10.0, 10.35)
    c = 10.0
    courses(f, EAVE)
    slab(f, [(0, EAVE), (20, EAVE), (c, 22.45)], .06, .55, STONE)
    coping(f, c, 10, EAVE, 22.45)
    finial(f, c, 22.8, 24.0)
    for d in (-1, 1):
        pinnacle(m, *f.xy(c+d*9.75, .05), 11.5, 16.3, .72)
        big_arch(f, c+d*6.1, (1, 0)[(d+1)//2] if seed == 0 else 0)
        pair(f, c+d*6.1, 8.3, 1 if d*side < 0 else 0)
        opening(f, c+d*2.15, 8.3, 1.2, 2.75, d+seed == 1, True, .3)
        opening(f, c+d*4.7, 13.75, .75, 1.7, False, True, .25)
    f.box(c, 12.95, 14.4, .22, .2, SMOOTH, .08)
    for i in range(4):
        opening(f, c-2.1+i*1.4, 13.5, .85, 2.35, i == 1+seed//4, True, .22)
    for i in (-1, 0, 1):
        opening(f, c+i*.92, 18.5, .56, 1.0, False, False)
    # Projecting portal with a pointed carved gablet.
    slab(f, [(c-2.95, -.4), (c+2.95, -.4), (c+2.95, 6.5), (c, 10.0), (c-2.95, 6.5)], .28, .4, SMOOTH)
    if m.detail:
        slab(f, [(c-1.35, 7.95), (c+1.35, 7.95), (c, 9.55)], .33, .1, CARVED)
        for d in (-1, 1):
            m.column(*f.xy(c+d*2.75, .3), 1.9, .26, 5.4, CARVED, 8)
    entrance(f, c, 3.25, 4.6)
    stairs(f, c, 3.1, 7.7)
    # Three bays on each side, with an entrance under every roof dormer.
    for d in (-1, 1):
        g = wall(d*18.0, 8.05, 10.05)
        h = 8.05
        courses(g, EAVE)
        for j, off in enumerate((-4.9, 0, 4.9)):
            pair(g, h+off, 8.3, (0, 2, 1, 0, 1, 0)[(j+(d+1)//2*3+seed) % 6])
            if off:
                big_arch(g, h+off, (0, 2, 3, 0)[(j//2+(d+1)+seed//4) % 4])
        entrance(g, h, 2.9, 4.45)
        stairs(g, h, 2.05, 7.5)
        dormer(g, h, EAVE-.25, 12.8, 17.75, lambda z: (z-EAVE)*1.02, (2, 0, 0, 3)[(d+1)//2+seed//2])
        for off in (-5.6, 5.6):
            eyebrow(g, h+off)
        if m.detail:
            for off in (-3.9, 3.9):
                x0, x1 = h+off-.4, h+off+.4
                m.quad(g.pt(x0, 13.55, -.86), g.pt(x1, 13.55, -.86), g.pt(x1, 14.75, -2.08),
                       g.pt(x0, 14.75, -2.08), DARK)
            for off in (-7.75, 7.75):
                m.beam(g.pt(h+off, .2, .14), g.pt(h+off, 12.2, .14), .1, GUTTER, 5)
        w = wall(d*WING, 6.1, 10.85)
        h = 6.1
        courses(w, WEAVE, True)
        big_arch(w, h, 2 if d*side > 0 else 0)
        pair(w, h, 8.3, 2 if d*side < 0 else 0)
        dormer(w, h, 12.45, 13.0, 19.35, lambda z: max(.5, z-WEAVE), 1 if d < 0 else 0)
        if m.detail:
            for off in (-3.05, 3.05):
                m.column(*w.xy(h+off, .1), 7.5, .36, 7.2, CARVED, 8)


def build(m):
    # Main block, projecting centre and taller end pavilions.
    m.box(0, 0, -.6, 53, 20.1, EAVE+.6, STONE, top=False, bottom=False)
    m.box(0, 0, -.6, 20, 20.7, EAVE+.6, STONE, top=False, bottom=False)
    for d in (-1, 1):
        m.box(d*WING, 0, -.6, 12.2, 21.7, WEAVE+.6, STONE, top=False, bottom=False)
        hip(m, d*WING, 0, WEAVE, 12.2, 21.7, WRIDGE-WEAVE, SLATE)
        m.beam((d*WING, -4.7, WRIDGE), (d*WING, 4.7, WRIDGE), .13, TILE, 4)
        for x in (-1, 1):
            for y in (-1, 1):
                m.beam((d*WING+x*6.1, y*10.85, WEAVE), (d*WING, y*4.75, WRIDGE), .12, TILE, 4)
    # Longitudinal roof disappears inside the hipped pavilion roofs.
    for y in (-1, 1):
        q = [(-26.1, y*10.3, EAVE), (26.1, y*10.3, EAVE), (32.2, y*.8, 21.57), (MAIN, 0, RIDGE),
             (-MAIN, 0, RIDGE), (-32.2, y*.8, 21.57)]
        for i in range(1, 5):
            t = (q[0], q[i], q[i+1])
            m.tri(*(t if y < 0 else t[::-1]), SLATE)
    for d in (-1, 1):
        t = [(d*32.2, -.8, 21.57), (d*32.2, .8, 21.57), (d*MAIN, 0, RIDGE)]
        m.tri(*(t if d > 0 else t[::-1]), SLATE)
        # Centre transverse roof between the two stone gables.
        t = [(0, -10.2, RIDGE), (d*10, -10.2, EAVE), (d*10, 10.2, EAVE), (0, 10.2, RIDGE)]
        m.quad(*(t if d > 0 else t[::-1]), SLATE)
    m.beam((-MAIN, 0, RIDGE), (MAIN, 0, RIDGE), .14, TILE, 4)
    m.beam((0, -10, RIDGE), (0, 10, RIDGE), .14, TILE, 4)
    if m.detail:
        for i in range(105):
            x = -31.2+i*.6
            m.box(x, 0, RIDGE+.1, .24, .12, .22, TILE, bottom=False)
    for side in (-1, 1):
        elevation(m, side)
    # Three-bay ends with a matching central dormer.
    for d in (-1, 1):
        x, y = d*38.3, 10.85
        f = m.wall((x, -y), (x, y)) if d > 0 else m.wall((x, y), (x, -y))
        courses(f, WEAVE, True)
        for j, off in enumerate((-6.9, 0, 6.9)):
            big_arch(f, y+off, 1 if j == (d+1) else 0)
            pair(f, y+off, 8.3, 1 if j == 1 else 0)
            if off:
                pair(f, y+off, 13.0, 2 if j == 1-d else 0, False, 1.65)
        dormer(f, y, 12.45, 13.0, 19.35, lambda z: max(.5, z-WEAVE), 0)
    # Curved steel canopy at the lower northwest door.
    pts = [(10.9, 3.6), (12.4, 3.45), (13.8, 3.1), (15.1, 2.5)]
    for (a, p), (b, q) in zip(pts, pts[1:]):
        for z, flip in ((0, False), (-.09, True)):
            t = [(-34.9, b, q+z), (-34.9, a, p+z), (-31.3, a, p+z), (-31.3, b, q+z)]
            m.quad(*(t if flip else t[::-1]), metal('8b8f8c'))
    for x in (-34.7, -31.5):
        m.beam((x, 12.3, 0), (x, 13.6, 3.1), .08, metal('a4a8a4'), 5)
