"""Grand Hotel, Ballard Estate. Two stone street fronts meet at a round corner tower."""
from math import cos, sin, radians, hypot
from art import ashlar, glass, metal, circle, edges, window, clay

# Local frame: +X is the outward side of the northeast front, turned 36.6 degrees.
RING = [(.4, -16.2), (18.1, -16.2), (18.1, 14.57), (10.03, 20.15), (-16.2, 10.2),
        (-16.2, -.2), (-11.6, -.2), (-11.6, -10.4), (-1.2, -10.4), (-1.2, 1.95),
        (6.5, 1.95), (6.5, -5.4), (.4, -5.4)]
TX, TY, TR = 13.5, 16.5, 4.6      # corner tower
FACE = 55.5                       # its outward direction, due north on the map

PLACE = dict(name="Grand Hotel", at=[72.840844, 18.936136], angle=36.6,
             group="attraction", view=[5, 6, 10, 19.05, 57, 158], detail=54,
             replace=[RING],
             lot=dict(ground=[(-.6, -17.2), (18.3, -17.2), (18.3, 16.5), (16.6, 21.0),
                              (12.6, 21.8), (-17.2, 10.95), (-17.2, -1.2), (-12.6, -1.2),
                              (-12.6, -11.4), (-.6, -11.4)], surface="plaza"))

STONE = ashlar("776a60")
WHITE = "efede4"
SHADE = "d5d2c8"
BLUE = "2b80c8"
PLINTH = "35343a"
PANE = glass("4b5b64")
IRON = metal("33353a")
TILE = clay("98583f")
PINK = "c98a78"


def offset(ring, d):
    """Mitred outline, positive outward."""
    out = []
    for i, (x, y) in enumerate(ring):
        (a, b), (c, e) = ring[i-1], ring[(i+1) % len(ring)]
        l, k = hypot(x-a, y-b), hypot(c-x, e-y)
        n, p = ((y-b)/l, (a-x)/l), ((e-y)/k, (x-c)/k)
        t = d/(1+n[0]*p[0]+n[1]*p[1])
        out.append((x+t*(n[0]+p[0]), y+t*(n[1]+p[1])))
    return out


def band(m, z, h, d, tint):
    m.prism(offset(RING, d), z, z+h, tint, bottom=True)
    m.column(TX, TY, z, TR+d, h, tint, 32)
    m.cap(circle(TX, TY, TR+d, 32)[::-1], z, tint)


def pane(seed):
    """The same few occupied rooms at both detail levels."""
    return window("b9a888") if (seed*7+seed*seed*3) % 17 < 3 else PANE


def curved(m, turn, z, w, h, tint, out):
    """A panel that follows the tower wall. Positive turn is toward the portico."""
    r = TR+out
    a, half = radians(FACE+turn), w/r/2
    def at(t, up):
        return TX+r*cos(a+t), TY+r*sin(a+t), up
    for i in range(3):
        t, u = half*(2*i/3-1), half*(2*(i+1)/3-1)
        m.quad(at(t, z), at(u, z), at(u, z+h), at(t, z+h), tint)


def tower_window(m, turn, z, w, h, seed, hood=False):
    curved(m, turn, z-.28, w+.75, h+.58, WHITE, .06)
    curved(m, turn, z, w, h, pane(seed), .1)
    if m.detail:
        curved(m, turn, z, .09, h, WHITE, .13)
        curved(m, turn, z+h*.62, w, .09, WHITE, .13)
        a = radians(FACE+turn)
        x, y = TX+(TR+.1)*cos(a), TY+(TR+.1)*sin(a)
        m.box(x, y, z-.38, .34, w+.95, .16, WHITE, a)
        if hood:
            m.box(x, y, z+h+.32, .55, w+1.15, .22, WHITE, a)


def tower(m):
    m.column(TX, TY, 0, TR, 17.2, STONE, 32, cap=False)
    m.column(TX, TY, 17.2, TR+.08, .95, BLUE, 32, cap=False)
    # Blank name frieze.
    m.column(TX, TY, 18.15, TR+.13, 1.75, WHITE, 32, cap=False)
    m.column(TX, TY, 19.9, TR, 2.45, BLUE, 32, cap=False)
    m.column(TX, TY, 19.9, TR+.2, .16, WHITE, 32)
    m.column(TX, TY, 22.35, TR+.12, .3, WHITE, 32)
    # Open lantern: twelve piers under a deep ring and a low blue drum.
    for i in range(12):
        a = radians(FACE+15+30*i)
        m.box(TX+(TR-.22)*cos(a), TY+(TR-.22)*sin(a), 22.65, .42, .72, 1.4, WHITE, a, top=False, bottom=False)
    m.cap(circle(TX, TY, TR+.75, 32)[::-1], 24.05, SHADE)
    m.lathe(TX, TY, [(TR+.75, 24.05), (TR+.75, 24.4), (TR+.05, 24.62)], WHITE, 32)
    m.column(TX, TY, 24.62, TR+.05, .72, BLUE, 32, cap=False)
    m.column(TX, TY, 25.34, TR+.15, .2, WHITE, 32, cap="c9c7be")

    for i in range(12):
        turn = -165+30*i
        if abs(turn) < 125:
            curved(m, turn*.8, 20.75, .82, .92, WHITE, .05)
            if m.detail:
                for s in (-1, 0, 1):
                    curved(m, turn*.8+s*2.9, 20.86, .12, .7, "72828a", .08)
    # The stair windows climb round the drum.
    tower_window(m, 0, 6.45, 1.35, 2.45, 2, True)
    for turn, z, seed in ((-41, 10.75, 4), (0, 10.25, 5), (41, 9.1, 9)):
        tower_window(m, turn, z, 1.25, 2.1, seed)
    for turn, seed in ((-44, 3), (0, 7), (44, 11)):
        tower_window(m, turn, 14.55, 1.2, 1.65, seed)
        curved(m, turn, 16.3, .42, .62, WHITE, .2)

    # Pink arched entrance on the street side, a low arch and a small window.
    def portal(turn, w, h, rings):
        a = radians(FACE+turn)
        x, y = TX+(TR-.02)*cos(a), TY+(TR-.02)*sin(a)
        ca, sa = cos(a+radians(90)), sin(a+radians(90))
        wall = m.wall((x-ca*2, y-sa*2), (x+ca*2, y+sa*2))
        for grow, tint, out in rings:
            wall.arch(2, .12, w+grow, h+grow/2, tint, out, 10 if m.detail else 6)
        return wall
    door = portal(-37, 1.45, 3.75, ((1.7, WHITE, .1), (1.05, PINK, .16), (0, WHITE, .22)))
    door.panel(2, .4, 1.4, 2.55, "4d4744", .26)
    door.box(2, 0, 2.2, 1.0, .3, WHITE, .3)
    m.light(*door.xy(2, 1), 2.6, 4.5, "ffcf94")
    if m.detail:
        for s in (-.68, -.34, 0, .34, .68):
            door.panel(2+s, .4, .06, 2.55, WHITE, .3)
        for z in (.95, 1.6, 2.25):
            door.panel(2, z, 1.4, .06, WHITE, .3)
        door.box(2, 4.0, .42, .35, .85, WHITE, .2)
    portal(2, 1.3, 2.1, ((.75, WHITE, .1), (0, PANE, .17)))
    tower_window(m, 38, 1.9, .95, 1.75, 6)


def awning(m, wall, s, w):
    """Blue and white canvas in five strips."""
    for i in range(5):
        a, b = s-w/2+w*i/5, s-w/2+w*(i+1)/5
        tint = WHITE if i % 2 else BLUE
        m.quad(wall.pt(a, 2.85, .95), wall.pt(b, 2.85, .95), wall.pt(b, 3.85, .12), wall.pt(a, 3.85, .12), tint)
        if m.detail:
            m.quad(wall.pt(a, 2.6, .95), wall.pt(b, 2.6, .95), wall.pt(b, 2.85, .95), wall.pt(a, 2.85, .95), tint)
    for s1, order in ((s-w/2, 1), (s+w/2, -1)):
        tri = [wall.pt(s1, 3.85, .12), wall.pt(s1, 2.85, .12), wall.pt(s1, 2.85, .95)][::order]
        m.tri(*tri, BLUE)


def balcony(m, wall, s, z, w, depth):
    wall.box(s, z, w, depth, .2, WHITE, depth/2)
    wall.box(s, z+1.12, w, .07, .07, IRON, depth-.06)
    if not m.detail:
        return
    n = round(w/.3)
    for i in range(n+1):
        wall.panel(s-w/2+.03+(w-.06)*i/n, z+.2, .045, .93, IRON, depth-.05)
    for e in (-1, 1):
        wall.box(s+e*(w/2-.04), z+1.12, .07, depth-.1, .07, IRON, depth/2)


def opening(m, wall, s, z, w, h, seed, hood=False, sill=True):
    wall.panel(s, z-.22*sill, w+.7, h+.3+.22*sill, WHITE, .06)
    wall.panel(s, z, w, h, pane(seed), .11)
    if m.detail:
        wall.panel(s, z, .08, h, WHITE, .14)
        wall.panel(s, z+h*.7, w, .08, WHITE, .14)
        if sill:
            wall.box(s, z-.34, w+.9, .32, .16, WHITE, .12)
        if hood:
            wall.box(s, z+h+.3, w+1.05, .5, .22, WHITE, .2)


def front(m, wall, tower_first, porch, seed):
    """A plain end bay on each side of five balconied bays."""
    end, n = 4.5, 5
    step = (wall.length-2*end)/n
    centres = [end/2] + [end+step*(i+.5) for i in range(n)] + [wall.length-end/2]
    mid, run = wall.length/2, n*step
    order = centres if tower_first else centres[::-1]
    for i, s in enumerate(order):
        k = seed+i*5
        if i != porch:
            wall.panel(s, .75, 2.55, 3.75, WHITE, .06)
            wall.panel(s, 1.15, 1.75, 2.35, pane(k), .1)
            awning(m, wall, s, 2.2)
            if m.detail:
                for j in range(-2, 3):
                    wall.panel(s+j*.35, 1.15, .06, 2.35, WHITE, .14)
        if i in (0, n+1):
            opening(m, wall, s, 6.5, 1.35, 2.4, k+1, True)
            opening(m, wall, s, 10.1, 1.35, 2.3, k+2)
            opening(m, wall, s, 14.55, 1.35, 1.7, k+3)
        else:
            opening(m, wall, s, 5.75, 1.3, 2.9, k+1, True, False)
            opening(m, wall, s, 9.8, 1.25, 2.85, k+2, False, False)
            opening(m, wall, s, 14.05, 1.25, 2.2, k+3, False, False)
            balcony(m, wall, s, 9.6, 2.35, .95)
            if m.detail:
                for e in (-.75, .75):
                    wall.box(s+e, 9.17, .28, .65, .43, WHITE, .33)
        if m.detail:
            wall.box(s, 16.35, .38, .3, .6, WHITE, .12)
    balcony(m, wall, mid, 5.35, run, 1.15)
    balcony(m, wall, mid, 13.75, run, 1.1)
    # Scrolled pilaster heads mark the bay divisions under the cornice.
    for i in range(n+1):
        wall.box(end+i*step, 15.75, .42, .34, 1.45, WHITE, .14)
    if m.detail:
        for z, out in ((4.93, .52), (13.33, .5)):
            count = round(wall.length/.82)
            for i in range(count):
                wall.box((i+.5)*wall.length/count, z, .26, .6, .42, WHITE, out, top=False)
        for s in (end-.35, wall.length-end+.35):
            wall.box(s, .7, .15, .15, 16.3, "8d6656", .16)
    if porch is not None:
        s = order[porch]
        wall.panel(s, .15, 3.7, 3.55, "3d302a", .09)
        wall.panel(s, .5, 1.5, 2.6, window("a98a5e"), .14)
        for e in (-2.15, 2.15):
            wall.box(s+e, 0, .5, .5, 3.75, WHITE, 2.1)
        for i in range(3 if m.detail else 1):
            wall.box(s, 0, 3.5, 1.5-.4*i, .15*(i+1), "8d6f61", .75-.2*i)
        wall.box(s, 3.75, 5.9, 2.75, .55, WHITE, 1.37)
        # Blank name board and dark frame.
        wall.box(s, 4.3, 4.3, .2, .95, "5e4438", 2.05)
        wall.panel(s, 4.4, 4.1, .75, WHITE, 2.18)
        m.light(*wall.xy(s, 1.5), 3.4, 6, "ffcf94")


def back(m, wall, seed):
    """Unseen rear and court walls carry a plain, estimated window grid."""
    n = int(wall.length/3.4)
    for i in range(n):
        for f, z in enumerate((1.5, 6.5, 10.1, 14.5)):
            s = wall.length*(i+.5)/n
            if m.detail:
                wall.panel(s, z-.2, 1.5, 2.05, WHITE, .05)
            wall.panel(s, z, 1.1, 1.65, pane(seed+i*4+f), .09)


def build(m):
    m.prism(RING, 0, 17.2, STONE, cap=False)
    for i, wall in enumerate(m.walls(RING)):
        if i == 1:
            front(m, wall, False, None, 3)
        elif i == 3:
            front(m, wall, True, 1, 40)
        elif i != 2 and wall.length > 4:
            back(m, wall, 80+i*9)
    band(m, 0, .62, .07, PLINTH)
    band(m, 4.8, .14, .16, WHITE)
    band(m, 5.32, .24, .62, WHITE)
    m.prism(offset(RING, .1), 4.94, 5.32, WHITE, cap=False)
    m.column(TX, TY, 4.94, TR+.1, .38, WHITE, 32, cap=False)
    band(m, 13.0, .5, .14, WHITE)
    band(m, 13.5, .3, .45, WHITE)
    band(m, 16.95, .25, .2, WHITE)
    if m.detail:
        for i in range(-5, 6):
            a = radians(FACE+i*10.4)
            m.box(TX+(TR+.28)*cos(a), TY+(TR+.28)*sin(a), 4.94, .5, .26, .38, WHITE, a, top=False)
    # Cornice, white parapet and a low tiled roof set back behind it.
    m.prism(offset(RING, .55), 17.2, 17.5, WHITE, bottom=True)
    m.prism(offset(RING, .08), 17.5, 18.6, WHITE, cap="c4beb2")
    m.prism(offset(RING, -1.3), 18.6, 19.25, WHITE, cap=False)
    eaves = offset(RING, -.75)
    m.prism(eaves, 19.25, 19.42, WHITE, bottom=True)
    m.prism(eaves, 19.42, 21.1, TILE, roof=offset(RING, -4.4), cap=TILE)
    tower(m)
    # Slim blank blade sign on the northeast pier.
    m.box(18.0, 15.5, 6.1, .3, .55, 6.2, "a52f35", 0)
