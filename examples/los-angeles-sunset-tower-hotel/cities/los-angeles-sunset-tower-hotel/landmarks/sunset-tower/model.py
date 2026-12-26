"""Sunset Tower Hotel, 8358 Sunset Boulevard. Sunset is on the negative Y side."""
from math import cos, pi, sin

from art import brass, edges, glass, leaf, metal, pavers, rectangle, warm, washed

PLACE = dict(
    name="Sunset Tower Hotel", at=[-118.37204642, 34.09512758], angle=213,
    group="attraction", view=[0, 0, 23, 18.8, 60, 118], detail=60,
    replace=[[[-7.6, -16.4], [7.6, -16.4], [7.6, -11.4], [8.9, -8.6], [8.9, -4.7], [10.1, -4.7],
              [10.1, 4.7], [8.9, 4.7], [8.9, 22.6], [-8.9, 22.6], [-8.9, 4.7], [-10.3, 4.7],
              [-10.3, -4.7], [-8.9, -4.7], [-8.9, -8.6], [-7.6, -11.4]]],
    lot=dict(ground=[[-11.4, -16.9], [9.2, -16.9], [9.2, -5.2], [10.7, -5.2], [10.7, 8],
                     [9.6, 8], [9.6, 29.2], [-11.4, 29.2]], surface="plaza"),
)

WALL = "ebe5d9"
PIER = "f5f0e5"
RELIEF = "d8cfbf"
SHADE = "b9b0a2"
ROOF = "d9d6ce"
PANE = glass("3d4c57")
SPANDREL = metal("2f3a44")
FAR_SPANDREL = metal("7d8386")
CHEVRON = washed("e9e6dc")
FRAME = metal("b8bab6")
SLAB = metal("352a27")
CAP = metal("2b2a2b")
BRONZE = brass("8c7149")
ROOMS = (warm("9a8468"), warm("8b7860"), warm("a68c6b"))

FLOOR = 2.78
SILL = 9.35      # first full floor above the entrance frieze
MAIN = 35.05     # survey parapet of the main shaft


def rounded(hx, hy, r, n=6):
    """Counterclockwise plan with each corner turned in n flat facets."""
    ring = []
    for q, (sx, sy) in enumerate(((1, -1), (1, 1), (-1, 1), (-1, -1))):
        for i in range(n+1):
            a = (q-1+i/n)*pi/2
            ring.append((sx*(hx-r)+r*cos(a), sy*(hy-r)+r*sin(a)))
    return ring


def bay(m, face, s, floors, width, key, out=.06, base=SILL):
    """A tall window strip. Chevron spandrels separate the same rooms at both scales."""
    lo, hi = floors
    if hi <= lo:
        return
    face.panel(s, base+lo*FLOOR, width, (hi-lo)*FLOOR-.3, PANE, out)
    for f in range(lo, hi):
        z = base+f*FLOOR
        pick = (key*7+(f+4)*11+key*(f+4)*3) % 29
        if pick < 5:
            face.panel(s, z+.05, width*.94, 1.66, ROOMS[pick % 3], out+.05)
        if f == hi-1:
            continue
        face.panel(s, z+1.76, width, .98, SPANDREL if m.detail else FAR_SPANDREL, out+.05)
        if m.detail:
            for d in (.1, .52):
                mid = z+1.76+d
                for side in (-1, 1):
                    a, b = (face.pt(s, mid+.24, out+.09), face.pt(s+side*width/2, mid, out+.09))
                    if side < 0:
                        a, b = b, a
                    m.quad(a, b, (*b[:2], b[2]+.19), (*a[:2], a[2]+.19), CHEVRON)
    if m.detail:
        face.panel(s, base+lo*FLOOR, .07, (hi-lo)*FLOOR-.3, FRAME, out+.11)


def frieze(m, face, z, h, a, b, out=.12, step=1.05):
    """Plain fluted relief. The figurative plaster work is deliberately left out."""
    face.box((a+b)/2, z, b-a, .3, h, RELIEF, out-.1)
    if m.detail:
        n = max(1, round((b-a)/step))
        w = (b-a)/n
        for i in range(n):
            s = a+(i+.5)*w
            face.panel(s, z+.28, w*.62, h-.56, PIER, out+.12)
            face.panel(s, z+.5, w*.24, h-1, SHADE, out+.17)
            face.box(s, z+h, w*.6, .3, .2, PIER, out-.1)


def stack(m, x, y, z=30.75, top=35.55):
    """Dark half-round slabs over the window strips, standing above the parapet."""
    if not m.detail:
        m.column(x, y, z, .42, top-z, SLAB, 6)
        return
    m.column(x, y, z, .3, top-z, CAP, 8, cap=False)
    n = 11
    pitch = (top-z)/n
    for i in range(n):
        m.column(x, y, z+i*pitch, .47, pitch*.62, SLAB, 10)


def parapet(m, ring, inner, z, top, tint):
    m.sides(ring, z, ring, top, tint)
    for a, b, c, d in [(p[0], p[1], q[1], q[0]) for p, q in zip(edges(ring), edges(inner))]:
        m.quad((*a, top), (*b, top), (*c, top), (*d, top), tint)
        m.quad((*c, z), (*d, z), (*d, top), (*c, top), tint)


def shaft(m):
    ring = rounded(8.78, 11.35, 2.75)
    m.prism(ring, -.4, 33.75, WALL, ROOF)
    parapet(m, ring, rounded(8.4, 10.97, 2.37), 33.75, MAIN, PIER)
    for i, face in enumerate(m.walls(ring)):
        q, facet = divmod(i, 7)
        if facet < 6:   # glazed polygon at each corner, blank frieze panels above
            bay(m, face, face.length/2, (-3, 8), face.length*.86, q*6+facet)
            if m.detail:
                face.panel(face.length/2, 32.1, face.length*.8, 2.6, RELIEF, .05)
            continue
        c = face.length/2
        if q in (0, 2):  # long side walls
            frieze(m, face, 31.7, 3.35, .15, c-4.45)
            frieze(m, face, 31.7, 3.35, c+4.45, face.length-.15)
            for j, t in enumerate((-3.45, -1.15, 1.15, 3.45)):
                bay(m, face, c+t, (6, 8), .8, 31+q*5+j)
                stack(m, *face.xy(c+t, .12))
            for j, t in enumerate((-6.2, 6.2)):
                bay(m, face, c+t, (-3, 8), .72, 43+q*5+j)
            for t in (-2.3, 0, 2.3):
                face.box(c+t, 26.4, .7, .3, 8.9, PIER, 0)
        else:            # above the stepped bays on the street and rear
            frieze(m, face, 31.7, 3.35, .15, c-3.35)
            frieze(m, face, 31.7, 3.35, c+3.35, face.length-.15)
            for j, t in enumerate((-2.35, 0, 2.35)):
                bay(m, face, c+t, (7, 8), .8, 61+q*5+j)
                stack(m, *face.xy(c+t, .12))
            for t in (-1.18, 1.18):
                face.box(c+t, 28, .7, .3, 7.35, PIER, 0)


def stepped_bay(m, side):
    """Seven storeys toward Sunset or the rear terrace, below an open roof deck."""
    depth = 14.25 if side < 0 else 14.45
    y = side*(depth+11)/2
    ring = rectangle(0, y, 12.8, depth-11)
    m.prism(ring, -.4, 26.75, WALL, ROOF)
    parapet(m, ring, rectangle(0, y, 12.1, depth-11.7), 26.75, 27.9, PIER)
    m.box(0, side*12, 26.75, 2.7, 1.5, 3.2, WALL, top=ROOF, bottom=False)
    for j, face in enumerate(m.walls(ring)):
        c = face.length/2
        front = (j == 0) if side < 0 else (j == 2)
        if front:
            frieze(m, face, 25.7, 2.2, .1, face.length-.1, step=.98)
            for k, t in enumerate((-5.05, -2.45, 2.45, 5.05)):
                bay(m, face, c+t, (0, 6), .98, 73+k+side*3)
                bay(m, face, c+t, (-1, 0), .98, 81+k+side*3)
            for t in (-3.75, -1.2, 1.2, 3.75):
                face.box(c+t, .1, .62, .32, 25.6, PIER, 0)
            for f in range(6):  # recessed fire escape
                face.panel(c, SILL+f*FLOOR, 1.05, 1.85, CAP, .06)
                if m.detail:
                    for r in range(4):
                        face.panel(c, SILL+.12+f*FLOOR+r*.25, 1.05, .06, FRAME, .11)
            frieze(m, face, 6.95 if side < 0 else 5.7, 1.75, c-3.9, c+3.9, .5, .97)
        elif (j in (1, 3)):
            frieze(m, face, 25.7, 2.2, .1, face.length-.1, step=.98)
            bay(m, face, c, (-1, 6), .7, 91+j+side*2)


def side_bays(m, side):
    x = side*8.95
    m.box(x, 0, -.4, .75, 9.4, 26.3, WALL, top=PIER, bottom=False)
    m.box(side*9.45, 0, -.4, 1.35, 9.2, 7.85, WALL, top=ROOF, bottom=False)
    upper = m.wall((side*9.325, -4.7*side), (side*9.325, 4.7*side))
    lower = m.wall((side*10.125, -4.6*side), (side*10.125, 4.6*side))
    frieze(m, upper, 23.75, 2.15, .1, 9.3)
    frieze(m, lower, 5.55, 1.9, .1, 9.1)
    for j, t in enumerate((-3.45, -1.15, 1.15, 3.45)):
        bay(m, upper, 4.7+t, (0, 5), .92, 103+j+side*5)
        bay(m, lower, 4.6+t, (-3, -1), .92, 117+j+side*5, base=SILL-.35)
    for t in (-2.3, 0, 2.3):
        upper.box(4.7+t, 7.45, .62, .24, 16.3, PIER, 0)


def penthouse(m):
    def plan(hx, hy, k):
        return [(hx-k, -hy), (hx, k-hy), (hx, hy-k), (hx-k, hy),
                (k-hx, hy), (-hx, hy-k), (-hx, k-hy), (k-hx, -hy)]
    ring = plan(6.55, 8.8, 1.5)
    m.prism(ring, 33.75, 38.05, WALL, ROOF)
    parapet(m, ring, plan(6.2, 8.45, 1.35), 38.05, 38.75, PIER)
    for i, face in enumerate(m.walls(ring)):
        c = face.length/2
        if face.length < 3:  # chamfered corners
            face.panel(c, 35.1, 1.5, 1.75, PANE, .05)
            if (i*5) % 3 == 0:
                face.panel(c, 35.15, 1.42, 1.65, ROOMS[i % 3], .1)
            continue
        n = 3 if face.length < 11 else 4
        for j in range(n):
            t = c+(j-(n-1)/2)*1.7
            face.panel(t, 34.9, .92, 2.1, ROOMS[j % 3] if (i+j*3) % 7 == 2 else PANE, .06)
            face.box(t, 37.1, 1.35, .24, 1.75, RELIEF, .02)
            m.tri(face.pt(t-.68, 38.85, .14), face.pt(t+.68, 38.85, .14), face.pt(t, 39.35, .14), PIER)
            m.tri(face.pt(t+.68, 38.85, -.1), face.pt(t-.68, 38.85, -.1), face.pt(t, 39.35, -.1), PIER)
            if m.detail:
                face.panel(t, 37.35, .5, 1.3, SHADE, .19)
        for t in (c-(n/2)*1.7, c+(n/2)*1.7):
            face.box(t, 33.8, .5, .28, 5.05, PIER, .02)


def crown(m):
    m.box(0, 0, 38.05, 7.35, 5.8, 3, WALL, top=ROOF, bottom=False)
    # Stepped corners give the small tower its vertical profile.
    for w, d in ((5.5, 6.7), (4.2, 7.7), (2.6, 8.4)):
        m.box(0, 0, 38.05, w, d, 6.2, WALL, top=ROOF, bottom=False)
    m.box(0, 0, 44.25, 5.3, 6.5, .35, RELIEF, bottom=False)
    for side in (-1, 1):
        face = m.wall((-1.3*-side, 4.2*side), (1.3*-side, 4.2*side))
        face.panel(1.3, 39.2, .8, 4.6, CAP, .05)
        face = m.wall((2.75*side, -3.35*side), (2.75*side, 3.35*side))
        face.panel(3.35, 41.35, .75, 2.4, CAP, .05)
        face = m.wall((3.675*side, -2.9*side), (3.675*side, 2.9*side))
        face.panel(2.9, 39, 1.2, 1.4, ROOMS[0] if side > 0 else PANE, .05)
        if m.detail:
            for t in (1.3, 4.5):
                face.panel(t, 38.2, .3, 2.7, PIER, .05)
    # Dark cap with two inverted, flaring tiers. Survey maximum 46.97 m.
    def tier(z, top, a, b):
        m.prism(rectangle(0, 0, a, a*1.32), z, top, CAP, roof=rectangle(0, 0, b, b*1.32))
    tier(44.6, 45.65, 2.15, 2.4)
    tier(45.65, 46.25, 2.4, 3.0)
    tier(46.25, 46.95, 2.5, 3.1)


def entrance(m):
    m.box(0, -15.3, -.4, 15.1, 2.2, 5.9, WALL, top=ROOF, bottom=False)
    face = m.wall((-7.55, -16.4), (7.55, -16.4))
    face.panel(7.55, .08, 5.9, 2.75, BRONZE, .05)
    for i in range(5):
        face.panel(5.23+i*1.16, .14, 1.0, 2.5, ROOMS[i % 3] if i in (1, 2, 3) else PANE, .1)
    face.box(7.55, 3.45, 6.3, .24, 1.65, RELIEF, .02)   # blank panel
    if m.detail:
        for i in range(7):
            face.panel(4.85+i*.9, 3.65, .5, 1.25, PIER, .18)
        for s in (1.7, 13.4):
            face.panel(s, 1.9, 1.5, 1.7, RELIEF, .05)   # blank sign panels
    # Thin canopy over the arrival court
    m.box(.1, -18.55, 2.78, 7.2, 4.3, .32, PIER, top=ROOF)
    for x in (-3, 3.2):  # hangers keep the arrival drive clear
        m.beam((x, -19.6, 3.08), (x, -16.4, 5.1), .06, BRONZE, 4)
    if m.detail:
        m.box(.1, -18.55, 2.74, 6.2, 3.3, .03, warm("ffe0a8"))
    m.light(.1, -18.5, 1.6, 4.5, "c98f50")
    for x in (-6.9, 6.9):
        m.light(x, -17, .6, 4, "a87843")


def grounds(m):
    # Rear deck is level with Sunset. The garage down the hill is below this flat lot.
    m.box(0, 18.45, -.4, 17.2, 8.1, .46, SHADE, top=pavers("cdc4b4"), bottom=False)
    for x, y, w, d in ((0, 22.35, 17.2, .3), (-8.45, 18.5, .3, 7.5), (8.45, 18.5, .3, 7.5)):
        m.box(x, y, .06, w, d, .95, PIER, bottom=False)
    m.box(-.9, 25.7, -.2, 20.2, 5.8, 1.5, leaf("668044"), bottom=False)
    for x, y, h in ((-9.9, -15.9, 21.6), (-8.9, -13.6, 17.2)):
        m.tree(x, y, 0, h, "palm")
    m.box(-9.6, -14.6, -.1, 2.6, 4, .55, leaf("5d7a48"), bottom=False)


def build(m):
    shaft(m)
    for side in (-1, 1):
        stepped_bay(m, side)
        side_bays(m, side)
    penthouse(m)
    crown(m)
    entrance(m)
    grounds(m)
