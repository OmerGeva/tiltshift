"""Phillips Building, 234-246 First Street. Local metres. See source.json.

+X faces First Street and +Y faces Tehama Street. Heights are survey
elevations less BASE, the map's ground at the middle of the footprint.
"""
from art import Paint, edges, glass, lit, metal, window

W, D = 27.61, 11.5          # half length and half depth of the footprint
FACE = .35                  # pilasters stand this far off the wall
ROOF, COPING, SOUTH = 23.35, 25.75, 24.2
SILLS = (7.6, 12.0, 16.0, 20.0)
HEADS = (11.0, 14.9, 18.9, 22.65)
BAY = 2*W/10                # ten column bays along Tehama Street

WALL, PIER, TRIM = "716e66", "827f75", "979387"
BASE, SHADOW, STEEL = "5e5c55", "454340", metal("35383a")
PANE, ROOM = glass("5d6d74"), window("d9b27c")
GRAVEL, DECK, UNIT = "a9aaa4", "b7b0a2", metal("a3aaab")

PLACE = dict(name="Phillips Building", at=[-122.39566638, 37.78774562], angle=44.853,
             group="building", order=96, view=[4, 0, 11, 18.55, 54, 258], detail=60,
             anchor=[0, 0, 29.5],
             replace=[[(-27.75, -11.65), (27.75, -11.65), (27.75, 11.65), (-27.75, 11.65)]])


def build(m):
    shell(m)
    first_street(m)
    tehama_street(m)
    south_wall(m)
    roof(m)


def occupied(bay, floor, side):
    """The same few rooms stay lit at both levels of detail."""
    return (bay*7+floor*5+side*3+bay*floor) % 9 in (0, 4)


def sash(m, wall, s, z, w, h, on, cols=4, rows=3, rise=0, out=.05):
    """An industrial steel window, optionally with a segmental head."""
    n = 6 if rise else 1
    paint = ROOM if on else PANE
    if on:
        # Only part of a large opening is lit, the rest stays dark.
        wall.panel(s, z, w, h, PANE, out)
        part = max(1, cols//2)/cols
        wall.panel(s-w*(1-part)/2, z+h/rows, w*part, h*(rows-1)/rows, paint, out+.03)
    else:
        wall.panel(s, z, w, h, paint, out)
    def top(t):
        return h+rise*(1-(2*t-1)**2)
    if rise:
        for i in range(n):
            a, b = i/n, (i+1)/n
            m.quad(wall.pt(s+(a-.5)*w, z+h, out), wall.pt(s+(b-.5)*w, z+h, out),
                   wall.pt(s+(b-.5)*w, z+top(b), out), wall.pt(s+(a-.5)*w, z+top(a), out), PANE)
    if m.detail:
        for i in range(1, cols):
            wall.panel(s+w*(i/cols-.5), z, .09, top(i/cols), STEEL, out+.06)
        for j in range(1, rows+bool(rise)):
            wall.panel(s, z+h*j/rows-.045, w, .09, STEEL, out+.06)


def shell(m):
    x, y = W-FACE, D-FACE
    t = .4
    m.box(x-t/2, 0, -3, t, 2*D-.7, COPING+3, WALL, bottom=False)
    m.box(1.69, y-t/2, -3, 2*x-t-3.38-.02, t, COPING+3, WALL, bottom=False)
    m.box(-.2, -D+t/2, -3, 2*W-.8+.35, t, SOUTH+3, PIER, bottom=False)
    m.box(-W+t/2, -3.0, -3, t, 16.2, SOUTH+3, PIER, bottom=False)
    # The parapet returns at full height around the southeast corner.
    m.box(25.3, -D+t/2+.01, SOUTH-.1, 3.1, t, COPING-SOUTH+.1, PIER, bottom=False)
    # Stair bay at the west end of Tehama Street.
    m.box(-W+1.88, 8.08, -3, 3.76, 6.14, 26.45+3, WALL, top=GRAVEL, bottom=False)
    m.cap([(-W+.2, -D+.2), (x-.2, -D+.2), (x-.2, y-.2), (-W+.2, y-.2)], ROOF, GRAVEL)


def pilaster(m, wall, s, w, top, crown):
    """Fluted shaft, stepped Deco capital and a block above the coping."""
    wall.box(s, 7.1, w, FACE, top-7.1, PIER, FACE/2)
    if m.detail:
        for i in (-1, 0, 1):
            wall.panel(s+i*w*.27, 7.5, w*.1, (21.2 if crown else top-.8)-7.5, SHADOW, FACE+.03)
    if not crown:
        return
    wall.box(s, 21.55, w*.74, .2, 2.9, TRIM, FACE+.08)
    if m.detail:
        for i, z in enumerate((21.8, 22.35, 22.9, 23.45)):
            wall.box(s, z, w*(1.08 if i % 2 else .96), .16, .27, TRIM, FACE+.09)
            wall.panel(s, z+.33, w*.36, .16, SHADOW, FACE+.21)
        wall.box(s, 24.1, w*.4, .16, .7, TRIM, FACE+.16)


def octagon(m, wall, s, z, r=.52, out=.05):
    from math import cos, sin, tau
    def ring(k, d):
        return [wall.pt(s+k*cos(tau*(i+.5)/8), z+k*sin(tau*(i+.5)/8), d) for i in range(8)]
    for k, d, paint in ((r, out, TRIM), (r*.7, out+.03, SHADOW)):
        p = ring(k, d)
        for i in range(1, 7):
            m.tri(p[0], p[i], p[i+1], paint)


def spandrel(m, wall, s, z, w, h):
    wall.box(s, z, w, .16, h, BASE, .08)
    if m.detail:
        for side in (-1, 1):
            for i in range(4):
                wall.panel(s+side*(w/2-.18-i*.2), z+.16, .08, h-.34, SHADOW, .19)
        wall.box(s, z+h*.42, w*.17, .1, h*.36, WALL, .2)
        wall.box(s, z+h-.13, w, .28, .13, TRIM, .14)


def rusticated(m, wall, s, w, low=-3.):
    """A heavy ground-floor pier with paired horizontal grooves."""
    wall.box(s, low, w, .42, 6.3-low, BASE, .21)
    if m.detail:
        for z in (1.0, 2.05, 3.1, 4.15, 5.2):
            for dz in (0, .15):
                wall.panel(s, z+dz, w, .06, SHADOW, .45)


def first_street(m):
    wall = m.wall((W-FACE, -D), (W-FACE, D))
    piers = [.8, 6.0, 11.5, 17.0, 22.2]
    for i, s in enumerate(piers):
        end = i in (0, 4)
        pilaster(m, wall, s, 1.6 if end else 1.35, 26.3, True)
        rusticated(m, wall, s, 1.6 if end else 1.75)
    wall.box(11.5, 6.2, 23, .46, 1.0, BASE, .23)
    if m.detail:
        wall.box(11.5, 7.12, 23.02, .58, .16, TRIM, .29)
        wall.panel(11.5, 6.42, 12.2, .55, WALL, .49)   # frieze left blank
    for b in range(4):
        a, c = piers[b], piers[b+1]
        s, w = (a+c)/2, c-a-1.55
        for f in range(4):
            z = SILLS[f]
            if f:
                spandrel(m, wall, s, HEADS[f-1]+.05, w+.18, z-HEADS[f-1]-.05)
            top = f == 3
            sash(m, wall, s, z, w, (2.05 if top else HEADS[f]-z), occupied(b, f, 0),
                 6, 3, rise=.75 if top else 0)
        octagon(m, wall, s, 24.4)
        if m.detail:
            wall.box(s, COPING-.02, c-a-1.4, .5, .2, TRIM, -.05)
            for k in (-1, 0, 1):
                wall.box(s+k*1.25, COPING+.17, .3, .4, .14, TRIM, -.05)
        entry = b in (0, 3)
        if entry:
            door(m, wall, s, w-.25)
        else:
            wall.box(s, -3, w+.1, .2, 3.35, BASE, .1)
            sash(m, wall, s, .4, w-.1, 5.75, b == 2, 3, 2)
            wall.box(s, 3.0, w, .2, .36, BASE, .12)


def door(m, wall, s, w):
    """A deep entry below a plain cast panel. Its lettering is left out."""
    wall.panel(s, -1.4, w, 4.5, SHADOW, .04)
    wall.panel(s, -.8, w*.55, 2.9, glass("5b5a50"), .08)
    wall.panel(s, 2.2, w*.55, .5, lit("ffc37b"), .08)
    wall.box(s, 3.1, w+.1, .4, 1.15, TRIM, .2)
    sash(m, wall, s, 4.3, w, 1.85, False, 3, 1)
    for side in (-1, 1):
        wall.box(s+side*(w/2-.22), -3, .44, .34, 6.1, PIER, .17)
    if m.detail:
        for i in range(7):
            wall.box(s+(i-3)*w/7, 3.14, .2, .06, .2, metal("c39a4d"), .43)
        for i in range(-1, 2):
            wall.panel(s+i*w*.275, -.8, .08, 2.9, STEEL, .11)
        x, y, z = wall.pt(s, 2.7, .7)
        m.light(x, y, z, 3.2, "ffc37b")


def tehama_street(m):
    wall = m.wall((W, D-FACE), (-W, D-FACE))
    L = wall.length
    wall.box((L-3.76)/2, 6.2, L-3.76, .4, 1.0, BASE, .2)
    wall.box(L-1.88, 6.2, 3.76, .4, 1.0, BASE, .2)
    if m.detail:
        wall.box(L/2, 7.12, L, .48, .14, TRIM, .24)
    for i in range(11):
        s = min(max(i*BAY, .75), L-.6)
        broad = i in (0, 10)
        pilaster(m, wall, s, 1.5 if i == 0 else 1.2 if broad else 1.0,
                 26.3 if i == 0 else 26.45 if broad else 24.9, i == 0)
        if i in (0, 1, 9, 10):
            rusticated(m, wall, s, 1.5 if i in (0, 1) else 1.2)
        else:
            wall.box(s, -3, 1.0, .36, 9.3, BASE, .18)
    for b in range(9):
        s = (b+.5)*BAY
        narrow = b == 0
        w = 2.5 if narrow else BAY-1.15
        for f in range(4):
            sash(m, wall, s, SILLS[f], w, HEADS[f]-SILLS[f], occupied(b, f, 1),
                 3 if narrow else 5, 4)
            if m.detail:
                wall.box(s, SILLS[f]-.16, w+.1, .2, .16, TRIM, .1)
                if f and not narrow:
                    wall.box(s, HEADS[f-1]+.35, .8, .1, .32, PIER, .05)
        if narrow:
            octagon(m, wall, s, 24.4)
            if m.detail:
                for side in (-1, 1):
                    for k in range(2):
                        wall.panel(s+side*(1.5+k*.2), 7.5, .08, 15, SHADOW, .03)
        if b == 4:                       # freight door under the fire escape
            wall.panel(s, -1.4, w, 4.9, metal("7a7b74"), .05)
            wall.panel(s, 3.9, w, 2.1, metal("4c4e4b"), .05)
            if m.detail:
                for k in range(11):
                    wall.panel(s, -.9+k*.4, w, .05, SHADOW, .08)
                for k in range(6):
                    wall.panel(s, 4.1+k*.32, w, .1, metal("85877f"), .08)
            continue
        wall.box(s, -3, w+.2, .14, 3.85, BASE, .07)
        sash(m, wall, s, .9, w, 5.1, b in (3, 7), 3 if narrow else 4, 3)
        if m.detail:
            wall.panel(s, -.62, w*.86, .75, metal("33383a"), .17)
            if b in (2, 5):
                wall.box(s, -.1, 2.2, .22, 2.95, BASE, .11)
                for side in (-1, 1):
                    wall.panel(s+side*.5, .9, .8, 1.75, PANE, .25)
    # Stair windows step up the west bay beside a recessed door.
    for k, s in enumerate((L-3.05, L-1.65)):
        for f in range(4):
            sash(m, wall, s, SILLS[f]+(.3 if k else 1.5), .95, 2.0, f == 1 and not k, 2, 3)
    octagon(m, wall, L-2.35, 25.05, .45)
    wall.panel(L-1.9, -1.2, 1.7, 5.2, SHADOW, .05)
    wall.panel(L-1.9, 3.0, 1.2, .65, lit("ffc37b"), .08)
    sash(m, wall, L-3.4, .9, .8, 4.6, False, 1, 3)
    if m.detail:
        for k in range(3):
            wall.box(L-1.9, -1.4, 1.7, .9-k*.3, .55+k*.18, TRIM, .45-k*.15)
    fire_escape(m, wall, 4.5*BAY)


def fire_escape(m, wall, s):
    levels = (6.5, 11.0, 15.0, 19.0)
    w, d = 4.4, 1.05
    iron = metal("3b3d3c")
    for f, z in enumerate(levels):
        wall.box(s, z, w, d, .1, iron, FACE+d/2)
        if not m.detail:
            wall.panel(s, z+.85, w, .1, iron, FACE+d)
            continue
        rail = [wall.pt(s-w/2, z+1, FACE), wall.pt(s-w/2, z+1, FACE+d),
                wall.pt(s+w/2, z+1, FACE+d), wall.pt(s+w/2, z+1, FACE)]
        for dz in (0, -.5):
            line = [(x, y, q+dz) for x, y, q in rail]
            for a, b in zip(line, line[1:]):
                m.wire(a, b, .03, iron)
        for i in range(9):
            t = s+w*(i/8-.5)
            m.wire(wall.pt(t, z, FACE+d), wall.pt(t, z+1, FACE+d), .02, iron)
        if f < 3:
            up = levels[f+1]
            way = 1 if f % 2 else -1
            for out in (.45, .95):
                m.beam(wall.pt(s-way*1.7, z+.1, FACE+out), wall.pt(s+way*1.3, up, FACE+out), .06, iron, 4)
            for i in range(1, 10):
                p = i/10
                wall.box(s+way*(3*p-1.7), z+(up-z)*p, .26, .5, .04, iron, FACE+.7)
    if m.detail:                          # ladder over the parapet
        for t in (-.25, .25):
            m.wire(wall.pt(s+1.5+t, levels[-1], FACE+.25), wall.pt(s+1.5+t, 26.4, FACE+.25), .03, iron)


def south_wall(m):
    """Openings added in the recent retrofit. Bays follow the lidar returns."""
    wall = m.wall((-W, -D), (W, -D))
    marks = (-17.1, -12.9, -7.7, -2.5, 2.8, 8.2, 13.7, 17.4)
    for f, (z, h) in enumerate(((3.6, 2.9), (7.6, 3.2), (12.0, 2.9), (16.0, 2.9), (20.0, 2.8))):
        for b, (a, c) in enumerate(zip(marks, marks[1:])):
            if f < 3 and b == 0:
                continue
            s, w = (a+c)/2+W, c-a-.6
            sash(m, wall, s, z, w, h, occupied(b, f, 2), 4, 2)
            if m.detail:
                wall.box(s, z-.14, w+.1, .14, .14, TRIM, .07)
    wall.box(W, SOUTH, 2*W-6.2, .5, .14, TRIM, -.2)


def louvered(m, x, y, z, w, d, h, paint=UNIT, slats=4):
    m.box(x, y, z, w, d, h, paint, bottom=False)
    if m.detail:
        for i in range(slats):
            m.box(x, y, z+h*(.18+.68*i/slats), w+.06, d+.06, h*.07, STEEL, top=False, bottom=False)


def roof(m):
    z = ROOF
    # Inhabited deck toward First Street and the walk along the north side.
    m.box(15.15, .6, z, 18, 14.75, .38, DECK, bottom=False)
    m.box(-14.2, 6.8, z, 19.2, 1.9, .25, DECK, bottom=False)
    # Elevator and stair house with a very low hipped roof.
    x, y, w, d = 19.02, -7.38, 7.2, 5.95
    m.box(x, y, z, w, d, 3.8, WALL, top=False, bottom=False)
    a = [(x-w/2-.1, y-d/2-.1), (x+w/2+.1, y-d/2-.1), (x+w/2+.1, y+d/2+.1), (x-w/2-.1, y+d/2+.1)]
    b = [(x-1.3, y-.4), (x+1.3, y-.4), (x+1.3, y+.4), (x-1.3, y+.4)]
    m.prism(a, z+3.8, z+4.6, metal("7f8c96"), roof=b)
    m.box(x, y+d/2+.05, z+.4, 1.3, .1, 2.2, glass("4d5a60"), bottom=False)
    # Two stepped machine rooms near the north parapet.
    m.box(-.42, 6.32, z, 3.15, 3.15, 3.2, WALL, top=GRAVEL, bottom=False)
    m.box(2.9, 6.32, z, 3.5, 3.15, 5.65, PIER, top=GRAVEL, bottom=False)
    # Main air handler on its raised steel platform, with duct connections.
    m.box(-1.85, -2.75, z+1.0, 16, 6.6, .25, metal("6c7271"))
    louvered(m, .4, -2.75, z+1.25, 11.5, 4, 2.75)
    m.box(2.2, 1.7, z, 2.4, 4.9, 3.6, UNIT, bottom=False)
    louvered(m, 6.65, 2.5, z, 6.5, 3.5, 2.1)
    m.box(8.27, -2.25, z, 4.25, 5, 1.1, metal("8d9596"), bottom=False)
    louvered(m, -9.1, -3, z+1.25, 1.4, 5.3, .95)
    louvered(m, -10.85, 3.05, z, 1.4, 5.5, 2.1)
    louvered(m, -13.85, 2.75, z, 1.9, 2.4, 1.9)
    louvered(m, -19.85, -7.4, z, 2.1, 2.8, 1.9)
    m.box(-12.6, -3.25, z, 3.4, 2.9, .55, "8d8f8a", top=glass("5a6d74"), bottom=False)
    if not m.detail:
        return
    # Column stubs kept above the roof surface.
    for px in (-21.85, -16.35, -10.85, -5.35):
        for py in (5.45, .1, -5.5):
            if not (px > -11 and py < 4):
                m.box(px, py, z, 1.1, 1.05, .85, "92938d", bottom=False)
    for px in (-9.4, -4.2, 1, 5.8):
        for py in (-5.8, .3):
            m.box(px, py, z, .22, .22, 1, STEEL, top=False, bottom=False)
    fan = metal("4f5657")
    for px in (-3.4, .4, 4.2):
        m.column(px, -2.75, z+4, 1.35, .22, fan, 12)
    # Planters, tables and seating on the deck.
    for py, h in ((-3.1, 1), (-.9, 1.25), (1.6, 1.2), (3.6, 1)):
        m.box(23.2, py, z+.38, 1.2, 1.7, .55, "77766f", bottom=False)
        m.box(23.2, py, z+.93, .95, 1.45, h-.45, "61784f", bottom=False)
    for py in (7.05, 4.9):
        m.box(20.6, py, z+.38, 3.4, 1.15, .9, "716a60", bottom=False)
    for px, py in ((13, 2.2), (14.7, -.6), (18.3, 2.4), (19.7, -1.8), (16.8, .4), (12.7, -2.8)):
        m.column(px, py, z+.38, .55, .72, "8b765d", 8)
        for q in (-1, 1):
            m.box(px+q*.95, py, z+.38, .45, .5, .45, "54595a", bottom=False)
    # A thin rail encloses the deck.
    path = [(6.4, 7.8), (24, 7.8), (24, -4.2), (22.8, -4.2)]
    west = [(6.4, 7.8), (6.4, 4.5)]
    for run in (path, west, [(11, -6.6), (15.2, -6.6)]):
        for a, b in zip(run, run[1:]):
            for h in (.9, 1.42):
                m.wire((*a, z+h), (*b, z+h), .025, STEEL)
            n = max(1, round((abs(a[0]-b[0])+abs(a[1]-b[1]))/2))
            for i in range(n+1):
                p = [a[k]+(b[k]-a[k])*i/n for k in (0, 1)]
                m.wire((*p, z+.38), (*p, z+1.42), .03, STEEL)
    # Radio panels at the Tehama parapet.
    for px in (21.8, -21.9, -20.9):
        m.box(px, 10.7, COPING, .1, .1, 1.5, STEEL, bottom=False)
        m.box(px, 10.95, COPING+.35, .32, .2, 1.35, "babbb5")
