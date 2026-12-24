"""Second Empire corner building at 7th and G: brick, iron hoods, slate mansard."""
from math import cos, sin, pi
from art import ashlar, brick, glass, metal, shingle, standing_seam, warm

PLACE = dict(
    name='700 7th Street NW',
    at=[-77.022189, 38.8986307],
    angle=0,
    group='building',
    detail=62,
    replace=[[0, 0, 4, 4]],
    view=[0, -.4, 7.6, 20.05, 57, -33],
)

W, E, S, N = -10.76, 10.38, -3.2, 3.67      # brick envelope
SHOP, BAND, EAVE, DECK, ROOF, TOP = 3.3, 5.1, 12.05, 13.4, 16.12, 16.64
SLOPE = .86                                 # mansard set-back at the roof edge
BAYS = (1.8, 4.52, 7.4, 10.4, 13.08, 16.1, 19.05)
STACKS = (5.96, 14.62)

red = brick("a9523f")
party = brick("96493b")
iron = "30312f"
cream = "ddd2bb"
slate = shingle("8c9a93")
dark = glass("33434c")
shade = glass("8d999a")
room = warm("4b5558")


def hooded(w, s, z, h, pane):
    """Narrow sash beneath a bracketed iron hood."""
    if not w.model.detail:
        w.panel(s, z, 1.16, h, pane, .05)
        w.panel(s, z+h, 1.6, .42, iron, .16)
        return
    w.panel(s, z-.06, 1.24, h+.14, iron, .045)
    w.panel(s, z+.06, .98, h-.06, pane, .075)
    w.panel(s, z+h*.49, 1.0, .075, iron, .1)
    w.box(s, z-.16, 1.36, .24, .13, iron, .12)
    w.box(s, z+h+.04, 1.52, .26, .3, iron, .13)
    w.box(s, z+h+.34, 1.74, .4, .1, iron, .2)
    w.box(s, z+h+.44, .42, .24, .15, iron, .14)
    for e in (-.74, .74):
        w.box(s+e, z+h-.27, .17, .25, .32, iron, .125)


def arched(w, s, z, width, h, back, pane, n):
    """Round-headed dormer running back into the slate."""
    m, r = w.model, width/2
    edge = [(s+r, z)]+[(s+r*cos(pi*i/n), z+h-r+r*sin(pi*i/n)) for i in range(n+1)]+[(s-r, z)]
    for (a, b), (c, d) in zip(edge, edge[1:]):
        m.quad(w.pt(a, b, .07), w.pt(a, b, -back), w.pt(c, d, -back), w.pt(c, d, .07), iron)
    w.arch(s, z, width, h, iron, .07, n)
    w.arch(s, z+.13, width-.42, h-.34, pane, .1, n)
    if m.detail:
        w.panel(s, z+h*.46, width-.42, .07, iron, .13)


def mansard(m):
    a, b, c, d = (W, S), (E, S), (E, N), (W, N)
    y, x, low = S+SLOPE, E-SLOPE, ROOF-.2
    m.quad((*a, DECK), (*b, DECK), (x, y, ROOF), (W, y, ROOF), slate)
    m.quad((*b, DECK), (*c, DECK), (x, N, low), (x, y, ROOF), slate)
    m.quad((*c, DECK), (*d, DECK), (W, N, low), (x, N, low), party)
    m.quad((*d, DECK), (*a, DECK), (W, y, ROOF), (W, N, low), party)
    m.quad((W, y, ROOF), (x, y, ROOF), (x, N, low), (W, N, low), standing_seam("a5544c"))
    # A narrow dark curb gives the roof the same edge at both scales.
    m.beam((W, y, ROOF), (x, y, ROOF), .09, iron, 4)
    m.beam((x, y, ROOF), (x, N, low), .09, iron, 4)


def stack(m, x, width, depth, flues):
    y = S+depth/2-.04
    m.box(x, y, DECK, width, depth, TOP-.2-DECK, red, bottom=False)
    m.box(x, y, TOP-.42, width+.2, depth+.2, .22, party)
    m.box(x, y, TOP-.2, width+.26, depth+.26, .2, "77736a")
    if m.detail:
        w = m.wall((x-width/2, S-.04), (x+width/2, S-.04))
        step = width/flues
        for j in range(flues):
            w.arch(step*(j+.5), DECK+1.0, step*.55, 1.52, "7c3a2f", .02, 5)


def storefront(m):
    """Street floor with the entrance cut under the corner of the brickwork."""
    cut, inner = 8.55, -1.35
    plan = [(W, S+.12), (cut, S+.12), (cut, inner), (E-.12, inner), (E-.12, N), (W, N)]
    m.prism(plan, -2.8, SHOP, "4a4844", cap=False)
    m.quad((cut, inner, SHOP), (E, inner, SHOP), (E, S, SHOP), (cut, S, SHOP), "d9d0bd")
    m.box((cut+E)/2, (inner+S)/2, -2.8, E-cut, inner-S, 2.86, "aaa498", bottom=False)
    m.box(E-.16, S+.16, .06, .3, .3, SHOP-.06, iron)
    m.box(cut+.02, S+.16, .06, .22, .3, SHOP-.06, "b43a34")
    south, turn, back, east = m.walls(plan)[:4]
    back.panel(back.length/2, .1, 1.25, 2.5, room, .05)
    lengths = (2.25, 2.25, 2.25, 2.05, 1.25, 1.65, 2.35, 2.5, 2.35)
    lights = (0, 1, 0, 0, 1, 0, 1, 0, 1)
    s = .22
    for j, (length, on) in enumerate(zip(lengths, lights)):
        z = .12 if j == 4 else .68
        south.panel(s+length/2, z, length-.14, 2.62-z, room if on else dark, .05)
        s += length+.02
    for j in range(2):
        east.panel(1.35+2.35*j, .68, 2.1, 1.94, room if j else dark, .05)
    if m.detail:
        for j in range(18):
            south.panel(.22+1.05*(j+.5), 2.74, .94, .32, "687072", .05)
        south.box(4.6, -.4, 9.0, .1, .98, ashlar("a99b83"), .05)
        south.box(14.9, -.4, 8.7, .1, .98, ashlar("a99b83"), .05)
    # Shallow metal canopy along G Street, returning around the corner.
    m.box((W+E)/2+.24, S-.27, SHOP-.13, E-W+.48, .58, .15, iron)
    m.box(E+.24, (S+N)/2, SHOP-.13, .48, N-S, .15, iron)


def build(m):
    storefront(m)
    shell = [(W, S), (E, S), (E, N), (W, N)]
    south, east, north, west = m.walls(shell)
    for w, face in ((south, cream), (east, cream), (north, party), (west, party)):
        w.panel(w.length/2, SHOP, w.length, BAND-SHOP, face, 0)
    m.sides(shell, BAND, shell, DECK, red)
    m.box((W+E)/2+.05, S-.06, BAND-.17, E-W+.1, .26, .17, cream)
    m.box(E+.06, (S+N)/2, BAND-.17, .26, N-S, .17, cream)
    if m.detail:
        for z in (3.95, 4.28):
            south.box(south.length/2, z, south.length+.1, .16, .1, cream, .06)
            east.box(east.length/2, z, east.length, .16, .1, cream, .06)
        south.box(10.3, 4.42, 3.7, .24, .17, cream, .12)

    # The same rooms remain occupied in the overview.
    for z, h, on in ((5.2, 2.2, (1, 4)), (8.85, 2.15, (2, 6))):
        for j, s in enumerate(BAYS):
            blind = z > 8 and j in (0, 1, 3)
            hooded(south, s, z, h, room if j in on else shade if blind else dark)
        for j in range(3):
            hooded(east, 1.2+2.22*j, z, h, room if j == (2 if z > 8 else 0) else dark)

    # Entablature stays within the surveyed roof overhang.
    for z, h, out in ((EAVE, .5, .13), (EAVE+.5, .5, .24), (EAVE+1.0, .35, .56)):
        m.box((W+E+out)/2, S-out/2+.05, z, E-W+out, out+.1, h, iron)
        m.box(E+out/2-.05, (S+N)/2, z, out+.1, N-S, h, iron)
    if m.detail:
        for j in range(42):
            south.box(.25+j*.5, EAVE+.79, .2, .24, .21, "45443f", .34)
        for j in range(14):
            east.box(.25+j*.49, EAVE+.79, .2, .24, .21, "45443f", .34)

    mansard(m)
    n = 8 if m.detail else 4
    for j, s in enumerate(BAYS):
        if j != 3:
            arched(south, s, DECK+.08, 1.3, 2.05, .72, room if j == 4 else dark, n)
    # Taller central dormer with its little round light.
    s = BAYS[3]
    south.box(s, DECK+.08, 1.34, .95, 1.86, iron, -.4)
    south.arch(s, DECK+.2, .88, 1.55, dark, .1, n)
    arched(south, s, DECK+1.62, 1.14, 1.46, .95, shade, n)
    if m.detail:
        south.box(s, DECK+1.87, 1.68, .5, .13, iron, -.08)

    # One broad paired dormer faces 7th Street.
    s = east.length/2
    east.box(s, DECK+.08, 2.5, .98, 2.02, iron, -.42)
    east.box(s, DECK+2.1, 2.86, 1.2, .24, iron, -.4, top="60645f")
    for e, pane in ((-.56, dark), (.56, room)):
        east.arch(s+e, DECK+.3, .8, 1.62, pane, .1, n)

    for s in STACKS:
        stack(m, W+s, 1.55, .92, 2)
    stack(m, W+.42, .8, .85, 1)

    # Rooftop features seen in the District's vertical photographs.
    m.box(-9.02, 1.32, 15.85, 1.55, 1.8, .42, "5d625f", top=glass("53646b"))
    if m.detail:
        for e in (-.38, .38):
            m.box(-9.02+e, 1.32, 16.27, .07, 1.8, .05, "a4a8a4")
        m.box(-9.02, 1.32, 16.27, 1.55, .07, .05, "a4a8a4")
        m.column(1.25, 3.3, 15.85, .13, .5, metal("9b9e9a"), 7)
    for x in (-7.7, -.42, 7.05):
        m.beam((x, -1.2, 16.05), (x, -2.75, 16.5), .045, iron, 4)
        m.box(x, -2.86, 16.42, .5, .26, .18, iron)
    m.beam((8.9, 2.35, 15.95), (10.1, 2.35, 16.5), .045, iron, 4)
    m.box(10.2, 2.35, 16.42, .26, .5, .18, iron)
    m.light(9.5, -2.3, 2.9, 4.5, "ffc285")
