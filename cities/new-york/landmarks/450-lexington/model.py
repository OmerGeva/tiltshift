"""450 Lexington Avenue. A granite and glass tower with a folded diamond crown
rises from the limestone post office of 1909.

Local +X runs down 45th Street to Lexington Avenue, +Y faces 45th Street.
Setback planes and roof levels come from the USGS survey samples.
"""
from math import cos, sin, pi, asin
from art import ashlar, glass, metal, pavement, warm, window, rectangle, edges

PLACE = dict(name="450 Lexington Avenue", at=[-73.9754452, 40.753267], angle=-28.895,
             group="tower", detail=95, view=[0, 0, 84, 17.15, 53, -128],
             anchor=[0, 0, 172], replace=[[0, 0, 16, 16]])

LIME = ashlar("c6b49c")
TRIM = "d6c6ae"
SHADOW = "a08e79"
PARTY = "a18a72"
COPPER = metal("7f9c8c")
IRON = metal("4b5a59")
PANE = glass("38474c")
ROOF = "8f8a83"

GRANITE = ashlar("c0b5aa")
PIER = "cabfb4"
BAND = "a69c95"
PALE = "dcdad6"
TEAL = glass("4a666f")
BLEND = glass("435d66")
PUNCHED = "86908f"
SPANDREL = glass("2b4751")
MULLION = metal("6f8286")
OFFICE = window("6b7f80")
AMBER = window("8a8272")
DARK = glass("222c31")

# The survey's principal planes, metres from the site origin.
W, E, S, N = -41.2, 41.2, -33.4, 33.2
BLOCK = (-32.4, 33.9, -26.8, 26.6)
SHAFT = (-26.3, 27.4, -20.8, 20.2)
CROWN = (-22.9, 23.9, -17.7, 17.1)
SHOULDER, BANDTOP, BEND, RIM = 140.7, 148.8, 155.5, 169.0
CORNER, BAY = 8.1, 6.2
FLOORS = 25
STEP = (SHOULDER-1.7-43.5)/FLOORS


def ring(box, out=0):
    a, b, c, d = box
    return [(a-out, c-out), (b+out, c-out), (b+out, d+out), (a-out, d+out)]


def lights_on(side, floor, bay, share=17):
    """Repeat the same occupied rooms at both scales."""
    h = (side*7919+floor*613+bay*97+floor*bay*31+11)*2654435761 & 0xffffffff
    h ^= h >> 15
    h = h*2246822519 & 0xffffffff
    return (h >> 11) % 100 < share


def lattice(w, s, z, width, h, out):
    """A blind granite panel with crossed bands."""
    w.panel(s, z, width, h, BAND, out)
    if not w.model.detail:
        return
    t, n = .1, 3
    p = width/n
    for j in range(n):
        a = s-width/2+j*p
        for lo, hi in ((z+.12, z+h-.12), (z+h-.12, z+.12)):
            w.model.quad(*sorted_quad(w, a, lo, a+p, hi, t, out+.05), PALE)


def sorted_quad(w, a, za, b, zb, t, out):
    return (w.pt(a, za-t, out), w.pt(b, zb-t, out), w.pt(b, zb+t, out), w.pt(a, za+t, out))


# ---------------------------------------------------------------- post office

def openings(m, w, s, z, width, h, storeys, key):
    """A tall iron window bay, divided by storey and by light."""
    w.panel(s, z, width, h, IRON, .07)
    step = h/storeys
    for j in range(storeys):
        lit = lights_on(key, j, round(s), 15)
        w.panel(s, z+j*step+.62, width-.5, step-.8, AMBER if lit else PANE, .13)
        if m.detail:
            for d in (-1, 1):
                w.panel(s+d*width*.155, z+j*step+.62, .13, step-.8, IRON, .18)
            w.panel(s, z+(j+.74)*step, width-.5, .1, IRON, .18)
            w.panel(s, z+j*step+.2, width-.24, .12, metal("6d7b77"), .15)


def colonnaded(m, w, bays, key, ground):
    """Giant pilasters over a rusticated ground storey. Bays are (centre, width)."""
    for s, width in bays:
        openings(m, w, s, 5.35, width, 13.85, 4, key)
        g = ground(s)
        if 3.5-g > 1.6:
            w.panel(s, g+.25, width*.72, 3.35-g, IRON, .07)
            lit = lights_on(key+9, 0, round(s), 38)
            w.panel(s, g+.25, width*.6, 2.95-g, (warm("6f675a") if lit else PANE), .13)
            if m.detail:
                w.panel(s, g+.25, .14, 2.95-g, IRON, .18)
                w.box(s, 3.6, width*.8, .38, .42, TRIM, .2)
    for (a, wa), (b, wb) in zip(bays, bays[1:]):
        lo, hi = a+wa/2, b-wb/2
        if hi-lo > 3.4:
            continue
        if not m.detail:
            w.panel((lo+hi)/2, 5.3, hi-lo-.35, 14.2, TRIM, .3)
        else:
            w.box((lo+hi)/2, 5.3, hi-lo-.35, .5, 14.2, TRIM, .25)
            w.box((lo+hi)/2, 5.3, hi-lo, .72, 1.5, LIME, .36)
            w.panel((lo+hi)/2, 6.85, hi-lo-.3, .55, SHADOW, .56)


def cartouche(m, w, s):
    """A plain arched attic block in place of the carved shield."""
    w.box(s, 24, 4.1, 1.5, 4.9, TRIM, .25)
    pts = [(s+1.95*cos(pi*j/8), 28.9+1.75*sin(pi*j/8)) for j in range(9)]
    for (a, za), (b, zb) in zip(pts, pts[1:]):
        m.tri(w.pt(s, 28.9, 1), w.pt(a, za, 1), w.pt(b, zb, 1), TRIM)
        m.tri(w.pt(s, 28.9, -.5), w.pt(b, zb, -.5), w.pt(a, za, -.5), TRIM)
        m.quad(w.pt(a, za, 1), w.pt(a, za, -.5), w.pt(b, zb, -.5), w.pt(b, zb, 1), SHADOW)
    w.arch(s, 25, 2.2, 4.7, SHADOW, 1.06, 6)


def post_office(m):
    whole = [(W, S), (E, S), (E, N), (W, N)]
    # Two deep cuts, the Lexington portico and the light court behind it.
    upper = [(W, S), (-19, S), (-19, -28.3), (22.5, -28.3), (22.5, S), (E, S),
             (E, 11.9), (38.3, 11.9), (38.3, 26.4), (E, 26.4), (E, N), (W, N)]
    top = upper[:6]+[(E, N), (W, N)]
    m.prism(whole, -5, 5.3, LIME, ROOF)
    m.sides(upper, 5.3, upper, 19.5, LIME)
    m.sides(top, 19.5, top, 28.9, LIME)
    m.cap(top, 28.1, ROOF, [ring(BLOCK)[::-1]])
    m.quad((E, 26.4, 19.5), (E, 11.9, 19.5), (38.3, 11.9, 19.5), (38.3, 26.4, 19.5), SHADOW)
    m.box(1.75, -30.85, 5.3, 41.5, 5.1, 5.2, PARTY, top="77736d", bottom=False)
    # Buff brick on the party wall and court, facing the low lot to the south.
    for i, w in enumerate(m.walls(upper)[:5]):
        w.panel(w.length/2, 5.4, w.length, 23.4, PARTY, .05)
        n = round(w.length/5.2)
        if i in (0, 2, 4):
            for j in range(n):
                for k in range(4):
                    s = (j+.5)*w.length/n
                    lit = lights_on(30+i, k, j, 14)
                    if not (lit or m.detail):
                        continue
                    w.panel(s, 11.5+k*4.2, 2, 2.3, AMBER if lit else PANE, .11)

    south, east, north, west = m.walls(whole)
    street = (east, north, west)
    # Entablature, projecting cornice, attic and copper eave.
    for w in street:
        for z, h, out, tint in ((19.5, .55, .42, TRIM), (21.6, .75, .75, TRIM), (22.75, 1.3, 1.5, LIME),
                                (4.55, .75, .45, TRIM), (28.75, .7, .75, COPPER)):
            # Square returns meet at the street corners.
            a = 0 if w is east else -out
            b = w.length if w is west else w.length+out
            w.box((a+b)/2, z, b-a, out, h, tint, out/2)
        w.box(w.length/2, 28.1, w.length-.2, 2.3, 1.28, SHADOW, -1.2, top="aa9c88")
        if m.detail:
            n = round(w.length/1.95)
            for j in range(n):
                w.box((j+.5)*w.length/n, 22.35, .72, .62, .4, TRIM, 1.06)

    def slope(s):
        return -2+4*s/(E-W)

    east_bays = [(3.35+6.05*j, 3.8) for j in range(6)]
    north_bays = [(5.4, 3.1)]+[(13.2+6.22*j, 3.8) for j in range(10)]+[(77, 3.1)]
    west_bays = [(5.4, 3.1)]+[(12.6+6.1*j, 3.8) for j in range(9)]
    colonnaded(m, east, east_bays, 1, lambda s: -2.1)
    colonnaded(m, north, north_bays, 2, slope)
    colonnaded(m, west, west_bays, 3, lambda s: 2)
    for w, centres in ((east, [s for s, _ in east_bays]+[48.6, 52.6, 56.6]),
                       (north, [s for s, _ in north_bays]), (west, [s for s, _ in west_bays])):
        for i, s in enumerate(centres):
            w.panel(s, 25.1, 4 if w is not east or i < 6 else 2.9, 2.6, SHADOW, .06)
            for j in (-1, 0, 1):
                if i > 5 and w is east and j:
                    continue
                lit = lights_on(40, i, j+2, 13)
                w.panel(s+j*1.34, 25.3, 1.02, 2.15, AMBER if lit else PANE, .11)
    for k in range(3):
        east.panel(39.6, 7.4+k*4.5, .75, 2.6, PANE, .07)

    # Two fluted columns stand in front of the dark portico windows.
    inner = m.wall((38.3, 11.9), (38.3, 26.4))
    for j in range(3):
        openings(m, inner, 2.35+4.9*j, 7.6, 3.2, 11.6, 3, 5)
        inner.panel(2.35+4.9*j, 5.4, 2, 1.7, PANE, .1)
    sides = 16 if m.detail else 8
    for y in (16.75, 21.55):
        m.box(39.95, y, 5.3, 2.5, 2.5, 1.55, TRIM, bottom=False)
        m.column(39.95, y, 6.85, 1.13, .42, TRIM, sides)
        m.column(39.95, y, 7.27, .95, 10.75, LIME, sides, .81, cap=False)
        m.column(39.95, y, 18.02, .83, 1, TRIM, sides, 1.2)
        m.box(39.95, y, 19.02, 2.4, 2.4, .48, TRIM)
        if m.detail:
            for j in range(16):
                a = pi*(j+.5)/8
                m.beam((39.95+.95*cos(a), y+.95*sin(a), 7.35),
                       (39.95+.82*cos(a), y+.82*sin(a), 17.95), .055, SHADOW, 3)
    for s in (41.8, 63.1):
        cartouche(m, east, s)
        if m.detail:
            east.panel(s, 6.85, 6 if s > 60 else 5.6, .55, SHADOW, .1)
    for s in (48.0, 52.55, 57.1):
        east.panel(s, -1.9, 2.5, 5.2, SHADOW, .07)
        east.panel(s, -1.8, 1.9, 4.3, warm("7b6a53"), .13)
        if m.detail:
            east.panel(s, -1.8, .12, 4.3, IRON, .18)
            east.box(s, 3.05, 1.2, .5, 1.1, TRIM, .25)
        m.light(*east.xy(s, 1.8), .4, 4.6, "ffc17c")


# --------------------------------------------------------------------- tower

def layout(w):
    """Pier centres on a tower wall. Six bays on the street, four at the ends."""
    n = round((w.length-2*CORNER)/BAY)
    p = (w.length-2*CORNER)/n
    return n, p, [CORNER+j*p for j in range(n+1)]


def shaft(m):
    m.prism(ring(BLOCK), 28, 43.5, GRANITE, "aaa197")
    for i, w in enumerate(m.walls(ring(BLOCK))):
        w.panel(w.length/2, 42.3, w.length, .75, BAND, .06)
        n = round(w.length/6.3)
        for j in range(n):
            for k in range(3):
                s, z = (j+.5)*w.length/n, 30.1+4.05*k
                for d in (-1, 0, 1):
                    if m.detail or d == 0:
                        lit = lights_on(50+i, k, j, 17)
                        w.panel(s+d*1.45, z, 1.2 if m.detail else 3.9, 2.15,
                                OFFICE if lit else TEAL, .09)
    # Shallow glass bow above the 45th Street eave.
    half = asin(10/20.5)
    arc = [(.5+20.5*sin(half*(1-j/5)), 8.7+20.5*cos(half*(1-j/5))) for j in range(11)]
    m.cap(arc, 39.5, PIER)
    for w in m.walls(arc)[:-1]:
        w.panel(w.length/2, 28, w.length, 11.5, GRANITE, 0)
        w.panel(w.length/2, 32.4, w.length-.5, 4.8, TEAL, .08)

    body = ring(SHAFT)
    m.sides(body, 43.5, body, SHOULDER, GRANITE)
    m.cap(body, SHOULDER, "b3aaa0")
    for i, w in enumerate(m.walls(body)):
        n, p, piers = layout(w)
        for j in range(n):
            s, wide = CORNER+(j+.5)*p, p-1.6
            w.panel(s, 43.9, wide, FLOORS*STEP, TEAL if m.detail else BLEND, .08)
            lattice(w, s, 139.1, wide, 1.55, .1)
            for k in range(FLOORS):
                z = 43.9+k*STEP
                if m.detail:
                    w.panel(s, z, wide, 1.05, SPANDREL, .13)
                    w.panel(s, z+2.95, wide, .09, MULLION, .19)
                for q, (d, size) in enumerate(((-.36, .22), (0, .44), (.36, .22))):
                    if lights_on(i, k, j*3+q, 13):
                        w.panel(s+d*wide, z+1.1, size*wide-.1, STEP-1.15, OFFICE, .15)
            if m.detail:
                for d in (-.25, .25):
                    w.panel(s+d*wide, 43.9, .11, FLOORS*STEP, MULLION, .2)
        for s in piers:
            w.box(s, 43.5, 1.55, .55, BANDTOP+.4-43.5, PIER, .2)
            # Ribbed finials stand clear of the terrace.
            for d in (-.42, .42) if m.detail else (0,):
                w.box(s+d, 145.6, .56 if m.detail else 1.2, .6, 5.2, PALE, .5)
        # Punched corner windows, three across.
        for c, start in enumerate((0, w.length-CORNER)):
            for q in range(3) if not m.detail else ():
                # Average each distant column, then restore its occupied rooms.
                s = start+(1.55 if c == 0 else 1.75)+q*2.4
                w.panel(s, 44.9, 1.5, FLOORS*STEP-1.8, PUNCHED, .06)
            for k in range(FLOORS):
                z = 43.9+k*STEP
                for q in range(3):
                    s = start+(1.55 if c == 0 else 1.75)+q*2.4
                    lit = lights_on(i+10, k, c*3+q, 14)
                    if not (lit or m.detail):
                        continue
                    w.panel(s, z+1.05, 1.5, 1.85, OFFICE if lit else TEAL, .1)
                    if m.detail:
                        w.panel(s, z+.88, 1.66, .17, SPANDREL, .12)
            w.panel(start+CORNER/2, SHOULDER-.75, CORNER-1.6, .75, PIER, .16)


def lantern_floor(m):
    """The tall terrace storey. Its corners step in behind the shaft."""
    x0, x1, y0, y1 = SHAFT
    a, s, q = CORNER-.8, 1.35, 1.7
    plan = [(x0+s+q, y0+s), (x0+a, y0+s), (x0+a, y0), (x1-a, y0), (x1-a, y0+s), (x1-s-q, y0+s),
            (x1-s-q, y0+s+q), (x1-s, y0+s+q), (x1-s, y0+a), (x1, y0+a), (x1, y1-a), (x1-s, y1-a),
            (x1-s, y1-s-q), (x1-s-q, y1-s-q), (x1-s-q, y1-s), (x1-a, y1-s), (x1-a, y1), (x0+a, y1),
            (x0+a, y1-s), (x0+s+q, y1-s), (x0+s+q, y1-s-q), (x0+s, y1-s-q), (x0+s, y1-a), (x0, y1-a),
            (x0, y0+a), (x0+s, y0+a), (x0+s, y0+s+q), (x0+s+q, y0+s+q)]
    m.sides(plan, SHOULDER, plan, BANDTOP, GRANITE)
    m.cap(plan, BANDTOP, "aaa299")
    for i, w in enumerate(m.walls(plan)):
        if w.length > 20:
            n = round((w.length-1.6)/BAY)
            p = (w.length-1.6)/n
            spots = [(.8+(j+.5)*p, p-1.6) for j in range(n)]
        elif w.length > 4:
            spots = [(w.length/2, w.length-1.2)]
        elif w.length > 1.5:
            spots = [(w.length/2, .95)]
        else:
            continue
        for j, (c, wide) in enumerate(spots):
            w.panel(c, 141, wide, 5.75, TEAL, .08)
            if wide > 2:
                for d in (-.33, 0, .33):
                    if lights_on(70+i, 1, j*3+round(d*3), 24):
                        w.panel(c+d*wide, 143.2, wide*.3, 2.1, OFFICE, .14)
            if m.detail:
                w.panel(c, 141.2, wide, 1, SPANDREL, .13)
                w.panel(c, 145.5, wide, .1, MULLION, .19)
                if wide > 2:
                    for d in (-.17, .17):
                        w.panel(c+d*wide, 141, .1, 5.75, MULLION, .19)
            lattice(w, c, 146.95, wide+.4, 1.65, .1)


def crown(m):
    """Pointed glass gables below a canted belt of diamonds and pale rim."""
    base = ring(CROWN)
    inset = 3.2
    rim = ring(CROWN, -inset)
    m.sides(base, BANDTOP, base, BEND, TEAL)
    m.sides(base, BEND, rim, RIM, TEAL)
    spring, peak = 156.2, 162.7
    for i, w in enumerate(m.walls(base)):
        n = 6 if w.length > 40 else 4
        p = (SHAFT[1]-SHAFT[0]-2*CORNER)/6 if n == 6 else (SHAFT[3]-SHAFT[2]-2*CORNER)/4
        first = (w.length-n*p)/2
        piers = [first+j*p for j in range(n+1)]

        def at(s, z, out=0):
            lean = max(0, (z-BEND)*inset/(RIM-BEND))
            return w.pt(min(w.length-lean, max(lean, s)), z, out-lean)

        # The solid belt follows a zigzag over every glass bay.
        path = [(0, peak)]
        for j, s in enumerate(piers):
            path += [(s, spring), (s+p/2 if j < n else w.length, peak)]
        for (a, za), (b, zb) in zip(path, path[1:]):
            m.quad(at(a, za, .12), at(b, zb, .12), at(b, RIM, .12), at(a, RIM, .12), PIER)
            # A pale rib gives each gable a readable edge.
            rise = 1.05
            m.quad(at(a, za, .24), at(b, zb, .24), at(b, zb+rise, .24), at(a, za+rise, .24), BAND)
        for j, s in enumerate(piers):
            # Dark louvred diamond, crossed frame, silver triangle and pale bands.
            mid, half, tall = 163.0, 1.95, 2.45
            m.quad(at(s, mid-tall, .28), at(s+half, mid, .28), at(s, mid+tall, .28),
                   at(s-half, mid, .28), DARK)
            for sign in (-1, 1):
                far = s+sign*p/2
                strip = [at(s, mid+tall+.75, .3), at(s, mid+tall+1.75, .3),
                         at(far, peak+1.65, .3), at(far, peak+.65+.0, .3)]
                # Bands descend from each apex to the next gable.
                m.quad(*(strip if sign < 0 else strip[::-1]), PALE)
            if m.detail:
                m.beam(at(s, mid-tall, .34), at(s, mid+tall, .34), .11, PALE, 4)
                m.beam(at(s-half, mid, .34), at(s+half, mid, .34), .11, PALE, 4)
            w.box(s, BANDTOP, 1.5, .6, spring-BANDTOP+.4, PIER, .22)
            if m.detail:
                for d in (-.36, .36):
                    w.box(s+d, spring-2.6, .46, .5, 3.7, PALE, .5)
        for j in range(n):
            s = piers[j]+p/2
            tri = metal("c3c8c9")
            m.tri(at(s-1.7, RIM-.7, .2), at(s, peak+2.3, .2), at(s+1.7, RIM-.7, .2), tri)
        for j in range(-1, n+1):
            left = 0 if j < 0 else piers[j]+.75
            right = w.length if j == n else piers[j+1]-.75
            c, wide = (left+right)/2, right-left
            for d in (-.33, 0, .33):
                if lights_on(90+i, 0, j*3+round(d*3), 22):
                    w.panel(c+d*wide, 151.3, wide*.3, 2.1, OFFICE, .1)
            if m.detail:
                for z in (150.2, 153.8):
                    w.panel(c, z, wide, .9, SPANDREL, .07)
                for d in (-.17, .17):
                    w.panel(c+d*wide, BANDTOP, .1, BEND-BANDTOP, MULLION, .13)
        m.quad(at(0, RIM-.65, .3), at(w.length, RIM-.65, .3), at(w.length, RIM, .3), at(0, RIM, .3), PALE)

    # Bright parapet, roof wells, elevator house and cooling towers.
    inner = ring(CROWN, -inset-1.1)
    m.cap(ring(CROWN, -inset+.3), RIM, PALE, [inner[::-1]])
    m.sides(inner[::-1], 168, inner[::-1], RIM, "bdb9b2")
    wells = [ring((9.6, 18.9, 6.3, 12.2)), ring((9.2, 18.9, -12.6, 4.6))]
    m.cap(inner, 168, "a69f97", [r[::-1] for r in wells])
    for r in wells:
        m.sides(r[::-1], 161, r[::-1], 168, "716f6b")
        m.cap(r, 161, "55585a")
    m.box(2.5, 2.4, 168, 12.8, 6.6, 2.8, metal("a9b4b6"), top="b8b5ae", bottom=False)
    for x, y in TOWERS:
        m.box(x, y, 161, 7, 6.7, 7.5, metal("a4a8a6"), top="b9bab5", bottom=False)
        for d in (-1.7, 1.7):
            m.column(x+d, y, 168.5, 1.5, .3, "4a5052", 14 if m.detail else 8)
    if m.detail:
        for x in (11.9, 14.2, 16.6):
            m.box(x, 9.25, 167.5, .3, 5.9, .4, PALE)
        m.box(-9, 5, 168, 1.9, 1.6, 1.8, PALE, bottom=False)
        for x, y in ((-14, 8), (-12, -4), (-2, -7)):
            m.column(x, y, 168, .13, 2.1, PALE, 5)


TOWERS = [(14.2, -8), (14.1, .4)]


def build(m):
    # The city survey leaves a bare strip between this frontage and its sidewalk.
    with m.drape():
        m.prism([(41, S), (44.9, S), (44.9, 34), (41, 34)], -.3, .17, "aeb0b3", cap=pavement("d9d5d0"))
    post_office(m)
    shaft(m)
    lantern_floor(m)
    crown(m)
