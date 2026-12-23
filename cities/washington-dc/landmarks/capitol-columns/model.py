"""The 22 surviving sandstone columns from the Capitol's 1828 East Portico."""
from math import pi, cos, sin, tau
from art import rectangle, ashlar, pavers

PLACE = dict(
    name='National Arboretum · National Capitol Columns',
    at=[-76.9675994, 38.9102493],
    angle=5.8,
    group='monument',
    order=79,
    detail=62,
    clear=[[6.5, -.9, 17, 31]],
    view=[6.52, -.89, 5.09, 20.11, 66, -118],
)


stone = ashlar("ddc6a1")
trim = "ebd8b9"
shadow = "bea583"
rim = "d0b893"


def capital(m, x, y, z):
    # A simple bell beneath the abacus, with two ranks of folded stone leaves.
    m.column(x, y, z, .506, 1.07, rim, 16 if m.detail else 9, .736, cap=False)
    if m.detail:
        for j in range(2):
            for i in range(8):
                angle = (i + j * .5) * pi / 4
                def pt(r, w, h):
                    return (x+r*cos(angle)-w*sin(angle), y+r*sin(angle)+w*cos(angle),
                            z+h+j*.32)
                base = pt(.50+j*.065, 0, .015)
                left = pt(.603+j*.08, -.19, .428)
                right = pt(.603+j*.08, .19, .428)
                mid = pt(.714+j*.081, 0, .445)
                tip = pt(.759+j*.078, 0, .593)
                m.tri(base, right, mid, stone)
                m.tri(base, mid, left, trim)
                m.tri(mid, right, tip, rim)
                m.tri(mid, tip, left, stone)
        for i in range(4):
            a = (i+.5)*tau/4
            px, py = x+.817*cos(a), y+.817*sin(a)
            m.column(px, py, z+.692, .128, .375, trim, 7, .218, cap=False)
        m.box(x, y, z+.982, 1.59, 1.59, .088, shadow, bottom=False)
    m.box(x, y, z+1.07, 1.73, 1.73, .174, trim)


def column(m, x, y):
    # Unfluted shaft and circular base on a square plinth, about 10 m total.
    m.box(x, y, .49, 1.74, 1.74, .258, rim, top=trim, bottom=False)
    if m.detail:
        m.lathe(x, y, [(.772, .748), (.793, .806), (.72, .901), (.67, .964),
                       (.72, 1.032), (.69, 1.111), (.61, 1.14)], trim, 16)
        m.lathe(x, y, [(.486, 9.024), (.565, 9.084), (.569, 9.166),
                       (.502, 9.246)], trim, 16)
    else:
        m.column(x, y, .748, .776, .392, trim, 10, .612, cap=False)
    m.column(x, y, 1.14, .61, 8.106, stone, 20 if m.detail else 10, .506, cap=False)
    capital(m, x, y, 9.246)


def build(m):
    # A plain base for a schematic grid of the historic portico stones.
    m.prism(rectangle(6.52, -.89, 13.78, 27.75), -1.4, .4, shadow)
    m.prism(rectangle(6.52, -.89, 13.91, 27.87), .4, .49, trim, pavers("dfcfb9"))
    for j in range(8):
        y = -.89 + (j-3.5)*3.44
        for i in range(3):
            if i == 1 and j in (3, 4):
                continue
            column(m, 6.52+(i-1)*5.08, y)
    for side in (-1, 1):
        for i in (-2, 0, 2):
            m.light(6.52+side*5.74, -.89+i*4.99, 2.17, 7.35, "f6cf97")
