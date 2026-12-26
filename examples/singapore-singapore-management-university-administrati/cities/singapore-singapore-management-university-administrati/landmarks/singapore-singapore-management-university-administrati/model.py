"""SMU Administration Building. Local +x follows Victoria Street, -y faces it."""
from math import cos, hypot, pi, sin
from art import ashlar, clear_glass, glass, leaf, metal, pavers, standing_seam, warm

FRONT = [(-54.3+108.5*i/14, -9.1-7.5*(1-(1-i/14)**2)) for i in range(15)]
BACK = [(54.2, 15.9), (43.1, 15.9), (43.1, 21.3), (29.2, 21.3), (29.2, 15.9), (-54.3, 15.9)]
SITE = FRONT+BACK

PLACE = dict(name="SMU Administration Building", at=[103.85220257, 1.296799177], angle=51.927,
             group="attraction", view=[-4, 0, 27, 18.62, 58, 6], detail=54,
             replace=[[list(p) for p in SITE]],
             lot=dict(surface="plaza", ground=[
                 [-55.1, -10], [-39, -13.3], [-23, -15.6], [-8, -17], [8, -17.7], [55, -17.7],
                 [55, 16.2], [43.7, 16.2], [43.7, 22], [28.6, 22], [28.6, 16.2], [-55.1, 16.2]]))

GRANITE = ashlar("b3b8bb")
GRANITE_DARK = ashlar("8f979c")
TRIM = metal("d2d7d8")
FIN = metal("44535a")
STEEL = metal("9aa7ad")
ROOF = standing_seam("b4bec3")
DECK = pavers("a9aca7")
VISION = glass("1f716a")
SHADE = glass("174f50")
SPANDREL = metal("4fa997")
PODIUM_GLASS = glass("28504f")
ROOM = warm("53897a")
RED = metal("b23a48")
HEDGE = leaf("57793f")

DECK_Z = 21.6                     # five podium storeys, pool level above
FLOOR = 3.95                      # nine tower storeys above the deck
GLASS_Z = DECK_Z+1.7
TOP = DECK_Z+9*FLOOR              # 57.15
WEST, EAST = -54.3, 11.5          # tower
A, B = -47.6, 10.7                # bowed curtain wall
FINS = [-47.4, -42.9, -39.2, -32.4, -26.2, -22.3, -16.4, -10.6, -6.9, -1.2, 3.4, 6.8, 10.5]


def bow(z):
    """The curtain wall leans out over the podium, then back near the roof."""
    t = (z-GLASS_Z)/(TOP+1.1-GLASS_Z)
    return -6.3-(2.25*t/.68 if t < .68 else 2.25-1.5*(t-.68)/.32)


def strip(m, x1, x2, z1, z2, tint, out=0):
    m.quad((x1, bow(z1)-out, z1), (x2, bow(z1)-out, z1),
           (x2, bow(z2)-out, z2), (x1, bow(z2)-out, z2), tint)


def podium(m):
    m.cap(SITE, DECK_Z, DECK)
    for j, face in enumerate(m.walls(SITE)):
        s, w = face.length/2, face.length
        if j >= 14:
            # Party walls and service faces. Only the ends are openly glazed.
            face.panel(s, 0, w, DECK_Z+.9, GRANITE if j in (14, 20) else GRANITE_DARK, 0)
            if j in (14, 20):
                for f in range(4):
                    face.panel(s, 5.1+f*4.1, w-6, 2.3, PODIUM_GLASS, .06)
            elif j == 19:
                for f in range(1, 5):
                    face.panel(s, 1.5+f*4.1, w-5, 1.7, PODIUM_GLASS, .06)
            continue
        face.panel(s, 0, w, 4.5, SHADE, -.8)
        face.panel(s, 4.5, w, DECK_Z-3.6, PODIUM_GLASS, 0)
        for f in range(4):
            face.panel(s, 4.5+f*4.27, w, 1.05, SPANDREL if j < 9 else FIN, .07)
            if (j*7+f*5+j*f) % 11 < 3:
                face.panel(s+(-1.7 if (j+f) % 2 else 1.7), 5.85+f*4.27, 3.1, 2.45, ROOM, .09)
        face.panel(s, DECK_Z-.05, w, .95, TRIM, .1)
        face.box(0, 0, .42, .75, DECK_Z+.5, FIN, .12)
        if m.detail:
            face.panel(s, 4.5, .13, DECK_Z-4.6, FIN, .13)
            for f in range(4):
                face.panel(s, 7+f*4.27, w, .09, STEEL, .11)
            # Low planters line the pool level parapet.
            if j < 11:
                face.box(s, DECK_Z, w*.74, .75, .8, HEDGE, -1.1)
    # Soffit over the recessed arcade.
    inner = [w.xy(0, -.8) for w in m.walls(FRONT+[(54.2, 15.9)])[:14]]
    inner.append((54.2, FRONT[-1][1]+.8))
    for i in range(14):
        a, b, c, d = FRONT[i], inner[i], inner[i+1], FRONT[i+1]
        m.quad((*a, 4.5), (*b, 4.5), (*c, 4.5), (*d, 4.5), GRANITE_DARK)
    for i in (2, 6, 10):
        m.light(FRONT[i][0], FRONT[i][1]+.2, 3.4, 5.5, "ffd4a0")


def curtain_wall(m):
    m.box((A+B)/2, -2.7, DECK_Z, B-A, 5.6, 1.7, SHADE, top=False, bottom=False)
    for f in range(9):
        z = GLASS_Z if f == 0 else DECK_Z+f*FLOOR
        head = DECK_Z+(f+1)*FLOOR
        strip(m, A, B, z, head-1.05, VISION)
        strip(m, A, B, head-1.05, head, SPANDREL)
        for i, (a, b) in enumerate(zip(FINS, FINS[1:])):
            pick = (i*13+f*7+i*f*3) % 17
            if pick < 4:
                half = (a+b)/2
                u, v = ((a+.35, half-.1) if pick % 2 else (half+.1, b-.35))
                strip(m, u, v, z+.35, head-1.25, ROOM, .06)
            if m.detail:
                n = max(2, round((b-a)/1.7))
                for k in range(1, n):
                    x = a+(b-a)*k/n
                    strip(m, x-.045, x+.045, z, head, STEEL, .09)
                if (i+f) % 2 == 0:
                    strip(m, a+.45, a+.75, head-1.05, head-.1, RED, .1)
        if m.detail:
            strip(m, A, B, z+1.2, z+1.29, STEEL, .1)
    # A shallow frameless screen finishes above the roof deck.
    strip(m, A, B, TOP, TOP+1.1, SPANDREL)
    kink = GLASS_Z+.68*(TOP+1.1-GLASS_Z)
    zs = [GLASS_Z-.8, kink, TOP+1.3]
    for x in FINS:
        for z1, z2 in zip(zs, zs[1:]):
            y1, y2 = bow(z1), bow(z2)
            for u, v in ((x-.17, y1-.55), (x+.17, y1-.55)):
                d = y2-y1
                q = [(u, y1+.1, z1), (u, v, z1), (u, v+d, z2), (u, y2+.1, z2)]
                m.quad(*(q if u < x else q[::-1]), FIN)
            m.quad((x-.17, y1-.55, z1), (x+.17, y1-.55, z1),
                   (x+.17, y2-.55, z2), (x-.17, y2-.55, z2), FIN)
    # The bow projects past the end walls, so close its two glass returns.
    for x, flip in ((A, False), (B, True)):
        ring = [(x, -5.4, GLASS_Z), (x, -5.4, TOP+1.1), (x, bow(TOP+1.1), TOP+1.1),
                (x, bow(kink), kink), (x, bow(GLASS_Z), GLASS_Z)]
        ring = ring if flip else ring[::-1]
        for i in range(1, 4):
            m.tri(ring[0], ring[i], ring[i+1], VISION)
    m.quad((A, -5.4, GLASS_Z), (B, -5.4, GLASS_Z), (B, bow(GLASS_Z), GLASS_Z),
           (A, bow(GLASS_Z), GLASS_Z), SHADE)


def tower(m):
    # Main volume behind the curtain wall.
    m.box(-18.4, 5.1, DECK_Z, 65.2, 21, TOP-DECK_Z, GRANITE, top=DECK, bottom=False)
    curtain_wall(m)
    # Bras Basah Road end: two granite blades with a glazed stair slot between.
    # The front blade has a sloping head and a plain blank face.
    def blade(y1, y2, top1, top2, x1, x2, tint):
        p = [(x1, y1), (x2, y1), (x2, y2), (x1, y2)]
        h = [top1, top1, top2, top2]
        for i in range(4):
            k = (i+1) % 4
            m.quad((*p[i], 0), (*p[k], 0), (*p[k], h[k]), (*p[i], h[i]), tint)
        m.quad(*[(*q, t) for q, t in zip(p, h)], GRANITE)
    blade(-6.7, 4.4, 60.6, 62.4, -54.9, -47.6, GRANITE)
    blade(9.6, 15.9, 61.2, 61.2, -54.9, -50.5, GRANITE)
    m.quad((-54.45, 9.6, 3), (-54.45, 4.4, 3), (-54.45, 4.4, TOP+1), (-54.45, 9.6, TOP+1), VISION)
    for f in range(14):
        z = 3+f*4.0
        m.quad((-54.5, 9.6, z), (-54.5, 4.4, z), (-54.5, 4.4, z+.8), (-54.5, 9.6, z+.8), SPANDREL)
        if f in (2, 5, 6, 10, 12):
            m.quad((-54.52, 9.3, z+1), (-54.52, 7.2, z+1), (-54.52, 7.2, z+3.5), (-54.52, 9.3, z+3.5), ROOM)
        if m.detail and f:
            m.box(-55.05, 7, z, 1.1, 5, .14, STEEL)
    m.box(-54.75, 7.1, 3, .75, .5, 56.2, GRANITE_DARK)
    if m.detail:
        for z in range(6, 60, 3):
            m.quad((-54.94, 4.4, z), (-54.94, -6.7, z), (-54.94, -6.7, z+.07), (-54.94, 4.4, z+.07), GRANITE_DARK)
            m.quad((-54.94, 15.9, z), (-54.94, 9.6, z), (-54.94, 9.6, z+.07), (-54.94, 15.9, z+.07), GRANITE_DARK)
    # Rear and far end have simpler, estimated ribbon windows.
    rear = m.wall((14.2, 15.6), (-50.5, 15.6))
    far = m.wall((14.2, -5.4), (14.2, 15.6))
    for f in range(9):
        z = DECK_Z+f*FLOOR+1.05
        rear.panel(rear.length/2, z, 57, 1.95, VISION, .06)
        far.panel(12.5, z, 11.5, 1.95, VISION, .06)
        for i in range(12):
            if (i*11+f*5+i*f) % 13 < 2:
                rear.panel(6.2+i*4.75, z+.1, 3.4, 1.75, ROOM, .11)
        if f in (1, 4, 7):
            far.panel(9+f*.9, z+.1, 3.2, 1.75, ROOM, .11)
        if m.detail:
            for i in range(13):
                rear.panel(3.9+i*4.75, z, .28, 1.95, GRANITE, .13)
            for i in range(5):
                far.panel(6.8+i*2.87, z, .16, 1.95, STEEL, .13)


def crown(m):
    # Set-back plant storeys below a long floating roof plane.
    m.box(-15.5, 5.5, TOP, 57, 12.6, 4.5, GRANITE_DARK, top=ROOF, bottom=False)
    m.box(-20, 7.4, TOP+4.5, 36, 7.6, 2, STEEL, top=ROOF, bottom=False)
    m.box(-16.7, -1.2, 61.5, 62.6, 11.4, .62, STEEL, top=ROOF)
    m.box(12.6, 2.1, TOP, 2.6, 5.2, 4.35, GRANITE, bottom=False)
    # Folded beam over the stair slot, held by a slender post.
    m.quad((-55.3, 15.9, 61.2), (-55.3, 3.6, 63.1), (-49.4, 3.6, 63.1), (-49.4, 15.9, 61.2), STEEL)
    m.quad((-55.3, 15.9, 61.9), (-49.4, 15.9, 61.9), (-49.4, 3.6, 63.8), (-55.3, 3.6, 63.8), ROOF)
    m.quad((-55.3, 15.9, 61.2), (-55.3, 15.9, 61.9), (-55.3, 3.6, 63.8), (-55.3, 3.6, 63.1), TRIM)
    m.quad((-49.4, 3.6, 63.1), (-49.4, 3.6, 63.8), (-49.4, 15.9, 61.9), (-49.4, 15.9, 61.2), TRIM)
    m.quad((-55.3, 3.6, 63.1), (-55.3, 3.6, 63.8), (-49.4, 3.6, 63.8), (-49.4, 3.6, 63.1), TRIM)
    m.quad((-49.4, 15.9, 61.2), (-49.4, 15.9, 61.9), (-55.3, 15.9, 61.9), (-55.3, 15.9, 61.2), TRIM)
    m.column(-54.2, 5.4, 58, .2, 5.1, TRIM, 6)
    m.column(-47, -5.9, TOP, .24, 9.4, STEEL, 6)
    m.beam((-46.7, -5.9, TOP+1.2), (-43.6, -5.9, 61.6), .22, STEEL, 5)
    # Cooling units are estimated, and kept at both levels of detail.
    for x, w in ((-34, 3.4), (-29.2, 3.4), (-24.4, 3.4), (-14, 5.6), (-6, 2.6)):
        m.box(x, 7.4, TOP+6.5, w, 3.2, 1.1, STEEL, top=TRIM, bottom=False)
        if m.detail:
            m.box(x, 7.4, TOP+7.6, w-1.2, 2, .1, FIN, bottom=False)
    if m.detail:
        for i in range(9):
            x = -45+i*6.9
            m.box(x, -3.7, 61.12, .2, 6, .38, FIN)
            m.beam((x, -.9, 59.6), (x, -5.8, 61.35), .1, STEEL, 4)
        for i in range(19):
            m.box(-43+i*3.05, -.86, TOP+.3, .12, .12, 3.9, STEEL, top=False, bottom=False)


def extrude(m, x1, x2, profile, tint, west, east):
    """Continuous shell. Profile runs from the rear foot over to the front foot."""
    for (y1, z1), (y2, z2) in zip(profile, profile[1:]):
        m.quad((x1, y2, z2), (x2, y2, z2), (x2, y1, z1), (x1, y1, z1), tint)
    n = len(profile)
    mid = (sum(p[0] for p in profile)/n, DECK_Z)
    for a, b in zip(profile, profile[1:]):
        m.tri((x1, *mid), (x1, *a), (x1, *b), west)
        m.tri((x2, *mid), (x2, *b), (x2, *a), east)


def hall(m):
    # Low sports-hall roof, red gable toward the pool terrace, rounded front hood.
    extrude(m, 23.5, 53.7, [(15.5, DECK_Z), (15.5, 24.8), (9, 26.8), (0, 27.9), (-7, 27.7), (-7, DECK_Z)],
            ROOF, RED, GRANITE)
    arc = [(-10.4-4.1*sin(i*pi/12), 25.3+4.1*cos(i*pi/12)) for i in range(7)]
    extrude(m, 37.5, 53.9, [(-3, DECK_Z), (-3, 28.3)]+arc+[(-14.5, DECK_Z)], ROOF, STEEL, PODIUM_GLASS)
    front = m.wall((37.5, -14.5), (53.9, -14.5))
    front.panel(front.length/2, DECK_Z+.8, 14.8, 2.9, PODIUM_GLASS, .08)
    front.panel(4.7, DECK_Z+1, 3.2, 2.5, ROOM, .13)
    if m.detail:
        for i in range(6):
            front.panel(.9+i*2.92, DECK_Z+.8, .14, 2.9, FIN, .16)
        for i in range(8):
            x = 25.5+i*3.7
            for (y1, z1), (y2, z2) in (((15.2, 25), (9, 26.9)), ((9, 26.9), (0, 28))):
                m.quad((x, y2, z2), (x+.18, y2, z2), (x+.18, y1, z1), (x, y1, z1), TRIM)
    # Pool court between tower and hall. Exact layout is estimated.
    m.box(18.9, 3.5, DECK_Z, 5.2, 18, .16, metal("d8dcda"), bottom=False)
    m.quad((17.2, -4.7, DECK_Z+.22), (20.6, -4.7, DECK_Z+.22), (20.6, 11.7, DECK_Z+.22),
           (17.2, 11.7, DECK_Z+.22), glass("3f9fb0"))
    if m.detail:
        for a, b in zip(FRONT[8:12], FRONT[9:13]):
            m.wire((a[0], a[1]+.35, DECK_Z+1.6), (b[0], b[1]+.35, DECK_Z+1.6), .04, STEEL)


def build(m):
    podium(m)
    tower(m)
    crown(m)
    hall(m)
