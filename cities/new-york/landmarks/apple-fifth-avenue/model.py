"""Apple Fifth Avenue, looking across the plaza from Fifth Avenue."""
from math import cos, sin, pi
from art import circle, clear_glass, lit, metal, rectangle, silvered, water

PLACE = dict(name="Apple Fifth Avenue", at=[-73.972972, 40.763844], angle=-29.03,
             group="attraction", view=[0, 0, 4, 20.35, 57, 91], detail=120,
             anchor=[0, 0, 10.4], clear=[[0, 0, 27, 57]])

Z = .32
STEEL = metal("c3d4da")
EDGE = metal("65959f")
PANE = clear_glass("a7e2f1")
LIGHT = lit("fff3dc")


def pavilion(m):
    # Leave the centre bay open below the transom on the avenue side.
    rim = rectangle(0, 0, 10, 10)
    m.sides(rim, Z+3, rim, Z+10, PANE)
    for a, b in zip(rim, rim[1:]):
        m.quad((*a, Z), (*b, Z), (*b, Z+3), (*a, Z+3), PANE)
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
                m.box(x, t*4.75, Z, .048, .33, 9.9, PANE)
                m.box(t*4.75, x, Z, .33, .048, 9.9, PANE)
        m.box(s*1.67, 0, Z+9.92, .07, 10, .08, EDGE)
        m.box(0, s*1.67, Z+9.92, 10, .07, .08, EDGE)
        m.box(0, s*4.92, Z+9.84, 9.84, .055, .055, LIGHT)
        m.box(s*4.92, 0, Z+9.84, .055, 9.84, .055, LIGHT)
        m.box(-5, s*.83, Z, .06, 1.63, 2.94, PANE)
        m.box(-5.06, s*.12, Z+.8, .08, .055, 1.1, STEEL)
    m.box(-5, 0, Z+2.94, .23, 3.44, .11, STEEL)
    m.box(-5.35, 0, Z+3.08, 1.15, 3.6, .08, PANE)
    m.box(-5.93, 0, Z+3.08, .06, 3.6, .08, EDGE)

    # The street surface is continuous, so hint at the stairwell above grade.
    n = 40 if m.detail else 20
    m.column(0, 0, Z, 3.24, .07, STEEL, n, cap=LIGHT)
    m.column(0, 0, Z+.08, 1.36, 2.63, PANE, n)
    for h in (.1, 2.7):
        m.column(0, 0, Z+h, 1.4, .095, STEEL, n)
    for s in (-1, 1):
        m.box(-1.21, s*.6, Z+.14, .065, .065, 2.56, STEEL)
    rail = circle(0, 0, 3.12, n, -2.45)

    for i, (a, b) in enumerate(zip(rail, rail[1:])):
        if a[0]+b[0] > -5.1:
            m.quad((*a, Z+.09), (*b, Z+.09), (*b, Z+1.16), (*a, Z+1.16), PANE)
            m.beam((*a, Z+1.16), (*b, Z+1.16), .043, STEEL, 4)
        if m.detail:
            h = Z+.09+.32*i/n
            m.quad((a[0]*.46,a[1]*.46,h), (*a,h), (*b,h), (b[0]*.46,b[1]*.46,h), STEEL)
    m.light(0, 0, Z+2, 8, "ffe7c6")


def plaza(m):
    m.box(0, 0, Z-1, 27, 57, 1, "dedbd0", bottom=False)
    if m.detail:
        for i in range(-6, 7):
            m.box(1.875*i, 0, Z, .025, 57, .025, "b6b6af", bottom=False)
        for i in range(-12, 13):
            m.box(0, 2.32*i, Z, 27, .025, .018, "b6b6af", bottom=False)
    for s in (-1, 1):
        for i in range(-2, 3):
            for j in range(8):
                x, y = 3.75*i, s*(6.9+2.32*j)
                if abs(i) <= 1 and 2 <= j <= 4:
                    n = 16 if m.detail else 8
                    m.column(x, y, Z, .9, .16, EDGE, n, cap=False)
                    m.column(x, y, Z+.16, .9, .24, silvered("85a8bd"), n, .86, False)
                    m.column(x, y, Z+.4, .86, .15, STEEL, n, .64, silvered("c8e2ef"))
                elif m.detail:
                    m.column(x, y, Z, .56, .06, EDGE, 12, cap=LIGHT)
        for row in range(2):
            y = s*(24.2+3.1*row)
            m.box(0, y, Z, 25, 1.55, .38, "bcbab0", top="eeebe0")
            for i in range(-3, 4):
                m.tree(3.75*i, y, Z+.38, 5.6+.4*((i+row)%3), "honey locust")
        for t in (-1, 1):
            x, y = t*11.35, s*15
            m.box(x, y, Z, 2.6, 15, .31, "a3a49e", top="f2edde")
            m.box(x, y, Z+.31, 2.12, 14.48, .04, water("5a98a0"))
            m.light(t*3.75, s*13.86, 1.1, 5, "ffdfbc")


def build(m):
    plaza(m)
    pavilion(m)
