"""News Corp Building, with the avenue at the positive X end."""
from math import cos, pi, sin
from art import Paint, curtain, glass, lit, metal, rectangle, warm

PLACE = dict(name="News Corp Building", at=[-73.9825, 40.75865], angle=-29.05,
             group="tower", detail=84, view=[10, 7, 96, 17.1, 55, -32],
             anchor=[4, 7, 187], replace=[[-2.3, 6.9, 8, 8]])

STONE = Paint("d2c7b7")
JOINT = metal("46525b")
TRIM = metal("918d84")
VENT = metal("30383d")
STEEL = metal("c3c5c1")
ROOF = "c5c5bf"
SOFFIT = 9.6
TOP = 181.2
CORNER, PIER, REVEAL = .9, .72, .12


class Bays:
    """Equal windows between stone piers, with a broader pier at each corner."""
    def __init__(self, wall, count):
        self.wall, self.count = wall, count
        self.pitch = (wall.length-2*CORNER+PIER)/count
        self.pane = self.pitch-PIER

    def pier(self, i):
        if i == 0:
            return CORNER/2
        if i == self.count:
            return self.wall.length-CORNER/2
        return CORNER+self.pane+PIER/2+(i-1)*self.pitch

    def window(self, i):
        return CORNER+self.pane/2+i*self.pitch


def piers(m, bays, z, top):
    w = bays.wall
    for i in range(bays.count+1):
        s, half = bays.pier(i), (PIER if 0 < i < bays.count else CORNER)/2
        w.panel(s, z, half*2, top-z, STONE, REVEAL)
        if m.detail:
            # Open-backed returns avoid buried faces along the glass.
            for a, b, near, far in ((s-half, s-half, 0, REVEAL), (s+half, s+half, REVEAL, 0)):
                m.quad(w.pt(a, z, near), w.pt(b, z, far), w.pt(b, top, far), w.pt(a, top, near), STONE)


def vents(m, bays, z, height=5.1):
    w = bays.wall
    w.panel(w.length/2, z, w.length, height, VENT, .06)
    if m.detail:
        for i in range(bays.count):
            w.panel(bays.window(i), z, .1, height, STEEL, .1)


def coping(m, ring, z, height, width, tint):
    for w in m.walls(ring):
        w.box(w.length/2, z, w.length, width, height, tint, -width/2)


def wing(m, x1, x2, y1, y2, height):
    ring = rectangle((x1+x2)/2, (y1+y2)/2, x2-x1, y2-y1)
    m.prism(ring, -1, height, curtain("495c66"), cap=ROOF)
    for w in m.walls(ring):
        piers(m, Bays(w, max(2, round((w.length-1)/1.42))), 0, height-1)
        w.panel(w.length/2, height-1, w.length, 1, STONE, REVEAL+.02)
        if m.detail:
            w.panel(w.length/2, 4.2, w.length, .8, STONE, .1)
            w.box(w.length/2, height, w.length-.3, .3, .58, STONE, -.15)


def tower(m):
    slab = rectangle(12.75, 7.3, 77.1, 39.8)
    m.sides(slab, SOFFIT, slab, TOP, curtain("526878"))
    m.cap(slab, SOFFIT, STONE)
    # A sunken service trench divides the cooling deck from the plant room.
    trench = rectangle(-12, 7.1, 5.2, 29.8)
    m.cap(slab, TOP, ROOF, holes=(trench[::-1],))
    m.sides(trench[::-1], 176.7, trench[::-1], TOP, "aaa79e")
    m.cap(trench, 176.7, "77797a")
    coping(m, slab, TOP, .64, .42, STONE)

    faces = [Bays(w, 54 if w.length > 60 else 28) for w in m.walls(slab)]
    for bays in faces:
        w = bays.wall
        piers(m, bays, SOFFIT, TOP)
        for z in (55.9, 174.8):
            vents(m, bays, z)
        if m.detail:
            for floor in range(1, 44):
                w.panel(w.length/2, SOFFIT+floor*3.86, w.length, .24, JOINT, .032)
        for i in range(0, bays.count+1, 2):
            w.box(bays.pier(i), -1, .95, 1.52, SOFFIT+1, STONE, -.64)
            if m.detail:
                w.box(bays.pier(i), -.4, 1.03, 1.6, 1, VENT, -.64)
    return faces[1]


def lobby(m, front):
    m.box(12.75, 7.3, -1, 72.7, 35.4, SOFFIT+1, glass("49645f"), top=False, bottom=False)
    glazing = m.wall((49.1, -12.6), (49.1, 27.2))
    # Separate lit bays keep the stone colonnade legible after dark.
    for i in range(4, 20, 2):
        s = (front.pier(i)+front.pier(i+2))/2
        glazing.panel(s, 3.05, 1.7, 5.7, warm("7f8677"), .06)
        if m.detail:
            glazing.panel(s, .1, 1.7, 2.4, glass("33443f"), .06)
            glazing.panel(s, 2.6, 2.3, .34, STEEL, .1)
    for i in (6, 10, 16):
        s = (front.pier(i)+front.pier(i+2))/2
        x, y = glazing.xy(s, .15)
        m.column(x, y, 0, .98, 2.6, glass("3b4c49"), 12 if m.detail else 6, cap=STEEL)
        if m.detail:
            m.column(x, y, 2.6, 1.05, .34, STEEL, 12)
            m.light(x+2.4, y, 4, 5)
    # Lettering is omitted from the nameplate over the entrance.
    a, b = front.pier(8)-.36, front.pier(14)+.36
    front.wall.box((a+b)/2, SOFFIT, b-a, .16, 1.6, metal("343a40"), REVEAL+.1)
    # The blank news ribbon turns the 48th Street corner.
    dark, blue = metal("252c35"), lit("2c5da6")
    m.box(51.95, 22.95, 6, .8, 10.1, 1.7, dark)
    m.box(41.1, 27.85, 6, 20.9, .8, 1.7, dark)
    m.quad((52.4, 18, 6.2), (52.4, 28.1, 6.2), (52.4, 28.1, 7.5), (52.4, 18, 7.5), blue)
    m.quad((52.2, 28.3, 6.2), (43, 28.3, 6.2), (43, 28.3, 7.5), (52.2, 28.3, 7.5), blue)


def condenser(m, x, y, z, width, length, height, count, rows=1):
    m.box(x, y, z, width, length, height, "c9cbc7", bottom=False)
    if not m.detail:
        m.box(x, y, z+height, width*.66, length*.92, .06, VENT, bottom=False)
        return
    for i in range(count):
        for j in range(rows):
            m.column(x+width*((j+.5)/rows-.5), y+length*((i+.5)/count-.5),
                     z+height, width/rows*.38, .09, VENT, 8)


def roof(m):
    plant = rectangle(3.75, 7.15, 26.3, 13.5)
    m.prism(plant, TOP, 186.4, metal("aaa89f"), cap="d5d2c9")
    for w in m.walls(plant):
        w.panel(w.length/2, 182, w.length-1, 2.9, VENT, .08)
        if m.detail:
            for i in range(5):
                w.panel(w.length/2, 182.2+i*.54, w.length-1, .16, TRIM, .14)

    # Four broad cooling fans sit in one line at the west end.
    m.box(-19.2, 7.1, TOP, 6.9, 28, .9, "a58f7d", bottom=False)
    for k in range(4):
        x, y, z = -19.2, -3.2+k*6.85, TOP+.9
        m.column(x, y, z, 2.35, 1.05, STEEL, 20 if m.detail else 8, cap=VENT)
        if m.detail:
            for i in range(8):
                a = pi*i/4+.2*k
                m.quad(*[(x+r*cos(a+t), y+r*sin(a+t), z+1.1) for r, t in
                         ((.4, -.2), (2.05, -.13), (2.05, .13), (.4, .2))], STEEL)
            m.column(x, y, z+1.05, .42, .2, TRIM, 8)
    condenser(m, -.5, 18.2, TOP, 2.2, 6.4, 1.6, 6, 2)
    condenser(m, 3.1, 18.2, TOP, 2.2, 6.4, 1.6, 6, 2)
    condenser(m, -4.9, 18.5, TOP, 3, 4.4, 1.7, 2)
    m.box(-4.7, -3.4, TOP, 7.2, 5, .35, "82898b", bottom=False)
    for x, y in ((-7, -4.4), (-4.7, -2.4), (-2.4, -4.4)):
        m.box(x, y, TOP+.35, 1.4, 1.7, 1.1, "d9dbd7", bottom=False)
    m.box(28.8, 6.2, TOP, 1.9, 1.9, 1.3, TRIM, bottom=False)
    if m.detail:
        # The window-washing track follows the edge.
        for w in m.walls(rectangle(12.75, 7.3, 71.3, 34)):
            w.box(w.length/2, TOP, w.length, .22, .14, TRIM, 0)
    for k in range(5):
        condenser(m, -47+k*4, 7.2, 57.9, 2.3, 21, 1.7, 11, 1)


def build(m):
    front = tower(m)
    lobby(m, front)
    wing(m, 24.4, 70.3, -22.2, -12.66, 19.4)
    wing(m, 51.36, 70.3, -12.6, -8.3, 19.4)
    wing(m, -52.2, -25.86, -9.35, 23.7, 57.9)
    wing(m, -52.2, 8.4, 27.26, 36.1, 31.9)
    wing(m, -62.9, -37.2, -21.4, -9.41, 27)
    m.box(-39.05, 25.48, -1, 26.26, 3.45, 32.9, STONE, top=ROOF, bottom=False)
    for x, y, width, depth, h in [(-57.6, -1.65, 10.5, 5.1, 28),
                                  (-57.6, 4.05, 10.5, 6, 13.3),
                                  (-55.5, -6.95, 6.4, 3.9, 53.8),
                                  (-60.8, -6.8, 4.1, 5.1, 61.7)]:
        m.box(x, y, -1, width, depth, h+1, STONE, top=ROOF, bottom=False)
    roof(m)
