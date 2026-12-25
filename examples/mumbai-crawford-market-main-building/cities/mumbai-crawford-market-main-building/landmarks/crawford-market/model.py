"""Crawford Market (Mahatma Jyotiba Phule Mandai), Mumbai.

The origin is the clock tower, at the centre of the rounded corner. +X faces
Dadabhai Naoroji Road, -Y faces Lokmanya Tilak Marg. The stone wing runs along
+Y and the iron hall along -X. Heights of the halls and the tower come from an
1876 description. Bays, trim and the remaining heights are drawn by eye.
"""
from math import cos, hypot, pi, sin, sqrt, tau

from art import (Wall, ashlar, circle, edges, glass, metal, pavers,
                 rectangle, shingle, standing_seam, warm)

R = 12.0                    # rounded corner
WEST, NORTH = -18.4, 55.3   # back of the stone wing, its far end
END, BACK = -135.6, 18.5    # far end and back of the iron hall
EAVE, RIDGE = 9.1, 15.7     # wall plate and roof ridge of the halls

OUTLINE = ([(R*cos(-pi/2+pi/2*i/8), R*sin(-pi/2+pi/2*i/8)) for i in range(9)]
           + [(13, 0), (13, 11.5), (R, 11.5), (R, NORTH), (WEST, NORTH), (WEST, BACK),
              (END, BACK), (END, -R), (-11.5, -R), (-11.5, -13), (0, -13)])

PLACE = dict(
    name="Crawford Market", at=[72.8338583, 18.9472314], angle=-140.5,
    group="attraction", view=[12, -4, 6, 18.1, 58, 80], detail=60,
    replace=[[[round(x, 2), round(y, 2)] for x, y in OUTLINE]],
    lot=dict(ground=[[-12.4, -13.9], [.4, -13.9], [9.4, -9.4], [13.9, -.4], [13.9, 56.0],
                     [-18.8, 56.0], [-18.8, 18.9], [-136.3, 18.9], [-136.3, -12.9], [-12.4, -12.9]],
             surface="plaza"))

STONE = ashlar("b3966a")
DARKER = ashlar("94795a")
TRIM = "d2c3a3"
RED = "8b5049"
MARBLE = "cfc7b5"
TIMBER = "8c5740"
TIMBER_DARK = "65402f"
TILE = shingle("7a5445")
SHEET = standing_seam("8a6054")
SHEET_LIGHT = standing_seam("a08b80")
PANE = glass("4d5a5e")
SHADE = glass("2c2d2c")
IRON = metal("4a4c48")
LAMP = warm("c49a63")


class Arc(Wall):
    """The rounded front. Distances run along the curve."""
    def __init__(self, model):
        super().__init__(model, (0, -R), (R, 0))
        self.length = R*pi/2

    def xy(self, s, out=0):
        a = -pi/2+s/R
        return ((R+out)*cos(a), (R+out)*sin(a))


def slab(w, points, tint, out=.1, back=None):
    """A convex plate on a wall. With `back`, its edges have depth."""
    p = [w.pt(s, z, out) for s, z in points]
    for i in range(1, len(p)-1):
        w.model.tri(p[0], p[i], p[i+1], tint)
    if back is not None:
        q = [w.pt(s, z, back) for s, z in points]
        for i in range(len(p)):
            j = (i+1) % len(p)
            w.model.quad(q[i], q[j], p[j], p[i], tint)


def strip(w, a, b, z, h, tint, out=.12, n=1):
    """A string course that follows a flat or a curved wall."""
    for i in range(n):
        s, t = a+(b-a)*i/n, a+(b-a)*(i+1)/n
        lo, hi = [(s, z), (t, z)], [(t, z+h), (s, z+h)]
        slab(w, lo+hi, tint, out)
        w.model.quad(w.pt(s, z+h, out), w.pt(t, z+h, out), w.pt(t, z+h, -.05), w.pt(s, z+h, -.05), tint)
        w.model.quad(w.pt(s, z, -.05), w.pt(t, z, -.05), w.pt(t, z, out), w.pt(s, z, out), tint)


def opening(w, s, z, width, spring, tint, out=.09, n=6):
    """A round-headed opening in narrow upright strips."""
    r = width/2
    def top(x):
        return spring+sqrt(max(0, r*r-x*x))
    for i in range(n):
        a, b = -r*cos(pi*i/n), -r*cos(pi*(i+1)/n)
        w.model.quad(w.pt(s+a, z, out), w.pt(s+b, z, out),
                     w.pt(s+b, top(b), out), w.pt(s+a, top(a), out), tint)


def lunette(w, s, spring, r, tint, out, n):
    c = w.pt(s, spring, out)
    for i in range(n):
        a, b = pi*i/n, pi*(i+1)/n
        w.model.tri(c, w.pt(s+r*cos(a), spring+r*sin(a), out),
                    w.pt(s+r*cos(b), spring+r*sin(b), out), tint)


def voussoirs(w, s, spring, r, thick, n, out=.16, turn=pi):
    """Alternating red and pale stones around an arch or a round window."""
    if not w.model.detail:
        n = max(5, n//3) | 1
    for i in range(n):
        a, b = turn*i/n, turn*(i+1)/n
        q = [w.pt(s+k*cos(t), spring+k*sin(t), out)
             for k, t in ((r, a), (r+thick, a), (r+thick, b), (r, b))]
        w.model.quad(*q, TRIM if i % 2 else RED)


def gable_roof(m, axis, lo, hi, mid, half, eave, ridge, tint, thick=.28):
    """A pitched roof with a real edge. `axis` is the direction of its ridge."""
    def at(u, v, z):
        return (u, mid-v, z) if axis == "x" else (mid+v, u, z)
    profile = [(half, eave), (0, ridge), (-half, eave),
               (-half, eave-thick), (0, ridge-thick), (half, eave-thick)]
    if axis == "x":
        profile = [(-v, z) for v, z in profile][::-1]
    for (v, z), (t, y) in edges(profile):
        m.quad(at(lo, v, z), at(lo, t, y), at(hi, t, y), at(hi, v, z), tint)
        m.quad(at(hi, v, z), at(hi, t, y), at(lo, t, y), at(lo, v, z), tint) if z < ridge and y < eave else None
    for u in (lo, hi):
        for sign in (-1, 1):
            q = [at(u, sign*half, eave-thick), at(u, 0, ridge-thick), at(u, 0, ridge), at(u, sign*half, eave)]
            m.quad(*q, tint)
            m.quad(*q[::-1], tint)


def monitor(m, axis, lo, hi, mid):
    """The raised strip that lights and ventilates a hall."""
    w, d = (hi-lo, 4.4) if axis == "x" else (4.4, hi-lo)
    x, y = ((lo+hi)/2, mid) if axis == "x" else (mid, (lo+hi)/2)
    m.box(x, y, 13.4, w, d, 1.45, SHADE, top=False, bottom=False)
    gable_roof(m, axis, lo-.5, hi+.5, mid, 3.0, 14.75, RIDGE+.75, SHEET, .16)


def cupola(m, x, y):
    z = RIDGE+.4
    m.box(x, y, z, 1.7, 1.7, 1.75, TRIM, bottom=False)
    for face in m.walls(rectangle(x, y, 1.7, 1.7)):
        slab(face, [(.85+.42*cos(tau*i/8), z+1.05+.42*sin(tau*i/8)) for i in range(8)], SHADE, .04)
    m.prism(rectangle(x, y, 2.6, 2.6), z+1.7, z+3.0, TILE, cap=False, roof=rectangle(x, y, .1, .1))
    m.wire((x, y, z+2.9), (x, y, z+5.6), .06, IRON)
    if m.detail:
        for k in (3.6, 4.3, 4.9):
            m.wire((x-.32, y, z+k), (x+.32, y, z+k), .035, IRON)


def stone_gable(m, w, s, glow=False):
    """One 7.5 m bay of the stone wing: striped arch, rose and paired windows."""
    slab(w, [(s-3.75, 0), (s+3.75, 0), (s+3.75, 10.7), (s, 16.1), (s-3.75, 10.7)], STONE, .3, -.3)
    voussoirs(w, s, 7.4, 2.75, .68, 17, .4)
    voussoirs(w, s, 8.75, .92, .5, 16, .44, tau)
    slab(w, [(s+.92*cos(tau*i/12), 8.75+.92*sin(tau*i/12)) for i in range(12)], MARBLE, .4)
    for i, t in enumerate((-1.55, 1.55)):
        opening(w, s+t, .95, 1.7, 4.55, LAMP if glow and i else PANE, .38, 6 if m.detail else 4)
        voussoirs(w, s+t, 4.55, .85, .44, 9, .42)
        if m.detail:
            w.box(s+t, .95, .09, .1, 4.3, TIMBER, .42)
            w.box(s+t, 3.3, 1.7, .1, .12, TIMBER, .42)
            w.box(s+t, .72, 2.2, .3, .24, TRIM, .42)
    strip(w, s-3.75, s+3.75, 6.2, .26, TRIM, .46)
    if m.detail:
        for a, b in (((-3.75, 10.7), (0, 16.1)), ((3.75, 10.7), (0, 16.1))):
            m.beam(w.pt(s+a[0], a[1], .25), w.pt(s+b[0], b[1], .25), .17, TRIM, 4)
        for x, y in [(k*cos(tau*i/8), k*sin(tau*i/8)) for k in (.55,) for i in range(8)]:
            slab(w, [(s+x-.12, 8.75+y-.12), (s+x+.12, 8.75+y-.12),
                     (s+x+.12, 8.75+y+.12), (s+x-.12, 8.75+y+.12)], SHADE, .42)
    w.box(s, 15.95, .5, .75, .7, TRIM, 0)


def stone_wing(m):
    front = m.wall((R, 11.5), (R, NORTH))
    rear = m.wall((WEST, NORTH), (WEST, BACK))
    far = m.wall((R, NORTH), (WEST, NORTH))
    m.prism([(WEST, 11.5), (R, 11.5), (R, NORTH), (WEST, NORTH)], 0, EAVE, STONE, cap=False)
    for k, s in enumerate((3.75, 11.25, 32.55, 40.05)):
        stone_gable(m, front, s, k in (1, 2))
        y = 11.5+s
        gable_roof(m, "x", WEST-.1, R-.25, y, 3.75, 10.3, 15.6, SHEET)
        # The rear repeats the gables without the ornament.
        if y > BACK+3:
            t = NORTH-y
            slab(rear, [(t-3.75, 0), (t+3.75, 0), (t+3.75, 10.7), (t, 16.1), (t-3.75, 10.7)], STONE, .2, -.3)
            for d in (-1.55, 1.55):
                opening(rear, t+d, .95, 1.7, 4.55, PANE, .28, 6 if m.detail else 3)
    # Low parapet between the gables, over tall square-headed windows.
    a, b = 15.0, 28.8
    slab(front, [(a, 0), (b, 0), (b, 10.7), (a, 10.7)], DARKER, .22, -.35)
    strip(front, a, b, 10.45, .3, TRIM, .36)
    strip(front, a, b, 7.0, .34, TRIM, .44)
    for i, s in enumerate((17.6, 21.9, 26.2)):
        front.panel(s, 1.2, 1.85, 4.7, LAMP if i == 1 else PANE, .3)
        front.box(s, 5.9, 2.5, .3, .4, TRIM, .3)
        for d in (0, 1, 2, 3):
            q = pi/4+pi/2*d
            slab(front, [(s+.3*cos(q)+.36*cos(tau*j/6), 8.8+.3*sin(q)+.36*sin(tau*j/6))
                         for j in range(6)], SHADE, .3+.01*d)
        if m.detail:
            front.box(s, 1.2, .1, .1, 4.7, TIMBER, .34)
            front.box(s, 4.1, 1.85, .1, .12, TIMBER, .34)
            for d in (-2.1, 2.1):
                front.box(s+d, 0, .55, .5, 6.9, DARKER, .3)
    if m.detail:
        for i in range(17):
            front.box(a+.4+i*.812, 6.55, .28, .4, .45, TRIM, .3)
    # Two parallel 50 ft roofs run the whole length behind the cross gables.
    for mid in (4.3, -10.8):
        gable_roof(m, "y", 2.0 if mid > 0 else 8.0, NORTH-.2, mid, 7.6, EAVE, RIDGE, SHEET)
        monitor(m, "y", 27.4, 39.4, mid)
        far_s = R-mid
        slab(far, [(far_s-7.6, 0), (far_s+7.6, 0), (far_s+7.6, 9.6), (far_s, 16.3), (far_s-7.6, 9.6)],
             STONE, .25, -.35)
        voussoirs(far, far_s, 7.6, 4.2, .75, 21, .34)
        voussoirs(far, far_s, 9.4, 1.15, .55, 16, .38, tau)
        slab(far, [(far_s+1.15*cos(tau*i/12), 9.4+1.15*sin(tau*i/12)) for i in range(12)], MARBLE, .34)
        for d in (-3.4, 0, 3.4):
            opening(far, far_s+d, .95, 1.9, 4.7, PANE, .32, 6 if m.detail else 4)
            voussoirs(far, far_s+d, 4.7, .95, .45, 9, .36)
        strip(far, far_s-7.6, far_s+7.6, 6.4, .26, TRIM, .4)
    cupola(m, 4.3, 33.4)
    cupola(m, -10.8, 47.8)


def iron_hall(m):
    x0, x1 = END, -11.5
    for mid in (-4.4, 10.9):
        gable_roof(m, "x", x0-.5, -3.5, mid, 7.95, EAVE-.2, RIDGE, SHEET)
        monitor(m, "x", x0+8, -26, mid)
        # Paler sheets, scattered on both slopes.
        for i in range(13):
            x = x0+7+i*8.7
            for side in (-1, 1):
                if (i*5+side*3) % 7 < 3:
                    lo, hi = 3.9, 6.7
                    z = [RIDGE-(RIDGE-EAVE+.2)*v/7.95+.05 for v in (lo, hi)]
                    q = [(x, mid+side*lo, z[0]), (x, mid+side*hi, z[1]),
                         (x+2.6, mid+side*hi, z[1]), (x+2.6, mid+side*lo, z[0])]
                    m.quad(*(q if side > 0 else q[::-1]), SHEET_LIGHT)
    cupola(m, -30, -4.4)
    # Open bays stand on iron columns, with dark stalls set behind a low front.
    street = m.wall((x0, -R), (x1, -R))
    court = m.wall((WEST, BACK), (x0, BACK))
    end = m.wall((x0, BACK), (x0, -R))
    m.prism([(x0, -R+.8), (x1, -R+.8), (x1, BACK-.8), (x0, BACK-.8)], 0, EAVE-.4, SHADE, cap=False)
    for face in (street, court, end):
        bays = round(face.length/6.1)
        step = face.length/bays
        face.box(face.length/2, 7.95, face.length, .3, .8, TIMBER_DARK, -.2)
        for i in range(bays+1):
            face.box(min(max(i*step, .2), face.length-.2), 0, .36, .36, 8.0, IRON, -.2)
        for i in range(bays):
            s = (i+.5)*step
            lit = (i*7+len(str(bays))+round(face.length)) % 6 == 0
            front = 2.7 if i % 3 else 3.2
            if m.detail:
                face.box(s, 0, step-.5, .5, front, TIMBER if i % 2 else DARKER, -.42)
            else:
                face.panel(s, 0, step-.5, front, TIMBER if i % 2 else DARKER, -.17)
            if lit:
                face.panel(s, .9, 2.1, 1.5, LAMP, -.1)
            if m.detail:
                face.box(s, 3.25, step-.7, .95, .1, SHEET_LIGHT if i % 4 else TIMBER, .02)
                for d in (-1, 1):
                    m.beam(face.pt(s+d*(step/2-.1), 6.3, -.2), face.pt(s+d*(step/2-1.4), 7.95, -.2), .07, IRON, 4)
    # Louvred gables close the far end.
    for mid in (-4.4, 10.9):
        s = BACK-mid
        slab(end, [(s-7.4, EAVE-.4), (s+7.4, EAVE-.4), (s, RIDGE-.5)], TIMBER, .1, -.4)
        if m.detail:
            for i in range(5):
                z = EAVE+.4+i*1.05
                k = 6.6*(RIDGE-.6-z)/(RIDGE-EAVE)
                end.panel(s, z, 2*k-.9, .5, SHADE, .16)


def pavilion(m, w, glow):
    """A gabled front with paired arches below a timber gallery."""
    mid = w.length/2
    half = mid
    slab(w, [(0, 0), (2*mid, 0), (2*mid, 14.3), (mid, 19.9), (0, 14.3)], STONE, 0, -.6)
    for i, s in enumerate((mid-2.65, mid+2.65)):
        opening(w, s, .15, 3.8, 4.55, SHADE, .09, 10 if m.detail else 6)
        voussoirs(w, s, 4.55, 1.9, .74, 17, .15)
        if m.detail:
            for k in range(7):
                m.wire(w.pt(s-1.6+k*.533, .15, .14), w.pt(s-1.6+k*.533, 2.5, .14), .03, IRON)
    strip(w, 0, 2*mid, 4.2, .28, TRIM, .12)
    # Corner corbels carry the gallery.
    for s in (.75, 2*mid-.75):
        w.box(s, 8.6, 1.3, 1.1, 6.0, STONE, .4)
        for i in range(3):
            w.box(s, 7.1+i*.5, 1.15, .4+i*.35, .5, TRIM if m.detail and i == 1 else STONE, .1+i*.13)
    g = half-1.4
    w.box(mid, 8.35, 2*g, 1.0, 5.0, TIMBER, .4)
    w.box(mid, 8.05, 2*g+.5, 1.25, .3, TIMBER_DARK, .4)
    n = 10
    step = (2*g-.4)/n
    for row, (z, h) in enumerate(((9.15, 1.45), (12.05, .9))):
        for i in range(n):
            s = mid-g+.2+(i+.5)*step
            lit = row == 0 and (i*3+glow) % 10 in (1, 4)
            if m.detail or lit:
                w.panel(s, z, step-.18, h, LAMP if lit else PANE, .96)
        if not m.detail:
            w.panel(mid, z, 2*g-.5, h, PANE, .93)
    w.panel(mid, 10.85, 2*g-.4, .95, TIMBER_DARK, .95)
    if m.detail:
        for i in range(4):
            w.box(mid, 10.88+i*.235, 2*g-.4, .1, .08, TIMBER, .98)
        for i in range(13):
            w.box(mid-g+.15+i*(2*g-.3)/12, 8.4, .1, .1, .65, TIMBER_DARK, .95)
    # Glazed upper stage below open gable framing.
    w.box(mid, 13.35, 2*g+.2, .8, .16, TIMBER_DARK, .45)
    w.panel(mid, 13.5, 2*g, .62, IRON, .5)
    slab(w, [(mid-g, 14.1), (mid+g, 14.1), (mid+.4, 18.9), (mid-.4, 18.9)], TIMBER, .3)
    for d in (-1, 1):
        for i in range(4):
            s = mid+d*(.45+i*.92)
            top = 17.0-i*.72
            lit = (i+glow+d) % 6 == 0
            lo, hi = sorted((s, s+d*.74))
            slab(w, [(lo, 14.3), (hi, 14.3), (hi, top-(.35 if d > 0 else 0)), (lo, top-(.35 if d < 0 else 0))],
                 LAMP if lit else PANE, .38)
    for d in (-1, 1):
        m.beam(w.pt(mid+d*(half+.45), 13.95, .75), w.pt(mid, 20.15, .75), .2, TIMBER, 4)
        if m.detail:
            m.beam(w.pt(mid+d*g, 14.2, .6), w.pt(mid, 17.7, .6), .1, TIMBER_DARK, 4)
            for i in range(9):
                k = (i+.5)/9
                w.box(mid+d*(half+.45)*(1-k), 13.62+6.2*k, .2, .2, .24, TIMBER_DARK, .72)
    w.box(mid, 14.1, .22, .22, 5.4, TIMBER, .55)
    w.box(mid, 17.5, 3.2, .2, .2, TIMBER, .55)


def corner(m):
    n = 16 if m.detail else 9
    curve = [(R*cos(-pi/2+pi/2*i/n), R*sin(-pi/2+pi/2*i/n)) for i in range(n+1)]
    m.prism(curve+[(0, 11), (-11, 11), (-11, 0)], 0, 15.3, STONE, cap=False)
    w = Arc(m)
    third = w.length/3
    # Three doorways, each split by a granite column under a blank marble panel.
    for i in range(3):
        s = (i+.5)*third
        opening(w, s, .1, 4.3, 4.6, SHADE, .1, 12 if m.detail else 8)
        lunette(w, s, 4.6, 2.12, MARBLE, .16, 14 if m.detail else 8)
        voussoirs(w, s, 4.6, 2.15, .86, 21, .22)
        m.column(*w.xy(s, .2), .1, .3, 3.9, RED, 10 if m.detail else 6, cap=False)
        m.column(*w.xy(s, .2), 3.75, .34, .85, TRIM, 8 if m.detail else 5, .62)
        if m.detail:
            m.column(*w.xy(s, .2), .1, .46, .7, DARKER, 8)
            for k in (-1.65, -1.2, -.75, .75, 1.2, 1.65):
                m.wire(w.pt(s+k, .1, .16), w.pt(s+k, 2.3, .16), .03, IRON)
    steps = n
    strip(w, 0, w.length, 8.65, .3, TRIM, .24, steps)
    strip(w, 0, w.length, 12.5, .24, TRIM, .2, steps)
    strip(w, 0, w.length, 13.0, .3, TRIM, .26, steps)
    fifth = w.length/5
    for i in range(5):
        s = (i+.5)*fifth
        opening(w, s, 9.0, 2.05, 10.55, LAMP if i == 3 else PANE, .1, 8 if m.detail else 5)
        voussoirs(w, s, 10.55, 1.03, .62, 13, .17)
        if m.detail:
            for k in (-.36, .36):
                m.beam(w.pt(s+k, 9.0, .13), w.pt(s+k, 11.35, .13), .05, TIMBER, 4)
            m.beam(w.pt(s-1, 10.4, .13), w.pt(s+1, 10.4, .13), .05, TIMBER, 4)
    # Timber clerestory under the eave.
    strip(w, 0, w.length, 13.35, 1.75, TIMBER, .05, steps)
    for i in range(20):
        s = (i+.5)*w.length/20
        lit = i in (4, 13)
        if m.detail or i % 2 == 0 or lit:
            d = .37 if m.detail or lit else .75
            t = s if m.detail or lit else s+.45
            slab(w, [(t-d, 13.6), (t+d, 13.6), (t+d, 14.85), (t-d, 14.85)], LAMP if lit else PANE,
                 .13 if lit else .11)
    # Tiled fan roof, rising to the foot of the tower.
    def ring(r, z):
        fan = [(r*cos(-pi/2+pi/2*i/n), r*sin(-pi/2+pi/2*i/n), z) for i in range(n+1)]
        return fan
    low, high = ring(R+.85, 15.05), ring(3.2, 18.0)
    for i in range(n):
        m.quad(low[i], low[i+1], high[i+1], high[i], TILE)
        under = ring(R-.05, 15.05)
        m.quad(low[i+1], low[i], under[i], under[i+1], TIMBER_DARK)
    if m.detail:
        for i in range(34):
            s = (i+.5)*w.length/34
            m.beam(w.pt(s, 14.95, .05), w.pt(s, 14.95, .78), .07, TIMBER_DARK, 4)
    # Upright cheeks where the fan stands above the pavilion roofs.
    for i in (0, n):
        (x, y, z), (u, v, k) = low[i], high[i]
        q = [(x, y, 13.8), (u, v, 13.8), (u, v, k), (x, y, z)]
        m.quad(*q, TILE)
        m.quad(*q[::-1], TILE)
    # Pavilions close both ends of the curve.
    m.box(4.5, 5.75, 0, 17.0, 11.5, 14.3, STONE, top=False, bottom=False)
    m.box(-5.75, -4.5, 0, 11.5, 17.0, 14.3, STONE, top=False, bottom=False)
    gable_roof(m, "x", -4.2, 13.95, 5.75, 6.4, 13.75, 20.1, TILE)
    gable_roof(m, "y", -13.95, 4.2, -5.75, 6.4, 13.75, 20.1, TILE)
    rear = [(0, 14.3), (11.5, 14.3), (5.75, 19.8)]
    slab(m.wall((-4, 11.5), (-4, 0)), rear, STONE, 0)
    slab(m.wall((0, 4), (-11.5, 4)), rear, STONE, 0)
    pavilion(m, m.wall((13, 0), (13, 11.5)), 3)
    pavilion(m, m.wall((-11.5, -13), (0, -13)), 0)


def octagon(r):
    """Corner radius from the flat-to-flat half width."""
    return circle(0, 0, r/cos(pi/8), 8, pi/8)


def tower(m):
    m.prism(octagon(3.75), 14, 20.6, STONE, cap=False)
    m.prism(octagon(3.92), 20.6, 20.95, TRIM, roof=octagon(3.6))
    m.prism(octagon(3.55), 20.95, 26.1, STONE, cap=False)
    m.prism(octagon(3.6), 25.6, 26.4, DARKER, cap=False, roof=octagon(4.05))
    m.prism(octagon(4.05), 26.4, 30.5, STONE, cap=False)
    for i, w in enumerate(m.walls(octagon(3.55))):
        s = w.length/2
        w.panel(s, 21.7, 1.35, 2.85, TRIM, .06)
        w.panel(s, 21.95, .72, 2.35, LAMP if i in (1, 6) else PANE, .1)
        if m.detail:
            voussoirs(w, s, 24.65, .42, .45, 7, .1)
            w.box(s, 23.1, .72, .08, .09, TIMBER, .12)
            w.box(s, 21.95, .07, .08, 2.35, TIMBER, .12)
    for i, w in enumerate(m.walls(octagon(4.05))):
        s = w.length/2
        if m.detail:
            for d in (-1.35, 0, 1.35):
                w.box(s+d, 25.75, .5, .6, .65, TRIM, -.05)
        if i % 2:
            dial(m, w, s, 28.55)
        else:
            w.panel(s, 29.3, .95, .5, SHADE, .05)
            if m.detail:
                w.box(s, 29.82, 1.35, .16, .16, TRIM, .04)
    # Two tiers of sheet roof with a glazed lantern between them.
    m.prism(octagon(4.6), 30.2, 32.8, SHEET, cap=False, roof=octagon(2.65))
    m.cap(octagon(4.6)[::-1], 30.2, TIMBER_DARK)
    m.prism(octagon(2.3), 32.6, 34.9, SHADE, cap=False)
    for i, w in enumerate(m.walls(octagon(2.42))):
        m.beam(w.pt(0, 32.7), w.pt(0, 34.9), .16, TIMBER, 5 if m.detail else 4)
        if i in (1, 4):
            w.panel(w.length/2, 33.3, .75, 1.0, LAMP, -.05)
        if m.detail:
            w.box(w.length/2, 32.75, w.length, .14, .25, TIMBER, 0)
            w.box(w.length/2, 34.6, w.length, .14, .25, TIMBER, 0)
            for d in (-.45, .45):
                m.beam(w.pt(w.length/2+d, 32.9), w.pt(w.length/2, 34.6), .05, TIMBER_DARK, 4)
    m.prism(octagon(3.05), 34.7, 37.5, SHEET, cap=False, roof=octagon(.1))
    m.cap(octagon(3.05)[::-1], 34.7, TIMBER_DARK)
    # Weather vane. Its tip is the published 128 ft.
    m.beam((0, 0, 37.3), (0, 0, 39.0), .07, IRON, 5)
    m.ellipsoid(0, 0, 38.35, .2, .2, .2, IRON, 6, 4)
    if m.detail:
        for a in (0, pi/2):
            m.wire((-.6*cos(a), -.6*sin(a), 37.95), (.6*cos(a), .6*sin(a), 37.95), .035, IRON)
        m.wire((-.4, 0, 38.8), (.4, 0, 38.8), .04, IRON)


def dial(m, w, s, z):
    voussoirs(w, s, z, 1.05, .34, 20, .08, tau)
    k = 20 if m.detail else 8
    slab(w, [(s+1.05*cos(tau*i/k), z+1.05*sin(tau*i/k)) for i in range(k)], glass("5a5c55"), .06)
    for a, length in ((tau*10.15/12, .55), (tau*9/60, .85)):
        m.wire(w.pt(s, z, .13), w.pt(s+length*sin(a), z+length*cos(a), .13), .05, TRIM)
    if m.detail:
        for i in range(12):
            a = tau*i/12
            m.wire(w.pt(s+.78*sin(a), z+.78*cos(a), .11), w.pt(s+.97*sin(a), z+.97*cos(a), .11), .04, TRIM)


def ground(m):
    apron = [tuple(p) for p in PLACE["lot"]["ground"]]
    m.prism(apron, -.05, .06, pavers("a59a8a"))


def build(m):
    ground(m)
    stone_wing(m)
    iron_hall(m)
    corner(m)
    tower(m)
    # Warm spill at the doorways and a few stalls.
    for x, y in ((9.6, -9.6), (14, 5.7), (-5.7, -14)):
        m.light(x, y, 3.4, 6.5, "ffc987")
