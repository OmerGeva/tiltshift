"""Dumbarton Oaks: mansarded house, gabled wings, orangery, museum ranges and domed galleries."""
from math import atan2, cos, hypot, pi, sin, sqrt, tau
from art import brick, circle, clear_glass, edges, glass, metal, rectangle, scale, shingle, standing_seam, warm, water
from architecture import portico
from details import jet

PLACE = dict(
    name='Dumbarton Oaks',
    at=[-77.06353531, 38.91417348],
    angle=1.64,
    group='landmark',
    order=56,
    detail=62,
    replace=[[-19.26, -2.05, 4, 4]],
    view=[-2, -6, 5.0, 18.62, 52, -24],
)

red = brick("a9604c")
stone = "ddd3bf"
slate = shingle("858c86")
copper = standing_seam("7fa394")
membrane = "d5d7d1"
gravel = "91938e"
bronze = metal("6d6355")
dark = glass("3d4b52")
room = warm("56636a")
shutter = "39444a"
BASE = -4.2


def street(y):
    """The west ranges follow the slightly oblique line of 32nd Street."""
    return -51.3-(15.3-y)*.0756


def shell(m, plan, top, cap=gravel, parapet=.0, skip=(), walls=red, cornice=.38):
    """Brick range with a projecting stone cornice, the same at both scales."""
    m.prism(plan, BASE, top, walls, cap)
    for i, w in enumerate(m.walls(plan)):
        if i not in skip:
            w.box(w.length/2, top-cornice, w.length+.3, .44, cornice+parapet, stone, .1)


def hipped(m, plan, z, p, q, rise, paint):
    """Roof planes from an arbitrary convex eaves line to one ridge."""
    def near(a):
        return min((p, q), key=lambda r: hypot(a[0]-r[0], a[1]-r[1]))
    for a, b in edges(plan):
        c, d = near(a), near(b)
        if c == d:
            m.tri((*a, z), (*b, z), (*c, z+rise), paint)
        else:
            m.quad((*a, z), (*b, z), (*d, z+rise), (*c, z+rise), paint)


def opening(w, s, z, width, h, lit=False, arch=False, lintel=True, blinds=False):
    """The pane and its lighting survive in the overview. Joinery is close up."""
    pane = room if lit else dark
    m = w.model
    if arch:
        w.arch(s, z, width, h, pane, .07, 8 if m.detail else 4)
    else:
        w.panel(s, z, width, h, pane, .07)
    if not m.detail:
        return
    w.box(s, z-.16, width+.36, .2, .16, stone, .1)
    w.panel(s, z, .08, h, stone, .1)
    for t in ((.36, .7) if h > 2.3 else (.5,)):
        w.panel(s, z+h*t, width, .07, stone, .1)
    if lintel and not arch:
        w.panel(s, z+h, width+.44, .3, stone, .08)
        w.panel(s, z+h, .26, .44, stone, .12)
    if blinds:
        for sign in (-1, 1):
            w.panel(s+sign*(width/2+.3), z, .5, h, shutter, .09)


def dormer(w, s, z, width, depth, lit=False, triple=False, pointed=True):
    """Stone-faced dormer standing on the lower slope of the mansard."""
    m = w.model
    h = 1.62
    w.box(s, z, width, depth, h, stone, -depth/2, top=slate)
    w.panel(s, z+.34, .74, 1.06, room if lit else dark, .035)
    if triple:
        for sign in (-1, 1):
            w.panel(s+sign*.84, z+.34, .4, 1.06, dark, .035)
    if m.detail:
        w.panel(s, z+.34, .06, 1.06, stone, .06)
        w.box(s, z+h, width+.24, depth+.1, .13, stone, -depth/2)
        if pointed:
            m.tri(w.pt(s-width/2-.1, z+h+.13, .02), w.pt(s+width/2+.1, z+h+.13, .02),
                  w.pt(s, z+h+.5, .02), stone)


def chimney(m, x, y, foot, top, w=1.1, d=1.7):
    m.box(x, y, foot, w, d, top-foot-.34, red, bottom=False, top=False)
    m.box(x, y, top-.34, w+.26, d+.26, .34, stone)
    if m.detail:
        m.box(x, y, top-1.25, w+.1, d+.1, .16, stone)


def gable(m, x0, x1, y0, y1, eave, rise):
    """North-south gabled wing with a stone pediment on the entrance front."""
    c, o = (x0+x1)/2, .3
    top = eave+rise
    drop = rise*o/(c-x0)
    a, b = x0-o, x1+o
    m.quad((b, y0-o, eave-drop), (b, y1+o, eave-drop), (c, y1+o, top), (c, y0-o, top), slate)
    m.quad((a, y1+o, eave-drop), (a, y0-o, eave-drop), (c, y0-o, top), (c, y1+o, top), slate)
    for w, face in ((m.wall((x0, y0), (x1, y0)), stone), (m.wall((x1, y1), (x0, y1)), red)):
        m.tri(w.pt(0, eave), w.pt(w.length, eave), w.pt(w.length/2, top-.1), face)
        m.rail([w.pt(-o, eave-.08, .16), w.pt(w.length/2, top-.1, .16),
                w.pt(w.length+o, eave-.08, .16)], .2, stone, 4)
        if m.detail:
            p = [w.pt(w.length/2+.34*cos(tau*i/10), eave+rise*.42+.34*sin(tau*i/10), .05) for i in range(10)]
            for i in range(1, 9):
                m.tri(p[0], p[i], p[i+1], dark)


def house(m):
    x0, x1, front, back = -2.6, 15.6, -19.5, -6.2
    wall, west, east = 9.2, (-14.2, -6.35), (19.35, 27.5)
    setback = -16.85
    plan = [(west[1], setback), (x0, setback), (x0, front), (x1, front), (x1, setback),
            (east[0], setback), (east[0], back), (west[1], back)]
    m.prism(plan, BASE, wall, red, cap=False)
    sides = m.walls(plan)
    for i in (0, 1, 2, 3, 4, 6):
        w = sides[i]
        w.box(w.length/2, wall-.95, w.length+.12, .16, .55, stone, .06)
        w.box(w.length/2, wall-.4, w.length+.5, .6, .46, stone, .2)
    if m.detail:
        w = sides[2]
        for i in range(34):
            w.panel(.3+i*(w.length-.6)/33, wall-.6, .2, .2, "b9ae99", .16)
        w.panel(w.length/2, .55, w.length, .5, stone, .05)
    # A low slate mansard, flat behind, embraces the main block and both hyphens.
    z, top, a = wall+.06, 12.3, 1.75
    crown = [(west[1], setback+a), (x0+a, setback+a), (x0+a, front+a), (x1-a, front+a), (x1-a, setback+a),
             (east[0], setback+a), (east[0], back-a), (west[1], back-a)]
    m.prism(plan, z, top, slate, cap=membrane, roof=crown)

    south = sides[2]
    mid = south.length/2
    bays = [mid-7.1, mid-3.75, mid+3.75, mid+7.1]
    for i, s in enumerate(bays):
        opening(south, s, 1.5, 1.3, 2.95, i in (0, 3))
        opening(south, s, 5.65, 1.25, 2.05, i == 2)
        dormer(south, s, z+.1, 1.35, 1.6, i == 1, pointed=i in (0, 3))
        if m.detail:
            south.box(s, 1.35, 1.7, .4, .12, "4a4f50", .24)
            south.panel(s, 1.47, 1.7, .7, clear_glass("56605f"), .44)
    dormer(south, mid, z+.1, 2.7, 1.7, triple=True)
    south.panel(mid, 5.2, 2.3, 3.0, stone, .05)
    opening(south, mid, 5.65, 1.25, 2.05, True, lintel=False)
    south.panel(mid, 1.5, 3.4, 3.6, stone, .05)
    south.arch(mid, 1.5, 1.7, 3.35, "2f3f42", .1, 8 if m.detail else 4)
    south.arch(mid, 3.98, 1.35, .72, room, .13, 6 if m.detail else 3)
    portico(south, mid, 1.45, 4.5, 1.75, 3.45, 4, stone, stone, base=BASE+1.5,
            run=3.5, drop=1.6, radius=.2)
    m.light(*south.xy(mid, 1.2), 4.5, 3.2, "ffce91")

    for i in (0, 4):
        w = sides[i]
        opening(w, w.length/2, 5.5, 1.25, 2.5, i == 4)
        opening(w, w.length/2, 1.5, 1.05, 2.0, lintel=False)
        dormer(w, w.length/2, z+.1, 1.3, 1.5)

    # Bowed centre of the garden front, below its own low stone parapet.
    bow = [(9.85, back-.2)]+[(6.5+3.35*cos(t*pi/10), back+3.2*sin(t*pi/10)) for t in range(1, 10)]+[(3.15, back-.2)]
    m.prism(bow, BASE, wall-.4, red, cap=False)
    m.prism(scale(bow, 1.05, 6.5, back), wall-.4, wall, stone, cap=False)
    m.prism(scale(bow, 1.0, 6.5, back), wall, wall+.75, stone, cap="aaa99f")
    face = m.wall((7.2, back+3.17), (5.8, back+3.17))
    face.panel(.7, 1.3, 2.0, 3.1, stone, .07)
    opening(face, .7, 1.4, 1.25, 2.6, True)
    opening(face, .7, 5.0, 1.5, 3.1, arch=True)
    north = sides[6]
    for i, x in enumerate((-4.7, -1.75, 1.2, 11.8, 14.75, 17.7)):
        s = east[0]-x
        opening(north, s, 1.4, 1.2, 2.8, i in (1, 4), lintel=False, blinds=True)
        opening(north, s, 5.75, 1.1, 1.85, i in (0, 3), lintel=False, blinds=True)
        dormer(north, s, z+.1, 1.2, 1.5, i == 5, pointed=i % 2 == 0)

    for n, (a, b) in enumerate((west, east)):
        south_y, north_y, eave = -17.15, 3.2, 8.9
        ring = [(a, south_y), (b, south_y), (b, north_y), (a, north_y)]
        m.prism(ring, BASE, eave, red, cap=False)
        ws = m.walls(ring)
        for w in ws:
            w.box(w.length/2, eave-.42, w.length+.3, .46, .42, stone, .12)
        gable(m, a, b, south_y, north_y, eave, 2.75)
        for j, s in enumerate((2.0, ws[0].length-2.0)):
            opening(ws[0], s, 1.6, 1.15, 2.2, j == n, lintel=False)
            opening(ws[0], s, 5.6, 1.15, 1.95, lintel=False)
            opening(ws[2], s, 1.6, 1.15, 2.3, lintel=False, blinds=True)
            opening(ws[2], s, 5.6, 1.1, 1.85, j != n, lintel=False, blinds=True)
        # The court-side and outer elevations keep clear of attached ranges.
        court, outer = (ws[1], ws[3]) if n == 0 else (ws[3], ws[1])
        for j, y in enumerate((-3.9, -1.3, 1.3)):
            s = y-south_y if court is ws[1] else north_y-y
            opening(court, s, 1.5, 1.1, 2.6, j == 1, lintel=False, blinds=True)
            opening(court, s, 5.7, 1.05, 1.8, j == 2-n, lintel=False, blinds=True)
        for j, y in enumerate((-15, -11.6, -8.2, -4.8, -1.4, 1.6)):
            s = y-south_y if outer is ws[1] else north_y-y
            opening(outer, s, 5.9, 1.05, 1.7, j in (1, 4), lintel=False)
        c = (a+b)/2
        for y in (south_y+(north_y-south_y)/3, south_y+2*(north_y-south_y)/3):
            chimney(m, c, y, 10.6, 13.6, .95, 1.6)
    chimney(m, x0+.6, (front+back)/2, 9.6, 14.4, 1.25, 2.1)
    chimney(m, x1-.6, (front+back)/2, 9.6, 14.4, 1.25, 2.1)
    chimney(m, -5.2, -9.2, 11.5, 13.7, .9, 1.2)


def orangery(m):
    # Bay window of the east wing, the arcaded hyphen and the clerestoried hall.
    bay = [(27.4, -5.0), (30.1, -5.0), (30.1, 1.8), (27.4, 1.8)]
    m.prism(bay, BASE, 4.5, stone, cap=False)
    m.quad((30.3, -5.2, 4.5), (30.3, 2.0, 4.5), (27.5, 1.2, 5.8), (27.5, -4.4, 5.8), copper)
    m.tri((27.5, -5.2, 4.5), (30.3, -5.2, 4.5), (27.5, -4.4, 5.8), copper)
    m.tri((30.3, 2.0, 4.5), (27.5, 2.0, 4.5), (27.5, 1.2, 5.8), copper)
    w = m.walls(bay)[1]
    for j in range(3):
        opening(w, w.length*(j+.5)/3, .8, 1.75, 3.1, j == 1, lintel=False)

    link = [(27.4, -13), (35.2, -13), (35.2, -5.4), (27.4, -5.4)]
    shell(m, link, 4.0, membrane, skip=(1, 3))
    hall = [(35.1, -14.7), (51.3, -14.7), (51.3, -6.8), (35.1, -6.8)]
    shell(m, hall, 4.25, gravel, parapet=.55)
    for ring, count in ((link, (2, 0, 2, 0)), (hall, (5, 2, 5, 0))):
        for i, (w, n) in enumerate(zip(m.walls(ring), count)):
            for j in range(n):
                s = w.length*(j+.5)/n
                opening(w, s, -.75, 1.9, 3.75, (2*j+i) % 5 == 2, arch=True)
                if m.detail and ring is hall:
                    w.panel(s, 4.08, 1.8, .42, "beb39e", .33)
    x, y = 43.2, -10.75
    low, high = rectangle(x, y, 13.4, 5.3), rectangle(x, y, 13.7, 5.6)
    m.prism(low, 4.25, 5.45, dark, cap=False)
    hipped(m, high, 5.45, (x-4.2, y), (x+4.2, y), 1.35, slate)
    if m.detail:
        for w in m.walls(low):
            n = round(w.length/1.1)
            for j in range(n+1):
                w.panel(w.length*j/n, 4.3, .1, 1.15, stone, .04)


def museum(m):
    # Surveyed corners fix the outer depth. Three equal ranges are an estimate.
    low, high = -14.8, 14.9
    s1, s2 = low+(high-low)/3, low+2*(high-low)/3
    # Low flat connector between the house and the museum.
    link = [(-20.9, -16.6), (-14.1, -16.6), (-14.1, -6), (-20.9, -6)]
    shell(m, link, 5.0, membrane, skip=(1, 2))
    w = m.walls(link)[0]
    for j, s in enumerate((1.8, 5.0)):
        opening(w, s, 1.4, 1.1, 2.3, j == 0, lintel=False)
    passage = [(-31.8, -9.6), (-20.8, -9.6), (-20.8, s1+.1), (-31.8, s1+.1)]
    shell(m, passage, 4.1, gravel, skip=(1, 2, 3))
    w = m.walls(passage)[0]
    for j in range(4):
        opening(w, 1.4+j*2.75, 1.0, 1.15, 2.1, j == 2, lintel=False)

    # Music room: flat roof and five tall arches on the garden side.
    music = [(-31.8, s1), (-14.1, s1), (-14.1, 6.9), (-31.8, 6.9)]
    shell(m, music, 7.0, gravel, parapet=.35, skip=(1,))
    w = m.walls(music)[2]
    for j in range(5):
        opening(w, w.length*(j+.5)/5, .9, 1.9, 4.9, j in (1, 2), arch=True)
    m.box(-16.4, -3.2, 7.0, 1.5, 1.5, 1.0, red, top=stone, bottom=False)

    # The Byzantine court, under a pitched glass roof.
    court = [(street(s1), s1), (-31.7, s1), (-31.7, s2), (street(s2), s2)]
    shell(m, court, 5.3, gravel, skip=(0, 1, 2))
    x, y = (street(0)-31.7)/2, (s1+s2)/2
    m.box(x, y, 5.3, 10.6, 7.4, .9, stone, bottom=False, top=False)
    hipped(m, rectangle(x, y, 10.6, 7.4), 6.2, (x-2.2, y), (x+2.2, y), 1.9, glass("7f999d"))
    if m.detail:
        for sign in (-1, 1):
            for j in range(6):
                u = -4+8*j/5
                r = max(-2.2, min(2.2, u))
                m.beam((x+u*1.28, y+sign*3.7, 6.24), (x+r, y, 8.14), .06, stone, 4)

    # Three copper-roofed pavilions punctuate the 32nd Street frontage.
    entrance = [(street(low), low), (-42.1, low), (-42.1, s1), (street(s1), s1)]
    shell(m, entrance, 5.9, copper)
    hipped(m, scale(entrance, 1.04, -47.7, (low+s1)/2), 5.9, (-48.6, (low+s1)/2), (-46.8, (low+s1)/2), 2.3, copper)
    east = [(-42.2, low), (-31.7, low), (-31.7, s1), (-42.2, s1)]
    shell(m, east, 4.6, gravel, skip=(2, 3))
    w = m.walls(east)[0]
    for j in range(3):
        opening(w, w.length*(j+.5)/3, .9, 1.15, 2.3, j == 1, lintel=False)
    chimney(m, -42.1, (low+s1)/2, 5.4, 8.4, .9, 1.1)
    north = [(street(s2), s2), (-36.3, s2), (-36.3, high), (street(high), high)]
    shell(m, north, 5.5, copper)
    hipped(m, scale(north, 1.04, -44.2, 10), 5.5, (-48, 10), (-40.4, 10), 2.4, copper)
    corridor = [(-36.4, s2), (-31.8, s2), (-31.8, 14.8), (-36.4, 14.8)]
    shell(m, corridor, 4.3, membrane, skip=(0, 3))
    w = m.walls(north)[2]
    for j in range(4):
        opening(w, w.length*(j+.5)/4, 1.2, 1.15, 2.4, j == 2, lintel=False)
    w = m.walls(corridor)[1]
    for j in range(2):
        opening(w, 4.2+3.4*j, .9, 1.15, 2.2, lintel=False)

    link = [(street(-27.3), -27.3), (-43.6, -27.3), (-43.6, low), (street(low), low)]
    shell(m, link, 4.7, gravel, skip=(0, 2))
    m.box(-49, (low-27.3)/2, 4.7, 2.1, 2.4, .6, stone, top=glass("a8bfc0"), bottom=False)
    for j in range(3):
        m.box(-51.2+2.2*j, low-2.4, 4.7, 1.9, 1.8, .5, stone, top=glass("a8bfc0"), bottom=False)
    w = m.walls(link)[1]
    for j in range(3):
        opening(w, 2+3.6*j, .7, 1.15, 2.4, j == 0, lintel=False)

    library = [(street(-36.3), -36.3), (-37.9, -36.3), (-36, -34.4), (-36, -29.2), (-37.9, -27.3),
               (street(-27.3), -27.3)]
    shell(m, library, 6.0, slate)
    hipped(m, scale(library, 1.03, -45.6, -31.8), 6.0, (-50.4, -31.8), (-40.2, -31.8), 2.5, slate)
    w = m.walls(library)[2]
    opening(w, w.length/2, .3, 1.6, 3.6, True, arch=True)
    # Two tall bow windows face the garden to the south.
    for x, lit in ((-48.2, False), (-41.1, True)):
        ring = [(x-1.6, -36.25), (x-1.05, -37.0), (x+1.05, -37.0), (x+1.6, -36.25)]
        m.prism(ring, BASE, .1, red, cap=stone)
        m.prism(ring, .1, 4.9, stone, cap=copper)
        for i, w in enumerate(m.walls(ring)[:3]):
            opening(w, w.length/2, .45, w.length-.3, 4.0, lit and i == 1, lintel=False)

    # Street face on 32nd Street: a sheltered doorway and sparsely placed windows.
    def western(ring, y):
        w = m.walls(ring)[-1]
        a, b = w.a[1], w.b[1]
        return w, w.length*(y-a)/(b-a)
    w, s = western(entrance, (low+s1)/2)
    w.panel(s, 0, 2.7, 3.9, stone, .05)
    w.arch(s, 0, 1.6, 3.1, "3c4a47", .09, 8 if m.detail else 4)
    w.box(s, 3.7, 3.1, .7, .3, stone, .3)
    if m.detail:
        w.box(s, -.45, 3.2, 1.2, .45, stone, .6)
    m.light(*w.xy(s, .8), 3.3, 2.4, "ffce91")
    for ring, ys in ((entrance, (-12.8, -6.9)), (north, (7.2, 10, 12.7)), (library, (-34.2, -31.8, -29.4))):
        for j, y in enumerate(ys):
            w, s = western(ring, y)
            opening(w, s, 1.3, 1.15, 2.3, ring is not library and j == 1)


def galleries(m):
    """Eight overlapping glass drums around a round court that is open to the sky."""
    cx, cy, pitch = -33.7, 32.1, 6.4
    centres = [(j*pitch, k*pitch) for j in (-1, 0, 1) for k in (-1, 0, 1) if j or k]

    def outline(r, n):
        """One scalloped perimeter with exact valleys, never eight crossing walls."""
        points = []
        for a, b in centres:
            for i in range(n):
                t = tau*i/n
                p = (a+r*cos(t), b+r*sin(t))
                if max(map(abs, p)) > pitch and all(hypot(p[0]-u, p[1]-v) > r-1e-6 for u, v in centres if (u, v) != (a, b)):
                    points.append(p)
        valley = pitch+sqrt(r*r-pitch*pitch/4)
        for s in (-1, 1):
            for t in (-pitch/2, pitch/2):
                points += [(t, s*valley), (s*valley, t)]
        return [(cx+x, cy+y) for x, y in sorted(points, key=lambda p: atan2(p[1], p[0]))]

    n = 24 if m.detail else 12
    inner = circle(cx, cy, 2.45, 16 if m.detail else 10)
    m.prism(outline(3.72, n), BASE, -.1, stone, cap=False)
    m.prism(outline(3.55, n), -.1, 3.45, glass("56676a"), cap=False)
    m.prism(outline(3.95, n), 3.45, 4.05, bronze, cap=False)
    m.cap(outline(3.95, n), 4.05, "a3a49c", [inner])
    # The court has a glazed inner face, a shallow pool and one low jet.
    back = inner[::-1]
    m.sides(back, .75, back, 3.45, glass("56676a"))
    m.sides(back, 3.45, back, 4.05, bronze)
    m.cap(inner, .75, water("4f8f9f"))
    if m.detail:
        jet(m, cx, cy, .77, 1.2)
    for i, (a, b) in enumerate(centres):
        x, y = cx+a, cy+b
        m.column(x, y, 4.05, 3.05, .18, bronze, 20 if m.detail else 10, cap=False)
        m.dome(x, y, 4.23, 3.0, .95, "a3aba6", 20 if m.detail else 10, 4 if m.detail else 2)
        # Stout marble-clad columns stand just outside each curved glass wall.
        facing = atan2(b, a)
        corner = bool(a and b)
        for t in ((-1.2, -.4, .4, 1.2) if corner else (-.4, .4)):
            u, v = x+3.4*cos(facing+t), y+3.4*sin(facing+t)
            m.column(u, v, -.1, .46, 3.55, "d9cdb4", 8 if m.detail else 5, cap=False)
        # A few softly lit cases, at the same places in both levels.
        if i in (1, 4, 6):
            p, q = [(x+3.62*cos(facing+t), y+3.62*sin(facing+t)) for t in (-.2, .2)]
            w = m.wall(p, q)
            w.panel(w.length/2, .3, w.length*.9, 2.7, warm("5f6a68"), .03)
    # Four white rooflights sit between the shallow domes and the court.
    for a in (-1, 1):
        for b in (-1, 1):
            m.dome(cx+a*pitch/2, cy+b*pitch/2, 4.05, .72, .42, "e8e9e4", 10 if m.detail else 6, 2)
    glazed = [(-34.6, 14.8), (-32.0, 14.8), (-32.0, 22.4), (-34.6, 22.4)]
    m.prism(glazed, BASE, 0, stone, cap=False)
    m.prism(glazed, 0, 3.0, glass("56676a"), cap=False)
    m.prism([(x+(.15 if x > -33 else -.15), y) for x, y in glazed], 3.0, 3.35, bronze, cap=gravel)


def build(m):
    house(m)
    orangery(m)
    museum(m)
    galleries(m)
