"""175 Federal Street, the former Fiduciary Trust Building (1977).

A six-sided office block carried on a much narrower street-level base.
Outline, parapet, roof deck and penthouse follow the Boston survey and the
2021 USGS laser returns. The base under the overhang is hidden from both, so
its plan and height are estimates made from public photographs.
"""
from math import hypot
from art import glass, metal, warm

HEX = [(-25.61, -4.69), (7.59, -22.97), (27.07, -8.69),
       (25.19, 3.59), (-6.09, 20.47), (-27.53, 7.47)]
PLACE = dict(name="175 Federal Street", at=[-71.0563295, 42.353294], angle=0,
             group="tower", view=[0, -1, 31, 18.55, 50, 30], detail=54,
             replace=[HEX])

# Heights above the surrounding pavement.
SOFFIT, DECK, PARAPET = 16.9, 65.96, 66.8
HEAD, PITCH, RIBBON = 65.8, 3.72, 1.75      # twelve ribbon floors
PUNCH, PUNCH_H = 19.6, 1.56                # small openings below them
BASE_TOP, CORE_TOP = 8.1, SOFFIT + .1
MODULE = 1.55

STONE = "958b80"
STONE2 = "80776d"
EDGE = "968c81"
SOFT = "403c39"
PANE = glass("4d4843")
SHOP = glass("56524d")
ROOM = warm("4a4744")
TRACK = metal("4b4947")
ROOF = "a9a59b"
WHITE = "dcdad2"
GRILLE = metal("55534f")


def inset(ring, d):
    """Offset a convex counterclockwise ring. Positive goes inwards."""
    out = []
    n = len(ring)
    for i in range(n):
        lines = []
        for a, b in ((ring[i-1], ring[i]), (ring[i], ring[(i+1) % n])):
            dx, dy = b[0]-a[0], b[1]-a[1]
            k = hypot(dx, dy)
            nx, ny = -dy/k, dx/k
            lines.append((nx, ny, nx*a[0]+ny*a[1]+d))
        (a, b, e), (c, f, g) = lines
        det = a*f-b*c
        out.append(((e*f-b*g)/det, (a*g-e*c)/det))
    return out


def occupied(face, floor, bay):
    """The same scattered rooms at both detail levels."""
    return (face*37+floor*23+bay*bay*11+bay*floor*7) % 17 in (2, 9)


def ring_cap(m, outer, inner, z, paint):
    m.cap(outer, z, paint, [inner[::-1]])


def band(m, z, top):
    """One concrete spandrel, standing proud of the glass line."""
    m.prism(HEX, z, top, STONE, cap=False)
    if m.detail:
        ring_cap(m, HEX, GLAZE, top, EDGE)


GLAZE = inset(HEX, .34)


def tower(m):
    # A downward face for the broad, dark underside.
    lower = [(x, y, SOFFIT) for x, y in HEX]
    for i in range(1, 5):
        m.tri(lower[0], lower[i+1], lower[i], SOFT)
    m.prism(GLAZE, PUNCH, HEAD+.1, PANE, cap=False)
    band(m, SOFFIT, HEAD-11*PITCH-RIBBON)
    for k in range(11):
        band(m, HEAD-(k+1)*PITCH, HEAD-k*PITCH-RIBBON)
    m.prism(HEX, HEAD, PARAPET, STONE, cap=False)

    glazing = m.walls(GLAZE)
    for f, w in enumerate(m.walls(HEX)):
        solid = .75
        clear = w.length-2*solid
        count = round(clear/MODULE)
        step = clear/count
        g = glazing[f]
        shift = (g.length-w.length)/2
        for k in range(12):
            head = HEAD-k*PITCH
            z = head-RIBBON
            for a, b in ((0, solid), (w.length-solid, w.length)):
                m.quad(w.pt(a, z), w.pt(b, z), w.pt(b, head), w.pt(a, head), STONE)
            if m.detail:
                # Returns of the corner piers.
                m.quad(w.pt(solid, z), w.pt(solid, z, -.34), w.pt(solid, head, -.34),
                       w.pt(solid, head), STONE2)
                e = w.length-solid
                m.quad(w.pt(e, z, -.34), w.pt(e, z), w.pt(e, head), w.pt(e, head, -.34), STONE2)
            for j in range(count):
                s = shift+solid+(j+.5)*step
                if occupied(f, k, j):
                    g.panel(s, z+.05, step-.16, RIBBON-.1, ROOM, .05)
                if m.detail and j:
                    g.panel(s-step/2, z, .085, RIBBON, TRACK, .1)
        # Small windows on the same module, centred between the precast joints.
        n = count-count % 2
        centre = w.length/2
        for j in range(n):
            s = centre+(j+.5-n/2)*MODULE
            louvre = f == 5 and j in (0, 4)
            paint = GRILLE if louvre else ROOM if occupied(f, 12, j) else PANE
            w.panel(s, PUNCH, .8, PUNCH_H, paint, .05)
            if m.detail:
                w.box(s, PUNCH-.09, .92, .14, .09, STONE2, .06)
        # Slender full-height tracks at every fourth module.
        for j in range(2, n//2, 4):
            for s in (centre-j*MODULE, centre+j*MODULE):
                if m.detail:
                    w.box(s, SOFFIT+.5, .13, .16, PARAPET-SOFFIT-.5, TRACK, .07)
                else:
                    w.panel(s, SOFFIT+.5, .13, PARAPET-SOFFIT-.5, TRACK, .08)


def crown(m):
    inner = inset(HEX, .45)
    ring_cap(m, HEX, inner, PARAPET, EDGE)
    m.sides(inner[::-1], DECK, inner[::-1], PARAPET, EDGE)
    # Penthouse. The south-east half is roofed and the other half is an open
    # equipment well.
    e, s, w, n = (16.0, -3.55), (7.35, -9.85), (-14.5, 2.2), (-4.75, 8.45)
    a, b = (-3.05, -4.0), (4.6, 3.05)
    top = 72.55
    m.cap(inner, DECK, ROOF, [[a, w, n, b]])
    m.prism([s, e, b, a], DECK, top, WHITE)
    well = [w, a, b, n]
    lip = inset(well, .4)
    for p, q in ((n, w), (w, a), (b, n)):
        m.quad((*p, DECK), (*q, DECK), (*q, top), (*p, top), "8d8981")
    ring_cap(m, well, lip, top, EDGE)
    m.sides(lip[::-1], 65.8, lip[::-1], top, "77736c")
    m.cap(lip, 65.8, "6d6a65")
    # Paired-fan cooling unit, at the surveyed quadrilateral.
    unit = [(-2.89, -2.05), (1.31, .95), (-1.25, 4.51), (-5.45, 1.51)]
    m.prism(unit, 65.8, 74.1, "a4a7a5")
    for t in (.27, .73):
        x = (unit[0][0]+unit[3][0])/2+(unit[1][0]-unit[0][0])*t
        y = (unit[0][1]+unit[3][1])/2+(unit[1][1]-unit[0][1])*t
        m.column(x, y, 74.1, 1.05, .4, "c1c3bf", 14 if m.detail else 8, cap="4a4d4e")
        if m.detail:
            m.box(x, y, 74.5, 1.9, .13, .07, "8c908f", .62)
            m.box(x, y, 74.5, .13, 1.9, .07, "8c908f", .62)
    # Lower machinery shelf in the west end of the well.
    shelf = [(-13.1, 2.25), (-7.9, -.65), (-5.9, 3.4), (-6.2, 6.6)]
    m.prism(shelf, 65.8, 68.95, "8a8984")
    # Low work platform east of the penthouse.
    pad = [(12.7, -10.1), (14.2, -10.5), (20.4, -5.8), (19.6, -2.2),
           (18.6, .7), (15.6, 2.2), (16.8, -3.6)]
    m.prism(pad, DECK, DECK+.3, "88898a")
    if m.detail:
        path = [(*p, DECK+1.2) for p in pad]
        m.rail(path, .04, TRACK, 3, True)
        for x, y in pad:
            m.beam((x, y, DECK+.3), (x, y, DECK+1.2), .04, TRACK, 3)
        walk = [(12.0, 1.0), (-4.7, 9.75), (-15.9, 2.55)]
        m.rail([(*p, DECK+1.2) for p in walk], .04, TRACK, 3)
        for p, q in zip(walk, walk[1:]):
            n = 5
            for i in range(n):
                x, y = (p[k]+(q[k]-p[k])*i/n for k in (0, 1))
                m.beam((x, y, DECK), (x, y, DECK+1.2), .04, TRACK, 3)


# Estimated plan beneath the overhang. West corner first, counterclockwise.
FOOT = [(-20.7, -4.4), (7.1, -19.7), (23.4, -7.6), (21.9, 2.2), (-3.9, 16.1), (-10.6, 11.2)]
CORE = [(-17.5, .55), (6.4, -12.6), (16.6, -4.9), (15.8, 1.5), (-5.3, 12.9), (-10.6, 11.2)]


def shopfront(m, w, a, b, seed, door=None):
    """A wide opening in the dark frame, with a transom row."""
    s, width = (a+b)/2, b-a
    w.panel(s, .35, width, 5.75, SHOP, .05)
    n = max(2, round(width/1.6))
    for j in range(n):
        x = a+(j+.5)*width/n
        if (j*3+seed) % 5 < 2:
            w.panel(x, 4.35, width/n-.14, 1.6, ROOM, .09)
        if (j+seed) % 4 == 1:
            w.panel(x, .55, width/n-.14, 3.5, ROOM, .09)
    if m.detail:
        w.box(s, 4.1, width, .16, .16, TRACK, .1)
        w.box(s, 6.1, width+.2, .3, .16, EDGE, .1)
        for j in range(n+1):
            w.box(a+j*width/n, .35, .09, .14, 5.75, TRACK, .1)
    if door is not None:
        m.column(*w.xy(door, -.75), .1, 1.25, 3.1, glass("30383d"), 14 if m.detail else 8, cap=TRACK)


def base(m):
    m.prism(FOOT, -1.2, BASE_TOP, STONE, cap="77726a")
    m.prism(CORE, BASE_TOP-.1, CORE_TOP, STONE, cap=False)
    summer, purchase, end, federal, high, west = m.walls(FOOT)
    # Summer Street, two broad banking-hall openings beside solid piers.
    shopfront(m, summer, 3.2, 13.4, 1, 10.9)
    shopfront(m, summer, 15.0, 27.8, 3)
    # Towards the junction there is one opening and a pair of tall louvres.
    shopfront(m, west, west.length-7.8, west.length-3.0, 2)
    west.panel(6.2, .9, .8, 5.0, GRILLE, .06)
    core = m.wall(CORE[5], CORE[0])
    core.panel(core.length-.9, BASE_TOP+.3, .8, 7.7, GRILLE, .06)
    # Plainer estimated openings on the less documented sides.
    shopfront(m, purchase, 3.0, 9.4, 0)
    shopfront(m, purchase, 11.2, 17.6, 4)
    shopfront(m, federal, 17.6, 25.2, 2)
    federal.panel(7.4, .1, 7.2, 4.5, GRILLE, .06)
    if m.detail:
        for i in range(1, 9):
            federal.box(7.4, .1+i*.5, 7.2, .05, .05, STONE2, .09)
        for wall in (summer, west, purchase, end, federal, high):
            wall.box(wall.length/2, BASE_TOP, wall.length, .3, .22, EDGE, -.15)
        # Precast joints and small downlights under the overhang.
        for wall in (summer, purchase):
            for s in (2.2, wall.length-2.2):
                wall.panel(s, 0, .06, BASE_TOP, STONE2, .03)
    for wall, s in ((summer, 8.3), (summer, 21.4), (purchase, 12), (west, 11)):
        m.light(*wall.xy(s, 1.6), 5.4, 5.5, "e8aa67")


def build(m):
    tower(m)
    crown(m)
    base(m)
