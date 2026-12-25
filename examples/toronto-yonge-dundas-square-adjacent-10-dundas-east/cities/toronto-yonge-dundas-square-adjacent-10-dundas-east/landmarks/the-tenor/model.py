"""The Tenor, the screen-clad cinema and shop block north of Sankofa Square."""
from math import cos, pi, sin

from art import ashlar, clear_glass, display, glass, metal, warm

# Local X runs east along Dundas Street, Y north along Yonge and Victoria.
TURRET = (33.9, -50.2)
CORNER = (-34.9, -31.2)


def arc(centre, r, start, end, n):
    return [(centre[0]+r*cos(pi*(start+(end-start)*i/n)/180),
             centre[1]+r*sin(pi*(start+(end-start)*i/n)/180)) for i in range(n+1)]


OUTLINE = [(-40.5, 25.6), *arc(CORNER, 5.6, 180, 270, 4), (-26.4, -37), (-6.4, -37),
           (-6.4, -39.1), (4.2, -39.1), (11, -43.8), (12.2, -42.1),
           *arc(TURRET, 5.6, 248, 360, 5), (45.1, -50.2), (45.1, -17.8), (41.6, -17.8), (41.6, 13.4), (45.1, 13.4), (45.1, 46.2), (44.1, 46.2),
           (44.1, 67.5), (26.7, 67.5), (26.7, 71.4), (18.5, 71.4), (18.5, 68.6),
           (-2.8, 68.6), (-2.4, 25.6)]
GROUND = [(-41.5, 25.8), (-41.5, -31.4), (-39.8, -35.9), (-35.2, -37.9), (-7.4, -38.1),
          (-7.4, -40.1), (3.9, -40.1), (11.1, -45), (12.6, -43.5), (31.4, -56.4),
          (34, -56.9), (37.6, -55.7), (40.2, -52.6), (40.5, -51.2), (46.1, -51.2),
          (46.1, -17), (42, -17), (42, 12.6), (46.1, 12.6), (46.1, 47.2), (45.1, 47.2), (45.1, 68.5), (27.7, 68.5), (27.7, 72.4),
          (17.5, 72.4), (17.5, 69), (-3, 69), (-2.6, 25.8)]

PLACE = dict(name="The Tenor", at=[-79.38048, 43.65688], angle=16.4, group="attraction",
             view=[0, -10, 20, 18.1, 58, -18], detail=54, replace=[OUTLINE],
             lot=dict(ground=GROUND, surface="plaza"))

PANEL = metal("686d70")
DARK = metal("44494d")
EDGE = metal("9ba2a5")
CORNICE = metal("b1b7b8")
LOUVRE = metal("888d8d")
CLAD = metal("7f8483")
STONE = ashlar("aaa69c")
ROOF = "d9dbd7"
DECK = "8b8782"
GLASS = glass("3b5a5c")
SHOP = glass("37474a")
ROOM = warm("8f9382")
STORE = warm("b0a083")
UNIT = "bcc2c2"

PODIUM, TERRACE, GARAGE = 17., 15., 22.
MIDDLE, CINEMA, BLOCK = 29., 35., 44.5


def lamps(i, j, key, share):
    return (i*37+j*61+key*29+i*j*13) % 100 < share


def glazing(m, w, a, b, z, top, cols, rows, key, out=.1, share=17, pane=GLASS, room=ROOM):
    """One dark sheet, separate occupied rooms and a light close-up grid."""
    w.panel((a+b)/2, z, b-a, top-z, pane, out)
    dx, dz = (b-a)/cols, (top-z)/rows
    for j in range(rows):
        for i in range(cols):
            if lamps(i, j, key, share):
                w.panel(a+(i+.5)*dx, z+j*dz+.12, dx*.86, dz-.24, room, out+.08)
    if m.detail:
        for i in range(cols+1):
            w.panel(a+i*dx, z, .13, top-z, EDGE, out+.15)
        for j in range(rows+1):
            w.panel((a+b)/2, z+j*dz-.06, b-a, .12, EDGE, out+.16)


def screen(m, w, a, b, z, top, tint, out=.55):
    """Blank display in a deep plain frame."""
    w.box((a+b)/2, z-.45, b-a+.9, out, top-z+.9, EDGE, out/2)
    w.panel((a+b)/2, z, b-a, top-z, display(tint), out+.09)


def rail(m, path, z):
    for a, b in zip(path, path[1:]):
        w = m.wall(a, b)
        w.panel(w.length/2, z, w.length, 1.25, clear_glass("8dbfbd"), 0)
        if m.detail:
            m.beam((*a, z+1.27), (*b, z+1.27), .055, EDGE, 4)


def masses(m):
    west = [(-40.5, 25.6), *arc(CORNER, 5.6, 180, 270, 6), (-26.4, -36.8), (-26.4, 25.6)]
    m.prism(west, 0, PODIUM, PANEL, DECK)
    south = [(-26.4, -37), (14.4, -37), (33, -49.6), (34.9, -50.2), (45, -50.2), (45, -40),
             (39, -40), (39, -17.3), (5.5, -17.3), (5.5, -6.1), (-4.2, -6.1), (-4.2, -21.5),
             (-27.8, -21.5), (-27.8, -23.4), (-37.9, -29.5), (-26.4, -36.2)]
    # The west prow starts over the terrace. Its foot is buried in the podium.
    m.prism(south, 4.9, BLOCK, PANEL, ROOF)
    m.prism([(-26.4, -36.9), (14, -36.7), (33, -49.2), (41.6, -49.5), (41.6, -40), (-26.4, -30)],
            0, 4.95, DARK, cap=False)
    m.prism([(-27.7, -21.5), (-4.2, -21.5), (-4.2, -6.1), (-2.4, -6.1), (-2.4, 25.6), (-27.7, 25.6)],
            0, MIDDLE, CLAD, ROOF)
    cinema = [(-2.4, -6.1), (5.5, -6.1), (5.5, -17.3), (39, -17.3), (39, -40), (44.1, -40),
              (44.1, 67.5), (18.5, 67.5), (18.5, 68.6), (-2.8, 68.6), (-2.6, 25.6)]
    m.prism(cinema, GARAGE, CINEMA, CLAD, ROOF, bottom=True)
    m.prism([(-2.4, -6), (5, -6), (5, -17), (38.8, -17), (38.8, -39.8), (41.6, -39.8), (41.6, 67.3), (-2.6, 67.3)],
            0, GARAGE, STONE, cap=False)
    # Stair projecting toward Gould Street.
    m.box(22.6, 69.4, 0, 8.2, 4, 27, CLAD, top=ROOF)
    # Two hanging bays on Victoria Street.
    for y0, y1 in ((-50.1, -17.8), (13.4, 46.2)):
        m.box(43.35, (y0+y1)/2, 4.9, 3.5, y1-y0, GARAGE-4.9, PANEL)


def parapets(m):
    for ring, z in (([(-27.4, 25.4), (-27.4, -21.3), (-2.6, -21.3), (-2.6, 25.4)], MIDDLE),
                    ([(-2.4, 68.3), (-2.3, 25.5), (-2.2, -5.9)], CINEMA),
                    ([(43.9, -39.8), (43.9, 67.3), (18.5, 67.3)], CINEMA)):
        for a, b in zip(ring, ring[1:]):
            w = m.wall(a, b)
            w.box(w.length/2, z, w.length, .4, .75, CORNICE)
    for a, b in (((14.4, -37), (33, -49.6)), ((45, -50), (45, -40)), ((39, -40), (39, -17.3)),
                 ((39, -17.3), (5.5, -17.3)), ((-4.2, -21.5), (-27.8, -21.5)),
                 ((-27.8, -23.4), (-37.9, -29.5))):
        w = m.wall(a, b)
        w.box(w.length/2, BLOCK, w.length, .4, .8, CORNICE, -.2)


def yonge(m):
    """Nine bays, a rounded corner and a glass awning on slender ties."""
    w = m.wall((-40.5, 25.6), (-40.5, -31.2))
    n, bay = 9, w.length/9
    for i in range(n):
        a, b = i*bay+.65, (i+1)*bay-.65
        glazing(m, w, a, b, .5, 4.1, 3, 1, i, share=50, pane=SHOP, room=STORE)
        glazing(m, w, a, b, 6.4, 10.5, 4, 2, i+3, share=19)
        glazing(m, w, a, b, 11.8, 15.8, 4, 2, i+8, share=15)
    for i in range(n+1):
        w.box(min(max(i*bay, .45), w.length-.45), 0, .8, .55, 16.4, EDGE if i % 2 else PANEL, .2)
    w.box(w.length/2, 16.2, w.length, .95, .9, CORNICE, .3)

    ring = arc(CORNER, 5.6, 180, 270, 6)
    for i, (a, b) in enumerate(zip(ring, ring[1:])):
        w = m.wall(a, b)
        s = w.length
        glazing(m, w, .04, s-.04, .5, 4.3, 1, 1, i, share=60, pane=SHOP, room=STORE)
        w.box(s/2, 4.6, s+.13, .75, 1.8, DARK, .3)
        glazing(m, w, .04, s-.04, 6.9, 10.5, 1, 2, i+7, share=22)
        glazing(m, w, .04, s-.04, 11.8, 15.8, 1, 2, i+4, share=22)
        w.box(s/2, 10.6, s+.13, .5, .75, EDGE, .2)
        w.box(s/2, 16.1, s+.3, 1.4, 1.35, CORNICE, .5)
    w = m.wall((-34.9, -36.8), (-26.4, -36.8))
    glazing(m, w, .8, 7.7, .5, 4.1, 3, 1, 5, share=60, pane=SHOP, room=STORE)
    glazing(m, w, .8, 7.7, 6.4, 10.5, 4, 2, 6, share=19)
    glazing(m, w, .8, 7.7, 11.8, 15.8, 4, 2, 2, share=19)
    w.box(4.2, 16.2, 8.4, .95, .9, CORNICE, .3)

    awning = metal("a9bfbe")
    m.quad((-40.7, 24.5, 5.1), (-43.1, 24.5, 5.75), (-43.1, -29.8, 5.75), (-40.7, -29.8, 5.1), awning)
    m.quad((-40.7, -29.8, 5.03), (-43.1, -29.8, 5.68), (-43.1, 24.5, 5.68), (-40.7, 24.5, 5.03), DARK)
    m.box(-43.1, -2.65, 5.6, .16, 54.3, .22, EDGE)
    if m.detail:
        for i in range(19):
            y = 24-i*2.97
            m.wire((-43, y, 5.8), (-40.6, y, 7.8), .045, EDGE)
    for y in (17, 4, -9, -22):
        m.light(-42, y, 3.2, 7, "ffd8a0")
    rail(m, [(-40.3, 25), *arc(CORNER, 5.3, 180, 270, 5), (-27.8, -36.5)], PODIUM+.35)


def terrace(m):
    """Roof patio behind the Yonge Street balustrade."""
    m.box(-35.7, 10, PODIUM+.02, 3.4, 25, .08, "73845f", bottom=False)
    if m.detail:
        for i in range(14):
            x, y = -35.8+(i % 2)*3.7, 21-i*3.45
            m.column(x, y, PODIUM, .05, 2.6, EDGE, 4)
            m.column(x, y, PODIUM+2.35, 1.35, .6, ("c4b296", "77747a", "9a8d80")[i//5], 8, .06)
        for i in range(5):
            m.box(-31, 18-i*8.6, PODIUM, 2.6, 2.4, .85, "9c7b58", bottom=False)
    for y in (16, -2, -18):
        m.light(-34, y, PODIUM+2, 6, "ffc987")


def dundas(m):
    # Fan bay, shop floors and marquee at the west entrance.
    w = m.wall((-26.4, -37), (-7.3, -37))
    m.column(-26.4, -36.7, 0, 1.05, 27, EDGE, 12 if m.detail else 8)
    w.panel(3.2, 7.8, 3.6, 18.5, LOUVRE, .12)
    for z in (10.6, 15.6, 20.6):
        centre = w.pt(3.2, z, .12)
        m.beam(centre, w.pt(3.2, z, .3), 1.24, DARK, 14 if m.detail else 8)
        ring = [w.pt(3.2+1.2*cos(i*pi/6), z+1.2*sin(i*pi/6), .31) for i in range(12)]
        for i in range(0, 12, 2 if m.detail else 4):
            m.tri(w.pt(3.2, z, .33), ring[i], ring[(i+1) % 12], EDGE)
    if m.detail:
        for i in range(30):
            w.panel(3.2, 8+i*.61, 3.6, .1, DARK, .17)
    for f in range(4):
        z = 8+f*4.8
        glazing(m, w, 5.6, 11.8, z, z+3.75, 5, 2, f, share=18)
        glazing(m, w, 12.6, 18.7, z, z+3.75, 5, 2, f+5, share=18)
    glazing(m, w, 1.2, 18.5, .3, 4.4, 9, 1, 3, share=58, pane=SHOP, room=STORE)
    marquee = [(-22.8, -36.9), (-22.8, -38.5), (-20.4, -40), (-17, -40.8), (-13, -40.8),
               (-9.6, -40), (-7.4, -38.5), (-7.4, -36.9)]
    m.prism(marquee, 5, 7.3, DARK, CORNICE, bottom=True)
    for x in (-20, -15, -10):
        m.light(x, -39, 4.2, 7, "ffe1ae")

    # Glass entry under the tall display.
    m.box(-1.1, -37.6, 0, 10.6, 3, 10, PANEL, top=ROOF)
    w = m.wall((-6.4, -39.1), (4.2, -39.1))
    glazing(m, w, .3, 10.3, .3, 4.2, 5, 1, 5, share=60, pane=SHOP, room=STORE)
    glazing(m, w, .3, 10.3, 5.2, 9.4, 6, 2, 2, share=24)
    m.box(-2.15, -33.35, 9.9, 10.3, 8.1, 40.1, PANEL, top=ROOF)
    screen(m, m.wall((-7.3, -37.4), (3, -37.4)), .75, 9.55, 11.2, 49, "527590")
    if m.detail:
        for x in (-4.5, .2):
            m.box(x, -32.5, 50, 2.6, 2.6, 1.3, UNIT)


def corner_display(m):
    """The broad curved display oversails the square corner on an open truss."""
    front = [(-39.2, -27.4), (-37.4, -30.8), (-34.4, -33.9), (-30.5, -36.3), (-25.8, -38),
             (-20.3, -38.9), (-14, -39), (-7.9, -38.5)]
    back = [(-37.9, -26.6), (-36.1, -29.8), (-33.4, -32.6), (-29.8, -34.8), (-25.4, -36.4),
            (-20.1, -37.2), (-14, -37.3), (-7.9, -36.9)]
    ring = front+back[::-1]
    m.cap(ring, 48, EDGE)
    m.cap(ring[::-1], 28, DARK)
    for a, b in list(zip(ring, ring[1:]+ring[:1]))[len(front)-1:]:
        m.quad((*a, 28), (*b, 28), (*b, 48), (*a, 48), DARK)
    for i, (a, b) in enumerate(zip(front, front[1:])):
        for z, top, tint in ((28, 28.7, EDGE), (28.7, 47.3, display("7788a0")), (47.3, 48, EDGE)):
            m.quad((*a, z), (*b, z), (*b, top), (*a, top), tint)
        if m.detail:
            c = back[i]
            m.beam((*a, 27.1), (*b, 27.1), .13, EDGE, 4)
            m.beam((*a, 28), (*b, 27.1), .09, EDGE, 4)
            m.beam((*a, 27.1), (*c, 28), .1, EDGE, 4)
            m.beam((*c, 48), (c[0]+.7, c[1]+3.2, 44.8), .12, EDGE, 4)
    # Small blank board above the terrace, facing the crossing.
    w = m.wall((-37.9, -29.5), (-26.4, -36.2))
    screen(m, w, 1, 11.6, 20.2, 25.4, "87403b", .45)
    # The lamps standing above the display are part of its skyline.
    if m.detail:
        for x, y in front[1:]:
            m.wire((x+.3, y+.8, 48), (x-.35, y-1.1, 49.2), .1, DARK)
            m.box(x-.35, y-1.1, 49.1, .65, .35, .2, DARK)


def victoria_corner(m):
    """Curved shop floors and terrace below the angled displays."""
    curve = arc(TURRET, 5.6, 248, 360, 8 if m.detail else 5)
    podium = [(3.6, -36), (4.2, -39.1), (11, -43.8), (12.2, -42.1), *curve, (39.5, -45), (14, -34)]
    m.prism(podium, 0, TERRACE, PANEL, DECK)
    runs = [((4.2, -39.1), (11, -43.8), 4), ((12.2, -42.1), curve[0], 12)]
    for k, (a, b, cols) in enumerate(runs):
        w = m.wall(a, b)
        s = w.length
        glazing(m, w, .3, s-.2, .3, 4.1, cols, 1, k+4, share=55, pane=SHOP, room=STORE)
        glazing(m, w, .3, s-.2, 5.8, 9.3, cols, 2, k+9, share=20)
        glazing(m, w, .3, s-.2, 10.5, 14, cols, 2, k+12, share=20)
        w.box(s/2, 14.3, s, .7, .8, CORNICE, .2)
        if k:
            w.box(s/2, 4.55, s, 2.2, .5, EDGE, 1)
    for i, (a, b) in enumerate(zip(curve, curve[1:])):
        w = m.wall(a, b)
        s = w.length
        glazing(m, w, .03, s-.03, .3, 4.1, 1, 1, i, share=55, pane=SHOP, room=STORE)
        glazing(m, w, .03, s-.03, 5.8, 9.3, 1, 2, i+6, share=22)
        glazing(m, w, .03, s-.03, 10.5, 14, 1, 2, i+2, share=22)
        w.box(s/2, 14.3, s+.2, .7, .8, CORNICE, .2)
        w.box(s/2, 4.55, s+.85, 2.2, .5, EDGE, 1)
    rail(m, [(5, -39.3), (11, -43.4), (12.4, -41.8), *arc(TURRET, 5.3, 248, 350, 6)], TERRACE+.1)
    if m.detail:
        for i in range(8):
            x, y = 13.8+i*2.45, -41.1-i*1.66
            m.column(x, y, TERRACE, .05, 2.6, EDGE, 4)
            m.column(x, y, TERRACE+2.3, 1.1, .62, "58aeba", 8, .06)
    for x, y in ((17, -47), (27, -53.7), (37, -56)):
        m.light(x, y, 3.7, 7, "ffdfb0")
    for x, y in ((19, -43), (29, -50)):
        m.light(x, y, TERRACE+2, 5, "ffc987")

    # Office ribbons climb from the terrace to the displays.
    a = m.wall((3, -37), (14.4, -37))
    b = m.wall((14.4, -37), (33, -49.6))
    c = m.wall((34.9, -50.2), (45, -50.2))
    for f in range(3):
        z = TERRACE+.8+f*3.55
        glazing(m, a, .5, 11, z, z+2.45, 5, 1, f+2, share=26)
        glazing(m, b, .4, b.length-1.2, z, z+2.45, 10, 1, f+11, share=26)
        glazing(m, c, 4.9, 9.2, z, z+2.45, 3, 1, f+3, share=26)
    glazing(m, c, 4.9, 9.6, 5.8, 14, 3, 4, 4, share=20)
    screen(m, a, 1, 10.7, 27, 45.4, "46728a", .7)
    screen(m, b, .9, b.length-1.6, 27, 45.4, "7292a0", .7)
    # Stair box, round shaft and side display form the highest roof point.
    m.prism([(29.3, -47.1), (33, -49.6), (34.9, -50.1), (39.5, -50.1), (39.5, -43.3), (31.9, -43.3)],
            BLOCK-.1, 52.6, CLAD, ROOF)
    n = 14 if m.detail else 8
    m.column(33.9, -50.5, TERRACE, 1.05, 54-TERRACE, CORNICE, n)
    m.column(33.9, -50.3, 18.4, 3, 1, EDGE, n)
    screen(m, c, 1.7, 9.4, 27, 46.5, "5d779d", .6)


def victoria(m):
    """Louvred parking bays over an arcade, with blank cinema walls above."""
    for x, y0, y1, bays in ((45.1, -50.1, -17.8, 4), (41.6, -17.6, 13.2, 4),
                            (45.1, 13.4, 46.2, 4), (41.6, 46.4, 67.3, 3)):
        w = m.wall((x, y0), (x, y1))
        d = w.length/bays
        for i in range(bays):
            s = (i+.5)*d
            w.panel(s, 6.8, d-1.6, 13.8, LOUVRE, .1)
            glazing(m, w, s-1.65, s+1.65, 7.4, 20.1, 2, 6, i+int(y0+60), .17, 14)
            if m.detail:
                for j in range(17):
                    for q in (-1, 1):
                        w.panel(s+q*(d/4+.43), 7.1+j*.78, d/2-2.6, .13, DARK, .16)
            if x > 45:
                m.column(44, y0+i*d+.7, 0, .62, 4.95, STONE, 10 if m.detail else 6)
        g = m.wall((41.6, y0), (41.6, y1))
        if y1 == 13.2:
            # The survey outline steps back here for the parking and service doors.
            for s in (6.8, 15.4, 24):
                g.panel(s, .1, 7.2, 4.5, DARK, .1)
                if m.detail:
                    for z in (1, 1.9, 2.8, 3.7):
                        g.panel(s, z, 6.8, .1, LOUVRE, .15)
            continue
        for i in range(bays):
            glazing(m, g, i*d+1, (i+1)*d-1, .8, 3.9, 3, 1, i+int(y1+60), share=38, pane=SHOP, room=STORE)
    w = m.wall((44.1, -39.8), (44.1, 67.5))
    for i in range(14):
        w.box(3.7+i*7.7, GARAGE, .5, .4, CINEMA-GARAGE, PANEL, .15)
    if m.detail:
        for z in (26.3, 30.7):
            w.panel(w.length/2, z, w.length, .16, DARK, .08)
    for y in (-37, -11, 20, 54):
        m.light(43.5, y, 3.8, 7, "ffdba6")

    north = m.wall((41.6, 67.3), (26.7, 67.3)), m.wall((18.5, 67.3), (-2.6, 67.3))
    for k, w in enumerate(north):
        for f in range(4):
            w.panel(w.length/2, 6.4+f*4, w.length-1.4, 1.55, DARK, .08)
        glazing(m, w, 1, w.length-1, .8, 3.7, 4, 1, k+3, share=30, pane=SHOP, room=STORE)
    # Side walls over the lower Yonge Street neighbours remain almost blank.
    for w, z, top, n in ((m.wall((-2.8, 68.6), (-2.6, 25.8)), GARAGE, CINEMA, 6),
                         (m.wall((-27.7, 25.4), (-27.7, -21.4)), PODIUM, MIDDLE, 7)):
        for i in range(n):
            w.box((i+.5)*w.length/n, z, .4, .35, top-z, PANEL, .1)


def roofs(m):
    # Long air handlers follow the regular rows visible from overhead.
    for i in range(6):
        y = -10+i*5.7
        m.box(14, y, CINEMA, 12.8, 2.7, 2.1, UNIT, bottom=False)
        if m.detail:
            m.box(5.9, y, CINEMA+.3, 3.4, 1.1, 1.1, EDGE, bottom=False)
            for q in range(3):
                m.column(10+q*3.8, y, CINEMA+2.1, .84, .22, DARK, 8)
    for i, y in enumerate((29.5, 38, 45, 59)):
        m.box(17.4, y, CINEMA, 4.8, 4, 1.7, UNIT, bottom=False)
        if m.detail:
            m.box(14.1, y-1, CINEMA+.25, 1.8, .8, .8, EDGE, bottom=False)
            m.column(17.4, y, CINEMA+1.7, 1.1, .22, DARK, 8)
    if m.detail:
        m.box(9.7, 26, CINEMA, .55, 72-8, .32, EDGE, bottom=False)
        for i in range(8):
            m.box(41.4, -32+i*13, CINEMA, 1.5, 1.8, 1, UNIT, bottom=False)
    # Cooling equipment behind the main corner display.
    m.box(-1.2, -16.1, BLOCK, 8.4, 19.6, 3, CLAD, top=ROOF, bottom=False)
    for x in (-22.2, -15.4):
        m.box(x, -30.8, BLOCK, 5, 6.4, 1.8, UNIT, top=DARK, bottom=False)
        if m.detail:
            for q in range(4):
                m.box(x, -33.2+q*1.6, BLOCK+1.82, 4.6, .16, .1, EDGE, bottom=False)
    if m.detail:
        for x, y in ((-29, -28), (11, -28), (20, -29), (24, -36), (-1.5, -12), (-1, -20)):
            z = BLOCK+(3 if -6 < x < 0 else 0)
            m.box(x, y, z, 2.7, 2.1, 1.25, UNIT, bottom=False)


def build(m):
    masses(m)
    parapets(m)
    yonge(m)
    terrace(m)
    dundas(m)
    corner_display(m)
    victoria_corner(m)
    victoria(m)
    roofs(m)
