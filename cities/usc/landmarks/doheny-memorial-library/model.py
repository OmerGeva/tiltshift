"""Doheny Memorial Library, USC, Los Angeles.

X runs from the entrance front to the rear court, Y along the front to the
north garden. Plan edges and roof levels are fitted to public USGS lidar.
Facade openings are an original, simplified reading of the elevations.
"""
from math import cos, pi, sin
import numpy as np
import mapbox_earcut as earcut
from art import ashlar, brass, brick, glass, leaf, lit_stone, metal, pavers, setts, window

PLACE = dict(name="Doheny Memorial Library", at=[-118.28380217876624, 34.0201990332006],
             angle=-27.8, group="attraction", view=[-2, 0, 6, 18.95, 56, 96],
             detail=60, replace=[], anchor=[-5, .6, 25])

RED = brick("b0674e")
STONE = ashlar("e8dec9")
TRIM = "eadfca"
PORTAL = lit_stone("f0e6d2")
PALE = "d9d0bd"
GREY = "b7b6b1"
DARK = glass("2b3a40")
LOUVER = metal("31564a")
IRON = metal("2e3a37")
BLUE = "56737c"
SOIL = -.7                # walls start below the gentle fall of the lawn
AXIS = .6                 # portal centreline in Y


def pane(i, every=5):
    """A few occupied rooms, fixed by bay number and shared by both levels."""
    return window("8a7350") if (i*7+i//3) % every == 0 else DARK


def shell(m, ring, codes, roof, top, cover, holes=(), wall=RED, base=SOIL, t=.38):
    """Walls, parapet and recessed roof. p: parapet, f: flush edge, x: shared."""
    n = len(ring)
    way = []
    for i in range(n):
        (x, y), (u, v) = ring[i], ring[(i+1) % n]
        d = abs(u-x)+abs(v-y)
        way.append(((u-x)/d, (v-y)/d))
    deep = [t if c == "p" else 0 for c in codes]

    def inner(i, p, j):
        dx, dy = way[i]
        q = (p[0]-dy*deep[i], p[1]+dx*deep[i])
        ex, ey = way[j]
        if abs(dx*ey-dy*ex) > .5:
            q = (q[0]-ey*deep[j], q[1]+ex*deep[j])
        return q

    floor = []
    for i, c in enumerate(codes):
        a, b = ring[i], ring[(i+1) % n]
        p, q = inner(i, a, i-1), inner(i, b, (i+1) % n)
        floor += [r for r in (p, q) if not floor or abs(r[0]-floor[-1][0])+abs(r[1]-floor[-1][1]) > .01]
        if c == "x":
            continue
        z = top if c == "p" else roof
        m.quad((*a, base), (*b, base), (*b, z), (*a, z), wall)
        if c != "p":
            continue
        m.quad((*a, top), (*b, top), (*q, top), (*p, top), TRIM)
        m.quad((*q, roof), (*p, roof), (*p, top), (*q, top), PALE)
        if codes[i-1] != "p":
            m.quad((*p, roof), (*a, roof), (*a, top), (*p, top), TRIM)
        if codes[(i+1) % n] != "p":
            m.quad((*b, roof), (*q, roof), (*q, top), (*b, top), TRIM)
    if abs(floor[0][0]-floor[-1][0])+abs(floor[0][1]-floor[-1][1]) < .01:
        floor.pop()
    m.cap(floor, roof, cover, holes)


def rect(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def block(m, x0, y0, x1, y1, z, top, tint, cover=None):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, tint, top=cover, bottom=False)


def well(m, x0, y0, x1, y1, floor, roof, tint=PALE):
    """Inward faces and floor below an opening already left in a roof."""
    ring = rect(x0, y0, x1, y1)[::-1]
    m.sides(ring, floor, ring, roof, tint)
    m.cap(ring[::-1], floor, "8f918d")


def diamond(w, s, z, r, tint, out=.09):
    w.model.quad(w.pt(s, z-r, out), w.pt(s+r, z, out), w.pt(s, z+r, out), w.pt(s-r, z, out), tint)


def band(m, w, z, h=.22, tint=TRIM, out=.07):
    w.panel(w.length/2, z, w.length, h, tint, out)


def cornice(m, w, top, frieze=True):
    if m.detail:
        w.box(w.length/2, top-.46, w.length+.4, .3, .4, TRIM, .06)
        if frieze:
            band(m, w, top-1.32, .16)
    else:
        band(m, w, top-.5, .5)


def rustic(m, w, top=3.95):
    """Limestone base with thin brick courses."""
    w.panel(w.length/2, SOIL, w.length, top-SOIL, STONE, .05)
    if m.detail:
        for z in (1.1, 1.95, 2.8):
            band(m, w, z, .085, "a9634c", .075)
        w.box(w.length/2, top-.05, w.length+.2, .2, .2, TRIM, .05)


def twin(m, w, s, z, width, h, i, brickwork=True, every=5):
    """A large round arch holding a pair of narrower arched windows."""
    n = 8 if m.detail else 3
    w.arch(s, z, width, h, TRIM, .06, n)
    if not m.detail:
        w.panel(s, z+.1, width*.68, h-width*.52, pane(i, every), .10)
        return
    if brickwork:
        w.arch(s, z+.5, width-.5, h-.76, "b0674e", .09, n)
    g = width*.235
    for k in (-1, 1):
        w.arch(s+k*g, z, width*.44, h-width*.33, TRIM, .12, 6)
        w.arch(s+k*g, z+.14, width*.335, h-width*.33-.3, pane(i+(k > 0)*2, every), .15, 6)
    diamond(w, s, z+h-width*.27, width*.095, BLUE, .13)


def pair(m, w, s, z, i, h=2.65, width=2.1, every=5):
    """Two small rectangular lights below a pale semicircular head."""
    w.arch(s, z, width, h, TRIM, .06, 8 if m.detail else 3)
    if m.detail:
        for k in (-1, 1):
            w.panel(s+k*width*.235, z+.1, width*.36, h-width*.5-.12, pane(i+(k > 0)*3, every), .10)
            w.arch(s+k*width*.215, z+h-width*.49, width*.33, width*.23, "cdbfa8", .09, 4)
        diamond(w, s, z+h-width*.17, .17, BLUE, .10)
        w.panel(s, z-.17, width+.24, .17, TRIM, .10)
    else:
        w.panel(s, z+.1, width*.72, h-width*.5-.12, pane(i, every), .10)


def triple(m, w, s, z, i, h=2.3):
    w.panel(s, z-.2, 3.3, .2, TRIM, .12)
    for k in (-1, 0, 1):
        if m.detail:
            w.arch(s+k*1.03, z, 1.02, h, TRIM, .06, 6)
        w.arch(s+k*1.03, z, .74, h-.18, pane(i+k+1), .10, 6 if m.detail else 2)


def elevation(m, w, i, top=13.55, pitch=4.1, margin=1., skip=()):
    """Two-storey side elevation. Window spacing here is an estimate."""
    rustic(m, w)
    for z in (8.75, 11.95):
        band(m, w, z)
    n = max(1, round((w.length-2*margin)/pitch))
    for j in range(n):
        s = margin+(w.length-2*margin)*(j+.5)/n
        if j in skip:
            continue
        k = i+j*4
        if m.detail:
            for d in (-.62, .62):
                w.panel(s+d, .55, .82, .5, DARK, .09)
        twin(m, w, s, 4.45, 2.45, 3.85, k)
        pair(m, w, s, 9.25, k+1, 2.3, 1.9)
    cornice(m, w, top)


def pavilion_front(m, w, i):
    c = w.length/2
    rustic(m, w)
    for z in (8.75, 11.95):
        band(m, w, z)
    twin(m, w, c, 4.55, 3.1, 3.95, i, every=4)
    triple(m, w, c, 9.3, i+2)
    # Small stone balcony.
    w.box(c, 4.22, 3.7, .95, .24, TRIM, .5)
    if m.detail:
        w.box(c, 5.12, 3.7, .16, .15, TRIM, .88)
        for k in range(9):
            w.box(c-1.72+k*.43, 4.46, .15, .13, .66, TRIM, .88)
        for k in (-1, 1):
            diamond(w, c+k*3.0, 10.7, .38, TRIM)
            w.panel(c+k*4.15, SOIL, .13, 13.2+SOIL*-1, IRON, .16)
    cornice(m, w, 13.55)


def pierced(m, w, s0, s1, z0, z1, c, half, spring, depth, tint, out, n=12):
    """A wall face with a real, deep round-headed opening."""
    arc = [(c+half*cos(pi*k/n), spring+half*sin(pi*k/n)) for k in range(n+1)]
    ring = [(s0, z0), (c-half, z0)]+arc[::-1]+[(c+half, z0), (s1, z0), (s1, z1), (s0, z1)]
    flat = np.array(ring, dtype=np.float64)
    for tri in earcut.triangulate_float64(flat, np.array([len(ring)], dtype=np.uint32)).reshape(-1, 3):
        m.tri(*[w.pt(*ring[k], out) for k in tri], tint)
    jamb = [(c+half, z0)]+arc+[(c-half, z0)]
    for (a, p), (b, q) in zip(jamb, jamb[1:]):
        m.quad(w.pt(a, p, out), w.pt(a, p, out-depth), w.pt(b, q, out-depth), w.pt(b, q, out), tint)


def portal(m):
    """Stepped limestone frontispiece. Statue niches and lettering stay blank."""
    front, back = -17., -14.2
    y0, y1 = AXIS-5.8, AXIS+5.8
    step = 3.75
    # Masses behind the pierced face.
    for a, b, z in ((y0, AXIS-step, 10.4), (AXIS+step, y1, 10.4)):
        block(m, front, a, back, b, SOIL, z, PORTAL)
    m.quad((front+1.3, AXIS-step, 10.4), (back, AXIS-step, 10.4), (back, AXIS-step, 11.5), (front+1.3, AXIS-step, 11.5), PORTAL)
    m.quad((back, AXIS+step, 10.4), (front+1.3, AXIS+step, 10.4), (front+1.3, AXIS+step, 11.5), (back, AXIS+step, 11.5), PORTAL)
    for y, k in ((AXIS-step, -1), (AXIS+step, 1)):
        a, b = (front-.02, front+1.3) if k < 0 else (front+1.3, front-.02)
        m.quad((a, y, 10.4), (b, y, 10.4), (b, y, 11.5), (a, y, 11.5), PORTAL)
    m.quad((back, AXIS-step, 8.7), (back, AXIS+step, 8.7), (back, AXIS+step, 11.5), (back, AXIS-step, 11.5), PORTAL)
    m.quad((front-.02, AXIS-step, 11.5), (back, AXIS-step, 11.5), (back, AXIS+step, 11.5), (front-.02, AXIS+step, 11.5), TRIM)
    w = m.wall((front, y1), (front, y0))
    c = w.length/2
    half, spring, sill = 2.15, 5.75, 1.65
    pierced(m, w, c-step, c+step, SOIL, 11.5, c, half, spring, 1.02, PORTAL, .02, 12 if m.detail else 6)
    # Bronze doors, blank lintel and a golden tympanum set deep in the arch.
    w.panel(c, sill, 4.3, 3.35, metal("594634"), -.98)
    w.panel(c, 5.0, 4.3, .75, TRIM, -.95)
    n = 12 if m.detail else 6
    ring = [(c+2.15*cos(pi*k/n), spring+2.15*sin(pi*k/n)) for k in range(n+1)]
    for (a, p), (b, q) in zip(ring, ring[1:]):
        m.tri(w.pt(c, spring, -.93), w.pt(a, p, -.93), w.pt(b, q, -.93), brass("c5a65f"))
    ring = [(c+1.12*cos(2*pi*k/n), 6.72+1.0*sin(2*pi*k/n)) for k in range(n)]
    for (a, p), (b, q) in zip(ring, ring[1:]+ring[:1]):
        m.tri(w.pt(c, 6.72, -.86), w.pt(a, p, -.86), w.pt(b, q, -.86), TRIM)
    if m.detail:
        for s in (-1.3, -.44, .44, 1.3):
            w.panel(c+s, sill+.25, .66, 2.8, window("a3794a") if abs(s) < 1 else DARK, -.92)
            for z in (2.6, 3.5):
                w.panel(c+s, z, .66, .1, IRON, -.86)
        # Ornamented archivolt and green marble shafts.
        for k in range(16):
            a, b = pi*k/16, pi*(k+1)/16
            for r0, r1, tint in ((2.2, 2.42, "cbbda4"), (2.42, 2.8, "f3ead8")):
                m.quad(w.pt(c+r0*cos(a), spring+r0*sin(a), .07), w.pt(c+r1*cos(a), spring+r1*sin(a), .07),
                       w.pt(c+r1*cos(b), spring+r1*sin(b), .07), w.pt(c+r0*cos(b), spring+r0*sin(b), .07), tint)
        for k in (-1, 1):
            m.column(*w.xy(c+k*2.42, .14), sill, .17, 3.9, "587467", 8)
            w.box(c+k*2.42, 5.5, .5, .4, .26, TRIM, .14)
            # Empty niche with a small corbel and gabled head.
            s = c+k*4.62
            w.arch(s, 6.1, .92, 2.75, "bfb298", .05, 6)
            w.arch(s, 6.2, .66, 2.45, "92917f", .08, 6)
            w.box(s, 5.82, 1.0, .5, .25, TRIM, .2)
            w.panel(s, 9.95, 2.05, .2, "6d746c", .06)
            diamond(w, c+k*2.6, 10.55, .4, "a9a596", .08)
        diamond(w, c, 10.55, .43, "817b70", .08)
        w.panel(c, 11.02, 2*step, .2, "6d746c", .07)
        w.box(c, 11.26, 2*step+.2, .24, .2, TRIM, .08)
        for k in (-1, 1):
            w.box(c+k*4.8, 10.16, 2.05, .24, .2, TRIM, .06)
    # Standing lanterns either side of the entrance.
    for k in (-1, 1):
        x, y = -18.5, AXIS+k*3.9
        if m.detail:
            m.column(x, y, .92, .42, .45, "718a7a", 8)
            m.column(x, y, 1.37, .11, 3.2, IRON, 6)
            m.box(x, y, 4.4, .16, 1.15, .1, IRON)
            for d, z in ((-.5, 4.5), (0, 5.0), (.5, 4.5)):
                m.column(x, y+d, z, .16, .52, window("d6a35d"), 6, .21)
                m.column(x, y+d, z+.52, .24, .22, IRON, 6, .05)
        m.light(x, y, 5.0, 8, "ffbd78", m.detail)


def entrance_front(m):
    # High wall behind the projecting arcade.
    w = m.wall((-13.35, 17.7), (-13.35, -15.9))
    c = 17.7-AXIS
    for z in (11.65, 15.35):
        band(m, w, z, .24)
    for j in range(-4, 5):
        s = c+j*3.62
        if abs(j) == 4:
            s = c+(14.15 if j > 0 else -14.15)
            w.arch(s, 12.5, 1.1, 2.35, TRIM, .06, 6)
            w.panel(s, 12.6, .72, 1.4, pane(j+9), .1)
        else:
            pair(m, w, s, 12.45, j*2+8, 2.75, 2.3, 4)
        if abs(j) > 1:
            for d in (-.56, .56):
                w.panel(s+d, 9.75, .78, 1.15, pane(j*3+14+(d > 0)), .07)
    # Pale coffers and blue tile insets below the cornice.
    if m.detail:
        for j in range(28):
            s = .7+(w.length-1.4)*j/27
            w.panel(s, 15.59, .24, .8, TRIM, .08)
            if j % 2 and j < 27:
                w.panel(s+(w.length-1.4)/54, 15.76, .62, .42, BLUE, .07)
    w.box(w.length/2, 16.42, w.length+.3, .42, .3, TRIM, .1) if m.detail else band(m, w, 16.3, .5)
    band(m, w, 16.72, .43)

    # One-storey limestone arcade, three bays each side of the portal.
    shell(m, rect(-15.95, -15.4, -13.35, 16.7), "xxxp", 8.7, 9.2, PALE, wall=STONE)
    w = m.wall((-15.95, 16.7), (-15.95, -15.4))
    for lo, hi, base in ((0, 10.3, 0), (21.9, 32.1, 3)):
        for j in range(3):
            s = lo+(hi-lo)*(j+.5)/3
            twin(m, w, s, 3.75, 2.95, 4.1, base*3+j*4+1, every=4)
            if m.detail:
                for d in (-.7, .7):
                    w.panel(s+d, 1.75, 1.05, .85, DARK, .06)
                w.panel(s, 3.0, 2.7, .09, "a9634c", .06)
                w.panel(s, 3.9, 2.5, .5, "b0674e", .17)
        if m.detail:
            for z in (5., 5.8, 6.6, 7.4):
                for s in (lo+.13, lo+(hi-lo)/3, lo+(hi-lo)*2/3, hi-.13):
                    w.panel(s, z, .36, .08, "a9634c", .055)
    if m.detail:
        w.box(w.length/2, 8.55, w.length, .36, .3, TRIM, .1)
        band(m, w, 8.3, .13, "a08f76")


def attic(m):
    # Low shoulders and the taller louvred lantern across the roof.
    shell(m, rect(-8.2, -12.95, -2.6, 13.9), "pppp", 20.8, 21.42, GREY, base=16.35)
    pits = [rect(-6.6, 3., -3.8, 7.3)[::-1], rect(-6.1, -4.6, -3.9, -1.5)[::-1]]
    shell(m, rect(-8.35, -7.1, -2.45, 8.3), "pppp", 22.45, 23.12, GREY, holes=pits, base=16.35)
    for r in pits:
        (x0, y1), (x1, _), (_, y0) = r[0], r[1], r[2]
        well(m, min(p[0] for p in r), min(p[1] for p in r), max(p[0] for p in r), max(p[1] for p in r), 20.95, 22.45)
    for w, front in ((m.wall((-8.35, 8.3), (-8.35, -7.1)), 1), (m.wall((-2.45, -7.1), (-2.45, 8.3)), 0)):
        c = w.length/2
        band(m, w, 17.35, .26)
        if front:
            for g in (-1, 0, 1):
                for k in (-1, 0, 1):
                    s = c+g*3.95+k*1.12
                    if m.detail:
                        w.arch(s, 17.62, 1.12, 4.05, TRIM, .05, 6)
                    w.arch(s, 17.62, .84, 3.85, LOUVER, .09, 6 if m.detail else 3)
                    if m.detail:
                        for z in range(5):
                            w.panel(s, 18.1+z*.6, .84, .07, "223f37", .12)
                        for d in (-.28, .28):
                            w.panel(s+d, 21.95, .2, .5, TRIM, .07)
            for g in (-.5, .5) if not m.detail else (-1.5, -.5, .5, 1.5):
                w.box(c+g*3.95, 16.4, .42, .3, 6.75, RED, .12, top=TRIM)
                if m.detail:
                    w.box(c+g*3.95, 22.2, .5, .38, .98, TRIM, .14)
            if m.detail:
                for g in (-1, 1):
                    diamond(w, c+g*6.85, 22.2, .2, TRIM)
        band(m, w, 22.72, .4)
    for a, b in (((-8.2, 13.9), (-8.2, 8.3)), ((-8.2, -7.1), (-8.2, -12.95)),
                 ((-8.2, -12.95), (-2.6, -12.95)), ((-2.6, 13.9), (-8.2, 13.9)),
                 ((-2.6, -12.95), (-2.6, -7.1)), ((-2.6, 8.3), (-2.6, 13.9))):
        w = m.wall(a, b)
        band(m, w, 17.35, .22)
        band(m, w, 21.08, .34)
        if m.detail:
            band(m, w, 20.4, .1)
            for k in (-1, 0, 1):
                w.panel(w.length/2+k*1.55, 19.25, .62, .72, DARK, .06)
                w.panel(w.length/2+k*1.55, 19.1, .82, .13, TRIM, .08)


def cloister(m):
    """Low roofed walks around the brick court, with an east garden portal."""
    x0, x1, y0, y1 = 43.4, 47.3, -10.05, 17.2
    m.cap(rect(31.5, y0, x1, 16.7), .15, setts("b57f69"))
    # Deck over both arms.
    deck = [(31.5, 12.05), (x0, 12.05), (x0, y0), (x1, y0), (x1, y1), (43.9, y1), (43.9, 16.7), (31.5, 16.7)]
    m.cap(deck, 4., PALE)
    for a, b in ((31.5, 12.05), (x0, 12.05)), ((x0, 12.05), (x0, y0)):
        w = m.wall(a, b)
        # Court-side lintel and parapet, open below.
        w.box(w.length/2, 3.3, w.length, .34, 1.38, TRIM, -.17)
        n = 6 if w.length < 13 else 11
        if m.detail:
            for i in range(n):
                s = w.length*(i+.5)/n
                w.panel(s, 4.1, w.length/n-.45, .36, "a9786a", .03)
                diamond(w, s, 4.28, .16, TRIM, .06)
        for i in range(1, n):
            x, y = w.xy(w.length*i/n, -.25)
            if i % 2:
                m.box(x, y, .15, .62, .62, 3.15, RED, top=False, bottom=False)
            elif m.detail:
                m.column(x, y, .15, .2, 2.75, TRIM, 8, cap=False)
                m.box(x, y, 2.9, .56, .56, .4, TRIM, top=False)
        # Shaded back wall.
    m.quad((x1-.3, y1, .15), (x1-.3, y0, .15), (x1-.3, y0, 4.), (x1-.3, y1, 4.), "8f5e4c")
    # Garden wall.
    m.box(x1-.15, (y0+y1)/2, SOIL, .3, y1-y0, 4.7-SOIL, RED, top=TRIM, bottom=False)
    m.box((43.9+x1)/2-.15, y1-.15, SOIL, x1-43.9-.3, .3, 4.7-SOIL, RED, top=TRIM, bottom=False)
    w = m.wall((x1, y0), (x1, 12.2))
    w.panel(w.length/2, SOIL, w.length, 1.5-SOIL, STONE, .05)
    band(m, w, 3.7, .2)
    if m.detail:
        for i in range(5):
            s = 2.2+i*4.45
            w.arch(s, 1.7, 2., 1.85, TRIM, .06, 8)
            w.arch(s, 1.8, 1.6, 1.55, DARK, .09, 8)
    # The single arch and stepped top of the garden portal.
    block(m, x1, 12.2, 48.55, 13.0, SOIL, 4.72, STONE)
    block(m, x1, 16.2, 48.55, 17.0, SOIL, 4.72, STONE)
    w = m.wall((48.6, 13.), (48.6, 16.2))
    pierced(m, w, 0, 3.2, SOIL, 5.5, 1.6, 1.05, 2.3, 1.05, PORTAL, 0, 10 if m.detail else 6)
    m.quad((x1, 13., 4.72), (48.6, 13., 4.72), (48.6, 13., 5.5), (x1, 13., 5.5), STONE)
    m.quad((48.6, 16.2, 4.72), (x1, 16.2, 4.72), (x1, 16.2, 5.5), (48.6, 16.2, 5.5), STONE)
    m.quad((x1, 16.2, 4.0), (x1, 13., 4.0), (x1, 13., 5.5), (x1, 16.2, 5.5), STONE)
    m.quad((x1, 13., 5.5), (48.6, 13., 5.5), (48.6, 16.2, 5.5), (x1, 16.2, 5.5), TRIM)
    w.panel(1.6, .1, 2.1, 3.25, metal("51493f"), -1.02)
    if m.detail:
        w.box(1.6, 5.2, 3.4, .22, .2, TRIM, .06)
        w.panel(1.6, 4.0, 2.4, .8, "d6cab3", .04)
        # Small planted trees at the lidar positions.
        for x, y in ((36., 6.5), (40.4, 6.5), (35.1, -2.), (40., -2.), (36., -7.4), (40.5, -7.4)):
            m.box(x, y, .15, 1.2, 1.2, .35, "a9634c", top="5f4c3c", bottom=False)
            m.tree(x, y, .45, 2.1, "orange")
    m.light(37.5, 0, 3.2, 9, "ffb870", False)


def terrace(m):
    # Raised forecourt, tiled balustrade and the two flights of steps.
    block(m, -27.7, -15.4, -15.95, 16.7, SOIL, .92, STONE, pavers("b98470"))
    gate = (AXIS-3.35, AXIS+3.35)
    for y0, y1 in ((-15.4, gate[0]), (gate[1], 16.7)):
        block(m, -28.4, y0, -27.7, y1, SOIL, 1.78, STONE)
        w = m.wall((-28.4, y1), (-28.4, y0))
        if m.detail:
            w.box(w.length/2, 1.7, w.length, .9, .16, TRIM, -.35)
            for j in range(3):
                s = w.length*(j+.5)/3
                w.panel(s, .95, w.length/3-.8, .56, "a9634c", .04)
                for d in (-1.1, 0, 1.1):
                    diamond(w, s+d, 1.23, .24, TRIM if not d else "c49a88", .07)
        y = y1-.55 if y1 < 10 else y0+.55
        block(m, -28.75, y-.6, -27.55, y+.6, SOIL, 1.98, TRIM)
    flights = 6 if m.detail else 2
    for i in range(flights):
        top = .92-(i+1)*.98/flights+.0
        run = 2.7/flights
        spread = 3.35+i*1.5/flights
        block(m, -28.4-(i+1)*run, AXIS-spread, -28.4-i*run if i else -27.7, AXIS+spread, SOIL,
              max(top+.98/flights-.02, -.1), "c9a592", "d6cbb9")
    for i in range(4 if m.detail else 1):
        d = 1.9-i*.48
        block(m, -17.02-d, AXIS-2.7, -15.9, AXIS+2.7, .9, .92+(i+1)*.182 if m.detail else 1.65, "ddd2bf")
    # Clipped planting against the arcade.
    for y0, y1 in ((-15., -6.3), (7.5, 16.3)):
        block(m, -18.1, y0, -16.5, y1, .9, 2.45, leaf("4d6a3b"))
    # The pair of tall palms that frames the entrance.
    m.tree(-23.1, 10.2, .92, 20.2, "palm")
    m.tree(-22.7, -8.8, .92, 20.4, "palm")


def build(m):
    # Main reading-room block and cross wing. The stack roof is notched into it.
    main = [(-13.35, -15.9), (-8.15, -15.9), (-8.15, -26.3), (7.75, -26.3), (7.75, -15.9),
            (10.1, -15.9), (10.1, -10.7), (-2.5, -10.7), (-2.5, 12.1), (10.1, 12.1),
            (10.1, 17.7), (7.75, 17.7), (7.75, 27.5), (-8.15, 27.5), (-8.15, 17.7), (-13.35, 17.7)]
    shell(m, main, "ppppppffffpppppp", 16.35, 17.15, "cfcfc9")
    wells = [(-1., 6.9, 2.4, 10.9), (-2.4, -9.7, 2.1, -5.5)]
    stack = [(-2.5, -10.7), (10.1, -10.7), (13.8, -10.7), (13.8, 12.1), (10.1, 12.1), (-2.5, 12.1)]
    shell(m, stack, "xpxpxx", 15.77, 16.4, GREY, holes=[rect(*r)[::-1] for r in wells])
    shell(m, rect(13.8, -10.7, 31.5, 12.1), "pppx", 15.77, 16.4, "d6cdb9")
    for r in wells:
        well(m, *r, 8.7, 15.77)
    # West pavilions and rear wings.
    shell(m, rect(-27.75, 16.7, -8.15, 27.2), "pxpp", 12.55, 13.55, PALE)
    shell(m, rect(-27.75, -25.9, -8.15, -15.4), "pxpp", 12.55, 13.55, PALE)
    north = [(10.1, 12.1), (31.5, 12.1), (31.5, 16.7), (43.9, 16.7), (43.9, 27.2), (7.75, 27.2),
             (7.75, 17.7), (10.1, 17.7)]
    shell(m, north, "xppppxxx", 12.55, 13.5, "ded3bb")
    south = [(7.75, -25.9), (48.25, -25.9), (48.25, -10.05), (31.5, -10.05), (31.5, -10.7),
             (10.1, -10.7), (10.1, -15.9), (7.75, -15.9)]
    shell(m, south, "pppxxxxx", 12.8, 13.5, "ded3bb")

    entrance_front(m)
    portal(m)
    attic(m)
    terrace(m)
    cloister(m)

    # Pavilion ends and returns.
    pavilion_front(m, m.wall((-27.75, 27.2), (-27.75, 16.7)), 0)
    pavilion_front(m, m.wall((-27.75, -15.4), (-27.75, -25.9)), 4)
    elevation(m, m.wall((-27.75, 16.7), (-15.95, 16.7)), 2, pitch=3.7)
    elevation(m, m.wall((-15.95, -15.4), (-27.75, -15.4)), 5, pitch=3.7)
    elevation(m, m.wall((-8.15, 27.2), (-27.75, 27.2)), 7)
    elevation(m, m.wall((-27.75, -25.9), (-8.15, -25.9)), 3)
    # Garden, street and court elevations of the wings.
    elevation(m, m.wall((43.9, 27.2), (7.75, 27.2)), 4)
    elevation(m, m.wall((7.75, -25.9), (48.25, -25.9)), 6)
    elevation(m, m.wall((43.9, 17.2), (43.9, 27.2)), 9)
    elevation(m, m.wall((48.25, -25.9), (48.25, -10.05)), 1)
    for a, b, n, i in (((31.5, 16.7), (43.9, 16.7), 3, 2), ((48.25, -10.05), (31.5, -10.05), 4, 6)):
        w = m.wall(a, b)
        for z in (7.1, 11.4):
            band(m, w, z)
        for j in range(n):
            twin(m, w, w.length*(j+.5)/n, 5., 2.5, 5.7, i+j*4, False)
        cornice(m, w, 13.5)
    # Cross-wing gables, one storey higher.
    for a, b, i in (((7.75, 27.5), (-8.15, 27.5), 3), ((-8.15, -26.3), (7.75, -26.3), 8)):
        w = m.wall(a, b)
        rustic(m, w)
        for z in (8.75, 11.95):
            band(m, w, z)
        for j in range(4):
            s = w.length*(j+.5)/4
            if not (i == 8 and j in (1, 2)):
                twin(m, w, s, 4.45, 2.6, 3.85, i+j*4)
            for d in (-.6, .6):
                w.panel(s+d, 9.7, .82, 1.4, pane(i+j*3+(d > 0)), .08)
            pair(m, w, s, 12.6, i+j*4+2, 2.6, 2.2)
        cornice(m, w, 17.15, False)
    # Paired south doors in a limestone surround.
    w = m.wall((-8.15, -26.3), (7.75, -26.3))
    c = w.length/2
    w.box(c, SOIL, 6.6, .5, 6.5-SOIL, STONE, .25, top=TRIM)
    for k in (-1, 1):
        w.arch(c+k*1.45, .75, 2.5, 4.3, TRIM, .54, 8 if m.detail else 4)
        w.panel(c+k*1.45, .75, 1.9, 2.8, "704a34", .58)
        if m.detail:
            for d in (-.45, .45):
                w.panel(c+k*1.45+d, 1.7, .5, 1.5, DARK, .62)
            m.column(*w.xy(c+k*2.98, .56), .7, .2, 4.2, TRIM, 8)
    w.box(c, SOIL, 7.2, 1.6, .72-SOIL, TRIM, .8)
    m.light(*w.xy(c, 1.4), 4.8, 6, "ffbd78", False)
    # Upper walls where the high block rises above the wings.
    for a, b in (((-8.15, 27.5), (-8.15, 17.7)), ((7.75, 17.7), (7.75, 27.5)),
                 ((-8.15, -15.9), (-8.15, -26.3)), ((7.75, -26.3), (7.75, -15.9)),
                 ((-13.35, -15.9), (-8.15, -15.9)), ((-8.15, 17.7), (-13.35, 17.7))):
        w = m.wall(a, b)
        band(m, w, 15.35, .2)
        band(m, w, 16.65, .5)
    # Stack tower over the court, with slim paired slots.
    w = m.wall((31.5, -10.05), (31.5, 12.05))
    for j in range(6):
        s = w.length*(j+.5)/6
        w.arch(s, 2.2, 2.3, 11.6, TRIM, .05, 8 if m.detail else 4)
        for k in (-1, 1):
            w.panel(s+k*.52, 2.4, .74, 9.9, DARK, .09)
            for f in range(4):
                if (j*5+f*3+k) % 7 == 0:
                    w.panel(s+k*.52, 3.+f*2.4, .74, 1.4, window("8a7350"), .12)
        if m.detail:
            for f in range(4):
                w.panel(s, 4.6+f*2.4, 1.9, .24, TRIM, .14)
    for a, b in (((31.5, -10.05), (31.5, 12.05)), ((10.1, -10.7), (31.5, -10.7)), ((31.5, 12.1), (10.1, 12.1))):
        band(m, m.wall(a, b), 15.9, .5)
        band(m, m.wall(a, b), 14.6, .18)

    # Stair heads and roof plant recorded by the lidar.
    block(m, -10.6, 18., -8.15, 22.4, 12.5, 16., RED, PALE)
    block(m, -10.7, -21.6, -8.15, -15.9, 12.5, 15.6, RED, PALE)
    block(m, 20.3, -.7, 25.9, 3.3, 15.7, 19.32, "c9c3b5", "d9d5ca")
    block(m, 8., -4.8, 11.8, -.7, 15.7, 19.15, "c9c3b5", "d9d5ca")
    block(m, -3.5, -19., -.6, -15.6, 16.3, 18.6, "c9c3b5", "d9d5ca")
    block(m, -17.9, -25., -11.4, -22., 12.5, 13.95, metal("a5a9a7"))
    block(m, -17.9, -22., -11.4, -16.9, 12.5, 14.5, metal("b4b7b4"))
    if m.detail:
        for x in (-16.6, -14.6, -12.6):
            m.column(x, -19.4, 14.5, .72, .3, metal("6d7472"), 10)
        # Looped ducts on the north-west roof.
        for x0, y0, x1, y1 in ((-24., 19.6, -16., 20.3), (-16.7, 20.3, -16., 24.), (-20.4, 20.3, -19.7, 24.),
                               (-24., 23.3, -20.4, 24.)):
            block(m, x0, y0, x1, y1, 12.9, 13.95, metal("bec2bf"))
        for x, y in ((14., 19.), (24., 22.), (18.5, 15.), (36., 21.5)):
            m.box(x, y, 12.5, 1.1, 1.1, .6, metal("aeb2af"), bottom=False)
