"""The 1983 sawtooth hotel tower at Broad and Locust, Philadelphia.

X runs east along Locust Street and Y north along Broad Street.
"""
from math import hypot, pi
from art import ashlar, edges, glass, leaf, metal, pavers, warm, washed

FOOTPRINT = [(-20.2, -25.9), (-14.2, -25.9), (-14.2, -56.3), (19.95, -56.3),
             (19.95, 26.2), (-10.1, 26.2), (-20.2, 16.1)]

PLACE = dict(name="DoubleTree by Hilton Philadelphia Center City", at=[-75.1641512, 39.9478556],
             group="attraction", angle=-9.8, view=[-1, -4, 38, 18.05, 60, 128],
             detail=60, replace=[FOOTPRINT],
             lot=dict(ground=[(-21, -26.5), (-17.6, -26.5), (-17.6, -56.7), (20.3, -56.7),
                              (20.3, 27), (-21, 27)], surface="plaza"))

CONCRETE = ashlar("ddd8cc")
SPANDREL = ashlar("e4dfd3")
CAP = ashlar("ece8de")
JOINT = ashlar("bdb7a9")
ROOF = ashlar("e6e6e1")
PAVING = pavers("a9a59a")
COPING = ashlar("a9705d")
GLASS = glass("3d4b57")
RECESS = glass("2c363f")
ATRIUM = glass("53677a")
SKYLIGHT = glass("83978d")
MULLION = metal("8d979b")
DARK = metal("4a4844")
VENT = metal("6f6c66")
GREEN = metal("8b9690")
RUST = metal("9a8272")
LIT = [warm("6d6a63"), warm("646463"), warm("777062")]

BASE, FLOOR, FLOORS = 22., 2.74, 20
TOP = BASE+FLOOR*FLOORS
ROOF_Z, PARAPET = 78.2, 78.9
STEP = 2.7
INSET = .2


def northwest(shift=0.):
    """Zigzag from the Locust end wall to the Broad Street end wall."""
    path = [(6.7, 26.2)]
    for k in range(9):
        x, y = 3.7-STEP*k, 26.2-2.711*k
        path += [(x, y), (x, y-2.711)]
    path += [(-20.1, 1.8), (-20.1, -1.2)]
    return [(x+shift, y-shift) for x, y in path]


def southeast(shift=0.):
    path = []
    for k in range(9):
        x, y = -4.1+STEP*k, -11.3+2.711*k
        path += [(x, y), (x+STEP if k < 8 else 19.95, y)]
    path += [(19.95, 13.4)]
    return [(x-shift, y+shift) for x, y in path]


def inset(ring, d):
    """Move the edges of a square-cornered ring inward."""
    out = []
    for a, b, c in zip(ring[-1:]+ring[:-1], ring, ring[1:]+ring[:1]):
        n = [0, 0]
        for p, q in ((a, b), (b, c)):
            dx, dy = q[0]-p[0], q[1]-p[1]
            size = hypot(dx, dy)
            n[0] -= dy/size
            n[1] += dx/size
        out.append((b[0]+n[0]*d, b[1]+n[1]*d))
    return out


def occupied(side, face, floor):
    return (side*29+face*17+floor*31+face*floor*7+floor*floor*3) % 41 < 7


def sawtooth(m, path, back, side):
    """Ribbon glazing set behind a folded concrete spandrel at every storey."""
    faces = [m.wall(a, b) for a, b in zip(path, path[1:])]
    panes = [m.wall(a, b) for a, b in zip(back, back[1:])]
    for i, (face, pane) in enumerate(zip(faces, panes)):
        mid = pane.length/2
        pane.panel(mid, BASE, pane.length, TOP-BASE, GLASS, 0)
        if m.detail:
            pane.panel(mid, BASE, .09, TOP-BASE, MULLION, .07)
        for f in range(FLOORS):
            z = BASE+f*FLOOR
            face.panel(face.length/2, z, face.length, 1.04, SPANDREL, 0)
            if m.detail:
                m.quad(face.pt(0, z+1.04), face.pt(face.length, z+1.04),
                       pane.pt(pane.length, z+1.04), pane.pt(0, z+1.04), CAP)
                if 0 < i < len(faces)-1:
                    face.panel(face.length*.68, z+.67, .88, .3, VENT, .03)
            if occupied(side, i, f):
                room = i+f
                pane.panel(mid+(-.6 if room % 2 else .6), z+1.08, 1.12, 1.59, LIT[room % 3], .035)
        face.panel(face.length/2, TOP, face.length, PARAPET-TOP, CAP, 0)
    # Close the glazing recess where the blank end walls begin.
    for a, b in ((back[0], path[0]), (path[-1], back[-1])):
        m.wall(a, b).panel(hypot(b[0]-a[0], b[1]-a[1])/2, BASE, INSET*2**.5, TOP-BASE, CONCRETE, 0)


def end_wall(m, a, b, windows, base):
    face = m.wall(a, b)
    face.panel(face.length/2, base, face.length, PARAPET-base, CONCRETE, 0)
    for j, s in enumerate(windows):
        for f in range(FLOORS):
            z = BASE+f*FLOOR
            on = (j*13+f*19+f*f) % 23 < 3
            if m.detail or on:
                face.panel(s, z+.98, .95, 1.52, LIT[f % 3] if on else GLASS, .04)
            if m.detail:
                face.panel(s, z+.6, .95, .3, VENT, .04)
    if m.detail:
        for f in range(FLOORS+1):
            face.panel(face.length/2, BASE+f*FLOOR-.03, face.length, .06, JOINT, .02)
    return face


def tower(m):
    nw, se = northwest(), southeast()
    sawtooth(m, nw, northwest(INSET), 0)
    sawtooth(m, se, southeast(INSET), 1)
    west = end_wall(m, (-20.1, -1.2), (-20.1, -14.0), (7.6, 11.1), 18.8)
    end_wall(m, (19.95, 13.4), (19.95, 26.2), (1.7, 5.2), 0)
    end_wall(m, (19.95, 26.2), (6.7, 26.2), (1.7, 5.2), 0)
    south = end_wall(m, (-20.1, -14.0), (-11.9, -14.0), (), 18.8)
    if m.detail:
        # Two extra rooms look west from the top storey.
        for s in (1.2, 4.1):
            west.panel(s, TOP-FLOOR+.98, .95, 1.52, GLASS, .04)
    # The narrow return beside the lift shaft.
    m.wall((-4.1, -12.), (-4.1, -11.3)).panel(.35, 22, .7, PARAPET-22, CONCRETE, 0)

    outline = ([(-20.1, -14.0), (-4.1, -14.0)] + se[:-1] + [(19.95, 26.2)] + nw[1:-1])
    inner = inset(outline, .38)
    m.cap(outline, PARAPET, CAP, [inner[::-1]])
    for a, b in edges(inner):
        m.wall(b, a).panel(hypot(b[0]-a[0], b[1]-a[1])/2, ROOF_Z, hypot(b[0]-a[0], b[1]-a[1]),
                           PARAPET-ROOF_Z, CAP, 0)
    m.cap(inner, ROOF_Z, ROOF)

    # South lift tower. It rises through the podium and overtops the parapet.
    m.box(-8.0, -13.6, 18.8, 7.8, 6.8, 83.9-18.8, CONCRETE, top=ROOF, bottom=False)
    if m.detail:
        shaft = m.wall((-11.9, -17.0), (-4.1, -17.0))
        for f in range(FLOORS+1):
            shaft.panel(3.9, BASE+f*FLOOR-.03, 7.8, .06, JOINT, .02)
        m.box(-8.0, -13.6, 83.9, 1.3, 1.0, .5, VENT, bottom=False)


def rooftop(m):
    # Main plant room sits diagonally across the roof, parallel to the sawtooth.
    house = [(.8, -1.2), (7.1, 4.7), (.8, 10.9), (-5.0, 5.1)]
    m.prism(house, ROOF_Z, 84.2, CONCRETE, ROOF)
    plant = [(-2.1, -3.9), (.8, -1.2), (-5.0, 5.1), (-7.9, 2.4)]
    m.prism(plant, ROOF_Z, 81.15, GREEN, GREEN)
    for i, (x, y) in enumerate(((-8.4, .1), (-10.3, -1.8), (-12.2, -3.7), (-14.0, -5.5))):
        m.box(x, y, ROOF_Z, 2.1, 2.3, 1.5, RUST if i % 2 else VENT, pi/4, bottom=False)
        if m.detail:
            m.column(x, y, ROOF_Z+1.5, .65, .2, DARK, 10)
    if m.detail:
        face = m.wall(plant[3], plant[0])
        for k in range(6):
            face.panel(face.length/2, ROOF_Z+.35+k*.44, face.length-.5, .16, DARK, .03)
        hatch = m.wall(house[0], house[1])
        hatch.panel(2.1, ROOF_Z, 1.1, 2.2, DARK, .04)
        for x, y in ((11, 20), (15, 17), (16.7, 21.5), (9.4, 14.2)):
            m.column(x, y, ROOF_Z, .22, .7, VENT, 6)
        m.box(12.3, 16.3, ROOF_Z, 1.0, 1.2, .9, VENT, .5, bottom=False)


def atrium(m):
    """A single raked sheet of glass fills the street corner."""
    a, b = (-20.1, 3.9), (2.2, 26.2)
    c, d = (-10.1, 26.2), (-20.1, 16.2)
    high, low = 16.4, 6.0
    m.quad((*d, low), (*a, high), (*b, high), (*c, low), ATRIUM)
    # Vertical glazing on both streets and below the raked edge.
    front = m.wall(c, d)
    front.panel(front.length/2, 0, front.length, low, RECESS, 0)
    # A few lobby bays glow behind the corner glazing at both levels of detail.
    for i in (1, 2, 5):
        front.panel(front.length*(i+.5)/8, .3, 1.5, 2.6, LIT[i % 3], .03)
    for p, q, zp, zq in ((d, a, low, high), (b, c, high, low)):
        m.quad((*p, 0), (*q, 0), (*q, zq), (*p, zp), RECESS)
    # Folded clerestory and the roof tucked against the tower.
    recess = northwest(.55)
    for p, q in zip(recess[1:], recess[2:-1]):
        wall = m.wall(p, q)
        wall.panel(wall.length/2, high, wall.length, BASE-high, RECESS, 0)
    m.cap([a]+recess[-2:0:-1]+[b], high, ATRIUM)
    # Underside of the folded tower.
    under = northwest()
    if m.detail:
        for i in range(1, len(under)-2):
            p, q = under[i], under[i+1]
            r, s = recess[i], recess[i+1]
            m.quad((*q, BASE), (*p, BASE), (*r, BASE), (*s, BASE), SPANDREL)

    def on_rake(s, t, lift=.05):
        # s across the opening, t from the eave to the top edge
        x0, y0 = d[0]+(c[0]-d[0])*s, d[1]+(c[1]-d[1])*s
        x1, y1 = a[0]+(b[0]-a[0])*s, a[1]+(b[1]-a[1])*s
        return (x0+(x1-x0)*t, y0+(y1-y0)*t, low+(high-low)*t+lift)

    m.beam(on_rake(0, 0), on_rake(0, 1), .17, CAP, 4)
    m.beam(on_rake(1, 0), on_rake(1, 1), .17, CAP, 4)
    m.beam(on_rake(0, 0), on_rake(1, 0), .17, CAP, 4)
    if m.detail:
        for i in range(1, 16):
            m.wire(on_rake(i/16, 0), on_rake(i/16, 1), .045, MULLION)
        for i in range(1, 7):
            m.wire(on_rake(0, i/7), on_rake(1, i/7), .035, MULLION)
        for i in range(1, 8):
            front.panel(front.length*i/8, 0, .1, low, MULLION, .05)
        front.panel(front.length/2, 3.1, front.length, .12, MULLION, .05)
        for p, q, zp, zq in ((d, a, low, high), (b, c, high, low)):
            wall = m.wall(p, q)
            for i in range(1, 6):
                wall.panel(wall.length*i/6, 0, .09, zp+(zq-zp)*i/6, MULLION, .04)
            for z in (3.1, 5.9):
                wall.panel(wall.length/2, z, wall.length, .1, MULLION, .045)

    # Concrete steps beside the glass, mirrored on the two streets.
    for h, near, far in ((14.8, 0., 2.9), (10.1, 2.9, 5.9)):
        m.box(-19.1, 1.8+(near+far)/2, 0, 2.5, far-near, h, SPANDREL, top=CAP, bottom=False)
        m.box(3.7-(near+far)/2, 25.2, 0, far-near, 2.5, h, SPANDREL, top=CAP, bottom=False)
        for wall in (m.wall((-20.35, 1.8+far), (-20.35, 1.8+near)),
                     m.wall((3.7-near, 26.45), (3.7-far, 26.45))):
            for z in (4.4, 8.4, 12.2):
                if z+1.8 < h:
                    wall.panel(wall.length/2, z, wall.length, 1.7, GLASS, .03)
    # Low planter at the street corner, clear of the glazing.
    planter = [(-19.8, 18.6), (-12.5, 25.9), (-19.8, 25.9)]
    m.prism(planter, 0, 1.25, CONCRETE, leaf("66784f"))
    m.tree(-18.2, 24.3, 1.2, 4.6)
    m.light(-15.6, 21.8, .3, 8.5, "ffc98a")
    m.light(-20.7, 9.5, .3, 5.0, "ffc98a")


def lower_walls(m):
    """Five tall public levels under the guest floors."""
    west = m.wall((-20.1, 1.8), (-20.1, -14.0))
    north = m.wall((19.95, 26.2), (3.7, 26.2))
    west.panel(7.9, 0, 15.8, 18.8, CONCRETE, 0)
    west.panel(1.5, 18.8, 3, BASE-18.8, CONCRETE, 0)
    north.panel(14.75, 0, 3, BASE, CONCRETE, 0)
    for z in (9.2, 13.4, 17.6):
        west.panel(2.0, z, 4.0, 2.1, GLASS, .04)
        north.panel(14.25, z, 4.0, 2.1, GLASS, .04)
    for z in (5.6, 9.8, 14.0, 18.2):
        for s in (10.6, 14.1):
            west.panel(s, z, .95, 1.6, GLASS, .04)
    # Rear of the Locust end and the service alley.
    east = m.wall((19.95, -25.9), (19.95, 26.2))
    if m.detail:
        for i in range(4):
            north.panel(2.0+i*2.7, 4.7, 2.2, 2.0, GLASS, .04)
        for wall, count in ((west, 5), (north, 5)):
            for z in (4.2, 8.4, 12.6, 16.8):
                wall.panel(wall.length/2, z, wall.length, .07, JOINT, .025)
        for s in (31, 42):
            east.panel(s, 0, 3.6, 3.5, DARK, .04)
    # Street level openings.
    for i in range(4):
        west.panel(2.2+i*3.7, .45, 3.0, 3.0, LIT[1] if i == 1 else RECESS, .05)
        north.panel(2.0+i*3.1, .45, 2.5, 3.0, LIT[0] if i == 2 else RECESS, .05)


def court(m, x, y, w, d, floor, rim):
    """An open terrace held below the surrounding roof by planted edges."""
    m.box(x, y, 0, w, d, floor, CONCRETE, top=PAVING, bottom=False)
    if m.detail:
        for u, v, a, b in ((x+w/2-.55, y, .8, d-1.6), (x-w/2+.55, y, .8, d-1.6)):
            m.box(u, v, floor, a, b, rim, leaf("63754d"), bottom=False)
        m.box(x, y+d/2-.55, floor, w-.4, .8, rim, leaf("6d7f55"), bottom=False)


def podium(m):
    # Low Broad Street wing, beside the glazed hall.
    m.box(-17.15, -19.95, 0, 6.1, 11.9, 18.8, CONCRETE, top=PAVING, bottom=False)
    broad = m.wall((-20.2, -14.0), (-20.2, -25.9))
    for i in range(3):
        broad.panel(2.1+i*3.85, .45, 3.1, 3.2, LIT[i % 3] if i == 0 else RECESS, .05)
        for z in (5.6, 9.8, 14.0):
            broad.panel(1.4+i*3.85, z, 1.0, 1.75, GLASS, .05)
            if m.detail:
                broad.panel(1.4+i*3.85, z-.12, 1.2, .12, CAP, .06)
    if m.detail:
        for z in (4.6, 8.8, 13.0, 17.2):
            broad.panel(5.95, z, 11.9, .07, JOINT, .025)
        for x, y, w, d in ((-19.95, -19.95, .3, 11.9), (-17.15, -25.75, 5.3, .3)):
            m.box(x, y, 18.8, w, d, .65, CAP, bottom=False)

    # Raked, green tinted glass roof over the meeting rooms.
    x0, x1, y0, y1, z0, z1 = -14.1, 5.4, -25.9, -17.0, 23.2, 25.1
    m.quad((x0, y0, 18.8), (x1, y0, 18.8), (x1, y0, z0), (x0, y0, z0), CONCRETE)
    m.quad((x1, y0, 22.8), (x1, y1, 22.8), (x1, y1, z1), (x1, y0, z0), CONCRETE)
    m.quad((x0, y1, 18.8), (x0, y0, 18.8), (x0, y0, z0), (x0, y1, z1), CONCRETE)
    m.quad((x1, y1, 22.8), (x0, y1, 22.8), (x0, y1, z1), (x1, y1, z1), CONCRETE)
    m.quad((x0, y0, z0), (x1, y0, z0), (x1, y1, z1), (x0, y1, z1), SKYLIGHT)
    if m.detail:
        for i in range(1, 14):
            x = x0+(x1-x0)*i/14
            m.wire((x, y0, z0+.04), (x, y1, z1+.04), .035, MULLION)
        for i in range(1, 7):
            t = i/7
            m.wire((x0, y0+(y1-y0)*t, z0+(z1-z0)*t+.04), (x1, y0+(y1-y0)*t, z0+(z1-z0)*t+.04), .035, MULLION)
    m.box(1.0, -16.85, 25.1, 9.4, .7, .45, CAP, bottom=False)

    # Roof levels gathered behind the tower.
    back = [(-4.1, -17.0), (5.4, -17.0), (5.4, -25.9), (19.95, -25.9), (19.95, -23.0),
            (9.4, -23.0), (9.4, -12.4), (15.6, -12.4), (15.6, -7.0), (19.95, -7.0),
            (19.95, 10.4)]
    folded = southeast()[-3::-1]
    roof = back+folded
    m.cap(roof, 22.3, ROOF)
    m.wall((19.95, -7.0), (19.95, 13.4)).panel(10.2, 0, 20.4, 22.3, CONCRETE, 0)
    m.wall((19.95, -25.9), (19.95, -23.0)).panel(1.45, 0, 2.9, 22.3, CONCRETE, 0)
    for a, b in (((19.95, -23.0), (9.4, -23.0)), ((9.4, -23.0), (9.4, -12.4)),
                 ((15.6, -12.4), (15.6, -7.0)), ((15.6, -7.0), (19.95, -7.0))):
        # These short walls face into the sunken terraces.
        wall = m.wall(b, a)
        wall.panel(wall.length/2, 18.5, wall.length, 3.8, SPANDREL, 0)
        wall = m.wall(a, b)
        wall.panel(wall.length/2, 18.5, wall.length, 3.8, SPANDREL, 0)
    court(m, 14.675, -17.7, 10.55, 10.6, 18.6, .8)
    court(m, 17.775, -9.7, 4.35, 5.4, 19.4, .5)
    # A raised, chamfered roof slab with a clay coloured edge.
    slab = [(6.0, -12.3), (15.2, -12.3), (15.2, -3.0), (10.2, -3.0), (6.0, -6.4)]
    m.prism(slab, 22.3, 23.15, COPING, ROOF)

    # Service street face.
    side = m.wall((19.95, -25.9), (19.95, 13.4))
    if m.detail:
        for z in (4.4, 8.8, 13.2, 17.4):
            side.panel(side.length/2, z, side.length, .07, JOINT, .025)
        for i in range(7):
            on = i in (2, 5)
            side.panel(4+i*4.8, 9.9, 1.5, 1.7, LIT[1] if on else GLASS, .04)


def south_deck(m):
    """Parking and shops share one flat roof beyond the green skylight."""
    m.box(2.875, -41.1, 0, 34.15, 30.4, 18.8, CONCRETE, top=PAVING, bottom=False)
    m.box(13.075, -34.3, 18.8, 13.75, 16.8, 4.0, SPANDREL, top=ROOF, bottom=False)
    m.box(18.225, -49.4, 18.8, 3.45, 13.4, 3.5, SPANDREL, top=ROOF, bottom=False)
    m.box(14.5, -41.5, 22.8, 6.0, 1.8, 2.3, VENT, bottom=False)
    m.box(-9.65, -29.5, 18.8, 4.7, 4.0, 1.4, SPANDREL, top=ROOF, bottom=False)
    m.box(-14.05, -41.1, 18.8, .3, 30.4, 1.2, CAP, bottom=False)
    broad = m.wall((-14.2, -25.9), (-14.2, -56.3))
    for i in range(6):
        s = 2.7+i*5
        broad.panel(s, .45, 4.1, 3.6, LIT[i % 3] if i in (1, 4) else RECESS, .05)
        for z in (9.6, 12.7, 15.8):
            broad.panel(s, z, 4.2, 1.35, RECESS, .05)
    # Raked canopy along the shops.
    y0, y1, x0, x1 = -56.1, -26.2, -17.2, -14.2
    m.quad((x0, y1, 7.9), (x0, y0, 7.9), (x1, y0, 8.5), (x1, y1, 8.5), GREEN)
    m.quad((x0, y1, 5), (x0, y0, 5), (x0, y0, 7.9), (x0, y1, 7.9), SPANDREL)
    m.quad((x0, y0, 5), (x0, y1, 5), (x1, y1, 5), (x1, y0, 5), DARK)
    m.quad((x0, y0, 5), (x1, y0, 5), (x1, y0, 8.5), (x0, y0, 7.9), SPANDREL)
    m.quad((x1, y1, 5), (x0, y1, 5), (x0, y1, 7.9), (x1, y1, 8.5), SPANDREL)
    if m.detail:
        for z in (9.1, 11.9, 15.0, 18.1):
            broad.panel(15.2, z, 30.4, .07, JOINT, .025)
        m.box(-9.65, -29.5, 20.2, 3.6, 2.9, .08, DARK, bottom=False)


def marquee(m):
    """Broad Street canopy with an intentionally blank fascia."""
    m.box(-22.05, 7.0, 3.75, 3.9, 6.6, 1.3, DARK, top=metal("7b6a5c"))
    m.box(-22.05, 7.0, 3.6, 3.6, 6.2, .12, washed("e8c795"))
    if m.detail:
        for y in (4.2, 9.8):
            m.beam((-23.6, y, 5.0), (-20.1, y, 6.6), .06, MULLION, 4)
    m.light(-22.0, 7.0, 3.2, 6.5, "ffcf96")


def build(m):
    tower(m)
    rooftop(m)
    atrium(m)
    lower_walls(m)
    podium(m)
    south_deck(m)
    marquee(m)
