"""St Paul's Cathedral, Ludgate Hill. +X runs along the nave from west to east.

The origin is the centre of the dome. Published overall sizes set the envelope.
Bay spacing, storey heights and roof details are original estimates.
"""
from math import cos, pi, sin, tau

from art import (ashlar, brass, circle, edges, glass, lit_stone, metal,
                 pavers, rectangle, standing_seam, warm, washed)

WEST, EAST, NAVE, FRONT = -84, 61, 18.75, 27.3
BASTION, DEEP, CROSS, ARM = 26.2, 24.5, 18.6, 37.8
APSE = [(EAST+8.8*sin(pi*i/7), -8.8*cos(pi*i/7)) for i in range(8)]
SOUTH = [(WEST, -FRONT), (-55, -FRONT), (-55, -NAVE), (-BASTION, -NAVE),
         (-BASTION, -DEEP), (-CROSS, -DEEP), (-CROSS, -ARM), (CROSS, -ARM),
         (CROSS, -DEEP), (BASTION, -DEEP), (BASTION, -NAVE), (EAST, -NAVE)]
NORTH = [(x, -y) for x, y in SOUTH[::-1]]
PORCH = [(WEST, 12), (-78, 12), (-78, -12), (WEST, -12)]
SHELL = SOUTH + APSE + NORTH + PORCH
MASK = SOUTH + APSE + NORTH + [(WEST, 18.7), (-86.7, 18.7), (-86.7, -18.7), (WEST, -18.7)]


def outset(ring, d):
    """Mitre a counterclockwise ring outward."""
    out = []
    for i, (x, y) in enumerate(ring):
        (a, b), (c, e) = ring[i-1], ring[(i+1) % len(ring)]
        ux, uy, vx, vy = x-a, y-b, c-x, e-y
        p, q = (ux*ux+uy*uy)**.5, (vx*vx+vy*vy)**.5
        n1, n2 = (uy/p, -ux/p), (vy/q, -vx/q)
        k = d/(1+n1[0]*n2[0]+n1[1]*n2[1])
        out.append((x+k*(n1[0]+n2[0]), y+k*(n1[1]+n2[1])))
    return out


PLACE = dict(name="St Paul's Cathedral", at=[-0.098305556, 51.513777778], angle=5.5,
             group="attraction", view=[-6, 0, 40, 17.35, 63, 48], detail=105,
             replace=[MASK],
             lot=dict(ground=[(-95, -19.7), (-87.7, -19.7), (-87.7, -28.6), (-53.7, -28.6), (-53.7, -20.1), (-27.5, -20.1),
                              (-27.5, -39.1), (-9, -39.1), (-9, -46.6), (9, -46.6), (9, -39.1),
                              (27.5, -39.1), (27.5, -20.1), (62.5, -20.1), (71.2, -9),
                              (71.2, 9), (62.5, 20.1), (27.5, 20.1), (27.5, 39.1), (9, 39.1),
                              (9, 46.6), (-9, 46.6), (-9, 39.1), (-27.5, 39.1), (-27.5, 20.1),
                              (-53.7, 20.1), (-53.7, 28.6), (-87.7, 28.6),
                              (-87.7, 19.7), (-95, 19.7)], surface="plaza"))

STONE = ashlar("ded7c8")
TRIM = lit_stone("ebe4d4")
BASE = ashlar("c2baaa")
SHADE = ashlar("aaa294")
DRUM = lit_stone("dcd4c4")
LEAD = standing_seam("a3adb1")
FLAT = metal("8f999d")
DOME = washed("8f9a9e")
RIB = washed("b3bbbc")
DARK = glass("38424a")
ROOM = warm("b99a6c")
GOLD = brass("dfae4b")
PAVE = pavers("cbc4b7")

LOW, MID, HIGH, TOP = 2.4, 16.3, 30.6, 32.9


def band(m, ring, z, h, d, tint, under=True):
    """A projecting course: soffit, face and weathered top."""
    out = outset(ring, d)
    m.sides(out, z, out, z+h, tint)
    if not (m.detail or z):              # the base ledge is hidden from afar
        return
    for (a, b), (c, e) in zip(edges(ring), edges(out)):
        m.quad((*c, z+h), (*e, z+h), (*b, z+h), (*a, z+h), tint)
        if under and m.detail:
            m.quad((*a, z), (*b, z), (*e, z), (*c, z), SHADE)


def pilaster(m, wall, s, z, h, w=1.15, d=.42):
    a, b = s-w/2, s+w/2
    m.quad(wall.pt(a, z, d), wall.pt(b, z, d), wall.pt(b, z+h, d), wall.pt(a, z+h, d), TRIM)
    if m.detail:
        m.quad(wall.pt(a, z), wall.pt(a, z, d), wall.pt(a, z+h, d), wall.pt(a, z+h), TRIM)
        m.quad(wall.pt(b, z, d), wall.pt(b, z), wall.pt(b, z+h), wall.pt(b, z+h, d), TRIM)
        # The leafy capital becomes one shallow darker block.
        wall.panel(s, z+h-1.25, w+.3, 1.05, SHADE, d+.1)


def pair(m, wall, s):
    if not m.detail:                     # one broad pier stands for the couple
        pilaster(m, wall, s, LOW, 25.4, 2.6)
        return
    for t in (-.95, .95):
        pilaster(m, wall, s+t, LOW+.7, 11)
        pilaster(m, wall, s+t, MID+1.1, 10.4, 1.05, .36)


def lower_window(m, wall, s, room=False):
    if m.detail:
        wall.arch(s, 5.6, 3.7, 7.1, TRIM, .1, 6)
        wall.panel(s, 4.3, 3.4, .75, SHADE, .1)
        wall.arch(s, 6, 2.6, 6.1, ROOM if room else DARK, .17, 6)
    else:
        wall.panel(s, 6, 2.6, 5.7, ROOM if room else DARK, .1)


def niche(m, wall, s, opening=False):
    """Pedimented frame on the upper screen wall, with a small light below."""
    z = MID+1.6
    if m.detail:
        wall.panel(s, z+1.7, 3.3, 6.1, TRIM, .16)
        m.tri(wall.pt(s-2.1, z+7.8, .3), wall.pt(s+2.1, z+7.8, .3), wall.pt(s, z+9.1, .3), TRIM)
        wall.panel(s, z+7.45, 4.2, .35, TRIM, .3)
        wall.panel(s, z+2.3, 1.8, 4.6, DARK if opening else SHADE, .24)
        wall.panel(s, z-.3, 1.5, 1.5, DARK, .14)
    else:
        wall.panel(s, z+2, 2.6, 5.8, DARK if opening else SHADE, .1)


def facades(m):
    body = m.walls(SHELL)
    for i, wall in enumerate(body):
        a, b = wall.a, wall.b
        # The west recess stays plain behind its columns.
        if len(SHELL)-len(PORCH) <= i < len(SHELL)-1:
            continue
        n = wall.length
        if n > 34 and abs(a[1]) == NAVE:   # choir flanks
            stops, bays = (10.2, 19.9, 29.6, 33), (5.4, 15, 24.7)
        elif abs(a[1]) == ARM and a[1] == b[1]:   # transept ends
            stops, bays = (1.8, 11.5, 25.7, 35.4), (6.7, 30.5)
            niche(m, wall, n/2, True)
        elif n > 28.5 and abs(a[1]) == FRONT:    # tower block and western chapel
            stops, bays = (1.7, 12.2, 27.3), (7, 19.8)
        elif n > 28:                     # nave aisles
            stops, bays = (9.6, 19.2), (4.8, 14.4, 24)
        elif n > 14:                     # west faces of the towers
            stops, bays = (1.7, 13.5), (7.6,)
        elif n > 12:                     # returns of the transepts
            stops, bays = (1.7, 11.6), (6.6,)
        elif n > 9:                      # choir aisle ends
            stops, bays = (1.7, 8.2), (5,)
        elif n > 7:
            stops, bays = (4,), ()
        elif abs(a[0]) == BASTION or abs(a[0]) == 55:
            stops, bays = (n-1.7,), ()
        else:                            # curved east end
            stops, bays = (), ()
            if i % 2:
                lower_window(m, wall, n/2, i == 13)
                niche(m, wall, n/2, True)
            else:
                pilaster(m, wall, n/2, LOW+.7, 11)
                pilaster(m, wall, n/2, MID+1.1, 10.4)
        if a[1] > 0:                     # mirror the north side
            stops, bays = [n-s for s in stops], [n-s for s in bays]
        for s in stops:
            pair(m, wall, s)
        for j, s in enumerate(bays):
            lower_window(m, wall, s, (i*5+j*3) % 11 < 2)
            niche(m, wall, s, abs(a[0]) == WEST or abs(b[0]) == WEST)


def balustrade(m, ring):
    inner = outset(ring, -1.1)
    m.sides(ring, HIGH, ring, TOP, STONE)
    for (a, b), (c, d) in zip(edges(ring), edges(inner)):
        m.quad((*a, TOP), (*b, TOP), (*d, TOP), (*c, TOP), TRIM)
        # Inside face, down to the leads over the aisles.
        m.quad((*d, 19.5), (*c, 19.5), (*c, TOP), (*d, TOP), SHADE)
    if m.detail:
        # Open bays read as dark slots between the pedestals.
        for wall in m.walls(ring):
            if wall.length < 5:
                continue
            k = max(2, round(wall.length/4.8))
            for i in range(k):
                wall.panel(wall.length*(i+.5)/k, HIGH+.65, wall.length/k-1.3, 1.1, SHADE, .06)


def gable(m, x, y, length, half, axis):
    """Low lead roof over the central vessel, inside the screen walls."""
    def at(u, v, z):
        return (x+u, y+v, z) if axis == 0 else (x-v, y+u, z)
    h = length/2
    for side in (-1, 1):
        lo, hi = at(-h*side, -half*side, 19.5), at(h*side, -half*side, 19.5)
        m.quad(lo, hi, (*hi[:2], 32.3), (*lo[:2], 32.3), STONE)
        m.quad((*lo[:2], 32.3), (*hi[:2], 32.3), at(h*side, 0, 36.6), at(-h*side, 0, 36.6), LEAD)
        end = [at(h*side, -half*side, z) for z in (19.5, 32.3)]
        far = [at(h*side, half*side, z) for z in (19.5, 32.3)]
        m.quad(end[0], far[0], far[1], end[1], STONE)
        m.tri(end[1], far[1], at(h*side, 0, 36.6), STONE)
        if m.detail:
            k = 3
            for i in range(k):
                u = side*length*((i+.5)/k-.5)
                p, q = at(u-side*1.6, -(half+.06)*side, 24), at(u+side*1.6, -(half+.06)*side, 24)
                m.quad(p, q, (*q[:2], 29), (*p[:2], 29), DARK)


def roofs(m):
    m.cap(outset(SHELL, -.6), 19.5, FLAT)
    gable(m, -48, 0, 58, 8.7, 0)
    gable(m, 40, 0, 43, 8.7, 0)
    for s in (-1, 1):
        gable(m, 0, s*28, 17.4, 8.7, 1)
    # Half cone over the apse.
    for (a, b), (c, d) in zip(APSE, APSE[1:]):
        m.tri((a-1, b*.88, 31.6), (c-1, d*.88, 31.6), (EAST, 0, 36.6), LEAD)
    # Four corner bastions gather the load of the dome.
    m.box(0, 0, 19.5, 2*BASTION-2.2, 2*DEEP-2.2, 11.9, STONE, top=FLAT, bottom=False)
    for x in (-1, 1):
        for y in (-1, 1):
            m.column(x*21.7, y*20.3, 31.4, 2.7, 1.9, STONE, 8 if m.detail else 6, 2.7, LEAD)


def pediment(m, place, half, rise, depth):
    """Triangular gable. place(u, out, z) maps to the building."""
    z = HIGH
    a, b, c = place(-half, .5, z), place(half, .5, z), place(0, .5, z+rise)
    A, B, C = place(-half, -depth, z), place(half, -depth, z), place(0, -depth, z+rise)
    m.tri(a, b, c, STONE)
    m.quad(b, B, C, c, LEAD)
    m.quad(A, a, c, C, LEAD)
    m.tri(B, A, C, STONE)
    for p, q in ((a, c), (c, b), (a, b)):
        m.beam(p, q, .42, TRIM, 4 if m.detail else 3)
    if m.detail:
        # Broad unlettered relief field, without the carved figures.
        m.tri(place(-half*.72, .58, z+.6), place(half*.72, .58, z+.6),
              place(0, .58, z+rise*.76), SHADE)


def figure(m, x, y, z, h=3.2):
    """Anonymous robed silhouette. It is massing, not a copy of a statue."""
    if not m.detail:
        m.column(x, y, z, .7, h*.92+.7, STONE, 3, .2, False)
        return
    m.column(x, y, z, .75, .7, TRIM, 4, cap=TRIM)
    m.column(x, y, z+.7, .62, h*.72, STONE, 5, .34)
    if m.detail:
        m.column(x, y, z+.7+h*.72, .3, h*.2, STONE, 5, .18)


def west_front(m):
    # Two orders of coupled columns in front of a deep porch.
    m.box(-85.35, 0, 14, 2.7, 37.4, 2.3, TRIM, top=PAVE)
    m.box(-85.1, 0, 28, 2.4, 24.6, 2.6, TRIM)
    m.box(-81.4, 0, 14.4, 7, 24, 1.9, STONE, top=PAVE)
    m.box(-81.4, 0, LOW-.4, 7, 24, .4, PAVE, bottom=False)
    n = 10 if m.detail else 4
    for i in (-1, 1):
        for y in (4, 9.9, 15.6):
            for t in (-.98, .98):
                m.column(-85.5, i*y+t, LOW, .68, 11.6, TRIM, n, .57, False)
                if y < 12:
                    m.column(-85.3, i*y+t, MID, .6, 11.7, TRIM, n, .5, False)
                if m.detail:
                    m.box(-85.5, i*y+t, 12.6, 1.6, 1.6, 1.4, SHADE, top=False)
                    if y < 12:
                        m.box(-85.3, i*y+t, 26.7, 1.4, 1.4, 1.3, SHADE, top=False)
    rear = m.wall((-78, 12), (-78, -12))
    for s, w, h in ((12, 4, 9.2), (5, 2.5, 6.8), (19, 2.5, 6.8)):
        rear.panel(s, LOW, w, h, washed("5c4634"), .12)
    for s in (5, 12, 19):
        rear.panel(s, MID+1.6, 2.6, 7.4, ROOM if s == 12 else DARK, .12)
    pediment(m, lambda u, out, z: (-85.8-out, -u, z), 11.8, 5.5, 10)
    figure(m, -85.6, 0, 36.1, 4.1)
    for y in (6, 11.8):
        for s in (-1, 1):
            figure(m, -85.7, s*y, HIGH+(2.7 if y == 6 else .3), 3)
    # Broad flight from the forecourt.
    k = 6 if m.detail else 3
    for i in range(k):
        x = -94+i*7/k
        m.box((x-84)/2, 0, i*LOW/k, -84-x, 37.4-i*.35, LOW/k, PAVE, bottom=False)


def west_tower(m, s):
    x, y = -76.8, s*19.6
    # Square clock stage above the main cornice.
    m.box(x, y, HIGH, 12.4, 12.4, 2.3, STONE, bottom=False)
    m.box(x, y, 32.9, 10.6, 10.6, 8.4, DRUM, bottom=False)
    m.box(x, y, 40.7, 11.7, 11.7, .9, TRIM)
    for i, face in enumerate(m.walls(rectangle(x, y, 10.6, 10.6))):
        # Dials on the south-west tower. The north-west openings stay void.
        if s < 0:
            if m.detail:
                face.clock(5.3, 37, 2.35, .16, washed("232d35"), "d9b461", 10, 9)
        if s > 0 or not m.detail:
            c = face.pt(5.3, 37, .2)
            k = 10 if m.detail else 6
            for j in range(k):
                p, q = (face.pt(5.3+2.2*cos(tau*t/k), 37+2.2*sin(tau*t/k), .2) for t in (j, j+1))
                m.tri(c, p, q, DARK)
    # Open belfry with paired columns set on the diagonals.
    m.column(x, y, 41.6, 3.1, 10.2, DARK, 8, phase=pi/8)
    for i in range(4):
        a = pi/4+i*pi/2
        ux, uy = cos(a), sin(a)
        m.box(x+4.1*ux, y+4.1*uy, 41.6, 2.3, 1.7, 10.2, DRUM, a, False, False)
        for t in (-1.55, 1.55):
            m.column(x+5.2*ux-t*uy, y+5.2*uy+t*ux, 41.6, .47, 10.2, TRIM, 6 if m.detail else 3, cap=False)
        m.box(x+5*ux, y+5*uy, 51.8, 2.7, 4.6, 1.5, TRIM, a)
        if m.detail:
            for t in (-1.5, 1.5):
                m.column(x+5.2*ux-t*uy, y+5.2*uy+t*ux, 53.3, .5, 1.9, TRIM, 5, .12)
    m.column(x, y, 51.8, 4.7, 1.5, TRIM, 8, phase=pi/8)
    # Two shrinking lantern stages, lead ogee and gilt pineapple.
    m.column(x, y, 53.3, 3.5, 3.9, DRUM, 8, 3.3, phase=pi/8)
    m.column(x, y, 57.2, 3.7, .5, TRIM, 8, phase=pi/8)
    m.column(x, y, 57.7, 2.7, 2.6, DRUM, 8, 2.5, phase=pi/8)
    if m.detail:
        for r, z, h in ((3.3, 53.8, 2.6), (2.5, 58.1, 1.7)):
            for face in m.walls(circle(x, y, r, 8, pi/8)):
                face.panel(face.length/2, z, 1.1, h, DARK, .24)
    m.lathe(x, y, [(2.9, 60.3), (2.7, 60.9), (1.6, 61.9), (1.05, 63.4), (.75, 64.7)], FLAT, 8 if m.detail else 5)
    m.lathe(x, y, [(.35, 64.7), (.85, 65.6), (.7, 66.6), (0, 67.7)], GOLD, 6 if m.detail else 4)


def transept(m, s):
    def at(u, out, z):
        return (-s*u, s*(ARM+out), z)
    pediment(m, at, 7.8, 4.2, 6)
    # Semicircular porch: steps, six columns and a shallow half dome.
    n = 10 if m.detail else 5

    def arc(r, k=n):
        return [at(r*cos(pi*i/k), r*sin(pi*i/k), 0)[:2] for i in range(k, -1, -1)]
    for i in range(4 if m.detail else 2):
        k = 4 if m.detail else 2
        m.prism(arc(8.6-i*1.7/k), i*LOW/k, (i+1)*LOW/k, PAVE)
    for i in range(6):
        a = pi*(i+.5)/6
        x, y, _ = at(5.6*cos(a), 5.6*sin(a), 0)
        m.column(x, y, LOW, .61, 11.6, TRIM, 8 if m.detail else 3, .54, False)
    m.prism(arc(6.4), 14, MID, TRIM, bottom=True)
    last = arc(6.1)
    for r, z in ((4.6, 17.5), (2.4, 18.4), (.1, 18.7)):
        ring = arc(r)
        m.sides(last, {4.6: MID, 2.4: 17.5, .1: 18.4}[r], ring, z, LEAD)
        last = ring
    wall = m.wall(at(-9, 0, 0)[:2], at(9, 0, 0)[:2])
    wall.panel(9, LOW, 3, 8.2, washed("5c4634"), .12)
    for u in (-14, -7.4, 0, 7.4, 14):
        x, y, _ = at(u, -.7, 0)
        figure(m, x, y, HIGH+4.2 if u == 0 else TOP)


def dome(m):
    n = 32
    seg = 32 if m.detail else 20
    # Stylobate, then the ring of thirty-two columns.
    m.column(0, 0, 31.4, 21.9, 2.2, STONE, seg, 21.3, False)
    m.column(0, 0, 33.6, 21.3, 9.1, DRUM, seg, cap=False)
    m.column(0, 0, 42.7, 21.7, .7, TRIM, seg, cap=PAVE)
    m.column(0, 0, 43.4, 17, 9.6, SHADE, seg, cap=False)
    for i in range(n):
        a = tau*(i+.5)/n
        c, s = cos(a), sin(a)
        m.column(20.2*c, 20.2*s, 43.4, .66, 9.6, DRUM, 8 if m.detail else 3, .58, False)
        b = tau*(i+1)/n
        c, s = cos(b), sin(b)
        if i % 4 == 1:
            # Solid bay with a niche, every fourth space.
            m.box(18.7*c, 18.7*s, 43.4, 3.1, 2.9, 9.6, DRUM, b, False, False)
            if m.detail:
                w = m.wall((20.26*c+1.4*s, 20.26*s-1.4*c), (20.26*c-1.4*s, 20.26*s+1.4*c))
                w.arch(1.4, 45, 1.6, 5.4, SHADE, .05, 5)
        else:
            w = m.wall((16.95*c+1.4*s, 16.95*s-1.4*c), (16.95*c-1.4*s, 16.95*s+1.4*c))
            w.panel(1.4, 44.8, 1.7, 6.6, ROOM if i % 7 == 2 else DARK, .1)
        if m.detail:
            c, s = cos(a), sin(a)
            m.box(20.2*c, 20.2*s, 51.9, 1.5, 1.5, 1.1, TRIM, a, False)
    # Entablature and the Stone Gallery.
    under = circle(0, 0, 21.1, seg)
    if m.detail:
        m.cap(under[::-1], 53, SHADE)
    m.column(0, 0, 53, 21.1, 1.7, TRIM, seg, cap=False)
    m.column(0, 0, 54.7, 21.8, .8, TRIM, seg, cap=PAVE)
    outer, inner = circle(0, 0, 21.2, seg), circle(0, 0, 20.7, seg)
    m.sides(outer, 55.5, outer, 57, DRUM)
    for (a, b), (c, d) in zip(edges(outer), edges(inner)):
        m.quad((*a, 57), (*b, 57), (*d, 57), (*c, 57), TRIM)
        if m.detail:
            m.quad((*d, 55.5), (*c, 55.5), (*c, 57), (*d, 57), SHADE)
    if m.detail:
        for w in m.walls(outer):
            w.panel(w.length/2, 55.85, w.length-.9, .75, SHADE, .04)
    # Attic with square lights between flat pilasters.
    m.column(0, 0, 55.5, 16.45, 10.1, DRUM, seg, cap=False)
    for w in m.walls(circle(0, 0, 16.45, seg)):
        w.panel(w.length/2, 61.2, 1.35, 2.2, DARK, .08)
        if m.detail:
            pilaster(m, w, 0, 57.2, 8.2, .85, .22)
    m.column(0, 0, 65.5, 17.2, .8, TRIM, seg)
    m.column(0, 0, 66.3, 16.3, .8, FLAT, seg)
    # Lead shell, slightly fuller than a hemisphere, with raised ribs.
    steps = 9 if m.detail else 5
    def shell(j):
        t = j/steps*1.337
        return 15.55*cos(t), 67.1+18.7*sin(t)
    m.lathe(0, 0, [shell(j) for j in range(steps+1)], DOME, seg)
    for i in range(0, n, 1 if m.detail else 2):
        a = tau*(i+.5)/n
        for j in range(steps):
            (r, z), (R, Z) = shell(j), shell(j+1)
            c, s = cos(a), sin(a)
            r, R = r*cos(pi/n)+.16, R*cos(pi/n)+.16
            w, W = .052*r, .052*R
            m.quad((r*c+w*s, r*s-w*c, z+.05), (r*c-w*s, r*s+w*c, z+.05),
                   (R*c-W*s, R*s+W*c, Z+.05), (R*c+W*s, R*s-W*c, Z+.05), RIB)


def lantern(m):
    # Golden Gallery, three square stages with splayed corners, ball and cross.
    m.column(0, 0, 84.4, 3.9, 1.2, TRIM, 16, 4.4, PAVE)
    if m.detail:
        ring = circle(0, 0, 4.25, 12)
        for z in (86.1, 86.8):
            for a, b in edges(ring):
                m.wire((*a, z), (*b, z), .06, GOLD)
        for p in ring:
            m.wire((*p, 85.6), (*p, 86.8), .06, GOLD)
    else:
        for a, b in edges(circle(0, 0, 4.25, 8)):
            m.wire((*a, 86.6), (*b, 86.6), .1, GOLD)
    def cut(r):
        k = r*.45
        return [(r, -k), (r, k), (k, r), (-k, r), (-r, k), (-r, -k), (-k, -r), (k, -r)]
    for z, top, r, tint in ((85.6, 89.4, 3.1, DRUM), (89.4, 90, 3.5, TRIM), (90, 96.6, 2, DRUM),
                            (96.6, 97.9, 3.3, TRIM), (97.9, 101.2, 1.9, DRUM), (101.2, 101.8, 2.3, TRIM)):
        m.prism(cut(r), z, top, tint)
    for i in range(4):
        a = i*pi/2
        c, s = cos(a), sin(a)
        w = m.wall((2*c+s, 2*s-c), (2*c-s, 2*s+c))
        w.panel(1, 90.8, 1, 4.7, ROOM, .06)
        w = m.wall((1.9*c+s, 1.9*s-c), (1.9*c-s, 1.9*s+c))
        w.panel(1, 98.5, .8, 1.9, DARK, .06)
        for t in (-1.05, 1.05):
            m.column(2.85*c-t*s, 2.85*s+t*c, 90, .3, 6.6, TRIM, 6 if m.detail else 3, cap=False)
            if m.detail:
                m.column(2.9*c-t*s, 2.9*s+t*c, 97.9, .32, 1.4, TRIM, 5, .08)
    m.lathe(0, 0, [(2.05, 101.8), (1.8, 103), (1.1, 104), (.45, 104.6), (.4, 105.4)], FLAT, 12 if m.detail else 6)
    m.ellipsoid(0, 0, 106.3, .95, .95, .95, GOLD, 8 if m.detail else 5, 5 if m.detail else 3)
    m.box(0, 0, 107.1, .3, .3, 4.1, GOLD)
    m.box(0, 0, 109.3, .3, 2.5, .32, GOLD)


def build(m):
    # Solid walls, courses and roofs.
    m.sides(SHELL, 0, SHELL, HIGH, STONE)
    band(m, SHELL, 0, LOW, .55, BASE, False)
    if m.detail:
        band(m, SHELL, 14.1, 1.2, .5, TRIM)
        band(m, SHELL, MID, 1.1, .4, STONE, False)
        band(m, SHELL, 27.8, 1.6, .45, TRIM)
    band(m, SHELL, 15.3, 1, 1.05, TRIM)
    band(m, SHELL, 29.4, 1.2, 1.15, TRIM)
    balustrade(m, SHELL)
    facades(m)
    roofs(m)
    west_front(m)
    for s in (-1, 1):
        west_tower(m, s)
        transept(m, s)
        for x in (-45, 8, 45):
            m.light(x, s*(41 if x == 8 else 21), 3, 9, "ffd9a0")
    dome(m)
    lantern(m)
    m.light(-88, 0, 4, 12, "ffd29a")
