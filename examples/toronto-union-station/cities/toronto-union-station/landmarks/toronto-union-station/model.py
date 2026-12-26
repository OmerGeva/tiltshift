"""Union Station headhouse, 65 Front Street West, Toronto.

The frame faces Front Street on negative Y, so +X runs toward York Street.
Plan positions follow the City's massing record. Heights between grade and the
ridge are estimates by eye. All carved names and crests are left blank.
"""
from art import (ashlar, brass, glass, metal, rectangle,
                 standing_seam, warm, washed)
from details import hip

PLACE = dict(
    name="Union Station",
    at=[-79.38055905, 43.64518334],
    angle=196.23,
    group="station",
    view=[0, -6, 12, 17.1, 55, 100],
    detail=70,
    # The two portico masks take 2 m of plaza, clear of the surveyed columns.
    replace=[[-114.7, -26.0, 114.7, 26.0], [22.3, -28.7, 42.6, -26.0], [-42.6, -28.7, -22.3, -26.0],
             [43.8, -36.7, 102.0, -26.0], [-102.0, -36.7, -43.8, -26.0]],
    lot=dict(ground=[-116, -37.4, 116, 27], surface="plaza"),
)

STONE = ashlar("d6c9ae")
PLAIN = "d9ccb2"
TRIM = "e6dbc3"
SHADE = ashlar("b9ab90")
COLUMN = washed("dccaa8")
SOFFIT = washed("a99a80")
GRAVEL = "a3978a"
ROOF = standing_seam("6f6862")
COPPER = standing_seam("7fa391")
DARK = glass("37434a")
PANE = glass("46545b")
FRAME = metal("4b5250")
SKY = glass("7d9296")
LIT = [warm("716c5c"), warm("7a7260"), warm("686a62")]

HALL = 39.7                 # half length of the Great Hall block
END = 114.0                 # half length of the wings
CORNICE, WING, ATTIC, EAVE, RIDGE = 15.1, 18.9, 20.8, 27.3, 34.3
COLONNADE = [2.2, 6.6, 11.0, 15.4, 19.8]
PORTICO = [25.4, 29.2, 34.3, 38.2]


def block(m, x0, y0, x1, y1, z, top, tint, cap=None, bottom=False):
    m.prism([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], z, top, tint, cap, bottom=bottom)


def span(side, a, b):
    """The same stretch of X on either half of the building."""
    return (a, b) if side > 0 else (-b, -a)


def opening(w, s, z, width, h, seed, rate=5, sill=True):
    on = (seed*37 + seed//5*11) % 23 < rate
    w.panel(s, z, width, h, LIT[seed % 3] if on else (PANE if seed % 4 else DARK), .05)
    if w.model.detail:
        w.panel(s, z+h*.5-.05, width, .1, FRAME, .09)
        if sill:
            w.box(s, z-.24, width+.36, .3, .24, TRIM, .12)


def band(w, z, h, out, tint=TRIM):
    w.box(w.length/2, z, w.length+2*out, out, h, tint, out/2)


def dentils(w, z, step=1.05):
    if w.model.detail:
        n = int(w.length/step)
        for i in range(n):
            w.panel((i+.5)*w.length/n, z, step*.48, .3, SHADE, .06)


def wing(m, side):
    x0, x1 = span(side, HALL, END)
    outer = [(x0, -22.2), (x1, -22.2), (x1, 26.0), (x0, 26.0)]
    # West light court is open for its full length. The east one is partly roofed.
    far = 90.1 if side > 0 else 59.4
    c0, c1 = span(side, HALL, far)
    court = [(c0, -6.4), (c1, -6.4), (c1, 6.7), (c0, 6.7)]
    m.sides(outer, 0, outer, WING, STONE)
    m.cap(outer, WING-.02, GRAVEL, [court[::-1]])
    m.sides(court[::-1], 10.2, court[::-1], WING-.02, PLAIN)
    m.cap(court, 10.2, "8f8a82")
    for j, w in enumerate(m.walls(court[::-1])):
        n = max(2, round(w.length/4.3))
        if w.length > 15:
            for i in range(n):
                opening(w, (i+.5)*w.length/n, 15.2, 2.9, 1.5, 7*i+31*j+(side > 0), 8, False)
    if side > 0:
        m.box((c0+c1)/2, .2, 10.2, 43, 6.2, .5, SKY)
    else:
        hip(m, (c0+c1)/2+3.4, .1, 10.2, 8, 8, 2.8, COPPER, 0)

    walls = m.walls(outer)
    front, back = walls[0], walls[2]
    street = walls[1] if side > 0 else walls[3]
    # Fourteen bays, three windows high, between portico and corner pavilion.
    a0, a1 = span(side, 40.6, 99.4)
    for i in range(14):
        s = a0-x0 + (i+.5)*(a1-a0)/14
        for f, (z, h, wd) in enumerate([(1.9, 3.5, 2.0), (7.3, 2.75, 1.75), (11.7, 1.85, 1.75)]):
            opening(front, s, z, wd, h, i*3+f*17+(50 if side > 0 else 9))
        if m.detail:
            front.panel(s+2.1 if i < 13 else s-2.1, 1.3, .09, CORNICE-2.1, SHADE, .04)
    for w, bays, lo, hi in ((street, 9, 0, 38.9), (back, 17, 0, back.length)):
        if w is street and side < 0:
            lo, hi = 0, 38.9
        elif w is street:
            lo, hi = w.length-38.9, w.length
        rows = [(1.9, 3.3), (7.3, 2.5), (11.7, 1.85), (16.35, 1.6)] if w is street else [(11.7, 1.85), (16.0, 1.6)]
        for i in range(bays):
            for f, (z, h) in enumerate(rows):
                opening(w, lo+(i+.5)*(hi-lo)/bays, z, 1.75, h, i*5+f*13+bays+(4 if side > 0 else 21))
    for w in (front, street):
        band(w, 0, 1.15, .22, SHADE)
        if m.detail:
            band(w, 6.05, .32, .14)
    for w in (front, street, back):
        band(w, CORNICE, .75, .75 if w is front else .3)
        band(w, WING-.45, .55, .3)
        if w is not back:
            dentils(w, WING-.8)
    pavilion(m, side)
    skylights(m, side)


def pavilion(m, side):
    x0, x1 = span(side, 99.4, 114.6)
    ring = [(x0, -24.6), (x1, -24.6), (x1, -12.9), (x0, -12.9)]
    m.prism(ring, 0, 20.2, STONE, GRAVEL)
    walls = m.walls(ring)
    street = walls[1] if side > 0 else walls[3]
    for w in (walls[0], street):
        mid, half = w.length/2, w.length/2
        band(w, 0, 1.15, .25, SHADE)
        band(w, CORNICE, .8, .85)
        dentils(w, CORNICE-.36)
        w.arch(mid, 1.5, 4.1, 8.6, DARK, .06, 12 if m.detail else 6)
        for i in range(3 if w is walls[0] else 2):
            u = (i-1)*2.75 if w is walls[0] else (i-.5)*2.75
            opening(w, mid+u, 11.35, 1.55, 2.0, i*7+(3 if side > 0 else 12)+int(w.length), 5, False)
        for u in (half-.95, half-3.1):
            for t in (-u, u):
                w.box(mid+t, 1.15, 1.5, .34, 12.35, PLAIN, .17)
                if m.detail:
                    w.box(mid+t, 13.5, 1.8, .55, .4, TRIM, .25)
        if m.detail:
            for z in (3.8, 5.6, 7.4):
                w.panel(mid, z, 4.0, .11, FRAME, .1)
            for t in (-1.05, 0, 1.05):
                w.panel(mid+t, 1.5, .11, 7.9, FRAME, .1)
            w.box(mid, 9.7, .75, .6, 1.25, TRIM, .3)
    for w in walls:
        band(w, 19.7, .6, .32)
        if w in walls[:2] or w is street:
            dentils(w, 19.35)
    hip(m, side*107, -18.7, 20.3, 11.4, 8.4, 2.5, COPPER if side < 0 else standing_seam("8b857c"), 3.4)


def skylights(m, side):
    def light(x, y, w=3.1, d=2.3):
        base = .42 if m.detail else 0
        if m.detail:
            m.box(x, y, WING-.02, w, d, base, "77736a", top=False, bottom=False)
        hip(m, x, y, WING-.02+base, w, d, 1.04-base, SKY)
    for i in range(6):
        light(side*(47+i*8.7), -14.6)
    if side > 0:
        for y in (-7, 0, 7, 14, 20):
            light(105.5, y, 2.6, 2.9)
        light(96, 10)
    else:
        for i in range(5):
            light(-(64+i*8.2), -3.2)
        for i in range(3):
            light(-(48+i*8.2), 14.5)
        for y in (-5, 2, 9, 16):
            light(-105, y, 4.4, 2.1)
        # Plant room and its glazed lantern on the Bay Street wing.
        m.box(-84, 11.5, WING-.02, 13, 7.2, 2.7, "b9b1a2", top=GRAVEL, bottom=False)
        hip(m, -85.6, 11.5, WING+2.68, 6.2, 5.2, 1.7, COPPER, 1.4)
        m.box(-81.5, 4.2, WING-.02, 5.6, 3.6, 2.2, metal("8d9292"), bottom=False)
        if m.detail:
            m.column(-81.5, 4.2, WING+2.18, 1.35, .5, metal("646a6b"), 12)
            m.beam((-94, -8, WING+.5), (-92, 5, WING+.5), .38, metal("a6aaa7"), 6)


def loggia(m):
    """Twenty-two columns: ten in the centre, and six in each end portico."""
    block(m, -HALL, -23.4, HALL, -14.1, 12.3, ATTIC, STONE, GRAVEL)
    m.quad((-HALL, -16.5, 12.3), (HALL, -16.5, 12.3), (HALL, -23.4, 12.3), (-HALL, -23.4, 12.3), SOFFIT)
    rear = m.wall((-HALL, -16.5), (HALL, -16.5))
    rear.panel(HALL, 0, 2*HALL, 12.3, washed("b59c76"), 0)
    for i in range(9):
        s = HALL+(i-4)*4.4
        rear.panel(s, 4.1, 2.75, 6.9, LIT[i % 3] if i in (1, 4, 5, 8) else DARK, .06)
        rear.panel(s, .1, 1.9, 2.7, LIT[1] if i in (2, 6) else DARK, .06)
        if m.detail:
            for t in (-.69, 0, .69):
                rear.panel(s+t, 4.1, .1, 6.9, FRAME, .1)
            for k in range(1, 6):
                rear.panel(s, 4.1+k*1.15, 2.75, .08, FRAME, .1)
            rear.box(s, 3.75, 3.1, .3, .32, TRIM, .14)
    front = m.wall((-23.4, -23.4), (23.4, -23.4))
    band(front, CORNICE, .75, .75)
    band(front, 13.65, .16, .08)
    # The inscribed frieze stays an unlettered panel.
    front.panel(23.4, 16.75, 36, 2.75, PLAIN, .05)
    dentils(front, ATTIC-.85)
    band(front, ATTIC-.5, .6, .3)
    for x in COLONNADE:
        for side in (-1, 1):
            column(m, side*x, -22.4)
    for side in (-1, 1):
        x0, x1 = span(side, 23.4, HALL)
        block(m, x0, -25.9, x1, -23.4, 12.3, CORNICE+.1, STONE, bottom=True)
        block(m, x0+.3, -25.2, x1-.3, -23.4, CORNICE, ATTIC, STONE, GRAVEL)
        ring = [(x0, -25.9), (x1, -25.9), (x1, -22.3), (x0, -22.3)]
        for w in m.walls(ring)[:2]+m.walls(ring)[3:]:
            band(w, CORNICE, .8, .75)
            dentils(w, CORNICE-.36)
        top = m.wall((x0+.3, -25.2), (x1-.3, -25.2))
        band(top, ATTIC-.5, .6, .3)
        dentils(top, ATTIC-.85)
        for i in range(3 if m.detail else 0):
            top.panel(top.length*(i+.5)/3, 16.6, 4.1, 2.8, PLAIN, .05)
        for x in PORTICO:
            column(m, side*x, -24.9)
            if x in PORTICO[1:3]:
                column(m, side*x, -22.4)
        for x in (24.8, 38.1):
            m.box(side*x, -22.3, 0, 3.0, 2.2, 12.3, PLAIN, top=False, bottom=False)
        for i in range(3):
            s = HALL+side*(31.6+(i-1)*4.75)
            rear.arch(s, 3.4, 3.5, 7.5, LIT[i] if i != 1 else DARK, .07, 12 if m.detail else 6)
            rear.panel(s, .05, 2.9, 2.75, DARK if i != 1 else LIT[0], .07)
            if m.detail:
                for t in (-.88, 0, .88):
                    rear.panel(s+t, 3.4, .1, 7.0 if t else 7.45, FRAME, .11)
                for k in range(1, 5):
                    rear.panel(s, 3.4+k*1.2, 3.5, .09, FRAME, .11)
                rear.box(s, 2.85, 3.9, .4, .5, TRIM, .2)
        m.light(side*31.6, -19.6, 6.5, 11, "ffc37c")
    for x in (-15.4, -6.6, 6.6, 15.4):
        m.light(x, -19, 6, 8.5, "ffc37c")


def column(m, x, y):
    n = 14 if m.detail else 5
    z = .95 if m.detail else 0
    m.column(x, y, z, .79, 11.4-z, COLUMN, n, .64, cap=False)
    if m.detail:
        m.box(x, y, 0, 1.85, 1.85, .95, PLAIN, bottom=False)
        m.column(x, y, 11.1, .68, .16, TRIM, n)
        m.column(x, y, 11.4, .65, .42, TRIM, n, .95, cap=False)
    m.box(x, y, 11.8 if m.detail else 11.4, 1.95, 1.95, .5 if m.detail else .9, TRIM, top=False)


def hall(m):
    block(m, -HALL, 14.3, HALL, 23.8, 0, 18.2, STONE, GRAVEL)
    ring = [(-HALL, -14.1), (HALL, -14.1), (HALL, 14.3), (-HALL, 14.3)]
    m.sides(ring, 10.2, ring, EAVE, STONE)
    walls = m.walls(ring)
    for w in walls:
        band(w, EAVE-.75, .85, .55)
        dentils(w, EAVE-1.1)
    hip(m, 0, .1, EAVE+.1, 2*HALL+.7, 29.1, RIDGE-EAVE-.1, ROOF, 52)
    for i in range(5):
        s = HALL+(i-2)*9.2
        opening(walls[0], s, 22.4, 1.7, 2.5, 8, 23)
        opening(walls[2], s, 21.2, 2.3, 2.2, i+40, 4)
    # The four-storey end windows look out over the light courts.
    for w in (walls[1], walls[3]):
        w.arch(w.length/2, 11.2, 12.2, 13.6, warm("8f8468"), .08, 20 if m.detail else 10)
        if m.detail:
            for t in (-4, -2, 0, 2, 4):
                w.panel(w.length/2+t, 11.2, .2, 7.4+(6.1**2-t*t)**.5, FRAME, .14)
            for z in (13.6, 16, 18.4, 21):
                w.panel(w.length/2, z, 12.1 if z < 19 else 10.8, .18, FRAME, .14)
    pitch = (RIDGE-EAVE-.1)/14.55
    for face in (-1, 1):
        for i in range(5):
            x, y = (i-2)*8.4, face*10.3
            z = EAVE+.1+(14.55-abs(y))*pitch
            m.box(x, y, z-.75, 3.4, 2.0, 1.3, metal("59534e"), top=ROOF, bottom=False)
    # Hip-end roof lights, laid just over the metal.
    slope = (RIDGE-EAVE-.1)/(HALL+.35-26)
    for side in (-1, 1):
        for y in (-6.6, -3.2, 3.2, 6.6) if m.detail else (-5, 5):
            a, b = 34.3, 31.6
            half = 1.1 if m.detail else 2.6
            za, zb = (EAVE+.24+(HALL+.35-q)*slope for q in (a, b))
            pts = [(side*a, y-side*half, za), (side*a, y+side*half, za),
                   (side*b, y+side*half, zb), (side*b, y-side*half, zb)]
            m.quad(*pts, SKY)
        m.box(side*37.4, 12.1, EAVE, 2.7, 2.7, 3.4, "7a6e60", top=ROOF, bottom=False)
        m.box(side*37.4, 12.1, EAVE+3.4, 3.1, 3.1, .35, "a4967f")
    # Low plant between the hall and the train shed.
    for x, length in ((-20, 27), (18, 25)):
        m.box(x, 18.4, 18.2, length, 2.6, 1.3, metal("8b8d89"), bottom=False)
    m.box(0, 20, 18.2, 8.4, 5.4, .7, "8a857c", top=SKY, bottom=False)


def moat(m, side):
    """The glazed cover over the sunken forecourt, inside its stone parapet."""
    x0, x1 = span(side, 43.8, 102.0)
    mid, length = (x0+x1)/2, x1-x0
    m.box(mid, -36.4, 0, length, .6, 1.15, STONE, top=TRIM, bottom=False)
    for x in (x0+.3, x1-.3):
        m.box(x, -29.6, 0, .6, 13.0, 1.15, STONE, top=TRIM, bottom=False)
    lo, hi = (x0+.7, -35.6, .5), (x1-.7, -25.4, 1.5)
    m.quad(lo, (hi[0], lo[1], .5), (hi[0], hi[1], 1.5), (lo[0], hi[1], 1.5), glass("566a72"))
    m.quad((lo[0], lo[1], .06), (hi[0], lo[1], .06), (hi[0], hi[1], .06), (lo[0], hi[1], .06), "6d6a64")
    n = 14 if m.detail else 0
    for i in range(n+1 if n else 0):
        x = lo[0]+(hi[0]-lo[0])*i/n
        m.beam((x, lo[1], .56), (x, hi[1], 1.56), .07, metal("c5cbc9"), 4)


def build(m):
    hall(m)
    loggia(m)
    for side in (-1, 1):
        wing(m, side)
        moat(m, side)
    # Bare flagpoles above the street parapets.
    for x in (-48, -62, 86):
        m.column(x, -20.6, WING, .16, 10.6, metal("d8d6cd"), 6, .07)
        if m.detail:
            m.dome(x, -20.6, WING+10.6, .2, .2, brass("c9a45c"), 6, 2)
