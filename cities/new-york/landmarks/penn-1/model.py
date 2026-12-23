"""Penn 1's dark glass slab, recessed east plant well and illuminated open crown."""
from math import cos, sin, tau
from art import circle, curtain, leaf, lit, metal, rectangle, scale, warm, washed
from architecture import arcade, facade, mechanical

PLACE = dict(name="Penn 1", at=[-73.992295, 40.751237], angle=-28.777,
             group="tower", order=165, detail=84, view=[-18, 0, 120.3, 16.94, 51.0, 28],
             anchor=[-18, 0, 225.4], replace=[[10.7, 0.12, 9, 9]])

SITE = [(-69.0, 11.6), (-69.0, -10.8), (-59.7, -10.8), (-59.7, -15.6), (-22.3, -15.6), (-23.4,
        -16.5), (-23.4, -21.5), (14.1, -21.5), (13.1, -29.8), (69.0, -29.8), (69.0, 29.8), (13.2,
        29.8), (13.2, 21.9), (-23.3, 21.9), (-23.3, 16.2), (-59.9, 16.2), (-59.9, 11.6)]

# CityGML DOITT 205265 distinguishes these two roof levels. The open east
# well is 12.7 m below its surrounding crown, not a flat roof across the lid.
WEST = [(-68.48, -11.51), (-2.33, -11.51), (-2.33, 10.88), (-68.48, 10.88)]
EAST = [(-2.33, -11.51), (23.81, -11.51), (23.81, 10.88), (-2.33, 10.88)]
WELL = [(-2.33, -11.21), (23.51, -11.21), (23.51, 10.58), (-2.33, 10.58)]
DECK = 210.0
GLAZED_TOP = 218.45
WEST_TOP = 222.31
EAST_TOP = 222.90
STEEL = metal("8f9b9e")
DARK = metal("35434c")
CORAL = washed("ff8069")
LED_CORAL = lit("ff8069")
LED_ICE = lit("b9ddff")


def crown(m, ring, top, signs, glazed_sides=None, closed=False):
    """Two glazed floors and an open finned crown with sign backings."""
    facade(m, ring, DECK, GLAZED_TOP, curtain("354d5d"), DARK,
           bay=2.15, pier=.15, floors=2, belt=.25, cap=False, sides=glazed_sides)
    if closed:
        # The higher western roof has a dark recessed enclosure behind its fins.
        inner = scale(ring, .974, -35.405, -.315)
        m.prism(inner, GLAZED_TOP, top, DARK, cap="515b5e")
    for j, w in enumerate(m.walls(ring)):
        if glazed_sides is not None and j not in glazed_sides:
            continue
        step = 1.6 if m.detail else 4.8
        count = max(2, round(w.length/step))
        middle = w.length/2
        # (distance along the wall, or None for centred; width; lit)
        at, width, shown = signs.get(j, (None, 0, False))
        at = middle if at is None else at
        for i in range(count+1):
            s = w.length*i/count
            # Keep the fins clear of the sign backing.
            if width and abs(s-at) < width/2+.1:
                continue
            w.panel(s, GLAZED_TOP, .13, top-GLAZED_TOP, STEEL, .19)
            if m.detail or i % 2 == 0:
                light = LED_CORAL if i % 3 else LED_ICE
                m.beam(w.pt(s, GLAZED_TOP+.06, .29), w.pt(s, top-.04, .29),
                       .06, light, 4)
        if width:
            w.panel(at, GLAZED_TOP+.02, width, top-GLAZED_TOP-.06,
                    metal("29373f"), .28)
        if shown:
            numeral(m, w, at, width, DECK+.7, top-.35)
        w.panel(middle, GLAZED_TOP, w.length, .20, DARK, .21)
        m.light(*w.pt(middle, top-.25, .5), 5.5, "ff927c")
    m.edge(ring, GLAZED_TOP+.03, .065, CORAL, 4)
    m.edge(ring, top, .075, CORAL, 4)
    m.edge(ring, top+.52, .047, STEEL, 4)
    if m.detail:
        for w in m.walls(ring):
            n = max(1, round(w.length/3.8))
            for i in range(n+1):
                s = w.length*i/n
                m.beam(w.pt(s, top, .03), w.pt(s, top+.54, .03), .038, STEEL, 4)


def numeral(m, w, middle, width, low, high):
    """An original block-letter 1, standing as tall as the crown."""
    def quad(*points):
        m.quad(*(w.pt(middle+s, z, .40) for s, z in points), lit("f6f8ff"))

    w.panel(middle, low, width, high-low, metal("29373f"), .34)
    top = high-.7
    quad((-.25, low+.8), (1.45, low+.8), (1.45, top), (-.25, top))
    quad((-2.2, top-2.6), (-1.35, top-3.7), (-.25, top-2.4), (-.25, top))
    m.light(*w.pt(middle, (low+high)/2, .9), 6.0, "e8eeff")


def fan(m, x, y, z, radius=3.5):
    """A measured cooling-tower position with an original radial grille."""
    m.column(x, y, z, radius, 1.0, "b9c2c0", 20, cap="718087")
    m.column(x, y, z+1.0, radius*.91, .14, "40525a", 20)
    m.edge(circle(x, y, radius*.93, 20), z+1.16, .055, "d7dcd5", 4)
    if not m.detail:
        return
    m.column(x, y, z+1.14, .35, .16, "aebbb9", 12)
    for i in range(12):
        a = tau*i/12
        m.beam((x+.28*cos(a), y+.28*sin(a), z+1.23),
               (x+radius*.87*cos(a), y+radius*.87*sin(a), z+1.23),
               .035, "cbd4cf", 4)


def rooftop(m):
    # Four large fans occupy the exact NYC cooling-tower bank at the east end.
    m.box(11.1, -.73, DECK+.17, 19.6, 17.3, .58, "aeb9b6", top="c3c9c3", bottom=False)
    for x in (5.8, 16.4):
        for y in (-4.9, 3.45):
            fan(m, x, y, DECK+.75)

    # High western roof: open dunnage frame, measured small cooling unit and
    # the 3.05 m raised central penthouse recorded in the CityGML roof planes.
    frame = rectangle(-49.0, -.2, 30.0, 14.0)
    m.edge(frame, WEST_TOP+.16, .075, STEEL, 4)
    m.edge(frame, WEST_TOP+1.55, .085, STEEL, 4)
    for x, y in frame:
        m.beam((x, y, WEST_TOP), (x, y, WEST_TOP+1.55), .075, STEEL, 4)
    if m.detail:
        for x in (-64.0, -49.0, -34.0):
            m.beam((x, -7.2, WEST_TOP+1.55), (x, 6.8, WEST_TOP+1.55), .065, STEEL, 4)
        for a, b in zip(frame, frame[1:]+frame[:1]):
            m.beam((-49.0, -.2, WEST_TOP+1.55), (*a, WEST_TOP+1.55), .055, STEEL, 4)
            m.beam((*a, WEST_TOP+.18), (*b, WEST_TOP+1.55), .047, STEEL, 4)
    mechanical(m, -27.1, -.36, WEST_TOP, 5.2, 5.3, 2.2, "899694", vents=1)
    mechanical(m, -8.76, -1.615, WEST_TOP, 9.1, 4.45, 3.05, "a3aeac", vents=2)
    if m.detail:
        for y in (-5.2, 4.6):
            m.box(-21.0, y, WEST_TOP, 12.0, 1.35, 1.05, "9da9a7", bottom=False)
            m.box(-16.1, y, WEST_TOP+.8, 2.2, 2.1, .65, "bbc4bf", bottom=False)
        # White duct risers and elbows are visible inside the recessed east well.
        for y in (-8.8, 8.4):
            m.rail([(-1.2, y, DECK+.25), (-1.2, y, DECK+3.1),
                    (2.1, y, DECK+3.1), (2.1, y, DECK+1.3)], .24, "d6dcd5", 8)
        for x in (-56.0, -40.0, -22.0, 4.0, 17.0):
            for side in (-1, 1):
                y = side*13.65
                m.box(x, y, DECK+.03, 3.0, 1.15, .42, leaf("59764f"), bottom=False)
                m.tree(x, y, DECK+.45, 2.0)


def build(m):
    arcade(m, SITE, 10.1, "d3cfc4", warm("4a606d"), bay=5.1, margin=.16)
    facade(m, SITE, 10.1, 25, curtain("546877"), DARK, bay=2.9, floors=5)
    podium = rectangle(14, 0, 73, 42.7)
    facade(m, podium, 25, 46.3, curtain("4d6574"), DARK, bay=2.9, floors=5, crown=DARK)
    mechanical(m, 37, -1, 46.3, 14, 30, 7.27, "79848b", vents=3)

    plan = rectangle(-17.8, 0, 82.9, 31.3)
    facade(m, plan, 25, 46.3, curtain("577184"), metal("55616a"), bay=1.61,
           pier=.22, floors=5, belt=.29, rail=DARK, cap=False)
    # Floors 12-13 are a dark, horizontally louvered mechanical band.
    facade(m, plan, 46.3, 53.57, metal("34434b"), DARK, bay=1.61,
           floors=2, belt=.48, rail=STEEL, cap=False)
    facade(m, plan, 53.57, DECK, curtain("577184"), metal("55616a"), bay=1.61,
           pier=.22, floors=41, belt=.29, rail=DARK, cap="838c90")
    for j, w in enumerate(m.walls(plan)):
        width = 6.4 if j % 2 else 4.4
        for u in (width/2, w.length-width/2):
            w.panel(u, 25, width, 185, DARK, .27)
    # The western edge of the core projects beyond the wide office plate.
    core = rectangle(-64, -.1, 9.3, 22.3)
    facade(m, core, 25, DECK, curtain("3c5363"), DARK, bay=2.15,
           pier=.18, floors=48, belt=.23, rail=DARK, cap="7b838d")

    # A 1 on each narrow end, and near one corner of each long side: the west
    # corner facing south, the east corner facing north. Wall 1 of the west
    # crown faces into the well, so its backing stays blank.
    end, side = (None, 7.25, True), (9.5, 9.0, True)
    crown(m, WEST, WEST_TOP, {0: side, 1: (None, 7.25, False), 3: end}, closed=True)
    crown(m, EAST, EAST_TOP, {1: end, 2: side}, glazed_sides={0, 1, 2})
    m.cap(WELL, DECK+.17, "747f80")
    rooftop(m)
