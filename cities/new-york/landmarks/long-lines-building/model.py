"""33 Thomas Street. Deep service pylons frame two ranks of air intakes."""
from math import cos, sin, tau
from art import lit, metal

PLACE = dict(name="AT&T Long Lines Building", at=[-74.00589234, 40.71653098],
             angle=-30.803, group="tower", detail=78, anchor=[0, 0, 167.5],
             view=[0, 0, 87, 17.43, 55, -121], replace=[[0, 0, 8, 8]])

GRANITE = "c2a48b"
EDGE = "d4b89d"
JOINT = "927966"
STEEL = metal("686562")
DECK = "807975"


def intake(w, s, width, z, height, reach):
    # A set-back dark throat with masonry cheeks and a projecting drip edge.
    w.box(s, z, width, reach+.12, height, GRANITE, reach/2-.06, top=DECK)
    w.panel(s, z+.56, width-.94, height-1.12, "29272a", reach+.06)
    if not w.model.detail:
        return
    for side in (-1, 1):
        w.box(s+side*(width/2-.23), z, .46, .47, height, EDGE, reach+.21)
    w.box(s, z, width-.92, .48, .5, EDGE, reach+.21)
    w.box(s, z+height-.5, width-.92, .48, .5, GRANITE, reach+.21)
    count = round((height-1.12)/.48)
    for i in range(count):
        w.panel(s, z+.66+i*(height-1.12)/count, width-1, .15, STEEL, reach+.17)
    w.panel(s, z+.56, .09, height-1.12, "433e3a", reach+.23)


def bank(w, start, span, count, reach):
    pitch = span/count
    w.box(start+span/2, 156.6, span, .65, 10.65, STEEL, -.35)
    for i in range(count):
        s = start+(i+.5)*pitch
        width = pitch-.64
        w.box(s, 4, width, 1.03, 152.6, ("bfa087", "c4a78f")[i % 2], .48)
        if w.model.detail:
            # Broad blank precast courses and panel joints, without glazing.
            for j in range(1, 28):
                w.panel(s, 4+j*5.45, width, .065, "a78b76", 1.06)
            for side in (-1, 1):
                w.panel(s+side*width/6, 4, .06, 151, "ae927e", 1.06)
        intake(w, s, pitch-.38, 51.4, 6.8, reach)
        intake(w, s, pitch-.64, 154.7, 12.8, 1.85)


def dish(m, x, y, direction):
    m.column(x, y, 162.6, 1.7, 5.8, STEEL, 8, .7)
    n = 16 if m.detail else 8

    def rim(radius, depth):
        return [(x+radius*cos(tau*i/n),
                 y+direction*(.8*depth-.6*radius*sin(tau*i/n)),
                 169+.6*depth+.8*radius*sin(tau*i/n)) for i in range(n)]

    inner, outer = rim(.42, 0), rim(4.05, 1.15)
    for i in range(n):
        m.quad(inner[i-1], outer[i-1], outer[i], inner[i], "eeeae1")
    if m.detail:
        feed = (x, y+direction*2.6, 170.95)
        for i in (0, 5, 11):
            m.beam(outer[i], feed, .075, STEEL)
        m.column(*feed, .28, .45, STEEL, 6)


def build(m):
    # The offset middle pair leaves four bays to the west and two to the east.
    m.box(0, 0, 0, 58.2, 24.6, 4, "534944", bottom=False)
    m.box(0, 0, 4, 58.2, 24.6, 152.6, JOINT, top=DECK)
    m.box(6.8, 0, 156.6, 43, 22, 6, STEEL, top=DECK)
    for sign in (-1, 1):
        w = m.wall((-sign*29.1, -sign*12.3), (sign*29.1, -sign*12.3))
        bank(w, 29.1-sign*10-13, 26, 4, 5.6)
        bank(w, 29.1+sign*17-6, 12, 2, 5.6)
        end = m.wall((sign*29.1, -sign*12.3), (sign*29.1, sign*12.3))
        bank(end, .5, 23.6, 4, 8.8 if sign < 0 else 3.3)
        for x, width in ((-26.55, 7.1), (7, 8), (26.55, 7.1)):
            # Bevel both outside corners of the full-height ducts.
            a, b = x-width/2, x+width/2
            ring = [(a, 11.9), (b, 11.9), (b, 17.64), (b-.7, 18.34),
                    (a+.7, 18.34), (a, 17.64)]
            m.prism([(u, sign*v) for u, v in ring[::sign]], 0, 164.4, GRANITE, DECK)
            if m.detail:
                face = m.wall((x-sign*width/2, -sign*18.34),
                              (x+sign*width/2, -sign*18.34))
                for j in range(1, 30):
                    face.panel(width/2, 4+j*5.45, width-1.4, .07, "ae907a", .065)
                m.box(x, sign*15.2, 164.4, width-1.8, 4, .3, STEEL)
        for x in (-10, 17):
            s = 29.1+sign*x
            w.box(s, 3.5, 8, 3, .48, STEEL, 1.5)
            w.panel(s, .1, 4, 3.2, "302e2e", .08)
            w.panel(s, 3, 4, .26, lit("ffc882"), .18)
            m.light(*w.xy(s, 2), 3.1, 8, "ffb673")
        # Small maintenance lights tucked behind the intake hoods.
        m.light(*w.xy(29.1-sign*10, 3), 59.3, 7, "ffbc82")
        m.light(-18, sign*9, 162, 6, "ffd7aa", True)
        dish(m, 8+sign*6, sign*6, sign)
        m.light(sign*27, sign*16, 165.1, 3, "ff5032", True)
        if m.detail:
            for x in (-10, -7, -4, -1):
                m.box(x, sign*9, 162.6, 2.4, 3, 2.6, STEEL, top="aaa69e")
                m.column(x, sign*9, 165.2, .9, .27, STEEL, 8, cap="383a3b")
            for x in (-24, -18):
                m.box(x, sign*5, 156.6, 5, 8, 4, STEEL, top="afa8a0")
                for y in (3, 7):
                    m.column(x, sign*y, 160.6, 1.65, .5, STEEL, 10, cap="363738")
            for j in range(3):
                m.box(-5+j*2, sign*4, 162.6, 1.4, 7, 1.2, metal("aaa59c"))
    m.box(20, -5, 162.6, 7.6, 8.8, 6.3, "a99b8b", top="cdc4b6")
    m.light(16, -9, 169, 5, "ffd0a3")
