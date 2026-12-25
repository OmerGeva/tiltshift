"""2402–2426 Guadalupe Street, the Varsity Theater row on the Drag · Austin, Texas."""
from architecture import marquee
from art import (
    ashlar, glass, lit, lit_stone, metal, pavers, standing_seam, washed, window,
)

PLACE = {'name': 'Varsity Theater Block',
 'at': [-97.7418562, 30.2881573],
 'angle': -4.55,
 'group': 'building',
 'view': [2, -6, 4.5, 19.0, 56, -52],
 'detail': 60,
 'replace': [[0, 0, 3, 3]],
 'anchor': [14, -30, 15]}

FRONT = 15.8        # the Guadalupe building line
BASE = -1.7         # below the lowest sidewalk, at 24th Street
DARK = glass("3c4a52")
LIT = window("8a7b62")
ROOF = "b9b8b3"


def shell(m, x0, x1, y0, y1, top, wall, roof=ROOF, lip=.35):
    """Flat roof behind a parapet. 'top' is the roof, the lip rises above it."""
    m.prism([(x0,y0),(x1,y0),(x1,y1),(x0,y1)], BASE, top+lip, wall, cap=False)
    if not m.detail:
        m.cap([(x0,y0),(x1,y0),(x1,y1),(x0,y1)], top+lip, roof)
        return
    t = .28
    a, b, c, d = x0+t, x1-t, y0+t, y1-t
    inner = [(a,c),(b,c),(b,d),(a,d)]
    m.cap([(x0,y0),(x1,y0),(x1,y1),(x0,y1)], top+lip, wall, holes=[inner[::-1]])
    m.cap(inner, top, roof)
    ring = inner[::-1]
    m.sides(ring, top, ring, top+lip, wall)


def storefront(m, w, s, z, width, height, pane, frame, panes=3, out=.05):
    """Glazed opening with a transom. Only the bars disappear at a distance."""
    w.panel(s, z, width, height, pane, out)
    if m.detail:
        for j in range(panes+1):
            w.panel(s+(width-.09)*(j/panes-.5), z, .09, height, frame, out+.05)
        w.panel(s, z+height*.73, width, .08, frame, out+.05)
        w.panel(s, z+height-.07, width, .09, frame, out+.06)


def awning(m, w, s, z, width, drop, reach, cloth):
    """Sloping fabric with closed cheeks and a short valance."""
    a, b = s-width/2, s+width/2
    m.quad(w.pt(a,z-drop,reach), w.pt(b,z-drop,reach), w.pt(b,z,.06), w.pt(a,z,.06), cloth)
    m.quad(w.pt(a,z-drop-.22,reach), w.pt(b,z-drop-.22,reach),
           w.pt(b,z-drop,reach), w.pt(a,z-drop,reach), cloth)
    m.tri(w.pt(a,z-drop,.06), w.pt(a,z-drop,reach), w.pt(a,z,.06), cloth)
    m.tri(w.pt(b,z-drop,reach), w.pt(b,z-drop,.06), w.pt(b,z,.06), cloth)


def unit(m, x, y, z, w, d, h):
    """Packaged rooftop plant on a curb, with one fan."""
    m.box(x, y, z, w, d, h, "b9bdbc", top="c8cbc9", bottom=False)
    if m.detail:
        m.column(x-w*.2, y, z+h, min(w,d)*.3, .16, "5d686c", 10)


def theater(m):
    x0, y0, y1 = -29.1, -38.9, -23.0
    wall, trim = "dde5e6", "efeee6"
    red, brown = "b23a32", "6f5d52"

    def roof(x):
        return min(11.25, 8.1+(x-x0)*3.15/38.1)

    # Auditorium roof climbs to the street. The parapet follows in steps.
    for a, b in ((x0,8.9),(8.9,FRONT)):
        m.quad((a,y0,roof(a)), (b,y0,roof(b)), (b,y1,roof(b)), (a,y1,roof(a)), "bfbeb9")
    marks = [x0,-22,-15,-8,-1,5.8,FRONT]
    for a, b in zip(marks, marks[1:]):
        top = roof(b)+(.42 if b == FRONT else .16)
        for y in (y0+.17, y1-.17):
            m.box((a+b)/2, y, BASE, b-a, .34, top-BASE, wall, top=trim, bottom=False)
    m.box(x0+.17, (y0+y1)/2, BASE, .34, y1-y0-.68, 8.35-BASE, wall, top=trim, bottom=False)
    m.box(FRONT-.17, (y0+y1)/2, BASE, .34, y1-y0-.68, 11.67-BASE, trim, bottom=False)

    s = m.wall((x0,y0), (FRONT,y0))
    e = m.wall((FRONT,y0), (FRONT,y1))
    u = lambda x: x-x0
    v = lambda y: y-y0

    # Street front: fluted center, lower shoulders and slot recesses.
    cream = washed("ead9ae")
    m.box(FRONT+.12, -28.75, 3.6, .24, 9.4, 8.35, cream, top=trim, bottom=False)
    m.box(FRONT+.26, -30, 3.6, .52, 5.9, 9.05, cream, top=trim, bottom=False)
    for side in (-1,1):
        for j in range(4):
            y = -30+side*(.92+j*.56)
            if m.detail:
                m.box(FRONT+.63, y, 9.45, .24, .3, 3.42, cream, top=trim, bottom=False)
        e.panel(v(-30+side*1.95), 5.2, .95, 3.35, "b59b78", .56)
        e.panel(v(-30+side*1.95), 8.9, 1.55, .3, "7e6552", .56)
    e.panel(v(-25.55), 9.0, 1.7, .32, "7e6552", .28)
    e.panel(v(-25.55), 6.2, 1.7, .32, "7e6552", .28)
    e.panel(v(-36.2), 7.7, .78, 1.45, DARK, .06)
    if m.detail:
        e.panel(v(-36.2), 7.56, 1.02, .14, trim, .1)

    # Blade sign without lettering. Its lower edge steps back to the wall.
    enamel = "9d3024"
    for x, w, z, h in ((17.02,1.2,6.65,6.75),(16.9,.96,5.75,.9),(16.72,.6,4.95,.8)):
        m.box(x, -29.7, z, w, .46, h, enamel)
    for side in (-1,1):
        f = m.wall((16.42,-29.7-.23),(17.62,-29.7-.23)) if side < 0 else \
            m.wall((17.62,-29.7+.23),(16.42,-29.7+.23))
        f.panel(.6, 7.15, .5, 5.7, lit("ffc65c"), .04)
        for a in (.1,1.1):
            f.panel(a, 6.75, .09, 6.55, lit("ff6a45"), .04)
        f.panel(.6, 13.21, 1.09, .09, lit("ff6a45"), .04)
    m.box(17.02, -29.7, 13.4, .72, .46, .24, enamel, bottom=False)

    # The canopy outline leaves a gap in the surveyed sidewalk. Pave under it.
    with m.drape():
        m.box(17.62, -28.22, .02, 3.64, 10.6, .15, "d3cfc5", bottom=False)

    # Projecting canopy over the lobby.
    marquee(e, v(-28.3), 2.98, 10.4, 3.5, .62, red, lit("ffdca0"), bulbs=9)
    m.box(17.5, -28.3, 3.61, 3.1, 10, .05, "8f8a83", bottom=False)
    e.panel(v(-28.3), -1.5, 10.2, 4.3, red, .03)
    for y, w, pane in ((-31.7,2.1,LIT),(-28.3,2.9,LIT),(-24.9,2.1,DARK)):
        storefront(m, e, v(y), -.1, w, 2.75, pane, "e9e6da", 2, .08)

    # Low tiled corner, wrapping onto 24th Street.
    m.box(13.02, -36.2, BASE, 5.9, 5.7, 4.15-BASE, brown, top="8c7b6d", bottom=False)
    c = m.wall((10.07,-39.05), (15.97,-39.05))
    d = m.wall((15.97,-39.05), (15.97,-33.35))
    storefront(m, c, 3.35, -.35, 2.7, 2.9, LIT, "d9d4c5", 2)
    storefront(m, d, 2.75, -.25, 2.9, 2.8, LIT, "d9d4c5", 2)
    if m.detail:
        for face in (c,d):
            for z in (.45,1.15,1.85,2.55,3.25,3.95):
                for a, b in ((0,.95),(face.length-.75,face.length)) if z < 2.6 else ((0,face.length),):
                    face.panel((a+b)/2, z, b-a, .05, "4f4138", .045)
    # 24th Street frontage.
    s.panel(u(3.4), -1.5, 13.2, 4.8, brown, .05)
    storefront(m, s, u(.3), -.35, 4.7, 2.95, LIT, "eae7dc", 4, .1)
    storefront(m, s, u(6.7), -.35, 5.2, 2.95, DARK, "eae7dc", 5, .1)
    s.box(u(4.9), 3.22, 16.2, 1.55, .36, "efe2bd", .75)
    s.panel(u(-16.1), -1.5, 26, 2.05, red, .05)
    s.panel(u(-8.7), .02, 10.2, 3.05, "cfd2ce", .07)
    storefront(m, s, u(-10.6), .05, 3.5, 2.6, LIT, red, 3, .1)
    storefront(m, s, u(-6.1), .05, 3.2, 2.6, DARK, red, 3, .1)
    for x in (-13.9,-8.3,-3.6):
        s.box(u(x), -1.3, .62, .5, 4.4, red, .25)
    for x in (-27.6,-24.8,-22,-19.2):
        s.panel(u(x), -.2, 1.15, 3.1, red, .08)
        if m.detail:
            for j in range(4):
                s.panel(u(x), .15+j*.72, .82, .1, trim, .12)
            s.panel(u(x)-.2, -.05, .09, 2.8, trim, .12)
            s.panel(u(x)+.2, -.05, .09, 2.8, trim, .12)
    s.box(u(-16.15), 3.18, 25.9, 1.05, .5, trim, .5)
    for j in range(3 if m.detail else 1):
        s.panel(u(-16.15), 3.25+j*.15, 25.7, .055, lit("ef5d55"), 1.05)
    for x, z, w, h in ((8.2,6.75,2.0,1.85),(4.4,4.75,1.15,1.3),(8.1,4.75,2.2,1.3)):
        s.panel(u(x), z, w, h, glass("3f7e9c"), .06)
        if m.detail:
            s.panel(u(x), z-.13, w+.22, .13, trim, .1)
    if m.detail:
        # Pour joints. The mural is deliberately left out.
        for z in (5.75,7.9):
            s.panel(22.45, z, 44.7, .045, "c6d0d2", .03)
    unit(m, 8.6, -26.6, 11.2, 2.2, 2.4, 1.1)
    unit(m, 6.5, -36.3, 11.0, 1.5, 3.2, 1.75)
    unit(m, 11, -31.7, 11.25, 1.6, 1.5, 2.15)
    unit(m, 0, -32.3, 10.5, 2.6, 1.2, 1.9)
    unit(m, -12.7, -30.8, 9.4, 1.6, 2.2, 1.2)
    n = m.wall((FRONT,y1), (x0,y1))
    n.panel(37, .1, 1.3, 2.3, "7f8784", .05)


def shops(m):
    # 2404: low cast-stone front with four dark awnings, and rear rooms.
    stone = ashlar("b9b2a4")
    shell(m, -4, FRONT, -23, -9, 4.92, stone, lip=.44)
    shell(m, -15.75, -4, -23, -18.7, 3.68, "c9c2b3", lip=.12)
    shell(m, -15.75, -9.2, -18.7, -14.3, 2.9, "beb6a8", lip=.1)
    w = m.wall((FRONT,-23), (FRONT,-9))
    for i in range(4):
        c = 1.75+3.5*i
        storefront(m, w, c, .15, 2.75, 2.85, LIT if i in (1,2) else DARK, "343a3b", 2)
        awning(m, w, c, 3.75, 3.0, .85, 1.25, "302f31")
    w.box(7, 5.02, 14.1, .34, .32, "d3ccbe", .08)
    unit(m, 5.4, -13.8, 4.92, 1.7, 1.4, .8)

    # 2406: two storeys with tall upper windows between gray piers.
    gray, pale = "8d9190", lit_stone("d9d6cb")
    shell(m, -14, FRONT, -9, 7, 8.42, gray, "b3b5b3", lip=.45)
    shell(m, -17.5, -14, -9, 7.2, 7.8, "a1a4a1", "adb0ae", lip=.08)
    w = m.wall((FRONT,-9), (FRONT,7))
    w.panel(8, 3.45, 16, .8, "646a6b", .1)
    for i in range(4):
        c = 1.75+3.12*i
        storefront(m, w, c, .1, 2.65, 3.1, LIT if i != 2 else DARK, "2f3638", 2)
        w.panel(c, 4.6, 2.1, 3.3, pale, .07)
        w.panel(c, 4.8, 1.68, 2.95, LIT if i == 1 else DARK, .12)
        if m.detail:
            w.panel(c, 4.8, .1, 2.95, pale, .17)
            w.panel(c, 6.75, 1.68, .1, pale, .17)
        if i:
            w.box(c-1.56, BASE, .36, .3, 8.6-BASE, "a7aaa7", .1)
    w.panel(14.35, 4.4, 2.9, 4.1, "454c50", .09)
    storefront(m, w, 14.35, .1, 2.4, 3.1, DARK, "2f3638", 2)
    w.box(8, 8.55, 16.1, .4, .34, "b7bab6", .1)
    unit(m, .4, -5.6, 8.42, 1.5, 5.2, 1.45)
    unit(m, 4.6, -7.4, 8.42, 3.4, 1.9, 2.65)
    unit(m, -11.7, 2.9, 8.42, 1.7, 2, 1.85)
    b = m.wall((-17.5,7.2), (-17.5,-9))
    b.panel(5, .1, 2.4, 2.5, "626b6a", .05)
    b.panel(11, .1, 1.1, 2.2, "626b6a", .05)

    # 2414: a single low shop, with a deeper canopy at the sidewalk.
    shell(m, -1.5, FRONT, 7, 11, 3.5, "c8c6bd", lip=.1)
    shell(m, -8.7, -1.5, 7.2, 11, 2.7, "b4b1a7", lip=.08)
    w = m.wall((FRONT,7), (FRONT,11))
    storefront(m, w, 2, .15, 3.3, 2.75, LIT, "33393b", 3)
    w.box(2, 3.05, 3.9, 1.35, .22, metal("697173"), .66)

    # 2416: shallow ridge parallel to the passage, behind a flat front.
    x0, y0, y1, ridge = -10.05, 11, 20.3, 15.8
    side = "d8d6cc"
    m.prism([(x0,y0),(FRONT-.3,y0),(FRONT-.3,y1),(x0,y1)], BASE, 5.45, side, cap=False)
    seam = standing_seam("a3abab")
    m.quad((x0,y0,5.45), (FRONT-.3,y0,5.45), (FRONT-.3,ridge,6.27), (x0,ridge,6.27), seam)
    m.quad((x0,ridge,6.27), (FRONT-.3,ridge,6.27), (FRONT-.3,y1,5.45), (x0,y1,5.45), seam)
    m.tri((x0,y1,5.45), (x0,y0,5.45), (x0,ridge,6.27), side)
    front = [(FRONT,y0,5.5), (FRONT,y1,5.5), (FRONT,ridge,6.38)]
    m.box(FRONT-.15, (y0+y1)/2, BASE, .3, y1-y0, 5.5-BASE, "e3e0d6", bottom=False)
    m.tri(*front, "e3e0d6")
    m.tri(*[(FRONT-.3,y,z) for _,y,z in front[::-1]], "e3e0d6")
    w = m.wall((FRONT,y0), (FRONT,y1))
    storefront(m, w, 2.6, .75, 3.6, 2.2, LIT, "2e3536", 3)
    storefront(m, w, 6.9, .2, 3.2, 2.75, DARK, "2e3536", 2)
    w.box(4.65, 3.15, 8.8, 1.1, .2, metal("4a5355"), .55)

    # Open passage to the courtyard.
    steel = metal("424b4d")
    if m.detail:
        with m.drape():
            m.box(4, 21.5, .03, 23.4, 2.2, .04, pavers("b9a891"), bottom=False)
        for x in (-8,-2,4,10):
            m.light(x, 21.5, 2.95, 2.2, "ffc67e", True)
        for a, b in ((-10,-2),(-2,6),(6,15.5)):
            m.wire((a,20.5,3.3), (b,22.6,3.3), .018, "4b4b47")
    for y in (20.48,22.52):
        m.box(15.55, y, -.6, .16, .16, 3.9, steel)
    m.box(15.55, 21.5, 3.14, .18, 2.2, .24, steel)

    # 2424 and 2426: broad one-storey fronts north of the passage.
    shell(m, -8.7, FRONT, 22.7, 35.9, 4.92, "cfcabd", "bbb9b2", lip=.12)
    m.box(FRONT-.15, 29.3, 4.9, .3, 13.2, 1.02, "cfcabd", bottom=False)
    w = m.wall((FRONT,22.7), (FRONT,35.9))
    for i in range(3):
        c = 2.2+4.4*i
        storefront(m, w, c, .4, 3.7, 2.85, LIT if i != 1 else DARK, "2f3638", 3)
        if i:
            w.box(c-2.2, -.8, .4, .28, 6.45, "b7b1a2", .1)
    w.box(6.6, 3.45, 12.9, 1.25, .22, metal("525b5d"), .62)
    w.box(6.6, 5.72, 13.2, .4, .24, "e3dfd3", .06)
    unit(m, 11.2, 32.6, 4.95, 1.5, 2.1, 1.2)
    unit(m, -1.4, 26.6, 4.95, 1.6, 2, 1)

    ochre, base = "cfb87f", ashlar("cfc4a9")
    shell(m, -2.6, 16.15, 35.9, 50.9, 5.86, ochre, "bebcb5", lip=.22)
    w = m.wall((16.15,35.9), (16.15,50.9))
    w.panel(7.5, -1.2, 15, 2.35, base, .05)
    for s, width, pane in ((3.05,4.7,LIT),(11.35,5.5,DARK)):
        storefront(m, w, s, 1.15, width, 1.95, pane, "3a3532", 3, .1)
        awning(m, w, s, 3.95, width+.35, .75, 1.0, "6e4038")
        w.panel(s, 4.45, width-.5, .72, "bfa566", .05)
    w.arch(7.1, .45, 1.65, 2.95, "49352c", .1, 8 if m.detail else 4)
    if m.detail:
        w.panel(7.1, .45, .07, 2.8, "2f221d", .13)
        for s in (.32,5.85,8.35,14.68):
            w.box(s, -.8, .62, .4, 6.95, ochre, .16)
        for s in (5.85,8.35):
            m.light(*w.xy(s,.55), 2.9, 1.5, "ffc67a", True)
    n = m.wall((16.15,50.9), (-2.6,50.9))
    n.panel(9.4, -1.2, 18.7, 2.2, base, .05)
    unit(m, 5.9, 40.8, 5.86, 1.7, 2.2, 1.9)
    # Rear lean-to falling toward San Antonio Street.
    a, b, c, d = -10.1, -2.6, 43.7, 49.9
    m.sides([(a,c),(b,c),(b,d),(a,d)], BASE, [(a,c),(b,c),(b,d),(a,d)], 3.35, "c4b894")
    m.quad((a,c,3.35), (b,c,5.1), (b,d,5.1), (a,d,3.35), standing_seam("a7aca9"))
    m.tri((a,c,3.35), (b,c,3.35), (b,c,5.1), "c4b894")
    m.tri((b,d,3.35), (a,d,3.35), (b,d,5.1), "c4b894")
    for face, doors in ((m.wall((-8.7,35.9),(-8.7,22.7)),(3,9)),
                        (m.wall((-10.05,20.3),(-10.05,11)),(2.4,6.6))):
        for j, s in enumerate(doors):
            storefront(m, face, s, .3, 2.6, 2.4, DARK if j else LIT, "343b3c", 2)


def build(m):
    theater(m)
    shops(m)
