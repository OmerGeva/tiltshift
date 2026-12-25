"""Blair House, the adjoining Lee House and the narrow link to the Renwick."""
from math import cos, pi, sin
from art import rectangle, warm, glass, washed, brick, ashlar, shingle
from architecture import steps
from details import sash

PLACE = dict(
    name='Blair House',
    at=[-77.0387295, 38.8990304],
    angle=0,
    group='landmark',
    order=65,
    detail=62,
    replace=[[9.27, -1.79, 4, 4]],
    # The second ring removes a sliver of the shared footprint behind the party wall.
    buildingCut=[[-6.24, 0.12, 16.86, 15.91], [2.86, 6.36, 1.34, 1.32]],
    view=[1.2, -4.6, 6.4, 20.06, 57, -17],
)

stucco = "d0c5b3"
cream = "f1e8d5"
trim = washed("f3ecdc")
red = brick("9c4f3e")
brown = "654539"
sandstone = ashlar("a27461")
slate = shingle("697078")
dark = glass("46565c")
room = warm("4e5253")
shutter = "38434a"
canvas = "2d5557"
iron = "2d3436"
membrane = "e6e4dc"

BASE = -2.7
# Survey plan, metres. Both fronts are nearly flush on Pennsylvania Avenue.
BLAIR = (2.12, 16.54, -7.36, 5.92)
LEE = (-12.06, 2.12, -7.43, 6.74)
LINK = (-14.42, -12.06, -5.04, 8.05)


def plan(box):
    x0, x1, y0, y1 = box
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def triple(w, s, z, h, pane, shutters):
    """A wide central sash with a narrow light on each side."""
    if not w.model.detail:
        w.panel(s, z, 2.2, h, pane, .08)
    else:
        w.panel(s, z-.05, 2.34, h+.1, trim, .06)
        for u, width, bars in ((-.83, .39, 0), (0, .98, 2), (.83, .39, 0)):
            w.panel(s+u, z+.08, width, h-.16, pane, .1)
            w.panel(s+u, z+h*.5-.035, width, .07, trim, .13)
            for k in range(bars):
                w.panel(s+(k-.5)*.33, z+.08, .035, h-.16, trim, .125)
            for t in (.27, .75):
                w.panel(s+u, z+h*t, width, .035, trim, .12)
        w.box(s, z-.2, 2.55, .22, .16, cream, .08)
        w.box(s, z+h+.08, 2.6, .16, .3, cream, .05)
    if shutters:
        for side in (-1, 1):
            w.panel(s+side*1.47, z-.04, .54, h+.08, shutter, .09)


def dentils(w, z, tint, a, b, step=.5):
    n = round((b-a)/step)
    for i in range(n):
        w.box(a+(i+.5)*(b-a)/n, z, .2, .2, .2, tint, .16)


def standard(m, x, y, z):
    """Flag on a staff leaning out from the third-floor cornice."""
    foot, tip = (x, y-.25, z), (x, y-2.0, z+3.05)
    m.beam(foot, tip, .05, "efe6d2", 6, .035)
    if not m.detail:
        return
    def at(u, v):
        t = .97-v*.52
        return (x-.85*u-.09*sin(u*4), y-.25-1.75*t+.1*sin(u*5), z+3.05*t-1.95*u)
    for i in range(6):
        for j in range(13):
            tint = "395480" if i < 3 and j < 7 else "fff9ea" if j % 2 else "c9473f"
            m.quad(at(i/6, j/13), at((i+1)/6, j/13), at((i+1)/6, (j+1)/13), at(i/6, (j+1)/13), tint)


def awning(m, x, y):
    """Barrel canopy from the portico down to the pavement."""
    n = 8 if m.detail else 4
    a, b = (y-1.35, 3.42), (y-8.7, 2.3)
    def rib(end, r=.94):
        return [(x+r*cos(pi*i/n), end[0], end[1]+r*sin(pi*i/n)) for i in range(n+1)]
    upper, lower = rib(a), rib(b)
    for i in range(n):
        m.quad(lower[i], upper[i], upper[i+1], lower[i+1], canvas)
        m.quad(lower[i+1], upper[i+1], upper[i], lower[i], canvas)
        m.tri((x, b[0], b[1]), lower[i], lower[i+1], canvas)
    m.box(x, b[0], b[1]-.24, 1.9, .06, .25, canvas)
    for side in (-1, 1):
        for t in ((1, .5) if m.detail else (1,)):
            m.column(x+side*.92, a[0]+(b[0]-a[0])*t, -.6, .035, a[1]+(b[1]-a[1])*t+.6, iron, 5)


def blair(m):
    x0, x1, y0, y1 = BLAIR
    ring, mid = plan(BLAIR), (x0+x1)/2
    m.prism(ring, BASE, 14.95, stucco, membrane)
    south, east, north, west = m.walls(ring)
    width = south.length
    # Parapet with the raised centre panel, around a flat pale roof.
    for w in (south, east, north, west):
        w.box(w.length/2, 14.95, w.length, .32, .5, stucco, -.16, cream)
    south.box(width/2, 15.45, 5.7, .32, .24, stucco, -.16, cream)
    # The main cornice sits below the added fourth floor.
    south.box(width/2, 11.42, width, .3, .22, cream, .12)
    south.box(width/2, 11.78, width+.1, .62, .22, cream, .28)
    lit = {(0, 0), (1, 2), (2, 1), (3, 0)}
    rows = ((1.95, 2.05), (5.35, 2.05), (8.65, 1.95), (12.35, 1.5))
    for k, (z, h) in enumerate(rows):
        for j, t in enumerate((.22, .5, .78)):
            if k == 0 and j == 1:
                continue
            triple(south, width*t, z, h, room if (k, j) in lit else dark, k < 3)
    for k, z in enumerate((2.05, 5.4, 8.7, 12.3)):
        for j in range(4):
            sash(north, width*(j+.5)/4, z, 1.1, 1.8, room if (k*3+j) % 7 == 2 else dark, trim, arched=False)
    if m.detail:
        dentils(south, 11.6, cream, .1, width-.1)
        south.box(width/2, 1.0, width, .2, .2, cream, .06)
        for s, side in ((0, 1), (width, -1)):
            for j in range(34):
                z = .1+j*.44
                if 11.25 < z < 11.95:
                    continue
                long = .74 if j % 2 else .5
                south.box(s+side*long/2, z, long, .14, .4, cream, .035)
    # Ionic portico, reduced to shafts, capitals and entablature.
    s, sill = width/2, 1.5
    south.box(s, BASE, 3.36, 1.72, sill-BASE, "b8ad9b", .86)
    south.panel(s, sill, 1.7, 2.75, trim, .06)
    south.panel(s, sill, 1.1, 2.2, "2c3836", .09)
    south.panel(s, sill+2.27, 1.1, .33, room, .09)
    for side in (-1, 1):
        x, y = south.xy(s+side*1.24, 1.38)
        m.column(x, y, sill, .19, 2.85, trim, 10 if m.detail else 5, .16)
        if m.detail:
            m.box(x, y, sill, .5, .5, .12, cream)
            m.box(x, y, sill+2.71, .52, .38, .16, cream)
            m.column(*south.xy(s+side*1.5, 3.95), -.6, .04, 2.75, iron, 5)
            m.box(*south.xy(s+side*1.5, 3.95), 2.1, .24, .24, .4, room)
            m.box(*south.xy(s+side*1.5, 3.95), 2.5, .32, .32, .08, iron)
    south.box(s, sill+2.86, 3.1, 1.62, .42, trim, .81)
    south.box(s, sill+3.28, 3.5, 1.86, .17, cream, .93)
    steps(south, s, sill, 2.2, 2.9, sill, "a9a193", out=1.72, rails=.2)
    m.light(*south.xy(s, 1.9), 3.3, 4.2, "f5c287")
    awning(m, mid, y0)
    standard(m, mid, y0-.3, 11.95)
    # Party-wall stacks and the low roof access seen in the overhead photograph.
    for x, y in ((x0+.5, -3.9), (x0+.5, 2.7), (x1-.5, -2.7), (x1-.5, 3.0)):
        m.box(x, y, 14.95, .85, 1.35, 1.35, red)
        m.box(x, y, 16.3, .95, 1.45, .14, sandstone)
    m.box(mid-.4, -1.0, 14.95, 1.5, 1.1, .75, "bcbdb8")
    if m.detail:
        m.box(mid+3.2, -.6, 14.95, 5.4, .22, .28, "c8c7c0")


def dormer(m, x, eave, face, slope, pane):
    """Gabled dormer. face is the wall plane, slope is +1 for the street side."""
    front, w = face+slope*.75, .74
    body, back = front+slope*3.3, front+slope*4.65
    z, top, peak = eave+.3, eave+2.0, eave+2.62
    m.box(x, (front+body)/2, z, 2*w, abs(body-front), top-z, slate)
    a, b = (x-slope*w, front), (x+slope*w, front)
    wall = m.wall(a, b)
    wall.panel(w, z, 2*w, top-z, brown, .02)
    m.tri(wall.pt(0, top, .02), wall.pt(2*w, top, .02), wall.pt(w, peak-.05, .02), brown)
    wall.panel(w, z+.32, .84, 1.28, pane, .06)
    if m.detail:
        wall.panel(w, z+.93, .84, .06, trim, .09)
        wall.panel(w, z+.32, .05, 1.28, trim, .085)
        wall.box(w, z+.2, 1.1, .16, .1, brown, .08)
    lip = front-slope*.2
    for side in (-1, 1):
        edge = x+side*(w+.17)
        quad = [(edge, lip, top-.1), (edge, back, top-.1), (x, back, peak), (x, lip, peak)]
        m.quad(*(quad if side*slope > 0 else quad[::-1]), slate)
        if m.detail:
            m.beam((edge, lip, top-.1), (x, lip, peak), .07, brown, 4)


def lee(m):
    x0, x1, y0, y1 = LEE
    ring, eave, ridge = plan(LEE), 11.65, 15.1
    m.prism(ring, BASE, eave, red, slate)
    south, east, north, west = m.walls(ring)
    width, mid = south.length, (y0+y1)/2
    drop = .3*(ridge-eave)/(mid-y0)
    a, b = y0-.3, y1+.3
    low = eave+.18-drop
    m.quad((x0-.1, a, low), (x1, a, low), (x1, mid, ridge), (x0-.1, mid, ridge), slate)
    m.quad((x1, b, low), (x0-.1, b, low), (x0-.1, mid, ridge), (x1, mid, ridge), slate)
    m.tri((x0, y1, eave), (x0, y0, eave), (x0, mid, ridge-.05), red)
    m.tri((x1, y0, eave), (x1, y1, eave), (x1, mid, ridge-.05), red)
    if m.detail:
        m.beam((x0-.1, mid, ridge), (x1, mid, ridge), .09, "8b9095", 5)
    for w in (south, north):
        w.box(width/2, eave-.42, width, .36, .42, brown, .16)
    south.box(width/2, 8.35, width, .16, .17, sandstone, .05)
    if m.detail:
        dentils(south, eave-.6, brown, .1, width-.1, .55)
        south.box(width/2, 1.05, width, .2, .22, sandstone, .06)
    lit = {(0, 2), (1, 0), (2, 1)}
    for k, (z, h) in enumerate(((1.95, 2.2), (5.2, 2.15), (8.6, 1.9))):
        for j, t in enumerate((.21, .5, .79)):
            if k == 0 and j == 1:
                continue
            s = width*t
            sash(south, s, z, 1.42, h, room if (k, j) in lit else dark, brown, arched=False)
            if m.detail:
                south.box(s, z+h+.15, 1.95, .2, .24, sandstone, .07)
        for j in range(3):
            sash(north, width*(j+.5)/3, z, 1.2, h-.15, room if (k+j*2) % 5 == 1 else dark, brown, arched=False)
    # Arched door under a bracketed brownstone hood.
    s, sill = width*.5, 1.5
    south.panel(s, sill, 2.3, 3.05, brown, .05)
    south.arch(s, sill, 1.5, 2.8, room, .09, 8)
    south.panel(s, sill, 1.5, 2.02, "2f2725", .12)
    south.box(s, sill+3.05, 2.9, .85, .24, brown, .42)
    if m.detail:
        for side in (-1, 1):
            south.box(s+side*1.12, sill+2.45, .22, .5, .6, brown, .25)
    south.box(s, BASE, 2.3, 1, sill-BASE, sandstone, .5)
    steps(south, s, sill, 2.1, 2.9, sill, "b5ab9b", out=1, rails=.2)
    m.light(*south.xy(s, 1.2), 3.7, 3.4, "f5c287")
    for j, t in enumerate((.21, .5, .79)):
        dormer(m, x0+width*t, eave, y0, 1, room if j == 2 else dark)
        dormer(m, x0+width*t, eave, y1, -1, room if j == 1 else dark)
    m.box(x0+.55, mid+.9, 13.5, .9, 1.7, 3.0, red)
    m.box(x0+.55, mid+.9, 16.5, 1.02, 1.82, .16, sandstone)


def garden(m):
    """Low curb, railing and clipped planting, open at the two entrances."""
    y = -11.55
    lee_door, blair_door = (LEE[0]+LEE[1])/2, (BLAIR[0]+BLAIR[1])/2
    for a, b in ((LEE[0], lee_door-1.35), (lee_door+1.35, blair_door-1.45), (blair_door+1.45, BLAIR[1])):
        c, w = (a+b)/2, b-a
        m.box(c, y, -.6, w, .3, .9, "bdb5a7")
        m.box(c, y+.75, -.6, w, .8, 1.35, "56764a")
        m.box(c, (y+LEE[2])/2, -.6, w, LEE[2]-y-.1, .86, "6d8a55", bottom=False)
        if m.detail:
            m.box(c, y, 1.12, w, .045, .045, iron)
            n = round(w/.42)
            for i in range(n+1):
                m.box(a+w*i/n, y, .3, .035, .035, .95, iron, top=False, bottom=False)
            m.box(c, -8.15, -.6, w, .8, 1.3, "4f7046")
    for x in (lee_door-2.1, lee_door+2.1, blair_door-2.35, blair_door+2.35):
        m.lathe(x, -9.6, [(.75, -.4), (.82, .5), (.55, 1.7), (0, 2.75)], "41663f", 8 if m.detail else 5)


def build(m):
    lee(m)
    blair(m)
    x0, x1, y0, y1 = LINK
    m.prism(plan(LINK), BASE, 9.6, red, membrane)
    link = m.walls(plan(LINK))[0]
    link.box(link.length/2, 9.3, link.length, .3, .32, brown, .1)
    for z in (5.2, 2):
        sash(link, link.length/2, z, .95, 1.9, dark, brown, arched=False)
    garden(m)
