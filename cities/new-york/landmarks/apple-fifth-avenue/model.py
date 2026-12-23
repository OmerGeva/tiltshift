"""Apple Fifth Avenue, looking across the plaza from Fifth Avenue."""
from math import cos, sin, pi
from art import circle, clear_glass, glow, lit, metal, rectangle, silvered, water

PLACE = dict(name="Apple Fifth Avenue", at=[-73.972972, 40.763844], angle=-29.03,
             group="attraction", view=[0, 0, 4.7, 20.57, 54, 87], detail=120,
             anchor=[0, 0, 11.1], clear=[[0, 0, 27, 57]])

Z = .88
STEEL = metal("c3d4da")
EDGE = metal("447981")
PANE = clear_glass("8cd5e3")
LIGHT = lit("fff3dc")


def pavilion(m):
    # Leave the centre bay open below the transom on the avenue side.
    rim = rectangle(0, 0, 10, 10)
    m.quad((-5,5,Z+3), (-5,-5,Z+3), (-5,-5,Z+10), (-5,5,Z+10), PANE)
    for a, b in zip(rim, rim[1:]):
        m.quad((*a, Z), (*b, Z), (*b, Z+10), (*a, Z+10), PANE)
    for y in (-5, 1.67):
        m.quad((-5,y+3.33,Z), (-5,y,Z), (-5,y,Z+3), (-5,y+3.33,Z+3), PANE)
    m.cap(rim, Z+10, PANE)
    for x, y in rim:
        m.box(x, y, Z, .095, .095, 10, EDGE)
    for s in (-1, 1):
        for z, paint in [(Z, STEEL), (Z+9.89, EDGE)]:
            m.box(0, s*5, z, 10, .12, .11, paint)
            m.box(s*5, 0, z, .12, 10, .11, paint)
        for t in (-1, 1):
            x, y = s*1.67, t*4.97
            m.box(x, y, Z, .052, .09, 10, EDGE)
            m.box(y, x, Z, .09, .052, 10, EDGE)
            if m.detail:
                m.box(x, t*4.68, Z, .045, .52, 9.9, PANE)
                m.box(x, t*4.41, Z, .045, .045, 9.92, STEEL)
                m.box(t*4.41, x, Z, .045, .045, 9.92, STEEL)
                for h in (.26, 3.1, 6.6, 9.67):
                    m.box(x, t*5, Z+h, .21, .135, .09, STEEL)
                    m.box(t*5, x, Z+h, .135, .21, .09, STEEL)
                m.box(t*4.68, x, Z, .52, .045, 9.9, PANE)
        m.box(s*1.67, 0, Z+9.92, .07, 10, .08, EDGE)
        m.box(0, s*1.67, Z+9.92, 10, .07, .08, EDGE)
        m.box(0, s*4.92, Z+9.84, 9.84, .055, .055, LIGHT)
        m.box(s*4.92, 0, Z+9.84, .055, 9.84, .055, LIGHT)
        if m.detail:
            m.box(s*1.67, 0, Z+9.49, .045, 9.8, .42, PANE)
            m.box(s*1.67, 0, Z+9.46, .055, 9.8, .045, STEEL)
            m.box(0, s*1.67, Z+9.49, 9.8, .045, .42, PANE)
            m.box(0, s*1.67, Z+9.46, 9.8, .055, .045, STEEL)
            m.beam((-5.92, s*1.48, Z+3.13), (-5, s*1.67, Z+4.36), .028, STEEL)
            m.box(-5.1, s*1.69, Z, .2, .095, 3, STEEL)
            m.box(-5.04, s*.038, Z, .06, .055, 2.94, EDGE)
            m.box(-5.04, s*.83, Z+.06, .09, 1.63, .1, STEEL)
        m.box(-5, s*.83, Z, .06, 1.63, 2.94, PANE)
        m.box(-5.06, s*.12, Z+.56, .09, .075, 1.69, STEEL)
    m.box(-5, 0, Z+2.94, .23, 3.44, .11, STEEL)
    m.box(-5.35, 0, Z+3.08, 1.15, 3.6, .08, PANE)
    m.box(-5.93, 0, Z+3.08, .06, 3.6, .08, EDGE)

    m.box(-5.2, 0, Z+2.98, .08, 3.33, .06, LIGHT)


def stairwell(m):
    n = 48 if m.detail else 24
    well = circle(0, 0, 3.55, n)
    m.cap(rectangle(0, 0, 10, 10), Z, "f2ede4", [well])
    m.sides(well[::-1], .12, well[::-1], Z, glow("ffc98f"))
    m.cap(well, .12, LIGHT)
    # Curved lift doors face the avenue across the landing.
    m.column(0, 0, .14, 1.42, Z+2.49, PANE, n, cap=False)
    for h, r, depth, paint in [(-.71, 1.44, .74, EDGE), (.03, 1.44, .1, STEEL),
                                (2.48, 1.43, .08, LIGHT), (2.56, 1.49, .16, STEEL)]:
        m.column(0, 0, Z+h, r, depth, paint, n)
    for a in (0, pi-.53, pi, pi+.53, pi/2, -pi/2):
        m.box(1.42*cos(a), 1.42*sin(a), Z+.1, .08, .065, 2.38, STEEL, a)
    if m.detail:
        m.column(0, 0, Z+2.72, 1.29, .03, silvered("9badb4"), n)

    def point(a, r, h):
        return (r*cos(a), r*sin(a), Z+h)

    # A level bridge meets the lift. The top treads spiral down on its left.
    for i in range(n):
        a, b = pi+(i-2)*2*pi/n, pi+(i-1)*2*pi/n
        if i < 4:
            m.quad(point(a,1.44,0), point(a,3.55,0), point(b,3.55,0), point(b,1.44,0), "e2ded5")
            continue
        if m.detail and i < 14:
            h = -.065*(i-3)
            m.quad(point(a,1.5,h), point(a,3.39,h), point(b,3.39,h), point(b,1.5,h), STEEL)
            m.quad(point(a,1.5,h), point(a,3.39,h), point(a,3.39,h+.065), point(a,1.5,h+.065), EDGE)
            m.beam(point(a,1.55,h+1.065), point(b,1.55,h+1), .043, STEEL, 5)
            if i % 3 == 1:
                m.beam(point(a,1.55,h), point(a,1.55,h+1.065), .03, STEEL, 4)
        m.quad(point(a,3.57,0), point(b,3.57,0), point(b,3.57,1.08), point(a,3.57,1.08), PANE)
        m.beam(point(a,3.57,1.08), point(b,3.57,1.08), .052, STEEL, 5)
        if m.detail:
            m.beam(point(a,3.57,.05), point(b,3.57,.05), .047, EDGE, 4)
            if i % 4 == 0:
                m.beam(point(a,3.57,0), point(a,3.57,1.08), .024, STEEL, 4)
    m.light(0, 0, Z+1.75, 8, "ffd6a4")


def skylight(m, x, y, raised):
    if not raised:
        if m.detail:
            m.column(x, y, Z, .61, .035, EDGE, 16, cap=False)
            m.column(x, y, Z+.035, .61, .025, STEEL, 16, .51, glow("ffefda"))
        return
    # Reflective rolled shoulder and slightly hollow seat on a luminous reveal.
    n = 20 if m.detail else 8
    m.column(x, y, Z, .91, .13, lit("fff0d9"), n, cap=False)
    if m.detail:
        profile = [(.91,.13), (.99,.25), (1.00,.46), (.94,.59), (.78,.62), (.51,.54)]
        m.lathe(x, y, [(r,Z+h) for r,h in profile], silvered("7291a4"), n)
        m.cap(circle(x,y,.51,n), Z+.54, silvered("849fad"))
    else:
        m.column(x, y, Z+.13, 1, .46, STEEL, n, .88, silvered("97afbd"))


def plaza(m):
    # Shallow stone steps frame the terrace, leaving the sidewalk clear.
    for i in range(4):
        m.box(0, 0, Z-.22*(4-i), 27-.72*i, 57-.72*i, .22, "d4cdbf",
              top=False, bottom=False)
        if i < 3:
            m.cap(rectangle(0, 0, 27-.72*i, 57-.72*i), Z-.22*(3-i), "f2eee5",
                  [rectangle(0, 0, 27-.72*(i+1), 57-.72*(i+1))])
    m.cap(rectangle(0, 0, 24.84, 54.84), Z, "dcd6ca", [rectangle(0, 0, 10, 10)])
    if m.detail:
        for i in range(-5, 5):
            x = (i+.5)*2.16
            for s in (-1, 1):
                start = 5 if abs(x) < 5 else 0
                m.box(x, s*(27.4+start)/2, Z, .021, 27.4-start, .016, "c5bfb5", bottom=False)
        for i in range(-11, 11):
            y = (i+.5)*2.06
            for s in (-1, 1):
                start = 5 if abs(y) < 5 else 0
                m.box(s*(12.4+start)/2, y, Z, 12.4-start, .021, .022, "c5bfb5", bottom=False)
    for s in (-1, 1):
        for i in range(-2, 3):
            for j in range(8):
                skylight(m, 4.32*i, s*(6.3+2.06*j), abs(i) <= 1 and 2 <= j <= 4)
        for row in range(2):
            y = s*(22.1+3.94*row)
            m.box(0, y, Z, 23.4, 1.26, .39, "aba498", top="f1ede3")
            for i in range(-3, 4):
                x = 3.48*i
                if m.detail:
                    m.box(x, y, Z+.39, 1, 1, .035, "554c3c")
                m.tree(x, y, Z+.4, 5.6+.4*((i+row)%3), "honey locust")
        y = s*24.07
        m.box(0, y, Z, 23.4, 2.54, .27, "c2bcaf", top="ece9e1")
        m.box(0, y, Z+.27, 22.98, 2.13, .07, water("388d94"))
        for t in (-1, 1):
            m.light(t*4.32, s*12.48, Z+1.2, 6, "ffdfbc")
            m.light(t*7, y, Z+1.5, 7, "ffe0ab")


def build(m):
    plaza(m)
    stairwell(m)
    pavilion(m)
