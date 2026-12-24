"""One Dupont Circle: a finned glass office wedge with two concave ends,
joined by a single-storey bank to a tile-roofed limestone corner building."""
from math import hypot
from art import (along, edges, rectangle, ashlar, clay, glass, metal, warm, window)

PLACE = dict(
    name='One Dupont Circle',
    at=[-77.0444954, 38.9091767],
    angle=0,
    group='building',
    detail=62,
    # Survey footprint, drawn in slightly. It holds one generated building.
    replace=[[(-19,-47),(-9.5,-50),(29,1),(21,20),(15.5,39),(-19.5,39)]],
    view=[3, 0, 13, 18.35, 57, 236],
)

marble = ashlar("ded9cd")
fin = "bdb8ac"
coping = "e6e2d8"
concrete = "cfc6b5"
gravel = "b3a48b"
vision = glass("34506f")
spandrel = glass("202c3d")
shop = glass("303a40")
black = metal("272a2d")
limestone = ashlar("cfc3ad")
trim = "e2d8c4"
tile = clay("a4553f")
dark = glass("3b454b")
steel = metal("a7afb1")
rooms = [warm("5a5b5c"), window("4f5f74"), warm("4d5560")]

ROOF, FIRST, BAND = 27.9, 6.6, 4.75
FLOORS = 7
STOREY = (27.3-FIRST)/FLOORS


def arc(a, b, sag, n):
    """Points from a to b along a shallow curve bowed to the left by sag."""
    dx, dy = b[0]-a[0], b[1]-a[1]
    d = hypot(dx, dy)
    return [(a[0]+dx*t-dy/d*4*sag*t*(1-t), a[1]+dy*t+dx/d*4*sag*t*(1-t))
            for t in (i/n for i in range(n+1))]


def offset(ring, d):
    """Mitred parallel of a counterclockwise ring. Positive grows it."""
    out = []
    for i, (x, y) in enumerate(ring):
        p, q = ring[i-1], ring[(i+1) % len(ring)]
        a, b = hypot(x-p[0], y-p[1]), hypot(q[0]-x, q[1]-y)
        u, v = ((y-p[1])/a, (p[0]-x)/a), ((q[1]-y)/b, (x-q[0])/b)
        k = d/(1+u[0]*v[0]+u[1]*v[1])
        out.append((x+k*(u[0]+v[0]), y+k*(u[1]+v[1])))
    return out


def rim(m, ring, z, top, roof, out, inside, tint):
    """A continuous coping, open underneath, around a flat roof."""
    a, b = offset(ring, out), offset(ring, -inside)
    m.sides(a, z, a, top, tint)
    for (p, q), (r, s) in zip(edges(a), edges(b)):
        m.quad((*p, top), (*q, top), (*s, top), (*r, top), tint)
        m.quad((*s, roof), (*r, roof), (*r, top), (*s, top), tint)


def blade(w, s, z, top, width, depth, tint):
    """A projecting fin. Its back is buried in the glass."""
    m = w.model
    l, r = s-width/2, s+width/2
    m.quad(w.pt(l, z, depth), w.pt(r, z, depth), w.pt(r, top, depth), w.pt(l, top, depth), tint)
    m.quad(w.pt(l, z), w.pt(l, z, depth), w.pt(l, top, depth), w.pt(l, top), tint)
    m.quad(w.pt(r, z, depth), w.pt(r, z), w.pt(r, top), w.pt(r, top, depth), tint)
    if m.detail:
        m.quad(w.pt(l, z), w.pt(r, z), w.pt(r, z, depth), w.pt(l, z, depth), tint)


SOUTH = arc((-20.12,-48.5), (-8.73,-52.38), 1.15, 8)
CIRCLE = arc((31.51,2.35), (25.36,13.2), 1.35, 8)
OFFICE = SOUTH + CIRCLE + [(-20.07,13.2)]


def offices(m):
    m.prism(OFFICE, -3, BAND, shop, cap=False)
    m.sides(OFFICE, BAND, OFFICE, FIRST, marble)
    m.prism(OFFICE, FIRST, ROOF, vision, gravel)
    rim(m, OFFICE, 27.3, 28.25, ROOF, .22, .4, coping)
    for i, w in enumerate(m.walls(OFFICE)):
        c, n = w.length/2, max(1, round(w.length/1.6))
        step = w.length/n
        curved = n == 1
        # Dark sign band without lettering, then the shopfronts and piers.
        w.panel(c, 3.95, w.length, .8, black, .09)
        if not curved:
            piers = max(2, round(w.length/6.4))
            for j in range(piers+1):
                w.box(min(max(j*w.length/piers, .5), w.length-.5), -3,
                      1.0, .28, BAND+3, marble, .12)
            if m.detail:
                w.panel(c, -.6, w.length, 1.0, black, .06)
                for j in range(piers*4):
                    if j % 4:
                        w.panel(j*w.length/piers/4, .4, .09, 3.55, black, .07)
            for j in range(piers):
                if (j*3+i) % 5 in (0, 2):
                    w.panel((j+.5)*w.length/piers, .75, w.length/piers*.42, 2.4, rooms[j % 3], .05)
        elif m.detail:
            w.panel(c, -.6, w.length, 1.0, black, .06)
            w.panel(.06, .4, .09, 3.55, steel, .07)
        if curved and i in (2, 3, 11, 14):
            w.panel(c, .75, w.length-.2, 2.4, rooms[0], .05)
        for f in range(FLOORS):
            z = FIRST+f*STOREY
            w.panel(c, z+1.98, w.length, STOREY-1.98, spandrel, .05)
            if m.detail:
                w.panel(c, z+1.93, w.length, .09, black, .08)
                w.panel(c, z, w.length, .09, black, .08)
            for j in range(n):
                # Offices light in short groups, different on each floor.
                k = (((j+i*3)//2)*7+f*11+i*5+(f*f*3)) % 17
                if k in (2, 7, 12) and (j+f) % 5:
                    w.panel((j+.5)*step, z+.12, step-.12, 1.78, rooms[(j//2+f) % 3], .05)
        for j in range(n):
            blade(w, j*step, 5.65, 27.75, .27, .52, fin)


def penthouse(m):
    top = 33.2
    low = arc((-13.6,-29.2), (-2,-32.5), .95, 6)
    high = arc((19.6,-3), (14,7.4), 1.1, 6)
    # The northwest corner is an open cooling-tower well behind a thin screen.
    plan = low + high + [(-5.2,7.4), (-5.2,-1.2), (-13.6,-1.2)]
    m.prism(plan, ROOF, top, concrete, gravel)
    rim(m, plan, top-.42, top+.3, top, .1, .3, coping)
    m.box(-9.4, 7.22, ROOF, 8.4, .36, top+.3-ROOF, concrete, top=coping)
    m.box(-13.42, 2.92, ROOF, .36, 8.24, top+.3-ROOF, concrete, top=coping)
    m.box(-9.9, 3.0, ROOF, 4.2, 7.4, 4.1, steel, top="7f898c")
    for y in (1.1, 4.9):
        m.column(-9.9, y, 32, 1.6, .5, "d3d8d8", 16 if m.detail else 8, cap="394347")
        if m.detail:
            for a in (0, 1.571):
                m.box(-9.9, y, 32.52, 2.9, .3, .05, steel, a+.4)
            m.column(-9.9, y, 32.5, .34, .16, steel, 8)
    if m.detail:
        for w in m.walls(plan):
            if w.length > 8.5:
                n = round(w.length/3.2)
                for j in range(1, n):
                    w.panel(j*w.length/n, ROOF, .07, top-.42-ROOF, "a59c8b", .03)
    # Roof plant. The two flues set the surveyed maximum.
    for x, y, a, b, h in ((-3.7,-11.5,1.2,3.4,1.1), (-1.6,-15,2.3,1.7,1.3),
                          (4.9,-1.1,2,1.2,.9), (-3.6,-2.2,1.2,1.4,1)):
        m.box(x, y, top, a, b, h, steel, .5 if x == -1.6 else 0)
    for x in (-6.8, -1.4):
        m.column(x, -22.5, top, .38, 1.93, "777d7d", 8 if m.detail else 5)
    if m.detail:
        for x, y in ((-11.8,-5.5), (-11.6,-8), (1.1,4.6), (2.6,3.4), (-.6,2.2), (7.1,5), (13.6,-3.1)):
            m.column(x, y, top, .24, .7, steel, 6)
        for dx in (-1.1, 1.1):
            for dy in (-1.1, 1.1):
                m.box(-10+dx, -34.5+dy, ROOF, 1.3, 1.3, .32, "555b5c", .45)


def bank(m):
    """Low infill between the two buildings, with a recessed shopfront."""
    plan = [(-12,13.2), (25.0,13.2), (22.2,20.77), (-12,20.77)]
    m.sides(plan, -3, plan, 4.57, "aaa69d")
    m.cap(plan, 4.57, "6b6d6c")
    w = m.walls(plan)[1]
    w.panel(w.length/2, .3, w.length-1.1, 2.75, shop, .06)
    w.panel(w.length*.5, 3.05, w.length-1.1, .64, metal("a83a32"), .09)
    w.panel(w.length*.3, .5, 2.1, 2.3, rooms[0], .09)
    if m.detail:
        for j in range(7):
            w.panel(.6+j*(w.length-1.2)/6, .3, .09, 2.75, steel, .12)
        for x in (-6, 2, 11):
            m.box(x, 17, 4.57, 2.5, 2, 1.1, steel)


CORNER = [(-20.77,20.77), (22.46,20.77), (17.4,35.6), (16.47,40.32), (-20.75,40.1)]


def corner(m):
    """Two tall limestone storeys, shops below and arched windows above."""
    eaves, flat, ridge = 9.5, 9.4, 11.1
    m.prism(CORNER, -3, eaves, limestone, cap=False)
    m.cap(CORNER, flat, "d9d9d3")
    m.cap([(3.5,21.1), (19.2,21.1), (14.8,33.6), (3.5,33.6)], flat+.06, "4c5051")
    # Tile slopes rise from bracketed eaves on the three street sides.
    outer = [(23.35,20.77), (18.2,35.8), (17.15,41.05), (-21.5,40.85), (-21.5,30.5)]
    inner = [(19.6,20.77), (14.8,34.9), (14.4,37.1), (-17.6,36.95), (-17.6,30.5)]
    for (a, b), (c, d) in zip(zip(outer, outer[1:]), zip(inner, inner[1:])):
        m.quad((*a, eaves), (*b, eaves), (*d, ridge), (*c, ridge), tile)
        m.quad((*d, flat), (*c, flat), (*c, ridge), (*d, ridge), "9b8f7f")
        m.quad((*b, eaves-.02), (*a, eaves-.02), (*c, eaves-.02), (*d, eaves-.02), "5b4a3c")
        m.quad((*a, eaves-.28), (*b, eaves-.28), (*b, eaves), (*a, eaves), "5b4a3c")
    for a, c, turn in ((outer[0], inner[0], 1), (outer[-1], inner[-1], -1)):
        face = [(*a, eaves), (*c, ridge), (*c, eaves)]
        m.tri(*(face[::-1] if turn < 0 else face), limestone)
    # Raised party wall toward the offices.
    m.box(.9, 20.92, flat, 43.2, .3, .9, limestone, top=trim)
    m.box(21.0, 20.92, flat, 3.2, .34, 2.0, limestone, top=trim)
    walls = m.walls(CORNER)
    for i, bays, lit in ((1, 4, 1), (2, 2, 9), (3, 9, 3), (4, 4, 2)):
        w = walls[i]
        step = w.length/bays
        w.panel(w.length/2, 3.75, w.length-.7, .85, black, .1)
        for j in range(bays):
            s = (j+.5)*step
            on = j == lit or (i == 3 and j == 7)
            w.panel(s, .55, step*.8, 3.0, rooms[1] if on or i == 2 and j == 0 else shop, .06)
            w.arch(s, 5.25, min(1.75, step*.56), 2.75, trim, .06, 8 if m.detail else 4)
            w.panel(s, 5.35, min(1.25, step*.4), 1.8, rooms[0] if on else dark, .1)
            if m.detail:
                w.panel(s, 5.2, min(2.0, step*.7), .15, trim, .13)
                w.panel(s, 6.2, min(1.25, step*.4), .07, black, .13)
                w.panel(s, 8.5, step*.56, .42, dark, .06)
                w.panel(s, .55, .09, 3.0, black, .1)
        if m.detail:
            w.panel(w.length/2, -.6, w.length, 1.1, black, .08)
            for j in range(round(w.length/.95)):
                if i == 4 and j > 9:
                    break  # the tile stops partway along 20th Street
                w.box((j+.5)*w.length/round(w.length/.95), eaves-.48, .16, .6, .2, "5b4a3c", .3)
            if i == 1:
                for s in (w.length*.2, w.length*.65):
                    a, b = s-1.8, s+1.8
                    m.quad(w.pt(a,2.9,1.2), w.pt(b,2.9,1.2), w.pt(b,3.7,.12), w.pt(a,3.7,.12), "b23a35")
                    m.quad(w.pt(b,2.88,1.2), w.pt(a,2.88,1.2), w.pt(a,3.68,.12), w.pt(b,3.68,.12), "7b2925")
    # Rooftop fans, a small skylight and the stair head.
    for x, y, a, b, h in ((-8.6,24.2,4,2.2,1.5), (-13,24.6,3,2,1.1), (-1.2,24.6,2.7,1.4,1.2),
                          (-13.6,31,1.7,2.2,1.2), (-9.5,29.6,2.5,1.7,1.3), (-1.4,30.2,2.2,2.4,1.4)):
        m.box(x, y, flat, a, b, h, glass("91a8a8") if x == -13 else steel)


def build(m):
    offices(m)
    penthouse(m)
    bank(m)
    corner(m)
    # Surveyed canopy at the New Hampshire Avenue entrance.
    e = m.wall((-8.73,-52.38), (31.51,2.35))
    e.box(54.6, 3.55, 2.06, 5.4, .34, metal("4a4d4e"), 2.7)
    if m.detail:
        for j in (-1, 1):
            m.column(*e.xy(54.6+j*.8, 5), -3, .1, 6.55, black, 6)
    m.light(*e.xy(54.6, 2.8), 3.3, 5, "ffd09a")
    m.light(25.6, 17.6, 3.0, 5, "ffc890")
