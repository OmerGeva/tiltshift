"""Tang Plaza, 320 Orchard Road, Singapore. Hotel tower over a department store.

Local -Y faces Orchard Road, -X faces Scotts Road. The cut corner faces the junction.
"""
from math import cos, sin, tau, hypot
from art import (ashlar, brass, ceramic, floodlit, glass, leaf, metal,
                 pavers, rectangle, standing_seam, warm, washed, water)

# Street front, walked with the pavement on the right: north end of the Scotts
# Road wing, the cut corner, then the Orchard Road wing.
FRONT = [(-65, 31), (-65, -17), (-31, -51), (56, -51)]
REAR = [(56, 23), (54.8, 27), (52, 29.8), (48, 31)]
OUTLINE = FRONT + REAR
# Open forecourt and entrance roofs between the wall and the pavement.
APRON = [(-84, 31), (-84, -28), (-52, -60), (56, -60), (56, -51), (-31, -51), (-65, -17), (-65, 31)]
TX, TY = -17, -3

PLACE = dict(name="Tang Plaza", at=[103.83317, 1.305152], group="attraction",
             angle=-27, view=[-10, -6, 48, 17.9, 60, 18], detail=70, anchor=[-17, -3, 123],
             replace=[[list(p) for p in OUTLINE], [list(p) for p in APRON]],
             lot=dict(ground=[[-84.5, 31.5], [-84.5, -28.2], [-52.2, -60.5], [56.5, -60.5], [56.5, 31.5]], surface="plaza"))

WHITE = "eeece5"
SHADE = "d5d2ca"
GRANITE = ashlar("b9b0a2")
FRET = "cfc6b7"
TILE = standing_seam("1c705a")
RIDGE = ceramic("2a846c")
OLD_TILE = standing_seam("7c8b60")
OLD_RIDGE = "8f9b70"
OXBLOOD = "5b2b2a"
SOFFIT = floodlit("7a1512")
RED = "a3262a"
DARK = glass("2d2a2c")
PANE = glass("4d4648")
GOLD = brass("b8955a")
CREAM = "c9c6ae"

BASE, FLOORS, STOREY = 22.2, 24, 3.15
TOP = BASE + FLOORS * STOREY
VERTEX = 18.8


def octagon(r):
    return [(TX+r*cos(tau*(i+.5)/8), TY+r*sin(tau*(i+.5)/8)) for i in range(8)]


def offset(d):
    """The street front moved out by d metres, with mitred corners."""
    lines = []
    for (ax, ay), (bx, by) in zip(FRONT, FRONT[1:]):
        n = hypot(bx-ax, by-ay)
        ux, uy = (bx-ax)/n, (by-ay)/n
        lines.append((ax+uy*d, ay-ux*d, ux, uy))
    out = [lines[0][:2]]
    for (ax, ay, ux, uy), (bx, by, vx, vy) in zip(lines, lines[1:]):
        t = ((bx-ax)*vy-(by-ay)*vx)/(ux*vy-uy*vx)
        out.append((ax+ux*t, ay+uy*t))
    x, y, ux, uy = lines[-1]
    n = hypot(FRONT[3][0]-FRONT[2][0], FRONT[3][1]-FRONT[2][1])
    return out + [(x+ux*n, y+uy*n)]


def inset(d):
    return offset(-d) + REAR


def band(m, wall, z, h, out, back, tint, top=True, bottom=True, trim=0):
    """An open-backed ledge. Only its visible faces are drawn."""
    a, b = trim, wall.length-trim
    m.quad(wall.pt(a, z, out), wall.pt(b, z, out), wall.pt(b, z+h, out), wall.pt(a, z+h, out), tint)
    if top:
        m.quad(wall.pt(a, z+h, out), wall.pt(b, z+h, out), wall.pt(b, z+h, back), wall.pt(a, z+h, back), tint)
    if bottom:
        m.quad(wall.pt(a, z, back), wall.pt(b, z, back), wall.pt(b, z, out), wall.pt(a, z, out), tint)


# ---- hotel tower ---------------------------------------------------------

def tower(m):
    m.prism(octagon(17.1), BASE-1, TOP+4.6, PANE, cap=False)
    for x, y in octagon(VERTEX):
        m.column(x, y, BASE-1, .92, TOP+5-BASE, WHITE, 10 if m.detail else 5, cap=False)
    for j, face in enumerate(m.walls(octagon(18.5))):
        c = face.length/2
        for f in range(FLOORS):
            z = BASE + f*STOREY
            band(m, face, z-.1, 1.02, 0, -1.25, WHITE, bottom=m.detail)
            if m.detail:
                band(m, face, z+1.22, .2, -.12, -.42, SHADE, bottom=False)
                # Splayed cheeks close each strip of windows at the columns.
                for e, t in ((.7, 2.5), (face.length-.7, face.length-2.5)):
                    a, b = face.pt(e, z+.92, -.3), face.pt(t, z+.92, -1.22)
                    p, q = face.pt(t, z+STOREY-.1, -1.22), face.pt(e, z+STOREY-.1, -.3)
                    m.quad(*((a, b, p, q) if e < c else (b, a, q, p)), "77716f")
            for i in range(6):
                if (((j*24+f)*6+i)*7919+f*f*31+j*131) % 101 < 13:
                    face.panel(c+(i-2.5)*1.55, z+.98, 1.4, 1.98, warm("8d8078"), -1.2)
        if m.detail:
            for i in range(7):
                face.panel(c+(i-3)*1.55, BASE, .1, FLOORS*STOREY, "2f2b2d", -1.17)
        band(m, face, TOP-.1, 1.35, 0, -1.25, WHITE)
        # Three bracket sets per side carry the eaves in a shadowed attic.
        face.panel(c, TOP+1.2, face.length-1.2, 3.5, "262b2a", -1.15)
        for t in (-4.2, 0, 4.2):
            if m.detail:
                face.box(c+t, TOP+1.25, .5, .7, 3.4, CREAM, -.55)
                for k, w in enumerate((1.7, 2.7, 3.5)):
                    face.box(c+t, TOP+1.75+k*1.05, w, .5, .38, CREAM, -.25+k*.2)
                    for s in (-1, 1):
                        face.box(c+t+s*(w/2-.2), TOP+2.13+k*1.05, .4, .5, .36, CREAM, -.25+k*.2)
            else:
                face.panel(c+t, TOP+1.5, 1.5, 1.5, CREAM, -.3)
                face.panel(c+t, TOP+3, 3.1, 1.2, CREAM, -.2)
        band(m, face, TOP+4.55, .75, .45, -1.2, RED)
    pagoda(m)


def pagoda(m):
    """Eight concave slopes with lifted corners, and the red finial."""
    spring, crown = TOP+5.3, TOP+18.6
    rows = [0, .2, .45, .72, 1]
    marks = [0, .1, .3, .5, .7, .9, 1]
    inner, corner = octagon(19.2), octagon(27.4)
    peak = octagon(1.5)

    def eave(i, t):
        a, b = corner[i], corner[(i+1) % 8]
        sag = 1-(2*t-1)**2
        x, y = a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t
        k = 1-.055*sag
        return TX+(x-TX)*k, TY+(y-TY)*k, spring+1.7+2.9*abs(2*t-1)**2.6

    def slope(i, t, k):
        x, y, z = eave(i, t)
        a, b = peak[i], peak[(i+1) % 8]
        u, v = a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t
        # The corner lift fades and the slope steepens toward the peak.
        flat = spring+1.7
        zz = flat+(crown-flat)*(.5*k+.5*k**2.3)+(z-flat)*(1-k)**2.2
        return x+(u-x)*k, y+(v-y)*k, zz+.55

    for i in range(8):
        for t, s in zip(marks, marks[1:]):
            for k, l in zip(rows, rows[1:]):
                m.quad(slope(i, t, k), slope(i, s, k), slope(i, s, l), slope(i, t, l), OLD_TILE)
            p, q = eave(i, t), eave(i, s)
            m.quad(p, q, slope(i, s, 0), slope(i, t, 0), OXBLOOD)
            a, b = inner[i], inner[(i+1) % 8]
            c = (a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t, spring-.05)
            d = (a[0]+(b[0]-a[0])*s, a[1]+(b[1]-a[1])*s, spring-.05)
            m.quad(c, d, q, p, SOFFIT)
        hip = [slope(i, 0, k) for k in rows]
        m.rail([(x, y, z+.1) for x, y, z in hip], .33, OLD_RIDGE, 4 if m.detail else 3)
        x, y, z = hip[0]
        m.box(x, y, z-.3, .9, .9, 1.2, "8a8f86", bottom=False)
        if m.detail:
            for t in (.12, .31, .5, .69, .88):
                a, b = inner[i], inner[(i+1) % 8]
                p = (a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t, spring-.35)
                x, y, z = eave(i, t)
                m.beam(p, (TX+(x-TX)*.985, TY+(y-TY)*.985, z-.3), .24, "74262a", 4)
    m.cap(peak, crown+.55, OLD_RIDGE)
    n = 14 if m.detail else 8
    m.lathe(TX, TY, [(1.5, crown), (.95, crown+.9), (.8, crown+1.5), (1.35, crown+1.9),
                   (2.0, crown+3.1), (1.9, crown+4.2), (1.1, crown+5.1), (0, crown+5.4)],
            washed("c0282b"), n)


# ---- department store podium ----------------------------------------------

def tiled_edge(m, wall, a, b, z0, z1, lift):
    """One concave tiled slope from the eave (a) to the ridge (b)."""
    marks = [0, .04, .13, .87, .96, 1]
    curl = [1, .45, 0, 0, .45, 1]

    def at(t, row, c):
        k, h = ((0, 0), (.5, .38), (1, 1))[row]
        x = a[0][0]+(a[1][0]-a[0][0])*t
        y = a[0][1]+(a[1][1]-a[0][1])*t
        u = b[0][0]+(b[1][0]-b[0][0])*t
        v = b[0][1]+(b[1][1]-b[0][1])*t
        return x+(u-x)*k, y+(v-y)*k, z0+(z1-z0)*h+lift*c*(1-k)**2

    for (t, c), (s, d) in zip(zip(marks, curl), list(zip(marks, curl))[1:]):
        for r in range(2):
            m.quad(at(t, r, c), at(s, r, d), at(s, r+1, d), at(t, r+1, c), TILE)
        p, q = at(t, 0, c), at(s, 0, d)
        m.quad((p[0], p[1], p[2]-.42), (q[0], q[1], q[2]-.42), q, p, OXBLOOD)
        if m.detail:
            m.beam((p[0], p[1], p[2]+.05), (q[0], q[1], q[2]+.05), .13, RIDGE, 4)


def canopy(m, face, s, width, reach, z, rise, narrow):
    """A hipped entrance roof leaning on the granite wall."""
    a = [face.xy(s-width/2, .1), face.xy(s-width/2, reach), face.xy(s+width/2, reach), face.xy(s+width/2, .1)]
    w = width/2-narrow
    b = [face.xy(s-w, .1), face.xy(s-w, .75), face.xy(s+w, .75), face.xy(s+w, .1)]
    for i in range(3):
        tiled_edge(m, face, (a[i], a[i+1]), (b[i], b[i+1]), z, z+rise, .8)
        if m.detail and i < 2:
            m.beam((*a[i+1], z+.85), (*b[i+1], z+rise+.1), .2, RIDGE, 4)
    m.cap(b, z+rise, RIDGE)
    m.cap(a[::-1], z-.4, "4a2423")
    face.box(s, z-1.5, width-3.4, reach-1.6, 1.1, OXBLOOD, (reach-1.6)/2, top=False)
    if m.detail:
        for k in (-1.38, -.62):
            face.panel(s, z+k, width-4.4, .08, GOLD, reach-1.56)


def stacked_post(m, x, y, z):
    if m.detail:
        for k in range(5):
            m.column(x, y, z+k*.62, .52, .44, WHITE, 8, .56)
            m.column(x, y, z+k*.62+.44, .4, .18, SHADE, 8, cap=False)
        m.column(x, y, z+3.1, .5, .35, WHITE, 8, .3)
    else:
        m.column(x, y, z, .5, 3.4, WHITE, 5)


def podium(m):
    walls = m.walls(OUTLINE)
    street, rear = walls[:3], walls[3:]
    # Recessed ground floor below a granite box.
    m.prism(inset(4.6), 0, 5.2, DARK, cap=False)
    m.cap(OUTLINE[::-1], 5.2, "d9c4a2")
    m.prism(OUTLINE, 5.2, 17, GRANITE, cap=pavers("b5aa98"))
    for j, wall in enumerate(m.walls(inset(4.6))[:3]):
        n = int(wall.length//4.2)
        for i in range(n):
            s = wall.length*(i+.5)/n
            if (i*7+j*5) % 11 < 4:
                wall.panel(s, .5, 3.3, 3.4, warm("a58c6e"), .08)
            if m.detail:
                wall.box(s+wall.length/n/2, 0, .3, .3, 5.2, OXBLOOD, .1, top=False)
    for wall in street:
        n = max(3, round(wall.length/8.2))
        for i in range(n+1):
            s = 1.1+(wall.length-2.2)*i/n
            x, y = wall.xy(s, -1.2)
            m.column(x, y, 0, .55, 5.2, RED, 10 if m.detail else 5, cap=False)
        band(m, wall, 5.2, 1.0, .18, 0, FRET)
        band(m, wall, 15.5, 1.5, .22, 0, FRET, top=False)
        if m.detail:
            # Original square meander, one plain hook per bay.
            k = int(wall.length//1.7)
            for i in range(k):
                s = wall.length*(i+.5)/k
                wall.panel(s, 16.42, 1.25, .13, "978d7e", .25)
                wall.panel(s-.56, 15.85, .13, .57, "978d7e", .25)
                wall.panel(s+.1, 15.85, .75, .13, "978d7e", .25)
            for i in range(1, int(wall.length//3.6)):
                wall.panel(i*3.6, 6.3, .07, 9.1, "93897b", .03)
            for z in (8.6, 10.9, 13.2):
                wall.panel(wall.length/2, z, wall.length, .07, "93897b", .035)
        # Balustrade along the open terrace.
        band(m, wall, 17, .62, .1, -.12, WHITE, bottom=False)
        if m.detail:
            band(m, wall, 17.95, .16, .08, -.12, WHITE)
        k = round(wall.length/2.6)
        for i in range(k+1):
            if m.detail or i % 6 == 0:
                wall.box(.2+(wall.length-.4)*i/k, 17, .26, .26, 1.5, WHITE, -.02)
    # Blank panels where the store hangs its displays. No lettering.
    for wall, s, w, z, h in ((street[0], 13, 11, 7.2, 7), (street[0], 44.5, 2.1, 6.9, 7.8),
                             (street[2], 5.2, 2.1, 6.9, 7.8), (street[2], 70, 14, 7.2, 7)):
        wall.panel(s, z, w, h, "4b4745" if w < 3 else "8b9498", .1)

    # Terrace storey set back under the long tiled roof.
    m.prism(inset(4.2), 17, 22.2, "3d2625", cap=False)
    for wall in m.walls(inset(4.2))[:3]:
        n = round(wall.length/6)
        for i in range(n):
            s = wall.length*(i+.5)/n
            wall.panel(s, 17.9, 4.5, 2.7, "756b61" if i % 4 else warm("8a7863"), .08)
            if m.detail:
                for u in (-1.5, -.75, 0, .75, 1.5):
                    wall.panel(s+u, 17.9, .09, 2.7, OXBLOOD, .12)
                for u in (.68, 1.35, 2.02):
                    wall.panel(s, 17.9+u, 4.5, .09, OXBLOOD, .12)
                wall.box(s+wall.length/n/2, 17, .5, .5, 4.6, OXBLOOD, .15, top=False)
    eave, ridge, back = offset(.5), offset(-7.2), offset(-8.4)
    under = offset(-4.2)
    for i in range(3):
        tiled_edge(m, None, (eave[i], eave[i+1]), (ridge[i], ridge[i+1]), 21.5, 24.9, .7)
        m.quad((*under[i], 21.05), (*under[i+1], 21.05), (*eave[i+1], 21.1), (*eave[i], 21.1), "4a2423")
        m.quad((*ridge[i], 24.9), (*ridge[i+1], 24.9), (*back[i+1], 24.9), (*back[i], 24.9), RIDGE)
        m.quad((*back[i+1], 22.2), (*back[i], 22.2), (*back[i], 24.9), (*back[i+1], 24.9), OXBLOOD)
        if i:
            m.beam((*eave[i], 22.3), (*ridge[i], 25), .26, RIDGE, 4)
    for i in (0, 3):
        ends = [(*eave[i], 21.1), (*back[i], 21.1), (*back[i], 24.9), (*ridge[i], 24.9)]
        m.quad(*(ends if i else ends[::-1]), OXBLOOD)
    m.cap(inset(4.2), 22.2, "b4b2a8")
    ridges = m.walls(offset(-7.8)+[(TX, TY)])[:3]
    for wall, spots in zip(ridges, ((.06, .29, .52, .75, .97), (.33, .67), (.03, .27, .51, .75, .97))):
        for t in spots:
            stacked_post(m, *wall.xy(wall.length*t), 24.9)

    # Entrance roofs, two tiers at the junction and two on Orchard Road.
    corner, orchard = street[1], street[2]
    c = corner.length/2
    canopy(m, corner, c, 36, 6.6, 7.3, 3.1, 4)
    canopy(m, corner, c, 28.5, 4, 12.4, 2.6, 3)
    canopy(m, orchard, 38, 27, 3.7, 7.3, 2.7, 3)
    canopy(m, orchard, 38, 22, 2.7, 12.4, 2.3, 2.2)
    for t in (-14.5, -5, 5, 14.5):
        x, y = corner.xy(c+t, 4.6)
        m.column(x, y, 0, .62, 5.9, RED, 12 if m.detail else 5, cap=False)
    m.light(*corner.xy(c, 3), 4.4, 12, "ffc98a")
    m.light(*orchard.xy(38, 1.5), 4.4, 8, "ffc98a")
    m.light(*street[0].xy(26, .6), 4, 8, "ffc98a")
    service(m, rear)


def service(m, rear):
    """Plain white parking decks at the back, plus roof plant."""
    for j, wall in enumerate(rear):
        wall.panel(wall.length/2, .2, wall.length, 25.4, WHITE, .05)
        for f in range(7):
            wall.panel(wall.length/2, 2.4+f*3.2, wall.length-(2 if wall.length > 20 else 0), 1.25, "34373a", .09)
    m.prism([(22, 7), (56, 7), *REAR, (22, 31)], 22.2, 25.6, WHITE, cap="c4c2ba")
    m.box(17, -3, 22.2, 11, 13, 6.4, WHITE, top=SHADE, bottom=False)
    m.box(-19, 25.8, 22.2, 19, 7, 4.4, WHITE, top=SHADE, bottom=False)
    m.box(44, 20, 25.6, 10, 11, 2.6, SHADE, bottom=False)
    if m.detail:
        for x in (-25, -19, -13):
            m.column(x, 25.8, 26.6, 1.5, .5, metal("8c9191"), 12)
        for x in (30, 34):
            for y in (16, 21):
                m.box(x, y, 25.6, 2.6, 2.6, 1.5, metal("a5aaaa"), bottom=False)
    # Hotel pool terrace beside the tower, with its small garden pavilion.
    m.box(37, -22, 22.2, 28, 15, .3, pavers("c2ab8c"), bottom=False)
    m.box(39, -22, 22.5, 16, 7, .12, water("5fb3bd"), bottom=False)
    roof = rectangle(27.5, -25, 6.4, 6.4)
    if m.detail:
        for x, y in rectangle(27.5, -25, 4.4, 4.4):
            m.column(x, y, 22.5, .16, 2.7, OXBLOOD, 6, cap=False)
    m.prism(roof, 25.1, 26.9, "4c5552", roof=rectangle(27.5, -25, 1, 1), bottom=True)
    for x, y, h in ((25, -16.5, 4), (49, -16.5, 4.5), (49, -27.5, 4)):
        m.tree(x, y, 22.4, h, "palm")


def grounds(m):
    ring = [tuple(p) for p in PLACE["lot"]["ground"]]
    m.cap(ring, .06, pavers("c4bcae"))
    # A planted drop-off fills the deep corner, with a blank stone sign wall.
    corner, scotts = m.wall(FRONT[1], FRONT[2]), m.wall(FRONT[0], FRONT[1])
    c = corner.length/2
    hedge, bed = leaf("4f7a45"), leaf("5d8a4e")
    for wall, s, w, out in ((corner, c, 30, 14.5), (scotts, 24, 32, 12)):
        wall.box(s, .06, w, 3.4, 1, hedge, out, top=bed)
        for t in (-.36, 0, .36):
            m.tree(*wall.xy(s+t*w, out), .9, 9.5, "palm")
    corner.box(c, .06, 9, .7, 2.5, "aaa294", 17, top=SHADE)


def build(m):
    grounds(m)
    podium(m)
    tower(m)
