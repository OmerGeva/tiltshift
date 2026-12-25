"""State Farm Stadium, Glendale, Arizona.

+X runs along the long axis toward the field yard, +Y across it. Radii, slot
angles and heights below are readings from USGS 3DEP returns. See source.json.
"""
from math import cos, sin, radians, hypot
from art import (along, edges, glass, metal, rectangle,
                 turf, warm, window)

PLACE = dict(name="State Farm Stadium", at=[-112.26288667, 33.52809556],
             angle=-57.8, group="attraction", detail=150, replace=[],
             view=[118, 0, 14, 16.72, 53, 287], anchor=[60, 0, 63])

# Every five degrees from +X: face of the upper shell at 31 m, and the roof edge at 38 m.
FACE = [133.2,133.7,134.4,135.4,136.7,137.6,138.0,137.6,136.5,135.1,133.0,130.4,
        127.8,124.6,121.3,118.4,116.2,115.0,114.3,114.4,115.3,117.0,119.7,123.0,
        126.6,129.6,132.4,134.7,136.6,138.2,138.9,139.1,138.7,138.3,137.9,137.4,
        136.8,136.4,136.4,137.0,138.0,138.2,138.4,138.2,137.1,135.6,133.6,131.2,
        128.1,123.8,119.4,116.3,114.1,112.8,112.4,112.8,114.1,116.4,119.8,123.5,
        127.1,130.3,132.7,134.8,136.5,137.7,137.9,137.0,135.9,134.9,133.9,133.3]
RIM = [128.8,128.9,129.5,130.5,131.6,132.4,132.6,131.9,130.8,129.5,127.4,125.2,
       122.9,119.9,116.8,113.8,112.0,111.3,110.8,110.6,111.7,113.4,116.0,119.6,
       123.2,126.3,129.2,131.4,132.8,133.9,133.9,133.1,133.1,132.5,132.3,131.8,
       131.8,131.3,131.6,132.1,132.9,133.1,133.6,133.0,131.8,130.5,129.2,127.0,
       124.5,120.0,115.9,112.9,110.6,109.4,109.1,109.4,110.5,112.7,115.2,118.8,
       122.3,124.9,127.4,130.0,131.4,132.3,132.4,131.4,130.5,129.8,129.2,128.8]
# The lower shell peels away between 35 and 194 degrees: extra radius at 10 m.
FLARE = {35:0, 45:.7, 55:1.8, 65:3.9, 75:4.9, 85:5.4, 95:5.3, 105:6.2, 115:5.3,
         125:6.4, 135:7.0, 145:8.4, 155:11.1, 165:16.1, 175:19.8, 185:22.6, 195:23.0}
# Glass slots: centre angle and clear width in degrees.
SLOTS = [(14.12,4.25),(35.25,2.5),(49.62,2.25),(66.62,2.75),(81,3),(96.25,3),
         (114.62,3.75),(132.75,2.5),(150.4,1.3),(165.4,1.3),(178.6,1.1),(194.0,1.8),
         (212.62,2.25),(227,3.5),(245.75,2.5),(262.75,2),(278.12,1.75),(290.5,2),
         (312.5,2.5),(331.25,2.5),(345.88,4.75)]
# Fixed roof, a least-squares surface. Powers of X/100 and Y/100.
ROOF = [(0,0,55.52),(0,1,-.49),(0,2,-3.64),(0,3,1.81),(0,4,-28.53),(0,5,-1.19),(0,6,16.02),
        (1,0,-.18),(1,1,.41),(1,2,-.01),(1,3,-1.37),(1,4,.17),(1,5,.85),(2,0,-11.53),
        (2,1,.5),(2,2,11.78),(2,3,-.66),(2,4,.3),(3,0,-.29),(3,1,-.32),(3,2,.06),(3,3,.6),
        (4,0,-.76),(4,1,-.13),(4,2,-4.97),(5,0,.16),(5,1,.07),(6,0,.47)]
TOP = 38.1
PIT = -11.9
# The placement point sits on level plaza ground, 60 m along the axis from the centre
# of the shell. The recipe uses centred coordinates and moves the result once.
SHIFT = 60
LEDGE = 20.5

SKIN = metal("c3c6c8")
SKIN2 = metal("b7bcc0")
SEAM = metal("7f8a94")
REVEAL = metal("59636d")
BASE = "77716b"
CONCRETE = "bcb5a9"
PANE = glass("3d5a6c")
MEMBRANE = "d5d3ca"
STRIP = "f0f1ee"
FABRIC = "f7f8f6"


def table(values, p):
    i = int(p % 360 // 5)
    t = p % 360 / 5 - i
    return values[i]*(1-t) + values[(i+1) % 72]*t


def flare(p):
    p %= 360
    if not 35 < p < 194.6:
        return 0
    k = 35 + 10*int((p-35)//10)
    return FLARE[k] + (FLARE[k+10]-FLARE[k])*(p-k)/10


def polar(p, r, z=None):
    a = radians(p)
    return (r*cos(a), r*sin(a)) if z is None else (r*cos(a), r*sin(a), z)


def shell(p, z):
    """Radius of the rolled metal skin."""
    face, rim, f = table(FACE, p), table(RIM, p), flare(p)
    r = face
    if z < 20:
        r -= .85*((20-z)/15.8)**1.6
    if z > 31:
        k = min(1, (z-31)/(TOP-31))
        r -= (face-rim)*(k**2.3)
    if f:
        # The low shell closes against the upper one at a shoulder.
        shoulder = 26-3.8*min(1, f/20)
        t = max(0, (z-8)/(shoulder-8))
        if t < 1:
            r += f*(1-t**3)**.5
    return r


def roof_z(x, y):
    u, v = x/100, y/100
    return sum(c*u**i*v**j for i, j, c in ROOF)


def panel_z(x, y):
    y -= .3
    return (60.344-.00289*x+.00109*y-.0011332*x*x-.0016496*y*y
            + 1.02e-8*(x*y)**2+9.3e-10*x**4+2.47e-8*y**4)


def fabric_radius(p):
    """Boundary of the bright translucent fabric, along a ray from the centre."""
    c, s = cos(radians(p)), sin(radians(p))
    lo, hi = 20, 100
    for _ in range(24):
        r = (lo+hi)/2
        inside = abs((r*c+1)/76)**2.7 + abs((r*s+6)/57)**2.7 < 1
        lo, hi = (r, hi) if inside else (lo, r)
    return lo


def rows(m, p0, p1):
    low = max(flare(p0+.2), flare((p0+p1)/2), flare(p1-.2)) > .4
    if m.detail:
        z = [4.2, 9, 14, 20, 27.7, 28.15, 31, 33, 34.8, 36.3, 37.4, TOP]
        if low:
            z = [4.2, 9, 13, 16, 18.4, 20.2, 21.4, 22.1, 23.4, 24.8, 25.9, 27.7, 28.15,
                 31, 33, 34.8, 36.3, 37.4, TOP]
    else:
        z = [4.2, 14, 27.7, 31, 34.8, 36.7, TOP]
        if low:
            z = [4.2, 13, 18.4, 21.4, 22.6, 25.9, 31, 34.8, 36.7, TOP]
    return z


def cladding(m):
    """Twenty-one rolled metal leaves, their reveals and the base below."""
    n = len(SLOTS)
    for i in range(n):
        a, wa = SLOTS[i]
        b, wb = SLOTS[(i+1) % n]
        p0, p1 = a+wa/2, (b if b > a else b+360)-wb/2
        z = rows(m, p0, p1)
        span = radians(p1-p0)*125
        steps = max(2, round(span/(6 if m.detail else 12)))
        ps = [p0+(p1-p0)*j/steps for j in range(steps+1)]
        # The leaf over the field door hangs between the two deepest slots.
        door = i == n-1
        sunk = door or p1 % 360 < 52 or p0 > 310
        foot = PIT-.3 if sunk else -3
        for j, (q0, q1) in enumerate(zip(ps, ps[1:])):
            tint = SKIN if (j//2+i) % 2 or not m.detail else SKIN2
            for h0, h1 in zip(z, z[1:]):
                paint = SEAM if h1-h0 < .5 else tint
                m.quad(polar(q0, shell(q0, h0), h0), polar(q1, shell(q1, h0), h0),
                       polar(q1, shell(q1, h1), h1), polar(q0, shell(q0, h1), h1), paint)
            r0, r1 = shell(q0, 4.2), shell(q1, 4.2)
            back = 1.2 if door else 3.4
            m.quad(polar(q1, r1, 4.2), polar(q0, r0, 4.2),
                   polar(q0, r0-back, 4.2), polar(q1, r1-back, 4.2), REVEAL)
            m.quad(polar(q0, r0-back, foot), polar(q1, r1-back, foot),
                   polar(q1, r1-back, 4.2), polar(q0, r0-back, 4.2),
                   metal("c3c8cb") if door else BASE)
            if not door:
                w = m.wall(polar(q0, r0-back), polar(q1, r1-back))
                # Gate doors. The same few vestibules stay lit in both versions.
                if m.detail or j % 2 == 0:
                    on = (i*5+(j if m.detail else j*2)) % 4 == 0
                    w.panel(w.length/2, .25, min(3.3, w.length*.7), 3,
                            warm("e9b878") if on else PANE, .08)
                if m.detail:
                    m.column(*polar(q0, r0-.9), foot, .38, 4.2-foot, CONCRETE, 6, cap=False)
        # Dark returns show the depth of the leaves.
        for p, turn in ((p0, 1), (p1, -1)):
            g = table(RIM, p)-.9
            for h0, h1 in zip(z, z[1:]):
                f = [polar(p, g, h0), polar(p, shell(p, h0), h0),
                     polar(p, shell(p, h1), h1), polar(p, g, h1)]
                m.quad(*(f if turn > 0 else f[::-1]), REVEAL)
    if m.detail:
        # Horizontal joints and the two leaves of the tray door.
        for z in (-8, -4, 0):
            path = [polar(p, shell(p, 4.2)-1.1, z) for p in (-11.7, -6, 0, 6, 11.9)]
            m.rail(path, .1, SEAM, 3)


def slots(m):
    """Tall recessed glazing with a forward glass bay in its lower half."""
    for i, (p, w) in enumerate(SLOTS):
        p0, p1 = p-w/2, p+w/2
        deep = i in (0, len(SLOTS)-1)
        g0, g1 = table(RIM, p0)-.9, table(RIM, p1)-.9
        low = PIT if deep else LEDGE
        upper = m.wall(polar(p0, g0), polar(p1, g1))
        m.quad(upper.pt(0, low), upper.pt(upper.length, low),
               upper.pt(upper.length, TOP), upper.pt(0, TOP), PANE)
        walls = [(upper, low, TOP)]
        if deep:
            for q, g, turn, back in ((p0, g0, 1, 3.4 if i else 1.2), (p1, g1, -1, 1.2 if i else 3.4)):
                b = shell(q, 4.2)-back
                f = [polar(q, b, PIT-.3), polar(q, g, PIT-.3), polar(q, g, 4.2), polar(q, b, 4.2)]
                m.quad(*(f if turn > 0 else f[::-1]), REVEAL)
        if not deep:
            f0, f1 = shell(p0, 14)-1.1, shell(p1, 14)-1.1
            if abs(f0-f1) > 8:
                f0 = f1 = min(f0, f1)
            front = m.wall(polar(p0, f0), polar(p1, f1))
            m.quad(front.pt(0, -1.6), front.pt(front.length, -1.6),
                   front.pt(front.length, LEDGE), front.pt(0, LEDGE), PANE)
            m.quad(front.pt(0, LEDGE), front.pt(front.length, LEDGE),
                   upper.pt(upper.length, LEDGE), upper.pt(0, LEDGE), REVEAL)
            for q, r, turn in ((p0, f0, -1), (p1, f1, 1)):
                b = r-4
                f = [polar(q, b, -1.6), polar(q, r, -1.6), polar(q, r, 4.2), polar(q, b, 4.2)]
                m.quad(*(f if turn > 0 else f[::-1]), PANE)
            walls.append((front, 0, LEDGE))
            # Entry canopy and lit doors at plaza level.
            front.panel(front.length/2, .2, front.length*.7, 3.1, warm("f4c684"), .09)
            m.light(*front.xy(front.length/2, 5), 3.2, 11, "ffc987")
        for k, (wall, z0, z1) in enumerate(walls):
            count = max(2, round((z1-z0)/3.4))
            step = (z1-z0)/count
            for j in range(count):
                if j and (i*7+j*5+k*3) % 11 < 3:
                    side = (i+j) % 2
                    wall.panel(wall.length*(.27+.46*side), z0+step*j+.3, wall.length*.4,
                               step-.6, window("dcbf86"), .07)
                if m.detail and j:
                    wall.box(wall.length/2, z0+step*j-.09, wall.length, .24, .18, SEAM, .12)
            if m.detail and wall.length > 2.6:
                wall.box(wall.length/2, z0, .18, .24, z1-z0, SEAM, .12)
        # Maintenance davit housing at the roof edge.
        m.box(*polar(p, table(RIM, p)-1.9), 38.2, 1.2, max(1.6, w*1.5), .9, "a4a8a8",
              radians(p), bottom=False)


def roof(m):
    """Pale membrane, radial bright strips and the fabric crown."""
    ps = []
    n = len(SLOTS)
    for i, (p, w) in enumerate(SLOTS):
        h = max(1.05, w/2)
        q, k = SLOTS[(i+1) % n]
        q = q if q > p else q+360
        a, b = p+h, q-max(1.05, k/2)
        ps.append((p-h, p+h, STRIP))
        parts = max(1, round((b-a)/(4.5 if m.detail else 9)))
        ps += [(a+(b-a)*j/parts, a+(b-a)*(j+1)/parts, MEMBRANE) for j in range(parts)]
    ts = (0, .06, .2, .4, .6, .8, 1) if m.detail else (0, .12, .45, .75, 1)

    def at(p, t):
        r0, r1 = table(RIM, p)+.12, fabric_radius(p)
        x, y = polar(p, r0+(r1-r0)*t)
        return (x, y, TOP+.05 if t == 0 else roof_z(x, y))

    def crown(p, k):
        c, s = cos(radians(p)), sin(radians(p))
        edge = min(53/max(abs(c), .001), 40/max(abs(s), .001))
        r = fabric_radius(p)
        x, y = polar(p, r+(min(edge, r-.2)-r)*k)
        return (x, y, roof_z(x, y))
    for a, b, tint in ps:
        for s, t in zip(ts, ts[1:]):
            m.quad(at(a, s), at(b, s), at(b, t), at(a, t), tint)
        m.quad(crown(a, 0), crown(b, 0), crown(b, 1), crown(a, 1), FABRIC)

    # Two closed travelling panels, proud of the fixed roof.
    x0, x1, y0, y1, mid = -57.3, 54.9, -42.5, 43.8, -1.1
    ny = 8 if m.detail else 6
    ys = [y0+(y1-y0)*j/ny for j in range(ny+1)]
    for a, b in ((x0, mid), (mid, x1)):
        nx = 8 if m.detail else 5
        xs = [a+(b-a)*j/nx for j in range(nx+1)]
        for u, v in zip(xs, xs[1:]):
            for s, t in zip(ys, ys[1:]):
                m.quad((u, s, panel_z(u, s)), (v, s, panel_z(v, s)),
                       (v, t, panel_z(v, t)), (u, t, panel_z(u, t)), FABRIC)
        if m.detail:
            for u in xs[1:-1]:
                for s, t in zip(ys, ys[1:]):
                    m.quad(*[(e, f, panel_z(e, f)+.1) for e, f in
                             ((u-.22, s), (u+.22, s), (u+.22, t), (u-.22, t))], "dcdfdf")
        for s, turn in ((y0, 1), (y1, -1)):
            for u, v in zip(xs, xs[1:]):
                f = [(u, s, roof_z(u, s)-.8), (v, s, roof_z(v, s)-.8),
                     (v, s, panel_z(v, s)), (u, s, panel_z(u, s))]
                m.quad(*(f if turn > 0 else f[::-1]), "c9cdcd")
    for u, turn in ((x0, -1), (x1, 1)):
        for s, t in zip(ys, ys[1:]):
            f = [(u, s, roof_z(u, s)-.8), (u, t, roof_z(u, t)-.8),
                 (u, t, panel_z(u, t)), (u, s, panel_z(u, s))]
            m.quad(*(f if turn > 0 else f[::-1]), "b4babc")
    # Raised closure joint, the highest measured line.
    for s, t in zip(ys, ys[1:]):
        a, b = panel_z(mid, s), panel_z(mid, t)
        l, r = mid-.75, mid+.75
        m.quad((l, s, a+.9), (r, s, a+.9), (r, t, b+.9), (l, t, b+.9), "e9ecec")
        m.quad((r, s, a-.1), (r, t, b-.1), (r, t, b+.9), (r, s, a+.9), "c3c8c9")
        m.quad((l, t, b-.1), (l, s, a-.1), (l, s, a+.9), (l, t, b+.9), "c3c8c9")
    # Four exposed runs of the inclined tracks.
    for y in (-38.5, 39.9):
        for a, b in ((-110, x0), (x1, 110)):
            k = 6 if m.detail else 4
            for j in range(k):
                u, v = a+(b-a)*j/k, a+(b-a)*(j+1)/k
                zu, zv = roof_z(u, y), roof_z(v, y)
                l, r = y-.8, y+.8
                m.quad((u, l, zu+.5), (v, l, zv+.5), (v, r, zv+.5), (u, r, zu+.5), "e3e5e2")
                m.quad((u, l, zu-.3), (v, l, zv-.3), (v, l, zv+.5), (u, l, zu+.5), "a9aeae")
                m.quad((v, r, zv-.3), (u, r, zu-.3), (u, r, zu+.5), (v, r, zv+.5), "a9aeae")


def field(m):
    """The natural grass in its rolling tray, parked outside the south-east door."""
    x0, x1, y0, y1, k = 162.9, 285.8, -36, 35.5, 4
    cx, cy = (x0+x1)/2, (y0+y1)/2
    ring = [(x0+k,y0),(x1-k,y0),(x1,y0+k),(x1,y1-k),(x1-k,y1),(x0+k,y1),(x0,y1-k),(x0,y0+k)]
    z = -8.8  # Clears the 32 m terrain grid; the survey reads -10.8.
    m.prism(ring, PIT-.4, z, "dfe2e2", cap=turf("4d8740"))
    # 100 yards by 160 feet with ten-yard end zones; no numerals or marks.
    yard = .9144
    for j in range(10):
        if j % 2:
            m.cap(rectangle(cx+(j-4.5)*10*yard, cy, 10*yard, 48.77), z+.04, turf("5d9a4b"))
    white = "f1f5ea"
    for s in (-1, 1):
        m.cap(rectangle(cx, cy+s*24.8, 110.9, .9), z+.09, white)
        m.cap(rectangle(cx+s*54.9, cy, .9, 48.77), z+.09, white)
    for j in range(21 if m.detail else 11):
        u = (j-10)*5*yard if m.detail else (j-5)*10*yard
        m.cap(rectangle(cx+u, cy, .22 if m.detail else .3, 48.6), z+.09, white)
    if m.detail:
        for s in (-1, 1):
            m.cap(rectangle(cx, cy+s*2.82, 91.4, .16), z+.09, white)
        m.edge(ring, z+.95, .07, metal("e4e8e9"), 3)
        for a, b in edges(ring):
            count = max(1, round(hypot(b[0]-a[0], b[1]-a[1])/12))
            for j in range(count):
                p = along(a, b, j/count)
                m.beam((*p, z), (*p, z+.95), .06, metal("e4e8e9"), 3)
    # Eight surveyed floodlight poles beside the yard.
    for x, y in ((186.7,-41.6),(212.7,-41.3),(240.3,-43.7),(267.5,-43.8),
                 (186.8,43.2),(214,43.4),(240.5,41.2),(267.8,43.2)):
        s = 1 if y > 0 else -1
        m.column(x, y, PIT-.3, .16, 10.4, "9a9fa1", 5, .1)
        m.box(x, y-s*.8, -1.85, .5, 1.9, .25, "9a9fa1")
        m.light(x, y-s*1.4, -2, 13, "fff0cf", True)


def yard(m):
    """Sunken apron, plaza bridges at the service level, and gate paving."""
    with m.drape():
        m.cap([(118,-44),(150,-47),(291,-47),(296,-40),(296,40),(291,46),(150,46),(118,44)],
              .12, "b9b4a8")
        # Paved gate ring, with a darker walk leading to every slot.
        n = len(SLOTS)
        for i, (p, w) in enumerate(SLOTS):
            if i == n-1:
                continue
            q, k = SLOTS[i+1]
            for a, b, tint in ((p-w/2, p+w/2, "85807a"), (p+w/2, q-k/2, "c4bbad")):
                if i == 0 or (i == n-2 and tint == "c4bbad"):
                    continue
                count = 1 if tint == "85807a" else 3
                ps = [a+(b-a)*j/count for j in range(count+1)]
                inner = [polar(x, table(FACE, x)-5) for x in ps]
                outer = [polar(x, shell(x, 4.2)-flare(x)*.75+22) for x in ps]
                m.cap(outer+inner[::-1], .1, tint)
    decks = [[(129.3,51.3),(157.2,61.7),(156.9,83.2),(119.9,80.7),(112,62)],
             [(118.4,-65.4),(128.5,-72.7),(157.2,-83.8),(156.9,-60.8),(128.2,-49.2),(110,-58)]]
    for ring in decks:
        m.prism(ring, -1.2, .2, CONCRETE, cap="c4bbad", bottom=True)
        if m.detail:
            m.rail([(*p, 1.25) for p in (ring[:3] if ring is decks[0] else ring[2:5])], .06, SEAM, 3)
    for (a, b) in (((129.3,51.3),(157.2,61.7)), ((156.9,-60.8),(128.2,-49.2))):
        s = 1 if a[1] > 0 else -1
        for t in (.08, .36, .64, .92):
            x, y = along(a, b, t)
            m.box(x, y+s*1.1, PIT-.3, .9, .9, 11.3, CONCRETE, top=False, bottom=False)
        w = [(x, y+s*7) for x, y in (along(a, b, .06), along(a, b, .8))]
        m.quad((*w[0], PIT-.3), (*w[1], PIT-.3), (*w[1], -1.1), (*w[0], -1.1), BASE)


def build(m):
    yard(m)
    cladding(m)
    slots(m)
    roof(m)
    field(m)
    def move(p):
        return (p[0]+SHIFT, *p[1:])
    m.faces = [(move(a), move(b), move(c), tint) for a, b, c, tint in m.faces]
    m.lights = [move(p) for p in m.lights]
