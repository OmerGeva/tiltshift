"""Teatro José Peón Contreras, Mérida, before the 2022 fire.

The Calle 60 doors face -Y. The open loggia turns along the left flank.
All dimensions, the turn relative to west and the roof profile are estimates.
"""
from math import cos, pi, sin

from art import glass, lit_stone, metal, standing_seam, washed, window

FRONT, BACK, HALF = -29.0, 29.0, 18.6
STEP_HALF, STEP_DEPTH = 18.0, 1.36
# The site point represents the entrance range, with the skylight over the foyer.
FOYER = -18.6
PLACE = dict(
    name="Teatro José Peón Contreras", at=[-89.62247572092305, 20.969488868219972],
    angle=-104, group="attraction", view=[0, -10-FOYER, 8.65, 19.42, 65, 139],
    anchor=[-4, .13-FOYER, 23.4], detail=74,
    # Follow the actual masonry base, including the continuous first tread.
    replace=[[(-HALF, FRONT-FOYER), (-STEP_HALF, FRONT-FOYER),
              (-STEP_HALF, FRONT-STEP_DEPTH-FOYER), (STEP_HALF, FRONT-STEP_DEPTH-FOYER),
              (STEP_HALF, FRONT-FOYER), (HALF, FRONT-FOYER),
              (HALF, BACK-FOYER), (-HALF, BACK-FOYER)]],
    lot=dict(ground=[-19.45, -30.7-FOYER, 19.45, 29.9-FOYER], surface="plaza"),
)

LIME = "ecd4af"
BASE = "cba783"
ROOF = "e1dbca"
GOLD = "c19360"
TRIM = washed("fff0cf")
STONE = lit_stone("e2b987")
PALE = "f6e5c9"
DARK = glass("3c3431")
WOOD = "503228"
BAYS = (-15, -7.5, 0, 7.5, 15)


def block(m, left, front, right, back, z, top, tint, roof=None):
    m.box((left+right)/2, (front+back)/2, z, right-left, back-front,
          top-z, tint, top=roof, bottom=False)


def surround(m, x, z, width, h, front):
    """Thin dressed returns and a dark, panelled surface behind them."""
    m.box(x, front+.04, z, width, .21, h, "31231e")
    m.box(x, front-.025, z+.06, width-.19, .13, h-.13, WOOD)
    if not m.detail:
        return
    for sign in (-1, 1):
        m.box(x+sign*(width/2+.085), front-.05, z, .17, .16, h, STONE)
        m.box(x+sign*width*.221, front-.1, z+.21, width*.345, .072, h-.48, "6b4635")
        for down, rise in [(.44, .76), (1.47, 1.35), (3.11, .58)]:
            m.box(x+sign*width*.221, front-.15, z+down, width*.266, .041, rise, WOOD)
    m.box(x, front-.12, z+h-.89, width-.15, .125, .12, "261e1a")
    m.box(x, front-.12, z+1.78, .055, .1, .3, GOLD)


def entrance(m):
    # A recessed solid inner line behind the five breaks in the ashlar courses.
    block(m, -HALF, FRONT+.36, HALF, -11.5, 0, 6.18, BASE, "c4ab8c")
    spans = list(zip([-HALF]+[x+1.3 for x in BAYS], [x-1.3 for x in BAYS]+[HALF]))
    for l, r in spans:
        block(m, l, FRONT, r, FRONT+.36, 0, 5.98, "ae8660" if m.detail else "e2bc97", False)
        if m.detail:
            for j in range(11):
                low = .48+j*.5
                block(m, l, FRONT-.115, r, FRONT+.015, low, low+.452,
                      "e2bc97" if j % 3 else "dfb892")
            block(m, l, FRONT-.13, r, FRONT+.015, 0, .45, "ba956d")
            for j in range(11):
                seam = (l+r)*.5 + (j % 2-.5)*(r-l)*.39
                y = FRONT-.14
                z = .48+j*.5
                m.quad((seam-.024, y, z), (seam+.024, y, z), (seam+.024, y, z+.45),
                       (seam-.024, y, z+.45), "aa835b")
        # Amber pools between entrances leave the door recesses in shadow.
        x = (l+r)/2
        m.light(x, FRONT-.72, 1.24, 3.43, "ffa12d")
        m.light(x, FRONT-.88, 4.78, 3.96, "ffa12f")
        if m.detail:
            m.box(x, FRONT-.16, 2.27, .145, .19, .31, "725334")
            m.box(x, FRONT-.186, 2.54, .19, .22, .053, "d4ae6b")
    for side in (-1, 1):
        # The two rusticated corner pilasters project beyond the grooves.
        for outer in (False, True):
            x = side*(17.84 if outer else 12.13)
            if m.detail:
                for i in range(11):
                    m.box(x, FRONT-.184, .48+i*.5, 1.02, .164, .452,
                          "e9c59a" if i%3 else "e7c097", bottom=False)
                m.box(x, FRONT-.19, .01, 1.09, .23, .445, "c79e76", bottom=False)
                m.box(x, FRONT-.165, 5.81, 1.15, .34, .16, PALE, bottom=False)
            else:
                m.box(x, FRONT-.12, .4, 1.07, .24, 5.5, STONE)
            m.light(x, FRONT-.72, 6.45, 2.03, "ffbe5a")
    for x in BAYS:
        surround(m, x, .44, 2.6, 4.5, FRONT+.29)
        block(m, x-1.3, FRONT-.11, x+1.3, FRONT+.36, 4.94, 5.98, STONE, False)
        if m.detail:
            # Dressed doorway returns and the five stones of the flat arch.
            for side in (-1, 1):
                m.box(x+side*1.32, FRONT+.095, .48, .138, .48, 4.49, "edcbab")
            for j in range(-2, 3):
                def point(a, over):
                    return (x+a*(.76 if over else .52), FRONT-.19,
                            (5.9 if over else 4.95)-(.09 if abs(j)==0 else 0))
                m.quad(point(j-.47, 0), point(j+.47, 0), point(j+.47, 1),
                       point(j-.47, 1), PALE if j==0 else "e4c29d")
    for j in range(3 if m.detail else 1):
        h = .155 if m.detail else .465
        block(m, -STEP_HALF, FRONT-STEP_DEPTH+.36*j, STEP_HALF, FRONT+.39,
              h*j, h*(j+1), "c6ac92", "ead3b5")
    block(m, -18.88, FRONT-.38, 18.88, -11.46, 5.98, 6.27, PALE)
    block(m, -18.68, FRONT-.07, 18.68, FRONT+.56, 6.27, 6.93, STONE)
    block(m, -18.8, FRONT-.21, 18.8, FRONT+.6, 6.93, 7.09, PALE)


def shaft(m, x, y):
    n = 10 if m.detail else 6
    m.column(x, y, 7.05, .41, 5.44, TRIM, n, .324, cap=False)
    if m.detail:
        m.column(x, y, 7.06, .515, .17, PALE, n)
        m.column(x, y, 7.23, .445, .115, PALE, n)
        m.column(x, y, 12.02, .39, .115, PALE, n)
        m.column(x, y, 12.14, .35, .39, STONE, n, .54, cap=False)
        m.box(x, y, 12.5, 1.12, 1.12, .17, TRIM, top=False)
        for j in range(8):
            a = j*pi/4
            m.column(x+.43*cos(a), y+.43*sin(a), 12.25, .081, .27, PALE, 4, .135, cap=False)
    else:
        m.column(x, y, 12.15, .37, .54, PALE, 6, .58, cap=False)
    m.light(x, y-.56, 7.34, 3.12, "fff1cc")
    m.light(x, y-.76, 12.2, 2.21, "ffe3af")


def end_bay(m, x):
    # The arch is open all the way through. A curved pediment crowns the pier.
    y, z, r = FRONT-.13, 10.54, 1.63
    for side in (-1, 1):
        a, b = sorted((x+side*r, x+side*3.6))
        block(m, a, y, b, y+1.06, 6.26, 12.68, STONE, False)
        m.box(x+side*(r+.27), y-.08, 7.05, .5, .22, 5.63, TRIM, top=False)
        if m.detail:
            for h in (7.12, 10.49, 12.36):
                m.box(x+side*(r+.27), y-.1, h, .74, .38, .18, PALE)
    n = 16 if m.detail else 8
    def arc(j, radius, y):
        a = pi*j/n
        return (x-radius*cos(a), y, z+radius*sin(a))
    for j in range(n):
        a, b = arc(j, r, y), arc(j+1, r, y)
        m.quad(a, b, (b[0], y, 12.68), (a[0], y, 12.68), LIME)
        m.quad(a, arc(j, r, y+1.06), arc(j+1, r, y+1.06), b, PALE)
        m.quad(arc(j, r, y-.09), arc(j+1, r, y-.09), arc(j+1, r+.22, y-.09),
               arc(j, r+.22, y-.09), TRIM)
    if m.detail:
        m.box(x, y-.12, 12.05, .32, .32, .49, TRIM)
        for j in range(1, n, 2):
            a, b, c = arc(j, r-.01, y+.39)
            m.beam((a, b, c), (a, b+.14, c), .102, LIME, 6)
    block(m, x-3.55, y-.16, x+3.55, y+3.5, 14.18, 16.82, LIME, ROOF)
    block(m, x-3.66, y-.3, x+3.66, y+3.65, 16.82, 17.04, PALE)
    if m.detail:
        m.box(x, y-.2, 15.86, 5.77, .14, .72, PALE)
        m.box(x, y-.3, 15.96, 5.42, .09, .49, "e5c7a1")
    for j in range(n):
        def crown(i, up):
            t = i*2/n-1
            return x+3.25*t, y-.39, 14.49+1.13*(1-t*t)+up
        m.quad(crown(j, 0), crown(j+1, 0), crown(j+1, .24), crown(j, .24), TRIM)
        if m.detail:
            m.quad(crown(j, -.10), crown(j+1, -.10), crown(j+1, 0), crown(j, 0), GOLD)
    m.light(x, y-.9, 14.64, 3.36, "ffce72")
    for side in (-1, 1):
        m.light(x+side*1.91, y-.63, 7.64, 2.44, "ffe8bf")


def gallery(m):
    # Recessed foyer wall with doors to the loggia.
    block(m, -16.44, -24.7, 16.44, -11.5, 6.18, 12.67, "c49768", False)
    foyer = m.wall((-16.44, -24.7), (16.44, -24.7))
    for j in range(9):
        s = 2.37+j*3.52
        foyer.arch(s, 6.22, 2.05, 4.97, washed("a87c50") if j in (1, 4, 6) else DARK)
        if m.detail:
            for sign in (-1, 1):
                foyer.box(s+sign*1.14, 6.2, .18, .2, 4.21, LIME, .05)
            foyer.panel(s, 9.9, 2.1, .125, "ac8557", .11)
            foyer.panel(s, 6.33, .1, 3.56, "64432d", .12)
    for x in (-15, 15):
        end_bay(m, x)
    for x in (-7.5, 0, 7.5):
        for side in (-1, 1):
            shaft(m, x+1.47*side, FRONT+.48)
    for x in (-3.75, 3.75):
        m.box(x, FRONT+.47, 6.96, 1.56, 1.06, 5.71, STONE, top=False)
        if m.detail:
            for d in (-.59, .59):
                m.box(x+d, FRONT-.12, 7.05, .19, .28, 5.53, PALE)
            for z in [7.19, 11.38, 12.24]:
                m.box(x, FRONT-.12, z, 1.65, .33, .19, TRIM)
            m.box(x, FRONT-.11, 8.24, .76, .15, 2.31, LIME)
    for side in (-1, 1):
        for y in (-25.2, -20.4, -15.45):
            shaft(m, side*18.05, y)
        for y, d in [(-27.85, 2.3), (-22.8, 2.2), (-17.9, 2.2), (-12.65, 2.4)]:
            m.box(side*18.05, y, 6.16, 1.09, d, 6.51, STONE, top=False)
        m.box(side*18.25, -20.2, 6.25, .73, 17.59, .67, STONE)
        m.box(side*18.3, -20.2, 6.92, .88, 17.59, .16, TRIM)
        if m.detail:
            for y in (-24.25, -19.8, -15.35):
                m.box(side*16.47, y, 7.22, .12, 2.18, 3.91, DARK)
    m.box(0, -20.27, 12.65, 37.28, 17.8, 1.56, STONE, top=ROOF)
    for h, width, depth, height, paint in [
            (12.68, 37.7, 18.04, .23, TRIM), (13.89, 37.92, 18.29, .34, PALE)]:
        m.box(0, -20.23, h, width, depth, height, paint, top=ROOF)
    for x in (-7.5, 0, 7.5):
        m.light(x, FRONT-.76, 14.31, 2.57, "ffcb68")
    # Break the skyline between the two projecting curved ends.
    m.box(0, -28.7, 14.21, 37.3, .6, 1.04, LIME)
    m.box(0, -28.7, 15.25, 37.55, .79, .15, PALE)
    for x in (-18.29, 18.29):
        m.box(x, -19.99, 14.22, .54, 17.05, .73, LIME)
    if m.detail:
        for i in range(-18, 19):
            m.box(i*.985, FRONT-.2, 13.13, .75, .12, .53, PALE)
            x = i*.985
            m.beam((x, FRONT-.24, 13.39), (x, FRONT-.36, 13.39), .187, STONE, 8)
        for x in (-7.5, 0, 7.5):
            m.box(x, FRONT-.09, 14.22, .95, .19, 1.16, STONE)
            m.beam((x, FRONT-.16, 14.78), (x, FRONT-.29, 14.78), .356, PALE, 14)
            m.beam((x, FRONT-.28, 14.78), (x, FRONT-.32, 14.78), .247, LIME, 12)
        for x in (-9.66, -5.36, -2.14, 2.14, 5.36, 9.66):
            m.box(x, FRONT-.036, 14.38, 2.72, .13, .68, "f8ebd1")
        for j in range(4):
            m.box(0, -28.4+j*1.32, 12.51, 35.85, .17, .16, PALE)


def wings(m):
    # The lower service range and the taller stage enclosure read separately.
    block(m, -HALF, -11.5, HALF, BACK, 0, 13.58, LIME, ROOF)
    for side in (-1, 1):
        x = HALF*side
        face = (m.wall((x, -11.5), (x, BACK)) if side==1
                else m.wall((x, BACK), (x, -11.5)))
        face.box(20.25, .02, 40.5, .21, .65, "b99c7a")
        face.box(20.25, 6.02, 40.5, .34, .24, PALE)
        face.box(20.25, 13.45, 40.6, .45, .37, PALE)
        for j in range(9):
            u = 2.4+4.47*j
            s = u if side==1 else 40.5-u
            if j in (0, 4, 8):
                face.arch(s, .16, 2.47, 4.71, WOOD, .07, 8 if m.detail else 4)
            else:
                face.panel(s, 1.25, 1.29, 2.67, DARK)
            if side==1 or j in (0, 1, 6, 8):
                face.panel(s, 8.6, 1.59, 2.92, window("705445") if j in (0, 6) else DARK)
                if m.detail:
                    face.box(s, 8.37, 1.98, .32, .22, PALE, .07)
                    face.panel(s, 8.6, .093, 2.92, STONE, .12)
                    face.panel(s, 10.67, 1.57, .118, STONE, .11)
            if m.detail and j<8:
                face.box(s+side*2.19, 6.33, .45, .25, 7.1, "e6ccaa")
        if m.detail:
            for j in range(10):
                face.panel(20.25, 1+j*.5, 40.47, .044, "b89771", .025)
        wall = (m.wall((x, FRONT), (x, -11.5)) if side==1
                else m.wall((x, -11.5), (x, FRONT)))
        for i in range(3):
            wall.panel(3.96+4.8*i, .53, 1.93, 4.23, WOOD)
        if m.detail:
            for j in range(10):
                wall.panel(8.75, 1+j*.5, 17.48, .05, "a9825c", .037)
        for y in (-26.3, -21.3, -16.7, -12.1):
            m.light(x+side*.48, y, 1.25, 2.83, "ffaf44")
            m.light(x+side*.65, y, 5.15, 2.95, "ffb857")
    rear = m.wall((HALF, BACK), (-HALF, BACK))
    for i in range(7):
        rear.panel(3+i*5.2, .2 if i==4 else 2.32, 4.2 if i==4 else 1.48,
                   4.6 if i==4 else 1.93, WOOD if i==4 else DARK, .05)
        if m.detail:
            rear.panel(3+i*5.2, 9.71, 1.71, 1.94, DARK, .06)
    rear.box(HALF, 13.42, HALF*2, .54, .42, PALE)
    block(m, -16.5, -11.52, 8.45, 11.1, 13.57, 17.25, "dac8aa", "f0ead8")
    for x in (-16.53, 8.45):
        m.box(x, -.2, 17.22, .36, 22.86, .49, LIME)
    m.box(-4, -11.54, 17.25, 25.33, .38, .45, LIME)
    block(m, -16.5, 10.98, 8.45, 28.63, 13.56, 19.65, "d9c5a5", False)
    # The ridge is parallel to the long axis of the auditorium.
    x, a, b = -4.03, 10.82, 28.85
    for edge in (-16.77, 8.71):
        u, v = sorted((x, edge))
        h1, h2 = (22.96, 19.65) if u==x else (19.65, 22.96)
        m.quad((u, a, h1), (v, a, h2), (v, b, h2), (u, b, h1), standing_seam("89959c"))
        if m.detail:
            for i in range(1, 12):
                t = i/12
                s = x+(edge-x)*t
                m.beam((s, a, 22.99-3.31*t), (s, b, 22.99-3.31*t), .056, metal("afb5b7"), 4)
    for y in (a, b):
        m.tri((-16.77, y, 19.64), (8.71, y, 19.64), (x, y, 22.96), "d9c5a5")
    if m.detail:
        m.box(x, 19.82, 22.94, .63, 18.1, .17, metal("b8bbaf"))
        for i in range(5):
            m.box(x+(i-2)*4.44, b-.27, 14.02, .43, .59, 5.6, LIME)
    # Small enclosed plant room and an offset run of rooftop services.
    block(m, 9.25, 13.1, 14.43, 18.28, 13.58, 15.97, "d2c7b0", ROOF)
    if m.detail:
        for i in range(3):
            m.box(12.24, 20.56+2.58*i, 13.63, 3.15, 1.7, 1.09, metal("b2b0a8"))
            for d in (-.69, .69):
                m.column(12.24+d, 20.56+2.58*i, 14.71, .58, .07, "5f6765", 10)
        for side in (-1, 1):
            m.box(12+side*2.4, 20.6, 14, .76, 12.65, .64, metal("ccc9bd"))


def roofscape(m):
    # Shallow ribbed dome over the hall, with a raised central ventilator.
    x, y = -4.05, .13
    n, steps = (32, 6) if m.detail else (16, 3)
    m.column(x, y, 17.24, 8.67, .58, "d1c3af", n)
    profile = [(8.55*cos(a*1.21/steps), 17.79+4.05*sin(a*1.21/steps))
               for a in range(steps+1)]
    m.lathe(x, y, profile, "f6f0dc", n)
    m.column(x, y, 21.39, 3.13, .71, "776c59", n)
    m.column(x, y, 22.09, 3.56, .27, "ece1c9", n)
    m.column(x, y, 22.36, 3.36, .46, ROOF, n, .83)
    if m.detail:
        for j in range(16):
            a = j*pi/8
            def rib(r, h, delta):
                return (x+r*cos(a+delta), y+r*sin(a+delta), h+.059)
            for (r, z), (r2, z2) in zip(profile, profile[1:]):
                m.quad(rib(r, z, -.008), rib(r, z, .008),
                       rib(r2, z2, .008), rib(r2, z2, -.008), "d6cebe")
            m.box(x+3.13*cos(a), y+3.13*sin(a), 21.47, .15, .15, .62, LIME)
    # Glazed lantern over the vestibule, distinctly lower than the dome.
    block(m, -4, -21.8, 4, -15.4, 14.18, 14.63, "d1c5b0", ROOF)
    block(m, -3.18, -21, 3.18, -16.2, 14.63, 15.69, "988d7c", False)
    for s in (-1, 1):
        edge = -18.6+s*2.66
        m.quad((-3.36, edge, 15.63), (3.36, edge, 15.63), (3.36, -18.6, 16.63),
               (-3.36, -18.6, 16.63), glass("637882") if s<0 else metal("91a2a4"))
        if m.detail:
            for i in range(-4, 5):
                m.beam((i*.81, edge, 15.66), (i*.81, -18.6, 16.66), .052, "c2bba7", 4)
    for x in (-3.18, 3.18):
        m.tri((x, -21.25, 15.65), (x, -15.95, 15.65), (x, -18.6, 16.63), ROOF)


def build(m):
    entrance(m)
    gallery(m)
    wings(m)
    roofscape(m)

    def local(p):
        return p[0], p[1]-FOYER, p[2]

    m.faces[:] = [(local(a), local(b), local(c), tint) for a, b, c, tint in m.faces]
    m.lights[:] = [(x, y-FOYER, *rest) for x, y, *rest in m.lights]
