"""Ivory precast bands beside a clear lift-lobby shaft, under an open plant deck.

Local axes follow the survey bearing. Roof levels are lidar returns above the
11.3 m street grade. Bays, fittings and the rear elevation are estimates.
"""
from art import clear_glass, glass, metal, rectangle, warm, window

PLACE = dict(name="Othmer Residence Hall", at=[-73.9863408, 40.6951344], angle=-2.75,
             group="tower", order=168, detail=84, view=[0, -2, 32, 18.78, 57, -44],
             anchor=[0, 0, 61.3], replace=[[-1.8, -.4, 9, 9]])

W, E, SHAFT = -18.25, 15.0, 19.4          # west wall, end of the slab, glass shaft
SOUTH, SCREEN, NORTH, REAR = -10.1, -3.6, 6.95, 8.0
SOFFIT, SLAB, DECK, TOP = 4.9, 50.7, 55.2, 59.1
FLOORS = 16
RISE = (SLAB-SOFFIT)/FLOORS

IVORY, JOINT, SHADE = "f7ecd8", "cdc2b1", "ded4c4"
PANE, SLIM, BLIND = glass("5d7676"), glass("7f9896"), glass("adc0b8")
SHAFT_GLASS, FRAME, ALLOY = glass("8fb0ae"), metal("35474f"), metal("ced4d3")
ROOMS = (window("8a8069"), window("938a78"), window("7c8582"))


def ribbons(m, w, lo, hi, modules, seed):
    """One sheet of dark glass behind projecting spandrels and end piers."""
    width = hi-lo
    mid = (lo+hi)/2
    step = width/modules
    w.panel(mid, SOFFIT, width, SLAB-SOFFIT, PANE, .02)
    for a, b in ((0, lo), (hi, w.length)):
        w.box((a+b)/2, SOFFIT, b-a, .3, SLAB-SOFFIT, IVORY, .15)
    for k in range(FLOORS):
        z = SOFFIT+k*RISE
        w.box(mid, z, width, .3, .56*RISE, IVORY, .15)
        sill, high = z+.56*RISE, .44*RISE
        for j in range(modules):
            x = lo+j*step
            code = (k*k*7+j*j*5+k*j*3+11*j+seed) % 23
            if code < 4:
                w.panel(x+.37*step, sill, .68*step, high, ROOMS[code % 3], .06)
            elif m.detail and code in (6, 9, 13, 17, 20):
                drop = high*(.42+.09*(code % 4))
                w.panel(x+.37*step, sill+high-drop, .68*step, drop, BLIND, .05)
            if m.detail:
                w.panel(x+.87*step, sill, .22*step, high, SLIM, .05)
                for at in (.74, .995):
                    w.panel(x+at*step, sill, .09, high, ALLOY, .1)
    w.box(mid, SLAB-.02, width, .3, .02, IVORY, .15)
    if m.detail:
        # Horizontal panel joints carry each spandrel round the end piers.
        for k in range(1, FLOORS):
            for a, b in ((0, lo), (hi, w.length)):
                w.panel((a+b)/2, SOFFIT+k*RISE, b-a, .09, JOINT, .36)


def blank(m, w, z, top, columns):
    """Fine joints on a windowless precast wall."""
    if not m.detail:
        return
    for k in range(1, FLOORS+1):
        h = SOFFIT+k*RISE
        if z < h < top-.2:
            w.panel(w.length/2, h, w.length, .09, JOINT, .06)
    for j in range(1, columns):
        w.panel(w.length*j/columns, z, .09, top-z, JOINT, .1)


def shaft(m):
    """Lift lobbies behind a continuous curtain wall on three sides."""
    ring = [(13.4, SCREEN), (SHAFT, SCREEN), (SHAFT, REAR), (10.4, REAR), (10.4, -.9), (13.4, -.9)]
    m.prism(ring, -1.2, 59, SHAFT_GLASS, "a09b92")
    # The parapet is a slim metal upstand, not another storey.
    for w in m.walls(ring):
        w.box(w.length/2, 59, w.length, .2, .3, metal("aebbbd"), -.1)
    faces = [(m.wall((E, SCREEN), (SHAFT, SCREEN)), 3, 0),
             (m.wall((SHAFT, SCREEN), (SHAFT, REAR)), 8, 5),
             (m.wall((SHAFT, REAR), (10.4, REAR)), 6, 11)]
    levels = [SOFFIT+k*RISE for k in range(FLOORS+1)]+[DECK]
    for w, bays, seed in faces:
        step = w.length/bays
        for k, z in enumerate(levels):
            high = (levels[k+1] if k+1 < len(levels) else 59)-z
            # A pale slab edge shows through the glass on every landing.
            w.panel(w.length/2, z-.2, w.length, .34, glass("bccdc8"), .03)
            if m.detail:
                w.panel(w.length/2, z+.16, w.length, .09, FRAME, .07)
                w.panel(w.length/2, z+1.05, w.length, .06, glass("b9d0cb"), .035)
            if k < len(levels)-1:
                for j in range(bays):
                    if ((k*37+j*101+seed*13)*(k+3*j+5)) % 19 < 3:
                        w.panel((j+.5)*step, z+.3, step-.2, high-.6, window("7e9189"), .045)
        for j in range(bays+1):
            if m.detail or j in (0, bays):
                w.panel(min(max(j*step, .06), w.length-.06), 0, .12, 59, FRAME, .09)
        if m.detail:
            w.panel(w.length/2, 3.1, w.length, .1, FRAME, .07)
            w.panel(w.length/2, -.3, w.length, .55, SHADE, .1)


def street(m):
    """Glazed common rooms set back behind the front row of piers."""
    back = -8.1
    m.prism([(W, back), (E, back), (E, NORTH-.3), (W, NORTH-.3)], -1.2, SOFFIT, SHADE, cap=False)
    w = m.wall((W, back), (E, back))
    w.panel(w.length/2, .3, w.length-.8, SOFFIT-.75, glass("3d5055"), .04)
    # Occupied lounges alternate with dark study rooms.
    bay = (w.length-.8)/12
    for j in (1, 2, 5, 8, 10):
        w.panel(.4+(j+.5)*bay, .45, bay-.22, SOFFIT-1.2, warm("7d745f"), .07)
    m.quad((W, back, SOFFIT), (E, back, SOFFIT), (E, SOUTH, SOFFIT), (W, SOUTH, SOFFIT), "bdb5a9")
    for j in range(7):
        m.box(W+.42+j*(E-W-.84)/6, SOUTH+.5, -1.2, .75, .75, SOFFIT+1.2, IVORY, top=False, bottom=False)
    if m.detail:
        for j in range(13):
            w.panel(.4+j*bay, .3, .11, SOFFIT-.75, FRAME, .1)
        w.panel(w.length/2, 3.15, w.length-.8, .1, FRAME, .11)
        w.box(w.length-1.6, .1, 1.9, .12, 2.5, metal("6d7a7c"), .12)
    for x in (-13, -2, 9):
        m.light(x, SOUTH+.9, 4.4, 4.2, "ffca90")


def plant(m):
    """Open deck with its frame, four-fan cooling tower and paired tanks."""
    steel = metal("a3aaa8")
    # Occupied top storey, set back from the lower slab.
    m.prism([(W, SCREEN), (13.4, SCREEN), (13.4, NORTH), (W, NORTH)], SLAB, DECK, IVORY, "8d8a83")
    front = m.wall((W, SCREEN), (13.4, SCREEN))
    end = m.wall((13.4, SCREEN), (E, SCREEN))
    n = 15
    step = front.length/n
    front.panel(front.length/2, SLAB+.1, front.length, DECK-SLAB-.1, glass("93b0b0"), .04)
    for j in (2, 3, 7, 12):
        front.panel((j+.5)*step, SLAB+.8, step-.2, 2.5, window("83917f"), .08)
    front.panel(front.length/2, DECK-.12, front.length, .24, metal("8fa1a5"), .09)
    # The same curtain wall continues as a see-through screen round the deck.
    front.panel(front.length/2, DECK+.12, front.length, TOP-DECK-.3, clear_glass("a9cbd2"), .04)
    front.box(front.length/2, TOP-.2, front.length, .2, .2, steel, -.02)
    if m.detail:
        for j in range(n+1):
            front.panel(min(max(j*step, .05), front.length-.05), SLAB+.1, .1, TOP-SLAB-.1, metal("738a91"), .11)
        for z in (SLAB+1.6, SLAB+3.1, DECK+1.4, DECK+2.7):
            front.panel(front.length/2, z, front.length, .08, metal("738a91"), .1)
        end.panel(end.length/2, DECK-.12, end.length, .1, FRAME, .1)
    rear = m.wall((10.4, NORTH), (W, NORTH))
    rear.panel(rear.length/2-.1, SLAB+1.3, rear.length-2.6, 1.7, PANE, .03)
    for j in (1, 4, 8):
        rear.panel(1.2+(j+.45)*2.9, SLAB+1.3, 1.95, 1.7, ROOMS[j % 3], .06)
    if m.detail:
        for j in range(10):
            rear.panel(1.2+j*(rear.length-2.6)/9, SLAB+1.3, .1, 1.7, ALLOY, .08)
    # Rear and west screen walls, one panel thick.
    m.box((W+10.4)/2, NORTH-.15, DECK, 10.4-W, .3, TOP-DECK, IVORY, bottom=False)
    m.box(W+.15, (SCREEN-.8)/2, DECK, .3, -.8-SCREEN, TOP-DECK, IVORY, bottom=False)
    m.box((W-15.3)/2, (NORTH-.3-.8)/2, DECK, -15.3-W, NORTH-.3+.8, TOP-DECK-.05, SHADE, top="a09b92", bottom=False)
    # Beams tie the screens together above the machinery.
    for x in (-11.8, 1.35, 7.35):
        m.box(x, (SCREEN+NORTH)/2, 58.45, .38, NORTH-SCREEN-.5, .38, steel)
    m.box((10.4-15.3)/2, 5.7, 58.47, 25.7, .4, .34, steel)
    m.box((-15.3-11.8)/2, -.95, 58.47, 3.4, .38, .34, steel)

    # Cooling tower footprint from the city's planimetric record.
    x, y, w, d = -5.35, 2.2, 7.5, 4.45
    m.box(x, y-.4, 56.1, 9.1, 5.9, .3, metal("7c8788"))
    m.box(x, y, 56.4, w, d, 4.5, metal("b4bfc0"), top=metal("8d9a9c"), bottom=False)
    m.box(x, y+1.55, 60.9, w, 1.3, .3, metal("a7b5ba"), bottom=False)
    for j in range(4):
        a = x+w*((j+.5)/4-.5)
        m.column(a, y-.75, 60.9, .82, .4, metal("c5cdcc"), 14 if m.detail else 8, cap=metal("39464a"))
        if m.detail:
            for t in (0, 1.05, 2.1):
                m.box(a, y-.75, 61.31, 1.45, .2, .02, metal("8f9c9e"), angle=t, bottom=False)
    if m.detail:
        for wall in m.walls(rectangle(x, y, w, d)):
            for k in range(6):
                wall.panel(wall.length/2, 57+.55*k, wall.length-.5, .2, metal("7f8d90"), .05)
        for a in (-9.4, -5.35, -1.3):
            for b in (-.8, 4.3):
                m.box(a, b, DECK, .25, .25, .9, steel, top=False, bottom=False)

    # Two cedar tanks. Survey returns fix their centres and conical tops.
    for x, y in ((4.45, 3.8), (4.35, -.55)):
        sides = 20 if m.detail else 10
        m.column(x, y, 56.3, 1.9, 3.4, "a98566", sides, cap=False)
        m.column(x, y, 59.7, 2.0, 1.25, "c29d77", sides, 0)
        if m.detail:
            for z in (56.6, 57.2, 57.9, 58.7, 59.4):
                m.column(x, y, z, 1.94, .07, metal("6e6257"), 20, cap=False)
            for a in (-1.1, 1.1):
                m.box(x+a, y, 55.9, .25, 3.6, .4, steel)
                for b in (-1.2, 1.2):
                    m.box(x+a, y+b, DECK, .25, .25, .7, steel, top=False, bottom=False)
    # Roof fittings above the lift shaft.
    m.box(16.5, 4.9, 59, 1.0, 2.0, 1.0, "c3b49d", bottom=False)
    m.column(14.5, 2.9, 59, .11, 2.25, metal("8f999b"), 6)
    m.column(17.5, -1.8, 59, .13, 1.85, metal("8f999b"), 6)


def build(m):
    street(m)
    south, north = SOUTH+.3, NORTH-.3
    m.prism([(W, south), (E, south), (E, SCREEN), (W, SCREEN)], SOFFIT, SLAB, IVORY, "b9a08b")
    m.prism([(W, SCREEN), (10.4, SCREEN), (10.4, north), (W, north)], SOFFIT, SLAB, IVORY, cap=False)
    front = m.wall((W, south), (E, south))
    rear = m.wall((10.4, north), (W, north))
    ribbons(m, front, 1.3, front.length-2.5, 10, 3)
    ribbons(m, rear, 1.2, rear.length-1.4, 9, 14)
    blank(m, m.wall((E, south), (E, SCREEN)), SOFFIT, SLAB, 1)
    blank(m, m.wall((W, north), (W, south)), SOFFIT, SLAB, 1)
    # Low parapet round the southern roof.
    m.box((W+E)/2, SOUTH+.18, SLAB, E-W, .36, .6, IVORY, bottom=False)
    for x in (W+.18, E-.18):
        m.box(x, (SOUTH+.36+SCREEN-.12)/2, SLAB, .36, SCREEN-SOUTH-.48, .6, IVORY, bottom=False)
    if m.detail:
        m.box((W+E)/2, SOUTH+.75, SLAB, E-W-.8, .7, .04, "887a70", bottom=False)
        for x in (-10, 5, 12):
            m.column(x, -6.9, SLAB, .2, .14, "5f5a55", 8)
    shaft(m)
    plant(m)
    # Blank fabric banner by the entrance.
    m.wall((E, SCREEN), (SHAFT, SCREEN)).box(.95, 6.6, 1.5, .06, 5, "573093", .35)
